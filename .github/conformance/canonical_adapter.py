"""Serve the canonical lesson 3.17 Python stateless server to the conformance suite.

The canonical server is 03-GettingStarted/17-stateless-core/solution/python/server.py.
This adapter imports it and runs its `serve_http` unchanged: the round-robin
gateway, both replicas, the shared store and the LocalBoundary middleware all
stay in place. The suite cannot send the lesson's local teaching credential,
so a loopback-only forwarder in front adds `Authorization: Bearer local-alice`
to requests that carry no Authorization header. Every other request header,
including Host, Origin and MCP-Protocol-Version, is forwarded unchanged and
replies are streamed back as they arrive, so the suite observes the lesson
server's own behaviour.

Run it on a free port; it prints one JSON line such as
{"url": "http://127.0.0.1:54321/mcp"} once both servers are ready.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import importlib.util
import io
import json
from pathlib import Path
from types import ModuleType

import httpx2
from fixture_server import serve
from starlette.types import ASGIApp, Receive, Scope, Send

CANONICAL_SERVER = (
    Path(__file__).resolve().parents[2] / "03-GettingStarted" / "17-stateless-core" / "solution" / "python" / "server.py"
)
TEACHING_CREDENTIAL = "Bearer local-alice"
NOT_FORWARDED = {"connection", "content-length", "keep-alive", "transfer-encoding"}


def load_canonical_server() -> ModuleType:
    spec = importlib.util.spec_from_file_location("lesson_3_17_stateless_server", CANONICAL_SERVER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {CANONICAL_SERVER}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class UrlCapture(io.TextIOBase):
    """Collects the {"url": ...} readiness line the lesson server prints."""

    def __init__(self, ready: asyncio.Future[str]) -> None:
        self.ready = ready
        self.buffer = ""

    def write(self, text: str) -> int:
        self.buffer += text
        while "\n" in self.buffer:
            line, self.buffer = self.buffer.split("\n", 1)
            with contextlib.suppress(ValueError, KeyError, TypeError):
                url = json.loads(line)["url"]
                if not self.ready.done():
                    self.ready.set_result(url)
        return len(text)


def credential_forwarder(upstream: str, http: httpx2.AsyncClient) -> ASGIApp:
    """Forward each request to the lesson gateway, adding only the teaching credential."""

    async def app(scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "lifespan":
            while True:
                event = await receive()
                await send({"type": event["type"] + ".complete"})
                if event["type"] == "lifespan.shutdown":
                    return
        body = b""
        while True:
            message = await receive()
            body += message.get("body", b"")
            if not message.get("more_body", False):
                break
        headers = [
            (name.decode("latin-1"), value.decode("latin-1"))
            for name, value in scope["headers"]
            if name.decode("latin-1").lower() not in NOT_FORWARDED
        ]
        if not any(name.lower() == "authorization" for name, _ in headers):
            headers.append(("authorization", TEACHING_CREDENTIAL))
        query = scope.get("query_string", b"").decode("latin-1")
        url = upstream + scope["path"] + (f"?{query}" if query else "")
        request = http.build_request(scope["method"], url, headers=headers, content=body)
        reply = await http.send(request, stream=True)
        try:
            reply_headers = [
                (name.encode("latin-1"), value.encode("latin-1"))
                for name, value in reply.headers.items()
                if name.lower() not in NOT_FORWARDED
            ]
            await send({"type": "http.response.start", "status": reply.status_code, "headers": reply_headers})
            # Stream the reply through so the adapter never hides a streaming response.
            async for chunk in reply.aiter_raw():
                await send({"type": "http.response.body", "body": chunk, "more_body": True})
            await send({"type": "http.response.body", "body": b"", "more_body": False})
        finally:
            await reply.aclose()

    return app


async def run(port: int) -> None:
    canonical = load_canonical_server()
    ready: asyncio.Future[str] = asyncio.get_running_loop().create_future()
    with contextlib.redirect_stdout(UrlCapture(ready)):
        lesson_task = asyncio.create_task(canonical.serve_http(0))
        done, _ = await asyncio.wait({lesson_task, ready}, timeout=30, return_when=asyncio.FIRST_COMPLETED)
    if ready not in done:
        lesson_task.cancel()
        raise RuntimeError("the lesson 3.17 server did not report a URL within 30s")
    gateway_url = ready.result()
    origin = gateway_url.removesuffix("/mcp")
    try:
        async with httpx2.AsyncClient(trust_env=False, timeout=60) as http:
            await serve(credential_forwarder(origin, http), port)
    finally:
        lesson_task.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await lesson_task


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=0, help="Port to bind; 0 picks a free port.")
    options = parser.parse_args()
    asyncio.run(run(options.port))


if __name__ == "__main__":
    main()
