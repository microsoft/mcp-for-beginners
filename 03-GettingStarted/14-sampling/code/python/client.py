"""Use the client's provider to answer the blog server's MRTR input requests."""

import asyncio
from pathlib import Path

from dotenv import load_dotenv
from mcp import Client
from mcp.types import DiscoverResult

from provider import handle_sampling


async def main() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    async with Client(
        "http://127.0.0.1:8000/mcp", mode="2026-07-28",
        sampling_callback=handle_sampling,
    ) as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "create_blog", {"title": "Python", "content": "Python was named after Monty Python."},
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)
        print((await client.call_tool("get_blogs", {})).structured_content)


if __name__ == "__main__":
    asyncio.run(main())
