"""Show which reads the client serves from its response cache."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"


async def text(client: Client, uri: str, **options: str) -> str:
    """Read one resource and return its text."""
    result = await client.read_resource(uri, **options)
    return result.contents[0].text


async def main() -> None:
    """Read each resource more than once and report what the server sent."""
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
        page = await client.list_resources()
        item = "catalog://items/001"
        print(json.dumps({
            "supported_versions": discovery.supported_versions,
            "catalog": {"ttl_ms": page.ttl_ms, "cache_scope": page.cache_scope},
            "item_reads": [await text(client, item), await text(client, item)],
            "live_reads": [
                await text(client, "status://live"),
                await text(client, "status://live"),
            ],
            "profile_reads": [
                await text(client, "account://profile"),
                await text(client, "account://profile"),
                await text(client, "account://profile", cache_mode="refresh"),
                await text(client, "account://profile"),
            ],
        }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
