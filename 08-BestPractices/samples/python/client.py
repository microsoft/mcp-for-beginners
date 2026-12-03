"""Discover the real server and compose two bounded read-only lookups."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

from server import SearchResult

SPEC = "2026-07-28"


async def reading_list(client: Client) -> dict[str, SearchResult]:
    """Fail the workflow if either required category cannot be read."""
    async def lookup(category: str) -> SearchResult:
        result = await client.call_tool(
            "search_documents", arguments={"category": category, "limit": 5}
        )
        if result.is_error:
            raise RuntimeError(f"Document lookup failed for {category}")
        return SearchResult.model_validate(result.structured_content)

    async with asyncio.timeout(10):
        async with asyncio.TaskGroup() as group:
            guides = group.create_task(lookup("guide"))
            references = group.create_task(lookup("reference"))
    return {"guide": guides.result(), "reference": references.result()}


async def main() -> None:
    """Use actual discovery, rather than pin mode's synthetic discovery cache."""
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))]
    )
    async with asyncio.timeout(20):
        async with Client(parameters, mode=SPEC) as client:
            discovery = types.DiscoverResult.model_validate(
                await client.session.send_discover(SPEC)
            )
            if SPEC not in discovery.supported_versions:
                raise RuntimeError(f"The server does not offer {SPEC}")
            client.session.adopt(discovery)
            result = await reading_list(client)
            print(json.dumps({
                category: page.model_dump() for category, page in result.items()
            }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
