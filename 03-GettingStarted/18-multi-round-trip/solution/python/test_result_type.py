"""Prove the clients reject an unrecognized resultType instead of treating it as complete.

Normative source (MCP 2026-07-28, basic protocol, "ResultType"):
https://modelcontextprotocol.io/specification/2026-07-28/basic/index#resulttype
- MUST: a result includes resultType.
- MUST: a resultType value the client doesn't recognize is invalid.
- MUST: treat an absent resultType as "complete" only for servers on earlier revisions.
Run from this folder: python -W error -m unittest -v test_result_type
"""

import asyncio
from contextlib import contextmanager, redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import http.client
import io
import json
from pathlib import Path
import subprocess
import sys
import threading
import unittest
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tests"))
sys.path.insert(0, str(HERE.parents[1]))
from readiness import serving  # noqa: E402

from mcp.types import CallToolResult, TextContent  # noqa: E402
from mcp_types.methods import validate_server_result  # noqa: E402
from client import known  # noqa: E402
from url_client import UrlModeUser, call_with_browser_step  # noqa: E402

SERVER = [sys.executable, "-W", "error", str(HERE / "server.py")]


def read_body(handler):
    if handler.headers.get("Transfer-Encoding") != "chunked":
        return handler.rfile.read(int(handler.headers["Content-Length"]))
    chunks = []
    while size := int(handler.rfile.readline().split(b";", 1)[0], 16):
        chunks.append(handler.rfile.read(size))
        handler.rfile.readline()
    while handler.rfile.readline() not in {b"\r\n", b""}:
        pass
    return b"".join(chunks)


@contextmanager
def rewriting_proxy(upstream, rewrite):
    """Forward to the real server, then apply `rewrite` to each completed tools/call result."""
    target = urlsplit(upstream)
    rewritten = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = read_body(self)
            headers = {k: v for k, v in self.headers.items()
                       if k.lower() not in {"host", "content-length", "connection", "transfer-encoding"}}
            connection = http.client.HTTPConnection(target.hostname, target.port, timeout=15)
            try:
                connection.request("POST", target.path, body, headers)
                response = connection.getresponse()
                content_type = response.getheader("content-type", "application/json")
                data = response.read()
            finally:
                connection.close()
            message = json.loads(data) if "application/json" in content_type else {}
            result = message.get("result") if isinstance(message, dict) else None
            if json.loads(body).get("method") == "tools/call" and isinstance(result, dict) \
                    and result.get("resultType") == "complete" and rewrite:
                rewrite(result)
                rewritten.append(result)
                data = json.dumps(message).encode()
            self.send_response(response.status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, format, *args):
            pass

    proxy = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=proxy.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{proxy.server_port}/mcp", rewritten
    finally:
        proxy.shutdown()
        proxy.server_close()
        thread.join(timeout=5)


def mystery(result):
    result["resultType"] = "mystery"


def absent(result):
    del result["resultType"]


class FormClientTests(unittest.TestCase):
    """Run the real client.py against the real server.py with one field changed in transit."""

    def run_client(self, rewrite):
        with serving(SERVER) as wire, rewriting_proxy(wire.url, rewrite) as (proxy, rewritten):
            run = subprocess.run([sys.executable, "-W", "error", "client.py", "--url", proxy], cwd=HERE,
                                 input="brief\n", text=True, capture_output=True, timeout=120)
        return run, rewritten

    def test_control_complete_result_is_accepted(self):
        run, rewritten = self.run_client(None)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(rewritten, [])
        self.assertIn("complete: brief note about MCP", run.stdout)

    def test_m8_unknown_result_type_is_invalid_not_complete(self):
        run, rewritten = self.run_client(mystery)
        self.assertEqual([result["resultType"] for result in rewritten], ["mystery"])
        self.assertNotEqual(run.returncode, 0)
        self.assertNotIn("complete:", run.stdout)
        self.assertIn("Unrecognized resultType 'mystery'; the result is invalid", run.stderr)

    def test_absent_result_type_from_a_2026_07_28_server_is_invalid(self):
        run, rewritten = self.run_client(absent)
        self.assertEqual(len(rewritten), 1)
        self.assertNotEqual(run.returncode, 0)
        self.assertNotIn("complete:", run.stdout)
        self.assertIn("resultType", run.stderr)


class GuardTests(unittest.TestCase):
    def test_absent_means_complete_only_for_earlier_revision_peers(self):
        legacy = {"content": [{"type": "text", "text": "done"}]}
        validate_server_result("tools/call", "2025-11-25", legacy)
        self.assertEqual(known(CallToolResult.model_validate(legacy)).result_type, "complete")
        with self.assertRaisesRegex(Exception, "resultType"):
            validate_server_result("tools/call", "2026-07-28", legacy)

    def test_m8_url_client_rejects_unknown_result_type(self):
        class Session:
            async def call_tool(self, *args, **kwargs):
                return CallToolResult(result_type="mystery", content=[TextContent(type="text", text="done")])

        async def go():
            return await call_with_browser_step(Session(), UrlModeUser(), "demo_forecast", {"city": "Seattle"})

        printed = io.StringIO()
        with redirect_stdout(printed), self.assertRaisesRegex(RuntimeError, "Unrecognized resultType 'mystery'"):
            asyncio.run(go())
        self.assertNotIn("complete:", printed.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
