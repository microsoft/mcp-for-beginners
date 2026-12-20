# Rust ನಲ್ಲಿ ಹಳೆಯ ಪೀರ್ ಪರೀಕ್ಷೆ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ Cargo ಪ್ರಾಜೆಕ್ಟ್ ಪಾಠದ ಹಳೆಯ-ಪೀರ್/ಆಧುನಿಕ-ಪೀರ್ ಪರೀಕ್ಷೆಯನ್ನು
ಅಧಿಕೃತ Rust SDK, `rmcp` 3.12.1 ಬಳಸಿ ನಡೆಸುತ್ತದೆ. ಪರೀಕ್ಷೆಗಳು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳನ್ನು
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ನೊಂದಿಗೆ ಸಂಪರ್ಕಿಸಿ, ಪ್ರತಿ rmcp lifecycle mode ಬಳಸುತ್ತವೆ ಮತ್ತು ದಾಖಲಿಸುತ್ತವೆ
ಪ್ರತಿ JSON-RPC ಸಂದೇಶವನ್ನೂ. ಯಾವ revision ಬಳಕೆಯಾಯಿತು ಎಂಬುದನ್ನು ಅವು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ, ಮೌನವಾದ
downgrade ಸಂಭವಿಸಿದರೆ ವಿಫಲವಾಗುತ್ತವೆ ಮತ್ತು ಬೆಂಬಲಿಸದ ವೈಶಿಷ್ಟ್ಯವನ್ನು ವಿಫಲವಾದ ವೈಶಿಷ್ಟ್ಯದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ವರದಿ ಮಾಡುತ್ತವೆ.
ಮೊದಲು ಓದಿ [ಪಾಠವನ್ನು](../../README.md) ಮತ್ತು
[Rust migration card ಅನ್ನು](../../cards/rust.md) ಓದಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). ಕ್ರೇಟ್‌ನಲ್ಲಿ ಪಿನ್ ಮಾಡಿರುವುದು
  `rmcp = "=3.12.1"`, ಮತ್ತು `Cargo.lock` ಕಮಿಟ್ ಮಾಡಲಾಗಿದೆ; ಆದ್ದರಿಂದ ಯಾವಾಗಲೂ ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ
  `--locked`.
- Python 3.13 ಅನ್ನು `PATH` ಎಂದು `python`ನೀಡಲಾಗಿದೆ. ಪೀರ್‌ಗಳು ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಲೈಬ್ರರಿಯನ್ನಷ್ಟೇ ಬಳಸುತ್ತವೆ,
  ಆದ್ದರಿಂದ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಏನೂ ಇಲ್ಲ. ಬೇರೆ ಇಂಟರ್ಪ್ರಿಟರ್ ಬಳಸಲು, ಅದರ ಪಥವನ್ನು ಸೂಚಿಸುವ `PYTHON`
  ಪರಿಸರ ಚರವನ್ನು ಹೊಂದಿಸಿ.

HTTP ಪರೀಕ್ಷೆಗಳು TLS ಇಲ್ಲದ rmcp ನ reqwest transport ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಬಿಲ್ಡ್‌ಗೆ
C ಕಂಪೈಲರ್ ಅಗತ್ಯವಿಲ್ಲ. Windows GNU toolchain ಬಳಸುತ್ತಿದ್ದರೆ,
[Windows GNU toolchain ಟಿಪ್ಪಣಿಗಳನ್ನು](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
ಪಾಠ 17ರಲ್ಲಿ ನೀಡಿರುವಂತೆ ಅನುಸರಿಸಿ.

## ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

ಈ ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
cargo test --locked
```

ಪ್ರತಿ ಪರೀಕ್ಷಾ ಬೈನರಿಗೆ ಒಂದರಂತೆ, ನಾಲ್ಕು ಫಲಿತಾಂಶ ಸಾಲುಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ಚಲಾಯಿಸಲು ಸುಮಾರು 13 ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗುತ್ತವೆ, ಏಕೆಂದರೆ `Auto` 10 ಸೆಕೆಂಡುಗಳವರೆಗೆ ಕಾಯುತ್ತದೆ
ಮೌನವಾಗಿರುವ ಪೀರ್‌ಗಾಗಿ, ನಂತರ fallback ಆಗುತ್ತದೆ. ಪ್ರತಿ ಆರಂಭವೂ ಸಮಯ ಮಿತಿಯೊಳಗೆ ನಡೆಯುತ್ತದೆ,
ಆದ್ದರಿಂದ ಮುರಿದ ಪೀರ್ ಪರೀಕ್ಷೆಯನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ, ಅದನ್ನು ಅನಿರ್ದಿಷ್ಟವಾಗಿ ಕಾಯಿಸುವುದಿಲ್ಲ.

## ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಏನಿದೆ

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) ಸಹಾಯಕ ಕಾರ್ಯಗಳನ್ನು ಹೊಂದಿದೆ. ಅವು ಹೀಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ಯಾವುದೇ rmcp client transport ಅನ್ನು ಸುತ್ತಿ, ಪ್ರತಿ ಸಂದೇಶವನ್ನೂ ಬರೆಯುತ್ತದೆ
    `Trace`, ಅದೇ `{"dir", "message"}` Python trace ಗಳ ರೂಪದಲ್ಲಿ.
  - `connect` ಕರೆ ಮಾಡುತ್ತದೆ `serve_with_lifecycle` ಒಳಗೆ `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28 ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ ವಿಫಲವಾಗುತ್ತದೆ.
  - `prove_revision` ಮತ್ತು `require_modern` trace ಮಾತ್ರದಿಂದ ಯಾವ
    revision ಬಳಕೆಯಾಯಿತು ಎಂದು ನಿರ್ಧರಿಸುತ್ತವೆ.
  - `try_tool` ಮತ್ತು `try_resources` ಹಿಂತಿರುಗಿಸುತ್ತವೆ `ok`, `unsupported`, ಅಥವಾ `failed`.
  - `check_output` ಪರಿಶೀಲಿಸುತ್ತದೆ `structuredContent` tool ನ
    `outputSchema`ವಿರುದ್ಧ. ಇದು ಒಳಗೊಂಡಿರುವುದು `type`, `properties`, `required`, ಮತ್ತು `items`,
    ಈ ಪಾಠದ tool ಗೆ ಇಷ್ಟೇ ಸಾಕು. ಉತ್ಪಾದನಾ ಬಳಕೆಯಲ್ಲಿ ಪೂರ್ಣ JSON Schema validator ಬಳಸಿ
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ಹೇಗೆ ಎಂಬುದನ್ನು ವಿವರಿಸುತ್ತದೆ `Discover` ಮತ್ತು revision ಆಯ್ಕೆ ಮಾಡುತ್ತವೆ. `Auto`
  ಪರಿಷ್ಕರಣೆಯನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತವೆ.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ಬೆಂಬಲಿಸದ ಮತ್ತು ವಿಫಲವಾದ
  ಫಲಿತಾಂಶಗಳು ಹಾಗೂ output schema ಅನ್ನು ಒಳಗೊಂಡಿದೆ.

ಪೀರ್‌ಗಳು ಹೀಗಿವೆ:

| ಪೀರ್ | ವರ್ತನೆ |
| --- | --- |
| `auth_error_peer.py` ಜೊತೆಗೆ `WEATHER_TOKEN=let-me-in` | ಕಟ್ಟುನಿಟ್ಟಾದ 2026-07-28 ಸರ್ವರ್. ಇದು ನಿರಾಕರಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ `-32022`. token ಇಲ್ಲದಿದ್ದರೆ, `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 ಸರ್ವರ್; ಇದರಲ್ಲಿ ಕೇವಲ `tools` ಸಾಮರ್ಥ್ಯವಿದೆ. `<reply>` ಅದು ಹೇಗೆ ಉತ್ತರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ `server/discover`. |
| `broken_peer.py --mode silent` | ವಿನಂತಿಗಳನ್ನು ಓದುತ್ತದೆ, ಆದರೆ ಎಂದಿಗೂ ಉತ್ತರಿಸುವುದಿಲ್ಲ. |
| `http_peer.py --discover-status <status>` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 Streamable HTTP ಸರ್ವರ್; ಇದು ಉತ್ತರಿಸುತ್ತದೆ `server/discover` ಜೊತೆಗೆ `<status>`. |

## ಪ್ರತಿ ಪರೀಕ್ಷೆ ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ

| ಪರೀಕ್ಷೆ | ಅದು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ | ಸ್ಪೆಕ್ ನಿಯಮ |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ. wire ನಲ್ಲಿ `server/discover`, `tools/list`, `tools/call`ಇರುತ್ತದೆ, ಆದರೆ `initialize`. `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `structuredContent` ಅದರ `outputSchema`ಗೆ ಹೊಂದಿಕೆಯಾಗುವುದನ್ನು, ಮತ್ತು `require_modern` trace ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. | ಎರಡು ಯುಗಗಳಲ್ಲೂ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕ್ಲೈಂಟ್ "**ಮಾಡಬೇಕು** ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಬೇಕು `server/discover` ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿ ಕಳುಹಿಸುವ ಮೊದಲು" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | ವಿರುದ್ಧ `-32601`, `-32602`, ಮತ್ತು `-32000`, `Discover` ಕೇವಲ ಇದನ್ನು ಕಳುಹಿಸಿದ ನಂತರ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `server/discover`. `Auto` ಕಳುಹಿಸುತ್ತದೆ `initialize` 2025-11-25 ರಲ್ಲಿ, 2025-11-25 ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ, ಮತ್ತು `refuse_downgrade` ಅದನ್ನು ಹಿಡಿಯುತ್ತದೆ. ಒಂದು `{}` ಫಲಿತಾಂಶವು ಎರಡೂ mode ಗಳನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ; ಇದರೊಂದಿಗೆ `ExpectedInitResult`. ಆಧುನಿಕ ಪೀರ್ ವಿರುದ್ಧ, `Auto` ಇದೂ 2026-07-28 ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ. | "fallback **ಮಾಡಬಾರದು** ಒಂದು ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರಬಾರದು" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ಹಳೆಯ ಸರ್ವರ್ ವಿರುದ್ಧ ಆಧುನಿಕ-ಮಾತ್ರ ಕ್ಲೈಂಟ್ ವಿಫಲವಾಗುತ್ತದೆ: "stdio ಯಲ್ಲಿ, ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಕಳುಹಿಸಿ `server/discover` ಮೊದಲು, ಇದರಿಂದ ನಿರ್ದಿಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ; ನಂತರ ಕ್ಲೈಂಟ್ ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ಇಲ್ಲದೆ `legacy_version`, fallback `initialize` 2026-07-28 ಕೇಳುತ್ತದೆ; ಅದು `ClientConfig` ಆವೃತ್ತಿ. ಹಳೆಯ ಪೀರ್ ಇನ್ನೂ 2025-11-25 ಗೆ ಉತ್ತರಿಸುತ್ತದೆ. | SDK ನ ವರ್ತನೆ. ನೋಡಿ [ಕಾರ್ಡ್](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | tool call ಯಶಸ್ವಿಯಾದರೂ, trace guard 2025-11-25 trace ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ. ವಿಫಲವಾದ `Discover` ಸಾಬೀತಾಗದ trace ಅನ್ನು ಬಿಡುತ್ತದೆ; ಅದನ್ನೂ guard ತಿರಸ್ಕರಿಸುತ್ತದೆ. | ಅದೇ versioning ನಿಯಮ: ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷ ತೋರಿಸಿ; ಮೌನವಾಗಿ ಮುಂದುವರಿಯಬೇಡಿ. |
| `silent_peers_are_bounded` | `Auto` 10 ಸೆಕೆಂಡುಗಳ ಮೌನದ ಬಳಿಕ fallback ಆಗುತ್ತದೆ. `Discover` ಸ್ವತಃ ಎಂದಿಗೂ ಹಿಂತಿರುಗುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಕರೆ ಮಾಡುವವರ ಸಮಯ ಮಿತಿ (ಇಲ್ಲಿ 3 ಸೆಕೆಂಡುಗಳು) ಅದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ. ನಂತರ `Auto` fallback ಆಗುತ್ತದೆ; ಅದು ಕಾಯುತ್ತದೆ `initialize` ತನ್ನದೇ ಸಮಯ ಮಿತಿ ಇಲ್ಲದೆ, ಆದ್ದರಿಂದ ಪ್ರತಿಕ್ರಿಯಿಸದ ಪೀರ್ ಅನ್ನು ಕರೆ ಮಾಡುವವರ ಸಮಯ ಮಿತಿಯೇ ನಿಲ್ಲಿಸುತ್ತದೆ (ಇಲ್ಲಿ 13 ಸೆಕೆಂಡುಗಳು). | "ಸಮಂಜಸವಾದ ಸಮಯಮಿತಿಯೊಳಗೆ ಪ್ರತಿಕ್ರಿಯಿಸದ" ಪೀರ್ ಹಳೆಯದು ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ಇದರ ಮೇಲಿನ 401 ಅಥವಾ 403 `server/discover` ಎರಡೂ mode ಗಳನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ; ಜೊತೆಗೆ `WWW-Authenticate` ಇದರ challenge `auth_challenge()`. ಯಾವುದೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`. | 401 ಮತ್ತು 403 ಗಳು ಇದರಿಂದ ಬರುತ್ತವೆ [ಅಧಿಕಾರೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), versioning ನಿಂದಲ್ಲ; ಆದ್ದರಿಂದ ಅವು ಯುಗದ ಸಾಕ್ಷ್ಯವಲ್ಲ (ಪಾಠದ ನೀತಿ). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ಖಾಲಿ 400 ಅನ್ನು `-32600`. `Discover` ಹಿಂತಿರುಗಿಸುತ್ತದೆ; `Auto` 2025-11-25 ಗೆ fallback ಆಗುತ್ತದೆ. | ಎರಡು ಯುಗಗಳಲ್ಲೂ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕ್ಲೈಂಟ್ "**ಮಾಡಬಹುದು** ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು ಮೊದಲು ಪ್ರಯತ್ನಿಸುವ ಮೂಲಕ ಸರ್ವರ್ ಯಾವ ಯುಗವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿದೆ ಎಂದು ಪತ್ತೆಹಚ್ಚಬಹುದು. ಇದರಲ್ಲಿ `400 Bad Request`, ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** fallback ಆಗುವ ಮೊದಲು ಪ್ರತಿಕ್ರಿಯೆಯ body ಅನ್ನು ಪರಿಶೀಲಿಸಬೇಕು" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | ಹಳೆಯ ಪೀರ್‌ಗೆ `resources` ಸಾಮರ್ಥ್ಯವಿಲ್ಲ ಮತ್ತು `get_alerts` tool ಇಲ್ಲ. ಇವೆರಡೂ `unsupported`ಇಲ್ಲ; wire ನಲ್ಲೂ `resources/list` ಮತ್ತು ಒಂದೇ `tools/call`ಇವೆ, `get_forecast`. | ಎರಡೂ ಪಕ್ಷಗಳು **ಮಾಡಲೇಬೇಕು** "ಯಶಸ್ವಿಯಾಗಿ ಮಾತುಕತೆ ನಡೆಸಿ ಒಪ್ಪಿಕೊಂಡ ಸಾಮರ್ಥ್ಯಗಳನ್ನಷ್ಟೇ ಬಳಸಿ" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token ಇಲ್ಲದಿದ್ದರೆ, `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. ಫಲಿತಾಂಶವು `failed`ಆಗಿರುತ್ತದೆ; ಕ್ಲೈಂಟ್ 2026-07-28 ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ, ಮತ್ತು ಎರಡೂ mode ಗಳಲ್ಲಿ ಯಾವುದೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`. | ಯುಗವನ್ನು ನಿರ್ಧರಿಸುವುದು probe ಮಾತ್ರ. ವಿಫಲವಾದ call ಎಂದರೆ ಪರಿಶೀಲನೆಗೆ ವಿಫಲತೆ (ಪಾಠದ ನೀತಿ). |
| `a_guarded_discover_fails_both_modes` | ಪೀರ್ ನಿರಾಕರಿಸಿದಾಗ `server/discover` ಜೊತೆಗೆ `-32010`, `Discover` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. `Auto` ಅದನ್ನು ಹಳೆಯದು ಎಂದು ಪರಿಗಣಿಸಿ, ಕಳುಹಿಸುತ್ತದೆ `initialize`, ಮತ್ತು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `LegacyFallbackFailed` ಜೊತೆಗೆ `-32010` ಮತ್ತು ಕಟ್ಟುನಿಟ್ಟಾದ ಪೀರ್‌ನ `-32022`. | ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷವಲ್ಲದ ಯಾವುದಾದರೂ ಪ್ರತಿಕ್ರಿಯೆ "ಹಳೆಯ ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). ಅನುಮತಿ ದೋಷವಾದಾಗ ಪಾಠದ ನೀತಿ fallback ಮಾಡುವುದಿಲ್ಲ; Rust ನಲ್ಲಿ ಇದನ್ನು ಬಳಸಿ `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | ಇದಿದ್ದಾಗ `--bad-output`, rmcp ನ `call_tool` ತಪ್ಪಾದುದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `structuredContent` ಯಶಸ್ವಿ ಫಲಿತಾಂಶವಾಗಿ. `try_tool` ವರದಿ ಮಾಡುತ್ತದೆ `failed`, ಎರಡೂ ಯುಗಗಳಲ್ಲಿ. | "ಸರ್ವರ್‌ಗಳು **ಮಾಡಲೇಬೇಕು** ಈ schema ಗೆ ಅನುಗುಣವಾದ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಒದಗಿಸಬೇಕು. ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಈ schema ಗೆ ಅನುಗುಣವಾಗಿದೆಯೇ ಎಂದು ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ಇದರಲ್ಲಿರುವ ಎರಡು unit test ಗಳು `src/lib.rs` ಪರಿಶೀಲಿಸುತ್ತವೆ `check_output` ಮತ್ತು
`prove_revision` 2026-07-28 `_meta` ಆವೃತ್ತಿಯಿಲ್ಲದ ವಿನಂತಿಯನ್ನು ಗುರುತಿಸುತ್ತದೆ.

## rmcp ಏನು ಮಾಡುತ್ತದೆ, ಏನು ಮಾಡುವುದಿಲ್ಲ

rmcp 3.12.1 ನಲ್ಲಿ ಈ ವರ್ತನೆಗಳನ್ನು ನಾವು ಗಮನಿಸಿದ್ದೇವೆ. ಮೂಲ ಕೋಡ್‌ನ ಸಾಲುಗಳು ಇಲ್ಲಿವೆ
[Rust migration card ನಲ್ಲಿ](../../cards/rust.md).

- `Discover` ಎಂದಿಗೂ fallback ಆಗುವುದಿಲ್ಲ. ಅದು ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ತನ್ನದೇ
  ಸಮಯಮಿತಿಯೂ ಇಲ್ಲ.
- `Auto` ಆಧುನಿಕ
  ದೋಷಗಳನ್ನು ಹೊರತುಪಡಿಸಿ, probe ಗೆ ಬಂದ ಯಾವುದೇ JSON-RPC ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ fallback ಆಗುತ್ತದೆ `-32022`, `-32021`, ಮತ್ತು `-32020`. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನು ತೋರಿಸುತ್ತವೆ `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), ಮತ್ತು `-32010`. 10 ಸೆಕೆಂಡುಗಳ ಮೌನದ ಬಳಿಕವೂ ಇದು fallback ಆಗುತ್ತದೆ.
  ಆ ಸಮಯಮಿತಿಯನ್ನು ಹೊಂದಿಸಬಹುದಿಲ್ಲ.
- ನಂತರ `Auto` fallback ಆದಾಗ, `initialize` ವಿನಂತಿಗೆ ಸಮಯಮಿತಿ ಇರುವುದಿಲ್ಲ. ಸುತ್ತಿ
  ಆರಂಭವನ್ನು `tokio::time::timeout` ಎರಡೂ mode ಗಳಲ್ಲಿ.
- a `DiscoverResult`ಯಂತಹ ಯಶಸ್ವಿ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲದಿದ್ದರೆ, `{}`ಎರಡೂ mode ಗಳನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ
  ಇದರೊಂದಿಗೆ `ExpectedInitResult`. ಪಾಠದ stdio ಕೋಷ್ಟಕವು ಆ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು
  ಹಳೆಯದು ಎಂದು ನಿರ್ಧರಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ `Auto` fallback ಅನುಮತಿಸಿರುವ ಸಂದರ್ಭದಲ್ಲೂ fallback ಆಗುವುದಿಲ್ಲ.
- HTTP ಮೂಲಕ, 401 ಅಥವಾ 403 transport ದೋಷವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ; ಆದ್ದರಿಂದ `Auto` downgrade
  ಮಾಡುವುದಿಲ್ಲ. `auth_challenge()` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `WWW-Authenticate` ಎರಡಕ್ಕೂ ಮೌಲ್ಯವನ್ನು,
  ಆದರೆ `is_authorization_required()` ಇದು `true` 401 ಗಾಗಿ ಮಾತ್ರ.
- rmcp ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent` ಇದರ ವಿರುದ್ಧ `outputSchema` ಕ್ಲೈಂಟ್‌ನಲ್ಲಿರುವ
  . ನೀವೇ ಅದನ್ನು ಪರಿಶೀಲಿಸಿ; `try_tool` ಮಾಡುವಂತೆ.

## ಪರಿಶೀಲಿಸದ

- **ಇತರ ವೇದಿಕೆಗಳು.** ನಾವು ಪರೀಕ್ಷೆಗಳನ್ನು Windows ನಲ್ಲಿ ಮಾತ್ರ
  `x86_64-pc-windows-gnu` toolchain ಬಳಸಿ ಚಲಾಯಿಸಿದ್ದೇವೆ. Linux, macOS ಮತ್ತು MSVC ಬಿಲ್ಡ್‌ಗಳನ್ನು
  ಚಲಾಯಿಸಲಿಲ್ಲ.
- **ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಮತ್ತು ಲಿಂಟ್‌ಗಳು.** `rustfmt` ಮತ್ತು `clippy` ಪರಿಶೀಲನಾ toolchain ನಲ್ಲಿ ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿರಲಿಲ್ಲ; ಆದ್ದರಿಂದ
  ಮತ್ತು `cargo fmt --check` ಚಲಾಯಿಸಲಿಲ್ಲ. `cargo clippy` ಮತ್ತು
  ಚಲಾಯಿಸಲಿಲ್ಲ.
- **ಪರೀಕ್ಷಿಸದವು.** ಪರೀಕ್ಷೆಗಳು ಇವುಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `-32022` ಮರುಪ್ರಯತ್ನ,
  `-32020` ಅಥವಾ `-32021` probe ಮೇಲಿನ MRTR `input_required` ಸುತ್ತುಗಳು, ಅಥವಾ
  Tasks ವಿಸ್ತರಣೆ. ಈ ಪಾಠದಲ್ಲಿನ ಯಾವುದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್ ಆ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಉತ್ಪಾದಿಸುವುದಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->