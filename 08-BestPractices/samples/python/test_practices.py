"""Application, SDK, subprocess, and raw-wire regression tests."""

import asyncio
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import AsyncMock

from mcp import Client, StdioServerParameters, types

from client import SPEC, reading_list
from server import DEMO_CALLER, create_demo_database, query_documents

SAMPLE = Path(__file__).resolve().parent


class QueryTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.database = Path(directory.name) / "documents.sqlite3"
        create_demo_database(self.database)

    def test_scoped_ordered_bounded_result_and_empty_page(self) -> None:
        page = query_documents(
            self.database, caller_id=DEMO_CALLER, category="guide", limit=1
        )
        self.assertEqual(page.model_dump(), {
            "matches": [{"document_id": 1, "title": "Build your first tool"}],
            "returned_count": 1,
        })
        other = query_documents(
            self.database, caller_id="another-reader", category="guide"
        )
        self.assertEqual([item.document_id for item in other.matches], [4])
        empty = query_documents(
            self.database, caller_id="unknown-reader", category="guide"
        )
        self.assertEqual(empty.model_dump(), {"matches": [], "returned_count": 0})

    def test_validates_inputs_and_binds_quoted_caller_as_data(self) -> None:
        for limit in (0, 21, True, 1.5, "5"):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                query_documents(
                    self.database, caller_id=DEMO_CALLER,
                    category="guide", limit=limit,
                )
        with self.assertRaises(ValueError):
            query_documents(self.database, caller_id=DEMO_CALLER, category="other")
        with self.assertRaises(ValueError):
            query_documents(self.database, caller_id="", category="guide")
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute(
                "INSERT INTO documents VALUES (?, ?, ?, ?)",
                (5, "reader's-id", "guide", "Quoted identity"),
            )
        page = query_documents(
            self.database, caller_id="reader's-id", category="guide"
        )
        self.assertEqual([item.document_id for item in page.matches], [5])
        with self.assertRaises(sqlite3.OperationalError):
            query_documents(
                self.database.with_name("missing.sqlite3"),
                caller_id=DEMO_CALLER, category="guide",
            )
        self.assertFalse(self.database.with_name("missing.sqlite3").exists())

    def test_documented_client(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SAMPLE / "client.py")],
            capture_output=True, text=True, timeout=30, check=True,
        )
        output = json.loads(result.stdout)
        self.assertEqual(output["guide"]["returned_count"], 2)
        self.assertEqual(output["reference"]["matches"], [
            {"document_id": 3, "title": "Reader's reference"}
        ])


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_discovery_schema_results_and_validation(self) -> None:
        async def check() -> None:
            parameters = StdioServerParameters(
                command=sys.executable, args=[str(SAMPLE / "server.py")]
            )
            async with Client(parameters, mode=SPEC) as client:
                discovery = types.DiscoverResult.model_validate(
                    await client.session.send_discover(SPEC)
                )
                self.assertIn(SPEC, discovery.supported_versions)
                client.session.adopt(discovery)
                tools = (await client.list_tools()).tools
                self.assertEqual([tool.name for tool in tools], ["search_documents"])
                schema = tools[0].input_schema
                self.assertEqual(set(schema["properties"]), {"category", "limit"})
                self.assertEqual(schema["properties"]["category"]["enum"], [
                    "guide", "reference"
                ])
                self.assertEqual(schema["properties"]["limit"]["maximum"], 20)
                self.assertIsNotNone(tools[0].output_schema)
                result = await client.call_tool(
                    "search_documents", arguments={"category": "guide", "limit": 1}
                )
                self.assertFalse(result.is_error)
                self.assertEqual(result.structured_content["returned_count"], 1)
                self.assertEqual(
                    json.loads(result.content[0].text), result.structured_content
                )
                for arguments in (
                    {}, {"category": "other"}, {"category": "guide", "limit": 0},
                    {"category": "guide", "limit": 21},
                    {"category": "guide", "limit": "1"},
                    {"category": "guide", "limit": True},
                ):
                    with self.subTest(arguments=arguments):
                        result = await client.call_tool(
                            "search_documents", arguments=arguments
                        )
                        self.assertTrue(result.is_error)
        await asyncio.wait_for(check(), timeout=30)

    async def test_workflow_does_not_report_partial_success(self) -> None:
        client = AsyncMock(spec=Client)
        client.call_tool.return_value = types.CallToolResult(
            resultType="complete", content=[], isError=True
        )
        with self.assertRaises(ExceptionGroup) as raised:
            await reading_list(client)
        self.assertTrue(all(
            isinstance(error, RuntimeError) for error in raised.exception.exceptions
        ))

    async def test_database_failure_is_an_explicit_tool_error(self) -> None:
        async def check() -> None:
            with tempfile.TemporaryDirectory() as directory:
                database = Path(directory) / "missing.sqlite3"
                script = (
                    f"import sys; sys.path.insert(0, {str(SAMPLE)!r}); "
                    "from pathlib import Path; from server import build_server; "
                    f"build_server(Path({str(database)!r})).run()"
                )
                parameters = StdioServerParameters(
                    command=sys.executable, args=["-c", script]
                )
                async with Client(parameters, mode=SPEC) as client:
                    discovery = types.DiscoverResult.model_validate(
                        await client.session.send_discover(SPEC)
                    )
                    self.assertIn(SPEC, discovery.supported_versions)
                    client.session.adopt(discovery)
                    result = await client.call_tool(
                        "search_documents", arguments={"category": "guide"}
                    )
                    self.assertTrue(result.is_error)
                    self.assertEqual(
                        result.content[0].text,
                        "Error executing tool search_documents: "
                        "Document lookup unavailable; contact the operator",
                    )
                    self.assertNotIn(str(database), result.content[0].text)
                self.assertFalse(database.exists())
        await asyncio.wait_for(check(), timeout=20)

    async def test_raw_stdio_metadata_and_version_rejection(self) -> None:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(SAMPLE / "server.py"),
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        async def request(
            request_id: int, method: str, version: str, params: dict | None = None
        ) -> dict:
            message = {
                "jsonrpc": "2.0", "id": request_id, "method": method,
                "params": {**(params or {}), "_meta": {
                    types.PROTOCOL_VERSION_META_KEY: version,
                    types.CLIENT_INFO_META_KEY: {
                        "name": "module08-wire-test", "version": "1.0.0"
                    },
                    types.CLIENT_CAPABILITIES_META_KEY: {},
                }},
            }
            process.stdin.write((json.dumps(message) + "\n").encode())
            await process.stdin.drain()
            line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
            self.assertTrue(line, "Server closed stdout without answering")
            response = json.loads(line)
            self.assertEqual(response["id"], request_id)
            return response

        try:
            discovery = await request(1, "server/discover", SPEC)
            self.assertIn(SPEC, discovery["result"]["supportedVersions"])
            unsupported = await request(2, "tools/list", "2099-01-01")
            self.assertEqual(unsupported["error"]["code"], -32022)
            listed = await request(3, "tools/list", SPEC)
            for response in (discovery, listed):
                result = response["result"]
                self.assertEqual(result["resultType"], "complete")
                self.assertEqual(result["ttlMs"], 0)
                self.assertEqual(result["cacheScope"], "private")
                self.assertEqual(
                    result["_meta"][types.SERVER_INFO_META_KEY]["version"], "1.0.0"
                )
            called = await request(4, "tools/call", SPEC, {
                "name": "search_documents",
                "arguments": {"category": "reference", "limit": 1},
            })
            self.assertEqual(called["result"]["resultType"], "complete")
            self.assertFalse(called["result"].get("isError", False))
            self.assertEqual(called["result"]["structuredContent"], {
                "matches": [{"document_id": 3, "title": "Reader's reference"}],
                "returned_count": 1,
            })
        finally:
            process.stdin.close()
            try:
                await asyncio.wait_for(process.communicate(), timeout=5)
            except TimeoutError:
                process.kill()
                await process.wait()
                raise


if __name__ == "__main__":
    unittest.main()
