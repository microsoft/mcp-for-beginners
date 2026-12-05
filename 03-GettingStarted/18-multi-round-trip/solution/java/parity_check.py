"""Drive the Java client and url_client.py through the same scripted scenarios and compare.

Run after `mvn -B -ntp verify` from this folder: python -W error parity_check.py
Each run uses a fresh url_server.py, because the server remembers a connected key.
This script plays the person (stdin) and the browser (the loopback connect page).
A small proxy rewrites one result's resultType to check how the Java client decodes it.
"""

from contextlib import contextmanager
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import queue
import re
import subprocess
import sys
import threading
import time
import unittest
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import ProxyHandler, Request, build_opener

HERE = Path(__file__).resolve().parent
PYTHON_DIR = HERE.parent / "python"
JAR = HERE / "target" / "url-client.jar"
TIMEOUT = 60
CONSENT = "open / decline / cancel: "
READY = "Finish in the browser, then press Enter to retry (or type cancel): "
NOT_CONNECTED = "the demo service isn't connected, so no forecast was fetched"
FORECAST = "complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server."
BROWSER = build_opener(ProxyHandler({}))  # Talk to loopback directly, never through a proxy.


class Process:
    """A child process whose stdout is read as it arrives, so prompts without newlines are visible."""

    def __init__(self, command: list[str], cwd: Path) -> None:
        env = {**os.environ, "PYTHONUNBUFFERED": "1"}
        self.proc = subprocess.Popen(
            command, cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        self.chunks: queue.Queue[bytes] = queue.Queue()
        self.output = ""
        self.errors: list[bytes] = []
        threading.Thread(target=self._pump, daemon=True).start()
        threading.Thread(target=lambda: self.errors.extend(iter(self.proc.stderr.readline, b"")), daemon=True).start()

    def _pump(self) -> None:
        for chunk in iter(lambda: self.proc.stdout.read1(4096), b""):
            self.chunks.put(chunk)

    def wait_for(self, text: str, count: int = 1) -> str:
        deadline = time.monotonic() + TIMEOUT
        while self.output.count(text) < count:
            try:
                chunk = self.chunks.get(timeout=max(0.0, deadline - time.monotonic()))
            except queue.Empty:
                raise AssertionError(f"Timed out waiting for {text!r}.\n{self.describe()}") from None
            self.output += chunk.decode("utf-8", "replace").replace("\r\n", "\n")
        return self.output

    def send(self, line: str) -> None:
        self.proc.stdin.write(f"{line}\n".encode())
        self.proc.stdin.flush()

    def finish(self, check: bool = True) -> str:
        self.proc.stdin.close()
        if self.proc.wait(timeout=TIMEOUT) != 0 and check:
            raise AssertionError(f"Exit code {self.proc.returncode}.\n{self.describe()}")
        while True:
            try:
                self.output += self.chunks.get(timeout=2).decode("utf-8", "replace").replace("\r\n", "\n")
            except queue.Empty:
                return self.output

    def stop(self) -> None:
        if self.proc.poll() is None:
            self.proc.kill()
            self.proc.wait(timeout=TIMEOUT)
        for stream in (self.proc.stdin, self.proc.stdout, self.proc.stderr):
            if not stream.closed:
                stream.close()

    def describe(self) -> str:
        return f"stdout:\n{self.output}\nstderr:\n{b''.join(self.errors).decode('utf-8', 'replace')}"


def browser_step(link: str, sign_in: str) -> int:
    """Act as the person's browser: load the page, then submit the form with its own Origin."""
    origin = "{0.scheme}://{0.netloc}".format(urlsplit(link))
    with BROWSER.open(Request(link), timeout=TIMEOUT) as page:
        if page.status != 200 or b'name="api_key"' not in page.read():
            raise AssertionError("The connect page didn't show its form")
    form = urlencode({"sign_in": sign_in, "api_key": "demo-key-12345"}).encode()
    try:
        with BROWSER.open(Request(link, data=form, headers={"Origin": origin}), timeout=TIMEOUT) as reply:
            return reply.status
    except HTTPError as error:
        return error.code


def outcome(transcript: str) -> str:
    """The client's last line, without the prompt it followed (typed answers aren't echoed)."""
    return transcript.splitlines()[-1].removeprefix(READY).removeprefix(CONSENT)


@contextmanager
def rewriting_proxy(upstream: str, rewrite):
    """Forward each POST to the server, then apply `rewrite` to a complete tools/call result."""
    target = urlsplit(upstream)
    rewritten = []
    hop_by_hop = {"host", "content-length", "connection", "upgrade", "http2-settings", "transfer-encoding"}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            body = self.rfile.read(int(self.headers["Content-Length"]))
            headers = {k: v for k, v in self.headers.items() if k.lower() not in hop_by_hop}
            upstream_connection = http.client.HTTPConnection(target.hostname, target.port, timeout=TIMEOUT)
            try:
                upstream_connection.request("POST", target.path, body, headers)
                response = upstream_connection.getresponse()
                content_type = response.getheader("Content-Type", "")
                data = response.read()
            finally:
                upstream_connection.close()
            if json.loads(body).get("method") == "tools/call" and "application/json" in content_type:
                message = json.loads(data)
                result = message.get("result")
                if isinstance(result, dict) and result.get("resultType") == "complete":
                    rewrite(result)
                    rewritten.append(result)
                    data = json.dumps(message).encode()
            self.send_response(response.status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, format, *args) -> None:
            pass

    proxy = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=proxy.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{proxy.server_port}/mcp", rewritten
    finally:
        proxy.shutdown()
        proxy.server_close()
        thread.join(timeout=TIMEOUT)


def normalize(transcript: str) -> str:
    transcript = re.sub(r"/connect/[A-Za-z0-9_-]{32}", "/connect/<link>", transcript)
    return re.sub(r"127\.0\.0\.1:\d+", "127.0.0.1:<port>", transcript)


class ParityTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        if not JAR.is_file():
            raise unittest.SkipTest(f"Build first: {JAR} is missing")

    def clients(self, url: str | None) -> dict[str, tuple[list[str], Path]]:
        where = ["--url", url] if url else []
        return {
            "java": (["java", "-jar", str(JAR), "--no-browser", "--python", sys.executable, *where], HERE),
            "python": ([sys.executable, "-W", "error", "url_client.py", "--no-browser", *where], PYTHON_DIR),
        }

    def run_scenario(self, transport: str, answer: str) -> dict[str, str]:
        transcripts = {}
        for name in ("java", "python"):
            server = None
            try:
                url = None
                if transport == "http":
                    server = Process([sys.executable, "-W", "error", "url_server.py", "--http", "--port", "0"], PYTHON_DIR)
                    url = json.loads(server.wait_for("\n").splitlines()[0])["url"]
                command, cwd = self.clients(url)[name]
                client = Process(command, cwd)
                try:
                    transcripts[name] = self.drive(client, answer, "local-alice" if url else "local-process")
                finally:
                    client.stop()
            finally:
                if server is not None:
                    server.stop()
        self.assertEqual(normalize(transcripts["python"]), normalize(transcripts["java"]))
        return transcripts

    def drive(self, client: Process, answer: str, sign_in: str) -> str:
        shown = client.wait_for(CONSENT)
        link = re.search(r"^Full URL: (\S+)$", shown, re.MULTILINE).group(1)
        client.send(answer)
        if answer != "open":
            return client.finish()
        client.wait_for(READY)
        client.send("")  # Retry before finishing in the browser.
        client.wait_for(READY, count=2)
        self.assertIn("The server says the browser step isn't finished yet.", client.output)
        self.assertEqual(200, browser_step(link, sign_in))
        client.send("")
        return client.finish()

    def test_http_open_connect_and_retry(self) -> None:
        transcripts = self.run_scenario("http", "open")
        self.assertEqual(FORECAST, outcome(transcripts["java"]))
        self.assertEqual(2, transcripts["java"].count("input_required: original request has ended"))
        self.assertIn("Warning: Loopback HTTP is for local development only.", transcripts["java"])

    def test_http_decline(self) -> None:
        transcripts = self.run_scenario("http", "decline")
        self.assertEqual(f"error: decline: {NOT_CONNECTED}", outcome(transcripts["java"]))

    def test_http_unrecognized_answer_cancels(self) -> None:
        transcripts = self.run_scenario("http", "maybe")
        self.assertIn("Cancelled; unrecognized input is never consent.", transcripts["java"])
        self.assertEqual(f"error: cancel: {NOT_CONNECTED}", outcome(transcripts["java"]))

    def test_stdio_open_connect_and_retry(self) -> None:
        transcripts = self.run_scenario("stdio", "open")
        self.assertIn('Server "Demo forecast" (STDIO: url_server.py)', transcripts["java"])
        self.assertEqual(FORECAST, outcome(transcripts["java"]))

    def java_decline_through(self, rewrite) -> Process:
        """Decline in the Java client while a proxy rewrites the server's final result."""
        server = Process([sys.executable, "-W", "error", "url_server.py", "--http", "--port", "0"], PYTHON_DIR)
        try:
            url = json.loads(server.wait_for("\n").splitlines()[0])["url"]
            with rewriting_proxy(url, rewrite) as (proxy_url, rewritten):
                client = Process(["java", "-jar", str(JAR), "--no-browser", "--url", proxy_url], HERE)
                try:
                    client.wait_for(CONSENT)
                    client.send("decline")
                    client.finish(check=False)
                finally:
                    client.stop()
            self.assertEqual(1, len(rewritten), "The proxy should rewrite exactly the final result")
            return client
        finally:
            server.stop()

    def test_unknown_result_type_is_invalid_not_complete(self) -> None:
        client = self.java_decline_through(lambda result: result.update(resultType="mystery"))
        self.assertNotEqual(0, client.proc.returncode)
        self.assertIn("resultType the client doesn't accept: mystery", client.describe())
        self.assertNotIn("error: decline", client.output)

    def test_known_gap_absent_result_type_is_accepted_as_complete(self) -> None:
        # url_client.py rejects this; Java SDK 2.2.0 decodes a missing resultType as complete.
        client = self.java_decline_through(lambda result: result.pop("resultType"))
        self.assertEqual(0, client.proc.returncode)
        self.assertEqual(f"error: decline: {NOT_CONNECTED}", outcome(client.output))


if __name__ == "__main__":
    unittest.main(verbosity=2)
