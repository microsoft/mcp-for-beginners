"""Shared fixtures exercise real SDK transports; only cloud providers are mocked."""

from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import socket
import sys
import threading
import time

import httpx2
from mcp import Client
from mcp.types import DiscoverResult
import pytest
import uvicorn

MODULE = Path(__file__).resolve().parents[2]
VERSION = "2026-07-28"


async def discover(client: Client) -> DiscoverResult:
    """Pinned mode caches a synthetic result; force a real wire request."""
    result = DiscoverResult.model_validate(await client.session.send_discover(VERSION))
    client.session.adopt(result)
    return result


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def sample(monkeypatch):
    def load(relative: str, filename: str = "server.py"):
        root = MODULE / relative
        monkeypatch.syspath_prepend(str(root))
        name = "lesson_" + relative.replace("/", "_").replace("-", "_") + "_" + filename.replace(".", "_")
        spec = importlib.util.spec_from_file_location(name, root / filename)
        module = importlib.util.module_from_spec(spec)
        monkeypatch.setitem(sys.modules, name, module)
        spec.loader.exec_module(module)
        return module
    return load


@pytest.fixture
def serve():
    @contextmanager
    def running(app=None, *, factory=None):
        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
        url = f"http://127.0.0.1:{port}"
        if factory is not None:
            app = factory(url)
        server = uvicorn.Server(uvicorn.Config(app, log_level="error"))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [listener]}, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + 10
            while not server.started:
                if not thread.is_alive() or time.monotonic() >= deadline:
                    raise RuntimeError("HTTP fixture failed to start")
                time.sleep(0.01)
            # Confirm a real listener responds before yielding it.
            response = httpx2.get(url + "/not-a-route")
            assert response.status_code == 404
            yield url
        finally:
            server.should_exit = True
            thread.join(timeout=10)
            listener.close()
            assert not thread.is_alive(), "HTTP fixture did not stop"
    return running


def wire_request(method: str, *, params=None, version=VERSION) -> dict:
    return {
        "jsonrpc": "2.0", "id": 1, "method": method,
        "params": {
            **(params or {}),
            "_meta": {
                "io.modelcontextprotocol/protocolVersion": version,
                "io.modelcontextprotocol/clientCapabilities": {},
            },
        },
    }


def response_json(response: httpx2.Response, *, request_id: int = 1) -> dict:
    if "application/json" in response.headers["content-type"]:
        return response.json()
    events = [
        json.loads(line.removeprefix("data:").strip())
        for line in response.text.splitlines() if line.startswith("data:")
    ]
    return next(event for event in events if event.get("id") == request_id)
