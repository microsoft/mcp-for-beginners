"""Subscription lifecycle checks for the task board lesson."""

import asyncio
import json
import subprocess
import sys
import unittest
from pathlib import Path

from mcp import Client

from server import BOARD_URI, Board, build_server

SPEC = "2026-07-28"
EVENT_TIMEOUT_SECONDS = 5
HERE = Path(__file__).resolve().parent


async def revision(client: Client, **options: str) -> int:
    result = await client.read_resource(BOARD_URI, **options)
    return json.loads(result.contents[0].text)["revision"]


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
