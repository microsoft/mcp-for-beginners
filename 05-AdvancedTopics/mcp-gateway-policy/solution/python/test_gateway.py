"""Tests for the gateway policy lab. Run with: python -W error -m unittest -v test_gateway"""

from __future__ import annotations

import asyncio
import json
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Annotated, Any

import httpx2
from mcp.client import Client
from mcp.client.auth import OAuthFlowError
from mcp.client.streamable_http import streamable_http_client
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import InvalidSignature
from mcp.shared.inbound import NAME_BEARING_METHODS
from mcp_types import CLIENT_CAPABILITIES_META_KEY, CLIENT_INFO_META_KEY, PROTOCOL_VERSION_META_KEY
from opentelemetry import baggage as otel_baggage
from opentelemetry import context as otel_context
from opentelemetry import trace as otel_trace
from pydantic import Field

import tokens
from client import KNOWN_ROOT, AccessDenied, HostClient, ResponseLost, StepUpDeclined, ToolFailed, parse_challenge
from gateway import running_stack
from server import PROVIDER_CREDENTIAL
from tokens import FakeAuthorizationServer
from tracing import parse_traceparent

HERE = Path(__file__).resolve().parent
VERSION = "2026-07-28"
KEY = "op-key-0123456789abcdef"
EXPECTED_DEMO = [
    '{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}',
    '{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}',
    '{"step": "provider hop", "baggage": "tenant=contoso"}',
    '{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}',
    '{"step": "book_slot", "replayed": true, "side_effects": 1}',
]


def annotated(header: str, kind: type = str) -> Any:
    return Annotated[kind, Field(json_schema_extra={"x-mcp-header": header})]


class GatewayTestCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        # unittest runs the loop in debug mode; starting three loopback servers isn't a slow callback.
        asyncio.get_running_loop().slow_callback_duration = 5
        self.stack = await self.enterAsyncContext(running_stack())
        self.http = await self.enterAsyncContext(httpx2.AsyncClient(trust_env=False, timeout=10))

    def token(self, scopes: list[str], **overrides: Any) -> str:
        overrides.setdefault("audience", self.stack.url)
        return tokens.mint(overrides.pop("subject", "alice"), scopes, **overrides)

    async def post(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        *,
        token: str | None = None,
        headers: dict[str, str] | list[tuple[str, str]] | None = None,
        omit: tuple[str, ...] = (),
        meta: dict[str, Any] | None = None,
        url: str | None = None,
    ) -> httpx2.Response:
        """Send one hand-built request. By default every header tells the truth about the body."""
        params = params or {}
        body = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": {
                **params,
                "_meta": {
                    PROTOCOL_VERSION_META_KEY: VERSION,
                    CLIENT_CAPABILITIES_META_KEY: {},
                    CLIENT_INFO_META_KEY: {"name": "raw-test", "version": "1.0.0"},
                    **(meta or {}),
                },
            },
        }
        honest = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": VERSION,
            "Mcp-Method": method,
            "Authorization": f"Bearer {token if token is not None else self.token(['forecast:read'])}",
        }
        if method in NAME_BEARING_METHODS:
            honest["Mcp-Name"] = params[NAME_BEARING_METHODS[method]]
        region = params.get("arguments", {}).get("region")
        if region is not None:
            honest["Mcp-Param-Region"] = region
        for name in omit:
            honest.pop(name)
        if isinstance(headers, list):
            pairs = list(honest.items()) + headers
        else:
            pairs = list({**honest, **(headers or {})}.items())
        return await self.http.post(url or self.stack.url, content=json.dumps(body), headers=pairs)

    def host(self, scopes: list[str], issuer: FakeAuthorizationServer | None = None, **options: Any) -> HostClient:
        return HostClient(
            self.stack.url,
            self.http,
            authorization_server=issuer or FakeAuthorizationServer(),
            scopes=scopes,
            spans=self.stack.spans,
            **options,
        )

    def assert_header_mismatch(self, response: httpx2.Response, code: int = -32020) -> None:
        self.assertEqual(response.status_code, 400, response.text)
        self.assertEqual(response.json()["error"]["code"], code)
        self.assertEqual(self.stack.gateway.forwarded, [])
        self.assertEqual(self.stack.provider.requests, [])
        self.assertEqual(self.stack.store.side_effects, 0)


def forecast(region: str = "north") -> dict[str, Any]:
    return {"name": "get_forecast", "arguments": {"region": region}}


def booking(region: str = "north", slot: str = "09:30", key: str = KEY) -> dict[str, Any]:
    return {"name": "book_slot", "arguments": {"operation_key": key, "region": region, "slot": slot}}


class RoutingHeaderTests(GatewayTestCase):
    """Mcp-Method, Mcp-Name, and MCP-Protocol-Version must match the JSON body."""

    async def test_tools_list_without_mcp_name_passes(self) -> None:
        response = await self.post("tools/list")
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(sorted(t["name"] for t in response.json()["result"]["tools"]), ["book_slot", "get_forecast"])
        record = self.stack.gateway.forwarded[-1]
        self.assertIsNone(record.name)
        self.assertNotIn("mcp-name", record.headers)

    async def test_resources_read_mcp_name_is_the_uri(self) -> None:
        response = await self.post("resources/read", {"uri": "forecast://regions"})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.stack.gateway.forwarded[-1].headers["mcp-name"], "forecast://regions")
        self.assertIn("north", response.json()["result"]["contents"][0]["text"])

    async def test_resources_read_with_other_uri_in_mcp_name_rejected(self) -> None:
        response = await self.post("resources/read", {"uri": "forecast://regions"}, headers={"Mcp-Name": "forecast://other"})
        self.assert_header_mismatch(response)

    async def test_missing_mcp_method_rejected_400_32020(self) -> None:
        self.assert_header_mismatch(await self.post("tools/list", omit=("Mcp-Method",)))

    async def test_mcp_method_that_disagrees_with_body_rejected(self) -> None:
        # The header claims a method that needs no scope; the body asks for a write.
        token = self.token(["forecast:read"])
        response = await self.post("tools/call", booking(), token=token, headers={"Mcp-Method": "tools/list"})
        self.assert_header_mismatch(response)

    async def test_missing_mcp_name_on_tools_call_rejected(self) -> None:
        self.assert_header_mismatch(await self.post("tools/call", forecast(), omit=("Mcp-Name",)))

    async def test_missing_protocol_version_rejected_400_32020(self) -> None:
        self.assert_header_mismatch(await self.post("tools/list", omit=("MCP-Protocol-Version",)))

    async def test_older_protocol_version_rejected_400_32022(self) -> None:
        response = await self.post("tools/list", headers={"MCP-Protocol-Version": "2025-06-18"})
        self.assert_header_mismatch(response, code=-32022)
        self.assertEqual(response.json()["error"]["data"]["supported"], [VERSION])

    async def test_duplicate_routing_header_rejected(self) -> None:
        self.assert_header_mismatch(await self.post("tools/list", headers=[("Mcp-Method", "tools/list")]))

    async def test_browser_origin_rejected_403(self) -> None:
        response = await self.post("tools/list", headers={"Origin": "https://attacker.example"})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(self.stack.gateway.forwarded, [])

    async def test_get_on_mcp_endpoint_returns_405(self) -> None:
        response = await self.http.get(self.stack.url, headers={"Authorization": f"Bearer {self.token([])}"})
        self.assertEqual(response.status_code, 405)


class McpParamTests(GatewayTestCase):
    """SEP-2243: a nonsecret `region` argument is copied into Mcp-Param-Region."""

    async def test_valid_region_annotation_is_mirrored_and_validated(self) -> None:
        client = self.host(["forecast:read"])
        tools = {tool["name"]: tool for tool in await client.list_tools()}
        self.assertEqual(tools["get_forecast"]["inputSchema"]["properties"]["region"]["x-mcp-header"], "Region")
        result = await client.call_tool("get_forecast", {"region": "south"})
        self.assertEqual(result["summary"], "Warm, light wind")
        self.assertEqual(client.sent_headers[-1]["Mcp-Param-Region"], "south")
        self.assertEqual(self.stack.gateway.forwarded[-1].headers["mcp-param-region"], "south")

    def test_invalid_annotation_rejected_at_registration(self) -> None:
        cases = {"number type": annotated("Ratio", float), "space": annotated("Bad Header"), "empty": annotated("")}
        for label, kind in cases.items():
            with self.subTest(label):
                server = MCPServer("invalid")
                with self.assertRaises(InvalidSignature):

                    @server.tool()
                    def broken(value: kind) -> str:  # type: ignore[valid-type]
                        return str(value)

        with self.subTest("case-insensitive duplicate"):
            server = MCPServer("invalid")
            with self.assertRaises(InvalidSignature):

                @server.tool()
                def duplicate(a: annotated("Region"), b: annotated("region")) -> str:  # type: ignore[valid-type]
                    return a + b

    async def test_client_excludes_tool_with_invalid_annotation(self) -> None:
        good = {"type": "object", "properties": {"region": {"type": "string", "x-mcp-header": "Region"}}}
        bad = {"type": "object", "properties": {"ratio": {"type": "number", "x-mcp-header": "Ratio"}}}

        def reply(request: httpx2.Request) -> httpx2.Response:
            tools = [{"name": "good", "inputSchema": good}, {"name": "bad", "inputSchema": bad}]
            return httpx2.Response(200, json={"jsonrpc": "2.0", "id": 1, "result": {"tools": tools}})

        async with httpx2.AsyncClient(transport=httpx2.MockTransport(reply)) as fake:
            client = HostClient(self.stack.url, fake, authorization_server=FakeAuthorizationServer(), scopes=[])
            with self.assertLogs("gateway-lab.client", "WARNING") as logs:
                kept = await client.list_tools()
        self.assertEqual([tool["name"] for tool in kept], ["good"])
        self.assertNotIn("bad", client.header_maps)
        self.assertIn("only permitted on integer/string/boolean", logs.output[0])

    async def test_region_header_body_mismatch_rejected_400_32020_not_forwarded(self) -> None:
        self.assert_header_mismatch(await self.post("tools/call", forecast("north"), headers={"Mcp-Param-Region": "south"}))

    async def test_missing_region_header_rejected(self) -> None:
        self.assert_header_mismatch(await self.post("tools/call", forecast(), omit=("Mcp-Param-Region",)))

    async def test_duplicate_region_header_rejected(self) -> None:
        self.assert_header_mismatch(await self.post("tools/call", forecast(), headers=[("Mcp-Param-Region", "north")]))

    async def test_base64_region_decoded_and_malformed_rejected(self) -> None:
        ok = await self.post("tools/call", forecast("north"), headers={"Mcp-Param-Region": "=?base64?bm9ydGg=?="})
        self.assertEqual(ok.status_code, 200, ok.text)
        self.stack.gateway.forwarded.clear()
        self.stack.provider.requests.clear()
        bad = await self.post("tools/call", forecast("north"), headers={"Mcp-Param-Region": "=?base64?!!!?="})
        self.assert_header_mismatch(bad)

    async def test_unrecognized_mcp_param_forwarded_and_grants_nothing(self) -> None:
        extra = {"Mcp-Param-Role": "admin", "X-Forwarded-User": "admin"}
        response = await self.post("tools/call", forecast(), headers=extra)
        self.assertEqual(response.status_code, 200, response.text)
        forwarded = self.stack.gateway.forwarded[-1].headers
        self.assertEqual(forwarded["mcp-param-role"], "admin")
        self.assertNotIn("x-forwarded-user", forwarded)
        denied = await self.post("tools/call", booking(), headers={"Mcp-Param-Scope": "slots:book", **extra})
        self.assertEqual(denied.status_code, 403)
        self.assertEqual(self.stack.store.side_effects, 0)


class AuthorizationTests(GatewayTestCase):
    """Identity comes from a validated token. Issuer and scope checks are separate."""

    async def test_missing_token_401_with_resource_metadata(self) -> None:
        response = await self.post("tools/list", omit=("Authorization",))
        self.assertEqual(response.status_code, 401)
        challenge = parse_challenge(response.headers["www-authenticate"])
        self.assertNotIn("error", challenge)
        self.assertEqual(challenge["scope"], "forecast:read")
        metadata = (await self.http.get(challenge["resource_metadata"])).json()
        self.assertEqual(metadata["resource"], self.stack.url)
        self.assertEqual(metadata["authorization_servers"], [tokens.ISSUER])

    async def assert_invalid_token(self, token: str, reason: str) -> None:
        response = await self.post("tools/call", booking(), token=token)
        self.assertEqual(response.status_code, 401)
        challenge = parse_challenge(response.headers["www-authenticate"])
        self.assertEqual(challenge["error"], "invalid_token")
        self.assertIn(reason, challenge["error_description"])
        self.assertEqual(self.stack.gateway.forwarded, [])
        self.assertEqual(self.stack.store.side_effects, 0)

    async def test_wrong_issuer_401_even_with_every_scope(self) -> None:
        token = self.token(["forecast:read", "slots:book"], issuer="https://attacker.example")
        await self.assert_invalid_token(token, "untrusted issuer")

    async def test_wrong_audience_401(self) -> None:
        token = self.token(["forecast:read", "slots:book"], audience="http://127.0.0.1:9/other/mcp")
        await self.assert_invalid_token(token, "different resource")

    async def test_expired_token_401(self) -> None:
        await self.assert_invalid_token(self.token(["forecast:read", "slots:book"], lifetime=-60), "expired")

    async def test_bad_signature_401(self) -> None:
        await self.assert_invalid_token(self.token(["forecast:read", "slots:book"], key="x" * 40), "signature")

    async def test_insufficient_scope_403_with_scope_param(self) -> None:
        # The issuer, audience, and signature are valid; only the scope is missing.
        response = await self.post("tools/call", booking(), token=self.token(["forecast:read"]))
        self.assertEqual(response.status_code, 403)
        challenge = parse_challenge(response.headers["www-authenticate"])
        self.assertEqual(challenge["error"], "insufficient_scope")
        self.assertEqual(challenge["scope"], "slots:book")
        self.assertTrue(challenge["resource_metadata"].endswith("/.well-known/oauth-protected-resource/mcp"))
        self.assertEqual(self.stack.gateway.forwarded, [])
        self.assertEqual(self.stack.store.side_effects, 0)

    async def test_resource_read_needs_forecast_scope(self) -> None:
        response = await self.post("resources/read", {"uri": "forecast://regions"}, token=self.token([]))
        self.assertEqual(response.status_code, 403)
        self.assertEqual(parse_challenge(response.headers["www-authenticate"])["scope"], "forecast:read")

    async def test_scope_hierarchy_admin_implies_book(self) -> None:
        response = await self.post("tools/call", booking(), token=self.token(["slots:admin"]))
        self.assertEqual(response.status_code, 200, response.text)
        self.assertFalse(response.json()["result"].get("isError"))
        self.assertEqual(self.stack.store.side_effects, 1)

    async def test_projected_headers_do_not_authorize(self) -> None:
        token = self.token(["forecast:read"])
        lying = {"Mcp-Name": "get_forecast", "Mcp-Param-Region": "north"}
        self.assert_header_mismatch(await self.post("tools/call", booking(), token=token, headers=lying))
        unknown = {"name": "delete_everything", "arguments": {"region": "north"}}
        self.assert_header_mismatch(await self.post("tools/call", unknown, token=token, headers={"Mcp-Name": "get_forecast"}))
        # When the headers tell the truth, the body still decides: no policy allows this tool.
        honest = await self.post("tools/call", unknown, token=token)
        self.assertEqual(honest.status_code, 403)
        self.assertEqual(honest.json()["error"], "access_denied")
        self.assertEqual(self.stack.gateway.forwarded, [])

    async def test_identity_comes_from_token_not_client_info_or_headers(self) -> None:
        spoof = {"X-Forwarded-User": "bob", "X-User-Id": "bob"}
        meta = {CLIENT_INFO_META_KEY: {"name": "bob", "version": "1.0.0"}}
        alice = await self.post("tools/call", booking(), token=self.token(["slots:book"]), headers=spoof, meta=meta)
        self.assertEqual(alice.status_code, 200, alice.text)
        self.assertEqual(self.stack.gateway.forwarded[-1].subject, "alice")
        self.assertNotIn("x-forwarded-user", self.stack.gateway.forwarded[-1].headers)
        self.assertEqual(list(self.stack.store.bookings), [("alice", KEY)])
        # Bob's token with the same operation key is a different caller, so it's a different booking.
        await self.post("tools/call", booking(), token=self.token(["slots:book"], subject="bob"))
        self.assertEqual(sorted(self.stack.store.bookings), [("alice", KEY), ("bob", KEY)])

    async def test_server_rechecks_scope_when_gateway_bypassed(self) -> None:
        response = await self.post("tools/call", booking(), token=self.token(["forecast:read"]), url=self.stack.upstream_url)
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()["result"]
        self.assertTrue(result["isError"])
        self.assertIn("slots:book", result["content"][0]["text"])
        self.assertEqual(self.stack.store.side_effects, 0)


class StepUpTests(GatewayTestCase):
    """Challenge, consent, token, retry: bounded, with refusal and RFC 9207 checks."""

    def book_slot_ids(self, client: HostClient) -> list[int]:
        return [i for i, h in zip(client.sent_ids, client.sent_headers) if h.get("Mcp-Name") == "book_slot"]

    async def test_step_up_challenge_consent_union_and_single_retry(self) -> None:
        issuer = FakeAuthorizationServer()
        client = self.host(["forecast:read"], issuer)
        await client.call_tool("get_forecast", {"region": "north"})
        result = await client.book_slot("north", "09:30")
        self.assertFalse(result["replayed"])
        union = ["forecast:read", "slots:book"]
        self.assertEqual(issuer.consent_prompts, [["forecast:read"], union])
        self.assertEqual([scopes for scopes, _ in issuer.token_requests], [["forecast:read"], union])
        self.assertEqual(issuer.token_requests[-1][1], self.stack.url)
        ids = self.book_slot_ids(client)
        self.assertEqual(len(ids), 2)
        self.assertNotEqual(ids[0], ids[1])
        self.assertEqual(client.step_up_attempts, {(self.stack.url, "tools/call:book_slot"): 1})
        self.assertEqual(tokens.verify(client.token, audience=self.stack.url).scopes, frozenset(union))
        await client.call_tool("get_forecast", {"region": "east"})
        self.assertEqual(len(issuer.consent_prompts), 2)
        self.assertEqual(self.stack.store.side_effects, 1)

    async def test_step_up_refusal_keeps_existing_access_and_does_not_loop(self) -> None:
        issuer = FakeAuthorizationServer(consent=lambda scopes: "slots:book" not in scopes)
        client = self.host(["forecast:read"], issuer)
        await client.call_tool("get_forecast", {"region": "north"})
        existing = client.token
        with self.assertRaises(StepUpDeclined):
            await client.book_slot("north", "09:30")
        self.assertEqual(client.token, existing)
        with self.assertRaises(AccessDenied):
            await client.book_slot("north", "09:30")
        self.assertEqual(len(issuer.consent_prompts), 2)
        self.assertEqual(len(issuer.token_requests), 1)
        self.assertEqual((await client.call_tool("get_forecast", {"region": "west"}))["region"], "west")
        self.assertEqual(self.stack.store.side_effects, 0)

    async def test_step_up_bounded_when_issuer_grants_subset(self) -> None:
        issuer = FakeAuthorizationServer(grantable=frozenset({"forecast:read"}))
        client = self.host(["forecast:read"], issuer)
        with self.assertRaises(AccessDenied) as denied:
            await client.book_slot("north", "09:30")
        self.assertEqual(denied.exception.challenge["scope"], "slots:book")
        self.assertEqual(len(issuer.consent_prompts), 2)
        self.assertEqual(len(self.book_slot_ids(client)), 2)
        self.assertEqual(self.stack.store.side_effects, 0)

    async def test_step_up_rejects_mismatched_iss_before_token_exchange(self) -> None:
        issuer = FakeAuthorizationServer()
        client = self.host(["forecast:read"], issuer)
        await client.call_tool("get_forecast", {"region": "north"})
        existing = client.token
        issuer.response_issuer = "https://attacker.example"
        with self.assertRaises(OAuthFlowError):
            await client.book_slot("north", "09:30")
        self.assertEqual(len(issuer.token_requests), 1)
        self.assertEqual(client.token, existing)

    async def test_step_up_rejects_missing_advertised_iss(self) -> None:
        issuer = FakeAuthorizationServer()
        client = self.host(["forecast:read"], issuer)
        await client.call_tool("get_forecast", {"region": "north"})
        issuer.response_issuer = None
        with self.assertRaises(OAuthFlowError):
            await client.book_slot("north", "09:30")
        self.assertEqual(len(issuer.token_requests), 1)


class TraceTests(GatewayTestCase):
    """SEP-414: W3C trace context travels in `_meta`, and each hop starts a child span."""

    def traced(self, **options: Any) -> HostClient:
        defaults = {"trace": KNOWN_ROOT, "tracestate": "lab=gateway", "baggage": "tenant=contoso,user.email=alice@example.com"}
        return self.host(["forecast:read"], **{**defaults, **options})

    async def test_trace_reaches_provider_with_same_trace_id_and_parent_links(self) -> None:
        result = await self.traced().call_tool("get_forecast", {"region": "north"})
        self.assertEqual(result["trace_id"], KNOWN_ROOT.trace_id)
        spans = self.stack.spans.spans()
        host = next(s for s in spans if s.service == "host" and s.name == "tools/call")
        gateway = next(s for s in spans if s.service == "gateway" and s.name.endswith("tools/call"))
        server = next(s for s in spans if s.service == "mcp-server")
        provider = next(s for s in spans if s.service == "provider")
        chain = [host, gateway, server, provider]
        self.assertEqual({s.trace_id for s in chain}, {KNOWN_ROOT.trace_id})
        self.assertEqual(len({s.span_id for s in chain} | {KNOWN_ROOT.span_id}), 5)
        self.assertEqual(host.parent_id, KNOWN_ROOT.span_id)
        self.assertEqual(gateway.parent_id, host.span_id)
        self.assertEqual(server.parent_id, host.span_id)
        self.assertEqual(provider.parent_id, server.span_id)
        sent = self.stack.provider.requests[-1]["traceparent"]
        self.assertEqual(sent, f"00-{KNOWN_ROOT.trace_id}-{server.span_id}-01")

    async def test_tracestate_forwarded_and_sensitive_baggage_dropped(self) -> None:
        await self.traced(
            baggage="tenant=contoso ; user.email=alice@example.com;private,user.email=alice@example.com"
        ).call_tool("get_forecast", {"region": "north"})
        seen = self.stack.provider.requests[-1]
        self.assertEqual(seen["tracestate"], "lab=gateway")
        self.assertEqual(seen["baggage"], "tenant=contoso")
        self.assertFalse(any("alice@example.com" in (value or "") for value in seen.values()))

    async def test_encoded_semicolon_in_allowed_baggage_value_is_preserved(self) -> None:
        await self.traced(baggage="tenant=contoso%3Bwest;private").call_tool("get_forecast", {"region": "west"})
        self.assertEqual(self.stack.provider.requests[-1]["baggage"], "tenant=contoso%3Bwest")

    async def test_user_token_never_reaches_provider(self) -> None:
        client = self.traced()
        await client.call_tool("get_forecast", {"region": "north"})
        self.assertEqual({r["authorization"] for r in self.stack.provider.requests}, {PROVIDER_CREDENTIAL})
        self.assertNotIn(client.token, json.dumps(self.stack.provider.requests))

    async def test_malformed_traceparent_starts_new_trace_not_rejected(self) -> None:
        meta = {"traceparent": "00-not-a-trace", "tracestate": "vendor=1"}
        response = await self.post("tools/call", forecast(), meta=meta)
        self.assertEqual(response.status_code, 200, response.text)
        seen = self.stack.provider.requests[-1]
        self.assertIsNotNone(parse_traceparent(seen["traceparent"]))
        self.assertIsNone(seen["tracestate"])

    async def test_sdk_client_propagates_trace_and_mirrors_region(self) -> None:
        root = otel_trace.SpanContext(
            int(KNOWN_ROOT.trace_id, 16), int(KNOWN_ROOT.span_id, 16), False, otel_trace.TraceFlags(1)
        )
        ambient = otel_trace.set_span_in_context(otel_trace.NonRecordingSpan(root))
        ambient = otel_baggage.set_baggage("tenant", "contoso", ambient)
        ambient = otel_baggage.set_baggage("user.email", "alice@example.com", ambient)
        attached = otel_context.attach(ambient)
        try:
            auth = {"Authorization": f"Bearer {self.token(['forecast:read'])}"}
            async with httpx2.AsyncClient(headers=auth, trust_env=False, timeout=10) as http:
                async with Client(streamable_http_client(self.stack.url, http_client=http), mode=VERSION) as client:
                    await client.list_tools()
                    result = await client.call_tool("get_forecast", {"region": "west"})
        finally:
            otel_context.detach(attached)
        self.assertFalse(result.is_error)
        self.assertEqual(self.stack.gateway.forwarded[-1].headers["mcp-param-region"], "west")
        seen = self.stack.provider.requests[-1]
        provider_parent = parse_traceparent(seen["traceparent"])
        assert provider_parent is not None
        self.assertEqual(provider_parent.trace_id, KNOWN_ROOT.trace_id)
        self.assertEqual(seen["baggage"], "tenant=contoso")


class DroppedResponseTests(GatewayTestCase):
    """SEP-2575: no resumption. Retry with a new request ID; the operation key prevents a second write."""

    async def test_dropped_response_retry_new_id_same_key_single_side_effect(self) -> None:
        client = self.host(["forecast:read", "slots:book"])
        self.stack.gateway.drop_response_once(lambda message: message["params"].get("name") == "book_slot")
        result = await client.book_slot("east", "10:00")
        self.assertTrue(result["replayed"])
        self.assertEqual(self.stack.store.side_effects, 1)
        attempts = [r for r in self.stack.gateway.forwarded if r.name == "book_slot"]
        self.assertEqual(len(attempts), 2)
        self.assertNotEqual(attempts[0].request_id, attempts[1].request_id)
        self.assertEqual(attempts[0].arguments, attempts[1].arguments)
        self.assertEqual(self.stack.gateway.dropped, [attempts[0].request_id])
        every_header = [h.lower() for r in self.stack.gateway.forwarded for h in r.headers]
        every_header += [h.lower() for sent in client.sent_headers for h in sent]
        self.assertNotIn("last-event-id", every_header)

    async def test_fresh_key_retry_would_double_book(self) -> None:
        client = self.host(["slots:book"])
        self.stack.gateway.drop_response_once(lambda message: message["params"].get("name") == "book_slot")
        with self.assertRaises(ResponseLost):
            await client.call_tool("book_slot", booking(key="first-key-0123456789")["arguments"])
        await client.call_tool("book_slot", booking(key="second-key-012345678")["arguments"])
        self.assertEqual(self.stack.store.side_effects, 2)

    async def test_operation_key_reuse_with_different_args_rejected(self) -> None:
        client = self.host(["slots:book"])
        await client.call_tool("book_slot", booking(slot="09:30")["arguments"])
        with self.assertRaises(ToolFailed):
            await client.call_tool("book_slot", booking(slot="10:00")["arguments"])
        self.assertEqual(self.stack.store.side_effects, 1)


class DemoTests(unittest.TestCase):
    def test_documented_demo_output(self) -> None:
        result = subprocess.run(
            [sys.executable, "-W", "error", str(HERE / "client.py")],
            capture_output=True, text=True, timeout=60, check=True, cwd=HERE,
        )
        self.assertEqual(result.stdout.splitlines(), EXPECTED_DEMO)
        readme = (HERE.parent.parent / "README.md").read_text(encoding="utf-8")
        for line in EXPECTED_DEMO:
            self.assertIn(line, readme)


if __name__ == "__main__":
    unittest.main()
