"""Subscription lifecycle checks for the task board lesson."""

import asyncio
import json
import subprocess
import sys
import tempfile
import unittest
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import anyio
from mcp import Client
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from mcp.client.subscriptions import SubscriptionLost
from mcp.server import Server
from mcp.shared.exceptions import MCPError
from mcp.shared.memory import MessageStream, create_client_server_memory_streams

from server import BOARD_URI, Board, build_server
from wire_recorder import SUBSCRIPTION_ID_KEY, TraceError, check_trace, read_trace, recording_relay

SPEC = "2026-07-28"
EVENT_TIMEOUT_SECONDS = 5
LOST_REPLY_TIMEOUT_SECONDS = 1
HERE = Path(__file__).resolve().parent


def is_add_task(message: dict) -> bool:
    return message["method"] == "tools/call" and message["params"]["name"] == "add_task"


def add_task_calls(records: list[dict]) -> list[dict]:
    return [
        r["message"] for r in records
        if r["from"] == "client" and "id" in r["message"] and is_add_task(r["message"])
    ]


def wire_updates(records: list[dict]) -> int:
    """Count resource-updated notifications the server actually sent."""
    return sum(
        1 for r in records
        if r["from"] == "server" and r["message"].get("method") == "notifications/resources/updated"
    )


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

    async def test_progress_stays_on_the_call_and_changes_use_the_listen_stream(self) -> None:
        board = Board()
        progress: list[tuple[float, float | None, str | None]] = []

        async def on_progress(done: float, total: float | None, message: str | None) -> None:
            progress.append((done, total, message))

        async with Client(build_server(board), mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
                titles = ["Plan", "Build", "Ship"]
                # Two requests are in flight at once: the long-lived listen and this call.
                result = await asyncio.wait_for(
                    client.call_tool("import_tasks", {"titles": titles}, progress_callback=on_progress),
                    EVENT_TIMEOUT_SECONDS,
                )
                self.assertFalse(result.is_error)
                self.assertEqual([item[:2] for item in progress], [(1, 3), (2, 3), (3, 3)])
                self.assertEqual(progress[-1][2], "Imported Ship")
                await client.call_tool("drain_subscriptions", {})
                events = [event async for event in stream]
                # One change event for the batch, and no progress on the listen stream.
                self.assertEqual([(type(e).__name__, e.uri) for e in events],
                                 [("ResourceUpdated", BOARD_URI)])
                self.assertEqual(board.tasks, titles)

    async def test_import_tasks_rejects_an_empty_batch(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            result = await client.call_tool("import_tasks", {"titles": []})
            self.assertTrue(result.is_error)

    async def test_add_task_rejects_a_blank_title(self) -> None:
        async with Client(build_server(Board()), mode=SPEC) as client:
            result = await client.call_tool("add_task", {"title": "  "})
            self.assertTrue(result.is_error)

    async def retry_after_lost_reply(self, arguments: dict) -> tuple[Board, list[dict], list, str]:
        """Lose the first add_task reply, retry once, and return what happened."""
        board = Board()
        records: list[dict] = []
        relay = recording_relay(build_server(board), records, drop_response_to=is_add_task)
        async with Client(relay, mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
                with self.assertRaises(MCPError) as lost:
                    await client.call_tool(
                        "add_task", arguments, read_timeout_seconds=LOST_REPLY_TIMEOUT_SECONDS,
                    )
                self.assertIn("timed out", str(lost.exception))
                # The write happened even though the caller never saw the reply.
                self.assertEqual(board.tasks, [arguments["title"]])
                retried = await client.call_tool("add_task", arguments)
                await client.call_tool("drain_subscriptions", {})
                events = [event async for event in stream]
        return board, records, events, retried.content[0].text

    async def test_retry_with_an_operation_key_applies_the_write_once(self) -> None:
        arguments = {"title": "Ship", "operation_key": "op-ship-0001"}
        board, records, events, text = await self.retry_after_lost_reply(arguments)
        self.assertEqual(board.tasks, ["Ship"])
        self.assertEqual(text, "Already applied: Added task 1: Ship")
        # Exactly one update on the wire: the retry didn't write, so it didn't publish.
        self.assertEqual(wire_updates(records), 1)
        self.assertEqual([e.uri for e in events], [BOARD_URI])
        first, retry = add_task_calls(records)
        # A retry is a new request: same operation key, fresh JSON-RPC ID, no replay.
        self.assertNotEqual(first["id"], retry["id"])
        self.assertEqual(first["params"]["arguments"], retry["params"]["arguments"])
        dropped = [r for r in records if r.get("dropped")]
        self.assertEqual([r["message"]["id"] for r in dropped], [first["id"]])

    async def test_retry_without_an_operation_key_duplicates_the_write(self) -> None:
        board, records, events, text = await self.retry_after_lost_reply({"title": "Ship"})
        # Without application-level deduplication, a safe-looking retry writes twice.
        self.assertEqual(board.tasks, ["Ship", "Ship"])
        self.assertEqual(text, "Added task 2: Ship")
        # The server published twice. The client SDK merges identical events that are
        # still unread, so the stream can yield fewer events than the wire carried:
        # count changes from the wire or from state, never from yielded events.
        self.assertEqual(wire_updates(records), 2)
        self.assertEqual([e.uri for e in events], [BOARD_URI])
        self.assertEqual(len(add_task_calls(records)), 2)

    async def test_add_task_rejects_a_short_operation_key(self) -> None:
        board = Board()
        async with Client(build_server(board), mode=SPEC) as client:
            result = await client.call_tool("add_task", {"title": "Ship", "operation_key": "x"})
            self.assertTrue(result.is_error)
            self.assertEqual(board.tasks, [])

    async def test_trace_check_rejects_mixed_or_uncorrelated_streams(self) -> None:
        records: list[dict] = []
        async with Client(recording_relay(build_server(Board()), records), mode=SPEC) as client:
            async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
                async def ignore(*_: object) -> None:
                    return None

                await client.call_tool("import_tasks", {"titles": ["Plan"]}, progress_callback=ignore)
                await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
                await client.call_tool("drain_subscriptions", {})
                self.assertEqual([event async for event in stream], [])
        summary = check_trace(records)
        self.assertEqual(summary["subscription_id"], summary["listen_request_id"])

        def tampered(edit) -> list[dict]:
            copy = json.loads(json.dumps(records))
            edit([r["message"] for r in copy])
            return copy

        def uncorrelate(messages: list[dict]) -> None:
            for m in messages:
                if m.get("method") == "notifications/resources/updated":
                    m["params"]["_meta"][SUBSCRIPTION_ID_KEY] = "someone-else"

        def leak_progress(messages: list[dict]) -> None:
            for m in messages:
                if m.get("method") == "notifications/progress":
                    m["params"]["_meta"] = {SUBSCRIPTION_ID_KEY: summary["subscription_id"]}

        def downgrade(messages: list[dict]) -> None:
            for m in messages:
                if m.get("method") == "tools/call":
                    m["params"]["_meta"]["io.modelcontextprotocol/protocolVersion"] = "2025-11-25"

        for edit, reason in [
            (uncorrelate, "not correlated"),
            (leak_progress, "progress leaked"),
            (downgrade, "2025-11-25"),
        ]:
            with self.subTest(reason=reason), self.assertRaisesRegex(TraceError, reason):
                check_trace(tampered(edit))

    def test_documented_client(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            trace = Path(folder) / "trace.jsonl"
            result = subprocess.run(
                [sys.executable, "-W", "error", str(HERE / "client.py"), "--record", str(trace)],
                capture_output=True, text=True, timeout=60, check=True,
            )
            summary = check_trace(read_trace(trace))
        # The stdio recorder captured two separate streams with distinct request IDs.
        self.assertEqual(summary["listen_request_id"], "listen-1")
        self.assertNotEqual(summary["call_request_id"], summary["listen_request_id"])
        self.assertEqual(summary["progress_notifications"], 2)
        self.assertEqual(summary["updates"], 2)
        output = json.loads(result.stdout)
        self.assertEqual(output["first_listen"], {
            "subscription_id": "listen-1",
            "honored": {"resourceSubscriptions": [BOARD_URI]},
        })
        self.assertEqual(output["event"], {"type": "ResourceUpdated", "uri": BOARD_URI})
        self.assertEqual(output["board_after_event"], {"revision": 1, "tasks": ["Draft the lesson"]})
        self.assertEqual(output["import_progress"], [[1, 2], [2, 2]])
        self.assertEqual(output["import_event"], {"type": "ResourceUpdated", "uri": BOARD_URI})
        self.assertEqual(output["board_after_import"], 3)
        self.assertEqual(output["events_after_close"], [])
        self.assertEqual(output["first_stream_end"], "graceful")
        self.assertEqual(output["second_listen"], {"subscription_id": "listen-2"})
        self.assertEqual(output["cached_board_revision"], 3)
        self.assertEqual(output["refetched_board"]["revision"], 4)


if __name__ == "__main__":
    unittest.main()
