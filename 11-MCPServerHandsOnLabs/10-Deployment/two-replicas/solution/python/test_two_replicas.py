"""Two real replica processes, one shared SQLite store, one round-robin balancer.

These tests check invariants, never timing thresholds. Run with: python -m pytest -q
"""

import asyncio
from collections import Counter
import contextlib
import functools
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import unittest

from mcp.types import INTERNAL_ERROR

from client import BalancedClient, format_rows, latency_rows, new_key, store_ops
import cost_estimate
from fleet import HERE, Fleet, http_json


def with_clients(test):
    """Open and close SDK clients inside the test's own task, as anyio task groups require."""
    @functools.wraps(test)
    async def run(self: "TwoReplicaTest") -> None:
        async with contextlib.AsyncExitStack() as self.clients:
            self.alice = await self.connect("local-alice")
            await test(self)
    return run


class TwoReplicaTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        workdir = tempfile.TemporaryDirectory(prefix="two-replicas-", ignore_cleanup_errors=True)
        self.addCleanup(workdir.cleanup)
        self.fleet = Fleet(Path(workdir.name))
        self.addAsyncCleanup(asyncio.to_thread, self.fleet.close)
        await asyncio.to_thread(self.fleet.start)

    async def connect(self, token: str) -> BalancedClient:
        return await self.clients.enter_async_context(BalancedClient(self.fleet.mcp_url, token))

    async def new_basket(self, *items: str) -> str:
        basket = await self.alice.call("create_basket", {"operation_key": new_key()})
        for item in items:
            await self.alice.call("add_item", {"basket_id": basket.data["basket_id"], "item": item,
                                               "operation_key": new_key()})
        return basket.data["basket_id"]

    def tool_events(self, name: str, **match) -> list[dict]:
        return [e for e in self.fleet.events(name)
                if e.get("event") == "tool_call" and all(e.get(k) == v for k, v in match.items())]

    @with_clients
    async def test_calls_alternate_and_handle_works_on_both_replicas(self) -> None:
        created = await self.alice.call("create_basket", {"operation_key": new_key()})
        basket_id = created.data["basket_id"]
        added = await self.alice.call("add_item", {"basket_id": basket_id, "item": "apple",
                                                   "operation_key": new_key()})
        viewed = await self.alice.call("view_basket", {"basket_id": basket_id})

        replicas = [r["replica"] for r in self.alice.recorder.records]
        self.assertEqual({"A", "B"}, set(replicas))
        self.assertTrue(all(a != b for a, b in zip(replicas, replicas[1:])), replicas)
        self.assertEqual(created.served_by, created.data["committed_by"])
        self.assertNotEqual(created.served_by, added.served_by)
        self.assertEqual(["apple"], added.data["items"])
        self.assertEqual(["apple"], viewed.data["items"])
        for record in self.alice.recorder.records:
            self.assertEqual(200, record["status"])
            self.assertFalse(record["session_header"])
            self.assertIsNotNone(record["method"])
        self.assertEqual(["create_basket", "add_item", "view_basket"],
                         [r["name"] for r in self.alice.recorder.records if r["method"] == "tools/call"])

    @with_clients
    async def test_other_principal_is_denied_on_either_replica(self) -> None:
        basket_id = await self.new_basket("apple")
        bob = await self.connect("local-bob")

        attempts = [await bob.call("view_basket", {"basket_id": basket_id}) for _ in range(2)]
        attempts.append(await bob.call("add_item", {"basket_id": basket_id, "item": "milk",
                                                    "operation_key": new_key()}))

        self.assertEqual({"A", "B"}, {call.served_by for call in attempts})
        for call in attempts:
            self.assertTrue(call.result.is_error)
            self.assertIn("Basket unavailable", call.text)
        denied_on = {name for name in self.fleet.names if self.tool_events(name, principal="bob", outcome="denied")}
        self.assertEqual({"A", "B"}, denied_on)
        self.assertEqual(["apple"], (await self.alice.call("view_basket", {"basket_id": basket_id})).data["items"])
        status, _ = await asyncio.to_thread(http_json, "POST", self.fleet.mcp_url,
                                            body={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        self.assertEqual(401, status)

    @with_clients
    async def test_recycling_a_replica_preserves_authorized_state(self) -> None:
        created = await self.alice.call("create_basket", {"operation_key": new_key()})
        basket_id, creator = created.data["basket_id"], created.served_by
        other = next(name for name in self.fleet.names if name != creator)
        old_pid = self.fleet.replicas[creator].pid

        await asyncio.to_thread(self.fleet.kill, creator)
        while_down = [await self.alice.call("add_item", {"basket_id": basket_id, "item": item,
                                                         "operation_key": new_key()})
                      for item in ("apple", "bread")]
        self.assertEqual([other, other], [call.served_by for call in while_down])
        counts = (await asyncio.to_thread(self.fleet.balancer_stats))["counts"][creator]
        self.assertGreaterEqual(counts["connect_failures"] + counts["after_send_failures"], 1)

        new_pid = (await asyncio.to_thread(self.fleet.restart, creator)).pid
        self.assertNotEqual(old_pid, new_pid)
        views = [await self.alice.call("view_basket", {"basket_id": basket_id}) for _ in range(2)]
        self.assertEqual({creator, other}, {call.served_by for call in views})
        self.assertIn(new_pid, {call.data["pid"] for call in views})
        for call in views:
            self.assertEqual(["apple", "bread"], call.data["items"])

        bob = await self.connect("local-bob")
        denied = [await bob.call("view_basket", {"basket_id": basket_id}) for _ in range(2)]
        self.assertEqual({creator, other}, {call.served_by for call in denied})
        self.assertTrue(all(call.result.is_error for call in denied))

    @with_clients
    async def test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate(self) -> None:
        basket_id = await self.new_basket("apple")
        key, trace_id = new_key(), secrets.token_hex(16)
        await asyncio.to_thread(self.fleet.arm_crash, key)

        call = await self.alice.call("add_item", {"basket_id": basket_id, "item": "cheese", "operation_key": key},
                                     trace_id=trace_id)
        await asyncio.to_thread(self.fleet.disarm)

        first, retry = call.attempts
        dead, survivor = first["replica"], retry["replica"]
        self.assertNotEqual(dead, survivor)
        self.assertEqual((INTERNAL_ERROR, 502), (first["error"], first["status"]))
        self.assertNotEqual(first["jsonrpc_id"], retry["jsonrpc_id"])
        self.assertEqual(70, await asyncio.to_thread(self.fleet.wait_exit, dead))
        self.assertTrue(call.data["replayed"])
        self.assertEqual(dead, call.data["committed_by"])
        self.assertEqual(["apple", "cheese"], call.data["items"])
        lost = [r for r in self.alice.recorder.records if r["status"] == 502]
        self.assertEqual([("after-send", dead)], [(r["upstream_error"], r["replica"]) for r in lost])

        committed = self.tool_events(dead, operation_key=key)
        replayed = self.tool_events(survivor, operation_key=key)
        self.assertEqual([("ok", first["jsonrpc_id"], first["span_id"])],
                         [(e["outcome"], e["jsonrpc_id"], e["parent_span_id"]) for e in committed])
        self.assertEqual([("replayed", retry["jsonrpc_id"], retry["span_id"])],
                         [(e["outcome"], e["jsonrpc_id"], e["parent_span_id"]) for e in replayed])
        self.assertTrue(any(e.get("event") == "crash_after_commit" for e in self.fleet.events(dead)))

        misuse = await self.alice.call("add_item", {"basket_id": basket_id, "item": "milk", "operation_key": key})
        self.assertTrue(misuse.result.is_error)
        self.assertIn("different request", misuse.text)
        final = await self.alice.call("view_basket", {"basket_id": basket_id})
        self.assertEqual(["apple", "cheese"], final.data["items"])

    @with_clients
    async def test_traceparent_correlates_spans_across_replicas(self) -> None:
        basket_id = await self.new_basket()
        trace_id = secrets.token_hex(16)

        views = [await self.alice.call("view_basket", {"basket_id": basket_id}, trace_id=trace_id)
                 for _ in range(2)]

        self.assertEqual({"A", "B"}, {call.served_by for call in views})
        client_spans = {call.attempts[-1]["span_id"] for call in views}
        self.assertEqual(2, len(client_spans))
        self.assertEqual({trace_id}, {call.data["trace_id"] for call in views})
        replica_spans = {(name, e["parent_span_id"]) for name in self.fleet.names
                         for e in self.tool_events(name, trace_id=trace_id)}
        self.assertEqual({(call.served_by, call.attempts[-1]["span_id"]) for call in views}, replica_spans)
        forwarded = {(e["upstream"], e["parent_span_id"]) for e in self.fleet.events("balancer")
                     if e.get("event") == "forward" and e.get("trace_id") == trace_id}
        self.assertEqual(replica_spans, forwarded)

        untraced = await self.alice.client.call_tool("view_basket", {"basket_id": basket_id},
                                                     meta={"traceparent": "not-a-traceparent"})
        self.assertNotEqual(trace_id, untraced.structured_content["trace_id"])
        self.assertEqual(32, len(untraced.structured_content["trace_id"]))

    @with_clients
    async def test_measures_cold_warm_latency_call_counts_and_store_ops(self) -> None:
        basket_id = await self.new_basket("apple", "bread")
        for _ in range(10):
            await self.alice.call("view_basket", {"basket_id": basket_id})

        records = self.alice.recorder.records
        startups = {str(p.pid): p.startup_ms for p in self.fleet.history}
        rows = latency_rows(records, startups)
        print("\nLocal loopback measurement (not a cloud latency):\n" + format_rows(rows))
        self.assertEqual({"A", "B"}, {row["replica"] for row in rows})
        for row in rows:
            self.assertGreater(row["cold_ms"], 0)
            self.assertGreater(row["warm_median_ms"], 0)
            self.assertGreater(row["startup_ms"], 0)

        served = Counter(r["replica"] for r in records)
        events = {name: store_ops(self.fleet.events(name)) for name in self.fleet.names}
        print(f"MCP requests per replica: {dict(sorted(served.items()))}; store operations: {events}")
        for name in self.fleet.names:
            stats = await asyncio.to_thread(self.fleet.stats, name)
            self.assertEqual(served[name], stats["mcp_requests"])
            self.assertEqual(events[name]["read_tx"], stats["store"]["read_tx"])
            self.assertEqual(events[name]["write_tx"], stats["store"]["write_tx"])
        self.assertEqual(3, sum(e["write_tx"] for e in events.values()))
        self.assertEqual(10, sum(e["read_tx"] for e in events.values()))

        usage = cost_estimate.usage_from_run(
            requests=len(records), replica_seconds=self.fleet.replica_seconds(),
            store_transactions=sum(e["read_tx"] + e["write_tx"] for e in events.values()),
            log_bytes=self.fleet.log_bytes())
        estimate = cost_estimate.estimate(usage)
        print(cost_estimate.format_estimate(estimate))
        self.assertEqual("ESTIMATE", estimate["label"])
        self.assertIsNone(estimate["total"])
        requests_line = next(line for line in estimate["lines"] if "requests" in line["meter"])
        self.assertEqual(len(records) / 1_000_000, requests_line["quantity"])


class PublicModeTest(unittest.TestCase):
    def run_public(self, *extra: str, **env: str) -> subprocess.CompletedProcess:
        clean = {k: v for k, v in os.environ.items() if not k.startswith("TWO_REPLICAS_")}
        with tempfile.TemporaryDirectory(prefix="two-replicas-", ignore_cleanup_errors=True) as workdir:
            return subprocess.run(
                [sys.executable, str(HERE / "server.py"), "--host", "0.0.0.0",
                 "--store", str(Path(workdir) / "baskets.sqlite3"), *extra],
                env={**clean, **env}, capture_output=True, text=True, timeout=120)

    def test_public_mode_refuses_fixture_credentials(self) -> None:
        missing = self.run_public()
        fixture = self.run_public(TWO_REPLICAS_TOKENS_JSON='{"local-alice": "alice"}',
                                  TWO_REPLICAS_ALLOWED_HOSTS="example.test")
        hooked = self.run_public("--crash-marker", "crash.txt",
                                 TWO_REPLICAS_TOKENS_JSON=f'{{"{secrets.token_urlsafe(32)}": "alice"}}',
                                 TWO_REPLICAS_ALLOWED_HOSTS="example.test")
        for result in (missing, fixture):
            self.assertNotEqual(0, result.returncode)
            self.assertIn("TWO_REPLICAS_TOKENS_JSON", result.stderr)
        self.assertNotEqual(0, hooked.returncode)
        self.assertIn("loopback-only test hook", hooked.stderr)
