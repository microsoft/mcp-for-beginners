"""Answer MRTR input requests with the client's chosen model provider."""

import asyncio
from pathlib import Path
import sys

from dotenv import load_dotenv
from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "code" / "python"))
from provider import handle_sampling


async def run() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(
        parameters, mode="2026-07-28", sampling_callback=handle_sampling,
    ) as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "create_product", {"product_name": "paprika", "keywords": "red, vegetable"},
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)
        print((await client.call_tool("get_products", {})).structured_content)


if __name__ == "__main__":
    asyncio.run(run())
