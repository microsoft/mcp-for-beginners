"""Public fixture server for local transport experiments, not a secured deployment."""

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("Local HTTP transport", version="1.0.0")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers without accessing protected resources."""
    return a + b


def create_app():
    """Build a loopback-only app with Host and Origin validation enabled."""
    return mcp.streamable_http_app(
        stateless_http=True,
        json_response=True,
        host="127.0.0.1",
        transport_security=TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=["127.0.0.1:*", "localhost:*"],
            allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
        ),
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(create_app(), host="127.0.0.1", port=8000)
