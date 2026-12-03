"""Regression and wire tests for the module's actual official-SDK server."""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

from client import SPEC, discover
from csv_server import MAX_BYTES, MAX_COLUMNS, MAX_ROWS

SAMPLE = Path(__file__).resolve().parent


def parameters() -> StdioServerParameters:
    """Launch the sample with the interpreter running these tests."""
    return StdioServerParameters(
        command=sys.executable, args=[str(SAMPLE / "csv_server.py")]
    )


def test_summary_conversion_and_literal_filter() -> None:
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, read_timeout_seconds=10) as client:
            discovery = await discover(client)
            assert discovery.capabilities.tools is not None
            assert discovery.meta[types.SERVER_INFO_META_KEY]["version"] == "1.0.0"
            tools = (await client.list_tools()).tools
            assert [tool.name for tool in tools] == ["csv_processor"]
            schema = tools[0].input_schema
            assert schema["properties"]["operation"]["enum"] == [
                "summary", "filter", "convert"
            ]
            assert set(schema["required"]) == {"csv_data", "operation"}
            csv_data = 'id,name,note\n001,Ada,"hello,\nworld"\n002,Grace,plain\n'
            summary = await client.call_tool(
                "csv_processor", {"csv_data": csv_data, "operation": "summary"}
            )
            assert not summary.is_error
            assert summary.structured_content == {
                "columns": ["id", "name", "note"],
                "columnCount": 3,
                "rowCount": 2,
                "sampleRows": [
                    {"id": "001", "name": "Ada", "note": "hello,\nworld"},
                    {"id": "002", "name": "Grace", "note": "plain"},
                ],
            }
            converted = await client.call_tool(
                "csv_processor", {"csv_data": csv_data, "operation": "convert"}
            )
            assert not converted.is_error
            assert (
                converted.structured_content["data"]
                == summary.structured_content["sampleRows"]
            )
            assert converted.structured_content["rowCount"] == 2
            empty = await client.call_tool(
                "csv_processor", {"csv_data": "id,name\n", "operation": "convert"}
            )
            assert not empty.is_error
            assert empty.structured_content == {
                "columns": ["id", "name"], "rowCount": 0, "data": []
            }
    asyncio.run(check())


def test_literal_filter() -> None:
    """A dot is a literal substring, not a regular-expression wildcard."""
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, read_timeout_seconds=10) as client:
            await discover(client)
            await client.list_tools()
            arguments = {
                "csv_data": "name\nAda.Lovelace\nGrace Hopper\n",
                "operation": "filter",
                "filter_column": "name",
                "filter_value": ".",
            }
            result = await client.call_tool("csv_processor", arguments)
            assert not result.is_error
            assert result.structured_content == {
                "originalRowCount": 2,
                "filteredRowCount": 1,
                "data": [{"name": "Ada.Lovelace"}],
            }
            arguments["filter_value"] = "missing"
            result = await client.call_tool("csv_processor", arguments)
            assert not result.is_error
            assert result.structured_content["data"] == []
            arguments["filter_value"] = ""
            result = await client.call_tool("csv_processor", arguments)
            assert not result.is_error
            assert result.structured_content["filteredRowCount"] == 2
    asyncio.run(check())


def test_invalid_inputs_are_visible_tool_errors() -> None:
    async def check() -> None:
        invalid_cases = [
            ({"csv_data": ""}, "nonblank"),
            ({"csv_data": "a, \n1,2\n"}, "nonblank"),
            ({"csv_data": "a,a\n1,2\n"}, "unique"),
            ({"csv_data": "a,b\n1\n"}, "header width"),
            ({"csv_data": "a\n1,2\n"}, "header width"),
            ({"csv_data": 'a\n"unfinished'}, "Invalid CSV"),
            ({"csv_data": "a\n" + "x\n" * (MAX_ROWS + 1)}, "data rows"),
            (
                {"csv_data": ",".join(f"c{i}" for i in range(MAX_COLUMNS + 1))},
                "columns",
            ),
            ({"csv_data": "a\n" + "x" * MAX_BYTES}, "validation"),
            (
                {"csv_data": "a\n" + "\u00e9" * (MAX_BYTES // 2)},
                "UTF-8 bytes",
            ),
            ({"operation": "transform"}, "validation"),
            ({"operation": "filter"}, "existing column"),
            (
                {
                    "operation": "filter",
                    "filter_column": "missing",
                    "filter_value": "x",
                },
                "existing column",
            ),
            ({"operation": "filter", "filter_column": "a"}, "filter_value"),
            ({"filter_value": "x"}, "only valid"),
        ]
        async with Client(parameters(), mode=SPEC, read_timeout_seconds=10) as client:
            await discover(client)
            await client.list_tools()
            for overrides, message in invalid_cases:
                arguments = {"csv_data": "a\n1\n", "operation": "summary"}
                arguments.update(overrides)
                result = await client.call_tool("csv_processor", arguments)
                assert result.is_error, overrides
                assert message.lower() in result.content[0].text.lower(), result
    asyncio.run(check())


def test_exact_input_limits_and_summary_preview() -> None:
    async def check() -> None:
        async with Client(parameters(), mode=SPEC, read_timeout_seconds=10) as client:
            await discover(client)
            await client.list_tools()
            for csv_data, row_count, column_count in (
                ("a\n" + "x" * (MAX_BYTES - 2), 1, 1),
                ("a\n" + "\u00e9" * ((MAX_BYTES - 2) // 2), 1, 1),
                ("a\n" + "x\n" * MAX_ROWS, MAX_ROWS, 1),
                (
                    ",".join(f"c{i}" for i in range(MAX_COLUMNS)) + "\n"
                    + ",".join("x" for _ in range(MAX_COLUMNS)),
                    1,
                    MAX_COLUMNS,
                ),
            ):
                result = await client.call_tool(
                    "csv_processor", {"csv_data": csv_data, "operation": "summary"}
                )
                assert not result.is_error, result
                assert result.structured_content["rowCount"] == row_count
                assert result.structured_content["columnCount"] == column_count
                assert len(result.structured_content["sampleRows"]) == min(
                    row_count, 5
                )
    asyncio.run(check())


def test_documented_client() -> None:
    result = subprocess.run(
        [sys.executable, str(SAMPLE / "client.py")],
        capture_output=True, text=True, timeout=30, check=True,
    )
    output = json.loads(result.stdout)
    assert output["protocol"] == SPEC
    assert SPEC in output["supported_versions"]
    assert output["tools"] == ["csv_processor"]
    assert output["results"]["summary"]["rowCount"] == 2
    assert output["results"]["filter"]["data"] == [
        {"name": "Grace", "city": "New York"}
    ]
    assert len(output["results"]["convert"]["data"]) == 2


def test_raw_stdio_without_initialization_and_unsupported_version() -> None:
    async def check() -> None:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(SAMPLE / "csv_server.py"),
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        async def request(request_id: int, method: str, version: str) -> dict:
            message = {
                "jsonrpc": "2.0", "id": request_id, "method": method,
                "params": {"_meta": {
                    types.PROTOCOL_VERSION_META_KEY: version,
                    types.CLIENT_INFO_META_KEY: {
                        "name": "csv-wire-test", "version": "1.0.0"
                    },
                    types.CLIENT_CAPABILITIES_META_KEY: {},
                }},
            }
            process.stdin.write((json.dumps(message) + "\n").encode())
            await process.stdin.drain()
            line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
            assert line, "Server closed stdout without answering"
            return json.loads(line)

        try:
            discovery = await request(1, "server/discover", SPEC)
            assert SPEC in discovery["result"]["supportedVersions"]
            result = await request(2, "tools/list", SPEC)
            assert result["result"]["resultType"] == "complete"
            assert result["result"]["ttlMs"] == 0
            assert result["result"]["cacheScope"] == "private"
            assert result["result"]["tools"][0]["name"] == "csv_processor"
            assert types.SERVER_INFO_META_KEY in result["result"]["_meta"]
            unsupported = await request(3, "tools/list", "2099-01-01")
            assert unsupported["error"]["code"] == -32022
        finally:
            process.stdin.close()
            try:
                await asyncio.wait_for(process.communicate(), timeout=5)
            except TimeoutError:
                process.kill()
                await process.wait()
                raise
    asyncio.run(check())
