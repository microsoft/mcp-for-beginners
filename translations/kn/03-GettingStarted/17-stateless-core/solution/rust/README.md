# Rust‌ನಲ್ಲಿನ ಸ್ಥಿತಿರಹಿತ ಕೋರ್

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಅನ್ವೇಷಣೆ, ಪ್ರತಿ-ಕರೆ ಮೆಟಾಡೇಟಾ, ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು ಮತ್ತು ಪ್ರತಿಕೃತಿಗಳ ನಡುವಿನ
ಅಧಿಕೃತ Rust SDK ಬಳಸಿ ಅಧಿಕಾರೀಕರಣ (`rmcp`). ಓದಿ
[ಪಾಠ ಮತ್ತು ಸ್ಥಳೀಯ-ಮಾತ್ರ ಗುರುತಿನ ಎಚ್ಚರಿಕೆ](../../README.md) HTTP ಅನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು
ಮೋಡ್. ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ Python,
TypeScript ಮತ್ತು C# ಪರಿಹಾರಗಳಲ್ಲಿರುವಂತೆಯೇ ಉಪಕರಣಗಳು, ವೈರ್ ವರ್ತನೆ ಮತ್ತು ಪರೀಕ್ಷೆಗಳಿವೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

Rust 1.100.1 ಬಳಸಿ (edition 2024, `rust-version = "1.100"`). ಕ್ರೇಟ್‌ನಲ್ಲಿ
`rmcp = "=3.12.1"`; `Cargo.lock` ಕಮಿಟ್ ಮಾಡಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಯಾವಾಗಲೂ `--locked`ಅನ್ನು ಪಾಸ್ ಮಾಡಿ. ಈ
ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
cargo build --locked
```

ಕ್ಲೈಂಟ್ ಚಲಾಯಿಸುವ ಮೊದಲು ಬಿಲ್ಡ್ ಮಾಡಿ: ಇದು ಪಕ್ಕದಲ್ಲಿರುವ `server` ಬೈನರಿಯನ್ನು
ಅದೇ `target` Python 3.13.17 ಜೊತೆಗೆ `mcp==2.3.0` ಗೆ ಮಾತ್ರ ಅಗತ್ಯವಿದೆ
ನಲ್ಲಿರುವ ಹಂಚಿಕೆಯ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳಿಗೆ [ಪರಿಶೀಲಿಸಿ](#verify).

## ಚಲಾಯಿಸಿ

```powershell
cargo run --locked --quiet --bin client
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP ಗಾಗಿ, ಈ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲೇ ಇರಿಸಿ. ಇದು ಮುದ್ರಿಸುತ್ತದೆ
`{"url":"http://127.0.0.1:8017/mcp"}`; ತಾತ್ಕಾಲಿಕ `--port 0` ಪೋರ್ಟ್‌ಗಾಗಿ ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ.

```powershell
cargo run --locked --quiet --bin server -- --http
```

ಮತ್ತೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

ಅದೇ ಸಾಲುಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ, ಆದರೆ `Created on A; continued on B` (ಕ್ರಮವು
ಬದಲಾಗಿರಬಹುದು). Ctrl+C ಒತ್ತಿ ಸರ್ವರ್ ನಿಲ್ಲಿಸಿ.

## ಪರಿಶೀಲಿಸಿ

ಇವುಗಳನ್ನು ಈ ಫೋಲ್ಡರ್‌ನಿಂದ ಚಲಾಯಿಸಿ `cargo build --locked`. macOS ಅಥವಾ Linux ನಲ್ಲಿ,
ಬಳಸಿ `target/debug/server`.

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

ನಿರೀಕ್ಷಿಸಬೇಕಾದವು `4 passed` (ಯೂನಿಟ್) ಮತ್ತು `2 passed` (`tests/wire.rs`) Cargo ನಿಂದ, ಐದು
ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಒಂದು ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ (ವೈರ್ ಹಂತಗಳು), ಮತ್ತು ಎರಡು
ಪಟ್ಟಿಯಲ್ಲಿರುವ ಉಪಕರಣಗಳು. ಫಲಿತಾಂಶದಲ್ಲಿ `tools/call` ಒಂದು `basket_id` ಮತ್ತು
`"replica": "stdio"`.

Python ಹಾರ್ನೆಸ್‌ಗಳನ್ನು ಬಿಲ್ಡ್ ಮಾಡಿದ ಬೈನರಿಗೆ ಸೂಚಿಸಿ, `cargo run`ಗೆ ಅಲ್ಲ. ಪ್ರತಿ ಹಾರ್ನೆಸ್
ಪ್ರತಿ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ 15 ಸೆಕೆಂಡು ಕಾಯುತ್ತದೆ, ಮತ್ತು ಕೋಲ್ಡ್ `cargo run` ಕಂಪೈಲ್ ಕೂಡ ಆ ಸಮಯದ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ
ಆ ಕಾಯುವಿಕೆಯಲ್ಲಿ.

## rmcp ಇಲ್ಲಿ ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ

ಈ ಮಾದರಿಯಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಕೋಡ್ ಇಲ್ಲದೆ rmcp 3.12.1 ಒದಗಿಸುವವು:

- `server/discover` ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಯ `_meta` ಪರಿಶೀಲನೆಗಳು. ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯು
  ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32022`; ಮೆಟಾಡೇಟಾ ಇಲ್ಲದಿದ್ದರೆ ಹಿಂತಿರುಗಿಸುವುದು `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, ಕ್ಯಾಶ್-ಹಿಂಟ್ ಕ್ಷೇತ್ರಗಳು, ಮತ್ತು `Mcp-Method`/`Mcp-Name`
  ಹೆಡರ್ ಪರಿಶೀಲನೆ (`-32020`).
- ಕ್ಲೈಂಟ್ ಲೈಫ್‌ಸೈಕಲ್, ಪ್ರತಿ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾ, ಇದರಲ್ಲಿನ MRTR ಸುತ್ತುಗಳು
  `RunningService::call_tool`, ಮತ್ತು ಪ್ರಮಾಣಿತ HTTP ಹೆಡರ್‌ಗಳು.
- ಲೂಪ್‌ಬ್ಯಾಕ್ `Host` ಮತ್ತು `Origin` ಪರಿಶೀಲನೆಗಳು; ಕೇವಲ `localhost` ಮತ್ತು `127.0.0.1` ಆರಿಜಿನ್‌ಗಳು
  HTTP ಬಳಸುವವುಗಳನ್ನು ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ.

ಈ ಮಾದರಿಯು ಕಾರ್ಯಗತಗೊಳಿಸುವುದು:

- **ಉಪಕರಣಗಳ ಕ್ರಮ.** `ToolRouter::list_all()` ಉಪಕರಣಗಳನ್ನು ಹೆಸರಿನ ಪ್ರಕಾರ ವಿಂಗಡಿಸುತ್ತದೆ
  (`handler/server/router/tool.rs`), ಆದ್ದರಿಂದ `list_tools` ಇದನ್ನು ಉಳಿಸಿಕೊಳ್ಳಲು ಕೈಯಾರೆ ಬರೆಯಲಾಗಿದೆ
  `create_basket` ಮೊದಲು `add_document`. ಇದು ಹೊಂದಿಸುತ್ತದೆ `ttlMs: 0` ಮತ್ತು
  `cacheScope: "private"`.
- **ಉದ್ದೇಶಿತ `1900-01-01` ಪ್ರೋಬ್.** STDIO ಮೂಲಕ, ಕ್ಲೈಂಟ್ ಒಂದು ವಿನಂತಿಗೆ
  `_meta` ಅನ್ನು ಬದಲಿಸಿ `PeerRequestOptions::with_meta`ಬಳಸುತ್ತದೆ. HTTP ಮೂಲಕ, ಅದು
  ಕಚ್ಚಾ POST ಕಳುಹಿಸುತ್ತದೆ: SDK ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಸೇರಿಸುವುದು `Mcp-Method` ಕೇವಲ
  2026-07-28 ಅಥವಾ ಅದಕ್ಕಿಂತ ನಂತರದ ಆವೃತ್ತಿಗೆ (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ಗುರುತು, ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ಗೇಟ್‌ವೇ.** axum ಮಿಡಲ್‌ವೇರ್ ಜಾರಿಗೊಳಿಸುವುದು
  ಕಲಿಕಾ ಟೋಕನ್‌ಗಳನ್ನು; ಇದು ಲೂಪ್‌ಬ್ಯಾಕ್ Origins ಮಾತ್ರ ಸ್ವೀಕರಿಸುತ್ತದೆ. rmcp HTTP ವಿನಂತಿಯನ್ನು ನಕಲಿಸುತ್ತದೆ
  `Parts` ವಿನಂತಿಯ ಕಾಂಟೆಕ್ಸ್ಟ್‌ಗೆ; ಅದರ ಮೂಲಕ ಹ್ಯಾಂಡ್ಲರ್ ಕರೆ ಮಾಡಿದವರನ್ನು ಓದುತ್ತದೆ.
  ಎರಡು ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ರೌಂಡ್-ರಾಬಿನ್ ಗೇಟ್‌ವೇ rmcp ಅಲ್ಲ, axum ಆಗಿವೆ.
- **ಹ್ಯಾಂಡಲ್‌ಗಳು.** ಸ್ಟೋರ್, 24-ಬೈಟ್ ಯಾದೃಚ್ಛಿಕ ಹ್ಯಾಂಡಲ್‌ಗಳು, ಐದು ನಿಮಿಷಗಳ ಅವಧಿ ಮುಕ್ತಾಯ, ಮತ್ತು
  100-ಬಾಸ್ಕೆಟ್ ಮಿತಿ `Store`ನಲ್ಲಿ ಇರುತ್ತವೆ; ಇದನ್ನು ಹಂಚಿಕೊಳ್ಳುವುದು `Arc`.

ಈ ಮಾದರಿಯು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಅದು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `resources/read`
ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602` ಸಂಪನ್ಮೂಲ ಇಲ್ಲದಿದ್ದಾಗ. ಇದು MRTR
`input_required` ಫಲಿತಾಂಶಗಳು, `subscriptions/listen`ಅಥವಾ Tasks ವಿಸ್ತರಣೆಯನ್ನೂ ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. rmcp
ಇವೆಲ್ಲಕ್ಕೂ ಟೈಪ್‌ಗಳನ್ನು ಹೊಂದಿದೆ, ಆದರೆ ಈ ಪಾಠವು ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.

### Windows GNU ಟೂಲ್‌ಚೇನ್ ಟಿಪ್ಪಣಿಗಳು

ನಾವು ಇದನ್ನು ಬಳಸಿ ಪರಿಶೀಲಿಸಿದ್ದೇವೆ `x86_64-pc-windows-gnu`, ಏಕೆಂದರೆ MSVC ಟೂಲ್‌ಚೇನ್‌ಗೆ
Visual Studio Build Tools ಅಗತ್ಯವಿದೆ. GNU ಟೂಲ್‌ಚೇನ್‌ನೊಂದಿಗೆ:

- ಈ `windows-link` ಅವಲಂಬನೆಗೆ `dlltool`ಅಗತ್ಯವಿದೆ; ಅದಕ್ಕೆ ಅಸೆಂಬ್ಲರ್ ಬೇಕು
  (`as.exe`) ಆದರೆ Rust GNU ಟೂಲ್‌ಚೇನ್‌ನಲ್ಲಿ ಅದು ಸೇರಿಲ್ಲ. ಟೂಲ್‌ಚೇನ್‌ನ
  `dlltool` ಚಲಿಸುವುದು `as` ಅದರದೇ ಫೋಲ್ಡರ್‌ನಿಂದ, `PATH`ನಿಂದಲ್ಲ; ಆದ್ದರಿಂದ MinGW-w64
  binutils `as.exe` (ಮತ್ತು DLL‌ಗಳನ್ನು ಅದರ ಪಕ್ಕದಲ್ಲಿ ನಕಲಿಸಿ) ಗೆ
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. ಮರುಚಾಲನೆ
  ಇಟ್ಟಿದ್ದು `as.exe` ಮಾತ್ರವನ್ನು `PATH` ಇದರೊಂದಿಗೆ ವಿಫಲವಾಯಿತು `CreateProcess`.
- MinGW `dlltool` 260 ಅಕ್ಷರಗಳಿಗಿಂತ ಉದ್ದವಾದ ಪಾತ್‌ಗಳಲ್ಲಿ ವಿಫಲವಾಗುತ್ತದೆ. ಬಿಲ್ಡ್
  ಎಂದು ವರದಿ ಮಾಡಿದರೆ `Can't open def file`, ಚಿಕ್ಕದಾದ `CARGO_TARGET_DIR`ಅನ್ನು ಹೊಂದಿಸಿ; ಉದಾಹರಣೆಗೆ
  `C:\t`. ಆಗ ಬೈನರಿಗಳು ಅಲ್ಲಿರುತ್ತವೆ, `target\debug`.

ಬದಲಾಗಿ ಈ ಹಂತಗಳು Windows GNU ಟೂಲ್‌ಚೇನ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತವೆ. Linux, macOS ಮತ್ತು MSVC
ಬಿಲ್ಡ್‌ಗಳನ್ನು ಈ ಮಾದರಿಗಾಗಿ ಚಲಾಯಿಸಿಲ್ಲ.

## ವಲಸೆಯಲ್ಲಿನ ಬದಲಾವಣೆಗಳು

ಇವು 2025-11-25 ಕಾಲದ rmcp 2.x ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್‌ನಿಂದ ಈ
2026-07-28 ಮಾದರಿಗೆ ಆಗಿರುವ ಬದಲಾವಣೆಗಳು. 2026-07-28 ಬೆಂಬಲ ಹೊಂದಿದ ಮೊದಲ ಬಿಡುಗಡೆಯೇ rmcp 3.0.0.

- **ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭ.** rmcp 2.x ನಲ್ಲಿ, `client_config.serve(transport)` ಚಲಾಯಿಸುತ್ತದೆ
  `initialize`, ನಂತರ `notifications/initialized`. ಈ ಕ್ಲೈಂಟ್ ಕರೆಯುವುದು
  `serve_with_lifecycle` ಇದರೊಂದಿಗೆ
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ಇದು ಕಳುಹಿಸುವುದು `server/discover` ಮತ್ತು ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡುವ ಮೊದಲ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದು.
  ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.
- **ಹ್ಯಾಂಡ್‌ಶೇಕ್.** 2025-11-25 ಸೆಷನ್‌ನಲ್ಲಿ ಮಾತುಕತೆ ಒಮ್ಮೆ ನಡೆಯುತ್ತದೆ. 2026-07-28 ನಲ್ಲಿ
  ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ. ಈ ಸರ್ವರ್ 2026-07-28 ಅನ್ನು ಮಾತ್ರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ rmcp ಹಳೆಯ
  `initialize` ಆವೃತ್ತಿಯನ್ನು `-32022`.
- **ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ.** 2025-11-25 ನಲ್ಲಿ, ಸೆಷನ್ ಆವೃತ್ತಿ ಮತ್ತು
  ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊತ್ತಿರುತ್ತದೆ. ಈಗ ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯೂ ಹೊರುವುದು `_meta` ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯೊಂದಿಗೆ,
  ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳು. ಸರ್ವರ್ ಬೆಂಬಲಿಸದ
  ಆವೃತ್ತಿಯನ್ನು (`-32022`) ಅಥವಾ ಕಾಣೆಯಾದ ಕ್ಷೇತ್ರಗಳನ್ನು (`-32602`).
- **HTTP.** 2025-11-25 ಸರ್ವರ್‌ಗಳು ಬಳಸುವುದು `Mcp-Session-Id`, GET ಸ್ಟ್ರೀಮ್, ಮತ್ತು
  `with_stateful_mode`. ಈ ಸರ್ವರ್ ಸೆಷನ್ ಹೆಡರ್ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಇದು ಬಳಸುವುದು
  `with_legacy_session_mode(false)` (ಇದರ ಹೆಸರನ್ನು ಬದಲಾಯಿಸಲಾಗಿದೆ `with_stateful_mode`) ಮತ್ತು
  `with_stateless_protocol_metadata_required(true)`.
- **ಸರ್ವರ್ ಸ್ಥಿತಿ.** ಹ್ಯಾಂಡ್ಲರ್ ಸ್ಥಿತಿ ಹಿಂದೆ ಒಂದು ಸೆಷನ್‌ವರೆಗೆ ಇರುತ್ತಿತ್ತು. HTTP ಮೂಲಕ, rmcp
  ಈಗ ಪ್ರತಿ ವಿನಂತಿಗೂ ಹೊಸ ಹ್ಯಾಂಡ್ಲರ್ ರಚಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಬಾಸ್ಕೆಟ್ ಸ್ಟೋರ್ ಅದರ ಹೊರಗೆ ಇರುತ್ತದೆ
  .
- **ಉಪಕರಣ ಫಲಿತಾಂಶಗಳು.** `call_tool` ಹಿಂದೆ ಹಿಂತಿರುಗಿಸುತ್ತಿದ್ದದ್ದು `CallToolResult`. ಈಗ ಅದು ಹಿಂತಿರುಗಿಸುವುದು
  MRTR-ಅರಿವುಳ್ಳ `CallToolResponse`; `.into()` ಒಂದನ್ನು ಪರಿವರ್ತಿಸುತ್ತದೆ
  `CallToolResult`.
- **ಆವೃತ್ತಿ ನೀತಿ.** ಆವೃತ್ತಿ ಹಿಂದೆ ಪರೋಕ್ಷವಾಗಿತ್ತು. ಈಗ
  `supported_protocol_versions()` ಮತ್ತು `get_info().with_protocol_version(...)`
  2026-07-28 ಎಂದು ಸೂಚಿಸುತ್ತವೆ. ಕ್ಲೈಂಟ್ ಬಳಸುವುದು `Discover`, `Auto`ಬದಲಾಗಿ; ಆದ್ದರಿಂದ ಹಳೆಯ ಪೀರ್
  ಮೌನವಾಗಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದಲ್ಲ, ದೋಷವಾಗುತ್ತದೆ.

ಹೇಗೆ `Discover` ಮತ್ತು `Auto` ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆಮಾಡುತ್ತವೆ ಎಂಬುದಕ್ಕಾಗಿ, ನೋಡಿ
[Rust ವಲಸೆ ಕಾರ್ಡ್](../../../20-migrate-legacy-peer/cards/rust.md). ಇದನ್ನು
ವಿಧಾನಗಳನ್ನು ನೀವೇ ಹೋಲಿಸಲು, ಚಲಾಯಿಸಿ `lifecycle` ಪೀರ್ ವಿರುದ್ಧದ ಉದಾಹರಣೆ:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

ನಿರೀಕ್ಷಿಸಬೇಕಾದವು `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
ಮೋಡ್‌ಗಳು `initialize`, `discover`, `auto`ಮತ್ತು `auto-pinned`HTTP
ಪೀರ್‌ಗಾಗಿ, ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ `http <url>` ಕಮಾಂಡ್ ಬದಲಿಗೆ.

ಮೂಲಗಳು:

- [rmcp-v3.0.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ಮತ್ತು [RMCP 3.0 ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ಮತ್ತು ಅದರ [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- ನಿರ್ದಿಷ್ಟತೆ [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ಲೈಫ್‌ಸೈಕಲ್](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ಮತ್ತು [Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->