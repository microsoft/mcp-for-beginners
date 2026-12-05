"""Negative fixture: omit mandatory per-request metadata on a local POST."""

import asyncio
import json
import os
import sys

from client import VERSION, http_client, require_loopback


async def run(url: str) -> None:
    require_loopback(url)
    if os.environ.get("MCP_CONFORMANCE_SCENARIO") != "request-metadata":
        raise ValueError("The negative client is only for request-metadata")
    async with http_client() as http:
        for request_id in (1, 2):
            body = {
                "jsonrpc": "2.0", "id": request_id, "method": "tools/list",
                "params": {"_meta": {
                    "io.modelcontextprotocol/clientInfo": {"name": "broken-fixture", "version": "1"},
                    "io.modelcontextprotocol/clientCapabilities": {},
                }},
            }
            response = await http.post(url, json=body, headers={
                "Mcp-Method": "tools/list", "MCP-Protocol-Version": VERSION,
                "Accept": "application/json, text/event-stream",
            })
            print(json.dumps({"intentional_missing_version": True, "status": response.status_code}), flush=True)


if __name__ == "__main__":
    asyncio.run(run(sys.argv[1]))
