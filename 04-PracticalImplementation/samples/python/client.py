"""Exercise every feature of the local demonstration server using current MCP."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"


async def main() -> None:
    """Discover the actual server, then call its tools, resources, and prompt."""
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))]
    )
    async with Client(parameters, mode=SPEC, raise_exceptions=True) as client:
        discovery = types.DiscoverResult.model_validate(
            await client.session.send_discover(SPEC)
        )
        if SPEC not in discovery.supported_versions:
            raise RuntimeError(f"The server does not offer {SPEC}")
        client.session.adopt(discovery)
        tools = await client.list_tools()
        completion = await client.call_tool(
            "completion", arguments={"model": "demo-model", "prompt": "Hello"}
        )
        addition = await client.call_tool("add", arguments={"a": 5, "b": 7})
        models = await client.read_resource("models://")
        greeting = await client.read_resource("greeting://MCP%20Explorer")
        prompt = await client.get_prompt(
            "review_code", arguments={"code": "print('Hello')"}
        )
        print(json.dumps({
            "supported_versions": discovery.supported_versions,
            "tools": [tool.name for tool in tools.tools],
            "completion": completion.content[0].text,
            "sum": addition.content[0].text,
            "models": json.loads(models.contents[0].text),
            "greeting": greeting.contents[0].text,
            "prompt": prompt.messages[0].content.text,
        }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
