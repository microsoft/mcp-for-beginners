"""A frozen 2025-11-25 Streamable HTTP server behind an auth front.

It uses only the standard library and runs in a background thread on
127.0.0.1 with an ephemeral port. `server/discover` gets the HTTP status you
choose:

- `401` (default): an OAuth front asking for a bearer token.
- `403`: a front that refuses this caller.
- `400`: an empty `400 Bad Request`, the way many 2025 servers reject a
  request they don't recognize.

Everything else is plain 2025-11-25: `initialize`, `tools/list`, and
`tools/call` work without credentials. That's the dangerous shape: a client
that treats the 401 as "this must be an old server" downgrades to a
handshake the front happens to let through.
"""

import argparse
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from frozen_wire import Message, error, legacy_answer


class _Server(ThreadingHTTPServer):
    discover_status: int


class _Handler(BaseHTTPRequestHandler):
    server: _Server

    def log_message(self, format: str, *args: Any) -> None:
        pass  # keep test output readable

    def _send(self, status: int, body: bytes = b"", headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, message: Message) -> None:
        self._send(status, json.dumps(message).encode(), {"Content-Type": "application/json"})

    def do_GET(self) -> None:
        self._send(405)  # no standalone SSE stream and no sessions

    def do_DELETE(self) -> None:
        self._send(405)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length") or 0)
        try:
            message = json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            self._json(400, error(None, -32700, "Parse error"))
            return
        if "id" not in message:
            self._send(202)
            return
        if message.get("method") == "server/discover":
            status = self.server.discover_status
            if status == 401:
                host, port = self.server.server_address[:2]
                metadata = f"http://{host}:{port}/.well-known/oauth-protected-resource"
                self._send(401, headers={"WWW-Authenticate": f'Bearer resource_metadata="{metadata}"'})
            elif status == 403:
                self._send(403, headers={"WWW-Authenticate": 'Bearer error="insufficient_scope"'})
            else:
                self._send(status)
            return
        answer = legacy_answer(message)
        self._json(200, answer or error(message["id"], -32601, "Method not found"))


class HttpPeer:
    """Run the frozen HTTP peer on a background thread: `with HttpPeer(401) as peer: peer.url`."""

    def __init__(self, discover_status: int = 401) -> None:
        self._server = _Server(("127.0.0.1", 0), _Handler)
        self._server.discover_status = discover_status
        self._thread = threading.Thread(target=self._server.serve_forever, kwargs={"poll_interval": 0.05})

    @property
    def url(self) -> str:
        host, port = self._server.server_address[:2]
        return f"http://{host}:{port}/mcp"

    def __enter__(self) -> "HttpPeer":
        self._thread.start()
        return self

    def __exit__(self, *exc_info: object) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discover-status", type=int, choices=[400, 401, 403], default=401)
    options = parser.parse_args()
    with HttpPeer(options.discover_status) as peer:
        print(f"Serving {peer.url} (Ctrl+C to stop)")
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
