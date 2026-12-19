# Rust ਵਿੱਚ ਸਟੇਟਲੈੱਸ ਕੋਰ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਖੋਜ, ਪ੍ਰਤੀ-ਕਾਲ ਮੈਟਾਡੇਟਾ, ਸਪਸ਼ਟ ਹੈਂਡਲ ਅਤੇ ਰੈਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ
ਅਧਿਕਾਰਕ Rust SDK ਨਾਲ ਅਧਿਕਾਰੀਕਰਨ (`rmcp`).
[ਪਾਠ ਅਤੇ ਸਿਰਫ਼-ਲੋਕਲ ਪਛਾਣ ਬਾਰੇ ਚੇਤਾਵਨੀ](../../README.md) HTTP ਮੋਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
। ਇਸ ਪੋਰਟ ਵਿੱਚ Python ਵਾਂਗ ਉਹੀ ਟੂਲ, ਵਾਇਰ ਵਿਹਾਰ ਅਤੇ ਟੈਸਟ ਹਨ,
TypeScript ਅਤੇ C# ਹੱਲ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Rust 1.100.1 ਵਰਤੋ (ਐਡੀਸ਼ਨ 2024, `rust-version = "1.100"`)। ਕਰੇਟ ਵਿੱਚ ਇਹ ਪਿੰਨ ਕੀਤਾ ਹੋਇਆ ਹੈ
`rmcp = "=3.12.1"`; `Cargo.lock` ਕਮਿਟ ਕੀਤਾ ਹੋਇਆ ਹੈ, ਇਸ ਲਈ ਹਮੇਸ਼ਾ ਇਹ ਦਿਓ `--locked`। ਇਸ
ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
cargo build --locked
```

ਕਲਾਇੰਟ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਬਿਲਡ ਕਰੋ: ਇਹ ਨਾਲ ਵਾਲਾ `server` ਬਾਈਨਰੀ ਚਲਾਉਂਦਾ ਹੈ
ਉਸੇ `target` Python 3.13.17 ਦੇ ਨਾਲ `mcp==2.3.0` ਸਿਰਫ਼ ਇਸ ਲਈ ਲੋੜੀਂਦਾ ਹੈ
ਵਿੱਚ ਸਾਂਝੇ ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟਾਂ ਲਈ [ਤਸਦੀਕ ਕਰੋ](#verify).

## ਚਲਾਓ

```powershell
cargo run --locked --quiet --bin client
```

ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ। ਇਹ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ
`{"url":"http://127.0.0.1:8017/mcp"}`; ਦਿਓ `--port 0` ਇੱਕ ਅਸਥਾਈ ਪੋਰਟ ਲਈ।

```powershell
cargo run --locked --quiet --bin server -- --http
```

ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

ਇਹੀ ਲਾਈਨਾਂ ਆਉਣ ਦੀ ਉਮੀਦ ਕਰੋ, ਸਿਵਾਏ ਇਸਦੇ ਕਿ `Created on A; continued on B` (ਕ੍ਰਮ
ਉਲਟਾ ਹੋ ਸਕਦਾ ਹੈ)। ਸਰਵਰ ਰੋਕਣ ਲਈ Ctrl+C ਦਬਾਓ।

## ਤਸਦੀਕ ਕਰੋ

ਇਹਨਾਂ ਨੂੰ ਇਸ ਫੋਲਡਰ ਤੋਂ ਚਲਾਓ, ਇਸ ਤੋਂ ਬਾਅਦ `cargo build --locked`। macOS ਜਾਂ Linux ਉੱਤੇ,
ਵਰਤੋ `target/debug/server`.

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

ਉਮੀਦ ਕਰੋ `4 passed` (ਯੂਨਿਟ) ਅਤੇ `2 passed` (`tests/wire.rs`) Cargo ਵੱਲੋਂ, ਪੰਜ
ਪਾਸ ਹੋਏ ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ, ਇੱਕ ਪਾਸ ਹੋਇਆ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਟੈਸਟ (ਨੌਂ ਵਾਇਰ ਕਦਮ), ਅਤੇ ਦੋ
ਸੂਚੀਬੱਧ ਟੂਲ। `tools/call` ਨਤੀਜੇ ਵਿੱਚ `basket_id` ਅਤੇ
`"replica": "stdio"`.

Python ਹਾਰਨੈੱਸਾਂ ਨੂੰ ਬਣਾਈ ਬਾਈਨਰੀ ਵੱਲ ਦਿਸ਼ਾ ਦਿਓ, ਨਾ ਕਿ `cargo run`। ਹਰ ਹਾਰਨੈੱਸ
ਹਰ ਜਵਾਬ ਲਈ 15 ਸਕਿੰਟ ਉਡੀਕਦਾ ਹੈ, ਅਤੇ ਠੰਢਾ `cargo run` ਉਸ ਉਡੀਕ ਵਿੱਚ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ
।

## ਇੱਥੇ rmcp ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕੀ ਨਹੀਂ ਕਰਦਾ

ਇਸ ਨਮੂਨੇ ਵਿੱਚ ਬਿਨਾਂ ਕਿਸੇ ਵਾਧੂ ਕੋਡ ਦੇ rmcp 3.12.1 ਇਹ ਸਹੂਲਤਾਂ ਦਿੰਦਾ ਹੈ:

- `server/discover` ਅਤੇ ਹਰ ਬੇਨਤੀ ਦੀਆਂ `_meta` ਜਾਂਚਾਂ। ਅਸਮਰਥਿਤ ਸੰਸਕਰਣ
  ਵਾਪਸ ਕਰਦਾ ਹੈ `-32022`; ਗੁੰਮ ਮੈਟਾਡੇਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, ਕੈਸ਼-ਹਿੰਟ ਖੇਤਰ, ਅਤੇ `Mcp-Method`/`Mcp-Name`
  ਹੈਡਰ ਦੀ ਜਾਂਚ (`-32020`).
- ਕਲਾਇੰਟ ਦਾ ਜੀਵਨ-ਚੱਕਰ, ਹਰ ਬੇਨਤੀ ਦਾ ਮੈਟਾਡੇਟਾ, ਵਿੱਚ MRTR ਰਾਊਂਡ
  `RunningService::call_tool`, ਅਤੇ ਮਿਆਰੀ HTTP ਹੈਡਰ।
- ਲੂਪਬੈਕ `Host` ਅਤੇ `Origin` ਜਾਂਚਾਂ; ਸਿਰਫ਼ `localhost` ਅਤੇ `127.0.0.1` ਮੂਲ
  HTTP ਵਰਤਦੇ ਹੋਏ ਮਨਜ਼ੂਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

ਇਹ ਨਮੂਨਾ ਇਹ ਲਾਗੂ ਕਰਦਾ ਹੈ:

- **ਟੂਲਾਂ ਦਾ ਕ੍ਰਮ.** `ToolRouter::list_all()` ਟੂਲਾਂ ਨੂੰ ਨਾਮ ਅਨੁਸਾਰ ਛਾਂਟਦਾ ਹੈ
  (`handler/server/router/tool.rs`), ਇਸ ਲਈ `list_tools` ਨੂੰ ਹੱਥੀਂ ਲਿਖਿਆ ਗਿਆ ਹੈ ਤਾਂ ਜੋ
  `create_basket` ਤੋਂ ਪਹਿਲਾਂ `add_document`। ਇਹ ਸੈੱਟ ਕਰਦਾ ਹੈ `ttlMs: 0` ਅਤੇ
  `cacheScope: "private"`.
- **ਜਾਣਬੁੱਝ ਕੇ ਕੀਤਾ ਗਿਆ `1900-01-01` ਪੜਤਾਲ.** STDIO ਰਾਹੀਂ, ਕਲਾਇੰਟ ਇੱਕ ਬੇਨਤੀ ਲਈ ਇਸਨੂੰ ਓਵਰਰਾਈਡ ਕਰਦਾ ਹੈ
  `_meta` ਨਾਲ `PeerRequestOptions::with_meta`। HTTP ਰਾਹੀਂ, ਇਹ
  ਇੱਕ ਕੱਚੀ POST ਭੇਜਦਾ ਹੈ: SDK ਟ੍ਰਾਂਸਪੋਰਟ ਜੋੜਦਾ ਹੈ `Mcp-Method` ਸਿਰਫ਼
  2026-07-28 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਲਈ (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ਪਛਾਣ, ਰੈਪਲਿਕਾਵਾਂ ਅਤੇ ਗੇਟਵੇ.** axum ਮਿਡਲਵੇਅਰ ਇਹ ਲਾਗੂ ਕਰਦਾ ਹੈ
  ਸਿਖਲਾਈ ਟੋਕਨ ਅਤੇ ਸਿਰਫ਼ ਲੂਪਬੈਕ Origins ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ। rmcp HTTP ਬੇਨਤੀ ਨੂੰ
  `Parts` ਬੇਨਤੀ ਸੰਦਰਭ ਵਿੱਚ ਨਕਲ ਕਰਦਾ ਹੈ, ਜਿਸ ਰਾਹੀਂ ਹੈਂਡਲਰ ਕਾਲਰ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ।
  ਦੋ ਰੈਪਲਿਕਾਵਾਂ ਅਤੇ ਰਾਊਂਡ-ਰੋਬਿਨ ਗੇਟਵੇ axum ਹਨ, rmcp ਨਹੀਂ।
- **ਹੈਂਡਲ.** ਸਟੋਰ, 24-ਬਾਈਟ ਦੇ ਬੇਤਰਤੀਬ ਹੈਂਡਲ, ਪੰਜ ਮਿੰਟ ਦੀ ਮਿਆਦ, ਅਤੇ
  100-ਟੋਕਰੀ ਦੀ ਸੀਮਾ ਇੱਥੇ ਮੌਜੂਦ ਹਨ `Store`, ਇੱਕ ਰਾਹੀਂ ਸਾਂਝੇ ਕੀਤੇ ਹੋਏ `Arc`.

ਇਹ ਨਮੂਨਾ ਸਰੋਤਾਂ ਨੂੰ ਉਪਲਬਧ ਨਹੀਂ ਕਰਵਾਉਂਦਾ, ਇਸ ਲਈ ਇਹ ਜਾਂਚਦਾ ਨਹੀਂ ਕਿ `resources/read`
ਵਾਪਸ ਕਰਦਾ ਹੈ `-32602` ਗੁੰਮ ਸਰੋਤ ਲਈ। ਇਹ MRTR
`input_required` ਨਤੀਜਿਆਂ, `subscriptions/listen`, ਜਾਂ Tasks ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਵੀ ਨਹੀਂ ਅਜ਼ਮਾਉਂਦਾ। rmcp
ਇਹਨਾਂ ਸਭ ਲਈ ਕਿਸਮਾਂ ਰੱਖਦਾ ਹੈ, ਪਰ ਇਹ ਪਾਠ ਉਹਨਾਂ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦਾ।

### Windows GNU ਟੂਲਚੇਨ ਬਾਰੇ ਨੋਟ

ਅਸੀਂ ਇਸ ਨਾਲ ਤਸਦੀਕ ਕੀਤੀ `x86_64-pc-windows-gnu`, ਕਿਉਂਕਿ MSVC ਟੂਲਚੇਨ ਲਈ
Visual Studio Build Tools ਚਾਹੀਦੇ ਹਨ। GNU ਟੂਲਚੇਨ ਨਾਲ:

- ਇਸ `windows-link` ਨਿਰਭਰਤਾ ਨੂੰ ਲੋੜ ਹੈ `dlltool`, ਜਿਸ ਲਈ ਇੱਕ ਅਸੈਂਬਲਰ ਚਾਹੀਦਾ ਹੈ
  (`as.exe`) ਜੋ Rust GNU ਟੂਲਚੇਨ ਨਾਲ ਨਹੀਂ ਆਉਂਦਾ। ਟੂਲਚੇਨ ਦਾ
  `dlltool` ਚਲਦਾ ਹੈ `as` ਆਪਣੇ ਫੋਲਡਰ ਤੋਂ, ਨਾ ਕਿ `PATH`ਤੋਂ, ਇਸ ਲਈ MinGW-w64 ਦੀ ਨਕਲ ਕਰੋ
  binutils `as.exe` (ਅਤੇ ਇਸਦੇ ਨਾਲ ਵਾਲੀਆਂ DLL ਫਾਈਲਾਂ) ਵਿੱਚ।
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`ਦੁਬਾਰਾ ਚਲਾਉਣ 'ਤੇ
  ਸਿਰਫ਼ `as.exe` ਨੂੰ `PATH` ਰੱਖਣ ਨਾਲ ਇਹ ਗਲਤੀ ਆਈ `CreateProcess`.
- MinGW `dlltool` 260 ਅੱਖਰਾਂ ਤੋਂ ਲੰਮੇ ਪਾਥਾਂ ਉੱਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ। ਜੇ ਬਿਲਡ
  ਇਹ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `Can't open def file`, ਤਾਂ ਇੱਕ ਛੋਟਾ `CARGO_TARGET_DIR`ਸੈੱਟ ਕਰੋ, ਜਿਵੇਂ
  `C:\t`। ਬਾਈਨਰੀਆਂ ਫਿਰ ਉੱਥੇ ਰਹਿਣਗੀਆਂ, ਨਾ ਕਿ `target\debug`.

ਇਹ ਕਦਮ ਸਿਰਫ਼ Windows GNU ਟੂਲਚੇਨ ਉੱਤੇ ਲਾਗੂ ਹੁੰਦੇ ਹਨ। ਇਸ ਨਮੂਨੇ ਲਈ Linux, macOS ਅਤੇ MSVC
ਬਿਲਡ ਨਹੀਂ ਚਲਾਏ ਗਏ।

## ਮਾਈਗ੍ਰੇਸ਼ਨ ਵਿੱਚ ਫ਼ਰਕ

ਇਹ 2025-11-25 ਦੇ ਦੌਰ ਦੇ rmcp 2.x ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਤੋਂ ਇਸ
2026-07-28 ਨਮੂਨੇ ਤੱਕ ਦੇ ਬਦਲਾਅ ਹਨ। rmcp 3.0.0, 2026-07-28 ਸਮਰਥਨ ਵਾਲੀ ਪਹਿਲੀ ਰਿਲੀਜ਼ ਸੀ।

- **ਕਲਾਇੰਟ ਦੀ ਸ਼ੁਰੂਆਤ.** rmcp 2.x ਵਿੱਚ, `client_config.serve(transport)` ਚਲਦਾ ਹੈ
  `initialize`, ਫਿਰ `notifications/initialized`। ਇਹ ਕਲਾਇੰਟ ਕਾਲ ਕਰਦਾ ਹੈ
  `serve_with_lifecycle` ਦੇ ਨਾਲ
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ਇਹ ਭੇਜਦਾ ਹੈ `server/discover` ਅਤੇ ਸਰਵਰ ਵੱਲੋਂ ਸੂਚੀਬੱਧ ਪਹਿਲਾ ਪਸੰਦੀਦਾ ਸੰਸਕਰਣ ਚੁਣਦਾ ਹੈ
  ।
- **ਹੈਂਡਸ਼ੇਕ.** 2025-11-25 ਸੈਸ਼ਨ ਦੀ ਗੱਲਬਾਤ ਇੱਕ ਵਾਰ ਹੁੰਦੀ ਹੈ। 2026-07-28 ਵਿੱਚ ਕੋਈ
  ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੈ। ਇਹ ਸਰਵਰ ਸਿਰਫ਼ 2026-07-28 ਸੂਚੀਬੱਧ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ rmcp ਪੁਰਾਣੇ
  `initialize` ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ `-32022`.
- **ਬੇਨਤੀ ਦਾ ਮੈਟਾਡੇਟਾ.** 2025-11-25 ਵਿੱਚ, ਸੈਸ਼ਨ ਵਿੱਚ ਸੰਸਕਰਣ ਅਤੇ
  ਸਮਰੱਥਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ। ਹੁਣ ਹਰ ਬੇਨਤੀ ਨਾਲ `_meta` ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਸਮੇਤ,
  ਕਲਾਇੰਟ ਜਾਣਕਾਰੀ ਅਤੇ ਕਲਾਇੰਟ ਸਮਰੱਥਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ। ਸਰਵਰ ਅਸਮਰਥਿਤ
  ਸੰਸਕਰਣ (`-32022`) ਜਾਂ ਗੁੰਮ ਖੇਤਰਾਂ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ (`-32602`).
- **HTTP.** 2025-11-25 ਦੇ ਸਰਵਰ ਵਰਤਦੇ ਹਨ `Mcp-Session-Id`, ਇੱਕ GET ਸਟ੍ਰੀਮ, ਅਤੇ
  `with_stateful_mode`। ਇਹ ਸਰਵਰ ਕੋਈ ਸੈਸ਼ਨ ਹੈਡਰ ਨਹੀਂ ਭੇਜਦਾ। ਇਹ ਵਰਤਦਾ ਹੈ
  `with_legacy_session_mode(false)` (ਦਾ ਨਵਾਂ ਨਾਮ `with_stateful_mode`) ਅਤੇ
  `with_stateless_protocol_metadata_required(true)`.
- **ਸਰਵਰ ਦੀ ਸਥਿਤੀ.** ਹੈਂਡਲਰ ਦੀ ਸਥਿਤੀ ਪਹਿਲਾਂ ਇੱਕ ਸੈਸ਼ਨ ਤੱਕ ਰਹਿੰਦੀ ਸੀ। HTTP ਉੱਤੇ, rmcp
  ਹੁਣ ਹਰ ਬੇਨਤੀ ਲਈ ਨਵਾਂ ਹੈਂਡਲਰ ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਟੋਕਰੀ ਦਾ ਸਟੋਰ ਇਸ ਤੋਂ ਬਾਹਰ ਰਹਿੰਦਾ ਹੈ
  ।
- **ਟੂਲ ਦੇ ਨਤੀਜੇ.** `call_tool` ਪਹਿਲਾਂ ਵਾਪਸ ਕਰਦਾ ਸੀ `CallToolResult`। ਹੁਣ ਇਹ
  MRTR-ਅਨੁਕੂਲ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ `CallToolResponse`; `.into()` ਇੱਕ ਨੂੰ ਬਦਲਦਾ ਹੈ
  `CallToolResult`.
- **ਸੰਸਕਰਣ ਨੀਤੀ.** ਪਹਿਲਾਂ ਸੰਸਕਰਣ ਅਣਕਿਹਾ ਹੁੰਦਾ ਸੀ। ਹੁਣ
  `supported_protocol_versions()` ਅਤੇ `get_info().with_protocol_version(...)`
  2026-07-28 ਦੱਸਦੇ ਹਨ। ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ `Discover`, ਨਾ ਕਿ `Auto`, ਇਸ ਲਈ ਪੁਰਾਣਾ ਪੀਅਰ
  ਚੁੱਪਚਾਪ ਪੁਰਾਣੇ ਸੰਸਕਰਣ 'ਤੇ ਜਾਣ ਦੀ ਬਜਾਏ ਗਲਤੀ ਬਣਦਾ ਹੈ।

ਇਹ ਜਾਣਨ ਲਈ ਕਿ `Discover` ਅਤੇ `Auto` ਪ੍ਰੋਟੋਕੋਲ ਕਿਵੇਂ ਚੁਣਦੇ ਹਨ, ਵੇਖੋ
[Rust ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ](../../../20-migrate-legacy-peer/cards/rust.md)। ਇਹ
ਮੋਡਾਂ ਦੀ ਖੁਦ ਤੁਲਨਾ ਕਰਨ ਲਈ, ਇਹ ਉਦਾਹਰਨ ਚਲਾਓ `lifecycle` ਕਿਸੇ ਪੀਅਰ ਦੇ ਖ਼ਿਲਾਫ਼:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

ਉਮੀਦ ਕਰੋ `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`।
ਮੋਡ ਹਨ `initialize`, `discover`, `auto`, ਅਤੇ `auto-pinned`। HTTP
ਪੀਅਰ ਲਈ, ਦਿਓ `http <url>` ਕਮਾਂਡ ਦੀ ਬਜਾਏ।

ਸਰੋਤ:

- [rmcp-v3.0.0 ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ਅਤੇ [RMCP 3.0 ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 ਰਿਲੀਜ਼](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ਅਤੇ ਇਸਦਾ [ਚੇਂਜਲੌਗ](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- ਨਿਰਧਾਰਨ [ਚੇਂਜਲੌਗ](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ਜੀਵਨ-ਚੱਕਰ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ਅਤੇ [Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->