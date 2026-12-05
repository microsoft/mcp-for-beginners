"""Capture one failure trace for each way a client waits on an MCP server.

Run it from this folder after installing the labs' requirements (mcp==2.3.0):

    python -W error capture_traces.py          # rerun the labs and rewrite the three fixtures
    python -W error capture_traces.py --check  # rerun the labs and compare with the fixtures

* Ask again later: the Tasks lab (05-AdvancedTopics/mcp-tasks) over in-memory
  Streamable HTTP, with a fake clock.
* Tell me when the catalog changes: the subscriptions lab
  (03-GettingStarted/19-subscriptions) with its listen stream cut off.
* Tell me how this request is going: the same subscriptions lab with the
  replies to a progress-reporting call and to a keyed write lost.

The labs' own server code handles every request. This script only relays,
records, and injects the failure. Each scenario runs in its own Python process,
because both labs ship modules named `server.py` and `client.py`.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import subprocess
import sys
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from importlib.metadata import version
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TASKS_LAB = ROOT / "05-AdvancedTopics" / "mcp-tasks" / "solution" / "python"
SUBSCRIPTIONS_LAB = ROOT / "03-GettingStarted" / "19-subscriptions" / "solution" / "python"
SPEC = "2026-07-28"
FIXTURES = {
    "tasks": HERE / "tasks-ask-again-later.json",
    "subscriptions": HERE / "subscriptions-catalog-changes.json",
    "progress": HERE / "progress-request-status.json",
}
LOST_REPLY_TIMEOUT_SECONDS = 1
EVENT_TIMEOUT_SECONDS = 5

Event = dict[str, Any]


class Trace:
    """An ordered list of wire messages and the client app's observations."""

    def __init__(self) -> None:
        self.events: list[Event] = []

    def add(self, conn: str, side: str, **fields: Any) -> None:
        self.events.append({"seq": len(self.events) + 1, "conn": conn, "from": side, **fields})

    def observe(self, conn: str, what: str, **details: Any) -> None:
        """Record what the application saw. These lines aren't on the wire."""
        self.add(conn, "client-app", observed=what, **details)

    def lab(self, what: str) -> None:
        """Record a step the lab harness took, such as advancing the fake clock."""
        self.add("lab", "harness", action=what)


# ---------------------------------------------------------------------------
# Ask again later: Tasks over in-memory Streamable HTTP
# ---------------------------------------------------------------------------


class CallerLog:
    """Stands in for the list `wire_trace.RecordingTransport` appends to, and tags the caller."""

    def __init__(self, trace: Trace, caller: str) -> None:
        self._trace = trace
        self._caller = caller

    def append(self, exchange: dict[str, Any]) -> None:
        # RecordingTransport keeps only Mcp-Protocol-Version, Mcp-Method, and Mcp-Name.
        request, response = exchange["request"], exchange["response"]
        self._trace.add(self._caller, "client", headers=request["headers"], message=request["body"])
        self._trace.add(self._caller, "server", http_status=response["status"], message=response["body"])


def mask_task_ids(events: list[Event]) -> list[Event]:
    """Replace server-generated task IDs with `<taskId>` so two captures compare equal."""
    text = json.dumps(events)
    for event in events:
        if event["from"] != "server":
            continue
        result = event["message"].get("result") or {}
        if isinstance(result.get("taskId"), str):
            text = text.replace(result["taskId"], "<taskId>")
    return json.loads(text)


async def capture_tasks() -> dict[str, Any]:
    sys.path.insert(0, str(TASKS_LAB))
    from client import TaskClient, TasksClientExtension, approve
    from mcp import MCPError
    from server import REPORT_TOOL, TaskStore
    from wire_trace import FakeClock, connect, serve

    trace = Trace()
    clock = FakeClock()
    store = TaskStore()

    def tasks_client(session: Any) -> Any:
        return TaskClient(session, sleep=clock.sleep, answer=approve, rand=lambda: 0.0)

    def extension() -> Any:
        return TasksClientExtension(sleep=clock.sleep, answer=approve, rand=lambda: 0.0)

    try:
        async with serve(store, clock) as app:
            async with connect(app, token="alice-token", extensions=[extension()], log=CallerLog(trace, "alice")) as alice:
                handle = await alice.session.call_tool(REPORT_TOOL, {"topic": "quarterly incidents"}, allow_claimed=True)
                trace.observe("alice", "task handle", status=handle.status)
                async with connect(app, token="bob-token", extensions=[extension()], log=CallerLog(trace, "bob")) as bob:
                    try:
                        await tasks_client(bob.session).get(handle.task_id)
                    except MCPError as error:
                        trace.observe("bob", "MCPError", code=error.code, error=error.message)
                owner = tasks_client(alice.session)
                await owner.cancel(handle.task_id)
                trace.observe("alice", "cancel acknowledged")
                state = await owner.get(handle.task_id)
                trace.observe("alice", "task status", status=state.status)
                clock.advance(1_000)
                trace.lab("advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel")
                state = await owner.get(handle.task_id)
                trace.observe("alice", "task status", status=state.status)
    finally:
        store.close()

    return {
        "pattern": "Ask again later",
        "mechanism": "Tasks extension io.modelcontextprotocol/tasks (Beta, opt-in): tasks/get, tasks/cancel",
        "protocolVersion": SPEC,
        "sdk": f"mcp=={version('mcp')}",
        "lab": "05-AdvancedTopics/mcp-tasks/solution/python",
        "transport": "Streamable HTTP in memory (httpx2.ASGITransport, stateless, JSON responses); "
        "each line pair is one POST and its HTTP response",
        "failure": "Another caller presents the handle, then the owner gives up. The handle isn't a credential, "
        "and a cancel acknowledgement isn't the end of the work.",
        "masking": "Server-generated task IDs are replaced with <taskId>. Only the Mcp-Protocol-Version, "
        "Mcp-Method, and Mcp-Name request headers are kept; Authorization is never recorded. "
        "Timestamps come from the lab's fake clock.",
        "events": mask_task_ids(trace.events),
    }


# ---------------------------------------------------------------------------
# Subscriptions and progress: the task board lab over SDK memory streams
# ---------------------------------------------------------------------------

Matcher = Callable[[dict[str, Any]], bool]


@asynccontextmanager
async def recording_relay(
    server: Any,
    trace: Trace,
    conn: str,
    *,
    drop_responses_to: list[Matcher] | None = None,
    sever: asyncio.Event | None = None,
) -> AsyncIterator[Any]:
    """Relay JSON-RPC between a client and `server` and record every message.

    Modeled on the lab's `wire_recorder.recording_relay`, with two failure switches:

    * Each matcher in `drop_responses_to` loses the response to the first request it
      matches. The server still handles the request; the client never gets the reply.
    * Setting `sever` closes the server-to-client direction, like a dropped
      connection, without a `subscriptions/listen` result.
    """
    import anyio
    from mcp.shared.memory import create_client_server_memory_streams
    from mcp.shared.message import SessionMessage

    pending_matchers = list(drop_responses_to or [])
    pending_drop: set[Any] = set()
    severed = False

    def to_json(item: Any) -> dict[str, Any]:
        return item.message.model_dump(mode="json", by_alias=True, exclude_none=True)

    async with (
        create_client_server_memory_streams() as (client_side, relay_client_side),
        create_client_server_memory_streams() as (relay_server_side, server_side),
    ):
        from_client, to_client = relay_client_side
        from_server, to_server = relay_server_side

        async def client_to_server() -> None:
            async for item in from_client:
                if isinstance(item, SessionMessage):
                    message = to_json(item)
                    trace.add(conn, "client", message=message)
                    if "method" in message and "id" in message:
                        for matcher in pending_matchers:
                            if matcher(message):
                                pending_drop.add(message["id"])
                                pending_matchers.remove(matcher)
                                break
                await to_server.send(item)

        async def server_to_client() -> None:
            async for item in from_server:
                if isinstance(item, SessionMessage):
                    message = to_json(item)
                    if severed:
                        trace.add(conn, "server", message=message, undelivered=True)
                        continue
                    if "method" not in message and message.get("id") in pending_drop:
                        pending_drop.discard(message["id"])
                        trace.add(conn, "server", message=message, dropped=True)
                        continue
                    trace.add(conn, "server", message=message)
                if not severed:
                    await to_client.send(item)

        async def cut_connection() -> None:
            nonlocal severed
            assert sever is not None
            await sever.wait()
            severed = True
            trace.add(conn, "transport", event="server-to-client stream closed before any subscriptions/listen result")
            await to_client.aclose()

        async with anyio.create_task_group() as tasks:
            tasks.start_soon(server.run, *server_side, server.create_initialization_options())
            tasks.start_soon(client_to_server)
            tasks.start_soon(server_to_client)
            if sever is not None:
                tasks.start_soon(cut_connection)
            try:
                yield client_side
            finally:
                tasks.cancel_scope.cancel()


def board_revision(result: Any) -> int:
    return json.loads(result.contents[0].text)["revision"]


async def capture_subscriptions() -> dict[str, Any]:
    sys.path.insert(0, str(SUBSCRIPTIONS_LAB))
    from mcp import Client
    from mcp.client.subscriptions import SubscriptionLost
    from server import BOARD_URI, Board, build_server

    trace = Trace()
    board = Board()
    server = build_server(board)
    sever = asyncio.Event()

    relay = recording_relay(server, trace, "A", sever=sever)
    async with Client(relay, mode=SPEC, read_timeout_seconds=EVENT_TIMEOUT_SECONDS) as first_client:
        async with first_client.listen(resource_subscriptions=[BOARD_URI]) as first:
            trace.observe("A", "listen acknowledged", subscription_id=first.subscription_id)
            revision = board_revision(await first_client.read_resource(BOARD_URI))
            trace.observe("A", "board read", revision=revision)
            sever.set()
            try:
                await asyncio.wait_for(anext(first), EVENT_TIMEOUT_SECONDS)
            except SubscriptionLost as error:
                trace.observe("A", "SubscriptionLost", detail=str(error))

    async with Client(recording_relay(server, trace, "writer"), mode=SPEC) as writer:
        result = await writer.call_tool("add_task", {"title": "Missed during disconnect"})
        trace.observe("writer", "tool result", text=result.content[0].text)

    relay = recording_relay(server, trace, "B")
    async with Client(relay, mode=SPEC, read_timeout_seconds=EVENT_TIMEOUT_SECONDS) as recovered:
        async with recovered.listen(resource_subscriptions=[BOARD_URI]) as second:
            trace.observe("B", "listen acknowledged", subscription_id=second.subscription_id)
            revision = board_revision(await recovered.read_resource(BOARD_URI, cache_mode="refresh"))
            trace.observe("B", "board read", revision=revision)
            await recovered.call_tool("drain_subscriptions", {})
            async with asyncio.timeout(EVENT_TIMEOUT_SECONDS):
                replayed = [type(event).__name__ async for event in second]
            trace.observe("B", "events before the graceful close", events=replayed)

    return {
        "pattern": "Tell me when the catalog changes",
        "mechanism": "subscriptions/listen (core in 2026-07-28) with a resourceSubscriptions filter",
        "protocolVersion": SPEC,
        "sdk": f"mcp=={version('mcp')}",
        "lab": "03-GettingStarted/19-subscriptions/solution/python",
        "transport": "Official SDK in-memory JSON-RPC streams (the same message flow as stdio). "
        "A, writer, and B are three separate client connections to one server and board.",
        "failure": "Connection A's listen stream ends without a result. A write lands while no stream is open. "
        "The new listen stream gets a new ID and acknowledgement but no replay, so the client re-reads.",
        "masking": "None. Request IDs are the SDK's own.",
        "events": trace.events,
    }


async def capture_progress() -> dict[str, Any]:
    sys.path.insert(0, str(SUBSCRIPTIONS_LAB))
    from mcp import Client, MCPError
    from server import BOARD_URI, Board, build_server

    def tool_call(name: str) -> Matcher:
        return lambda message: message["method"] == "tools/call" and message["params"]["name"] == name

    trace = Trace()
    board = Board()
    relay = recording_relay(
        build_server(board), trace, "C", drop_responses_to=[tool_call("import_tasks"), tool_call("add_task")],
    )

    async def on_progress(done: float, total: float | None, message: str | None) -> None:
        trace.observe("C", "progress", progress=done, total=total, text=message)

    async with Client(relay, mode=SPEC) as client:
        async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
            try:
                await client.call_tool(
                    "import_tasks", {"titles": ["Plan", "Build"]},
                    progress_callback=on_progress, read_timeout_seconds=LOST_REPLY_TIMEOUT_SECONDS,
                )
            except MCPError as error:
                trace.observe("C", "MCPError", code=error.code, error=error.message)
            # import_tasks has no operation key, so read the board before deciding to retry.
            revision = board_revision(await client.read_resource(BOARD_URI, cache_mode="refresh"))
            trace.observe("C", "board read", revision=revision)

            arguments = {"title": "Ship", "operation_key": "op-ship-0001"}
            try:
                await client.call_tool("add_task", arguments, read_timeout_seconds=LOST_REPLY_TIMEOUT_SECONDS)
            except MCPError as error:
                trace.observe("C", "MCPError", code=error.code, error=error.message)
            retried = await client.call_tool("add_task", arguments)
            trace.observe("C", "tool result", text=retried.content[0].text)

            await client.call_tool("drain_subscriptions", {})
            async with asyncio.timeout(EVENT_TIMEOUT_SECONDS):
                events = [type(event).__name__ async for event in stream]
            trace.observe("C", "events before the graceful close", events=events)
    trace.observe("C", "board state", tasks=board.tasks)

    return {
        "pattern": "Tell me how this request is going",
        "mechanism": "notifications/progress on the request's own response stream (core in 2026-07-28)",
        "protocolVersion": SPEC,
        "sdk": f"mcp=={version('mcp')}",
        "lab": "03-GettingStarted/19-subscriptions/solution/python",
        "transport": "Official SDK in-memory JSON-RPC streams (the same message flow as stdio). On Streamable "
        "HTTP the progress notifications would travel on the tools/call POST's SSE response stream.",
        "failure": "The reply to a progress-reporting call is lost after the work finished, and so is the reply "
        "to a keyed write. Nothing replays them: the client reconciles by reading, and retries the keyed write "
        "as a new request with a new ID.",
        "masking": "None. Request IDs are the SDK's own.",
        "events": trace.events,
    }


SCENARIOS = {"tasks": capture_tasks, "subscriptions": capture_subscriptions, "progress": capture_progress}


def run_scenario(name: str) -> dict[str, Any]:
    """Run one scenario in a fresh interpreter with the same warning options.

    `-B` keeps the run from writing bytecode caches into the lab folders.
    """
    warnings = (f"-W{option}" for option in sys.warnoptions)
    command = [sys.executable, "-B", *warnings, str(Path(__file__)), "--scenario", name]
    completed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", cwd=HERE, check=False)
    if completed.returncode != 0:
        sys.exit(f"Scenario {name} failed:\n{completed.stderr}")
    return json.loads(completed.stdout)


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture or check the three failure traces.")
    parser.add_argument("--check", action="store_true", help="rerun the labs and compare with the saved fixtures")
    parser.add_argument("--scenario", choices=sorted(SCENARIOS), help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.scenario:
        sys.stdout.write(json.dumps(asyncio.run(SCENARIOS[args.scenario]())))
        return

    mismatched: list[str] = []
    for name, path in FIXTURES.items():
        trace = run_scenario(name)
        if args.check:
            if json.loads(path.read_text(encoding="utf-8")) != trace:
                mismatched.append(path.name)
            continue
        path.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {path.name}: {len(trace['events'])} events")
    if mismatched:
        sys.exit("A fresh capture differs from: " + ", ".join(mismatched))
    if args.check:
        print(f"Checked {len(FIXTURES)} fixtures: a fresh capture of each lab matches.")


if __name__ == "__main__":
    main()
