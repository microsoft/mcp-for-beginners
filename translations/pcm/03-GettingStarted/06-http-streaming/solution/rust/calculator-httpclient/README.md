# Rust Streamable HTTP client

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run Rust client against another local calculator server.

## Wetin you go learn

Find and call MCP tool through Streamable HTTP.

## Wetin you need before you start

Use the official Rust SDK `rmcp` 3.12.1 and complete repository clone wey get
the server wey dey beside am.
Use Rust 1.100.1 (edition 2024).
Go through di [Streamable HTTP lesson](../../../README.md).

## -1- Run Streamable HTTP server

From dis client directory, open terminal and run:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Leave the server terminal open. Open another terminal for dis client directory
for the next steps.

## -2- Install the dependencies and build the project

```bash
cargo build --locked
```

## -3- Run the example

```bash
cargo run --locked
```

The client go list the `add` tool and report `Result: 5`. Other discovery
details depend on the server.

The default endpoint na `http://127.0.0.1:8000/mcp`. To choose another local
server, pass im URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

The client choose discovery mode directly. The SDK send protocol
version and client capabilities for every request `_meta`, plus the standard
`Mcp-Method` and `Mcp-Name` headers. E no use initialization handshake or session ID
.

## -4- Test the example

```bash
cargo test --locked
```

The test run dis client against loopback fixture and check the actual
request metadata and headers, discovery, listing, and addition.

## Wetin you don learn

Find and call tools through stateless Streamable HTTP.

## How to fix wahala

If the client no fit connect, check say the server wey dey beside am dey run for the
URL wey you give the client, and say another process no dey use the port.

## Check wetin you sabi

The HTTP client dey start the server? No. Start the server for another
terminal before you run the client.

## Summary

The client dey find and call calculator server through HTTP.

## Wetin to do next

Continue with [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->