"""Exercise the actual stdio server with the official modern MCP client."""

import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types


async def choose_audience(context: object, params: types.ElicitRequestParams) -> types.ElicitResult:
    """This read-only demo chooses a non-sensitive preference, not action consent."""
    if not isinstance(params, types.ElicitRequestFormParams):
        raise ValueError("This demo only accepts form elicitation")
    return types.ElicitResult(action="accept", content={"audience": "beginner"})


async def main() -> None:
    """Discover, read, prompt, call tools, and complete an MRTR retry."""
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("advanced_server.py"))],
    )
    async with Client(parameters, mode="2026-07-28", elicitation_callback=choose_audience) as client:
        discovery = types.DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        if client.protocol_version != "2026-07-28":
            raise RuntimeError("The server didn't select the required protocol revision")
        print("Protocol:", client.protocol_version, discovery.result_type)
        print("Tools:", [tool.name for tool in (await client.list_tools()).tools])
        print((await client.read_resource("lesson://catalog")).contents)
        print((await client.get_prompt("review_evidence", {"claim": "Fresh data is always correct"})).messages)
        handle_result = await client.call_tool("open_context", {"document": "weather"})
        handle = handle_result.structured_content["result"]
        try:
            print((await client.call_tool("read_context", {"handle": handle})).content)
            print((await client.call_tool("prepare_brief", {"topic": "weather"})).content)
            print((await client.call_tool("stream_observations", {"count": 3})).structured_content)
        finally:
            await client.call_tool("close_context", {"handle": handle})


if __name__ == "__main__":
    asyncio.run(main())
