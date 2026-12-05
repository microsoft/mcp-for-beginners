"""A policy gateway that authorizes the MCP request it actually forwards.

The gateway checks that the routing headers tell the truth about the JSON
body, authenticates the bearer token, authorizes from the body (never from a
header), and then forwards the exact bytes it validated.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import socket
from collections.abc import AsyncIterator, Callable
from contextlib import AsyncExitStack, asynccontextmanager
from dataclasses import dataclass, field
from typing import Any

import httpx2
import uvicorn
from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from mcp.shared.inbound import (
    ERROR_CODE_HTTP_STATUS,
    MCP_PARAM_HEADER_PREFIX,
    MCP_PROTOCOL_VERSION_HEADER,
    InboundLadderRejection,
    classify_inbound_request,
    find_duplicated_routing_header,
    find_invalid_x_mcp_header,
    unsupported_protocol_version_rejection,
    validate_mcp_param_headers,
)
from mcp_types.jsonrpc import HEADER_MISMATCH, INVALID_PARAMS, INVALID_REQUEST, PARSE_ERROR
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

import tokens
from server import BookingStore, ProviderStub, create_server
from tracing import SpanLog, child_of, parse_traceparent

MAX_BODY_BYTES = 64 * 1024
PRM_PATH = "/.well-known/oauth-protected-resource/mcp"
# Methods that never name a tool. Anything missing from both tables is denied.
METHOD_SCOPES: dict[str, tuple[str, ...]] = {
    "server/discover": (),
    "tools/list": (),
    "resources/list": (),
    "resources/read": ("forecast:read",),
}
TOOL_SCOPES: dict[str, tuple[str, ...]] = {
    "get_forecast": ("forecast:read",),
    "book_slot": ("slots:book",),
}
# Only these request headers reach the server. Mcp-Param-* headers are added separately.
FORWARDED_HEADERS = frozenset(
    {"content-type", "accept", "authorization", "mcp-protocol-version", "mcp-method", "mcp-name"}
)
LOOPBACK_ONLY = TransportSecuritySettings(
    enable_dns_rebinding_protection=True, allowed_hosts=["127.0.0.1:*", "localhost:*"]
)


@dataclass(frozen=True)
class ToolPolicy:
    input_schema: dict[str, Any]
    scopes: tuple[str, ...]


@dataclass(frozen=True)
class Policy:
    tools: dict[str, ToolPolicy]
    methods: dict[str, tuple[str, ...]]


@dataclass(frozen=True)
class ForwardRecord:
    """What the gateway sent upstream, for tests and audit logs. It never stores the token."""

    request_id: Any
    method: str
    name: str | None
    arguments: dict[str, Any] | None
    subject: str
    headers: dict[str, str]
    trace_id: str | None


async def build_policy(server: MCPServer, tool_scopes: dict[str, tuple[str, ...]] = TOOL_SCOPES) -> Policy:
    """Pair each tool's input schema with its required scopes. Tools without a policy stay hidden."""
    tools: dict[str, ToolPolicy] = {}
    for tool in await server.list_tools():
        if tool.name in tool_scopes and find_invalid_x_mcp_header(tool.input_schema) is None:
            tools[tool.name] = ToolPolicy(tool.input_schema, tool_scopes[tool.name])
    return Policy(tools=tools, methods=dict(METHOD_SCOPES))


def rpc_error(request_id: Any, code: int, message: str, data: Any = None) -> JSONResponse:
    error: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        error["data"] = data
    return JSONResponse(
        {"jsonrpc": "2.0", "id": request_id, "error": error},
        status_code=ERROR_CODE_HTTP_STATUS.get(code, 400),
    )


def rejection(request_id: Any, reason: InboundLadderRejection) -> JSONResponse:
    return rpc_error(request_id, reason.code, reason.message, reason.data)


class Gateway:
    """Raw ASGI app: validate, authenticate, authorize, then forward."""

    def __init__(
        self, *, resource_url: str, upstream_url: str, http: httpx2.AsyncClient, policy: Policy, spans: SpanLog
    ) -> None:
        self.resource_url = resource_url
        self.upstream_url = upstream_url
        self.http = http
        self.policy = policy
        self.spans = spans
        self.metadata_url = resource_url.replace("/mcp", PRM_PATH, 1)
        self.forwarded: list[ForwardRecord] = []
        self.dropped: list[Any] = []
        self._drop: Callable[[dict[str, Any]], bool] | None = None

    def drop_response_once(self, predicate: Callable[[dict[str, Any]], bool]) -> None:
        """Fault injection: forward the next matching request, then lose the server's reply."""
        self._drop = predicate

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        if scope["type"] != "http":
            return
        response = await self.handle(Request(scope, receive))
        await response(scope, receive, send)

    def challenge(self, status: int, error: str | None, description: str, scope: str | None) -> JSONResponse:
        """Build a Bearer challenge. A request with no token gets no error code (RFC 6750 section 3.1)."""
        parts = []
        body = {"error_description": description}
        if error:
            parts += [f'error="{error}"', f'error_description="{description}"']
            body["error"] = error
        if scope:
            parts.append(f'scope="{scope}"')
        parts.append(f'resource_metadata="{self.metadata_url}"')
        return JSONResponse(body, status_code=status, headers={"WWW-Authenticate": "Bearer " + ", ".join(parts)})

    async def handle(self, request: Request) -> Response:
        if request.url.path == PRM_PATH and request.method == "GET":
            return JSONResponse(
                {
                    "resource": self.resource_url,
                    "authorization_servers": [tokens.ISSUER],
                    "scopes_supported": ["forecast:read"],
                    "bearer_methods_supported": ["header"],
                }
            )
        if request.url.path != "/mcp":
            return Response("Not found", status_code=404)
        if request.method != "POST":
            return Response(status_code=405, headers={"Allow": "POST"})
        # This gateway serves non-browser hosts only, so any Origin is invalid.
        if "origin" in request.headers:
            return Response("Browser origins aren't allowed", status_code=403)
        if request.headers.get("content-type", "").split(";")[0].strip() != "application/json":
            return Response("Send application/json", status_code=415)
        body = await request.body()
        if len(body) > MAX_BODY_BYTES:
            return Response("Request body too large", status_code=413)

        # 1. Who is calling? Identity comes only from the validated token.
        authorization = request.headers.get("authorization", "")
        scheme, _, token = authorization.partition(" ")
        if scheme.lower() != "bearer" or not token.strip():
            return self.challenge(401, None, "Send a bearer token", "forecast:read")
        try:
            principal = tokens.verify(token.strip(), audience=self.resource_url)
        except tokens.TokenError as error:
            return self.challenge(401, "invalid_token", str(error), None)

        # 2. Do the routing headers tell the truth about the body?
        try:
            message = json.loads(body)
        except ValueError:
            return rpc_error(None, PARSE_ERROR, "Parse error")
        if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or not isinstance(message.get("method"), str):
            return rpc_error(None, INVALID_REQUEST, "Send one JSON-RPC request object")
        request_id = message.get("id")
        if "id" not in message or isinstance(request_id, bool) or not isinstance(request_id, (str, int)):
            return rpc_error(None, INVALID_REQUEST, "Request id must be a string or an integer")
        if (duplicate := find_duplicated_routing_header(request.headers.items())) is not None:
            return rpc_error(request_id, HEADER_MISMATCH, f"{duplicate} header appears more than once")
        version = request.headers.get(MCP_PROTOCOL_VERSION_HEADER)
        if version is None:
            return rpc_error(request_id, HEADER_MISMATCH, "MCP-Protocol-Version header is required")
        if (unsupported := unsupported_protocol_version_rejection(version)) is not None:
            return rejection(request_id, unsupported)
        verdict = classify_inbound_request(message, headers={k.lower(): v for k, v in request.headers.items()})
        if isinstance(verdict, InboundLadderRejection):
            return rejection(request_id, verdict)
        method: str = message["method"]
        params: dict[str, Any] = message.get("params") or {}
        name: str | None = None
        arguments: dict[str, Any] | None = None
        if method == "tools/call":
            name = params.get("name")
            tool = self.policy.tools.get(name) if isinstance(name, str) else None
            if tool is None:
                return JSONResponse(
                    {"error": "access_denied", "error_description": "No gateway policy allows this tool"},
                    status_code=403,
                )
            arguments = params.get("arguments") or {}
            if not isinstance(arguments, dict):
                return rpc_error(request_id, INVALID_PARAMS, "arguments must be an object")
            if (mismatch := validate_mcp_param_headers(tool.input_schema, arguments, request.headers)) is not None:
                return rejection(request_id, mismatch)
            required = tool.scopes
        elif method in self.policy.methods:
            name = params.get("uri") if method == "resources/read" else None
            required = self.policy.methods[method]
        else:
            return JSONResponse(
                {"error": "access_denied", "error_description": "No gateway policy allows this method"},
                status_code=403,
            )

        # 3. May this caller do what the body asks? Headers never grant anything.
        if tokens.missing_scopes(principal.scopes, required):
            return self.challenge(
                403, "insufficient_scope", "The token lacks a scope this request needs", " ".join(required)
            )

        # 4. Record a span, then forward the exact bytes that passed validation.
        meta = params.get("_meta") or {}
        parent = parse_traceparent(meta.get("traceparent"))
        span = child_of(parent)
        self.spans.record("gateway", f"POST /mcp {method}", span, parent)
        forward = [
            (key, value)
            for key, value in request.headers.items()
            if key in FORWARDED_HEADERS or key.startswith(MCP_PARAM_HEADER_PREFIX.lower())
        ]
        upstream = await self.http.post(self.upstream_url, content=body, headers=forward)
        self.forwarded.append(
            ForwardRecord(
                request_id=request_id,
                method=method,
                name=name,
                arguments=arguments,
                subject=principal.subject,
                headers={key: value for key, value in forward if key != "authorization"},
                trace_id=span.trace_id if parent else None,
            )
        )
        if self._drop is not None and self._drop(message):
            # The server already did the work. The client sees a stream that ends with no response.
            self._drop = None
            self.dropped.append(request_id)
            return Response(b"", status_code=200, media_type="text/event-stream")
        headers = {"content-type": upstream.headers.get("content-type", "application/json")}
        if "www-authenticate" in upstream.headers:
            headers["www-authenticate"] = upstream.headers["www-authenticate"]
        return Response(upstream.content, status_code=upstream.status_code, headers=headers)


@dataclass
class Stack:
    """Everything a test or the demo needs from one running gateway, server, and provider."""

    url: str
    upstream_url: str
    gateway: Gateway
    provider: ProviderStub
    store: BookingStore
    spans: SpanLog
    server: MCPServer = field(repr=False)


def _bind(port: int) -> socket.socket:
    listener = socket.socket()
    listener.bind(("127.0.0.1", port))
    return listener


@asynccontextmanager
async def running_stack(port: int = 0) -> AsyncIterator[Stack]:
    """Start the provider, the MCP server, and the gateway on loopback ports."""
    listeners = [_bind(port), _bind(0), _bind(0)]
    gateway_port, server_port, provider_port = (listener.getsockname()[1] for listener in listeners)
    url = f"http://127.0.0.1:{gateway_port}/mcp"
    spans = SpanLog()
    store = BookingStore()
    provider = ProviderStub(spans)
    server = create_server(
        resource_url=url, provider_url=f"http://127.0.0.1:{provider_port}", store=store, spans=spans
    )
    servers: list[uvicorn.Server] = []
    tasks: list[asyncio.Task[None]] = []

    async def start(app: Any, listener: socket.socket, lifespan: str) -> None:
        instance = uvicorn.Server(uvicorn.Config(app, log_level="error", lifespan=lifespan))
        servers.append(instance)
        task = asyncio.create_task(instance.serve(sockets=[listener]))
        tasks.append(task)
        while not instance.started:
            if task.done():
                await task
                raise RuntimeError("A lab server stopped before it was ready")
            await asyncio.sleep(0.01)

    async def stop() -> None:
        for instance in servers:
            instance.should_exit = True
        await asyncio.gather(*tasks, return_exceptions=True)

    async with AsyncExitStack() as exits:
        exits.callback(lambda: [listener.close() for listener in listeners])
        http = await exits.enter_async_context(httpx2.AsyncClient(trust_env=False, timeout=10))
        exits.push_async_callback(stop)
        gateway = Gateway(
            resource_url=url,
            upstream_url=f"http://127.0.0.1:{server_port}/mcp",
            http=http,
            policy=await build_policy(server),
            spans=spans,
        )
        app = server.streamable_http_app(stateless_http=True, json_response=True, transport_security=LOOPBACK_ONLY)
        await start(provider.app, listeners[2], "off")
        await start(app, listeners[1], "on")
        await start(gateway, listeners[0], "off")
        yield Stack(url, f"http://127.0.0.1:{server_port}/mcp", gateway, provider, store, spans, server)


async def serve(port: int) -> None:
    async with running_stack(port) as stack:
        print(json.dumps({"gateway": stack.url, "issuer": tokens.ISSUER}), flush=True)
        await asyncio.Event().wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the gateway, MCP server, and provider stub on loopback.")
    parser.add_argument("--port", type=int, default=8765)
    try:
        asyncio.run(serve(parser.parse_args().port))
    except KeyboardInterrupt:
        pass
