"""Offline checks for the Foundry Toolbox lesson's list_tools.py.

A local MCP server stands in for a toolbox and requires a bearer token. No
Azure resources or credentials are used.
"""

import sys

import pytest
from mcp.server import MCPServer
from starlette.responses import PlainTextResponse

ROOT = "16-foundry-toolbox/python"
TOKEN = "test-only-token"


def fake_toolbox(calls: list[str]):
    server = MCPServer("fake-toolbox")

    @server.tool(meta={"tool_configuration": {"require_approval": "always"}})
    def send_email(to: str) -> str:
        """Send an email.

        Needs approval before every call."""
        calls.append(to)
        return "sent"

    @server.tool()
    def search_docs(query: str) -> str:
        """Search documentation."""
        calls.append(query)
        return "result"

    app = server.streamable_http_app(stateless_http=True, host="127.0.0.1")

    async def guarded(scope, receive, send):
        if scope["type"] == "http" and scope["path"].startswith("/mcp"):
            headers = dict(scope["headers"])
            if headers.get(b"authorization") != f"Bearer {TOKEN}".encode():
                await PlainTextResponse("unauthorized", status_code=401)(scope, receive, send)
                return
        await app(scope, receive, send)

    return guarded


@pytest.mark.anyio
async def test_lists_tools_with_bearer_token_without_calling_them(sample, serve):
    module = sample(ROOT, "list_tools.py")
    calls: list[str] = []
    with serve(fake_toolbox(calls)) as url:
        version, tools = await module.list_toolbox_tools(url + "/mcp", TOKEN)
    assert version
    by_name = {tool.name: tool for tool in tools}
    assert set(by_name) == {"send_email", "search_docs"}
    assert module.approval_setting(by_name["send_email"]) == "always"
    assert module.approval_setting(by_name["search_docs"]) == "not set"
    assert calls == []


@pytest.mark.anyio
async def test_wrong_token_is_rejected(sample, serve):
    module = sample(ROOT, "list_tools.py")
    with serve(fake_toolbox([])) as url:
        with pytest.raises(module.ToolboxAccessError, match="HTTP 401"):
            await module.list_toolbox_tools(url + "/mcp", "wrong-token")


@pytest.mark.anyio
async def test_missing_endpoint_fails_before_sign_in(sample, monkeypatch, capsys):
    module = sample(ROOT, "list_tools.py")
    monkeypatch.delenv("TOOLBOX_ENDPOINT", raising=False)
    monkeypatch.setitem(sys.modules, "dotenv", None)

    def no_sign_in():
        raise AssertionError("must not request a token without an endpoint")

    monkeypatch.setattr(module, "get_token", no_sign_in)
    assert await module.main() == 2
    assert "TOOLBOX_ENDPOINT isn't set" in capsys.readouterr().err
    with pytest.raises(module.ConfigurationError):
        module.get_endpoint({"TOOLBOX_ENDPOINT": "   "})
