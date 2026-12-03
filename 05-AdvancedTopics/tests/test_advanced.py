"""Behavior and protocol regressions for the current advanced lesson examples."""

import asyncio
import base64
import io
import socket
import struct
import wave
import zlib

import httpx
import pytest
import uvicorn
from mcp import Client, ClientSession, types
from mcp.server.mcpserver.exceptions import ToolError
from mcp.shared.exceptions import MCPError

from advanced_client import choose_audience
from advanced_server import ContextStore, create_server
from http_server import create_app
from queue_transport import create_server as queue_server, queue_connection


def test_context_authorization_expiry_and_revocation(monkeypatch):
    store = ContextStore()
    handle = store.open("alice", "weather")
    assert "timestamps" in store.read("alice", handle)
    for principal, value in [("bob", handle), ("alice", "forged")]:
        with pytest.raises(ToolError, match="unavailable"):
            store.read(principal, value)
    store.close("alice", handle)
    with pytest.raises(ToolError, match="unavailable"):
        store.read("alice", handle)
    handle = store.open("alice", "weather")
    monkeypatch.setattr("advanced_server.time.monotonic", lambda: float("inf"))
    with pytest.raises(ToolError, match="unavailable"):
        store.read("alice", handle)


@pytest.mark.parametrize("document", ["../security", "/etc/passwd", "file:///C:/Windows", "unknown"])
def test_context_rejects_untrusted_paths(document):
    with pytest.raises(ToolError, match="Unknown"):
        ContextStore().open("alice", document)


def test_modern_sdk_discovery_features_and_mrtr():
    async def scenario():
        async with Client(create_server(), mode="2026-07-28", elicitation_callback=choose_audience) as client:
            discovery = types.DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            assert client.protocol_version == "2026-07-28"
            assert discovery.result_type == "complete"
            assert discovery.ttl_ms >= 0
            assert discovery.cache_scope in {"public", "private"}
            first = await client.list_tools(cache_mode="reload")
            second = await client.list_tools(cache_mode="reload")
            assert [tool.name for tool in first.tools] == [tool.name for tool in second.tools]
            assert first.result_type == "complete"
            assert (await client.list_resources()).resources
            assert (await client.list_resource_templates()).resource_templates
            assert (await client.read_resource("lesson://documents/weather")).result_type == "complete"
            assert (await client.list_prompts()).prompts
            assert (await client.get_prompt("review_evidence", {"claim": "test"})).result_type == "complete"
            interim = await client.session.call_tool(
                "prepare_brief", {"topic": "MCP"}, allow_input_required=True
            )
            assert isinstance(interim, types.InputRequiredResult)
            assert interim.result_type == "input_required"
            assert interim.request_state is None
            request = interim.input_requests["audience"]
            assert request.method == "elicitation/create"
            assert request.params.requested_schema["type"] == "object"
            complete = await client.session.call_tool(
                "prepare_brief",
                {"topic": "MCP"},
                input_responses={"audience": types.ElicitResult(action="accept", content={"audience": "developer"})},
                request_state=interim.request_state,
            )
            assert complete.result_type == "complete"
            assert complete.structured_content == {"result": "developer brief about MCP"}
            assert (await client.call_tool("prepare_brief", {"topic": "MCP"})).result_type == "complete"
            media = await client.call_tool("media_preview")
            assert [part.type for part in media.content] == ["text", "image", "audio"]
            image = base64.b64decode(media.content[1].data)
            assert image.startswith(b"\x89PNG\r\n\x1a\n")
            offset = 8
            while offset < len(image):
                length = struct.unpack("!I", image[offset:offset + 4])[0]
                chunk = image[offset + 4:offset + 8 + length]
                checksum = struct.unpack("!I", image[offset + 8 + length:offset + 12 + length])[0]
                assert zlib.crc32(chunk) == checksum
                if chunk[:4] == b"IDAT":
                    assert len(zlib.decompress(chunk[4:])) == 3
                offset += length + 12
            with wave.open(io.BytesIO(base64.b64decode(media.content[2].data))) as audio:
                assert audio.getnframes() == 800
            assert (await client.call_tool("route_query", {"topic": "security"})).structured_content["source"] == "security"
            assert (await client.call_tool("route_query", {"topic": "http://attacker.invalid"})).is_error
            progress = []

            async def on_progress(value, total, message):
                progress.append((value, total))

            streamed = await client.call_tool("stream_observations", {"count": 3}, progress_callback=on_progress)
            assert streamed.structured_content["result"][-1] == {"sequence": 2, "value": 4}
            assert progress == [(1, 3), (2, 3), (3, 3)]
            with pytest.raises(MCPError) as missing:
                await client.read_resource("lesson://missing")
            assert missing.value.code == -32602
            for action in ("decline", "cancel"):
                cancelled = await client.session.call_tool(
                    "prepare_brief", {"topic": "MCP"},
                    input_responses={"audience": types.ElicitResult(action=action)},
                )
                assert cancelled.is_error
                assert "cancelled" in cancelled.content[0].text

    asyncio.run(scenario())


def test_mrtr_requires_form_capability():
    async def scenario():
        async with Client(create_server(), mode="2026-07-28") as client:
            result = await client.call_tool("prepare_brief", {"topic": "MCP"})
            assert result.is_error
            assert "form elicitation support" in result.content[0].text

    asyncio.run(scenario())


def test_cancelled_observations_leave_client_usable():
    async def scenario():
        async with Client(create_server(), mode="2026-07-28") as client:
            request = asyncio.create_task(client.call_tool("stream_observations", {"count": 10}))
            await asyncio.sleep(0.025)
            request.cancel()
            with pytest.raises(asyncio.CancelledError):
                await request
            result = await client.call_tool("route_query", {"topic": "weather"})
            assert result.structured_content["source"] == "weather"

    asyncio.run(asyncio.wait_for(scenario(), timeout=10))


def test_http_request_contract_and_boundary():
    async def scenario():
        app = create_app()
        async with app.router.lifespan_context(app):
            async with httpx.AsyncClient(
                transport=httpx.ASGITransport(app=app), base_url="http://127.0.0.1:8000"
            ) as client:
                def request(method="server/discover", version="2026-07-28", **params):
                    return {
                        "jsonrpc": "2.0", "id": 1, "method": method,
                        "params": {
                            "_meta": {
                                "io.modelcontextprotocol/protocolVersion": version,
                                "io.modelcontextprotocol/clientCapabilities": {},
                                "io.modelcontextprotocol/clientInfo": {"name": "Module05Test", "version": "1.0"},
                            },
                            **params,
                        },
                    }

                headers = {
                    "Accept": "application/json, text/event-stream",
                    "MCP-Protocol-Version": "2026-07-28",
                    "Mcp-Method": "server/discover",
                }
                response = await client.post("/mcp", headers=headers, json=request())
                assert response.status_code == 200
                assert response.json()["result"]["resultType"] == "complete"
                assert "Mcp-Session-Id" not in response.headers
                bad_version = await client.post(
                    "/mcp",
                    headers={**headers, "MCP-Protocol-Version": "2099-01-01"},
                    json=request(version="2099-01-01"),
                )
                assert bad_version.json()["error"]["code"] == -32022
                for extra in [{"Origin": "https://attacker.invalid"}, {"Host": "attacker.invalid"}]:
                    denied = await client.post("/mcp", headers={**headers, **extra}, json=request())
                    assert denied.status_code in {403, 421}
                mismatch = await client.post("/mcp", headers={**headers, "Mcp-Method": "tools/list"}, json=request())
                assert mismatch.json()["error"]["code"] == -32020
                tools = await client.post(
                    "/mcp", headers={**headers, "Mcp-Method": "tools/list"}, json=request("tools/list")
                )
                assert tools.json()["result"]["tools"][0]["name"] == "add"
                added = await client.post(
                    "/mcp",
                    headers={**headers, "Mcp-Method": "tools/call", "Mcp-Name": "add"},
                    json=request("tools/call", name="add", arguments={"a": 2, "b": 3}),
                )
                assert added.json()["result"]["structuredContent"] == {"result": 5}
                for method in ["ping", "logging/setLevel"]:
                    removed = await client.post(
                        "/mcp", headers={**headers, "Mcp-Method": method}, json=request(method)
                    )
                    assert removed.json()["error"]["code"] == -32601
                assert (
                    await client.get(
                        "/mcp",
                        headers={"Accept": "text/event-stream", "MCP-Protocol-Version": "2026-07-28"},
                    )
                ).status_code == 405

    asyncio.run(asyncio.wait_for(scenario(), timeout=20))


def test_queue_transport_roundtrip_and_validation():
    async def scenario():
        async with queue_connection(queue_server()) as streams:
            async with ClientSession(*streams) as client:
                discovery = await client.discover()
                assert discovery.supported_versions == ["2026-07-28"]
                assert (await client.list_tools()).tools[0].name == "echo"
                result = await client.call_tool("echo", {"text": "queue roundtrip"})
                assert result.result_type == "complete"
                assert result.content[0].text == "queue roundtrip"
                for name, arguments in [("echo", {"text": ""}), ("unknown", {"text": "test"})]:
                    with pytest.raises(MCPError) as invalid:
                        await client.call_tool(name, arguments)
                    assert invalid.value.code == -32602

    asyncio.run(asyncio.wait_for(scenario(), timeout=10))


def test_official_client_real_http_roundtrip():
    async def scenario():
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen(128)
            port = listener.getsockname()[1]
            server = uvicorn.Server(uvicorn.Config(create_app(), log_level="warning"))
            serving = asyncio.create_task(server.serve(sockets=[listener]))
            try:
                async with asyncio.timeout(10):
                    while not server.started:
                        if serving.done():
                            await serving
                            raise RuntimeError("HTTP server exited before readiness")
                        await asyncio.sleep(0.05)
                async with Client(f"http://127.0.0.1:{port}/mcp", mode="2026-07-28") as client:
                    discovery = types.DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
                    client.session.adopt(discovery)
                    assert client.protocol_version == "2026-07-28"
                    assert (await client.call_tool("add", {"a": 2, "b": 3})).structured_content == {"result": 5}
                    assert (await client.list_resources()).resources == []
                    assert (await client.list_prompts()).prompts == []
            finally:
                server.should_exit = True
                await asyncio.wait_for(serving, timeout=10)

    asyncio.run(asyncio.wait_for(scenario(), timeout=30))
