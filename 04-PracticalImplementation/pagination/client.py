"""Walk every page without interpreting the server's cursor."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"


async def main() -> None:
    """Discover, page through, and read the complete catalog."""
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
        items = []
        cursor = None
        seen_cursors: set[str] = set()
        while True:
            page = await client.list_resources(cursor=cursor)
            for resource in page.resources:
                content = await client.read_resource(str(resource.uri))
                items.append(content.contents[0].text)
            cursor = page.next_cursor
            if cursor is None:
                break
            if cursor in seen_cursors:
                raise RuntimeError("The server repeated a pagination cursor")
            seen_cursors.add(cursor)
        print(json.dumps({"supported_versions": discovery.supported_versions, "items": items}))


if __name__ == "__main__":
    asyncio.run(main())
