# Rust‌ನಲ್ಲಿನ ಸ್ಥಿತಿರಹಿತ ಕೋರ್

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಸೇವೆಗಳ ಅನ್ವೇಷಣೆ, ಪ್ರತಿ-ಕರೆ ಮೆಟಾಡೇಟಾ, ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು ಮತ್ತು ಪ್ರತಿಕೃತಿ-ಅಡ್ಡ
ಅಧಿಕೃತ Rust SDK ಬಳಸಿ ದೃಢೀಕರಣ (`rmcp`). ಚಲಾಯಿಸುವ ಮೊದಲು
[ಪಾಠ ಮತ್ತು ಸ್ಥಳೀಯ-ಮಾತ್ರ ಗುರುತಿನ ಎಚ್ಚರಿಕೆಯನ್ನು](../../README.md) HTTP
ಮೋಡ್ ಓದಿ. ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ Python,
TypeScript ಮತ್ತು C# ಪರಿಹಾರಗಳಂತೆಯೇ ಅದೇ ಉಪಕರಣಗಳು, ವೈರ್ ವರ್ತನೆ ಮತ್ತು ಪರೀಕ್ಷೆಗಳಿವೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

Rust 1.100.1 ಬಳಸಿ (edition 2024, `rust-version = "1.100"`). ಕ್ರೇಟ್‌ನಲ್ಲಿ ಇದನ್ನು ಪಿನ್ ಮಾಡಲಾಗಿದೆ
`rmcp = "=3.12.1"`; `Cargo.lock` ಕಮಿಟ್ ಮಾಡಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಯಾವಾಗಲೂ ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ `--locked`.
ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
cargo build --locked
```

ಕ್ಲೈಂಟ್ ಚಲಾಯಿಸುವ ಮೊದಲು ಬಿಲ್ಡ್ ಮಾಡಿ: ಅದು ಪಕ್ಕದ `server` ಬೈನರಿಯನ್ನು
ಅದೇ `target` ಫೋಲ್ಡರ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸುತ್ತದೆ. Python 3.13.17 ಮತ್ತು `mcp==2.3.0` ಇವು
ನಲ್ಲಿನ ಹಂಚಿಕೆಯ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳಿಗೆ ಮಾತ್ರ ಅಗತ್ಯವಿದೆ [ಪರಿಶೀಲಿಸಿ](#verify).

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

HTTP ಗಾಗಿ, ಈ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲಿರಿಸಿ. ಅದು ಇದನ್ನು ಮುದ್ರಿಸುತ್ತದೆ
`{"url":"http://127.0.0.1:8017/mcp"}`; ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ `--port 0` ತಾತ್ಕಾಲಿಕ ಪೋರ್ಟ್‌ಗಾಗಿ.

```powershell
cargo run --locked --quiet --bin server -- --http
```

ಇನ್ನೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

ಇದೇ ಸಾಲುಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ; ಆದರೆ `Created on A; continued on B` (ಕ್ರಮವು
ತಿರುಗಿರಬಹುದು). Ctrl+C ಬಳಸಿ ಸರ್ವರ್ ನಿಲ್ಲಿಸಿ.

## ಪರಿಶೀಲಿಸಿ

ಈ ಫೋಲ್ಡರ್‌ನಿಂದ ಇವುಗಳನ್ನು ಚಲಾಯಿಸಿ `cargo build --locked`ನಂತರ. macOS ಅಥವಾ Linux ನಲ್ಲಿ,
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

ನಿರೀಕ್ಷಿಸಿ `4 passed` (ಘಟಕ) ಮತ್ತು `2 passed` (`tests/wire.rs`) Cargo ನಿಂದ, ಐದು
ಯಶಸ್ವಿಯಾದ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು, ಒಂದು ಯಶಸ್ವಿಯಾದ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ (ಒಂಬತ್ತು ವೈರ್ ಹಂತಗಳು), ಮತ್ತು ಎರಡು
ಪಟ್ಟಿ ಮಾಡಲಾದ ಉಪಕರಣಗಳು. ಫಲಿತಾಂಶದಲ್ಲಿ `tools/call` ಒಂದು `basket_id` ಮತ್ತು
`"replica": "stdio"`.

Python ಹಾರ್ನೆಸ್‌ಗಳನ್ನು ಬಿಲ್ಡ್ ಮಾಡಿದ ಬೈನರಿಗೆ ಸೂಚಿಸಿ; `cargo run`ಗೆ ಅಲ್ಲ. ಪ್ರತಿ ಹಾರ್ನೆಸ್
ಪ್ರತಿ ಪ್ರತಿಕ್ರಿಯೆಗೆ 15 ಸೆಕೆಂಡು ಕಾಯುತ್ತದೆ, ಮತ್ತು ಕೋಲ್ಡ್ `cargo run` ಕಂಪೈಲ್ ಅದೇ ಸಮಯಮಿತಿಗೆ ಸೇರುತ್ತದೆ
ಆ ಕಾಯುವಿಕೆಗೆ.

## ಇಲ್ಲಿ rmcp ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ

ಈ ಮಾದರಿಯಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಕೋಡ್ ಇಲ್ಲದೆ rmcp 3.12.1 ಒದಗಿಸುವುದು:

- `server/discover` ಮತ್ತು ಪ್ರತಿ-ಅರ್ಜಿಯ `_meta` ಪರಿಶೀಲನೆಗಳು. ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿ
  ಇದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32022`; ಮೆಟಾಡೇಟಾ ಇಲ್ಲದಿದ್ದರೆ ಇದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, ಕ್ಯಾಶ್-ಸೂಚನೆ ಕ್ಷೇತ್ರಗಳು, ಮತ್ತು `Mcp-Method`/`Mcp-Name`
  ಹೆಡರ್ ಪರಿಶೀಲನೆ (`-32020`).
- ಕ್ಲೈಂಟ್ ಜೀವನಚಕ್ರ, ಪ್ರತಿ-ಅರ್ಜಿಯ ಮೆಟಾಡೇಟಾ, ನಲ್ಲಿನ MRTR ಸುತ್ತುಗಳು
  `RunningService::call_tool`, ಮತ್ತು ಪ್ರಮಾಣಿತ HTTP ಹೆಡರ್‌ಗಳು.
- ಲೂಪ್‌ಬ್ಯಾಕ್ `Host` ಮತ್ತು `Origin` ಪರಿಶೀಲನೆಗಳು; ಕೇವಲ `localhost` ಮತ್ತು `127.0.0.1` ಮೂಲಗಳನ್ನು
  HTTP ಬಳಸುವಾಗ ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ.

ಈ ಮಾದರಿಯು ಕಾರ್ಯಗತಗೊಳಿಸುವುದು:

- **ಉಪಕರಣಗಳ ಕ್ರಮ.** `ToolRouter::list_all()` ಉಪಕರಣಗಳನ್ನು ಹೆಸರಿನ ಪ್ರಕಾರ ವಿಂಗಡಿಸುತ್ತದೆ
  (`handler/server/router/tool.rs`), ಆದ್ದರಿಂದ `list_tools` ಅನ್ನು ಕೈಯಾರೆ ಬರೆಯಲಾಗಿದೆ; ಇದರಿಂದ
  `create_basket` ಇದಕ್ಕಿಂತ ಮೊದಲು `add_document`ಬರಲು. ಇದು ಹೊಂದಿಸುತ್ತದೆ `ttlMs: 0` ಮತ್ತು
  `cacheScope: "private"`.
- **ಉದ್ದೇಶಪೂರ್ವಕ `1900-01-01` ಪ್ರೋಬ್.** STDIO ಮೂಲಕ, ಕ್ಲೈಂಟ್ ಒಂದು ಅರ್ಜಿಗೆ ಇದನ್ನು ಬದಲಾಯಿಸಿ
  `_meta` ಇದನ್ನು ಬಳಸುತ್ತದೆ `PeerRequestOptions::with_meta`. HTTP ಮೂಲಕ, ಅದು
  ಕಚ್ಚಾ POST ಕಳುಹಿಸುತ್ತದೆ: SDK ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಇದನ್ನು ಸೇರಿಸುತ್ತದೆ `Mcp-Method` ಕೇವಲ
  2026-07-28 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಗೆ (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ಗುರುತು, ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ಗೇಟ್‌ವೇ.** axum ಮಿಡಲ್‌ವೇರ್ ಇವುಗಳನ್ನು ಜಾರಿಗೊಳಿಸುತ್ತದೆ
  ಕಲಿಕೆಗಾಗಿ ಇರುವ ಟೋಕನ್‌ಗಳು ಮತ್ತು ಲೂಪ್‌ಬ್ಯಾಕ್ Origins ಮಾತ್ರ ಸ್ವೀಕರಿಸುತ್ತದೆ. rmcp HTTP ವಿನಂತಿಯನ್ನು ವಿನಂತಿ ಸಂದರ್ಭಕ್ಕೆ ನಕಲಿಸುತ್ತದೆ; ಇದರಿಂದ ಹ್ಯಾಂಡ್ಲರ್ ಕರೆ ಮಾಡಿದವರನ್ನು ಓದುತ್ತದೆ.
  `Parts` ಎರಡು ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ರೌಂಡ್-ರಾಬಿನ್ ಗೇಟ್‌ವೇ rmcp ಅಲ್ಲ, axum ಆಧಾರಿತವಾಗಿವೆ.
  ಹ್ಯಾಂಡಲ್‌ಗಳು
- **ಸ್ಟೋರ್, 24-ಬೈಟ್ ಯಾದೃಚ್ಛಿಕ ಹ್ಯಾಂಡಲ್‌ಗಳು, ಐದು ನಿಮಿಷಗಳ ಅವಧಿ ಮತ್ತು.** 100-ಬಾಸ್ಕೆಟ್ ಮಿತಿ ಇವುಗಳಲ್ಲಿ ಇವೆ
  , ಒಂದು ಮೂಲಕ ಹಂಚಲಾಗಿದೆ `Store`ಈ ಮಾದರಿಯು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಅದು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `Arc`.

ಇದು ಹಿಂತಿರುಗಿಸುವುದನ್ನು `resources/read`
ಕಾಣೆಯಾದ ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ. ಇದು MRTR `-32602` ಫಲಿತಾಂಶಗಳು,
`input_required` , ಅಥವಾ Tasks ವಿಸ್ತರಣೆಯನ್ನೂ ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. rmcp `subscriptions/listen`ಇವೆಲ್ಲಕ್ಕೂ ಪ್ರಕಾರಗಳನ್ನು ಹೊಂದಿದೆ, ಆದರೆ ಈ ಪಾಠ ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.
Windows GNU ಟೂಲ್‌ಚೈನ್ ಟಿಪ್ಪಣಿಗಳು

### ನಾವು ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿದ್ದೇವೆ

, ಏಕೆಂದರೆ MSVC ಟೂಲ್‌ಚೈನ್‌ಗೆ `x86_64-pc-windows-gnu`Visual Studio Build Tools ಅಗತ್ಯವಿದೆ. GNU ಟೂಲ್‌ಚೈನ್‌ನೊಂದಿಗೆ:
ಈ

- ಅವಲಂಬನೆಗೆ ಬೇಕಾಗಿರುವುದು `windows-link` , ಇದಕ್ಕೆ Rust GNU ಟೂಲ್‌ಚೈನ್‌ನಲ್ಲಿ ಸೇರಿರದ ಅಸೆಂಬ್ಲರ್ ಅಗತ್ಯವಿದೆ. ಟೂಲ್‌ಚೈನ್‌ನ `dlltool`ಇದನ್ನು ಚಲಾಯಿಸುತ್ತದೆ
  (`as.exe`) ತನ್ನದೇ ಫೋಲ್ಡರ್‌ನಿಂದ,
  `dlltool` ನಿಂದಲ್ಲ; ಆದ್ದರಿಂದ MinGW-w64 `as` binutils `PATH`ಮತ್ತು ಅದರ DLL ಗಳನ್ನು ಅದರ ಪಕ್ಕಕ್ಕೆ ನಕಲಿಸಿ
  . ಮತ್ತೆ ಚಲಾಯಿಸುವಾಗ `as.exe` (ಇಟ್ಟಿದ್ದು) ಕೇವಲ
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`ನಲ್ಲಿ; ಇದು ವಿಫಲವಾಯಿತು
  MinGW `as.exe` 260 ಅಕ್ಷರಗಳಿಗಿಂತ ಉದ್ದದ ಪಾತ್‌ಗಳಲ್ಲಿ ವಿಫಲವಾಗುತ್ತದೆ. ಬಿಲ್ಡ್ `PATH` ಎಂದು ವರದಿ ಮಾಡಿದರೆ `CreateProcess`.
- , ಚಿಕ್ಕ `dlltool` ಒಂದನ್ನು ಹೊಂದಿಸಿ; ಉದಾಹರಣೆಗೆ
  . ಆಗ ಬೈನರಿಗಳು `Can't open def file`ಬದಲಿಗೆ ಅಲ್ಲಿಯೇ ಇರುತ್ತವೆ `CARGO_TARGET_DIR`ಈ ಹಂತಗಳು Windows GNU ಟೂಲ್‌ಚೈನ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತವೆ. ಈ ಮಾದರಿಗಾಗಿ Linux, macOS ಮತ್ತು MSVC
  `C:\t`ಬಿಲ್ಡ್‌ಗಳನ್ನು ಚಲಾಯಿಸಲಾಗಿಲ್ಲ. `target\debug`.

ಸ್ಥಳಾಂತರದ ವ್ಯತ್ಯಾಸಗಳು
2025-11-25 ಕಾಲದ rmcp 2.x ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್‌ನಿಂದ ಈ

## 2026-07-28 ಮಾದರಿಗೆ ಮಾಡಲಾದ ಬದಲಾವಣೆಗಳು ಇವು. 2026-07-28 ಬೆಂಬಲವಿದ್ದ ಮೊದಲ ಬಿಡುಗಡೆ rmcp 3.0.0.

ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭ
rmcp 2.x ನಲ್ಲಿ,

- **ಚಲಾಯಿಸುತ್ತದೆ.** , ನಂತರ `client_config.serve(transport)` . ಈ ಕ್ಲೈಂಟ್ ಕರೆ ಮಾಡುತ್ತದೆ
  `initialize`ಇದರೊಂದಿಗೆ `notifications/initialized`ಇದು ಕಳುಹಿಸುತ್ತದೆ
  `serve_with_lifecycle` ಮತ್ತು ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡುವ ಮೊದಲ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ.
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ಹ್ಯಾಂಡ್‌ಶೇಕ್ `server/discover` 2025-11-25 ಸೆಷನ್ ಅನ್ನು ಒಮ್ಮೆ ಮಾತುಕತೆ ಮೂಲಕ ನಿರ್ಧರಿಸಲಾಗುತ್ತದೆ. 2026-07-28 ನಲ್ಲಿ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ. ಈ ಸರ್ವರ್ 2026-07-28 ಮಾತ್ರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ rmcp ಹಳೆಯದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ
  ಇದರೊಂದಿಗೆ
- **ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾ.** 2025-11-25 ರಲ್ಲಿ, ಸೆಷನ್ ಆವೃತ್ತಿ ಮತ್ತು
  ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊತ್ತಿರುತ್ತದೆ. ಈಗ ಪ್ರತಿ ವಿನಂತಿಯೂ ಹೊತ್ತಿರುತ್ತದೆ
  `initialize` ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯೊಂದಿಗೆ, `-32022`.
- **ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳು. ಸರ್ವರ್ ಬೆಂಬಲಿಸದ.** ಆವೃತ್ತಿಯನ್ನು
  ಅಥವಾ ಕಾಣೆಯಾದ ಕ್ಷೇತ್ರಗಳನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ `_meta` HTTP
  2025-11-25 ಸರ್ವರ್‌ಗಳು ಬಳಸುತ್ತವೆ
  , GET ಸ್ಟ್ರೀಮ್, ಮತ್ತು (`-32022`) . ಈ ಸರ್ವರ್ ಸೆಷನ್ ಹೆಡರ್ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಇದು ಬಳಸುತ್ತದೆ (`-32602`).
- **ಇದಕ್ಕೆ ಮರುಹೆಸರಿಸಲಾಗಿದೆ.** ಮತ್ತು `Mcp-Session-Id`ಸರ್ವರ್ ಸ್ಥಿತಿ
  `with_stateful_mode`ಹ್ಯಾಂಡ್ಲರ್ ಸ್ಥಿತಿಯು ಹಿಂದೆ ಒಂದು ಸೆಷನ್‌ವರೆಗೆ ಉಳಿಯುತ್ತಿತ್ತು. HTTP ಮೂಲಕ, rmcp
  `with_legacy_session_mode(false)` (ಈಗ ಪ್ರತಿ ವಿನಂತಿಗೂ ಹೊಸ ಹ್ಯಾಂಡ್ಲರ್ ರಚಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಬಾಸ್ಕೆಟ್ ಸ್ಟೋರ್ ಅದರ ಹೊರಗಿರುತ್ತದೆ `with_stateful_mode`) ಅದು.
  `with_stateless_protocol_metadata_required(true)`.
- **ಉಪಕರಣದ ಫಲಿತಾಂಶಗಳು.** ಹಿಂದೆ ಹಿಂತಿರುಗಿಸುತ್ತಿದ್ದವು
  . ಈಗ ಅದು
  MRTR-ಅರಿವಿನ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
- **ಒಂದನ್ನು ಪರಿವರ್ತಿಸುತ್ತದೆ.** `call_tool` ಆವೃತ್ತಿ ನೀತಿ `CallToolResult`ಆವೃತ್ತಿಯನ್ನು ಹಿಂದೆ ಸೂಚ್ಯವಾಗಿ ನಿರ್ಧರಿಸಲಾಗುತ್ತಿತ್ತು. ಈಗ
  ಮತ್ತು `CallToolResponse`; `.into()` 2026-07-28 ಎಂದು ಸೂಚಿಸುತ್ತವೆ. ಕ್ಲೈಂಟ್ ಬಳಸುವುದು
  `CallToolResult`.
- **, ಅಲ್ಲ.** , ಆದ್ದರಿಂದ ಹಳೆಯ ಪೀರ್
  `supported_protocol_versions()` ಮೌನವಾಗಿ ಹಳೆಯದಕ್ಕೆ ಇಳಿಯುವುದಲ್ಲ, ದೋಷವಾಗುತ್ತದೆ. `get_info().with_protocol_version(...)`
  ಹೇಗೆ ಎಂಬುದಕ್ಕೆ `Discover`ಮತ್ತು `Auto`ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆ ಮಾಡುತ್ತವೆ ಎಂಬುದನ್ನು ತಿಳಿಯಲು, ನೋಡಿ
  Rust ಸ್ಥಳಾಂತರ ಕಾರ್ಡ್

. ಇದನ್ನು `Discover` ಮೋಡ್‌ಗಳನ್ನು ನೀವೇ ಹೋಲಿಸಲು, ಚಲಾಯಿಸಿ `Auto` ಪೀರ್ ವಿರುದ್ಧದ ಉದಾಹರಣೆ:
[ನಿರೀಕ್ಷಿಸಿ](../../../20-migrate-legacy-peer/cards/rust.md).
ಮೋಡ್‌ಗಳು `lifecycle` , ಮತ್ತು

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

. HTTP `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`ಪೀರ್‌ಗಾಗಿ, ಪಾಸ್ ಮಾಡಿ
ಆಜ್ಞೆಯ ಬದಲಿಗೆ. `initialize`, `discover`, `auto`ಮೂಲಗಳು: `auto-pinned`rmcp-v3.0.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು
ಮತ್ತು `http <url>` RMCP 3.0 ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶಿ

rmcp-v3.12.1 ಬಿಡುಗಡೆ

- [ಮತ್ತು ಅದರ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ [ವಿವರಣೆಯ](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ಜೀವನಚಕ್ರ [ಮತ್ತು](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ [Rust ಸ್ಥಳಾಂತರ ಕಾರ್ಡ್](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ವಿಧಾನಗಳನ್ನು ನೀವೇ ಹೋಲಿಸಲು, ಚಲಾಯಿಸಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ಉದಾಹರಣೆಯನ್ನು ಪೀರ್ ವಿರುದ್ಧ: [ನಿರೀಕ್ಷಿಸಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->