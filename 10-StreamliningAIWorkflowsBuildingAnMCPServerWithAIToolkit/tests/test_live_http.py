"""Verify the documented entry points on an actual loopback socket."""

import asyncio
import os
import socket
import subprocess
import sys
import time
from types import ModuleType

import pytest
from mcp import Client

from conftest import SCRIPTS


@pytest.mark.parametrize("lesson", ["browser", "weather", "github"])
def test_live_http_entrypoint(lessons: dict[str, ModuleType], lesson: str) -> None:
    with socket.socket() as reservation:
        reservation.bind(("127.0.0.1", 0))
        port = reservation.getsockname()[1]
    with subprocess.Popen(
        [sys.executable, str(SCRIPTS[lesson]), "http"],
        env={**os.environ, "PORT": str(port)},
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
    ) as process:
        try:
            for _ in range(150):
                if process.poll() is not None:
                    pytest.fail(f"Server exited: {process.stderr.read()}")
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=0.1):
                        break
                except OSError:
                    time.sleep(0.1)
            else:
                pytest.fail("HTTP entry point did not become ready in 15 seconds.")

            async def run() -> None:
                async with Client(f"http://127.0.0.1:{port}/mcp", mode="2026-07-28") as client:
                    await lessons["agent"].discover(client)
                    result = await client.list_tools()
                    assert result.tools
                    if lesson == "browser":
                        result = await client.call_tool("inspect_lesson_page", {})
                        assert not result.is_error
                        assert result.structured_content["title"] == "MCP browser lesson"
                    elif lesson == "weather":
                        result = await client.call_tool("get_weather", {"location": "Seattle"})
                        assert not result.is_error
                        assert result.structured_content["temperature_c"] == 21
            asyncio.run(run())
        finally:
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=10)
