"""Request headers, progress and HTTP boundaries on a real loopback server."""

import json

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
import pytest

from conftest import VERSION, discover, response_json, wire_request


@pytest.mark.anyio
async def test_stateless_http_progress_and_headers(sample, serve):
    module = sample("06-http-streaming/solution/python")
    requests = []
    progress = []

    async def record(request):
        requests.append((request.method, dict(request.headers), request.content))

    async def show(done, total, message):
        progress.append((done, total, message))

    with serve(module.app) as url:
        async with httpx2.AsyncClient(
            event_hooks={"request": [record]}, timeout=httpx2.Timeout(30, read=30),
        ) as http:
            async with Client(
                streamable_http_client(url + "/mcp", http_client=http), mode=VERSION,
            ) as client:
                discovery = await discover(client)
                assert VERSION in discovery.supported_versions
                assert [tool.name for tool in (await client.list_tools()).tools] == ["process_files"]
                result = await client.call_tool(
                    "process_files", {"message": "hello"}, progress_callback=show,
                )
                assert not result.is_error
                assert result.structured_content == {
                    "files": ["file_1.txt", "file_2.txt", "file_3.txt"], "message": "hello",
                }
                assert [entry[0] for entry in progress] == [1, 2, 3]
        assert requests
        for method, headers, body in requests:
            assert method == "POST"
            assert "mcp-session-id" not in headers
            request = json.loads(body)
            assert request["method"] != "initialize"
            assert headers["mcp-method"] == request["method"]
            assert headers["mcp-protocol-version"] == VERSION
            if request["method"] == "tools/call":
                assert headers["mcp-name"] == "process_files"
        headers = {
            "Accept": "application/json, text/event-stream",
            "Mcp-Method": "server/discover",
            "MCP-Protocol-Version": VERSION,
        }
        response = httpx2.post(url + "/mcp", json=wire_request("server/discover"), headers=headers)
        assert response_json(response)["result"]["resultType"] == "complete"
        bad_host = httpx2.post(
            url + "/mcp", json=wire_request("server/discover"),
            headers={**headers, "Host": "attacker.example"},
        )
        assert bad_host.status_code in {400, 403, 421}
        bad_origin = httpx2.post(
            url + "/mcp", json=wire_request("server/discover"),
            headers={**headers, "Origin": "https://attacker.example"},
        )
        assert bad_origin.status_code == 403
        invalid = httpx2.post(
            url + "/mcp", json=wire_request("tools/list", version="1900-01-01"),
            headers={**headers, "Mcp-Method": "tools/list", "MCP-Protocol-Version": "1900-01-01"},
        )
        assert invalid.status_code == 400
        assert response_json(invalid)["error"]["code"] == -32022
        mismatch = httpx2.post(
            url + "/mcp", json=wire_request("server/discover"),
            headers={**headers, "Mcp-Method": "tools/list"},
        )
        assert mismatch.status_code == 400
        assert "error" in response_json(mismatch)
        wrong_name = httpx2.post(
            url + "/mcp",
            json=wire_request("tools/call", params={"name": "process_files", "arguments": {"message": "hello"}}),
            headers={**headers, "Mcp-Method": "tools/call", "Mcp-Name": "different_tool"},
        )
        assert wrong_name.status_code == 400
        assert "error" in response_json(wrong_name)
