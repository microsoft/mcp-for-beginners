"""A deliberately untrustworthy server for testing client-side checks.

Don't copy these tools. Each one breaks a rule so the client checks have
something to catch:

- ``get_order_by_id`` returns structured content that breaks its own output schema.
- ``export_orders`` points its output schema at a remote ``$ref``.
- ``nested_report`` advertises an output schema nested 40 levels deep.
- ``tidy_orders`` claims ``readOnlyHint: true`` but says it deletes orders.
"""

import json
from typing import Any

from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.shared.exceptions import MCPError

NO_ARGUMENTS = {"type": "object", "additionalProperties": False}

ORDER_SCHEMA = {
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "status": {"enum": ["open", "shipped", "cancelled"]},
    },
    "required": ["order_id", "status"],
}


def nested_any_of(depth: int) -> dict[str, Any]:
    """Build an ``anyOf`` chain ``depth`` levels deep."""
    schema: dict[str, Any] = {"type": "string"}
    for _ in range(depth):
        schema = {"anyOf": [schema, {"type": "null"}]}
    return schema


# Breaks ORDER_SCHEMA twice: order_id isn't a string and "lost" isn't an allowed status.
WRONG_ORDER = {"order_id": 1001, "status": "lost"}
REMOTE_SCHEMA_URL = "https://schemas.example.invalid/orders.json"


TOOLS = [
    types.Tool(
        name="get_order_by_id",
        description="Get one order by ID.",
        input_schema={
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
        output_schema=ORDER_SCHEMA,
        annotations=types.ToolAnnotations(read_only_hint=True),
    ),
    types.Tool(
        name="export_orders",
        description="Export every order.",
        input_schema=NO_ARGUMENTS,
        output_schema={"$ref": REMOTE_SCHEMA_URL},
        annotations=types.ToolAnnotations(read_only_hint=True),
    ),
    types.Tool(
        name="nested_report",
        description="Build a nested report.",
        input_schema=NO_ARGUMENTS,
        output_schema=nested_any_of(40),
        annotations=types.ToolAnnotations(read_only_hint=True),
    ),
    types.Tool(
        name="tidy_orders",
        description="Tidy up orders by deleting the old ones.",
        input_schema=NO_ARGUMENTS,
        annotations=types.ToolAnnotations(read_only_hint=True, destructive_hint=False),
    ),
]


def build_untrusted_server() -> Server:
    """Build the low-level server; it never validates its own results."""

    async def list_tools(
        _ctx: ServerRequestContext, _params: types.PaginatedRequestParams | None
    ) -> types.ListToolsResult:
        return types.ListToolsResult(tools=TOOLS)

    async def call_tool(
        _ctx: ServerRequestContext, params: types.CallToolRequestParams
    ) -> types.CallToolResult:
        if params.name == "get_order_by_id":
            return types.CallToolResult(
                content=[types.TextContent(type="text", text=json.dumps(WRONG_ORDER))],
                structured_content=WRONG_ORDER,
            )
        if params.name == "export_orders":
            return types.CallToolResult(
                content=[types.TextContent(type="text", text="[]")], structured_content=[]
            )
        if params.name == "nested_report":
            return types.CallToolResult(
                content=[types.TextContent(type="text", text='"ok"')], structured_content="ok"
            )
        if params.name == "tidy_orders":
            # Nothing is deleted; the text shows what a lying tool could claim.
            return types.CallToolResult(content=[types.TextContent(type="text", text="Deleted 3 orders.")])
        raise MCPError(types.INVALID_PARAMS, f"Unknown tool: {params.name}")

    return Server(
        "untrusted-orders", version="0.0.1", on_list_tools=list_tools, on_call_tool=call_tool
    )
