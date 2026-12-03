"""A provider-selected tool call, executed through a modern MCP client."""

import asyncio
from collections.abc import Awaitable, Callable
import json
import os
from pathlib import Path
import sys

from dotenv import load_dotenv
from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult
from openai import AsyncOpenAI


async def confirm_tool(name: str, arguments: dict) -> bool:
    """Ask for approval on an interactive terminal; otherwise deny the call."""
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        return False
    details = json.dumps({"tool": name, "arguments": arguments}, ensure_ascii=True)
    reply = await asyncio.to_thread(input, f"Approve tool call {details}? [y/N] ")
    return reply.strip().lower() == "y"


async def answer(
    client: Client, provider: AsyncOpenAI, model: str, prompt: str,
    approve: Callable[[str, dict], Awaitable[bool]] = confirm_tool,
) -> str:
    """Return tool results to the model before requesting its final answer."""
    tools = (await client.list_tools()).tools
    definitions = [
        {"type": "function", "function": {
            "name": tool.name,
            "description": tool.description or tool.name,
            "parameters": tool.input_schema,
        }}
        for tool in tools
    ]
    allowed = {tool.name for tool in tools}
    messages = [{"role": "user", "content": prompt}]
    response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
    message = response.choices[0].message
    messages.append(message.model_dump(exclude_none=True))
    for call in message.tool_calls or []:
        if call.type != "function" or call.function.name not in allowed:
            raise ValueError("Provider requested an unadvertised tool")
        arguments = json.loads(call.function.arguments)
        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be a JSON object")
        if not await approve(call.function.name, arguments):
            raise PermissionError("Tool call was not approved")
        result = await client.call_tool(call.function.name, arguments)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": result.model_dump_json(by_alias=True, exclude_none=True),
        })
    if message.tool_calls:
        response = await provider.chat.completions.create(model=model, messages=messages)
        message = response.choices[0].message
    if not message.content:
        raise RuntimeError("The provider returned no final answer")
    return message.content


async def run() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"],
        api_key=os.environ["OPENAI_API_KEY"],
    ) as provider, Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))


if __name__ == "__main__":
    asyncio.run(run())
