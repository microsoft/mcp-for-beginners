"""Call a tool registered through the low-level server API."""

import asyncio
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult


async def run() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)
        print([tool.name for tool in (await client.list_tools()).tools])
        result = await client.call_tool("add", {"a": 5, "b": 3})
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.content)


if __name__ == "__main__":
    asyncio.run(run())
