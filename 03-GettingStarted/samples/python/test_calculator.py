"""A standalone protocol smoke test; the module harness covers all roots."""

import asyncio
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult


def test_calculator_protocol():
    async def check():
        server = StdioServerParameters(
            command=sys.executable,
            args=["-u", str(Path(__file__).with_name("mcp_calculator_server.py"))],
        )
        async with Client(server, mode="2026-07-28") as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            assert "2026-07-28" in discovery.supported_versions
            for name, expected in [("add", 8), ("subtract", 2), ("multiply", 15), ("divide", 5 / 3)]:
                result = await client.call_tool(name, {"a": 5, "b": 3})
                assert not result.is_error
                assert result.structured_content == {"result": expected}
            assert (await client.call_tool("divide", {"a": 1, "b": 0})).is_error
    asyncio.run(check())
