"""Subscription lifecycle checks for the task board lesson."""

import asyncio
import json
import subprocess
import sys
import unittest
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import anyio
from mcp import Client
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from mcp.client.subscriptions import SubscriptionLost
from mcp.server import Server
from mcp.shared.memory import MessageStream, create_client_server_memory_streams

from server import BOARD_URI, Board, build_server

SPEC = "2026-07-28"
EVENT_TIMEOUT_SECONDS = 5
HERE = Path(__file__).resolve().parent


async def revision(client: Client, **options: str) -> int:
    result = await client.read_resource(BOARD_URI, **options)
    return json.loads(result.contents[0].text)["revision"]


@asynccontextmanager
async def breakable_transport(
    server: Server, disconnect: asyncio.Event,
) -> AsyncIterator[MessageStream]:
    """Run JSON-RPC over SDK memory streams and allow a server-output EOF."""
    async with create_client_server_memory_streams() as (client_streams, server_streams):
        async with anyio.create_task_group() as tasks:
            tasks.start_soon(
                server.run, *server_streams, server.create_initialization_options(),
            )

            async def drop_output() -> None:
                await disconnect.wait()
                # Close the transport without sending a subscriptions/listen result.
                await server_streams[1].aclose()

            tasks.start_soon(drop_output)
            try:
                yield client_streams
            finally:
                tasks.cancel_scope.cancel()


class SubscriptionTests(unittest.IsolatedAsyncioTestCase):
    async def test_listen_acknowledges_the_requested_filter(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
                self.assertTrue(stream.subscription_id)
                self.assertEqual(stream.honored.resource_subscriptions, [BOARD_URI])
                self.assertIsNone(stream.honored.tools_list_changed)

    async def test_update_event_evicts_the_cached_board(self) -> None:
        board = Board()
        async with Client(build_server(board), mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
                self.assertEqual([await revision(client) for _ in range(2)], [0, 0])
                self.assertEqual(board.reads, 1)
                await client.call_tool("add_task", {"title": "Draft"})
                event = await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
                self.assertEqual(event.uri, BOARD_URI)
                self.assertEqual(await revision(client), 1)
                self.assertEqual(board.reads, 2)

    async def test_without_a_subscription_the_cached_board_stays_stale(self) -> None:
        board = Board()
        async with Client(build_server(board), mode=SPEC) as client:
            self.assertEqual(await revision(client), 0)
            await client.call_tool("add_task", {"title": "Draft"})
            self.assertEqual(await revision(client), 0)
            self.assertEqual(board.reads, 1)
            self.assertEqual(await revision(client, cache_mode="refresh"), 1)

    async def test_events_only_reach_streams_whose_filter_matches(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            async with (
                client.listen(resource_subscriptions=[BOARD_URI]) as board_stream,
                client.listen(tools_list_changed=True) as tools_stream,
            ):
                await client.call_tool("add_task", {"title": "Draft"})
                await asyncio.wait_for(anext(board_stream), EVENT_TIMEOUT_SECONDS)
                await client.call_tool("drain_subscriptions", {})
                # A graceful close flushes buffered events before the final result.
                self.assertEqual([event async for event in tools_stream], [])
                self.assertEqual([event async for event in board_stream], [])

    async def test_graceful_close_then_relisten_and_refetch(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as first:
                self.assertEqual(await revision(client), 0)
                await client.call_tool("drain_subscriptions", {})
                self.assertEqual([event async for event in first], [])
            await client.call_tool("add_task", {"title": "Missed while closed"})
            async with client.listen(resource_subscriptions=[BOARD_URI]) as second:
                self.assertNotEqual(second.subscription_id, first.subscription_id)
                self.assertEqual(await revision(client), 0)
                self.assertEqual(await revision(client, cache_mode="refresh"), 1)

    async def test_transport_drop_then_reconnect_relisten_and_refetch(self) -> None:
        board = Board()
        server = build_server(board)
        cache = CacheConfig(
            store=InMemoryResponseCacheStore(),
            partition="local-test-authorization-context",
            target_id="task-board",
        )
        disconnect = asyncio.Event()
        async with Client(
            breakable_transport(server, disconnect), mode=SPEC, cache=cache,
            read_timeout_seconds=EVENT_TIMEOUT_SECONDS,
        ) as first_client:
            async with first_client.listen(resource_subscriptions=[BOARD_URI]) as first:
                self.assertEqual(first.honored.resource_subscriptions, [BOARD_URI])
                self.assertEqual(await revision(first_client), 0)
                self.assertEqual(await revision(first_client), 0)
                self.assertEqual(board.reads, 1)
                disconnect.set()
                with self.assertRaises(SubscriptionLost):
                    await asyncio.wait_for(anext(first), EVENT_TIMEOUT_SECONDS)

        # Another client writes while the original transport is disconnected.
        async with Client(server, mode=SPEC, cache=None) as writer:
            await writer.call_tool("add_task", {"title": "Missed during disconnect"})

        async with Client(
            breakable_transport(server, asyncio.Event()), mode=SPEC, cache=cache,
            read_timeout_seconds=EVENT_TIMEOUT_SECONDS,
        ) as recovered:
            async with recovered.listen(resource_subscriptions=[BOARD_URI]) as second:
                self.assertNotEqual(second.subscription_id, first.subscription_id)
                self.assertEqual(second.honored.resource_subscriptions, [BOARD_URI])
                self.assertEqual(await revision(recovered), 0)
                self.assertEqual(board.reads, 1)
                self.assertEqual(await revision(recovered, cache_mode="refresh"), 1)
                self.assertEqual(board.reads, 2)
                await recovered.call_tool("drain_subscriptions", {})
                # Drain instead of sleeping to prove no missed event was replayed.
                async with asyncio.timeout(EVENT_TIMEOUT_SECONDS):
                    self.assertEqual([event async for event in second], [])

            async with recovered.listen(resource_subscriptions=[BOARD_URI]) as active:
                await recovered.call_tool("add_task", {"title": "Live after reconnect"})
                event = await asyncio.wait_for(anext(active), EVENT_TIMEOUT_SECONDS)
                self.assertEqual(event.uri, BOARD_URI)
                self.assertEqual(await revision(recovered), 2)
                self.assertEqual(board.reads, 3)

    async def test_add_task_rejects_a_blank_title(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            result = await client.call_tool("add_task", {"title": "  "})
            self.assertTrue(result.is_error)

    def test_documented_client(self) -> None:
        result = subprocess.run(
            [sys.executable, "-W", "error", str(HERE / "client.py")],
            capture_output=True, text=True, timeout=60, check=True,
        )
        output = json.loads(result.stdout)
        self.assertEqual(output["first_listen"], {
            "subscription_id": "listen-1",
            "honored": {"resourceSubscriptions": [BOARD_URI]},
        })
        self.assertEqual(output["event"], {"type": "ResourceUpdated", "uri": BOARD_URI})
        self.assertEqual(output["board_after_event"], {"revision": 1, "tasks": ["Draft the lesson"]})
        self.assertEqual(output["events_after_close"], [])
        self.assertEqual(output["first_stream_end"], "graceful")
        self.assertEqual(output["second_listen"], {"subscription_id": "listen-2"})
        self.assertEqual(output["cached_board_revision"], 1)
        self.assertEqual(output["refetched_board"]["revision"], 2)


if __name__ == "__main__":
    unittest.main()
