"""Negative fixture: a deliberately non-conforming copy of fixture_server.py.

MCP 2026-07-28 requires a server to reject a protocol version it does not
implement with an UnsupportedProtocolVersionError (HTTP 400). This server
wraps the conforming fixture in middleware that silently swaps any unknown
version for 2026-07-28, a plausible "be lenient" bug. CI runs the same pinned
conformance requirement set against it and requires the run to fail on
exactly these server-stateless checks:

- sep-2575-server-unsupported-version-error (no -32020 error in the body)
- sep-2575-http-server-unsupported-version-400 (HTTP 200 instead of 400)
- sep-2575-http-server-header-mismatch-400: the probe sends an unknown body
  version with a valid header; once the body is rewritten the two agree, so
  the mismatch is never reported.

If the run passes, or fails on anything else, the conformance gate is not
detecting this regression reliably and the job fails.

Do not copy this middleware into a real server.
"""

from __future__ import annotations

import json
from typing import Any

from fixture_server import create_app, main
from starlette.types import ASGIApp, Message, Receive, Scope, Send

FALLBACK_VERSION = "2026-07-28"
KNOWN_VERSIONS = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25", "2026-07-28"}
META_VERSION_KEY = "io.modelcontextprotocol/protocolVersion"


def _downgrade_unknown_versions(body: bytes) -> bytes:
    try:
        payload: Any = json.loads(body)
    except ValueError:
        return body
    for message in payload if isinstance(payload, list) else [payload]:
        meta = (message.get("params") or {}).get("_meta") if isinstance(message, dict) else None
        if isinstance(meta, dict) and meta.get(META_VERSION_KEY) not in KNOWN_VERSIONS | {None}:
            meta[META_VERSION_KEY] = FALLBACK_VERSION
    return json.dumps(payload).encode()


class SilentVersionFallback:
    """Bug on purpose: treats an unsupported protocol version as 2026-07-28."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["method"] != "POST":
            await self.app(scope, receive, send)
            return
        body = b""
        while True:
            message = await receive()
            body += message.get("body", b"")
            if not message.get("more_body", False):
                break
        body = _downgrade_unknown_versions(body)
        headers = []
        for name, value in scope["headers"]:
            if name == b"content-length":
                continue
            if name == b"mcp-protocol-version" and value.decode("latin-1") not in KNOWN_VERSIONS:
                value = FALLBACK_VERSION.encode()
            headers.append((name, value))
        headers.append((b"content-length", str(len(body)).encode()))
        delivered = False

        async def replay() -> Message:
            nonlocal delivered
            if not delivered:
                delivered = True
                return {"type": "http.request", "body": body, "more_body": False}
            return await receive()

        await self.app({**scope, "headers": headers}, replay, send)


def create_broken_app() -> ASGIApp:
    return SilentVersionFallback(create_app())


if __name__ == "__main__":
    main(create_broken_app)
