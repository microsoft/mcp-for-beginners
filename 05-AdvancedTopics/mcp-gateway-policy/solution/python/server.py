"""Forecast MCP server and the provider API it calls."""

from __future__ import annotations

import json
import threading
from typing import Annotated, Literal

import httpx2
from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ResourceError, ToolError
from pydantic import BaseModel, Field
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

import tokens
from tracing import SpanLog, child_of, filter_baggage, parse_traceparent

REGION_NAMES = ("north", "south", "east", "west")
# `region` isn't secret, so the server lets clients copy it into Mcp-Param-Region.
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
OperationKey = Annotated[
    str,
    Field(pattern=r"^[A-Za-z0-9_-]{16,64}$", description="Client-generated key. Reuse it for every retry."),
]
Slot = Annotated[str, Field(pattern=r"^([01][0-9]|2[0-3]):[0-5][0-9]$", description="Start time as HH:MM.")]
# Only these baggage keys may leave the server. Everything else, including user details, is dropped.
BAGGAGE_ALLOWLIST = frozenset({"tenant"})
# The server's own provider credential. The user's MCP token never leaves the MCP server.
PROVIDER_CREDENTIAL = "Bearer local-provider-service-key"
SUMMARIES = {"north": "Cold and clear", "south": "Warm, light wind", "east": "Showers", "west": "Fog until noon"}


class Forecast(BaseModel):
    region: str
    summary: str
    trace_id: str


class Booking(BaseModel):
    booking_id: str
    region: str
    slot: str
    replayed: bool


class BookingStore:
    """Idempotent bookings keyed by caller and operation key. Production code uses a database."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.bookings: dict[tuple[str, str], Booking] = {}
        self.side_effects = 0

    def book(self, caller: str, operation_key: str, region: str, slot: str) -> Booking:
        with self.lock:
            existing = self.bookings.get((caller, operation_key))
            if existing is not None:
                if (existing.region, existing.slot) != (region, slot):
                    raise ToolError("operation_key was already used for a different booking")
                return existing.model_copy(update={"replayed": True})
            self.side_effects += 1
            booking = Booking(booking_id=f"bk-{self.side_effects:04d}", region=region, slot=slot, replayed=False)
            self.bookings[(caller, operation_key)] = booking
            return booking


class ProviderStub:
    """The upstream forecast API. It records what reached it so tests can inspect the hop."""

    def __init__(self, spans: SpanLog) -> None:
        self.spans = spans
        self.requests: list[dict[str, str | None]] = []
        self.app = Starlette(routes=[Route("/forecast", self.forecast)])

    async def forecast(self, request: Request) -> JSONResponse:
        seen = {name: request.headers.get(name) for name in ("authorization", "traceparent", "tracestate", "baggage")}
        self.requests.append(seen)
        if seen["authorization"] != PROVIDER_CREDENTIAL:
            return JSONResponse({"error": "unknown caller"}, status_code=401)
        parent = parse_traceparent(seen["traceparent"])
        self.spans.record("provider", "GET /forecast", child_of(parent), parent)
        region = request.query_params.get("region", "")
        if region not in SUMMARIES:
            return JSONResponse({"error": "unknown region"}, status_code=404)
        return JSONResponse({"region": region, "summary": SUMMARIES[region]})


class LabTokenVerifier:
    """Adapts the lab issuer to the SDK's TokenVerifier protocol."""

    def __init__(self, audience: str) -> None:
        self.audience = audience

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            principal = tokens.verify(token, audience=self.audience)
        except tokens.TokenError:
            return None
        return AccessToken(
            token=token,
            client_id="gateway-lab-host",
            scopes=sorted(principal.scopes),
            expires_at=principal.expires_at,
            resource=principal.audience,
            subject=principal.subject,
            claims={"iss": principal.issuer},
        )


def require_scope(scope: str) -> AccessToken:
    """Defense in depth: the server checks scopes even though the gateway already did."""
    token = get_access_token()
    if token is None or tokens.missing_scopes(token.scopes, [scope]):
        raise ToolError(f"This call needs the {scope} scope")
    return token


def create_server(*, resource_url: str, provider_url: str, store: BookingStore, spans: SpanLog) -> MCPServer:
    server = MCPServer(
        "Forecast and booking",
        log_level="WARNING",
        token_verifier=LabTokenVerifier(resource_url),
        auth=AuthSettings(
            issuer_url=tokens.ISSUER,
            resource_server_url=resource_url,
            required_scopes=[],
            validate_token_resource=True,
        ),
    )

    @server.resource("forecast://regions", mime_type="application/json")
    def regions() -> str:
        """List the regions you can request."""
        token = get_access_token()
        if token is None or tokens.missing_scopes(token.scopes, ["forecast:read"]):
            raise ResourceError("This read needs the forecast:read scope")
        return json.dumps(REGION_NAMES)

    @server.tool()
    async def get_forecast(region: Region, ctx: Context) -> Forecast:
        """Get today's forecast for a region. Needs forecast:read."""
        require_scope("forecast:read")
        meta = ctx.request_context.meta or {}
        parent = parse_traceparent(meta.get("traceparent"))
        span = child_of(parent)
        spans.record("mcp-server", "tools/call get_forecast", span, parent)
        headers = {"Authorization": PROVIDER_CREDENTIAL, "traceparent": span.traceparent()}
        tracestate = meta.get("tracestate")
        # W3C Trace Context: drop tracestate when traceparent couldn't be parsed.
        if parent is not None and isinstance(tracestate, str):
            headers["tracestate"] = tracestate
        baggage = filter_baggage(meta.get("baggage"), BAGGAGE_ALLOWLIST)
        if baggage:
            headers["baggage"] = baggage
        async with httpx2.AsyncClient(trust_env=False, timeout=5) as http:
            reply = await http.get(f"{provider_url}/forecast", params={"region": region}, headers=headers)
        if reply.status_code != 200:
            raise ToolError("The forecast provider is unavailable")
        return Forecast(region=region, summary=reply.json()["summary"], trace_id=span.trace_id)

    @server.tool()
    def book_slot(operation_key: OperationKey, region: Region, slot: Slot) -> Booking:
        """Book a maintenance slot. Needs slots:book. Reuse operation_key when you retry."""
        token = require_scope("slots:book")
        return store.book(token.subject or token.client_id, operation_key, region, slot)

    return server
