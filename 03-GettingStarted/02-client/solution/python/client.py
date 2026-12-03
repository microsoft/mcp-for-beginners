"""Discover and use a local MCP 2026-07-28 server."""

import asyncio
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult, TextResourceContents


async def run() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        if "2026-07-28" not in discovery.supported_versions:
            raise RuntimeError("The server does not support MCP 2026-07-28")
        print("Tools:", [tool.name for tool in (await client.list_tools()).tools])
        print("Resources:", (await client.list_resources()).resources)
        print("Templates:", (await client.list_resource_templates()).resource_templates)
        resource = await client.read_resource("greeting://World")
        for content in resource.contents:
            if isinstance(content, TextResourceContents):
                print(content.text)
        result = await client.call_tool("add", {"a": 1, "b": 7})
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(run())
