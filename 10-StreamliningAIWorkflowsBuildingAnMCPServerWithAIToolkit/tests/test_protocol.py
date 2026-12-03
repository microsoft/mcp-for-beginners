"""Exercise real SDK routing over memory, stdio and Streamable HTTP."""

import asyncio
import json
import sys
from types import ModuleType

import httpx2
import pytest
from mcp import Client, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.server.transport_security import TransportSecuritySettings

from conftest import SCRIPTS

VERSION = "2026-07-28"
URL = "http://127.0.0.1:3001/mcp"


def assert_complete(result: dict) -> None:
    assert result["resultType"] == "complete"
    assert "io.modelcontextprotocol/serverInfo" in result["_meta"]


@pytest.mark.parametrize("lesson", ["browser", "weather", "github"])
def test_stdio_discovery_and_tools(lessons: dict[str, ModuleType], lesson: str) -> None:
    async def run() -> None:
        params = StdioServerParameters(command=sys.executable, args=[str(SCRIPTS[lesson]), "stdio"])
        async with Client(params, mode=VERSION) as client:
            discovery = await lessons["agent"].discover(client)
            assert VERSION in discovery.supported_versions
            assert client.protocol_version == VERSION
            assert client.session.initialize_result is None
            tools = await client.list_tools()
            assert_complete(tools.model_dump(by_alias=True))
            names = [tool.name for tool in tools.tools]
            assert names == sorted(names)
            assert names
            assert all(tool.output_schema for tool in tools.tools)
            if lesson == "browser":
                result = await client.call_tool("inspect_lesson_page", {})
                assert not result.is_error
                assert result.structured_content["title"] == "MCP browser lesson"
            elif lesson == "weather":
                result = await client.call_tool("get_weather", {"location": "Seattle"})
                assert not result.is_error
                assert result.structured_content["temperature_c"] == 21
            else:
                # Both tools must be discoverable without granting side effects.
                for name, args in (
                    ("git_clone_repo", {"repo_url": "https://github.com/lesson/fixture", "target_folder": "clone"}),
                    ("open_in_vscode", {"folder_path": "clone"}),
                ):
                    result = await client.call_tool(name, args)
                    assert result.is_error
                    assert_complete(result.model_dump(by_alias=True))
    asyncio.run(run())


@pytest.mark.parametrize("lesson", ["browser", "weather", "github"])
def test_modern_http_wire(lessons: dict[str, ModuleType], lesson: str) -> None:
    async def run() -> None:
        app = lessons[lesson].server.streamable_http_app(
            stateless_http=True, json_response=True,
            transport_security=TransportSecuritySettings(
                allowed_hosts=["127.0.0.1:3001"],
                allowed_origins=["http://127.0.0.1:3001"],
            ),
        )
        requests: list[tuple[dict, dict]] = []

        async def capture(request: httpx2.Request) -> None:
            requests.append((json.loads(request.content), dict(request.headers)))

        async with app.router.lifespan_context(app):
            async with httpx2.AsyncClient(
                transport=httpx2.ASGITransport(app=app),
                event_hooks={"request": [capture]},
            ) as http:
                async with Client(streamable_http_client(URL, http_client=http), mode=VERSION) as client:
                    await lessons["agent"].discover(client)
                    await client.list_tools()
                    if lesson == "weather":
                        await client.call_tool("get_weather", {"location": "Seattle"})
                        await client.list_resources()
                        await client.read_resource("weather://guide")
                        await client.list_prompts()
                        await client.get_prompt("weather_report", {"location": "Seattle"})
                methods = [body["method"] for body, _ in requests]
                assert methods[0] == "server/discover"
                assert "initialize" not in methods
                for body, headers in requests:
                    assert headers["mcp-method"] == body["method"]
                    assert headers["mcp-protocol-version"] == VERSION
                    assert "mcp-session-id" not in headers
                    meta = body["params"]["_meta"]
                    assert meta["io.modelcontextprotocol/protocolVersion"] == VERSION
                    assert "io.modelcontextprotocol/clientCapabilities" in meta
                    assert "io.modelcontextprotocol/clientInfo" in meta
                    if body["method"] in {"tools/call", "prompts/get"}:
                        assert headers["mcp-name"] == body["params"]["name"]
                    if body["method"] == "resources/read":
                        assert headers["mcp-name"] == body["params"]["uri"]

                # Each fresh HTTP call works without initialization or session state.
                meta = {
                    "io.modelcontextprotocol/protocolVersion": VERSION,
                    "io.modelcontextprotocol/clientCapabilities": {},
                    "io.modelcontextprotocol/clientInfo": {"name": "wire-test", "version": "1.0"},
                }

                async def rpc(method: str, params: dict, **extra: str) -> httpx2.Response:
                    headers = {
                        "Accept": "application/json, text/event-stream",
                        "Mcp-Protocol-Version": VERSION, "Mcp-Method": method, **extra,
                    }
                    return await http.post(URL, headers=headers, json={
                        "jsonrpc": "2.0", "id": 100, "method": method,
                        "params": {**params, "_meta": meta},
                    })

                for method in ("server/discover", "tools/list", "resources/list", "prompts/list"):
                    response = await rpc(method, {})
                    assert response.status_code == 200
                    assert "mcp-session-id" not in response.headers
                    result = response.json()["result"]
                    assert_complete(result)
                    assert isinstance(result["ttlMs"], int)
                    assert result["cacheScope"] in {"public", "private"}
                if lesson == "weather":
                    missing = await rpc("resources/read", {"uri": "weather://missing"}, **{"Mcp-Name": "weather://missing"})
                    assert missing.json()["error"]["code"] == -32602
                    mismatch = await rpc("tools/call", {"name": "get_weather", "arguments": {"location": "Seattle"}},
                                         **{"Mcp-Name": "wrong_name"})
                    assert mismatch.json()["error"]["code"] == -32020
                for headers in (
                    {"Host": "attacker.invalid"},
                    {"Origin": "https://attacker.invalid"},
                ):
                    response = await rpc("tools/list", {}, **headers)
                    assert response.status_code in {403, 421}
                meta["io.modelcontextprotocol/protocolVersion"] = "1900-01-01"
                response = await rpc("tools/list", {}, **{"Mcp-Protocol-Version": "1900-01-01"})
                assert response.json()["error"]["code"] == -32022
    asyncio.run(run())
