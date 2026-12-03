"""Offline MCP server with curated references, not a live Microsoft Learn search."""

from mcp import types
from mcp.server import MCPServer

server = MCPServer("Offline documentation demo")

REFERENCES = {
    "azure functions": (
        "Azure Functions overview",
        "https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview",
        "Explore triggers, bindings, hosting options, and a first function.",
    ),
    "key vault": (
        "Azure Key Vault overview",
        "https://learn.microsoft.com/en-us/azure/key-vault/general/overview",
        "Explore secrets, keys, certificates, and access control.",
    ),
    "mcp": (
        "MCP versioning and compatibility",
        "https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning",
        "Study per-request metadata, discovery, and explicit legacy interoperability.",
    ),
}


@server.tool(annotations=types.ToolAnnotations(read_only_hint=True, open_world_hint=False))
def microsoft_docs_search(query: str) -> str:
    """Search the demo's small offline reference set (Azure Functions, Key Vault, MCP)."""
    matches = [
        f"## {title}\n{url}\n{description}"
        for keyword, (title, url, description) in REFERENCES.items()
        if keyword in query.lower()
    ]
    return "OFFLINE DEMO: curated references, not live search results.\n\n" + (
        "\n\n".join(matches) if matches else "No local references match this topic."
    )


if __name__ == "__main__":
    server.run()
