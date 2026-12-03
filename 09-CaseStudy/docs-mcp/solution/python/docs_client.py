"""Shared MCP transport, explicit discovery, and typed tool-result handling."""

import argparse
import json
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from mcp import Client, StdioServerParameters, types

PROTOCOL_VERSION = "2026-07-28"
MCP_SERVER_URL = "https://learn.microsoft.com/api/mcp"
SEARCH_TOOL = "microsoft_docs_search"


def add_connection_arguments(parser: argparse.ArgumentParser) -> None:
    """Expose the endpoint and opt-in external-server compatibility mode."""
    parser.add_argument(
        "--server",
        default="demo",
        help="MCP HTTP endpoint, or 'demo' for the offline modern stdio server (default).",
    )
    parser.add_argument(
        "--legacy-server",
        action="store_true",
        help="Explicitly use legacy interoperability for a server without modern discovery.",
    )


def render_result(result: types.CallToolResult) -> str:
    """Preserve text and structured results without assuming a vendor JSON shape."""
    if result.is_error:
        detail = "\n".join(
            item.text for item in result.content if isinstance(item, types.TextContent)
        )
        raise RuntimeError(f"Documentation search failed: {detail or 'tool reported an error'}")
    if any(not isinstance(item, types.TextContent) for item in result.content):
        raise RuntimeError("Search returned non-text content that this CLI cannot display.")
    text = [item.text for item in result.content if isinstance(item, types.TextContent)]
    if any(item.strip() for item in text):
        return "\n".join(text)
    if result.structured_content is not None:
        return json.dumps(result.structured_content, ensure_ascii=False, indent=2)
    raise RuntimeError("Search returned no documentation content.")


class DocsSearch:
    """Expose a read-only documentation search through an entered SDK client."""

    def __init__(self, client: Client) -> None:
        self.client = client

    async def verify_tool(self) -> None:
        """Find the search tool, including when a server paginates its listing."""
        cursor = None
        seen: set[str] = set()
        while True:
            listing = await self.client.list_tools(cursor=cursor)
            if any(tool.name == SEARCH_TOOL for tool in listing.tools):
                return
            cursor = listing.next_cursor
            if cursor is None:
                raise RuntimeError(f"The server does not expose {SEARCH_TOOL}.")
            if cursor in seen:
                raise RuntimeError("The server repeated a tool-list cursor.")
            seen.add(cursor)

    async def search(self, query: str) -> str:
        """Call the documentation tool and reject tool-level failures."""
        if not query.strip():
            raise ValueError("Query cannot be empty.")
        return render_result(await self.client.call_tool(SEARCH_TOOL, {"query": query.strip()}))


@asynccontextmanager
async def connect_docs(
    target: str,
    *,
    legacy_server: bool = False,
) -> AsyncIterator[DocsSearch]:
    """Connect without silently downgrading an unsupported modern server."""
    if legacy_server and target == "demo":
        raise ValueError("--legacy-server is only for an explicitly selected external endpoint.")
    endpoint = (
        StdioServerParameters(
            command=sys.executable,
            args=[str(Path(__file__).with_name("demo_server.py"))],
        )
        if target == "demo"
        else target
    )
    async with Client(
        endpoint,
        mode="legacy" if legacy_server else PROTOCOL_VERSION,
        read_timeout_seconds=30,
        cache=None,
    ) as client:
        if legacy_server:
            print(
                f"LEGACY SERVER compatibility: negotiated {client.protocol_version}; "
                f"this does not verify MCP {PROTOCOL_VERSION}.",
                file=sys.stderr,
            )
        else:
            # A date-mode Client seeds discovery locally; explicitly request the real result.
            raw = await client.session.send_discover(PROTOCOL_VERSION)
            discovery = types.DiscoverResult.model_validate(raw)
            if PROTOCOL_VERSION not in discovery.supported_versions:
                raise RuntimeError(f"The server does not support MCP {PROTOCOL_VERSION}.")
            client.session.adopt(discovery)
            if client.protocol_version != PROTOCOL_VERSION:
                raise RuntimeError("The SDK selected a different protocol version.")
            print(f"MCP {client.protocol_version}: server discovery verified.", file=sys.stderr)
        search = DocsSearch(client)
        await search.verify_tool()
        yield search
