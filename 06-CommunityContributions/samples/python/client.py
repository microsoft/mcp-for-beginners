"""Discover and exercise the local CSV server over modern MCP stdio."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"
CSV_DATA = 'name,city\nAda,London\nGrace,"New York"\n'


async def discover(client: Client) -> types.DiscoverResult:
    """Request real discovery instead of relying on pinned-mode cached data."""
    result = types.DiscoverResult.model_validate(
        await client.session.send_discover(SPEC)
    )
    if SPEC not in result.supported_versions:
        raise RuntimeError(f"The server does not offer MCP {SPEC}")
    client.session.adopt(result)
    return result


async def main() -> None:
    """Run all three operations and print their structured results."""
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("csv_server.py"))],
    )
    async with Client(
        parameters, mode=SPEC, raise_exceptions=True, read_timeout_seconds=10
    ) as client:
        discovery = await discover(client)
        tools = await client.list_tools()
        results = {}
        for operation in ("summary", "filter", "convert"):
            arguments = {"csv_data": CSV_DATA, "operation": operation}
            if operation == "filter":
                arguments.update(filter_column="city", filter_value="York")
            result = await client.call_tool("csv_processor", arguments)
            if result.is_error:
                raise RuntimeError(f"{operation} failed: {result.content}")
            results[operation] = result.structured_content
        print(json.dumps({
            "protocol": SPEC,
            "supported_versions": discovery.supported_versions,
            "tools": [tool.name for tool in tools.tools],
            "results": results,
        }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
