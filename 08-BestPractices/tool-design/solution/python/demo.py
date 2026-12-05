"""Print a JSON report of what a careful client sees from both servers."""

import asyncio
import json
import logging
from typing import Any

from mcp import Client

from client_checks import needs_confirmation, review_tool, schema_errors
from server import DEMO_CALLER, build_server
from untrusted_server import WRONG_ORDER, build_untrusted_server

SPEC = "2026-07-28"


def output_root(schema: dict[str, Any] | None) -> str | None:
    return None if schema is None else schema.get("type", "unspecified")


async def order_desk_report() -> dict[str, Any]:
    async with Client(build_server(DEMO_CALLER), mode=SPEC) as client:
        tools = (await client.list_tools()).tools
        order = await client.call_tool("get_order_by_id", {"order_id": "ORD-1001"})
        orders = await client.call_tool(
            "search_orders_by_customer", {"customer": {"email": "ada@example.com"}, "status": "open"}
        )
        count = await client.call_tool("count_open_orders", {"customer": {"customer_id": "CUS-001"}})
        refused = await client.call_tool("get_order_by_id", {"order_id": "ORD-2001"})
        return {
            "tools": [
                {
                    "name": tool.name,
                    "outputRoot": output_root(tool.output_schema),
                    "readOnlyHint": tool.annotations.read_only_hint if tool.annotations else None,
                    "problems": review_tool(tool),
                }
                for tool in tools
            ],
            "object": order.structured_content,
            "array": orders.structured_content,
            "scalar": count.structured_content,
            "readOnlyButRefused": {"isError": refused.is_error, "text": refused.content[0].text},
        }


async def untrusted_report() -> dict[str, Any]:
    async with Client(build_untrusted_server(), mode=SPEC) as client:
        tools = (await client.list_tools()).tools
        report: dict[str, Any] = {
            "tools": [
                {
                    "name": tool.name,
                    "problems": review_tool(tool),
                    "needsConfirmation": needs_confirmation(tool, trusted_server=False),
                }
                for tool in tools
            ]
        }
        try:
            await client.call_tool("get_order_by_id", {"order_id": "ORD-1001"})
        except RuntimeError as exc:
            report["sdkRejected"] = str(exc).splitlines()[0]
        report["guardErrors"] = schema_errors(tools[0].output_schema, WRONG_ORDER)
        return report


async def main() -> None:
    logging.getLogger("mcp").setLevel(logging.WARNING)
    async with asyncio.timeout(20):
        report = {"orderDesk": await order_desk_report(), "untrusted": await untrusted_report()}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
