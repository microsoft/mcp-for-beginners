"""Call the same MCP tools through a round-robin balancer, then measure each replica process.

    python client.py --launch            # start two local replicas, a balancer, and run the scenario
    python client.py --url https://...   # measure an endpoint you deployed (needs TWO_REPLICAS_TOKEN;
                                         # set TWO_REPLICAS_BOB_TOKEN too to check the denial)
"""

import argparse
import asyncio
from collections import Counter
import contextlib
from dataclasses import dataclass
import json
import os
from pathlib import Path
import random
import secrets
import statistics
import tempfile
import time

import httpx2
from mcp import Client, MCPError
from mcp.client.streamable_http import streamable_http_client
from mcp.types import CONNECTION_CLOSED, INTERNAL_ERROR, CallToolResult, DiscoverResult

import cost_estimate

VERSION = "2026-07-28"
READ_ONLY = {"view_basket"}
RETRYABLE = {INTERNAL_ERROR, CONNECTION_CLOSED}


class RecordingTransport(httpx2.AsyncBaseTransport):
    """Record which replica answered each MCP POST and how long its response headers took."""

    def __init__(self) -> None:
        self.inner = httpx2.AsyncHTTPTransport()
        self.records: list[dict] = []

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        try:
            body = json.loads(request.content)
        except (ValueError, httpx2.RequestNotRead):
            body = {}
        started = time.perf_counter()
        response = await self.inner.handle_async_request(request)
        self.records.append({
            "jsonrpc_id": str(body.get("id")) if isinstance(body, dict) else None,
            "method": request.headers.get("mcp-method"),
            "name": request.headers.get("mcp-name"),
            "status": response.status_code,
            "replica": response.headers.get("x-replica"),
            "pid": response.headers.get("x-replica-pid"),
            "upstream_error": response.headers.get("x-upstream-error"),
            "session_header": "mcp-session-id" in response.headers,
            "ms": round((time.perf_counter() - started) * 1000, 3),
            "at": started,
        })
        return response

    async def aclose(self) -> None:
        await self.inner.aclose()


@dataclass
class Call:
    tool: str
    result: CallToolResult
    attempts: list[dict]

    @property
    def data(self) -> dict:
        return self.result.structured_content or {}

    @property
    def text(self) -> str:
        return " ".join(getattr(block, "text", "") for block in self.result.content)

    @property
    def served_by(self) -> str | None:
        return self.attempts[-1]["replica"]


class BalancedClient:
    """One SDK Client pointed at the balancer URL. Nothing in it is pinned to a replica."""

    def __init__(self, url: str, token: str) -> None:
        self.url, self.token = url, token
        self.recorder = RecordingTransport()

    async def __aenter__(self) -> "BalancedClient":
        self._stack = contextlib.AsyncExitStack()
        try:
            http = await self._stack.enter_async_context(httpx2.AsyncClient(
                transport=self.recorder, headers={"Authorization": f"Bearer {self.token}"},
                trust_env=False, timeout=30.0))
            self.client = await self._stack.enter_async_context(
                Client(streamable_http_client(self.url, http_client=http), mode=VERSION, cache=None))
            discovery = DiscoverResult.model_validate(await self.client.session.send_discover(VERSION))
            if VERSION not in discovery.supported_versions:
                raise RuntimeError("No compatible modern version; no legacy fallback")
            self.client.session.adopt(discovery)
            # List once up front, so call_tool never sends a hidden tools/list to fetch output schemas.
            await self.client.list_tools()
        except BaseException:
            await self._stack.aclose()
            raise
        return self

    async def __aexit__(self, *exc) -> None:
        await self._stack.aclose()

    async def call(self, tool: str, arguments: dict, *, trace_id: str | None = None, attempts: int = 3) -> Call:
        """Call a tool. Retry only read-only tools or calls that carry an operation key.

        Each retry goes through the same Client, so it gets a new JSON-RPC id. The operation key,
        not the JSON-RPC id, is what lets the server recognize the repeat.
        """
        safe_to_retry = tool in READ_ONLY or "operation_key" in arguments
        trace_id = trace_id or secrets.token_hex(16)
        tries: list[dict] = []
        for attempt in range(1, attempts + 1):
            span_id = secrets.token_hex(8)
            mark = len(self.recorder.records)
            try:
                result = await self.client.call_tool(
                    tool, arguments, meta={"traceparent": f"00-{trace_id}-{span_id}-01"})
            except MCPError as error:
                tries.append(self._attempt(mark, span_id, error.error.code))
                if not safe_to_retry or error.error.code not in RETRYABLE or attempt == attempts:
                    raise
                await asyncio.sleep(min(0.05 * 2 ** attempt, 0.5) * random.uniform(0.5, 1.0))
                continue
            tries.append(self._attempt(mark, span_id, None))
            return Call(tool, result, tries)
        raise AssertionError("unreachable")

    def _attempt(self, mark: int, span_id: str, error: int | None) -> dict:
        sent = [r for r in self.recorder.records[mark:] if r["method"] == "tools/call"]
        last = sent[-1] if sent else {}
        return {"span_id": span_id, "error": error, "jsonrpc_id": last.get("jsonrpc_id"),
                "replica": last.get("replica"), "pid": last.get("pid"), "status": last.get("status")}


def new_key() -> str:
    return secrets.token_urlsafe(12)


def latency_rows(records: list[dict], startup_ms: dict[str, float] | None = None) -> list[dict]:
    """Cold = first MCP request each replica process served. Warm = median of the rest."""
    groups: dict[tuple[str, str], list[dict]] = {}
    for record in sorted(records, key=lambda r: r["at"]):
        if record["pid"] is not None:  # skip responses the balancer generated itself
            groups.setdefault((record["replica"], record["pid"]), []).append(record)
    rows = []
    for (replica, pid), served in groups.items():
        warm = [r["ms"] for r in served[1:]]
        rows.append({"replica": replica, "pid": pid, "requests": len(served), "cold_method": served[0]["method"],
                     "cold_ms": served[0]["ms"], "warm_median_ms": statistics.median(warm) if warm else None,
                     "warm_n": len(warm), "startup_ms": (startup_ms or {}).get(pid)})
    return rows


def format_rows(rows: list[dict]) -> str:
    lines = [f"{'replica':8} {'pid':>7} {'requests':>8} {'startup ms':>10} {'cold ms':>8} {'warm p50 ms':>11}"
             f"  cold request"]
    for row in rows:
        startup = "-" if row["startup_ms"] is None else f"{row['startup_ms']:.0f}"
        warm = "-" if row["warm_median_ms"] is None else f"{row['warm_median_ms']:.1f}"
        lines.append(f"{row['replica']:8} {row['pid']:>7} {row['requests']:>8} {startup:>10} "
                     f"{row['cold_ms']:>8.1f} {warm:>11}  {row['cold_method']}")
    return "\n".join(lines)


def store_ops(events: list[dict]) -> dict[str, int]:
    """Sum the store work each tool call logged. Survives a process restart, unlike /stats."""
    calls = [e for e in events if e.get("event") == "tool_call"]
    return {"tool_calls": len(calls),
            "read_tx": sum(e["store_read_tx"] for e in calls),
            "write_tx": sum(e["store_write_tx"] for e in calls),
            "statements": sum(e["store_statements"] for e in calls)}


def show(step: str, call: Call) -> None:
    trail = " -> ".join(f"{a['replica']}#{a['jsonrpc_id']}:{a['status']}" for a in call.attempts)
    if call.result.is_error:
        print(f"{step:34} {'denied':11} [{trail}] {call.text}")
    else:
        status = "ok replayed" if call.data["replayed"] else "ok"
        print(f"{step:34} {status:11} [{trail}] items={call.data['items']}")


async def launch_scenario(prices: dict | None, warm_calls: int, usage_out: Path | None = None) -> None:
    from fleet import Fleet

    with tempfile.TemporaryDirectory(prefix="two-replicas-", ignore_cleanup_errors=True) as workdir:
        fleet = await asyncio.to_thread(Fleet(Path(workdir)).start)
        try:
            print(f"Started replicas A (pid {fleet.replicas['A'].pid}) and B (pid {fleet.replicas['B'].pid}) "
                  f"sharing {Path(fleet.store).name}; balancer at {fleet.mcp_url}")
            async with BalancedClient(fleet.mcp_url, "local-alice") as alice, \
                    BalancedClient(fleet.mcp_url, "local-bob") as bob:
                basket = await alice.call("create_basket", {"operation_key": new_key()})
                show("alice create_basket", basket)
                basket_id = basket.data["basket_id"]
                show("alice add apple", await alice.call(
                    "add_item", {"basket_id": basket_id, "item": "apple", "operation_key": new_key()}))
                for _ in range(2):
                    show("bob view alice's basket", await bob.call("view_basket", {"basket_id": basket_id}))

                old_pid = fleet.replicas["A"].pid
                code = await asyncio.to_thread(fleet.kill, "A")
                print(f"Recycled A: killed pid {old_pid} (exit {code})")
                for item in ("bread", "milk"):
                    show(f"alice add {item} while A is down", await alice.call(
                        "add_item", {"basket_id": basket_id, "item": item, "operation_key": new_key()}))
                restarted = await asyncio.to_thread(fleet.restart, "A")
                print(f"Restarted A as pid {restarted.pid} on a new port")
                for _ in range(2):
                    show("alice view after restart", await alice.call("view_basket", {"basket_id": basket_id}))

                key, trace_id = new_key(), secrets.token_hex(16)
                await asyncio.to_thread(fleet.arm_crash, key)
                crash = await alice.call("add_item", {"basket_id": basket_id, "item": "cheese", "operation_key": key},
                                         trace_id=trace_id)
                show("alice add cheese (crash, retry)", crash)
                dead = crash.attempts[0]["replica"]
                print(f"Replica {dead} exited with code {await asyncio.to_thread(fleet.wait_exit, dead)} "
                      f"after committing; the retry was replayed by {crash.served_by}")
                await asyncio.to_thread(fleet.disarm)
                await asyncio.to_thread(fleet.restart, dead)
                spans = [(name, e["jsonrpc_id"], e["parent_span_id"], e["outcome"])
                         for name in fleet.names for e in fleet.events(name)
                         if e.get("event") == "tool_call" and e.get("trace_id") == trace_id]
                print(f"Trace {trace_id} in replica logs: {spans}")
                for _ in range(warm_calls):
                    await alice.call("view_basket", {"basket_id": basket_id})
                final = await alice.call("view_basket", {"basket_id": basket_id})
                print(f"Final items: {final.data['items']}")

            records = alice.recorder.records + bob.recorder.records
            startups = {str(p.pid): p.startup_ms for p in fleet.history}
            print("\nPer replica process (local loopback measurement, not a cloud latency):")
            print(format_rows(latency_rows(records, startups)))
            served = Counter(r["replica"] for r in records if r["pid"] is not None)
            print(f"MCP requests per replica (both callers): {dict(sorted(served.items()))}")
            ops = {name: store_ops(fleet.events(name)) for name in fleet.names}
            print(f"Store operations per replica: {ops}")
            usage = cost_estimate.usage_from_run(
                requests=len(records), replica_seconds=fleet.replica_seconds(),
                store_transactions=sum(o["read_tx"] + o["write_tx"] for o in ops.values()),
                log_bytes=fleet.log_bytes())
            if usage_out:
                usage_out.write_text(json.dumps(usage, indent=2), encoding="utf-8")
            print("\n" + cost_estimate.format_estimate(cost_estimate.estimate(usage, prices)))
        finally:
            await asyncio.to_thread(fleet.close)


async def remote_scenario(url: str, warm_calls: int) -> None:
    token = os.environ.get("TWO_REPLICAS_TOKEN")
    if not token:
        raise SystemExit("Set TWO_REPLICAS_TOKEN to one of the tokens you deployed")
    async with BalancedClient(url, token) as caller:
        basket = await caller.call("create_basket", {"operation_key": new_key()})
        show("create_basket", basket)
        show("add apple", await caller.call(
            "add_item", {"basket_id": basket.data["basket_id"], "item": "apple", "operation_key": new_key()}))
        for _ in range(warm_calls):
            await caller.call("view_basket", {"basket_id": basket.data["basket_id"]})
        if other := os.environ.get("TWO_REPLICAS_BOB_TOKEN"):
            async with BalancedClient(url, other) as bob:
                show("other principal views basket", await bob.call(
                    "view_basket", {"basket_id": basket.data["basket_id"]}))
    print(format_rows(latency_rows(caller.recorder.records)))
    print("Replica names come from CONTAINER_APP_REPLICA_NAME. Store and log counts: query Log Analytics.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--launch", action="store_true", help="Run two local replicas and a balancer")
    target.add_argument("--url", help="Deployed MCP endpoint, for example https://<app>/mcp")
    parser.add_argument("--warm-calls", type=int, default=20)
    parser.add_argument("--prices", type=Path, help="Prices JSON; see prices.example.json")
    parser.add_argument("--usage-out", type=Path, help="With --launch, save measured counts for cost_estimate.py")
    options = parser.parse_args()
    if options.launch:
        loaded = json.loads(options.prices.read_text(encoding="utf-8")) if options.prices else None
        asyncio.run(launch_scenario(loaded, options.warm_calls, options.usage_out))
    else:
        asyncio.run(remote_scenario(options.url, options.warm_calls))
