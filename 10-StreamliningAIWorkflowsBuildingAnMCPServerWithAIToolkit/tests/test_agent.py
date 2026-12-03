"""Use the real provider SDK against typed HTTP fixtures, never paid inference."""

import asyncio
import json
from types import ModuleType

import httpx2
import pytest
from mcp import Client
from openai import AsyncOpenAI

VERSION = "2026-07-28"


def completion(message: dict, reason: str) -> dict:
    return {
        "id": "chatcmpl-fixture", "object": "chat.completion", "created": 1,
        "model": "fixture-deployment", "choices": [{"index": 0, "finish_reason": reason, "message": message}],
    }


def test_model_tools_round_trip(lessons: dict[str, ModuleType]) -> None:
    requests: list[dict] = []

    def provider(request: httpx2.Request) -> httpx2.Response:
        body = json.loads(request.content)
        requests.append(body)
        assert request.url.path == "/openai/v1/chat/completions"
        assert body["model"] == "fixture-deployment"
        if len(requests) == 1:
            assert body["tools"][0]["function"]["parameters"]["type"] == "object"
            return httpx2.Response(200, json=completion({
                "role": "assistant", "content": None,
                "tool_calls": [{"id": "call-weather", "type": "function", "function": {
                    "name": "get_weather", "arguments": '{"location":"Seattle"}',
                }}],
            }, "tool_calls"))
        result = json.loads(body["messages"][-1]["content"])
        assert result["resultType"] == "complete"
        assert result["structuredContent"]["location"] == "Seattle"
        assert body["messages"][-1]["tool_call_id"] == "call-weather"
        return httpx2.Response(200, json=completion({"role": "assistant", "content": "Synthetic weather: 21 C."}, "stop"))

    async def run() -> None:
        async with AsyncOpenAI(
            api_key="fixture-not-a-secret", base_url="https://foundry.invalid/openai/v1/",
            http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(provider)), max_retries=0,
        ) as model:
            async with Client(lessons["weather"].server, mode=VERSION) as client:
                await lessons["agent"].discover(client)
                answer = await lessons["agent"].chat_with_tools(client, model, "fixture-deployment", "Weather?")
                assert answer == "Synthetic weather: 21 C."
    asyncio.run(run())
    assert len(requests) == 2


@pytest.mark.parametrize("name,arguments", [
    ("unknown", "{}"), ("get_weather", "[]"), ("get_weather", "{invalid json"),
])
def test_invalid_model_calls_fail(
    lessons: dict[str, ModuleType], name: str, arguments: str
) -> None:
    def provider(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(200, json=completion({
            "role": "assistant", "content": None,
            "tool_calls": [{"id": "bad-call", "type": "function", "function": {"name": name, "arguments": arguments}}],
        }, "tool_calls"))

    async def run() -> None:
        async with AsyncOpenAI(
            api_key="fixture-not-a-secret", base_url="https://foundry.invalid/openai/v1/",
            http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(provider)), max_retries=0,
        ) as model:
            async with Client(lessons["weather"].server, mode=VERSION) as client:
                with pytest.raises(ValueError):
                    await lessons["agent"].chat_with_tools(client, model, "fixture-deployment", "Weather?")
    asyncio.run(run())


def test_model_loop_is_bounded(lessons: dict[str, ModuleType]) -> None:
    requests = 0

    def provider(request: httpx2.Request) -> httpx2.Response:
        nonlocal requests
        requests += 1
        return httpx2.Response(200, json=completion({
            "role": "assistant", "content": None,
            "tool_calls": [{"id": f"call-{requests}", "type": "function", "function": {
                "name": "get_weather", "arguments": '{"location":"Seattle"}',
            }}],
        }, "tool_calls"))

    async def run() -> None:
        async with AsyncOpenAI(
            api_key="fixture-not-a-secret", base_url="https://foundry.invalid/openai/v1/",
            http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(provider)), max_retries=0,
        ) as model:
            async with Client(lessons["weather"].server, mode=VERSION) as client:
                with pytest.raises(RuntimeError, match="2-round"):
                    await lessons["agent"].chat_with_tools(
                        client, model, "fixture-deployment", "Weather?", max_rounds=2
                    )
    asyncio.run(run())
    assert requests == 2
