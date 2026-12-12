# Rustನಲ್ಲಿ ಹಳೆಯ ಪೀರ್ ಅಭ್ಯಾಸ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ Cargo ಪ್ರಾಜೆಕ್ಟ್ ಪಾಠದ ಹಳೆಯ-ಪೀರ್/ಆಧುನಿಕ-ಪೀರ್ ಅಭ್ಯಾಸವನ್ನು
ಅಧಿಕೃತ Rust SDK, `rmcp` 3.12.1 ಅನ್ನು ಬಳಸಿಕೊಂಡು ನಡೆಸುತ್ತದೆ. ಪರೀಕ್ಷೆಗಳು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ಗೆ ಸಂಪರ್ಕಿಸುತ್ತವೆ, ಪ್ರತಿ rmcp lifecycle mode ಅನ್ನು ಬಳಸುತ್ತವೆ ಮತ್ತು ದಾಖಲಿಸುತ್ತವೆ
ಪ್ರತಿ JSON-RPC ಸಂದೇಶವನ್ನೂ. ಯಾವ revision ಚಲಾಯಿತೆಂದು ಅವು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ, ಮೌನವಾದ
downgrade ಅನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತವೆ ಮತ್ತು ಬೆಂಬಲಿಸದ ವೈಶಿಷ್ಟ್ಯವನ್ನು ವಿಫಲವಾದದ್ದಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿ ವರದಿ ಮಾಡುತ್ತವೆ.
ಮೊದಲು ಓದಿ [ಪಾಠವನ್ನು](../../README.md) ಮತ್ತು
[Rust migration card ಅನ್ನು](../../cards/rust.md) ಓದಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). ಈ crate
  `rmcp = "=3.12.1"`ಅನ್ನು ನಿಗದಿಪಡಿಸಿದೆ, ಮತ್ತು `Cargo.lock` commit ಮಾಡಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಯಾವಾಗಲೂ ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ
  `--locked`.
- Python 3.13 ಅನ್ನು `PATH` ಇದಾಗಿ `python`ಬಳಸಿ. ಪೀರ್‌ಗಳು standard library ಮಾತ್ರ ಬಳಸುತ್ತವೆ,
  ಆದ್ದರಿಂದ ಏನನ್ನೂ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ. ಬೇರೆ interpreter ಬಳಸಲು, ಅದರ ಮಾರ್ಗವನ್ನು ಸೂಚಿಸುವ `PYTHON`
  environment variable ಅನ್ನು ಹೊಂದಿಸಿ.

HTTP ಪರೀಕ್ಷೆಗಳು TLS ಇಲ್ಲದ rmcp ನ reqwest transport ಅನ್ನು ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ build ಗೆ
C compiler ಅಗತ್ಯವಿಲ್ಲ. Windows GNU toolchain ನಲ್ಲಿ,
[Windows GNU toolchain ಕುರಿತ ಟಿಪ್ಪಣಿಗಳನ್ನು](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
ಪಾಠ 17ರಿಂದ ಅನುಸರಿಸಿ.

## ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

ಈ ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
cargo test --locked
```

ಪ್ರತಿ test binary ಒಂದರಂತೆ, ನಾಲ್ಕು ಫಲಿತಾಂಶದ ಸಾಲುಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ಚಲಾಯಿಸಲು ಸುಮಾರು 13 ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗುತ್ತವೆ, ಏಕೆಂದರೆ `Auto` ಮೌನವಾದ ಪೀರ್‌ಗೆ 10 ಸೆಕೆಂಡು ಕಾಯುತ್ತದೆ
fallback ಮಾಡುವ ಮೊದಲು. ಪ್ರತಿಯೊಂದು startup ಕೂಡ ಸಮಯಮಿತಿಯೊಳಗೆ ನಡೆಯುತ್ತದೆ,
ಆದ್ದರಿಂದ ದೋಷಪೂರಿತ ಪೀರ್ ಪರೀಕ್ಷೆಯನ್ನು ಸ್ಥಗಿತಗೊಳಿಸುವ ಬದಲು ವಿಫಲಗೊಳಿಸುತ್ತದೆ.

## ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಏನಿದೆ

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) ಸಹಾಯಕ ಕಾರ್ಯಗಳನ್ನು ಹೊಂದಿದೆ. ಅವು
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ಯಾವುದೇ rmcp client transport ಅನ್ನು ಆವರಿಸಿ, ಪ್ರತಿ ಸಂದೇಶವನ್ನೂ ಒಂದು
    `Trace`ಗೆ ಬರೆಯುತ್ತದೆ, ಅದು `{"dir", "message"}` Python trace ಗಳಂತೆಯೇ ರೂಪದಲ್ಲಿರುತ್ತದೆ.
  - `connect` ಇದು ಕರೆಮಾಡುತ್ತದೆ `serve_with_lifecycle` ಒಳಗೆ `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28 ಅನ್ನು ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ ವಿಫಲವಾಗುತ್ತದೆ.
  - `prove_revision` ಮತ್ತು `require_modern` trace ಒಂದರಿಂದಲೇ ಯಾವ
    revision ಚಲಾಯಿತೆಂದು ನಿರ್ಧರಿಸುತ್ತವೆ.
  - `try_tool` ಮತ್ತು `try_resources` ಹಿಂತಿರುಗಿಸುತ್ತವೆ `ok`, `unsupported`, ಅಥವಾ `failed`.
  - `check_output` ಪರಿಶೀಲಿಸುತ್ತದೆ `structuredContent` ಪರಿಕರದ
    `outputSchema`ವಿರುದ್ಧ. ಇದರಲ್ಲಿ `type`, `properties`, `required`ಇವೆ, ಮತ್ತು `items`,
    ಈ ಪಾಠದ ಪರಿಕರಕ್ಕೆ ಇಷ್ಟೇ ಸಾಕು. ಉತ್ಪಾದನಾ ವ್ಯವಸ್ಥೆಯಲ್ಲಿ ಸಂಪೂರ್ಣ JSON Schema validator ಬಳಸಿ
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ಹೇಗೆ ಎಂಬುದನ್ನು ಒಳಗೊಂಡಿದೆ `Discover` ಮತ್ತು `Auto`
  ಒಂದು revision ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತವೆ.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP ಉತ್ತರಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ಬೆಂಬಲಿಸದ ಮತ್ತು ವಿಫಲವಾದ
  ಫಲಿತಾಂಶಗಳು ಹಾಗೂ output schema ಅನ್ನು ಒಳಗೊಂಡಿದೆ.

ಪೀರ್‌ಗಳು ಇವು:

| ಪೀರ್ | ವರ್ತನೆ |
| --- | --- |
| `auth_error_peer.py` ಜೊತೆ `WEATHER_TOKEN=let-me-in` | ಕಟ್ಟುನಿಟ್ಟಾದ 2026-07-28 server. ಇದು ನಿರಾಕರಿಸುತ್ತದೆ `initialize` ಜೊತೆ `-32022`. token ಇಲ್ಲದಿದ್ದರೆ, `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | ಕೇವಲ `tools` ಸಾಮರ್ಥ್ಯವಿರುವ ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 server. `<reply>` ಅದು ಹೇಗೆ ಉತ್ತರಿಸಬೇಕೆಂದು ಹೊಂದಿಸುತ್ತದೆ `server/discover`. |
| `broken_peer.py --mode silent` | ವಿನಂತಿಗಳನ್ನು ಓದುತ್ತದೆ, ಆದರೆ ಎಂದಿಗೂ ಉತ್ತರಿಸುವುದಿಲ್ಲ. |
| `http_peer.py --discover-status <status>` | ವಿನಂತಿಗಳಿಗೆ ಉತ್ತರಿಸುವ ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 Streamable HTTP server `server/discover` ಜೊತೆ `<status>`. |

## ಪ್ರತಿ ಪರೀಕ್ಷೆಯು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ

| ಪರೀಕ್ಷೆ | ಅದು ಸಾಬೀತುಪಡಿಸುವುದು | Spec ನಿಯಮ |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ. wire ನಲ್ಲಿ `server/discover`, `tools/list`, `tools/call`ಇದೆ, ಆದರೆ `initialize`. `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `structuredContent` ಅದರ `outputSchema`ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ, ಮತ್ತು `require_modern` trace ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. | ಎರಡು ಕಾಲಘಟ್ಟಗಳನ್ನೂ ಬೆಂಬಲಿಸುವ client "**SHOULD** ಇದರೊಂದಿಗೆ probe ಮಾಡಬೇಕು `server/discover` ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುವ ಮೊದಲು" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | ವಿರುದ್ಧ `-32601`, `-32602`, ಮತ್ತು `-32000`, `Discover` ಕೇವಲ `server/discover`. `Auto` ಕಳುಹಿಸಿದ ನಂತರ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `initialize` 2025-11-25 ರಲ್ಲಿ, 2025-11-25 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ, ಮತ್ತು `refuse_downgrade` ಅದನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತದೆ. ಒಂದು `{}` ಫಲಿತಾಂಶವು ಎರಡೂ mode ಗಳನ್ನು `ExpectedInitResult`ನಲ್ಲಿ ನಿಲ್ಲಿಸುತ್ತದೆ. ಆಧುನಿಕ ಪೀರ್ ವಿರುದ್ಧ, `Auto` 2026-07-28 ಅನ್ನು ಕೂಡ ಆಯ್ಕೆಮಾಡುತ್ತದೆ. | "Fallback **MUST NOT** ಒಂದು ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರಬೇಕು" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ಆಧುನಿಕ-ಮಾತ್ರ client ಹಳೆಯ server ವಿರುದ್ಧ ವಿಫಲವಾಗುತ್ತದೆ: "stdio ನಲ್ಲಿ, client ಗಳು **SHOULD** ಕಳುಹಿಸಬೇಕು `server/discover` ಮೊದಲು, ಇದರಿಂದ ನಿರ್ಣಾಯಕವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ; ನಂತರ client ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ಇಲ್ಲದೆ `legacy_version`, fallback `initialize` 2026-07-28 ಅನ್ನು ಕೇಳುತ್ತದೆ, ಇದು `ClientConfig` ಆವೃತ್ತಿ. ಹಳೆಯ ಪೀರ್ ಇನ್ನೂ 2025-11-25 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. | SDK ನ ವರ್ತನೆ. ನೋಡಿ [ಕಾರ್ಡ್ ಅನ್ನು](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | tool call ಯಶಸ್ವಿಯಾದರೂ, trace guard 2025-11-25 trace ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ. ವಿಫಲವಾದ `Discover` ಸಾಬೀತಾಗದ trace ಅನ್ನು ಬಿಡುತ್ತದೆ; guard ಅದನ್ನೂ ತಿರಸ್ಕರಿಸುತ್ತದೆ. | ಅದೇ versioning ನಿಯಮ: ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸಿ, ಮೌನವಾಗಿ ಮುಂದುವರಿಯಬೇಡಿ. |
| `silent_peers_are_bounded` | `Auto` 10 ಸೆಕೆಂಡು ಮೌನದ ನಂತರ fallback ಮಾಡುತ್ತದೆ. `Discover` ಸ್ವತಃ ಎಂದಿಗೂ ಹಿಂತಿರುಗುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ caller ನ ಮಿತಿ (ಇಲ್ಲಿ 3 ಸೆಕೆಂಡು) ಅದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ. ನಂತರ `Auto` fallback ಆದಾಗ, ಅದು `initialize` ನಲ್ಲಿ ತನ್ನದೇ ಮಿತಿ ಇಲ್ಲದೆ ಕಾಯುತ್ತದೆ; ಆದ್ದರಿಂದ ಪ್ರತಿಕ್ರಿಯಿಸದ ಪೀರ್ ಅನ್ನು caller ನ ಮಿತಿಯೇ ನಿಲ್ಲಿಸುತ್ತದೆ (ಇಲ್ಲಿ 13 ಸೆಕೆಂಡು). | "ಸಮಂಜಸವಾದ timeout ಒಳಗೆ ಪ್ರತಿಕ್ರಿಯಿಸದ" ಪೀರ್ ಹಳೆಯದು ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ನಲ್ಲಿ 401 ಅಥವಾ 403 `server/discover` ಎರಡೂ mode ಗಳನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ; ಜೊತೆಗೆ `WWW-Authenticate` challenge ಅನ್ನು `auth_challenge()`ನಿಂದ ಕಳುಹಿಸುವುದಿಲ್ಲ. `initialize`. | 401 ಮತ್ತು 403 ಇವು [ಅಧಿಕಾರ ದೃಢೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ನಿಂದ ಬರುತ್ತವೆ, versioning ನಿಂದಲ್ಲ; ಆದ್ದರಿಂದ ಅವು ಕಾಲಘಟ್ಟಕ್ಕೆ ಸಾಕ್ಷಿಯಲ್ಲ (ಪಾಠದ ನೀತಿ). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ಖಾಲಿ 400 ಅನ್ನು `-32600`. `Discover` ಹಿಂತಿರುಗಿಸುತ್ತದೆ; `Auto` 2025-11-25 ಗೆ fallback ಮಾಡುತ್ತದೆ. | ಎರಡು ಕಾಲಘಟ್ಟಗಳನ್ನೂ ಬೆಂಬಲಿಸುವ client "**MAY** ಮೊದಲು ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು ಪ್ರಯತ್ನಿಸುವ ಮೂಲಕ server ಯಾವ ಕಾಲಘಟ್ಟವನ್ನು ಜಾರಿಗೆ ತಂದಿದೆ ಎಂದು ಪತ್ತೆಹಚ್ಚಬಹುದು. ನಲ್ಲಿ `400 Bad Request`, client **SHOULD** fallback ಮಾಡುವ ಮೊದಲು ಪ್ರತಿಕ್ರಿಯೆಯ body ಪರಿಶೀಲಿಸಬೇಕು" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | ಹಳೆಯ ಪೀರ್‌ನಲ್ಲಿ `resources` ಸಾಮರ್ಥ್ಯವೂ ಇಲ್ಲ, `get_alerts` tool ಕೂಡ ಇಲ್ಲ. ಎರಡೂ `unsupported`ಇವೆ, ಮತ್ತು wire ನಲ್ಲಿ `resources/list` ಇಲ್ಲ ಹಾಗೂ ಒಂದೇ `tools/call`ಇದೆ, ಇದಕ್ಕಾಗಿ `get_forecast`. | ಎರಡೂ ಪಕ್ಷಗಳು **MUST** "ಯಶಸ್ವಿಯಾಗಿ ಒಪ್ಪಂದಗೊಂಡ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಮಾತ್ರ ಬಳಸಿ" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token ಇಲ್ಲದಿದ್ದರೆ, `get_forecast` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. ಫಲಿತಾಂಶವು `failed`ಆಗಿರುತ್ತದೆ, client 2026-07-28 ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ, ಮತ್ತು ಯಾವುದೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`, ಎರಡೂ mode ಗಳಲ್ಲೂ. | ಕಾಲಘಟ್ಟವನ್ನು ನಿರ್ಧರಿಸುವುದು probe ಮಾತ್ರ. ವಿಫಲವಾದ call ಎಂದರೆ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗಿದೆ (ಪಾಠದ ನೀತಿ). |
| `a_guarded_discover_fails_both_modes` | ಪೀರ್ ನಿರಾಕರಿಸಿದಾಗ `server/discover` ಜೊತೆ `-32010`, `Discover` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. `Auto` ಅದನ್ನು ಹಳೆಯದಾಗಿ ಪರಿಗಣಿಸಿ, ಕಳುಹಿಸುತ್ತದೆ `initialize`, ಮತ್ತು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `LegacyFallbackFailed` ಜೊತೆ `-32010` ಮತ್ತು ಕಟ್ಟುನಿಟ್ಟಾದ ಪೀರ್‌ನ `-32022`. | ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷವಲ್ಲದ ಯಾವುದೂ "ಹಳೆಯ server ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). ಪಾಠದ ನೀತಿಯಂತೆ, ಅನುಮತಿ ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ fallback ಮಾಡಬಾರದು; Rust ನಲ್ಲಿ ಇದನ್ನು ಬಳಸಿ `Discover` ಅದಕ್ಕಾಗಿ. |
| `output_that_breaks_the_schema_is_a_failure` | ಇದರೊಂದಿಗೆ `--bad-output`, rmcp ನ `call_tool` ಕೆಟ್ಟದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `structuredContent` ಯಶಸ್ಸಿನಂತೆ. `try_tool` ವರದಿ ಮಾಡುತ್ತದೆ `failed`, ಎರಡೂ ಕಾಲಘಟ್ಟಗಳಲ್ಲೂ. | "Servers **MUST** ಈ schema ಗೆ ಹೊಂದುವ structured results ಒದಗಿಸಬೇಕು. Clients **SHOULD** ಈ schema ಗೆ ಹೊಂದುವಂತೆ structured results ಅನ್ನು validate ಮಾಡಬೇಕು" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ಇದರಲ್ಲಿರುವ ಎರಡು unit test ಗಳು `src/lib.rs` ಪರಿಶೀಲಿಸುತ್ತವೆ `check_output` ಮತ್ತು
`prove_revision` 2026-07-28 `_meta` ಆವೃತ್ತಿ ಇಲ್ಲದ ವಿನಂತಿಯನ್ನು ಗುರುತಿಸುತ್ತದೆ.

## rmcp ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ

rmcp 3.12.1 ನಲ್ಲಿ ಈ ವರ್ತನೆಗಳನ್ನು ಗಮನಿಸಿದ್ದೇವೆ. ಮೂಲದ ಸಾಲುಗಳು ಇಲ್ಲಿವೆ
[Rust migration card ನಲ್ಲಿ](../../cards/rust.md).

- `Discover` ಎಂದಿಗೂ fallback ಮಾಡುವುದಿಲ್ಲ. ಇದು ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು ತನ್ನದೇ ಆದ
  timeout ಹೊಂದಿಲ್ಲ.
- `Auto` ಆಧುನಿಕ
  ದೋಷಗಳನ್ನು ಹೊರತುಪಡಿಸಿ, probe ಗೆ ಬಂದ ಯಾವುದೇ JSON-RPC ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ fallback ಮಾಡುತ್ತದೆ `-32022`, `-32021`, ಮತ್ತು `-32020`. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನು ತೋರಿಸುತ್ತವೆ `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), ಮತ್ತು `-32010`ಇದರ ಜೊತೆಗೆ fallback ಮಾಡುತ್ತದೆ
  10 ಸೆಕೆಂಡುಗಳ ಮೌನದ ನಂತರ. ಆ timeout ಅನ್ನು ಸಂರಚಿಸಲಾಗುವುದಿಲ್ಲ.
- ನಂತರ `Auto` fallback ಆದಾಗ, `initialize` ವಿನಂತಿಗೆ timeout ಇರುವುದಿಲ್ಲ. ಆವರಿಸಿ
  ನಲ್ಲಿ startup ಅನ್ನು `tokio::time::timeout` ಎರಡೂ mode ಗಳಲ್ಲಿ.
- ಇದು `DiscoverResult`ಅಲ್ಲದ ಯಶಸ್ವಿ ಪ್ರತಿಕ್ರಿಯೆ, ಉದಾಹರಣೆಗೆ `{}`, ಎರಡೂ mode ಗಳನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ
  ಜೊತೆ `ExpectedInitResult`. ಪಾಠದ stdio ಪಟ್ಟಿಯು ಆ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು
  ಹಳೆಯದು ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ `Auto` ಪಾಠದ ಪ್ರಕಾರ fallback ಮಾಡಬಹುದಾದ ಸಂದರ್ಭದಲ್ಲೂ fallback ಮಾಡುವುದಿಲ್ಲ.
- HTTP ಮೂಲಕ, 401 ಅಥವಾ 403 transport ದೋಷವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ, ಆದ್ದರಿಂದ `Auto` downgrade
  ಮಾಡುವುದಿಲ್ಲ. `auth_challenge()` ಇದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `WWW-Authenticate` ಎರಡಕ್ಕೂ ಮೌಲ್ಯವನ್ನು,
  ಆದರೆ `is_authorization_required()` ಇದು `true` 401 ಕ್ಕಷ್ಟೇ.
- rmcp ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent` ಇದನ್ನು `outputSchema` ನಲ್ಲಿ
  client. ಅದನ್ನು ನೀವೇ validate ಮಾಡಿ, ಹೇಗೆಂದರೆ `try_tool` ಮಾಡುತ್ತದೆ.

## ಪರಿಶೀಲಿಸದ

- **ಇತರ ವೇದಿಕೆಗಳು.** ನಾವು ಪರೀಕ್ಷೆಗಳನ್ನು Windows ನಲ್ಲಿ ಮಾತ್ರ
  `x86_64-pc-windows-gnu` toolchain ಬಳಸಿ ನಡೆಸಿದೆವು. Linux, macOS ಮತ್ತು MSVC build ಗಳನ್ನು
  ಚಲಾಯಿಸಲಿಲ್ಲ.
- **Formatting ಮತ್ತು lint ಗಳು.** `rustfmt` ಮತ್ತು `clippy` validation toolchain ನಲ್ಲಿ ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿರಲಿಲ್ಲ, ಆದ್ದರಿಂದ
  ಮತ್ತು `cargo fmt --check` ಚಲಾಯಿಸಲಿಲ್ಲ. `cargo clippy` ಮತ್ತು
  ಚಲಾಯಿಸಲಿಲ್ಲ.
- **ಪರೀಕ್ಷಿಸದವು.** ಪರೀಕ್ಷೆಗಳು `-32022` retry,
  `-32020` ಅಥವಾ `-32021` probe ನಲ್ಲಿನ, MRTR `input_required` round ಗಳ, ಅಥವಾ
  Tasks extension ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. ಈ ಪಾಠದಲ್ಲಿನ ಯಾವುದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್ ಆ ಉತ್ತರಗಳನ್ನು ನೀಡುವುದಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->