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
        approve = AsyncMock(return_value=True)
        assert await module.answer(client, provider, "test-model", "Add 2 to 20", approve) == "22"
        approve.assert_awaited_once_with("add", {"a": 2, "b": 20})
    messages = create.call_args_list[1].kwargs["messages"]
    assert messages[-1]["role"] == "tool"
    assert messages[-1]["tool_call_id"] == "call-1"
    assert '"result":22' in messages[-1]["content"]


@pytest.mark.anyio
async def test_denied_tool_is_not_called(sample):
    module = sample("03-llm-client/solution/python", "client.py")
    tool = SimpleNamespace(name="add", description="add", input_schema={"type": "object"})
    client = SimpleNamespace(list_tools=AsyncMock(return_value=SimpleNamespace(tools=[tool])), call_tool=AsyncMock())
    call = SimpleNamespace(type="function", function=SimpleNamespace(name="add", arguments='{"a":2,"b":20}'))
    message = SimpleNamespace(tool_calls=[call], model_dump=lambda **kwargs: {})
    create = AsyncMock(return_value=SimpleNamespace(choices=[SimpleNamespace(message=message)]))
    provider = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    with pytest.raises(PermissionError, match="not approved"):
        await module.answer(client, provider, "test-model", "Add 2 to 20", AsyncMock(return_value=False))
    client.call_tool.assert_not_awaited()
