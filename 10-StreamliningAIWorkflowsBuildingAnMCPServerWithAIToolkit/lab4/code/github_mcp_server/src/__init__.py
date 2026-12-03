"""Run the workflow server over stdio or loopback-only Streamable HTTP."""

import argparse
import os

from mcp.server.transport_security import TransportSecuritySettings
from server import server

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transport", choices=["stdio", "http", "streamable-http"])
    args = parser.parse_args()
    if args.transport == "stdio":
        server.run(transport="stdio")
    else:
        port = int(os.environ.get("PORT", "3001"))
        server.run(
            transport="streamable-http", host="127.0.0.1", port=port,
            stateless_http=True, json_response=True,
            transport_security=TransportSecuritySettings(
                allowed_hosts=[f"127.0.0.1:{port}"],
                allowed_origins=[f"http://127.0.0.1:{port}"],
            ),
        )
