"""List the tools in a Microsoft Foundry toolbox.

This script only lists tools. It never calls one, so no tool runs and no
approval prompt is needed.
"""

import asyncio
import os
import sys
from typing import Any, Mapping

from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client
from mcp.types import Tool

TOKEN_SCOPE = "https://ai.azure.com/.default"


class ConfigurationError(Exception):
    """Raised when the toolbox endpoint isn't configured."""


class ToolboxAccessError(Exception):
    """Raised when the endpoint rejects the token (HTTP 401 or 403)."""


def get_endpoint(environ: Mapping[str, str] = os.environ) -> str:
    """Return the toolbox MCP endpoint from TOOLBOX_ENDPOINT."""
    endpoint = environ.get("TOOLBOX_ENDPOINT", "").strip()
    if not endpoint:
        raise ConfigurationError(
            "TOOLBOX_ENDPOINT isn't set. Copy .env.example to .env and paste your "
            "toolbox's MCP endpoint URL, or set the environment variable."
        )
    return endpoint


def get_token() -> str:
    """Get a Microsoft Entra access token for Foundry. Never print it."""
    from azure.identity import DefaultAzureCredential

    with DefaultAzureCredential() as credential:
        return credential.get_token(TOKEN_SCOPE).token


def approval_setting(tool: Tool) -> str:
    """Read the toolbox's require_approval value, if the tool has one."""
    meta: dict[str, Any] = tool.meta or {}
    config = meta.get("tool_configuration") or {}
    return str(config.get("require_approval", "not set"))


async def list_toolbox_tools(endpoint: str, token: str) -> tuple[str | None, list[Tool]]:
    """Connect with a bearer token and return the negotiated version and all tools."""
    headers = {"Authorization": f"Bearer {token}"}
    rejected: list[int] = []

    async def record_rejection(response) -> None:
        if response.status_code in (401, 403):
            rejected.append(response.status_code)

    async with create_mcp_http_client(headers=headers) as http:
        http.event_hooks["response"].append(record_rejection)
        try:
            async with Client(streamable_http_client(endpoint, http_client=http), mode="auto") as client:
                tools: list[Tool] = []
                cursor = None
                while True:
                    page = await client.list_tools(cursor=cursor)
                    tools.extend(page.tools)
                    cursor = page.next_cursor
                    if not cursor:
                        break
                return client.protocol_version, tools
        except Exception as error:
            if rejected:
                raise ToolboxAccessError(
                    f"The toolbox endpoint returned HTTP {rejected[0]}. Check that you "
                    "signed in to the right tenant and that your identity can use the "
                    "Foundry project. See Troubleshooting in the lesson README."
                ) from error
            raise


async def main() -> int:
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass
    try:
        endpoint = get_endpoint()
    except ConfigurationError as error:
        print(error, file=sys.stderr)
        return 2

    try:
        version, tools = await list_toolbox_tools(endpoint, get_token())
    except ToolboxAccessError as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Negotiated protocol version: {version}")
    print(f"Found {len(tools)} tool(s):")
    for tool in tools:
        description = (tool.description or "").strip().splitlines()
        summary = description[0] if description else "(no description)"
        print(f"- {tool.name} [require_approval: {approval_setting(tool)}]: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
