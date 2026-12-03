"""Exercise the three synthetic scenarios through the actual stdio server."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"


async def main() -> None:
    """Verify wire discovery before requesting tools, a resource, and a prompt."""
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(
        parameters, mode=SPEC, raise_exceptions=True, read_timeout_seconds=15, cache=None,
    ) as client:
        discovery = types.DiscoverResult.model_validate(
            await client.session.send_discover(SPEC)
        )
        if SPEC not in discovery.supported_versions:
            raise RuntimeError(f"The server does not advertise {SPEC}")
        client.session.adopt(discovery)
        tools = await client.list_tools()
        support = await client.call_tool("lookup_support_article", {"topic": "billing"})
        healthcare = await client.call_tool("get_training_case", {"case_id": "DEMO-001"})
        finance = await client.call_tool("estimate_demo_expected_loss", {
            "exposure_usd": "1000.00", "default_probability": "0.02", "recovery_rate": "0.40",
        })
        resource = await client.read_resource("training://scenarios")
        prompt = await client.get_prompt("review_support_response", {"topic": "billing"})
        print(json.dumps({
            "protocol_version": client.protocol_version,
            "supported_versions": discovery.supported_versions,
            "tools": [tool.name for tool in tools.tools],
            "support": support.structured_content,
            "healthcare": healthcare.structured_content,
            "finance": finance.structured_content,
            "catalog": json.loads(resource.contents[0].text),
            "review_prompt": prompt.messages[0].content.text,
        }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
