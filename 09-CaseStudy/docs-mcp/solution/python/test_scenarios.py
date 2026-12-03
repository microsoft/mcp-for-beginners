"""Offline tests using real SDK servers; only the documentation provider is injected."""

import argparse
import asyncio
import contextlib
import io
import json
import socket
import sys
import traceback
import unittest
from pathlib import Path
from unittest.mock import patch

import uvicorn
from mcp import types
from mcp.server import MCPServer

from docs_client import PROTOCOL_VERSION, connect_docs, render_result
from scenario1 import run
from scenario2 import build_plan, study_weeks


class ScenarioTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.queries: list[str] = []
        self.requests: list[tuple[dict[str, str], dict]] = []
        self.result = types.CallToolResult(content=[
            types.TextContent(type="text", text="[Functions](https://learn.microsoft.com/azure/azure-functions/)")
        ])
        server = MCPServer("Test documentation provider")

        @server.tool()
        def microsoft_docs_search(query: str) -> types.CallToolResult:
            self.queries.append(query)
            return self.result

        app = server.streamable_http_app(stateless_http=True, json_response=True)

        async def record_requests(scope, receive, send):
            body = bytearray()

            async def record_receive():
                message = await receive()
                if message["type"] == "http.request":
                    body.extend(message.get("body", b""))
                    if not message.get("more_body", False) and body:
                        headers = {
                            k.decode().lower(): v.decode() for k, v in scope["headers"]
                        }
                        self.requests.append((headers, json.loads(body)))
                return message

            await app(scope, record_receive, send)

        self.socket = socket.socket()
        self.socket.bind(("127.0.0.1", 0))
        self.url = f"http://127.0.0.1:{self.socket.getsockname()[1]}/mcp"
        self.http_server = uvicorn.Server(uvicorn.Config(
            record_requests, lifespan="on", log_level="error"
        ))
        self.server_task = asyncio.create_task(self.http_server.serve(sockets=[self.socket]))
        for _ in range(200):
            if self.http_server.started:
                break
            if self.server_task.done():
                await self.server_task
                self.fail("HTTP server exited before becoming ready.")
            await asyncio.sleep(0.01)
        else:
            self.fail("HTTP server did not start.")

    async def asyncTearDown(self) -> None:
        self.http_server.should_exit = True
        try:
            await asyncio.wait_for(self.server_task, timeout=10)
        finally:
            self.socket.close()

    async def test_real_http_discovery_and_tool_headers(self) -> None:
        async with connect_docs(self.url) as search:
            self.assertIn("Functions", await search.search("Azure Functions"))
        methods = [body["method"] for _, body in self.requests]
        self.assertIn("server/discover", methods)
        self.assertIn("tools/list", methods)
        self.assertIn("tools/call", methods)
        self.assertNotIn("initialize", methods)
        for headers, body in self.requests:
            self.assertEqual(headers["mcp-protocol-version"], PROTOCOL_VERSION)
            self.assertEqual(headers["mcp-method"], body["method"])
            self.assertNotIn("mcp-session-id", headers)
            self.assertEqual(
                body["params"]["_meta"]["io.modelcontextprotocol/protocolVersion"],
                PROTOCOL_VERSION,
            )
            if body["method"] == "tools/call":
                self.assertEqual(headers["mcp-name"], "microsoft_docs_search")
        self.assertEqual(self.queries, ["Azure Functions"])

    async def test_weekly_plan_uses_provider_results(self) -> None:
        async with connect_docs(self.url) as search:
            plan = await build_plan(search, "Azure Functions", 3)
        self.assertEqual(len(self.queries), 3)
        self.assertIn("Week 1: fundamentals and prerequisites", plan)
        self.assertIn("Week 2: hands-on tutorial part 1", plan)
        self.assertIn("Week 3: review and hands-on project", plan)
        self.assertEqual(plan.count("https://learn.microsoft.com/azure/azure-functions/"), 3)

    async def test_tool_error_is_not_a_successful_plan(self) -> None:
        self.result = types.CallToolResult(
            is_error=True, content=[types.TextContent(type="text", text="Provider unavailable")]
        )
        with self.assertRaises(Exception) as raised:
            async with connect_docs(self.url) as search:
                await build_plan(search, "Azure Functions", 2)
        self.assertIn("Provider unavailable", "".join(traceback.format_exception(raised.exception)))
        self.assertEqual(len(self.queries), 1)

    async def test_interactive_search_and_exit(self) -> None:
        output = io.StringIO()
        with patch("builtins.input", side_effect=["", "Azure Functions", "quit"]):
            with contextlib.redirect_stdout(output):
                async with connect_docs(self.url) as search:
                    await run(search, None)
        self.assertIn("Query cannot be empty.", output.getvalue())
        self.assertIn("Functions", output.getvalue())
        self.assertEqual(len(self.queries), 1)

    async def test_cli_http_search_and_plan(self) -> None:
        folder = Path(__file__).parent
        for script, args, expected in [
            ("scenario1.py", ["--query", "Azure Functions"], "Functions"),
            ("scenario2.py", ["--topic", "Azure Functions", "--weeks", "2"], "Week 2"),
        ]:
            process = await asyncio.create_subprocess_exec(
                sys.executable, str(folder / script), "--server", self.url, *args,
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=30)
            self.assertEqual(process.returncode, 0, stderr.decode())
            self.assertIn(expected, stdout.decode())
            self.assertIn("server discovery verified", stderr.decode())

    async def test_invalid_inputs_make_no_provider_calls(self) -> None:
        async with connect_docs(self.url) as search:
            for topic, weeks in [("", 2), ("MCP", 0), ("MCP", 13)]:
                with self.assertRaises(ValueError):
                    await build_plan(search, topic, weeks)
            with self.assertRaises(ValueError):
                await search.search(" ")
        self.assertEqual(self.queries, [])

    async def test_default_demo_uses_actual_stdio_server(self) -> None:
        async with connect_docs("demo") as search:
            plan = await build_plan(search, "MCP", 1)
        self.assertIn("OFFLINE DEMO", plan)
        self.assertIn("/2026-07-28/basic/versioning", plan)
        self.assertEqual(plan.count("## Week "), 1)

    async def test_legacy_requires_explicit_external_target(self) -> None:
        with self.assertRaisesRegex(ValueError, "explicitly selected external"):
            async with connect_docs("demo", legacy_server=True):
                self.fail("Legacy demo must be rejected.")


class ResultTests(unittest.TestCase):
    def test_text_need_not_be_json(self) -> None:
        result = types.CallToolResult(content=[
            types.TextContent(type="text", text="Plain Markdown"),
            types.TextContent(type="text", text='[{"title": "Also preserved"}]'),
        ])
        self.assertEqual(render_result(result), 'Plain Markdown\n[{"title": "Also preserved"}]')

    def test_structured_only_and_empty_results(self) -> None:
        result = types.CallToolResult(content=[], structured_content={"results": [{"title": "MCP"}]})
        self.assertEqual(json.loads(render_result(result)), result.structured_content)
        with self.assertRaisesRegex(RuntimeError, "no documentation"):
            render_result(types.CallToolResult(content=[]))
        with self.assertRaisesRegex(RuntimeError, "no documentation"):
            render_result(types.CallToolResult(content=[
                types.TextContent(type="text", text=" ")
            ]))
        with self.assertRaisesRegex(RuntimeError, "non-text"):
            render_result(types.CallToolResult(content=[
                types.TextContent(type="text", text="An image follows"),
                types.ImageContent(type="image", data="AA==", mime_type="image/png")
            ]))

    def test_week_limits(self) -> None:
        self.assertEqual(study_weeks("12"), 12)
        for value in ["0", "13", "two"]:
            with self.assertRaises(argparse.ArgumentTypeError):
                study_weeks(value)


if __name__ == "__main__":
    unittest.main()
