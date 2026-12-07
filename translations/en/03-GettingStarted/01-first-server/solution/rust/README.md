# Rust first server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample uses the official Rust SDK `rmcp` 3.12.1.

Run a local Rust server that exposes an addition tool.

## What you'll learn

Start the server over stdio and inspect its tool.

## Prerequisites

Use Rust 1.100.1 (edition 2024); see [rustup](https://rustup.rs/). Inspector
commands also require [Node.js](https://nodejs.org/).
Run the commands below from this directory.
Review the [first-server lesson](../../README.md).

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The server uses the stdio transport and waits for a client on stdin. Cargo may
print build information. Press `Ctrl+C` to stop it.

## -3- Test the sample

Run the arithmetic, official SDK client, and raw protocol tests:

```bash
cargo test --locked
```

The client uses `server/discover`, then sends version and capabilities in each
request's `_meta`. No initialization handshake is needed. The tests also check
`resultType`, list cache hints, and rejection of an unsupported protocol version.

### Prepare MCP Inspector 2.17.0

The commands below use the CLI built from the
[official Inspector 2.17.0 source](https://github.com/modelcontextprotocol/inspector/tree/2.17.0).
If the matching npm package isn't available in your registry, build from source.
In a separate tools directory, run:

```bash
git clone --branch 2.17.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
npm ci --ignore-scripts
npm --prefix clients/cli ci
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

In PowerShell, set the path with
`$env:INSPECTOR_CLI = (Resolve-Path .\clients\cli\build\index.js).Path` instead
of `export`, use `$env:INSPECTOR_CLI` in place of `"$INSPECTOR_CLI"` below,
and replace each trailing `\` with a backtick.
Return to the Rust sample directory before running the Inspector commands.
Inspector filters the server's environment. For a session-local Rust
installation, forward `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, and
`CARGO_TARGET_DIR` explicitly with repeated `-e KEY=VALUE` options before `--`.

Inspector starts its own copy of the server, so you don't need to keep the one
from step 2 running.

To list the tools run:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

You should see the `add` tool with its `a` and `b` number parameters.

To invoke the tool run:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

The returned tool content should include `3` and indicate no tool error.

Inspector displays the tool content, not the complete wire envelope. The raw
protocol tests separately verify `resultType: "complete"`. The
`--protocol-era modern` option selects the discovery-based protocol.

## What you learned

Expose a typed calculator tool over stdio and discover it with a
self-contained MCP request.

## Troubleshooting

If Inspector can't start the server, check that Rust and Cargo are installed
and that `cargo build --locked` succeeds in this directory.

## Check your understanding

Does Inspector need the server from step 2 to keep running? No. The shown
Inspector commands start their own server.

## Summary

Inspector starts the server and calls its addition tool over stdio.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->