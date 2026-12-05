"""Scenario-aware Python SDK client for the pinned July conformance suite.

Adapted from modelcontextprotocol/python-sdk@v2.3.0:
.github/actions/conformance/client.py. Automatic consent is ONLY for the
suite's loopback issuers and synthetic credentials, never a production host.

MIT License
Copyright (c) 2024 Anthropic, PBC

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import httpx2
from mcp import Client
from mcp import types
from mcp.client.auth import OAuthClientProvider, TokenStorage
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import AuthorizationCodeResult, OAuthClientInformationFull, OAuthClientMetadata, OAuthToken
from mcp.shared.exceptions import MCPError
from pydantic import AnyUrl

VERSION = "2026-07-28"
REQUIRED = frozenset(
    line.strip() for line in Path(__file__).with_name("required-client-scenarios.txt").read_text().splitlines()
    if line.strip() and not line.startswith("#")
)
LOG = logging.getLogger(__name__)


def require_loopback(url: str) -> None:
    """Limit every HTTP hop, including discovered issuer endpoints, to local fixtures."""
    parsed = urlsplit(url)
    if (parsed.scheme != "http" or parsed.hostname not in {"localhost", "127.0.0.1", "::1"}
            or parsed.username is not None or parsed.password is not None):
        raise ValueError("Conformance client accepts HTTP loopback fixture URLs only")


class LoopbackTransport(httpx2.AsyncHTTPTransport):
    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        require_loopback(str(request.url))
        return await super().handle_async_request(request)


async def record_request(request: httpx2.Request) -> None:
    if request.headers.get("content-type", "").startswith("application/json"):
        body = json.loads(await request.aread())
        if isinstance(body, dict) and body.get("jsonrpc") == "2.0":
            print(json.dumps({"direction": "sent", "message": body, "headers": {
                key: value for key, value in request.headers.items()
                if key.startswith("mcp-")
            }}), flush=True)


async def record_response(response: httpx2.Response) -> None:
    if response.headers.get("content-type", "").startswith("application/json"):
        body = json.loads(await response.aread())
        if isinstance(body, dict) and body.get("jsonrpc") == "2.0":
            print(json.dumps({"direction": "received", "status": response.status_code, "message": body}), flush=True)


def http_client(**kwargs) -> httpx2.AsyncClient:
    return httpx2.AsyncClient(
        transport=LoopbackTransport(trust_env=False), trust_env=False, timeout=30,
        event_hooks={"request": [record_request], "response": [record_response]}, **kwargs,
    )


class MemoryTokens(TokenStorage):
    def __init__(self) -> None:
        self.tokens: OAuthToken | None = None
        self.client_info: OAuthClientInformationFull | None = None

    async def get_tokens(self) -> OAuthToken | None:
        return self.tokens

    async def set_tokens(self, tokens: OAuthToken) -> None:
        self.tokens = tokens

    async def get_client_info(self) -> OAuthClientInformationFull | None:
        return self.client_info

    async def set_client_info(self, client_info: OAuthClientInformationFull) -> None:
        self.client_info = client_info


class LocalConsent:
    def __init__(self) -> None:
        self.result: AuthorizationCodeResult | None = None

    async def redirect(self, url: str) -> None:
        async with http_client() as http:
            response = await http.get(url, follow_redirects=False)
        if response.status_code not in {301, 302, 303, 307, 308}:
            raise RuntimeError(f"Local issuer did not redirect: HTTP {response.status_code}")
        location = response.headers["location"]
        require_loopback(location)
        parameters = parse_qs(urlsplit(location).query)
        self.result = AuthorizationCodeResult(
            code=parameters["code"][0],
            state=parameters.get("state", [None])[0],
            iss=parameters.get("iss", [None])[0],
        )

    async def callback(self) -> AuthorizationCodeResult:
        if self.result is None:
            raise RuntimeError("Local consent callback ran before the authorization redirect")
        result, self.result = self.result, None
        return result


async def elicit(context, parameters):
    content = {"confirmed": True}
    if isinstance(parameters, types.ElicitRequestFormParams):
        content.update({
            name: schema["default"]
            for name, schema in parameters.requested_schema.get("properties", {}).items()
            if "default" in schema
        })
    return types.ElicitResult(action="accept", content=content)


async def sample(context, parameters):
    return types.CreateMessageResult(
        role="assistant", content=types.TextContent(type="text", text=""), model="local-conformance-stub",
    )


async def roots(context):
    return types.ListRootsResult(roots=[])


def required_arguments(schema: dict) -> dict:
    examples = {"string": "x", "integer": 0, "number": 0, "boolean": False, "object": {}, "array": [], "null": None}
    properties = schema.get("properties", {})
    return {name: examples[properties[name]["type"]] for name in schema.get("required", [])}


async def authorization(url: str, context: dict) -> OAuthClientProvider:
    storage = MemoryTokens()
    if context.get("client_id"):
        await storage.set_client_info(OAuthClientInformationFull(
            client_id=context["client_id"], client_secret=context.get("client_secret"),
            redirect_uris=[AnyUrl("http://localhost:3000/callback")],
            token_endpoint_auth_method="client_secret_basic" if context.get("client_secret") else "none",
        ))
    consent = LocalConsent()
    return OAuthClientProvider(
        server_url=url, storage=storage,
        client_metadata=OAuthClientMetadata(
            client_name="curriculum-conformance-client",
            redirect_uris=[AnyUrl("http://localhost:3000/callback")],
            grant_types=["authorization_code", "refresh_token"], response_types=["code"],
        ),
        redirect_handler=consent.redirect, callback_handler=consent.callback,
        client_metadata_url="https://conformance-test.local/client-metadata.json",
    )


async def exercise(client: Client, scenario: str, context: dict) -> None:
    tools = await client.list_tools()
    if scenario in {"tools_call", "request-metadata"}:
        await client.call_tool("add_numbers", {"a": 5, "b": 3})
    elif scenario == "http-standard-headers":
        if tools.tools:
            tool = tools.tools[0]
            await client.call_tool(tool.name, required_arguments(tool.input_schema))
        resources = await client.list_resources()
        if resources.resources:
            await client.read_resource(resources.resources[0].uri)
        prompts = await client.list_prompts()
        if prompts.prompts:
            await client.get_prompt(prompts.prompts[0].name)
    elif scenario == "http-invalid-tool-headers":
        for tool in tools.tools:
            await client.call_tool(tool.name, required_arguments(tool.input_schema))
    elif scenario == "http-custom-headers":
        surfaced = {tool.name for tool in tools.tools}
        for call in context["toolCalls"]:
            if call["name"] in surfaced:
                await client.call_tool(call["name"], call.get("arguments", {}))
    elif scenario == "sep-2322-client-request-state":
        for name in ("test_mrtr_echo_state", "test_mrtr_unrelated", "test_mrtr_no_state", "test_mrtr_no_result_type"):
            result = await client.call_tool(name, {})
            if not isinstance(result, types.CallToolResult):
                raise AssertionError(f"{name} did not finish the MRTR loop")
    elif scenario.startswith("auth/") and tools.tools:
        try:
            await client.call_tool(tools.tools[0].name, {})
        except (MCPError, httpx2.HTTPError) as error:
            # Denial/retry-limit scenarios judge the observed OAuth exchange.
            LOG.error("Local authorization fixture rejected the tool call: %s", error)


async def run(url: str, scenario: str, context: dict) -> None:
    require_loopback(url)
    auth = await authorization(url, context) if scenario.startswith("auth/") else None
    mode = "auto"
    if scenario == "json-schema-ref-no-deref":
        # This pinned upstream mock speaks only the older lifecycle, as documented
        # by the tagged SDK driver. Never describe this one check as July wire proof.
        mode = "legacy"
    print(json.dumps({"scenario": scenario, "required_revision": VERSION, "mode": mode}), flush=True)
    async with http_client(auth=auth) as http:
        transport = streamable_http_client(url=url, http_client=http)
        async with Client(
            transport, mode=mode, client_info=types.Implementation(name="curriculum-conformance", version="1.0.0"),
            sampling_callback=sample, list_roots_callback=roots, elicitation_callback=elicit,
        ) as client:
            await exercise(client, scenario, context)


def main() -> int:
    logging.basicConfig(level=logging.WARNING, stream=sys.stderr)
    if len(sys.argv) != 2:
        raise ValueError("Usage: client.py <loopback-server-url> (invoke through the conformance runner)")
    scenario = os.environ["MCP_CONFORMANCE_SCENARIO"]
    if os.environ.get("MCP_CONFORMANCE_PROTOCOL_VERSION") != VERSION:
        raise ValueError(f"Only the frozen {VERSION} requirement set is supported")
    if scenario not in REQUIRED:
        print(f"UNSUPPORTED informational scenario: {scenario}", file=sys.stderr)
        return 2
    context = json.loads(os.environ.get("MCP_CONFORMANCE_CONTEXT", "{}"))
    asyncio.run(run(sys.argv[1], scenario, context))
    return 0


if __name__ == "__main__":
    sys.exit(main())
