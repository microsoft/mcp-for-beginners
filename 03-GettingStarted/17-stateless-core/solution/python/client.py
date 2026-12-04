"""Discover a real stdio server or call the round-robin HTTP endpoint."""

import argparse
import asyncio
from pathlib import Path
import sys

import httpx2
from mcp import Client, MCPError, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult

VERSION = "2026-07-28"


async def main(url: str | None) -> None:
    async with httpx2.AsyncClient(
        headers={"Authorization": "Bearer local-alice"}, trust_env=False,
    ) as http:
        transport = streamable_http_client(url, http_client=http) if url else StdioServerParameters(
            command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
        )
        async with Client(transport, mode=VERSION, cache=None) as client:
            # Pinned Client mode alone is not evidence: force discovery on the wire.
            discovery = DiscoverResult.model_validate(await client.session.send_discover(VERSION))
            if VERSION not in discovery.supported_versions:
                raise RuntimeError("No compatible modern version; no legacy fallback")
            client.session.adopt(discovery)
            print(f"Discovered {VERSION}: {discovery.result_type}")
            try:
                await client.session.send_discover("1900-01-01")
            except MCPError as error:
                if error.error.code != -32022:
                    raise
                print("Unsupported version rejected: -32022")
            else:
                raise AssertionError("Server accepted an unsupported version")
            # Retry a read-only probe, never blindly retry a side effect.
            await client.session.send_discover(VERSION)
            tools = await client.list_tools()
            print(f"Cache hints: ttlMs={tools.ttl_ms}, cacheScope={tools.cache_scope}")
            basket = await client.call_tool("create_basket", {})
            if basket.is_error:
                raise RuntimeError(str(basket.content))
            result = await client.call_tool("add_document", {
                "basket_id": basket.structured_content["basket_id"], "document": "guide",
            })
            if result.is_error:
                raise RuntimeError(str(result.content))
            print(f"Created on {basket.structured_content['replica']}; "
                  f"continued on {result.structured_content['replica']}")
            print("Documents: " + ", ".join(result.structured_content["documents"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url")
    asyncio.run(main(parser.parse_args().url))
