"""A public, immutable catalog with validated opaque page cursors."""

import asyncio

from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.server.stdio import stdio_server
from mcp.shared.exceptions import MCPError

PAGE_SIZE = 4
RESOURCES = tuple(
    types.Resource(
        uri=f"catalog://items/{number:03d}",
        name=f"Item {number:03d}",
        mime_type="text/plain",
    )
    for number in range(1, 13)
)
CURSOR_OFFSETS = {
    f"catalog-v1:{offset}": offset
    for offset in range(PAGE_SIZE, len(RESOURCES), PAGE_SIZE)
}
CONTENTS = {str(resource.uri): resource.name for resource in RESOURCES}


async def list_resources(
    _ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListResourcesResult:
    """Return one stable page; never silently restart an invalid cursor."""
    cursor = params.cursor if params else None
    if cursor is None:
        offset = 0
    else:
        try:
            offset = CURSOR_OFFSETS[cursor]
        except KeyError:
            raise MCPError(types.INVALID_PARAMS, "Invalid or stale catalog cursor") from None
    end = offset + PAGE_SIZE
    return types.ListResourcesResult(
        resources=list(RESOURCES[offset:end]),
        next_cursor=f"catalog-v1:{end}" if end < len(RESOURCES) else None,
    )


async def read_resource(
    _ctx: ServerRequestContext, params: types.ReadResourceRequestParams
) -> types.ReadResourceResult:
    """Read an item from the same public catalog."""
    uri = str(params.uri)
    if uri not in CONTENTS:
        raise MCPError(types.INVALID_PARAMS, "Unknown catalog resource")
    return types.ReadResourceResult(contents=[
        types.TextResourceContents(uri=params.uri, mime_type="text/plain", text=CONTENTS[uri])
    ])


async def main() -> None:
    """Serve the catalog over the official SDK stdio transport."""
    server = Server(
        "paginated-catalog",
        version="1.0.0",
        on_list_resources=list_resources,
        on_read_resource=read_resource,
    )
    async with stdio_server() as (reader, writer):
        await server.run(reader, writer, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
