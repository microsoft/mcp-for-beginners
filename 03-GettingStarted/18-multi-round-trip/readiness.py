"""Start an HTTP sample and wait until it answers a real MCP request."""

from contextlib import contextmanager
import http.client
import json
import time
from urllib.parse import urlsplit

from modern_wire import envelope, running

READY_BUDGET_SECONDS = 20.0


def wait_until_ready(url, *, budget=READY_BUDGET_SECONDS):
    """Retry server/discover with backoff until HTTP 200, or fail with the last error."""
    target = urlsplit(url)
    body = json.dumps({"jsonrpc": "2.0", "id": "readiness", "method": "server/discover",
                       "params": {"_meta": envelope()}}).encode()
    headers = {
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "Mcp-Method": "server/discover", "MCP-Protocol-Version": envelope()["io.modelcontextprotocol/protocolVersion"],
        "Authorization": "Bearer local-alice",
    }
    deadline = time.monotonic() + budget
    delay, attempts, last = 0.05, 0, "no attempt made"
    while True:
        attempts += 1
        remaining = deadline - time.monotonic()
        connection = http.client.HTTPConnection(target.hostname, target.port, timeout=max(0.5, min(5.0, remaining)))
        try:
            connection.request("POST", target.path, body, headers)
            response = connection.getresponse()
            text = response.read().decode(errors="replace")
            if response.status == 200:
                return attempts
            if response.status < 500:
                raise AssertionError(f"{url} is up but rejected server/discover: HTTP {response.status} {text[:200]}")
            last = f"HTTP {response.status} {text[:200]}"
        except (OSError, http.client.HTTPException) as error:
            last = repr(error)
        finally:
            connection.close()
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise AssertionError(f"{url} didn't answer server/discover within {budget:.0f} s "
                                 f"({attempts} attempts). Last error: {last}")
        time.sleep(min(delay, remaining))
        delay = min(delay * 2, 1.0)


@contextmanager
def serving(command, **options):
    """Like modern_wire.running(http=True), but yields only after a real request succeeds."""
    with running(command, http=True, **options) as wire:
        wait_until_ready(wire.url)
        yield wire
