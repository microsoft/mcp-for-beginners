"""The migrated server: the same weather tool on the MCP Python SDK 2.3.0.

`MCPServer.run()` on stdio serves both eras. It answers `server/discover` and
per-request `_meta` for 2026-07-28, and it still accepts an `initialize`
handshake from an older client. That lets you capture the "before" and
"after" wire traces from one process.
"""

from mcp.server import MCPServer
from pydantic import BaseModel

server = MCPServer("modern-weather", version="2.0.0")


class Forecast(BaseModel):
    city: str
    temperature_c: float
    conditions: str


@server.tool()
def get_forecast(city: str) -> Forecast:
    """Return a canned forecast for a city."""
    return Forecast(city=city, temperature_c=21.5, conditions="sunny")


if __name__ == "__main__":
    server.run()
