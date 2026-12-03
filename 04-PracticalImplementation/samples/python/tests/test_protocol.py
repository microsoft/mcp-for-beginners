"""Real-SDK and raw-wire checks for both Module 04 Python servers."""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import pytest
from mcp import Client, StdioServerParameters, types
from mcp.shared.exceptions import MCPError

SPEC = "2026-07-28"
SAMPLE = Path(__file__).resolve().parents[1]
CATALOG = SAMPLE.parents[1] / "pagination"


def parameters(directory: Path) -> StdioServerParameters:
    """Use this environment's interpreter, not an unrelated Python on PATH."""
    return StdioServerParameters(
        command=sys.executable, args=[str(directory / "server.py")]
    )


async def discover(client: Client) -> types.DiscoverResult:
    """Send actual discovery rather than accepting pin mode's synthetic cache."""
    result = types.DiscoverResult.model_validate(
        await client.session.send_discover(SPEC)
    )
    assert SPEC in result.supported_versions
    client.session.adopt(result)
    return result


def test_every_sample_feature_and_validation() -> None:
    async def check() -> None:
        async with Client(parameters(SAMPLE), mode=SPEC) as client:
            discovery = await discover(client)
            assert discovery.meta[types.SERVER_INFO_META_KEY]["version"] == "1.0.0"
            assert {tool.name for tool in (await client.list_tools()).tools} == {"add", "completion"}
            result = await client.call_tool("add", arguments={"a": 5, "b": 7})
            assert not result.is_error
            assert result.content[0].text == "12"
            result = await client.call_tool(
                "completion", arguments={"model": "demo-model", "prompt": "Hello"}
            )
            assert not result.is_error
            assert "simulated" in result.content[0].text
            for arguments in (
                {"model": "unsupported", "prompt": "Hello"},
                {"model": "demo-model", "prompt": ["not", "text"]},
            ):
                result = await client.call_tool("completion", arguments=arguments)
                assert result.is_error
            models = await client.read_resource("models://")
            assert json.loads(models.contents[0].text)["models"][0]["id"] == "demo-model"
            greeting = await client.read_resource("greeting://MCP%20Explorer")
            assert greeting.contents[0].text == "Hello, MCP Explorer!"
            assert len((await client.list_resources()).resources) == 1
            assert len((await client.list_resource_templates()).resource_templates) == 1
            assert [prompt.name for prompt in (await client.list_prompts()).prompts] == ["review_code"]
            prompt = await client.get_prompt("review_code", arguments={"code": "print('Hello')"})
            assert "print('Hello')" in prompt.messages[0].content.text
    asyncio.run(check())


@pytest.mark.parametrize("directory", [SAMPLE, CATALOG], ids=["features", "pagination"])
def test_documented_clients(directory: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(directory / "client.py")],
        capture_output=True, text=True, timeout=30, check=True,
    )
    output = json.loads(result.stdout)
    assert SPEC in output["supported_versions"]
    if directory == SAMPLE:
        assert output["sum"] == "12"
        assert output["greeting"] == "Hello, MCP Explorer!"
    else:
        assert output["items"] == [f"Item {number:03d}" for number in range(1, 13)]


def test_catalog_pages_and_invalid_cursors() -> None:
    async def check() -> None:
        async with Client(parameters(CATALOG), mode=SPEC) as client:
            await discover(client)
            cursor = None
            resources = []
            cursors = []
            while True:
                page = await client.list_resources(cursor=cursor)
                assert len(page.resources) == 4
                assert page.result_type == "complete"
                assert page.ttl_ms == 0
                assert page.cache_scope == "private"
                resources.extend(page.resources)
                cursor = page.next_cursor
                if cursor is None:
                    break
                assert cursor not in cursors
                cursors.append(cursor)
            assert [resource.name for resource in resources] == [
                f"Item {number:03d}" for number in range(1, 13)
            ]
            assert len({str(resource.uri) for resource in resources}) == 12
            assert len(cursors) == 2
            assert (await client.list_resources()).resources == resources[:4]
            item = await client.read_resource(str(resources[-1].uri))
            assert item.contents[0].text == "Item 012"
            for invalid in ("", "-1", "4", "catalog-v0:4", "catalog-v1:5", "catalog-v1:12"):
                with pytest.raises(MCPError) as raised:
                    await client.list_resources(cursor=invalid)
                assert raised.value.code == -32602
            with pytest.raises(MCPError) as raised:
                await client.read_resource("catalog://items/999")
            assert raised.value.code == -32602
    asyncio.run(check())


def test_raw_stdio_envelopes_and_unsupported_version() -> None:
    async def check() -> None:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(SAMPLE / "server.py"),
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        async def request(request_id: int, version: str) -> dict:
            message = {
                "jsonrpc": "2.0", "id": request_id, "method": "tools/list",
                "params": {"_meta": {
                    types.PROTOCOL_VERSION_META_KEY: version,
                    types.CLIENT_INFO_META_KEY: {"name": "raw-test", "version": "1.0.0"},
                    types.CLIENT_CAPABILITIES_META_KEY: {},
                }},
            }
            process.stdin.write((json.dumps(message) + "\n").encode())
            await process.stdin.drain()
            line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
            assert line, "The MCP server closed stdout without answering"
            return json.loads(line)

        try:
            unsupported = await request(1, "2099-01-01")
            assert unsupported["error"]["code"] == -32022
            listed = await request(2, SPEC)
            assert listed["result"]["resultType"] == "complete"
            assert listed["result"]["ttlMs"] == 0
            assert listed["result"]["cacheScope"] == "private"
            assert listed["result"]["_meta"][types.SERVER_INFO_META_KEY]["version"] == "1.0.0"
        finally:
            process.stdin.close()
            try:
                await asyncio.wait_for(process.communicate(), timeout=5)
            except TimeoutError:
                process.kill()
                await process.wait()
                raise
    asyncio.run(check())
