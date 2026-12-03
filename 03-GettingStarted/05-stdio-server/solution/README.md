# MCP stdio Server Solutions

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

These solutions use stdio for client-launched local processes. Use modern
Streamable HTTP for a separately hosted server; legacy HTTP+SSE is deprecated.

Here are the solutions for building stdio servers in each runtime:

- [TypeScript](./typescript/) - Complete stdio server implementation
- [Python](./python/) - Python stdio server with asyncio
- [.NET](./dotnet/) - .NET stdio server with dependency injection

Each solution demonstrates:

- Setting up stdio transport
- Defining server tools
- Proper JSON-RPC message handling
- Integration with MCP clients like Claude

The solutions use explicit modern protocol selection. Stdio avoids a local
HTTP listener but doesn't replace safe tool implementation or authorization.

## What's next

Continue with [Streamable HTTP](../../06-http-streaming/README.md).
