"""Only the provider is mocked: tool execution uses the real MCP client."""

from types import SimpleNamespace
from unittest.mock import AsyncMock

from mcp import Client
import pytest

from conftest import VERSION, discover


@pytest.mark.anyio
async def test_provider_tool_result_round_trip(sample):
    module = sample("03-llm-client/solution/python", "client.py")
    server = sample("03-llm-client/solution/python").mcp
    function = SimpleNamespace(name="add", arguments='{"a":2,"b":20}')
    first = SimpleNamespace(
        content=None, tool_calls=[SimpleNamespace(id="call-1", type="function", function=function)],
        model_dump=lambda **kwargs: {
            "role": "assistant", "tool_calls": [
                {"id": "call-1", "type": "function", "function": {"name": "add", "arguments": '{"a":2,"b":20}'}},
            ],
        },
    )
    create = AsyncMock(side_effect=[
        SimpleNamespace(choices=[SimpleNamespace(message=first)]),
        SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="22", tool_calls=None))]),
    ])
    provider = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    async with Client(server, mode=VERSION) as client:
        await discover(client)
        assert await module.answer(client, provider, "test-model", "Add 2 to 20") == "22"
    messages = create.call_args_list[1].kwargs["messages"]
    assert messages[-1]["role"] == "tool"
    assert messages[-1]["tool_call_id"] == "call-1"
    assert '"result":22' in messages[-1]["content"]
