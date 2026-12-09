# Rust Streamable HTTP client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a Rust client against a separate local calculator server.

## What you'll learn

Discover and call an MCP tool over Streamable HTTP.

## Prerequisites

Use the official Rust SDK `rmcp` 3.12.1 and a full repository clone containing
the sibling server.
Use Rust 1.100.1 (edition 2024).
Review the [Streamable HTTP lesson](../../../README.md).

## -1- Run the Streamable HTTP server

From this client directory, open a terminal and run:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Keep the server terminal open. Open another terminal in this client directory
for the next steps.

## -2- Install the dependencies and build the project

```bash
cargo build --locked
```

## -3- Run the sample

```bash
cargo run --locked
```

The client lists the `add` tool and reports `Result: 5`. Other discovery
details depend on the server.

The default endpoint is `http://127.0.0.1:8000/mcp`. To choose another local
server, pass its URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

The client explicitly selects discovery mode. The SDK sends the protocol
version and client capabilities in every request's `_meta`, plus the standard
`Mcp-Method` and `Mcp-Name` headers. No initialization handshake or session ID
is used.

## -4- Test the sample

```bash
cargo test --locked
```

The test runs this client against a loopback fixture and checks the actual
request metadata and headers, discovery, listing, and addition.

## What you learned

Discover and call tools over stateless Streamable HTTP.

## Troubleshooting

If the client can't connect, check that the sibling server is running on the
URL supplied to the client and that the port isn't occupied by another process.

## Check your understanding

Does the HTTP client start the server? No. Start the server in a separate
terminal before running the client.

## Summary

The client discovers and calls a calculator server over HTTP.

## What's next

Continue with [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->