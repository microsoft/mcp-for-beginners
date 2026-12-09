# Stateless core in Rust

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, per-call metadata, explicit handles, and cross-replica
authorization with the official Rust SDK (`rmcp`). Read the
[lesson and local-only identity warning](../../README.md) before running HTTP
mode. This port has the same tools, wire behavior, and tests as the Python,
TypeScript, and C# solutions.

## Prerequisites and setup

Use Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). The crate pins
`rmcp = "=3.12.1"`; `Cargo.lock` is committed, so always pass `--locked`. In
this directory:

```powershell
cargo build --locked
```

Build before you run the client: it starts the sibling `server` binary from
the same `target` folder. Python 3.13.17 with `mcp==2.3.0` is needed only for
the shared protocol tests in [Verify](#verify).

## Run

```powershell
cargo run --locked --quiet --bin client
```

Expected output:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

For HTTP, keep this server running. It prints
`{"url":"http://127.0.0.1:8017/mcp"}`; pass `--port 0` for an ephemeral port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

In another terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Expect the same lines, except `Created on A; continued on B` (the order can be
reversed). Stop the server with Ctrl+C.

## Verify

Run these from this folder after `cargo build --locked`. On macOS or Linux,
use `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Expect `4 passed` (unit) and `2 passed` (`tests/wire.rs`) from Cargo, five
passing protocol tests, one passing transcript test (nine wire steps), and two
listed tools. The `tools/call` result contains a `basket_id` and
`"replica": "stdio"`.

Point the Python harnesses at the built binary, not `cargo run`. Each harness
waits 15 seconds per reply, and a cold `cargo run` compile counts against
that wait.

## What rmcp does and doesn't do here

rmcp 3.12.1 provides, with no extra code in this sample:

- `server/discover` and per-request `_meta` checks. An unsupported version
  returns `-32022`; missing metadata returns `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cache-hint fields, and `Mcp-Method`/`Mcp-Name`
  header validation (`-32020`).
- The client lifecycle, per-request metadata, MRTR rounds in
  `RunningService::call_tool`, and the standard HTTP headers.
- Loopback `Host` and `Origin` checks; only `localhost` and `127.0.0.1` origins
  using HTTP are accepted.

This sample implements:

- **Tool order.** `ToolRouter::list_all()` sorts tools by name
  (`handler/server/router/tool.rs`), so `list_tools` is written by hand to keep
  `create_basket` before `add_document`. It sets `ttlMs: 0` and
  `cacheScope: "private"`.
- **The deliberate `1900-01-01` probe.** Over STDIO, the client overrides
  `_meta` for one request with `PeerRequestOptions::with_meta`. Over HTTP, it
  sends a raw POST: the SDK transport adds `Mcp-Method` only for
  2026-07-28 or later (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identity, replicas, and the gateway.** The axum middleware enforces the
  teaching tokens and accepts only loopback Origins. rmcp copies the HTTP request
  `Parts` into the request context, which is how the handler reads the caller.
  The two replicas and the round-robin gateway are axum, not rmcp.
- **Handles.** The store, 24-byte random handles, five-minute expiry, and
  100-basket limit live in `Store`, shared through an `Arc`.

This sample doesn't expose resources, so it doesn't check that `resources/read`
returns `-32602` for a missing resource. It also doesn't exercise MRTR
`input_required` results, `subscriptions/listen`, or the Tasks extension. rmcp
has types for all of them, but this lesson doesn't verify them.

### Windows GNU toolchain notes

We validated with `x86_64-pc-windows-gnu`, because the MSVC toolchain needs
Visual Studio Build Tools. With the GNU toolchain:

- The `windows-link` dependency needs `dlltool`, which needs an assembler
  (`as.exe`) that the Rust GNU toolchain doesn't ship. The toolchain's
  `dlltool` runs `as` from its own folder, not from `PATH`, so copy a MinGW-w64
  binutils `as.exe` (and the DLLs beside it) into
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. A rerun
  that put `as.exe` only on `PATH` failed with `CreateProcess`.
- MinGW `dlltool` fails on paths longer than 260 characters. If the build
  reports `Can't open def file`, set a short `CARGO_TARGET_DIR`, such as
  `C:\t`. The binaries then live there instead of `target\debug`.

These steps apply only to the Windows GNU toolchain. Linux, macOS, and MSVC
builds weren't run for this sample.

## Migration delta

These are the changes from a 2025-11-25-era rmcp 2.x server and client to this
2026-07-28 sample. rmcp 3.0.0 was the first release with 2026-07-28 support.

- **Client start.** In rmcp 2.x, `client_config.serve(transport)` runs
  `initialize`, then `notifications/initialized`. This client calls
  `serve_with_lifecycle` with
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  It sends `server/discover` and selects the first preferred version that the
  server lists.
- **Handshake.** A 2025-11-25 session is negotiated once. 2026-07-28 has no
  handshake. This server lists only 2026-07-28, so rmcp rejects a legacy
  `initialize` with `-32022`.
- **Request metadata.** In 2025-11-25, the session carries the version and
  capabilities. Now every request carries `_meta` with the protocol version,
  client info, and client capabilities. The server rejects an unsupported
  version (`-32022`) or missing fields (`-32602`).
- **HTTP.** 2025-11-25 servers use `Mcp-Session-Id`, a GET stream, and
  `with_stateful_mode`. This server sends no session header. It uses
  `with_legacy_session_mode(false)` (renamed from `with_stateful_mode`) and
  `with_stateless_protocol_metadata_required(true)`.
- **Server state.** Handler state used to last for a session. Over HTTP, rmcp
  now builds a fresh handler per request, so the basket store lives outside
  it.
- **Tool results.** `call_tool` used to return `CallToolResult`. It now
  returns the MRTR-aware `CallToolResponse`; `.into()` converts a
  `CallToolResult`.
- **Version policy.** The version used to be implicit. Now
  `supported_protocol_versions()` and `get_info().with_protocol_version(...)`
  state 2026-07-28. The client uses `Discover`, not `Auto`, so a legacy peer
  is an error, not a silent downgrade.

For how `Discover` and `Auto` choose a protocol, see the
[Rust migration card](../../../20-migrate-legacy-peer/cards/rust.md). To
compare the modes yourself, run the `lifecycle` example against a peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Expect `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. The
modes are `initialize`, `discover`, `auto`, and `auto-pinned`. For an HTTP
peer, pass `http <url>` instead of a command.

Sources:

- [rmcp-v3.0.0 release notes](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  and the [RMCP 3.0 migration guide](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  and its [changelog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- The specification [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  and [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->