# Core wey no dey keep state for Rust

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, metadata for each call, handles wey dem specify clear, and across replicas
authorization wit di official Rust SDK (`rmcp`). Read di
[lesson and warning say identity na local only](../../README.md) before you run HTTP
mode. Dis port get di same tools, wire behavior, and tests like di Python,
TypeScript, and C# solutions.

## Wetin you need before setup

Use Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Di crate pin
`rmcp = "=3.12.1"`; `Cargo.lock` don commit am, so always pass `--locked`. For
dis directory:

```powershell
cargo build --locked
```

Build am before you run di client: e go start di sibling `server` binary from
di same `target` folder. Python 3.13.17 wit `mcp==2.3.0` na only for
di shared protocol tests for [Verify](#verify).

## Run

```powershell
cargo run --locked --quiet --bin client
```

Wetin you suppose see:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

For HTTP, make dis server dey run. E go print
`{"url":"http://127.0.0.1:8017/mcp"}`; pass `--port 0` for ephemeral port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

For another terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Expect di same lines, but `Created on A; continued on B` (di order fit
turn around). Stop di server wit Ctrl+C.

## Verify

Run dese from dis folder after `cargo build --locked`. For macOS or Linux,
use `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Expect `4 passed` (unit) and `2 passed` (`tests/wire.rs`) from Cargo, five
protocol tests wey pass, one transcript test wey pass (nine wire steps), and two
tools wey dem list. Di `tools/call` result get one `basket_id` and
`"replica": "stdio"`.

Point di Python harnesses to di binary wey you build, no be `cargo run`. Each harness
waits 15 seconds for each reply, and cold `cargo run` compile dey count against
dat wait.

## Wetin rmcp dey do and no dey do for here

rmcp 3.12.1 dey provide dese, without extra code for dis sample:

- `server/discover` and checks for each request `_meta` . Unsupported version
  go return `-32022`; metadata wey no dey there go return `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cache-hint fields, and `Mcp-Method`/`Mcp-Name`
  header validation (`-32020`).
- Di client lifecycle, metadata for each request, MRTR rounds for
  `RunningService::call_tool`, and di standard HTTP headers.
- Loopback `Host` and `Origin` checks; na only `localhost` and `127.0.0.1` origins
  wey dey use HTTP dem accept.

Dis sample dey implement:

- **Order of tools.** `ToolRouter::list_all()` dey arrange tools by name
  (`handler/server/router/tool.rs`), so dem `list_tools` write am by hand to make sure
  `create_basket` come before `add_document`. E set `ttlMs: 0` and
  `cacheScope: "private"`.
- **Di probe wey dem do on purpose `1900-01-01` probe.** For STDIO, di client dey override
  `_meta` for one request wit `PeerRequestOptions::with_meta`. For HTTP, e
  send raw POST: di SDK transport add `Mcp-Method` only for
  2026-07-28 or later (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identity, replicas, and di gateway.** Di axum middleware dey enforce di
  teaching tokens and e accept only loopback Origins. rmcp dey copy di HTTP request
  `Parts` go inside di request context, na so di handler fit read who call am.
  Di two replicas and di round-robin gateway na axum, no be rmcp.
- **Handles.** Di store, random handles wey get 24 bytes, expiry after five minutes, and
  limit of 100 baskets dey inside `Store`, wey dem share through an `Arc`.

Dis sample no dey expose resources, so e no dey check say `resources/read`
dey return `-32602` for resource wey no dey. E no dey test MRTR
`input_required` results, `subscriptions/listen`, or di Tasks extension. rmcp
get types for all of dem, but dis lesson no dey verify dem.

### Notes about Windows GNU toolchain

We validate am wit `x86_64-pc-windows-gnu`, because di MSVC toolchain need
Visual Studio Build Tools. Wit di GNU toolchain:

- Di `windows-link` dependency need `dlltool`, wey need assembler
  (`as.exe`) wey di Rust GNU toolchain no come wit. Di toolchain
  `dlltool` dey run `as` from im own folder, no be from `PATH`, so copy MinGW-w64
  binutils `as.exe` (and di DLLs put beside am) inside
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. If you run am again
  and put `as.exe` only on `PATH` e fail wit `CreateProcess`.
- MinGW `dlltool` dey fail for paths wey pass 260 characters. If di build
  report `Can't open def file`, set short `CARGO_TARGET_DIR`, like
  `C:\t`. Di binaries go dey there instead of `target\debug`.

Dese steps na only for Windows GNU toolchain. Dem no run builds for Linux, macOS, or MSVC
for dis sample.

## Wetin change for di migration

Dese na di changes from rmcp 2.x server and client wey date around 2025-11-25 go dis
2026-07-28 sample. rmcp 3.0.0 na di first release wey support 2026-07-28.

- **How client start.** For rmcp 2.x, `client_config.serve(transport)` dey run
  `initialize`, then `notifications/initialized`. Dis client dey call
  `serve_with_lifecycle` wit
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  E send `server/discover` and choose di first preferred version wey di
  server list.
- **Handshake.** Dem dey negotiate 2025-11-25 session once. 2026-07-28 no get
  handshake. Dis server list only 2026-07-28, so rmcp reject legacy
  `initialize` wit `-32022`.
- **Metadata for requests.** For 2025-11-25, di session carry di version and
  capabilities. Now every request carry `_meta` wit di protocol version,
  client info, and client capabilities. Di server dey reject version wey e no support
  version (`-32022`) or fields wey no dey (`-32602`).
- **HTTP.** 2025-11-25 servers dey use `Mcp-Session-Id`, GET stream, and
  `with_stateful_mode`. Dis server no dey send session header. E dey use
  `with_legacy_session_mode(false)` (wey dem rename from `with_stateful_mode`) and
  `with_stateless_protocol_metadata_required(true)`.
- **Server state.** Handler state use to last for one session. For HTTP, rmcp
  now dey build fresh handler for each request, so di basket store dey outside
  am.
- **Tool results.** `call_tool` use to return `CallToolResult`. Now e
  return di MRTR-aware `CallToolResponse`; `.into()` turns one
  `CallToolResult`.
- **Version policy.** Before, dem dey imply di version. Now
  `supported_protocol_versions()` and `get_info().with_protocol_version(...)`
  dey state 2026-07-28. Di client dey use `Discover`, no be `Auto`, so legacy peer
  na error, e no go silently downgrade.

For how `Discover` and `Auto` dey choose protocol, see di
[Rust migration card](../../../20-migrate-legacy-peer/cards/rust.md). To
compare di modes yourself, run di `lifecycle` example against one peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Expect `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Di
modes na `initialize`, `discover`, `auto`, and `auto-pinned`. For HTTP
peer, pass `http <url>` instead of command.

Sources:

- [rmcp-v3.0.0 release notes](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  and di [RMCP 3.0 migration guide](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  and im [changelog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Di specification [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  and [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->