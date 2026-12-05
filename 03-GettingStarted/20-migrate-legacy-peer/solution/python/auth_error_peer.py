"""A frozen 2026-07-28 stdio server that guards its tool with a credential.

Per the authorization spec, a stdio server reads credentials from its
environment, so `get_forecast` works only when `WEATHER_TOKEN` matches.
Otherwise it returns -32010, an implementation-defined "permission denied"
error. With `--guard-discover`, even `server/discover` is refused that way.
With `--bad-output`, an authorized call returns content that breaks the
tool's output schema.

It's also a strict modern peer: it answers -32022 for a protocol version it
doesn't support, including the legacy `initialize` handshake.
"""

import argparse
import os

from frozen_wire import (
    FORECAST_TOOL,
    MODERN,
    PERMISSION_DENIED,
    SERVER_INFO_KEY,
    UNSUPPORTED_PROTOCOL_VERSION,
    Message,
    error,
    forecast,
    requested_version,
    result,
    serve,
)

EXPECTED_TOKEN = "let-me-in"


def unsupported(request_id: object, requested: object) -> Message:
    return error(
        request_id,
        UNSUPPORTED_PROTOCOL_VERSION,
        "Unsupported protocol version",
        {"supported": [MODERN], "requested": requested},
    )


def complete(request_id: object, payload: Message) -> Message:
    return result(request_id, {"resultType": "complete", **payload})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--guard-discover",
        action="store_true",
        help="Refuse server/discover with the permission error too.",
    )
    parser.add_argument(
        "--bad-output",
        action="store_true",
        help="Return structured content that breaks the declared output schema.",
    )
    options = parser.parse_args()
    authorized = os.environ.get("WEATHER_TOKEN") == EXPECTED_TOKEN

    def denied(request_id: object) -> Message:
        return error(request_id, PERMISSION_DENIED, "Permission denied: set WEATHER_TOKEN")

    def handle(message: Message) -> list[Message | str]:
        if "id" not in message:
            return []
        request_id, method = message["id"], message.get("method")
        params = message.get("params") or {}
        if method == "initialize":
            return [unsupported(request_id, params.get("protocolVersion"))]
        version = requested_version(message)
        if version is None:
            return [error(request_id, -32602, "Missing _meta protocol version")]
        if version != MODERN:
            return [unsupported(request_id, version)]
        if method == "server/discover":
            if options.guard_discover and not authorized:
                return [denied(request_id)]
            return [complete(request_id, {
                "supportedVersions": [MODERN],
                "capabilities": {"tools": {}},
                "ttlMs": 0,
                "cacheScope": "private",
                "_meta": {SERVER_INFO_KEY: {"name": "guarded-weather", "version": "2.0.0"}},
            })]
        if method == "tools/list":
            return [complete(request_id, {
                "tools": [FORECAST_TOOL], "ttlMs": 0, "cacheScope": "private",
            })]
        if method == "tools/call" and params.get("name") == FORECAST_TOOL["name"]:
            if not authorized:
                return [denied(request_id)]
            city = (params.get("arguments") or {}).get("city", "")
            return [complete(request_id, forecast(city, bad_output=options.bad_output))]
        return [error(request_id, -32601, "Method not found")]

    serve(handle)


if __name__ == "__main__":
    main()
