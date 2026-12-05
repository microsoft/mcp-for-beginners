"""Collect a demo API key in the browser so it never passes through the MCP client.

`demo_forecast` returns a URL-mode elicitation through multi-round-trip
requests (MRTR). A small loopback "connect" page served by this process
collects the key and stores it on the server, bound to the user who started
the request. The client learns the outcome only by retrying the original call.
"""

import argparse
from dataclasses import dataclass
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import re
import secrets
import socket
import threading
import time
from urllib.parse import parse_qs, urlsplit

from mcp import MCPError
from mcp.server import MCPServer
from mcp.server.mcpserver import Context, RequestStateSecurity
from mcp.types import (
    CallToolResult, ElicitRequest, ElicitRequestURLParams, ElicitResult, InputRequiredResult, TextContent,
)
import uvicorn

from server import CALLER, TTL, LocalBoundary

# Public teaching values, like the HTTP bearer tokens. A real connect page uses
# the server's own browser sign-in, such as an OpenID Connect session cookie.
PAGE_SIGN_IN = {"local-process": "local-process", "local-alice": "alice", "local-bob": "bob"}
KEY_PATTERN = re.compile(r"[A-Za-z0-9_-]{8,64}")

server = MCPServer(
    "Demo forecast",
    request_state_security=RequestStateSecurity(
        keys=[os.urandom(32)], ttl=TTL, bind_principal=lambda _: CALLER.get(),
    ),
)


@dataclass
class Pending:
    owner: str
    expires: float


class ConnectStore:
    """Server-only state shared by MCP requests and the connect page."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.pending: dict[str, Pending] = {}
        self.keys: dict[str, str] = {}
        self.page_requests = 0  # Every request of any method, so tests can prove nobody prefetched.

    def start(self, owner: str) -> str:
        connection = secrets.token_urlsafe(24)
        now = time.monotonic()
        with self.lock:
            self.pending = {k: v for k, v in self.pending.items() if v.expires > now}
            self.pending[connection] = Pending(owner, now + TTL)
        return connection

    def _active(self, connection: str) -> Pending | None:
        entry = self.pending.get(connection)
        return entry if entry is not None and entry.expires > time.monotonic() else None

    def active(self, connection: str, owner: str | None = None) -> bool:
        with self.lock:
            entry = self._active(connection)
            return entry is not None and owner in {None, entry.owner}

    def discard(self, connection: str) -> None:
        with self.lock:
            self.pending.pop(connection, None)

    def has_key(self, owner: str) -> bool:
        with self.lock:
            return owner in self.keys

    def complete(self, connection: str, sign_in: str, key: str) -> tuple[int, str]:
        with self.lock:
            entry = self._active(connection)
            if entry is None:
                return 404, "This link isn't active. Return to your MCP client and try again."
            if PAGE_SIGN_IN.get(sign_in) != entry.owner:
                return 403, "Sign in as the user who started this request."
            if not KEY_PATTERN.fullmatch(key):
                return 400, "Use 8-64 letters, digits, hyphens, or underscores."
            self.keys[entry.owner] = key
            del self.pending[connection]  # Each link works once.
        return 200, "Connected. Return to your MCP client and retry."


STORE = ConnectStore()
_page: ThreadingHTTPServer | None = None
_page_lock = threading.Lock()

FORM = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Connect the demo forecast service</title></head>
<body><main><h1>Connect the demo forecast service</h1>
<p>What you enter here goes only to this server. Your MCP client and its model never see it.</p>
<form method="post">
<p><label>Teaching sign-in <input name="sign_in" autocomplete="off" required></label></p>
<p><label>Demo API key <input name="api_key" type="password" autocomplete="off" required></label></p>
<p><button>Connect</button></p>
</form>
<p>Teaching sign-ins are public: local-process (STDIO), local-alice, or local-bob (HTTP).</p>
</main></body></html>"""


class ConnectPage(BaseHTTPRequestHandler):
    """The out-of-band page. It answers only loopback, same-origin requests."""

    def origin(self) -> str:
        return f"http://127.0.0.1:{self.server.server_port}"

    def parse_request(self) -> bool:
        with STORE.lock:
            STORE.page_requests += 1
        return super().parse_request()

    def link_id(self) -> str | None:
        if self.headers.get("Host") != self.origin().removeprefix("http://"):
            self.reply(403, "Open this page at 127.0.0.1 only.")
            return None
        match = re.fullmatch(r"/connect/([A-Za-z0-9_-]{32})", urlsplit(self.path).path)
        if match is None:
            self.reply(404, "Not found.")
            return None
        return match.group(1)

    def do_GET(self) -> None:
        connection = self.link_id()
        if connection is None:
            return
        if not STORE.active(connection):
            self.reply(404, "This link isn't active. Return to your MCP client and try again.")
            return
        self.reply(200, FORM, html=True)

    def do_POST(self) -> None:
        connection = self.link_id()
        if connection is None:
            return
        if self.headers.get("Origin", self.origin()) != self.origin():
            self.reply(403, "Cross-site form posts aren't accepted.")
            return
        length = int(self.headers.get("Content-Length") or 0)
        if not 0 < length <= 2048:
            self.reply(413, "Form is empty or too large.")
            return
        form = parse_qs(self.rfile.read(length).decode("utf-8", "replace"))
        status, text = STORE.complete(
            connection, form.get("sign_in", [""])[0], form.get("api_key", [""])[0],
        )
        self.reply(status, text)

    def reply(self, status: int, text: str, *, html: bool = False) -> None:
        body = (text if html else f"<!doctype html><title>Demo forecast</title><p>{escape(text)}</p>").encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'none'; form-action 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args) -> None:
        pass


def page_origin() -> str:
    """Start the loopback page on first use, on a port the OS chooses."""
    global _page
    with _page_lock:
        if _page is None:
            _page = ThreadingHTTPServer(("127.0.0.1", 0), ConnectPage)
            threading.Thread(target=_page.serve_forever, daemon=True).start()
        return f"http://127.0.0.1:{_page.server_port}"


def stop_page() -> None:
    global _page
    with _page_lock:
        if _page is not None:
            _page.shutdown()
            _page.server_close()
            _page = None


def result(text: str, *, error: bool = False) -> CallToolResult:
    return CallToolResult(content=[TextContent(type="text", text=text)], is_error=error)


def require_url_mode(ctx: Context) -> None:
    elicitation = ctx.client_capabilities.elicitation if ctx.client_capabilities else None
    if elicitation is None or elicitation.url is None:
        # A secret must never fall back to form mode, so there's no form alternative.
        raise MCPError(
            code=-32021, message="URL-mode elicitation capability required",
            data={"requiredCapabilities": {"elicitation": {"url": {}}}},
        )


def ask_in_browser(connection: str, message: str) -> InputRequiredResult:
    # The link holds only a random lookup key. MCPServer seals request_state with
    # expiry, caller, method, and argument bindings, so the client can't read or change it.
    return InputRequiredResult(
        input_requests={"connect": ElicitRequest(params=ElicitRequestURLParams(
            message=message, url=f"{page_origin()}/connect/{connection}",
        ))},
        request_state=connection,
    )


@server.tool()
async def demo_forecast(city: str, ctx: Context) -> CallToolResult | InputRequiredResult:
    """Return a made-up forecast. The first call asks for a demo API key in the browser."""
    if not 1 <= len(city) <= 40:
        return result("City must contain 1-40 characters", error=True)
    owner = CALLER.get()
    connection = ctx.request_state
    answer = (ctx.input_responses or {}).get("connect")
    if connection is not None and isinstance(answer, ElicitResult) and answer.action in {"decline", "cancel"}:
        STORE.discard(connection)
        return result(f"{answer.action}: the demo service isn't connected, so no forecast was fetched", error=True)
    # Only server-side state decides completion; an "accept" means consent, not success.
    if STORE.has_key(owner):
        if connection is not None:
            STORE.discard(connection)
        return result(f"Demo forecast for {city}: mild and dry (made-up data). Your key stayed on the server.")
    require_url_mode(ctx)
    if connection is not None and STORE.active(connection, owner):
        return ask_in_browser(connection, "The browser step isn't finished. Finish it on the same page, then retry.")
    return ask_in_browser(STORE.start(owner), "Enter your demo forecast API key on this page. It goes only to the server.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", action="store_true")
    parser.add_argument("--port", type=int, default=8118)
    options = parser.parse_args()
    if options.http:
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", options.port))
            port = listener.getsockname()[1]
            # Listen before announcing the URL so early connections queue instead of timing out.
            listener.listen()
            app = LocalBoundary(server.streamable_http_app(stateless_http=True, json_response=True))
            print(json.dumps({"url": f"http://127.0.0.1:{port}/mcp"}), flush=True)
            uvicorn.Server(uvicorn.Config(app, log_level="error")).run(sockets=[listener])
    else:
        server.run()
