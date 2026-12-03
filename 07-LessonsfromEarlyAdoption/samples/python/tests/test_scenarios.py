"""Exercise scenario behavior through official SDK clients and raw stdio."""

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


def parameters() -> StdioServerParameters:
    """Run the server with the same interpreter and installed SDK as the tests."""
    return StdioServerParameters(
        command=sys.executable, args=[str(SAMPLE / "server.py")],
    )


async def discover(client: Client) -> types.DiscoverResult:
    """Pin mode alone has synthetic discovery; require the server's real reply."""
    result = types.DiscoverResult.model_validate(await client.session.send_discover(SPEC))
    assert SPEC in result.supported_versions
    assert result.capabilities.tools is not None
    assert result.capabilities.resources is not None
    assert result.capabilities.prompts is not None
    client.session.adopt(result)
    return result


def test_scenarios_resource_and_prompt_over_stdio() -> None:
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, cache=None, read_timeout_seconds=15) as client:
            await discover(client)
            tools = (await client.list_tools()).tools
            assert {tool.name for tool in tools} == {
                "lookup_support_article", "get_training_case", "estimate_demo_expected_loss",
            }
            for tool in tools:
                assert tool.annotations.read_only_hint
                assert not tool.annotations.open_world_hint
                assert tool.output_schema is not None
            for topic, article_id in (("billing", "KB-DEMO-001"), ("account_access", "KB-DEMO-002")):
                result = await client.call_tool("lookup_support_article", {"topic": topic})
                assert not result.is_error
                assert result.structured_content["article_id"] == article_id
                assert result.structured_content["requires_human_review"] is True
                assert result.structured_content["synthetic"] is True
            healthcare = await client.call_tool("get_training_case", {"case_id": "DEMO-001"})
            assert not healthcare.is_error
            assert healthcare.structured_content["synthetic"] is True
            assert len(healthcare.structured_content["review_steps"]) == 3
            assert "No diagnosis" in healthcare.structured_content["limitations"]
            finance = await client.call_tool("estimate_demo_expected_loss", {
                "exposure_usd": "1000.00", "default_probability": "0.02", "recovery_rate": "0.40",
            })
            assert not finance.is_error
            assert finance.structured_content["expected_loss_usd"] == "12.00"
            assert finance.structured_content["formula_version"] == "demo-el-v1"
            resources = await client.list_resources()
            assert [str(resource.uri) for resource in resources.resources] == ["training://scenarios"]
            catalog = await client.read_resource("training://scenarios")
            assert json.loads(catalog.contents[0].text)["external_systems"] == []
            with pytest.raises(MCPError) as error:
                await client.read_resource("training://missing")
            assert error.value.code == -32602
            assert [prompt.name for prompt in (await client.list_prompts()).prompts] == [
                "review_support_response",
            ]
            prompt = await client.get_prompt("review_support_response", {"topic": "account_access"})
            assert "KB-DEMO-002" in prompt.messages[0].content.text
            assert "A human must approve" in prompt.messages[0].content.text
    asyncio.run(check())


@pytest.mark.parametrize(("arguments", "expected"), [
    ({"exposure_usd": "0", "default_probability": "1", "recovery_rate": "0"}, "0.00"),
    ({"exposure_usd": "999999999.99", "default_probability": "1", "recovery_rate": "0"}, "999999999.99"),
    ({"exposure_usd": "10", "default_probability": "0", "recovery_rate": "0"}, "0.00"),
    ({"exposure_usd": "10", "default_probability": "1", "recovery_rate": "1"}, "0.00"),
    ({"exposure_usd": "0.01", "default_probability": "0.5", "recovery_rate": "0"}, "0.01"),
])
def test_finance_boundaries_and_half_up_rounding(arguments: dict[str, str], expected: str) -> None:
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, cache=None, read_timeout_seconds=15) as client:
            await discover(client)
            result = await client.call_tool("estimate_demo_expected_loss", arguments)
            assert not result.is_error
            assert result.structured_content["expected_loss_usd"] == expected
    asyncio.run(check())


def test_invalid_arguments_are_explicit_tool_errors() -> None:
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, cache=None, read_timeout_seconds=15) as client:
            await discover(client)
            for name, arguments in [
                ("lookup_support_article", {"topic": "unknown"}),
                ("get_training_case", {"case_id": "unknown"}),
                ("get_training_case", {}),
            ]:
                result = await client.call_tool(name, arguments)
                assert result.is_error
                assert result.content
            valid = {
                "exposure_usd": "1000.00", "default_probability": "0.02", "recovery_rate": "0.4",
            }
            for field, invalid in [
                ("exposure_usd", "-1"), ("exposure_usd", "NaN"),
                ("exposure_usd", "Infinity"), ("exposure_usd", "1e2"),
                ("exposure_usd", "1000000000"), ("exposure_usd", "1.001"),
                ("exposure_usd", "1\n"), ("exposure_usd", 1000),
                ("default_probability", "-0.1"), ("default_probability", "1.01"),
                ("default_probability", "0.00001"), ("recovery_rate", "1.1"),
                ("recovery_rate", "NaN"), ("recovery_rate", "0.5\n"),
            ]:
                result = await client.call_tool(
                    "estimate_demo_expected_loss", {**valid, field: invalid},
                )
                assert result.is_error, (field, invalid)
                assert result.content
    asyncio.run(check())


def test_documented_client() -> None:
    completed = subprocess.run(
        [sys.executable, str(SAMPLE / "client.py")],
        capture_output=True, text=True, timeout=30, check=True,
    )
    output = json.loads(completed.stdout)
    assert output["protocol_version"] == SPEC
    assert SPEC in output["supported_versions"]
    assert output["finance"]["expected_loss_usd"] == "12.00"
    assert output["support"]["article_id"] == "KB-DEMO-001"
    assert output["healthcare"]["synthetic"] is True


def test_raw_modern_requests_need_no_initialize() -> None:
    async def check() -> None:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(SAMPLE / "server.py"),
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        async def request(request_id: int, method: str, version: str) -> dict:
            message = {
                "jsonrpc": "2.0", "id": request_id, "method": method,
                "params": {"_meta": {
                    types.PROTOCOL_VERSION_META_KEY: version,
                    types.CLIENT_INFO_META_KEY: {"name": "module07-wire-test", "version": "1.0.0"},
                    types.CLIENT_CAPABILITIES_META_KEY: {},
                }},
            }
            process.stdin.write((json.dumps(message) + "\n").encode())
            await process.stdin.drain()
            line = await asyncio.wait_for(process.stdout.readline(), timeout=15)
            assert line, "Server exited without a JSON-RPC response"
            response = json.loads(line)
            assert response["id"] == request_id
            return response

        try:
            discovery = await request(1, "server/discover", SPEC)
            assert SPEC in discovery["result"]["supportedVersions"]
            for request_id, method in enumerate(
                ["tools/list", "resources/list", "prompts/list"], start=2,
            ):
                response = await request(request_id, method, SPEC)
                result = response["result"]
                assert result["resultType"] == "complete"
                assert result["ttlMs"] == 0
                assert result["cacheScope"] == "private"
                assert result["_meta"][types.SERVER_INFO_META_KEY]["version"] == "1.0.0"
            unsupported = await request(5, "tools/list", "2099-01-01")
            assert unsupported["error"]["code"] == -32022
        finally:
            process.stdin.close()
            try:
                await asyncio.wait_for(process.communicate(), timeout=5)
            except asyncio.TimeoutError:
                process.kill()
                await process.wait()
                raise
    asyncio.run(check())
