"""Two real SDK HTTP servers sharing application data, not MCP sessions."""

import argparse
import asyncio
from contextvars import ContextVar
import json
import secrets
import socket
import threading
import time
from urllib.parse import urlsplit

import httpx2
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import Response, StreamingResponse
import uvicorn

VERSION = "2026-07-28"
CALLER: ContextVar[str] = ContextVar("caller", default="local-process")
# Public teaching credentials, valid only on these loopback listeners.
TOKENS = {"Bearer local-alice": "alice", "Bearer local-bob": "bob"}
DOCUMENTS = {"guide": "Pass document keys explicitly; the server controls access."}


class BasketResult(BaseModel):
    basket_id: str
    replica: str


class DocumentResult(BaseModel):
    documents: list[str]
    text: str
    replica: str


class Store:
    """Shared application storage. A separate-process fleet needs a database."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.baskets: dict[str, tuple[str, float, list[str]]] = {}


def create_server(store: Store, replica: str) -> MCPServer:
    server = MCPServer(f"Stateless basket {replica}", version="1.0.0")

    @server.tool()
    def create_basket() -> BasketResult:
        """Create a short-lived basket belonging to the current caller."""
        handle = secrets.token_urlsafe(24)
        with store.lock:
            now = time.monotonic()
            store.baskets = {k: v for k, v in store.baskets.items() if v[1] > now}
            if len(store.baskets) >= 100:
                raise ToolError("Basket limit reached; wait for expiry")
            store.baskets[handle] = (CALLER.get(), now + 300, [])
        return BasketResult(basket_id=handle, replica=replica)

    @server.tool()
    def add_document(basket_id: str, document: str) -> DocumentResult:
        """Add an allowlisted document key, never a client-provided path."""
        with store.lock:
            basket = store.baskets.get(basket_id)
            if basket is None or basket[0] != CALLER.get() or basket[1] <= time.monotonic():
                raise ToolError("Basket unavailable")
            if document not in DOCUMENTS:
                raise ToolError("Unknown document key; choose guide")
            # Idempotent addition makes a lost-response retry safe.
            if document not in basket[2]:
                basket[2].append(document)
            return DocumentResult(documents=list(basket[2]), text=DOCUMENTS[document], replica=replica)

    return server


class LocalBoundary:
    """Allow loopback origins and assign fixed local teaching identities."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request = Request(scope, receive)
        origin = request.headers.get("origin")
        if request.url.hostname not in {"127.0.0.1", "localhost"} or (
            origin is not None and not is_local_origin(origin)
        ):
            await Response("Use a loopback host and origin", status_code=403)(scope, receive, send)
            return
        owner = TOKENS.get(request.headers.get("authorization", ""))
        if owner is None:
            await Response("Use a documented local teaching credential", status_code=401)(scope, receive, send)
            return
        token = CALLER.set(owner)
        try:
            await self.app(scope, receive, send)
        finally:
            CALLER.reset(token)


def is_local_origin(origin: str) -> bool:
    try:
        parsed = urlsplit(origin)
        _ = parsed.port
    except ValueError:
        return False
    return (
        parsed.scheme == "http"
        and parsed.hostname in {"127.0.0.1", "localhost"}
        and parsed.username is None
        and parsed.password is None
        and parsed.path == ""
        and not parsed.query
        and not parsed.fragment
    )


async def serve_http(port: int) -> None:
    store = Store()
    servers: list[uvicorn.Server] = []
    tasks: list[asyncio.Task] = []
    listeners: list[socket.socket] = []

    async def start(app, requested_port: int) -> int:
        listener = socket.socket()
        listener.bind(("127.0.0.1", requested_port))
        listeners.append(listener)
        server = uvicorn.Server(uvicorn.Config(app, log_level="error", lifespan="on"))
        servers.append(server)
        task = asyncio.create_task(server.serve(sockets=[listener]))
        tasks.append(task)
        while not server.started:
            if task.done():
                await task
                raise RuntimeError("Server stopped before readiness")
            await asyncio.sleep(0.01)
        return listener.getsockname()[1]

    security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=["127.0.0.1:*", "localhost:*"],
        allowed_origins=[
            "http://127.0.0.1",
            "http://127.0.0.1:*",
            "http://localhost",
            "http://localhost:*",
        ],
    )
    try:
        ports = []
        for replica in ("A", "B"):
            app = create_server(store, replica).streamable_http_app(
                stateless_http=True, json_response=True, transport_security=security,
            )
            ports.append(await start(LocalBoundary(app), 0))
        async with httpx2.AsyncClient(trust_env=False) as http:
            next_replica = 0

            async def gateway(scope, receive, send):
                nonlocal next_replica
                if scope["type"] == "lifespan":
                    while True:
                        event = await receive()
                        await send({"type": event["type"] + ".complete"})
                        if event["type"] == "lifespan.shutdown":
                            return
                request = Request(scope, receive)
                index = next_replica
                next_replica = (next_replica + 1) % 2
                headers = {k: v for k, v in request.headers.items()
                           if k not in {"host", "content-length", "connection"}}
                upstream_request = http.build_request(
                    request.method, f"http://127.0.0.1:{ports[index]}{request.url.path}",
                    headers=headers, content=await request.body(),
                    timeout=httpx2.Timeout(5.0, read=None)
                    if request.headers.get("mcp-method") == "subscriptions/listen" else 5.0,
                )
                reply = await http.send(upstream_request, stream=True)
                response_headers = {
                    key: value for key, value in reply.headers.items()
                    if key not in {"connection", "content-length", "transfer-encoding", "keep-alive"}
                }
                response_headers["x-replica"] = ("A", "B")[index]
                try:
                    await StreamingResponse(
                        reply.aiter_raw(), status_code=reply.status_code, headers=response_headers,
                    )(scope, receive, send)
                finally:
                    await reply.aclose()

            actual = await start(LocalBoundary(gateway), port)
            print(json.dumps({"url": f"http://127.0.0.1:{actual}/mcp"}), flush=True)
            await tasks[-1]
    finally:
        for server in servers:
            server.should_exit = True
        await asyncio.gather(*tasks)
        for listener in listeners:
            listener.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", action="store_true")
    parser.add_argument("--port", type=int, default=8017)
    options = parser.parse_args()
    if options.http:
        asyncio.run(serve_http(options.port))
    else:
        create_server(Store(), "stdio").run()
