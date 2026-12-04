"""Observe JSON-RPC on the actual official SDK stdio transport."""

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from queue import Empty, Queue
from threading import Thread

import pytest

ROOT = Path(__file__).resolve().parents[1]
META = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientInfo": {"name": "retail-tests", "version": "1.0"},
    "io.modelcontextprotocol/clientCapabilities": {},
}


@pytest.fixture
def wire():
    process = subprocess.Popen(
        [sys.executable, str(ROOT / "tests" / "stdio_server.py")],
        cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    messages = Queue()
    thread = Thread(target=lambda: [messages.put(line) for line in process.stdout], daemon=True)
    thread.start()
    stderr_lines = []
    stderr_thread = Thread(target=lambda: [stderr_lines.append(line) for line in process.stderr], daemon=True)
    stderr_thread.start()
    counter = 0

    def request(method, params=None, meta=None):
        nonlocal counter
        counter += 1
        process.stdin.write(json.dumps({
            "jsonrpc": "2.0", "id": counter, "method": method,
            "params": {**(params or {}), "_meta": {**META, **(meta or {})}},
        }) + "\n")
        process.stdin.flush()
        notifications = []
        while True:
            try:
                message = json.loads(messages.get(timeout=15))
            except Empty:
                pytest.fail(f"{method} timed out; exit={process.poll()}")
            if message.get("id") == counter:
                return message, notifications
            notifications.append(message)

    request.stderr_lines = stderr_lines

    try:
        yield request
    finally:
        process.stdin.close()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
        process.stdout.close()
        process.stderr.close()
        thread.join(timeout=5)
        stderr_thread.join(timeout=5)


def test_wire_discovery_version_and_result_types(wire):
    response, _ = wire("server/discover")
    assert response["result"]["resultType"] == "complete"
    response, _ = wire("tools/list")
    assert response["result"]["resultType"] == "complete"
    assert response["result"]["tools"]
    response, _ = wire("server/discover", meta={"io.modelcontextprotocol/protocolVersion": "1900-01-01"})
    assert response["error"]["code"] == -32022
    response, _ = wire("tools/call", {"name": "health", "arguments": {"store_id": "seattle"}})
    assert response["result"]["resultType"] == "complete"
    assert not response["result"].get("isError")
    response, _ = wire("resources/read", {"uri": "retail://missing"})
    assert response["error"]["code"] == -32602


def test_wire_mrtr_and_stderr_logging(wire):
    wire("server/discover")
    arguments = {"start": "2026-01-01", "end": "2027-01-01"}
    response, _ = wire("tools/call", {"name": "sales_summary", "arguments": arguments})
    result = response["result"]
    assert result["resultType"] == "input_required"
    assert result["inputRequests"]["store"]["method"] == "elicitation/create"
    retry = {
        "name": "sales_summary", "arguments": arguments,
        "inputResponses": {"store": {"action": "accept", "content": {"store_id": "seattle"}}},
    }
    if "requestState" in result:
        retry["requestState"] = result["requestState"]
    # Even a client that asks for protocol logs gets none: the server logs to stderr only.
    response, notifications = wire(
        "tools/call", retry, meta={"io.modelcontextprotocol/logLevel": "info"},
    )
    assert response["result"]["resultType"] == "complete"
    assert not response["result"].get("isError")
    assert all(n["method"] != "notifications/message" for n in notifications)
    deadline = time.monotonic() + 5
    while not any("sales_summary row_count=" in line for line in wire.stderr_lines):
        assert time.monotonic() < deadline, f"no stderr log line: {wire.stderr_lines}"
        time.sleep(0.05)
    _, notifications = wire("tools/call", retry)
    assert all(n["method"] != "notifications/message" for n in notifications)
