"""Provider failures must remain MCP tool errors, not success-shaped prose."""

import asyncio

import httpx
import pytest
from mcp import Client

from server import SearchProvider, create_server


def test_search_tools_resource_prompt_and_structured_results():
    async def scenario():
        requests = []

        def provider(request):
            requests.append(request)
            assert request.url.params["api_key"] == "test-key-not-a-secret"
            return httpx.Response(
                200,
                json={
                    "organic_results": [{"title": "MCP", "link": "https://modelcontextprotocol.io", "snippet": "Evidence"}],
                    "news_results": [{"title": "News", "date": "2026-12-03"}],
                    "shopping_results": [{"title": "Device", "price": "$10"}],
                    "answer_box": {"answer": "A protocol", "link": "https://modelcontextprotocol.io"},
                },
            )

        async with httpx.AsyncClient(transport=httpx.MockTransport(provider)) as http:
            async with Client(create_server(SearchProvider(http, "test-key-not-a-secret")), mode="2026-07-28") as client:
                tools = (await client.list_tools()).tools
                assert {tool.name for tool in tools} == {"general_search", "news_search", "product_search", "qna"}
                assert (await client.read_resource("search://readme")).result_type == "complete"
                assert (await client.get_prompt("research_plan", {"question": "What is MCP?"})).messages
                for name in ("general_search", "news_search", "product_search"):
                    result = await client.call_tool(name, {"query": "MCP", "num_results": 1})
                    assert not result.is_error
                    assert result.result_type == "complete"
                    assert len(result.structured_content["result"]) == 1
                result = await client.call_tool("qna", {"question": "What is MCP?"})
                assert result.structured_content["kind"] == "answer_box"
                assert len(requests) == 4
                for params in [
                    {"query": "MCP", "num_results": 0},
                    {"query": "MCP", "num_results": 11},
                    {"query": " "},
                ]:
                    assert (await client.call_tool("general_search", params)).is_error
                assert len(requests) == 4

    asyncio.run(scenario())


@pytest.mark.parametrize("payload", [
    {"organic_results": "not a list"},
    {"answer_box": "not structured evidence"},
])
def test_qna_rejects_malformed_evidence(payload):
    async def scenario():
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(lambda _: httpx.Response(200, json=payload))
        ) as http:
            async with Client(create_server(SearchProvider(http, "test-key-not-a-secret")), mode="2026-07-28") as client:
                result = await client.call_tool("qna", {"question": "What is MCP?"})
                assert result.is_error
                assert "malformed answer evidence" in result.content[0].text

    asyncio.run(scenario())


@pytest.mark.parametrize("failure", ["timeout", "rate_limit", "json", "provider", "shape"])
def test_provider_failure_is_error_and_does_not_expose_key(failure, caplog):
    async def scenario():
        def provider(request):
            if failure == "timeout":
                raise httpx.ReadTimeout("URL contains test-key-not-a-secret", request=request)
            if failure == "rate_limit":
                return httpx.Response(429, text="sensitive upstream message")
            if failure == "json":
                return httpx.Response(200, text="not JSON")
            if failure == "provider":
                return httpx.Response(200, json={"error": "sensitive upstream message"})
            return httpx.Response(200, json={"organic_results": "not a list"})

        async with httpx.AsyncClient(transport=httpx.MockTransport(provider)) as http:
            async with Client(create_server(SearchProvider(http, "test-key-not-a-secret")), mode="2026-07-28") as client:
                result = await client.call_tool("general_search", {"query": "MCP"})
                assert result.is_error
                assert "test-key-not-a-secret" not in str(result.content)
                assert "sensitive upstream message" not in str(result.content)
        assert "test-key-not-a-secret" not in caplog.text

    asyncio.run(scenario())
