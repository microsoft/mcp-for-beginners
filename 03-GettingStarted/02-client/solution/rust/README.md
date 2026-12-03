# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample uses the official Rust SDK `rmcp` 3.12.1.

Run a client that starts a local Rust calculator server.

## What you'll learn

Discover the server and call its addition tool over stdio.

## Prerequisites

Use Rust 1.100.1 (edition 2024). This client starts the
[first Rust server](../../../01-first-server/solution/rust/README.md) with
`cargo run --quiet --locked`; no .NET installation is needed.
Use a full repository clone and run commands from this directory.

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

You don't need to start the server yourself. You should see output similar to the following (the server's log messages on stderr are printed as well):

```text
🔗 Connected to server:
   Name: rmcp
   Version: 3.12.1
   Protocol: ProtocolVersion("2026-07-28")
   Capabilities:
   • Tools support enabled
📋 Available tools: 1
   • add - Adds a and b

🧮 Calculating 3 + 2...
✅ Result: 5
```

The client explicitly selects discovery mode rather than the SDK's legacy
initialization mode. Each request carries its version and client capabilities;
the server rejects unsupported versions.

## -3- Test the sample

```bash
cargo test --locked
```

The smoke test starts this client, which discovers the real Rust server, lists
its tools, and calls `add`.

## What you learned

Start a child-process server and use discovery, tool listing, and tool calls over stdio.

## Troubleshooting

If the client can't start the server, check that Rust and Cargo are available
and that the linked first-server solution exists in your repository clone.

## Check your understanding

Do you start the server separately? No. The client launches it as a child
process.

## Summary

The client starts a Rust server and calls its addition tool.

## What's next

Continue with the [LLM client lesson](../../../03-llm-client/README.md).
