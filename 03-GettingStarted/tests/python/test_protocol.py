"""Modern protocol proof for all unauthenticated Module 03 Python servers."""

import json
from pathlib import Path
import subprocess
import sys

from mcp import Client, MCPError, StdioServerParameters
from mcp.server.mcpserver import Context, MCPServer
from mcp.types import LoggingMessageNotificationParams, TextResourceContents
import pytest

from conftest import MODULE, VERSION, discover, wire_request

STDIO = [
    ("01-first-server/solution/python", "server.py", {"add": {"a": 5, "b": 3}, "subtract": {"a": 10, "b": 4}}),
    ("02-client/solution/python", "server.py", {"add": {"a": 5, "b": 3}}),
    ("03-llm-client/solution/python", "server.py", {"add": {"a": 5, "b": 3}}),
    ("05-stdio-server/solution/python", "server.py", {
        "add": {"a": 5, "b": 3}, "multiply": {"a": 7, "b": 6},
        "get_greeting": {"name": "World"}, "get_server_info": {},
    }),
    ("10-advanced/code/python", "server.py", {"add": {"a": 5, "b": 3}}),
    ("samples/python", "mcp_calculator_server.py", {
        "add": {"a": 5, "b": 3}, "subtract": {"a": 10, "b": 4},
        "multiply": {"a": 7, "b": 6}, "divide": {"a": 15, "b": 3},
    }),
]


@pytest.mark.anyio
@pytest.mark.parametrize("root,filename,calls", STDIO, ids=[row[0] for row in STDIO])
async def test_stdio_discovery_and_every_primitive(root, filename, calls):
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(MODULE / root / filename)],
    )
    async with Client(parameters, mode=VERSION, cache=None, read_timeout_seconds=10) as client:
        discovery = await discover(client)
        assert VERSION in discovery.supported_versions
        assert discovery.result_type == "complete"
        assert discovery.ttl_ms >= 0
        assert discovery.cache_scope in {"public", "private"}
        first = await client.list_tools()
        second = await client.list_tools()
        assert first.result_type == "complete"
        assert first.ttl_ms >= 0
        assert first.cache_scope in {"public", "private"}
        assert first.model_dump() == second.model_dump()
        assert {tool.name for tool in first.tools} == set(calls)
        for name, arguments in calls.items():
            result = await client.call_tool(name, arguments)
            assert not result.is_error, result
            assert result.result_type == "complete"
            assert result.content
        assert (await client.call_tool("missing_tool", {})).is_error
        assert (await client.call_tool("add", {"a": "not a number", "b": 1})).is_error
        resources = await client.list_resources() if discovery.capabilities.resources else None
        if resources:
            for resource in resources.resources:
                assert (await client.read_resource(str(resource.uri))).contents
        if discovery.capabilities.resources:
            templates = await client.list_resource_templates()
            for template in templates.resource_templates:
                assert template.uri_template == "greeting://{name}"
                result = await client.read_resource("greeting://World")
                assert isinstance(result.contents[0], TextResourceContents)
                assert result.contents[0].text == "Hello, World!"
            with pytest.raises(MCPError) as error:
                await client.read_resource("missing://resource")
            assert error.value.error.code == -32602
        if discovery.capabilities.prompts:
            prompts = await client.list_prompts()
            for prompt in prompts.prompts:
                assert (await client.get_prompt(prompt.name, {"name": "World"})).messages
        if root == "samples/python":
            assert (await client.call_tool("divide", {"a": 1, "b": 0})).is_error


@pytest.mark.parametrize("root,filename,calls", STDIO, ids=[row[0] for row in STDIO])
def test_raw_stdio_version_and_cache_contract(root, filename, calls):
    def request(method, version=VERSION):
        process = subprocess.run(
            [sys.executable, str(MODULE / root / filename)],
            input=json.dumps(wire_request(method, version=version)) + "\n",
            text=True, capture_output=True, timeout=20, check=True,
        )
        return json.loads(process.stdout.splitlines()[0])

    discovery = request("server/discover")["result"]
    assert VERSION in discovery["supportedVersions"]
    assert discovery["resultType"] == "complete"
    assert discovery["ttlMs"] >= 0
    assert discovery["cacheScope"] in {"public", "private"}
    error = request("tools/list", version="1900-01-01")["error"]
    assert error["code"] == -32022
    assert VERSION in error["data"]["supported"]


@pytest.mark.parametrize("script", [
    "02-client/client_example_python.py",
    "02-client/solution/python/client.py",
    "10-advanced/code/python/client.py",
])
def test_clients_run_from_another_directory(script, tmp_path):
    result = subprocess.run(
        [sys.executable, str(MODULE / script)],
        cwd=tmp_path, capture_output=True, text=True, timeout=30, check=True,
    )
    assert VERSION in result.stdout or "8" in result.stdout


def _logging_server() -> MCPServer:
    server = MCPServer("log-level-fixture")

    @server.tool()
    async def work(ctx: Context) -> str:
        await ctx.info("info detail")
        await ctx.warning("warning detail")
        return "done"

    return server


@pytest.mark.anyio
@pytest.mark.parametrize("client_level,request_meta,expected", [
    (None, None, []),
    ("warning", None, ["warning"]),
    ("warning", {"io.modelcontextprotocol/logLevel": "info"}, ["info", "warning"]),
], ids=["absent-means-none", "level-and-above", "per-request-override"])
async def test_log_messages_require_per_request_opt_in(client_level, request_meta, expected):
    received = []

    async def record(params: LoggingMessageNotificationParams) -> None:
        received.append(params.level)

    async with Client(
        _logging_server(), mode=VERSION, logging_callback=record, log_level=client_level,
    ) as client:
        result = await client.call_tool("work", {}, meta=request_meta)
        assert result.content[0].text == "done"
    assert received == expected
