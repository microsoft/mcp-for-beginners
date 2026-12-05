"""Record JSON-RPC traffic as JSONL and check a subscription trace.

The JSONL format is language-neutral: one JSON object per line with
``seq``, ``from`` ("client" or "server") and the raw JSON-RPC ``message``.
Use it three ways:

* ``python wire_recorder.py --out trace.jsonl -- <server command>`` sits between
  any stdio client and any stdio server, in any language, and records both
  directions.
* ``python wire_recorder.py --check trace.jsonl`` checks that a recorded trace
  keeps the listen stream and a progress-reporting call apart.
* ``recording_relay(...)`` does the same in-process for tests, and can drop one
  response to simulate a lost reply.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import threading
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, BinaryIO

import anyio
from mcp.server import Server
from mcp.shared.memory import MessageStream, create_client_server_memory_streams
from mcp.shared.message import SessionMessage

SPEC = "2026-07-28"
PROTOCOL_VERSION_KEY = "io.modelcontextprotocol/protocolVersion"
SUBSCRIPTION_ID_KEY = "io.modelcontextprotocol/subscriptionId"
ACKNOWLEDGED = "notifications/subscriptions/acknowledged"

Record = dict[str, Any]
RequestMatcher = Callable[[dict[str, Any]], bool]


class TraceError(ValueError):
    """The trace doesn't show what the lesson claims."""


def to_json(message: SessionMessage) -> dict[str, Any]:
    """Return the raw JSON-RPC object exactly as it crosses the wire."""
    return message.message.model_dump(mode="json", by_alias=True, exclude_none=True)


@asynccontextmanager
async def recording_relay(
    server: Server,
    records: list[Record],
    drop_response_to: RequestMatcher | None = None,
) -> AsyncIterator[MessageStream]:
    """Relay messages between a client and ``server``, appending each to ``records``.

    If ``drop_response_to`` matches a client request, the server still handles it,
    but its response is recorded with ``"dropped": true`` and never delivered.
    Only the first matching request is affected.
    """
    pending_drop: set[Any] = set()
    dropped_once = False

    def record(side: str, message: dict[str, Any], dropped: bool = False) -> None:
        entry: Record = {"seq": len(records) + 1, "from": side, "message": message}
        if dropped:
            entry["dropped"] = True
        records.append(entry)

    async with (
        create_client_server_memory_streams() as (client_side, relay_client_side),
        create_client_server_memory_streams() as (relay_server_side, server_side),
    ):
        from_client, to_client = relay_client_side
        from_server, to_server = relay_server_side

        async def client_to_server() -> None:
            nonlocal dropped_once
            async for item in from_client:
                if isinstance(item, SessionMessage):
                    message = to_json(item)
                    record("client", message)
                    if (
                        drop_response_to is not None
                        and not dropped_once
                        and "method" in message
                        and "id" in message
                        and drop_response_to(message)
                    ):
                        pending_drop.add(message["id"])
                        dropped_once = True
                await to_server.send(item)

        async def server_to_client() -> None:
            async for item in from_server:
                if isinstance(item, SessionMessage):
                    message = to_json(item)
                    if "method" not in message and message.get("id") in pending_drop:
                        pending_drop.discard(message["id"])
                        record("server", message, dropped=True)
                        continue
                    record("server", message)
                await to_client.send(item)

        async with anyio.create_task_group() as tasks:
            tasks.start_soon(server.run, *server_side, server.create_initialization_options())
            tasks.start_soon(client_to_server)
            tasks.start_soon(server_to_client)
            try:
                yield client_side
            finally:
                tasks.cancel_scope.cancel()


def _meta(message: dict[str, Any]) -> dict[str, Any]:
    return (message.get("params") or {}).get("_meta") or {}


def check_trace(records: list[Record]) -> dict[str, Any]:
    """Check one listen stream and one progress-reporting call; return a summary.

    Raises ``TraceError`` naming the first broken rule.
    """
    messages = [(entry["from"], entry["message"]) for entry in records]
    requests = [m for side, m in messages if side == "client" and "method" in m and "id" in m]
    for request in requests:
        if request["method"] == "server/discover":
            continue
        version = _meta(request).get(PROTOCOL_VERSION_KEY)
        if version != SPEC:
            raise TraceError(
                f"request {request['id']} ({request['method']}) declares protocol {version!r}, not {SPEC}"
            )

    listens = [r for r in requests if r["method"] == "subscriptions/listen"]
    if not listens:
        raise TraceError("no subscriptions/listen request")
    listen_id = listens[0]["id"]

    acks = [m for side, m in messages if side == "server" and m.get("method") == ACKNOWLEDGED]
    if not acks:
        raise TraceError("the listen stream was never acknowledged")
    subscription_id = _meta(acks[0]).get(SUBSCRIPTION_ID_KEY)
    if not subscription_id:
        raise TraceError("the acknowledgement carries no subscription ID")

    updates = [
        m for side, m in messages
        if side == "server" and m.get("method") == "notifications/resources/updated"
    ]
    if not updates:
        raise TraceError("no resource update reached the client")
    for update in updates:
        if _meta(update).get(SUBSCRIPTION_ID_KEY) != subscription_id:
            raise TraceError("a resource update is not correlated with the acknowledged subscription")

    calls = [r for r in requests if r["method"] == "tools/call" and "progressToken" in _meta(r)]
    if not calls:
        raise TraceError("no tools/call asked for progress")
    call = calls[0]
    if call["id"] == listen_id:
        raise TraceError("the call reused the listen request ID")
    token = _meta(call)["progressToken"]
    progress = [
        m for side, m in messages
        if side == "server"
        and m.get("method") == "notifications/progress"
        and (m.get("params") or {}).get("progressToken") == token
    ]
    if not progress:
        raise TraceError("the call reported no progress")
    if any(SUBSCRIPTION_ID_KEY in _meta(m) for m in progress):
        raise TraceError("progress leaked onto the listen stream")
    if not any(side == "server" and m.get("id") == call["id"] and "result" in m for side, m in messages):
        raise TraceError("the call never returned a result")

    return {
        "protocol_version": SPEC,
        "listen_request_id": listen_id,
        "subscription_id": subscription_id,
        "updates": len(updates),
        "call_request_id": call["id"],
        "progress_notifications": len(progress),
    }


def read_trace(path: Path) -> list[Record]:
    """Load a JSONL trace."""
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _pump(source: BinaryIO, sink: BinaryIO, side: str, log: BinaryIO, lock: threading.Lock,
          counter: list[int]) -> None:
    for line in iter(source.readline, b""):
        sink.write(line)
        sink.flush()
        if line.strip():
            with lock:
                counter[0] += 1
                entry = {"seq": counter[0], "from": side, "message": json.loads(line)}
                log.write(json.dumps(entry, separators=(",", ":")).encode("utf-8") + b"\n")
                log.flush()
    if side == "client":
        sink.close()


def proxy(command: list[str], out: Path) -> int:
    """Run ``command`` as a stdio server and record every line in both directions."""
    child = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    lock = threading.Lock()
    counter = [0]
    with out.open("wb") as log:
        upstream = threading.Thread(
            target=_pump, args=(sys.stdin.buffer, child.stdin, "client", log, lock, counter),
            daemon=True,
        )
        upstream.start()
        _pump(child.stdout, sys.stdout.buffer, "server", log, lock, counter)
    return child.wait()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, help="record a stdio session to this JSONL file")
    parser.add_argument("--check", type=Path, help="check a recorded JSONL trace")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- server command to run")
    args = parser.parse_args()
    if args.check:
        try:
            summary = check_trace(read_trace(args.check))
        except TraceError as error:
            print(f"TRACE FAILED: {error}", file=sys.stderr)
            return 1
        print(json.dumps(summary, indent=2))
        return 0
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not args.out or not command:
        parser.error("use --check TRACE, or --out TRACE -- <server command>")
    return proxy(command, args.out)


if __name__ == "__main__":
    raise SystemExit(main())
