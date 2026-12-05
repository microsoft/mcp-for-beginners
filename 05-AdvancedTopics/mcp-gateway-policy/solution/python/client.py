"""A host-side MCP client that mirrors headers, steps up scopes, and retries safely.

It speaks raw Streamable HTTP so you can see every header. The interop test
in test_gateway.py shows the SDK's own Client working through the same gateway.
"""

from __future__ import annotations

import asyncio
import itertools
import json
import logging
import re
import secrets
from typing import Any

import httpx2
from mcp.client.auth import OAuthFlowError
from mcp.client.auth.utils import union_scopes, validate_authorization_response_iss
from mcp.shared.inbound import (
    NAME_BEARING_METHODS,
    encode_header_value,
    find_invalid_x_mcp_header,
    mcp_param_headers,
    x_mcp_header_map,
)
from mcp_types import CLIENT_CAPABILITIES_META_KEY, CLIENT_INFO_META_KEY, PROTOCOL_VERSION_META_KEY

from tokens import FakeAuthorizationServer
from tracing import SpanContext, SpanLog, child_of

VERSION = "2026-07-28"
logger = logging.getLogger("gateway-lab.client")
_CHALLENGE_PARAM = re.compile(r'(\w+)="([^"]*)"')


class AccessDenied(Exception):
    def __init__(self, status: int, challenge: dict[str, str]) -> None:
        super().__init__(f"HTTP {status}: {challenge.get('error', 'access_denied')}")
        self.status = status
        self.challenge = challenge


class StepUpDeclined(Exception):
    """The user refused the extra scopes. The client keeps its existing token."""


class ResponseLost(Exception):
    """The request may have run, but its response never arrived."""


class RpcError(Exception):
    def __init__(self, status: int, error: dict[str, Any]) -> None:
        super().__init__(f"HTTP {status}: {error.get('code')} {error.get('message')}")
        self.status = status
        self.code = error.get("code")
        self.data = error.get("data")


class ToolFailed(Exception):
    pass


def parse_challenge(header: str) -> dict[str, str]:
    """Read the auth-params from a `WWW-Authenticate: Bearer ...` header."""
    return dict(_CHALLENGE_PARAM.findall(header)) if header.lower().startswith("bearer") else {}


class HostClient:
    def __init__(
        self,
        url: str,
        http: httpx2.AsyncClient,
        *,
        authorization_server: FakeAuthorizationServer,
        scopes: list[str],
        max_step_ups: int = 1,
        trace: SpanContext | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        spans: SpanLog | None = None,
    ) -> None:
        self.url = url
        self.http = http
        self.authorization_server = authorization_server
        self.requested_scopes = " ".join(scopes)
        self.max_step_ups = max_step_ups
        self.trace = trace
        self.tracestate = tracestate
        self.baggage = baggage
        self.spans = spans
        self.token: str | None = None
        self.header_maps: dict[str, dict[tuple[str, ...], str]] = {}
        self.step_up_attempts: dict[tuple[str, str], int] = {}
        self.sent_ids: list[int] = []
        self.sent_headers: list[dict[str, str]] = []
        self._ids = itertools.count(1)

    def _authorize(self, scopes: str) -> str:
        """Run consent and the code exchange. Raise before the exchange if anything looks wrong."""
        response = self.authorization_server.authorize(scopes.split(), resource=self.url)
        # RFC 9207: compare `iss` before using the code, so a mixed-up server can't phish it.
        validate_authorization_response_iss(response.iss, self.authorization_server.metadata)
        if response.error == "access_denied" or response.code is None:
            raise StepUpDeclined(scopes)
        return self.authorization_server.exchange(response.code, resource=self.url)

    async def sign_in(self) -> None:
        self.token = self._authorize(self.requested_scopes)

    def _step_up(self, operation: str, challenged: str | None) -> bool:
        """Return True when the caller should retry with a broader token."""
        key = (self.url, operation)
        if self.step_up_attempts.get(key, 0) >= self.max_step_ups:
            return False
        self.step_up_attempts[key] = self.step_up_attempts.get(key, 0) + 1
        wanted = union_scopes(self.requested_scopes, challenged) or ""
        try:
            token = self._authorize(wanted)
        except (StepUpDeclined, OAuthFlowError):
            logger.info("Step-up for %s didn't complete; keeping the existing token", operation)
            raise
        self.token, self.requested_scopes = token, wanted
        return True

    def _envelope(self, method: str, params: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        request_id = next(self._ids)
        meta: dict[str, Any] = {
            PROTOCOL_VERSION_META_KEY: VERSION,
            CLIENT_CAPABILITIES_META_KEY: {},
            CLIENT_INFO_META_KEY: {"name": "gateway-lab-host", "version": "1.0.0"},
        }
        if self.trace is not None:
            span = child_of(self.trace)
            if self.spans is not None:
                self.spans.record("host", method, span, self.trace)
            meta["traceparent"] = span.traceparent()
            if self.tracestate:
                meta["tracestate"] = self.tracestate
            if self.baggage:
                meta["baggage"] = self.baggage
        body = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": {**params, "_meta": meta}}
        return request_id, body

    async def _send(self, method: str, params: dict[str, Any], extra: dict[str, str]) -> Any:
        if self.token is None:
            await self.sign_in()
        request_id, body = self._envelope(method, params)
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.token}",
            "MCP-Protocol-Version": VERSION,
            "Mcp-Method": method,
            **extra,
        }
        if (name_key := NAME_BEARING_METHODS.get(method)) is not None:
            headers["Mcp-Name"] = encode_header_value(str(params[name_key]))
        self.sent_ids.append(request_id)
        self.sent_headers.append({k: v for k, v in headers.items() if k != "Authorization"})
        try:
            reply = await self.http.post(self.url, content=json.dumps(body), headers=headers)
        except httpx2.TransportError as error:
            raise ResponseLost(f"request {request_id}: {error}") from error
        if reply.status_code in (401, 403) and not reply.headers.get("content-type", "").startswith("text/"):
            payload = reply.json()
            if "jsonrpc" not in payload:
                challenge = parse_challenge(reply.headers.get("www-authenticate", "")) or payload
                raise AccessDenied(reply.status_code, challenge)
        message = self._read(reply, request_id)
        if "error" in message:
            raise RpcError(reply.status_code, message["error"])
        return message["result"]

    @staticmethod
    def _read(reply: httpx2.Response, request_id: int) -> dict[str, Any]:
        content_type = reply.headers.get("content-type", "")
        if content_type.startswith("application/json"):
            return reply.json()
        if content_type.startswith("text/event-stream"):
            for line in reply.text.splitlines():
                if line.startswith("data:"):
                    event = json.loads(line[5:])
                    if event.get("id") == request_id and ("result" in event or "error" in event):
                        return event
        raise ResponseLost(f"request {request_id}: the stream ended without a response")

    async def request(self, method: str, params: dict[str, Any] | None = None, *, headers: dict[str, str] | None = None) -> Any:
        params = params or {}
        operation = f"{method}:{params.get('name') or params.get('uri') or ''}"
        while True:
            try:
                return await self._send(method, params, headers or {})
            except AccessDenied as denied:
                if denied.status != 403 or denied.challenge.get("error") != "insufficient_scope":
                    raise
                if not self._step_up(operation, denied.challenge.get("scope")):
                    raise

    async def list_tools(self) -> list[dict[str, Any]]:
        kept = []
        self.header_maps = {}
        for tool in (await self.request("tools/list"))["tools"]:
            schema = tool.get("inputSchema", {})
            if (reason := find_invalid_x_mcp_header(schema)) is not None:
                logger.warning("Ignoring tool %s: %s", tool.get("name"), reason)
                continue
            self.header_maps[tool["name"]] = x_mcp_header_map(schema)
            kept.append(tool)
        return kept

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> Any:
        if name not in self.header_maps:
            await self.list_tools()
        mirrored = mcp_param_headers(self.header_maps.get(name, {}), arguments)
        result = await self.request("tools/call", {"name": name, "arguments": arguments}, headers=mirrored)
        if result.get("isError"):
            raise ToolFailed(" ".join(part.get("text", "") for part in result.get("content", [])))
        return result.get("structuredContent")

    async def book_slot(self, region: str, slot: str, *, attempts: int = 2) -> Any:
        """Retry a lost response as a new request with a new ID, reusing one operation key."""
        operation_key = secrets.token_urlsafe(24)
        for attempt in range(1, attempts + 1):
            try:
                return await self.call_tool("book_slot", {"operation_key": operation_key, "region": region, "slot": slot})
            except ResponseLost:
                if attempt == attempts:
                    raise
                logger.info("Response lost; retrying with the same operation key")


KNOWN_ROOT = SpanContext("4bf92f3577b34da6a3ce929d0e0e4736", "00f067aa0ba902b7")


async def main() -> None:
    from gateway import running_stack

    async with running_stack() as stack, httpx2.AsyncClient(trust_env=False, timeout=10) as http:
        issuer = FakeAuthorizationServer(consent=lambda scopes: True)
        client = HostClient(
            stack.url,
            http,
            authorization_server=issuer,
            scopes=["forecast:read"],
            trace=KNOWN_ROOT,
            tracestate="lab=gateway",
            baggage="tenant=contoso,user.email=alice@example.com",
            spans=stack.spans,
        )
        tools = await client.list_tools()
        print(json.dumps({"step": "tools/list", "tools": sorted(tool["name"] for tool in tools)}))
        forecast = await client.call_tool("get_forecast", {"region": "north"})
        print(json.dumps({"step": "get_forecast", "summary": forecast["summary"], "same_trace": forecast["trace_id"] == KNOWN_ROOT.trace_id}))
        print(json.dumps({"step": "provider hop", "baggage": stack.provider.requests[-1]["baggage"]}))
        stack.gateway.drop_response_once(lambda message: message["params"].get("name") == "book_slot")
        booking = await client.book_slot("north", "09:30")
        print(json.dumps({"step": "step-up consent", "scopes": issuer.consent_prompts[-1]}))
        print(json.dumps({"step": "book_slot", "replayed": booking["replayed"], "side_effects": stack.store.side_effects}))


if __name__ == "__main__":
    asyncio.run(main())
