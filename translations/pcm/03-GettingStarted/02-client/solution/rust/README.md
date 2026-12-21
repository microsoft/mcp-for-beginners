# Rust calculator client

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis sample dey use official Rust SDK `rmcp` 3.12.1.

Run client wey dey start local Rust calculator server.

## Wetin you go learn

Find out wetin server get and call im addition tool over stdio.

## Wetin you need before you start

Use Rust 1.100.1 (edition 2024). Dis client dey start di
[first Rust server](../../../01-first-server/solution/rust/README.md) wey get
`cargo run --quiet --locked`; you no need install .NET.
Use full repository clone and run commands from dis directory.
Check di [first client lesson](../../README.md).

## -1- Install di dependencies and build di project

```bash
cargo build --locked
```

## -2- Run di sample

```bash
cargo run --locked
```

You no need start di server by yourself. Di client dey list di `add` tool
and report `Result: 5`; server logs dey show for stderr too. Other discovery
details depend on di server.

Di client clearly dey choose discovery mode instead of di SDK legacy
initialization mode. Each request get im version and client capabilities;
di server dey reject versions wey e no support.

## -3- Test di sample

```bash
cargo test --locked
```

Di smoke test dey start dis client, wey dey discover di real Rust server, list
im tools, and call `add`.

## Wetin you don learn

Start child-process server and use discovery, tool listing, and tool calls
over stdio.

## How to fix problems

If di client no fit start di server, check say Rust and Cargo dey available
and say di linked first-server solution dey inside your repository clone.

## Check wetin you don understand

You dey start di server separately? No. Di client dey launch am as child
process.

## Summary

Di client dey start Rust server and call im addition tool.

## Wetin to do next

Continue with di [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->