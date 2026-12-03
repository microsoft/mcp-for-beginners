"""Run an automated or interactive search demo using modern MCP discovery."""

import argparse
import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv
from mcp import Client, StdioServerParameters, types
from mcp.server.mcpserver.exceptions import ToolError


async def call_tool(client: Client, name: str, query: str) -> None:
    """Print structured results and surface tool failures to the process."""
    arguments = {"question" if name == "qna" else "query": query}
    result = await client.call_tool(name, arguments)
    if result.is_error:
        raise ToolError(str(result.content))
    print(name, result.structured_content)


async def main() -> None:
    """Launch the server subprocess; a separate server terminal isn't needed."""
    load_dotenv()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interactive", action="store_true")
    args = parser.parse_args()
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = types.DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        if client.protocol_version != "2026-07-28":
            raise RuntimeError("The server didn't select the required protocol revision")
        print("Protocol:", client.protocol_version)
        print("Tools:", [tool.name for tool in (await client.list_tools()).tools])
        print((await client.read_resource("search://readme")).contents)
        if args.interactive:
            while True:
                name = input("Tool name (general_search, news_search, product_search, qna; blank exits): ").strip()
                if not name:
                    return
                if name not in {"general_search", "news_search", "product_search", "qna"}:
                    print("Choose a listed tool")
                    continue
                await call_tool(client, name, input("Query: ").strip())
        else:
            for name in ("general_search", "news_search", "product_search", "qna"):
                await call_tool(client, name, "Model Context Protocol specification")


if __name__ == "__main__":
    asyncio.run(main())
