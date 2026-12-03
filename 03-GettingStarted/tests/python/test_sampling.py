"""MRTR success and SDK-sealed state rejection on both lesson variants."""

import asyncio
import os
import sys
from unittest.mock import AsyncMock

import httpx2
from mcp import Client, MCPError, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.server.mcpserver import RequestStateSecurity
from mcp.types import CreateMessageResult, InputRequiredResult, TextContent
import pytest

from conftest import MODULE, VERSION, discover

CASES = [
    ("14-sampling/code/python", "create_blog", {"title": "Python", "content": "Named after Monty Python."}, "get_blogs", "abstract"),
    ("14-sampling/solution/python", "create_product", {"product_name": "paprika", "keywords": "red, vegetable"}, "get_products", "description"),
]


def completion():
    return CreateMessageResult(
        role="assistant", content=TextContent(type="text", text="A generated description."),
        model="mock-provider-in-tests-only", stop_reason="endTurn",
    )


@pytest.mark.anyio
@pytest.mark.parametrize("root,tool,arguments,listing,field", CASES, ids=[row[0] for row in CASES])
async def test_mrtr_callback_and_catalog(sample, root, tool, arguments, listing, field):
    module = sample(root)
    calls = []

    async def callback(context, params):
        calls.append(params)
        return completion()

    async with Client(module.create_server(), mode=VERSION, sampling_callback=callback) as client:
        assert VERSION in (await discover(client)).supported_versions
        assert {tool.name for tool in (await client.list_tools()).tools} == {tool, listing}
        result = await client.call_tool(tool, arguments)
        assert not result.is_error
        assert result.structured_content[field] == completion().content.text
        assert result.structured_content["id"] == 1
        catalog = await client.call_tool(listing, {})
        assert not catalog.is_error
        assert catalog.structured_content["result"] == [result.structured_content]
        assert len(calls) == 1


@pytest.mark.anyio
@pytest.mark.parametrize("root,tool,arguments,listing,field", CASES, ids=[row[0] for row in CASES])
async def test_mrtr_intermediate_tamper_and_cross_request_replay(sample, root, tool, arguments, listing, field):
    module = sample(root)

    async def callback(context, params):
        return completion()

    async with Client(module.create_server(), mode=VERSION, sampling_callback=callback) as client:
        await discover(client)
        pending = await client.session.call_tool(tool, arguments, allow_input_required=True)
        assert isinstance(pending, InputRequiredResult)
        assert pending.result_type == "input_required"
        assert pending.request_state
        assert pending.input_requests
        assert all(request.method == "sampling/createMessage" for request in pending.input_requests.values())
        responses = {name: completion() for name in pending.input_requests}
        for name, args, state in [
            (tool, arguments, "tampered." + pending.request_state),
            (tool, {**arguments, next(iter(arguments)): "different"}, pending.request_state),
            (listing, {}, pending.request_state),
        ]:
            with pytest.raises(MCPError, match="Invalid or expired requestState") as error:
                await client.session.call_tool(
                    name, args, input_responses=responses, request_state=state,
                    allow_input_required=True,
                )
            assert error.value.error.code == -32602
        result = await client.session.call_tool(
            tool, arguments, input_responses=responses, request_state=pending.request_state,
            allow_input_required=True,
        )
        assert not result.is_error
        assert result.structured_content[field] == completion().content.text
        repeated = await client.session.call_tool(
            tool, arguments, input_responses=responses, request_state=pending.request_state,
            allow_input_required=True,
        )
        # State sealing is not an exactly-once side-effect guarantee.
        assert repeated.structured_content["id"] == result.structured_content["id"] + 1


@pytest.mark.anyio
@pytest.mark.parametrize("root,tool,arguments,listing,field", CASES, ids=[row[0] for row in CASES])
async def test_mrtr_expiry_and_missing_callback(sample, root, tool, arguments, listing, field):
    module = sample(root)

    async def callback(context, params):
        return completion()

    server = module.create_server(state_security=RequestStateSecurity(keys=[os.urandom(32)], ttl=0.01))
    async with Client(server, mode=VERSION, sampling_callback=callback) as client:
        await discover(client)
        pending = await client.session.call_tool(tool, arguments, allow_input_required=True)
        await asyncio.sleep(0.1)
        with pytest.raises(MCPError, match="Invalid or expired requestState"):
            await client.session.call_tool(
                tool, arguments, request_state=pending.request_state,
                input_responses={name: completion() for name in pending.input_requests},
                allow_input_required=True,
            )
    async with Client(module.create_server(), mode=VERSION) as client:
        await discover(client)
        with pytest.raises(MCPError):
            await client.call_tool(tool, arguments)


@pytest.mark.anyio
async def test_real_provider_callback_is_mocked_only_at_provider_boundary(sample, monkeypatch):
    provider = sample("14-sampling/code/python", "provider.py")
    server = sample("14-sampling/solution/python").create_server()
    generate = AsyncMock(return_value="A red vegetable.")
    monkeypatch.setattr(provider, "generate_text", generate)
    monkeypatch.setenv("OPENAI_MODEL", "test-model")
    async with Client(server, mode=VERSION, sampling_callback=provider.handle_sampling) as client:
        await discover(client)
        result = await client.call_tool("create_product", {"product_name": "paprika", "keywords": "red"})
        assert result.structured_content["description"] == "A red vegetable."
        generate.assert_awaited_once()


@pytest.mark.anyio
async def test_direct_provider_comparison_retains_catalog(sample, monkeypatch):
    direct = sample("14-sampling/code/python", "server_direct_llm.py")
    generate = AsyncMock(return_value="A provider-generated abstract.")
    monkeypatch.setattr(direct, "generate_text", generate)
    async with Client(direct.create_server(), mode=VERSION) as client:
        await discover(client)
        for expected in [1, 2]:
            result = await client.call_tool("create_blog", {"title": "Python", "content": "Monty Python"})
            assert result.structured_content["id"] == expected
        catalog = await client.call_tool("get_blogs", {})
        assert len(catalog.structured_content["result"]) == 2


@pytest.mark.anyio
async def test_product_mrtr_over_real_stdio():
    async def callback(context, params):
        return completion()

    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(MODULE / "14-sampling/solution/python/server.py")],
    )
    async with Client(parameters, mode=VERSION, sampling_callback=callback) as client:
        assert VERSION in (await discover(client)).supported_versions
        result = await client.call_tool("create_product", {"product_name": "paprika", "keywords": "red"})
        assert result.structured_content["id"] == 1
        assert (await client.call_tool("get_products", {})).structured_content["result"] == [result.structured_content]
        with pytest.raises(MCPError) as error:
            await client.session.send_discover("1900-01-01")
        assert error.value.error.code == -32022


@pytest.mark.anyio
async def test_blog_mrtr_over_real_stateless_http(sample, serve):
    module = sample("14-sampling/code/python")
    requests = []

    async def callback(context, params):
        return completion()

    async def record(request):
        requests.append(request)

    with serve(module.app) as url:
        async with httpx2.AsyncClient(
            event_hooks={"request": [record]}, timeout=httpx2.Timeout(30, read=30),
        ) as http:
            async with Client(
                streamable_http_client(url + "/mcp", http_client=http),
                mode=VERSION, sampling_callback=callback, cache=None,
            ) as client:
                discovery = await discover(client)
                assert VERSION in discovery.supported_versions
                assert discovery.result_type == "complete"
                assert discovery.ttl_ms >= 0
                assert discovery.cache_scope in {"public", "private"}
                assert {tool.name for tool in (await client.list_tools()).tools} == {"create_blog", "get_blogs"}
                result = await client.call_tool("create_blog", {"title": "Python", "content": "Monty Python"})
                assert result.structured_content["id"] == 1
                assert (await client.call_tool("get_blogs", {})).structured_content["result"] == [result.structured_content]
        assert len(requests) >= 5
        assert all(request.method == "POST" for request in requests)
        assert all("mcp-session-id" not in request.headers for request in requests)
