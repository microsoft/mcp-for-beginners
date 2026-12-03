"""Launch the configured stdio server with current-protocol discovery."""

import asyncio
import os
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types


async def main() -> None:
    """Discover first, then execute a bounded report with explicit arguments."""
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
        env={
            name: os.environ[name]
            for name in (
                "DATABASE_URL", "ALLOWED_STORES", "AZURE_OPENAI_ENDPOINT",
                "AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "EMBEDDING_DIMENSIONS",
                "AZURE_CLIENT_ID", "AZURE_TENANT_ID", "AZURE_CLIENT_SECRET",
            )
            if name in os.environ
        },
    )
    async with Client(parameters, mode="2026-07-28") as client:
        raw = await client.session.send_discover("2026-07-28")
        discovery = types.DiscoverResult.model_validate(raw)
        client.session.adopt(discovery)
        if client.session.protocol_version != "2026-07-28":
            raise RuntimeError("Server did not select MCP 2026-07-28")
        print(discovery.model_dump_json(by_alias=True))
        result = await client.call_tool(
            "sales_summary",
            {"store_id": "seattle", "start": "2026-01-01", "end": "2027-01-01"},
        )
        if result.is_error:
            raise RuntimeError(result.content)
        print(result.model_dump_json(by_alias=True))


if __name__ == "__main__":
    asyncio.run(main())
