"""Exercise the optional code-lookup client and server over real stdio."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from mcp import Client, StdioServerParameters
import pytest

from conftest import MODULE, VERSION, discover, wire_request

SAMPLE = MODULE / "02-client" / "solution" / "python" / "code-lookup"


@pytest.fixture
def lookup_repo(tmp_path):
    shutil.copyfile(SAMPLE / "fixture" / "example.py", tmp_path / "example.py")
    return tmp_path


@pytest.mark.anyio
async def test_discovery_lookup_and_invalid_input(lookup_repo):
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(SAMPLE / "server.py")],
        env={"LOOKUP_REPO": str(lookup_repo)},
    )
    async with Client(parameters, mode=VERSION, cache=None, read_timeout_seconds=20) as client:
        discovery = await discover(client)
        assert VERSION in discovery.supported_versions
        assert discovery.result_type == "complete"
        assert [tool.name for tool in (await client.list_tools()).tools] == ["find_symbol"]
        result = await client.call_tool("find_symbol", {"symbol": "parse_config"})
        assert not result.is_error
        assert result.result_type == "complete"
        assert result.structured_content == {
            "file": "example.py",
            "symbol": "parse_config",
            "definitions": [{"line": 1, "source": "def parse_config(raw):"}],
            "calls": [{"line": 6, "caller": "load_config", "source": "    return parse_config(raw)"}],
        }
        missing = await client.call_tool("find_symbol", {"symbol": "not_present"})
        assert not missing.is_error
        assert missing.structured_content["definitions"] == []
        assert missing.structured_content["calls"] == []
        assert (await client.call_tool("find_symbol", {"symbol": "../example"})).is_error
        source = lookup_repo / "example.py"
        marker = lookup_repo / "executed"
        source.write_text(
            "from pathlib import Path\n"
            "Path(__file__).with_name('executed').write_text('unsafe')\n"
            "def parse_config(raw):\n    return raw\n",
            encoding="utf-8",
        )
        result = await client.call_tool("find_symbol", {"symbol": "parse_config"})
        assert not result.is_error
        assert result.structured_content["definitions"][0]["line"] == 3
        assert not marker.exists()
        source.write_text("x" * (64 * 1024 + 1), encoding="utf-8")
        assert (await client.call_tool("find_symbol", {"symbol": "parse_config"})).is_error
        (lookup_repo / "example.py").unlink()
        assert (await client.call_tool("find_symbol", {"symbol": "parse_config"})).is_error


@pytest.mark.anyio
@pytest.mark.parametrize("newline", ["\n", "\r\n", "\r"])
async def test_lookup_preserves_python_line_numbers(lookup_repo, newline):
    source = newline.join([
        "# comment with \u2028 and \f separators",
        "def parse_config():",
        "    pass",
        "parse_config()",
    ])
    (lookup_repo / "example.py").write_bytes(source.encode("utf-8"))
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(SAMPLE / "server.py")],
        env={"LOOKUP_REPO": str(lookup_repo)},
    )
    async with Client(parameters, mode=VERSION, cache=None, read_timeout_seconds=20) as client:
        await discover(client)
        result = await client.call_tool("find_symbol", {"symbol": "parse_config"})
        assert not result.is_error
        assert result.structured_content["definitions"] == [
            {"line": 2, "source": "def parse_config():"}
        ]
        assert result.structured_content["calls"] == [
            {"line": 4, "caller": None, "source": "parse_config()"}
        ]


@pytest.mark.anyio
async def test_definition_expressions_use_enclosing_function(lookup_repo):
    (lookup_repo / "example.py").write_text(
        "def outer():\n"
        "    @parse_config()\n"
        "    def inner(value=parse_config()):\n"
        "        return parse_config()\n"
        "    @parse_config()\n"
        "    async def later(value=parse_config()):\n"
        "        return parse_config()\n"
        "@parse_config()\n"
        "def top(value=parse_config()):\n"
        "    return parse_config()\n",
        encoding="utf-8",
    )
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(SAMPLE / "server.py")],
        env={"LOOKUP_REPO": str(lookup_repo)},
    )
    async with Client(parameters, mode=VERSION, cache=None, read_timeout_seconds=20) as client:
        await discover(client)
        result = await client.call_tool("find_symbol", {"symbol": "parse_config"})
        assert not result.is_error
        calls = sorted(result.structured_content["calls"], key=lambda call: call["line"])
        assert [(call["line"], call["caller"]) for call in calls] == [
            (2, "outer"), (3, "outer"), (4, "inner"),
            (5, "outer"), (6, "outer"), (7, "later"),
            (8, None), (9, None), (10, "top"),
        ]


def test_unsupported_protocol_is_rejected(lookup_repo):
    result = subprocess.run(
        [sys.executable, str(SAMPLE / "server.py")],
        input=json.dumps(wire_request("tools/list", version="1900-01-01")) + "\n",
        env={**os.environ, "LOOKUP_REPO": str(lookup_repo)},
        capture_output=True, text=True, timeout=30, check=True,
    )
    error = json.loads(result.stdout.splitlines()[0])["error"]
    assert error["code"] == -32022
    assert VERSION in error["data"]["supported"]


def test_client_runs_from_another_directory(lookup_repo, tmp_path_factory):
    result = subprocess.run(
        [sys.executable, str(SAMPLE / "client.py")],
        cwd=tmp_path_factory.mktemp("working-directory"),
        env={**os.environ, "LOOKUP_REPO": str(lookup_repo)},
        capture_output=True, text=True, timeout=60, check=True,
    )
    assert "find_symbol" in result.stdout
    assert "load_config" in result.stdout
