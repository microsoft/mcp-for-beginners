"""Preserve continuation protections without adopting deprecated Sampling."""

import asyncio
import os
from pathlib import Path
import sys

import httpx2
from mcp import Client, MCPError, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.server.mcpserver import RequestStateSecurity
from mcp.types import ElicitResult, InputRequiredResult
import pytest

from conftest import VERSION, discover
from mrtr_fixture import create_server, security

ARGUMENTS = {"value": "test entry"}


async def approve(context, params):
    return ElicitResult(action="accept", content={"confirmed": True})


@pytest.mark.anyio
async def test_mrtr_intermediate_tamper_and_cross_request_replay():
    async with Client(create_server(), mode=VERSION, elicitation_callback=approve) as client:
        await discover(client)
        pending = await client.session.call_tool("record", ARGUMENTS, allow_input_required=True)
        assert isinstance(pending, InputRequiredResult)
        assert pending.result_type == "input_required"
        assert pending.request_state
        assert pending.input_requests
        assert all(request.method == "elicitation/create" for request in pending.input_requests.values())
        assert (await client.call_tool("list_records", {})).structured_content["result"] == []
        responses = {name: await approve(None, None) for name in pending.input_requests}
        for name, args, state in [
            ("record", ARGUMENTS, "tampered." + pending.request_state),
            ("record", {"value": "different"}, pending.request_state),
            ("list_records", {}, pending.request_state),
        ]:
            with pytest.raises(MCPError, match="Invalid or expired requestState") as error:
                await client.session.call_tool(
                    name, args, input_responses=responses, request_state=state,
                    allow_input_required=True,
                )
            assert error.value.error.code == -32602
        assert (await client.call_tool("list_records", {})).structured_content["result"] == []
        result = await client.session.call_tool(
            "record", ARGUMENTS, input_responses=responses, request_state=pending.request_state,
            allow_input_required=True,
        )
        assert result.result_type == "complete"
        assert not result.is_error
        assert result.structured_content == {"id": 1, **ARGUMENTS}
        repeated = await client.session.call_tool(
            "record", ARGUMENTS, input_responses=responses, request_state=pending.request_state,
            allow_input_required=True,
        )
        # State sealing is not an exactly-once side-effect guarantee.
        assert repeated.structured_content == {"id": 2, **ARGUMENTS}


@pytest.mark.anyio
async def test_mrtr_expiry_and_missing_callback():
    server = create_server(state_security=RequestStateSecurity(keys=[os.urandom(32)], ttl=0.01))
    async with Client(server, mode=VERSION, elicitation_callback=approve) as client:
        await discover(client)
        pending = await client.session.call_tool("record", ARGUMENTS, allow_input_required=True)
        assert isinstance(pending, InputRequiredResult)
        await asyncio.sleep(0.1)
        with pytest.raises(MCPError, match="Invalid or expired requestState") as error:
            await client.session.call_tool(
                "record", ARGUMENTS, request_state=pending.request_state,
                input_responses={name: await approve(None, None) for name in pending.input_requests},
                allow_input_required=True,
            )
        assert error.value.error.code == -32602
        assert (await client.call_tool("list_records", {})).structured_content["result"] == []
    async with Client(create_server(), mode=VERSION) as client:
        await discover(client)
        with pytest.raises(MCPError) as error:
            await client.call_tool("record", ARGUMENTS)
        assert error.value.error.code == -32021


@pytest.mark.anyio
@pytest.mark.parametrize("action,confirmed", [("accept", False), ("decline", None), ("cancel", None)])
async def test_mrtr_without_approval_does_not_write(action, confirmed):
    async def refuse(context, params):
        return ElicitResult(
            action=action, content={"confirmed": confirmed} if action == "accept" else None,
        )

    async with Client(create_server(), mode=VERSION, elicitation_callback=refuse) as client:
        await discover(client)
        assert (await client.call_tool("record", ARGUMENTS)).is_error
        assert (await client.call_tool("list_records", {})).structured_content["result"] == []


@pytest.mark.anyio
async def test_mrtr_over_real_stdio():
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("mrtr_fixture.py"))],
    )
    async with Client(parameters, mode=VERSION, elicitation_callback=approve) as client:
        assert VERSION in (await discover(client)).supported_versions
        result = await client.call_tool("record", ARGUMENTS)
        assert result.structured_content == {"id": 1, **ARGUMENTS}
        assert (await client.call_tool("list_records", {})).structured_content["result"] == [result.structured_content]
        with pytest.raises(MCPError) as error:
            await client.session.send_discover("1900-01-01")
        assert error.value.error.code == -32022


@pytest.mark.anyio
async def test_mrtr_over_real_stateless_http(serve):
    app = create_server().streamable_http_app(
        stateless_http=True, host="127.0.0.1", transport_security=security,
    )
    requests = []

    async def record_request(request):
        requests.append(request)

    with serve(app) as url:
        async with httpx2.AsyncClient(
            event_hooks={"request": [record_request]}, timeout=httpx2.Timeout(30, read=30),
        ) as http:
            async with Client(
                streamable_http_client(url + "/mcp", http_client=http),
                mode=VERSION, elicitation_callback=approve, cache=None,
            ) as client:
                discovery = await discover(client)
                assert VERSION in discovery.supported_versions
                assert discovery.result_type == "complete"
                assert discovery.ttl_ms >= 0
                assert discovery.cache_scope in {"public", "private"}
                assert {tool.name for tool in (await client.list_tools()).tools} == {"record", "list_records"}
                result = await client.call_tool("record", ARGUMENTS)
                assert result.structured_content == {"id": 1, **ARGUMENTS}
                assert (await client.call_tool("list_records", {})).structured_content["result"] == [result.structured_content]
        assert len(requests) >= 5
        assert all(request.method == "POST" for request in requests)
        assert all("mcp-session-id" not in request.headers for request in requests)
