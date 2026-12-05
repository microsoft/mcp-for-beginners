"""A shared task board that pushes change events over subscriptions/listen."""

import asyncio
import json
from dataclasses import dataclass, field

from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.server.stdio import stdio_server
from mcp.server.subscriptions import InMemorySubscriptionBus, ListenHandler, ResourceUpdated
from mcp.shared.exceptions import MCPError

BOARD_URI = "board://tasks"
BOARD_TTL_MS = 60_000
TOOLS = [
    types.Tool(
        name="add_task",
        description=(
            "Add a task to the shared board and notify subscribers. Send the same "
            "operation_key when you retry, so a retried call can't add the task twice."
        ),
        input_schema={
            "type": "object",
            "properties": {
                "title": {"type": "string", "minLength": 1},
                "operation_key": {"type": "string", "minLength": 8, "maxLength": 128},
            },
            "required": ["title"],
            "additionalProperties": False,
        },
    ),
    types.Tool(
        name="import_tasks",
        description="Add up to 10 tasks, reporting progress to the caller after each one.",
        input_schema={
            "type": "object",
            "properties": {
                "titles": {
                    "type": "array",
                    "items": {"type": "string", "minLength": 1},
                    "minItems": 1,
                    "maxItems": 10,
                },
            },
            "required": ["titles"],
            "additionalProperties": False,
        },
    ),
    types.Tool(
        name="drain_subscriptions",
        description="Simulate a deployment: gracefully close every open subscription stream.",
        input_schema={"type": "object", "properties": {}, "additionalProperties": False},
    ),
]


@dataclass
class Board:
    """The board's tasks, how many reads reached the server, and applied operations."""

    tasks: list[str] = field(default_factory=list)
    reads: int = 0
    # Maps an operation key to the outcome of the write it already applied.
    applied: dict[str, str] = field(default_factory=dict)


def build_server(board: Board) -> Server:
    """Create the board server with an explicit bus and listen handler."""
    bus = InMemorySubscriptionBus()
    listeners = ListenHandler(bus)

    async def list_tools(
        _ctx: ServerRequestContext, _params: types.PaginatedRequestParams | None
    ) -> types.ListToolsResult:
        return types.ListToolsResult(tools=TOOLS)

    async def call_tool(
        ctx: ServerRequestContext, params: types.CallToolRequestParams
    ) -> types.CallToolResult:
        arguments = params.arguments or {}
        if params.name == "add_task":
            title = arguments.get("title")
            if not isinstance(title, str) or not title.strip():
                return types.CallToolResult(
                    content=[types.TextContent(type="text", text="title must be a non-empty string")],
                    is_error=True,
                )
            key = arguments.get("operation_key")
            if key is not None and (not isinstance(key, str) or not 8 <= len(key) <= 128):
                return types.CallToolResult(
                    content=[types.TextContent(
                        type="text", text="operation_key must be 8-128 characters",
                    )],
                    is_error=True,
                )
            if key in board.applied:
                # A retry of a write that already happened: report it, don't repeat it.
                message = f"Already applied: {board.applied[key]}"
                return types.CallToolResult(content=[types.TextContent(type="text", text=message)])
            board.tasks.append(title.strip())
            message = f"Added task {len(board.tasks)}: {title.strip()}"
            if key is not None:
                board.applied[key] = message
            # Every open stream whose filter includes the board receives this event.
            await bus.publish(ResourceUpdated(uri=BOARD_URI))
        elif params.name == "import_tasks":
            titles = arguments.get("titles")
            if (
                not isinstance(titles, list)
                or not 1 <= len(titles) <= 10
                or not all(isinstance(t, str) and t.strip() for t in titles)
            ):
                return types.CallToolResult(
                    content=[types.TextContent(
                        type="text", text="titles must be 1-10 non-empty strings",
                    )],
                    is_error=True,
                )
            for done, title in enumerate(titles, start=1):
                board.tasks.append(title.strip())
                # Progress belongs to this call, so it travels with this request only.
                await ctx.session.report_progress(done, len(titles), f"Imported {title.strip()}")
            # One change event for the whole batch goes to matching listen streams.
            await bus.publish(ResourceUpdated(uri=BOARD_URI))
            message = f"Imported {len(titles)} tasks"
        elif params.name == "drain_subscriptions":
            # Each stream drains its buffered events, then sends its final result.
            listeners.close()
            message = "Asked every open subscription stream to close gracefully"
        else:
            raise MCPError(types.INVALID_PARAMS, f"Unknown tool: {params.name}")
        return types.CallToolResult(content=[types.TextContent(type="text", text=message)])

    async def list_resources(
        _ctx: ServerRequestContext, _params: types.PaginatedRequestParams | None
    ) -> types.ListResourcesResult:
        return types.ListResourcesResult(resources=[
            types.Resource(uri=BOARD_URI, name="Team task board", mime_type="application/json"),
        ])

    async def read_resource(
        _ctx: ServerRequestContext, params: types.ReadResourceRequestParams
    ) -> types.ReadResourceResult:
        if str(params.uri) != BOARD_URI:
            raise MCPError(types.INVALID_PARAMS, "Unknown resource")
        board.reads += 1
        snapshot = {"revision": len(board.tasks), "tasks": board.tasks}
        return types.ReadResourceResult(
            contents=[types.TextResourceContents(
                uri=params.uri, mime_type="application/json", text=json.dumps(snapshot),
            )],
            # Delivered events evict early; after a lost stream, clients must refresh.
            ttl_ms=BOARD_TTL_MS,
            cache_scope="private",
        )

    return Server(
        "task-board",
        version="1.0.0",
        on_list_tools=list_tools,
        on_call_tool=call_tool,
        on_list_resources=list_resources,
        on_read_resource=read_resource,
        on_subscriptions_listen=listeners,
    )


async def main() -> None:
    """Serve the board over the official SDK stdio transport."""
    server = build_server(Board())
    async with stdio_server() as (reader, writer):
        await server.run(reader, writer, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
