# Running this sample

This sample targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) with the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024).

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The server listens on `http://127.0.0.1:8000` and serves MCP over Streamable HTTP at `/mcp`. You can test it with the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector --cli http://localhost:8000/mcp --method tools/call --tool-name add --tool-arg a=2 --tool-arg b=4
```

This is a local, unauthenticated learning sample, not a production deployment.
It binds only to loopback and checks the `Host` header. Browser requests with an
`Origin` header are rejected; command-line clients without `Origin` are allowed.

Each request carries its own protocol context in `_meta` and the standard
`Mcp-Method` header (`Mcp-Name` for tool calls). The server uses stateless
responses, not an initialization handshake, session IDs, or a GET event stream.

## -3- Test the sample

```bash
cargo test --locked
```

Tests bind an unused loopback port and exercise discovery, listing, and addition
with the official Rust client and raw HTTP requests. They check result types,
list cache hints, unsupported versions, rejected browser origins and hosts,
and the absence of a session ID and GET endpoint.

## What you learned

Serve a calculator tool over stateless Streamable HTTP with per-request context.
