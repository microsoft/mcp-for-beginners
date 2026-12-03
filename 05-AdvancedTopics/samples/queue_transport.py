"""Adapt bounded in-process queues to the official MCP stream interface."""

import asyncio
from contextlib import asynccontextmanager

import anyio
from mcp import ClientSession, types
from mcp.server.lowlevel import Server
from mcp.shared.exceptions import MCPError
from mcp.shared.memory import create_client_server_memory_streams
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class EchoArguments(BaseModel):
    """Bounded payload for the transport lesson."""

    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=1000)


def create_server() -> Server:
    """Use public low-level callbacks without inventing a broker SDK."""
    async def list_tools(context, params) -> types.ListToolsResult:
        return types.ListToolsResult(
            tools=[types.Tool(name="echo", description="Echo bounded text", input_schema=EchoArguments.model_json_schema())],
            ttl_ms=0,
            cache_scope="public",
        )

    async def call_tool(context, params: types.CallToolRequestParams) -> types.CallToolResult:
        if params.name != "echo":
            raise MCPError(code=-32602, message="Unknown tool")
        try:
            arguments = EchoArguments.model_validate(params.arguments or {})
        except ValidationError:
            raise MCPError(code=-32602, message="Invalid echo arguments") from None
        return types.CallToolResult(content=[types.TextContent(text=arguments.text)])

    return Server(
        "Queue transport",
        version="1.0.0",
        on_list_tools=list_tools,
        on_call_tool=call_tool,
        get_tool_input_schema=lambda name: EchoArguments.model_json_schema() if name == "echo" else None,
    )


@asynccontextmanager
async def queue_connection(server: Server):
    """A one-message SDK queue per direction provides backpressure and deterministic cleanup."""
    async with create_client_server_memory_streams() as (client_streams, server_streams):
        async with anyio.create_task_group() as tasks:
            tasks.start_soon(
                server.run, server_streams[0], server_streams[1], server.create_initialization_options()
            )
            try:
                yield client_streams
            finally:
                tasks.cancel_scope.cancel()


async def main() -> None:
    """Discover and call through a stream adapter instead of stdio or HTTP."""
    async with queue_connection(create_server()) as streams:
        async with ClientSession(*streams) as client:
            discovery = await client.discover()
            if "2026-07-28" not in discovery.supported_versions:
                raise RuntimeError("The target protocol is unavailable")
            print((await client.list_tools()).tools)
            print((await client.call_tool("echo", {"text": "Bounded queue transport"})).content)


if __name__ == "__main__":
    asyncio.run(main())
