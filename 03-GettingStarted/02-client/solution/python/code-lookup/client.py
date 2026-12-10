"""Discover and call the local code-lookup server over stdio."""

import asyncio
import os
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult

VERSION = "2026-07-28"


async def run() -> None:
    root = Path(os.environ["LOOKUP_REPO"]).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("LOOKUP_REPO must name an existing directory")
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
        env={"LOOKUP_REPO": str(root)},
    )
    async with Client(server, mode=VERSION) as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover(VERSION))
        if VERSION not in discovery.supported_versions:
            raise RuntimeError(f"The server does not support MCP {VERSION}")
        client.session.adopt(discovery)
        print("Tools:", [tool.name for tool in (await client.list_tools()).tools])
        result = await client.call_tool("find_symbol", {"symbol": "parse_config"})
        if result.is_error:
            raise RuntimeError(str(result.content))
        if result.structured_content is None:
            raise RuntimeError("The server did not return a structured lookup result")
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(run())
