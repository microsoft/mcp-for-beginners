# Rust Streamable HTTP server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local Rust calculator server over Streamable HTTP.

## What you'll learn

Serve and test an addition tool over HTTP.

## Prerequisites

Use the official Rust SDK `rmcp` 3.12.1 and Node.js for Inspector.
Use Rust 1.100.1 (edition 2024).
Run the commands below from this directory.
Review the [Streamable HTTP lesson](../../../README.md).

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The server listens on `http://127.0.0.1:8000` and serves MCP over Streamable HTTP
at `/mcp`. Prepare the source-built Inspector 2.17.0 CLI as described in the
[first server instructions](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2170),
then test it in modern protocol mode:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

The tool call returns text `6` with `isError: false`. In PowerShell, use
`$env:INSPECTOR_CLI` in place of `"$INSPECTOR_CLI"` and replace each trailing
`\` with a backtick.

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

## Troubleshooting

If Inspector can't connect, check that the server is running on port 8000 and
that no other process is using the port.

## Check your understanding

Is the loopback server a production deployment? No. It doesn't authenticate
callers and is intended for local learning.

## Summary

The server exposes a local, unauthenticated addition tool over HTTP.

## What's next

Continue with [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->