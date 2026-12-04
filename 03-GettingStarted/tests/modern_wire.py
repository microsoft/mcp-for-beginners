"""Standard-library wire driver; every server under test is a real pinned SDK."""

from contextlib import contextmanager
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import queue
import socket
import subprocess
import tempfile
import threading
import time
from urllib.parse import urlsplit

VERSION = "2026-07-28"


def envelope(version=VERSION, capabilities=None, name="wire-learner"):
    return {
        "io.modelcontextprotocol/protocolVersion": version,
        "io.modelcontextprotocol/clientCapabilities": capabilities or {},
        "io.modelcontextprotocol/clientInfo": {"name": name, "version": "1.0.0"},
    }


class Wire:
    def __init__(self, process, lines, url=None):
        self.process, self.lines, self.url = process, lines, url
        self.sequence = 0
        self.status = 0
        self.headers = {}
        self.sent = []

    def call(self, method, params=None, *, version=VERSION, capabilities=None,
             owner="alice", headers=None, meta=True, chunked=False):
        self.sequence += 1
        values = dict(params or {})
        if meta:
            values["_meta"] = envelope(version, capabilities)
        message = {"jsonrpc": "2.0", "id": self.sequence, "method": method, "params": values}
        self.sent.append(message)
        data = json.dumps(message).encode()
        if self.url:
            url = urlsplit(self.url)
            connection = http.client.HTTPConnection(url.hostname, url.port, timeout=15)
            request_headers = {
                "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                "Mcp-Method": method, "MCP-Protocol-Version": version,
                "Authorization": f"Bearer local-{owner}",
            }
            if method in {"tools/call", "prompts/get"}:
                request_headers["Mcp-Name"] = values["name"]
            if method == "resources/read":
                request_headers["Mcp-Name"] = values["uri"]
            request_headers.update(headers or {})
            try:
                body = [data[:len(data) // 2], data[len(data) // 2:]] if chunked else data
                connection.request("POST", url.path, body, request_headers, encode_chunked=chunked)
                response = connection.getresponse()
                self.status = response.status
                self.headers = dict((k.lower(), v) for k, v in response.getheaders())
                text = response.read().decode()
            finally:
                connection.close()
            if "text/event-stream" in self.headers.get("content-type", ""):
                messages = [json.loads(line[5:].strip()) for line in text.splitlines() if line.startswith("data:")]
                return next(item for item in messages if item.get("id") == self.sequence)
            if "application/json" not in self.headers.get("content-type", ""):
                return {"http_error": self.status, "body": text}
            return json.loads(text)
        self.process.stdin.write(data.decode() + "\n")
        self.process.stdin.flush()
        while True:
            line = self.lines.get(timeout=15)
            if line is None:
                raise RuntimeError("Server closed stdout without answering")
            reply = json.loads(line)
            if reply.get("id") == self.sequence:
                return reply
            if "method" in reply and "id" in reply:
                raise AssertionError("Unexpected server-to-client request")


@contextmanager
def running(command, *, http=False, env=None):
    """Reap the exact child and keep failure logs; no global process killing."""
    with tempfile.TemporaryFile(mode="w+t", encoding="utf-8") as stderr:
        process = subprocess.Popen(
            [*command, *(["--http", "--port", "0"] if http else [])],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
            text=True, encoding="utf-8", env={**os.environ, **(env or {})},
        )
        lines = queue.Queue()

        def drain():
            for line in process.stdout:
                lines.put(line)
            lines.put(None)

        thread = threading.Thread(target=drain, daemon=True)
        thread.start()
        try:
            url = None
            if http:
                line = lines.get(timeout=60)
                if line is None:
                    raise RuntimeError("Server failed before readiness")
                url = json.loads(line)["url"]
                address = urlsplit(url)
                deadline = time.monotonic() + 15
                while True:
                    try:
                        with socket.create_connection((address.hostname, address.port), timeout=1):
                            break
                    except ConnectionRefusedError:
                        if process.poll() is not None or time.monotonic() >= deadline:
                            raise
                        time.sleep(0.02)
            yield Wire(process, lines, url)
        except BaseException:
            stderr.seek(0)
            print(stderr.read())
            raise
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=10)
            process.stdin.close()
            process.stdout.close()
            thread.join(timeout=5)


def content(reply):
    result = reply["result"]
    if result.get("isError"):
        raise AssertionError(result)
    if "structuredContent" in result:
        return result["structuredContent"]
    return json.loads(result["content"][0]["text"])


def sample_command(argv):
    if "--" not in argv:
        raise SystemExit("Usage: python test_protocol.py -- <server command> [arguments]")
    return argv[argv.index("--") + 1:]


def client_command(command):
    args = list(command)
    if args[-1].endswith(".dll"):
        return [*args, "--client"]
    server = Path(args[-1])
    args[-1] = str(server.with_name("client" + server.suffix))
    return args


def run_client(command, *, url=None, answer=None):
    args = [*client_command(command), *(["--url", url] if url else [])]
    result = subprocess.run(args, input=answer, text=True, capture_output=True, timeout=30)
    if result.returncode:
        raise AssertionError(f"Client failed ({result.returncode}):\n{result.stdout}\n{result.stderr}")
    return result.stdout


@contextmanager
def capture_http(upstream):
    """Transparent loopback recorder, never a fake MCP implementation."""
    messages = []
    target = urlsplit(upstream)

    class Recorder(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.headers.get("Transfer-Encoding") == "chunked":
                chunks = []
                total = 0
                while True:
                    size = int(self.rfile.readline().split(b";", 1)[0], 16)
                    if size == 0:
                        while self.rfile.readline() != b"\r\n":
                            pass
                        break
                    total += size
                    if total > 1_048_576:
                        raise ValueError("Test request exceeds 1 MiB")
                    chunks.append(self.rfile.read(size))
                    if self.rfile.read(2) != b"\r\n":
                        raise ValueError("Malformed chunk terminator")
                body = b"".join(chunks)
            else:
                body = self.rfile.read(int(self.headers["Content-Length"]))
            request = json.loads(body)
            connection = http.client.HTTPConnection(target.hostname, target.port, timeout=15)
            try:
                headers = {k: v for k, v in self.headers.items()
                           if k.lower() not in {"host", "content-length", "connection", "transfer-encoding"}}
                connection.request("POST", target.path, body, headers)
                response = connection.getresponse()
                content_type = response.getheader("content-type", "application/json")
                data = response.read()
                messages.append((request, {k.lower(): v for k, v in headers.items()}, data.decode()))
                self.send_response(response.status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            finally:
                connection.close()

        def log_message(self, format, *args):
            pass

    recorder = ThreadingHTTPServer(("127.0.0.1", 0), Recorder)
    thread = threading.Thread(target=recorder.serve_forever)
    thread.start()
    try:
        yield f"http://127.0.0.1:{recorder.server_port}/mcp", messages
    finally:
        recorder.shutdown()
        recorder.server_close()
        thread.join(timeout=5)


def response_message(body):
    if body.startswith("event:") or body.startswith("data:"):
        replies = [json.loads(line[5:].strip()) for line in body.splitlines() if line.startswith("data:")]
        return next(reply for reply in replies if "id" in reply)
    return json.loads(body)


def check_client_envelopes(test, messages):
    test.assertTrue(messages)
    for request, headers, response in messages:
        test.assertNotIn(request["method"], {"initialize", "notifications/initialized"})
        version = request["params"]["_meta"]["io.modelcontextprotocol/protocolVersion"]
        if version == "1900-01-01":
            test.assertEqual(request["method"], "server/discover")
            test.assertEqual(response_message(response)["error"]["code"], -32022)
        else:
            test.assertEqual(version, VERSION)
        test.assertIn("io.modelcontextprotocol/clientCapabilities", request["params"]["_meta"])
        test.assertIn("io.modelcontextprotocol/clientInfo", request["params"]["_meta"])
        test.assertEqual(headers["mcp-method"], request["method"])
        test.assertEqual(headers["mcp-protocol-version"], version)
        test.assertNotIn("mcp-session-id", headers)
        if request["method"] == "tools/call":
            test.assertEqual(headers["mcp-name"], request["params"]["name"])
        else:
            test.assertNotIn("mcp-name", headers)
