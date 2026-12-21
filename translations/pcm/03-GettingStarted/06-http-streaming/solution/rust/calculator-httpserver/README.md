# Rust Streamable HTTP server

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local Rust calculator server for Streamable HTTP.

## Wetin you go learn

Serve and test addition tool for HTTP.

## Wetin you need before you start

Use official Rust SDK `rmcp` 3.12.1 and Node.js for Inspector.
Use Rust 1.100.1 (edition 2024).
Run di commands wey dey below from dis directory.
Review di [Streamable HTTP lesson](../../../README.md).

## -1- Install di dependencies and build di project

```bash
cargo build --locked
```

## -2- Run di sample

```bash
cargo run --locked
```

Di server dey listen for `http://127.0.0.1:8000` and e dey serve MCP through Streamable HTTP
for `/mcp`. Prepare di Inspector 2.18.0 CLI wey you build from source as dem describe for di
[first server instructions](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
then test am for modern protocol mode:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Di tool call dey return text `6` wey get `isError: false`. For PowerShell, use
`$env:INSPECTOR_CLI` instead of `"$INSPECTOR_CLI"` and change each trailing
`\` to backtick.

Na local learning sample wey no get authentication; e no be production deployment.
E bind only to loopback and e check di `Host` header. E dey reject browser requests wey get
`Origin` header; e allow command-line clients wey no get `Origin` .

Each request carry im own protocol context inside `_meta` and di standard
`Mcp-Method` header (`Mcp-Name` for tool calls). Di server dey use stateless
responses, no initialization handshake, session IDs, or GET event stream.

## -3- Test di sample

```bash
cargo test --locked
```

Tests dey bind one unused loopback port and test discovery, listing, and addition
with official Rust client and raw HTTP requests. Dem check result types,
list cache hints, unsupported versions, rejected browser origins and hosts,
and say no session ID or GET endpoint dey.

## Wetin you don learn

Serve calculator tool through stateless Streamable HTTP, with context for each request.

## How to fix problems

If Inspector no fit connect, check say di server dey run for port 8000 and
say no oda process dey use di port.

## Check wetin you don understand

Na di loopback server production deployment? No. E no authenticate
people wey dey call am, and dem intend am for local learning.

## Summary

Di server dey expose local addition tool for HTTP wey no get authentication.

## Wetin to do next

Continue with [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->