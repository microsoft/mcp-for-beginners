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

### Prepare MCP Inspector 2.18.0

The commands below use the CLI built from the
[official Inspector 2.18.0 source](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
If the matching npm package isn't available in your registry, build from source.
In a separate tools directory, run:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

In PowerShell, use the [source-build guide](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
then set `$env:INSPECTOR_CLI = $inspector`. Use `$env:INSPECTOR_CLI` in place
of `"$INSPECTOR_CLI"` below, and replace each trailing `\` with a backtick.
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
