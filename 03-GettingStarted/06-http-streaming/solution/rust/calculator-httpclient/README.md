# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) with the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024).

## -1- Run the Streamable HTTP server

Open a terminal from the root of this project and run the following commands:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Keep this terminal open as it will run the HTTP server that the client will connect to. Open a new terminal for the next steps.

## -2- Install the dependencies and build the project

```bash
cargo build --locked
```

## -3- Run the sample

```bash
cargo run --locked
```

You should see output similar to:

```text
🔗 Connected to server:
   Name: rmcp
   Version: 3.12.1
   Protocol: ProtocolVersion("2026-07-28")
   Instructions: A simple calculator tool
   Capabilities:
   • Tools support enabled
📋 Available tools: 1
   • add - Adds a and b

🧮 Calculating 3 + 2...
✅ Result: 5
```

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

## Check your understanding

Does the HTTP client start the server? No. Start the server in a separate
terminal before running the client.

## What's next

Continue with [MCP Inspector](../../../../13-mcp-inspector/README.md).
