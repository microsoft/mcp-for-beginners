# Rust server wey you build first

Dis lesson na about [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis sample dey use the official Rust SDK `rmcp` 3.12.1.

Run one local Rust server wey dey provide addition tool.

## Wetin you go learn

Start the server over stdio and check im tool.

## Wetin you need before you start

Use Rust 1.100.1 (edition 2024); check [rustup](https://rustup.rs/). Inspector
commands still need [Node.js](https://nodejs.org/).
Run the commands wey dey below from dis directory.
Read [first-server lesson](../../README.md).

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The server dey use the stdio transport and dey wait for client for stdin. Cargo fit
show build information. Press `Ctrl+C` to stop am.

## -3- Test the sample

Run the arithmetic, official SDK client, and raw protocol tests:

```bash
cargo test --locked
```

The client dey use `server/discover`, then e dey send version and capabilities with each
request wey e make `_meta`. E no need initialization handshake. The tests still check
`resultType`, list cache hints, and reject protocol version wey e no support.

### Prepare MCP Inspector 2.18.0

The commands wey dey below use the CLI wey you build from the
[official Inspector 2.18.0 source](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
If the matching npm package no dey available for your registry, build am from source.
For one separate tools directory, run:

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

For PowerShell, use the [source-build guide](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
then set `$env:INSPECTOR_CLI = $inspector`. Use `$env:INSPECTOR_CLI` instead
of `"$INSPECTOR_CLI"` wey dey below, and replace each backtick wey dey for the end `\` with one backtick.
Go back to the Rust sample directory before you run the Inspector commands.
Inspector dey filter the server environment. For one session-local Rust
installation, forward `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, and
`CARGO_TARGET_DIR` by yourself with repeated `-e KEY=VALUE` options before `--`.

Inspector go start im own copy of the server, so you no need to keep the one
wey you start for step 2 running.

To list the tools, run:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

You suppose see the `add` tool with im `a` and `b` number parameters.

To call the tool, run:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

The tool content wey e return suppose include `3` and show say no tool error happen.

Inspector dey show the tool content, no be the complete wire envelope. The raw
protocol tests dey check `resultType: "complete"`separately. The
`--protocol-era modern` option dey choose the discovery-based protocol.

## Wetin you don learn

Provide one typed calculator tool over stdio and discover am with one
self-contained MCP request.

## How to fix wahala

If Inspector no fit start the server, check say Rust and Cargo dey installed
and say `cargo build --locked` dey work for dis directory.

## Check wetin you don understand

Inspector need make the server from step 2 dey run? No. The Inspector commands wey dey shown
dey start their own server.

## Summary

Inspector dey start the server and call im addition tool over stdio.

## Wetin to do next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->