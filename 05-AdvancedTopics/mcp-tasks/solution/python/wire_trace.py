"""Run the Tasks lab over Streamable HTTP in memory, record the wire, and check it.

TEACHING FIXTURE. The HTTP app runs inside this process through
`httpx2.ASGITransport`, so nothing listens on a port. Two fixed bearer tokens
stand in for real OAuth: `alice-token` and `bob-token`.

    python wire_trace.py          # capture and rewrite fixtures/wire-trace-2026-07-28.json
    python wire_trace.py --check  # verify the committed fixture
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from collections.abc import AsyncIterator, Sequence
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any

import httpx2
from mcp import Client
from mcp.client import ClientExtension
from mcp.client.streamable_http import streamable_http_client
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from starlette.applications import Starlette

from client import TaskClient, TasksClientExtension, approve
from server import REPORT_TOOL, SPEC, Clock, TaskStore, build_server

HERE = Path(__file__).resolve().parent
FIXTURE = HERE / "fixtures" / f"wire-trace-{SPEC}.json"
BASE_URL = "http://127.0.0.1:8000"
RESOURCE = BASE_URL + "/mcp"
ISSUER = "https://auth.example.com"
TOKENS = {"alice-token": "alice", "bob-token": "bob"}
PROTOCOL_VERSION_KEY = "io.modelcontextprotocol/protocolVersion"
# Only these headers are recorded. Authorization is never written to the fixture.
RECORDED_HEADERS = ("mcp-protocol-version", "mcp-method", "mcp-name")


class FakeClock:
    """A clock that moves only when a test or the poll loop tells it to."""

    def __init__(self, start: datetime = datetime(2026, 7, 28, tzinfo=UTC)) -> None:
        self.now_ms = int(start.timestamp() * 1_000)
        self.slept: list[float] = []

    def __call__(self) -> int:
        return self.now_ms

    def advance(self, ms: int) -> None:
        self.now_ms += ms

    async def sleep(self, seconds: float) -> None:
        """Drop-in for `asyncio.sleep` that records the wait and advances time instantly."""
        self.slept.append(seconds)
        self.advance(round(seconds * 1_000))


class LabTokenVerifier:
    """Accept the two demo tokens. Real servers validate signed tokens from an authorization server."""

    async def verify_token(self, token: str) -> AccessToken | None:
        subject = TOKENS.get(token)
        if subject is None:
            return None
        return AccessToken(
            token=token, client_id="tasks-lab", scopes=[], resource=RESOURCE, subject=subject, claims={"iss": ISSUER}
        )


class RecordingTransport(httpx2.AsyncBaseTransport):
    """Pass requests to the in-memory app and keep a copy of each exchange."""

    def __init__(self, app: Starlette, log: list[dict[str, Any]]) -> None:
        self._inner = httpx2.ASGITransport(app=app)
        self._log = log

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        sent = await request.aread()
        response = await self._inner.handle_async_request(request)
        received = await response.aread()
        self._log.append(
            {
                "request": {
                    "headers": {name: request.headers[name] for name in RECORDED_HEADERS if name in request.headers},
                    "body": json.loads(sent) if sent else None,
                },
                "response": {"status": response.status_code, "body": json.loads(received) if received else None},
            }
        )
        return httpx2.Response(response.status_code, headers=response.headers, content=received, request=request)


@asynccontextmanager
async def serve(store: TaskStore, clock: Clock) -> AsyncIterator[Starlette]:
    """Start one server instance (one "process") over a task store."""
    server = build_server(
        store,
        clock=clock,
        log_level="WARNING",
        token_verifier=LabTokenVerifier(),
        auth=AuthSettings(
            issuer_url=ISSUER, resource_server_url=RESOURCE, required_scopes=[], validate_token_resource=True
        ),
    )
    app = server.streamable_http_app(stateless_http=True, json_response=True)
    async with app.router.lifespan_context(app):
        yield app


@asynccontextmanager
async def connect(
    app: Starlette,
    *,
    token: str,
    extensions: Sequence[ClientExtension] = (),
    log: list[dict[str, Any]] | None = None,
) -> AsyncIterator[Client]:
    """Open a fresh client, as a new client process would, with its own HTTP connection."""
    transport = RecordingTransport(app, [] if log is None else log)
    headers = {"Authorization": f"Bearer {token}"}
    async with httpx2.AsyncClient(transport=transport, base_url=BASE_URL, headers=headers) as http:
        transport_streams = streamable_http_client(RESOURCE, http_client=http)
        async with Client(transport_streams, mode="auto", extensions=list(extensions)) as client:
            yield client


def normalize(exchanges: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Replace random task IDs with `<taskId>` so two captures compare equal."""
    text = json.dumps(exchanges)
    for exchange in exchanges:
        result = (exchange["response"]["body"] or {}).get("result") or {}
        if isinstance(result.get("taskId"), str):
            text = text.replace(result["taskId"], "<taskId>")
    return json.loads(text)


def check_trace(exchanges: list[dict[str, Any]]) -> list[str]:
    """Return every problem found. An empty list means the trace proves a 2026-07-28 Tasks run."""
    problems: list[str] = []
    for index, exchange in enumerate(exchanges):
        body = exchange["request"]["body"] or {}
        method = body.get("method")
        params = body.get("params") or {}
        sent = params.get("_meta", {}).get(PROTOCOL_VERSION_KEY)
        if sent != SPEC:
            problems.append(f"#{index} {method}: _meta protocolVersion is {sent!r}, not {SPEC!r}")
        header = exchange["request"]["headers"].get("mcp-protocol-version")
        if header != sent:
            problems.append(f"#{index} {method}: MCP-Protocol-Version header {header!r} doesn't match _meta")
        if exchange["request"]["headers"].get("mcp-method") != method:
            problems.append(f"#{index} {method}: Mcp-Method header doesn't match the body")
        if str(method).startswith("tasks/") and exchange["request"]["headers"].get("mcp-name") != params.get("taskId"):
            problems.append(f"#{index} {method}: Mcp-Name header doesn't carry params.taskId")
    results = [(exchange["response"]["body"] or {}).get("result") or {} for exchange in exchanges]
    if not any(result.get("resultType") == "task" for result in results):
        problems.append("no tools/call returned resultType 'task'")
    if not any(result.get("status") == "completed" and "result" in result for result in results):
        problems.append("no tasks/get returned a completed task with its result")
    return problems


async def capture() -> dict[str, Any]:
    """Opt in, get a task, poll it, answer its input request, and poll to completion."""
    clock = FakeClock()
    store = TaskStore()
    log: list[dict[str, Any]] = []
    try:
        async with serve(store, clock) as app:
            async with connect(app, token="alice-token", extensions=[TasksClientExtension()], log=log) as client:
                arguments = {"topic": "quarterly incidents", "require_approval": True}
                handle = await client.session.call_tool(REPORT_TOOL, arguments, allow_claimed=True)
                # rand=0 removes jitter so the capture is the same every run.
                tasks = TaskClient(client.session, sleep=clock.sleep, answer=approve, rand=lambda: 0.0)
                await tasks.wait(handle)
    finally:
        store.close()
    return {
        "description": "Streamable HTTP exchanges for one opted-in Tasks run. Task IDs are replaced with <taskId>.",
        "protocolVersion": SPEC,
        "sdk": f"mcp=={version('mcp')}",
        "exchanges": normalize(log),
    }


def load_fixture(path: Path = FIXTURE) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture or check the Tasks lab wire trace.")
    parser.add_argument("--check", action="store_true", help="verify the committed fixture instead of rewriting it")
    args = parser.parse_args()
    trace = load_fixture() if args.check else asyncio.run(capture())
    problems = check_trace(trace["exchanges"])
    if problems:
        sys.exit("Trace check failed:\n  " + "\n  ".join(problems))
    if not args.check:
        FIXTURE.parent.mkdir(exist_ok=True)
        FIXTURE.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
    action = "Checked" if args.check else "Wrote"
    print(f"{action} {len(trace['exchanges'])} exchanges in {FIXTURE.relative_to(HERE)}: every request sent {SPEC}.")


if __name__ == "__main__":
    main()
