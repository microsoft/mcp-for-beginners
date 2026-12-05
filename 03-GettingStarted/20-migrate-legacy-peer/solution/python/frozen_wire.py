"""Standard-library helpers shared by the frozen stdio peers.

The peers don't import the MCP SDK, so an SDK upgrade can't change what they
send. Each one reads newline-delimited JSON-RPC from stdin, writes only
JSON-RPC to stdout, and exits when stdin closes.
"""

import json
import sys
from collections.abc import Callable
from typing import Any

MODERN = "2026-07-28"
LEGACY = "2025-11-25"
PROTOCOL_VERSION_KEY = "io.modelcontextprotocol/protocolVersion"
SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"

# An implementation-defined code (-32000 to -32019) that this lab uses for
# "you aren't allowed to do that". It says nothing about the protocol era.
PERMISSION_DENIED = -32010
UNSUPPORTED_PROTOCOL_VERSION = -32022

FORECAST_TOOL: dict[str, Any] = {
    "name": "get_forecast",
    "description": "Return a canned forecast for a city.",
    "inputSchema": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"],
    },
    "outputSchema": {
        "type": "object",
        "properties": {
            "city": {"type": "string"},
            "temperature_c": {"type": "number"},
            "conditions": {"type": "string"},
        },
        "required": ["city", "temperature_c", "conditions"],
    },
}

Message = dict[str, Any]


def forecast(city: str, *, bad_output: bool = False) -> Message:
    """Build a tool result. `bad_output` breaks the declared output schema."""
    if bad_output:
        structured: Message = {"city": city, "temperature_c": "warm"}
    else:
        structured = {"city": city, "temperature_c": 21.5, "conditions": "sunny"}
    return {
        "content": [{"type": "text", "text": json.dumps(structured)}],
        "structuredContent": structured,
        "isError": False,
    }


def result(request_id: Any, payload: Message) -> Message:
    return {"jsonrpc": "2.0", "id": request_id, "result": payload}


def error(request_id: Any, code: int, message: str, data: Any = None) -> Message:
    body: Message = {"code": code, "message": message}
    if data is not None:
        body["data"] = data
    return {"jsonrpc": "2.0", "id": request_id, "error": body}


def requested_version(message: Message) -> str | None:
    meta = (message.get("params") or {}).get("_meta") or {}
    return meta.get(PROTOCOL_VERSION_KEY)


def legacy_answer(message: Message, *, bad_output: bool = False) -> Message | None:
    """Answer a request the way a 2025-11-25 weather server would.

    Returns None for a method a 2025-11-25 server doesn't know, such as
    `server/discover`, so each peer can choose how to reject it. Like some
    real legacy servers, it doesn't check that `initialize` came first.
    """
    request_id, method = message["id"], message.get("method")
    params = message.get("params") or {}
    if method == "initialize":
        return result(request_id, {
            "protocolVersion": LEGACY,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "legacy-weather", "version": "1.4.0"},
        })
    if method == "ping":
        return result(request_id, {})
    if method == "tools/list":
        return result(request_id, {"tools": [FORECAST_TOOL]})
    if method == "tools/call" and params.get("name") == FORECAST_TOOL["name"]:
        city = (params.get("arguments") or {}).get("city", "")
        return result(request_id, forecast(city, bad_output=bad_output))
    return None


def serve(handle: Callable[[Message], list[Message | str]]) -> None:
    """Pass each incoming message to `handle` and write whatever it returns.

    A returned string is written as-is, which lets a peer send a line that
    isn't JSON-RPC at all.
    """
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return  # stdin closed: exit promptly, as the stdio transport asks.
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            replies: list[Message | str] = [error(None, -32700, "Parse error")]
        else:
            replies = handle(message)
        for reply in replies:
            text = reply if isinstance(reply, str) else json.dumps(reply)
            sys.stdout.buffer.write(text.encode("utf-8") + b"\n")
        sys.stdout.buffer.flush()
