"""Exercise the first-server solution, independent of the working directory."""

import asyncio
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters
from mcp.types import DiscoverResult, TextResourceContents


async def main() -> None:
    server = Path(__file__).resolve().parents[1] / "01-first-server" / "solution" / "python" / "server.py"
    parameters = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)
        print([tool.name for tool in (await client.list_tools()).tools])
        for name, arguments in [
            ("add", {"a": 5, "b": 3}),
            ("subtract", {"a": 10, "b": 4}),
        ]:
            result = await client.call_tool(name, arguments)
            if result.is_error:
                raise RuntimeError(str(result.content))
            print(name, result.structured_content)
        print((await client.list_resource_templates()).resource_templates)
        result = await client.read_resource("greeting://World")
        for content in result.contents:
            if isinstance(content, TextResourceContents):
                print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
