# Rust ਵਿੱਚ ਪੁਰਾਣੇ-ਪੀਅਰ ਦੀ ਜਾਂਚ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ Cargo ਪ੍ਰੋਜੈਕਟ ਪਾਠ ਦੇ ਪੁਰਾਣੇ-ਪੀਅਰ/ਆਧੁਨਿਕ-ਪੀਅਰ ਅਭਿਆਸ ਨੂੰ
ਅਧਿਕਾਰਤ Rust SDK, `rmcp` 3.12.1 ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ। ਟੈਸਟ ਜਮੇ ਹੋਏ Python ਪੀਅਰਾਂ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), ਹਰ rmcp ਲਾਈਫ਼ਸਾਈਕਲ ਮੋਡ ਨਾਲ ਜੁੜਦੇ ਹਨ, ਅਤੇ ਦਰਜ ਕਰਦੇ ਹਨ
ਹਰ JSON-RPC ਸੁਨੇਹਾ। ਇਹ ਸਾਬਤ ਕਰਦੇ ਹਨ ਕਿ ਕਿਹੜਾ ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ, ਚੁੱਪਚਾਪ
ਪੁਰਾਣੇ ਵਰਜਨ ਵੱਲ ਜਾਣ 'ਤੇ ਅਸਫਲ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਕਿਸੇ ਅਸਮਰਥਿਤ ਵਿਸ਼ੇਸ਼ਤਾ ਨੂੰ ਅਸਫਲਤਾ ਤੋਂ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਦੱਸਦੇ ਹਨ।
ਪਹਿਲਾਂ ਪੜ੍ਹੋ [ਪਾਠ](../../README.md) ਅਤੇ
[Rust ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ](../../cards/rust.md) ।

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

- Rust 1.100.1 (ਐਡੀਸ਼ਨ 2024, `rust-version = "1.100"`)। ਕ੍ਰੇਟ ਵਿੱਚ ਪਿੰਨ ਕੀਤਾ ਗਿਆ ਹੈ
  `rmcp = "=3.12.1"`, ਅਤੇ `Cargo.lock` ਕਮਿਟ ਕੀਤਾ ਹੋਇਆ ਹੈ, ਇਸ ਲਈ ਹਮੇਸ਼ਾ ਦਿਓ
  `--locked`.
- Python 3.13 ਨੂੰ `PATH` ਦੇ ਤੌਰ 'ਤੇ `python`। ਪੀਅਰ ਸਿਰਫ਼ ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ,
  ਇਸ ਲਈ ਕੁਝ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ। ਹੋਰ ਇੰਟਰਪ੍ਰੀਟਰ ਵਰਤਣ ਲਈ ਇਹ ਸੈੱਟ ਕਰੋ `PYTHON`
  ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਨੂੰ ਉਸਦੇ ਪਾਥ 'ਤੇ।

HTTP ਟੈਸਟ TLS ਤੋਂ ਬਿਨਾਂ rmcp ਦਾ reqwest ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਬਿਲਡ ਨੂੰ
C ਕੰਪਾਈਲਰ ਦੀ ਲੋੜ ਨਹੀਂ। Windows GNU ਟੂਲਚੇਨ ਲਈ, ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
[Windows GNU ਟੂਲਚੇਨ ਨੋਟਸ](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
ਪਾਠ 17 ਵਿੱਚੋਂ।

## ਟੈਸਟ ਚਲਾਓ

ਇਸ ਫੋਲਡਰ ਤੋਂ:

```powershell
cargo test --locked
```

ਹਰ ਟੈਸਟ ਬਾਈਨਰੀ ਲਈ ਇੱਕ, ਕੁੱਲ ਚਾਰ ਨਤੀਜਾ ਲਾਈਨਾਂ ਦੀ ਉਮੀਦ ਕਰੋ:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ਨੂੰ ਲਗਭਗ 13 ਸਕਿੰਟ ਲੱਗਦੇ ਹਨ, ਕਿਉਂਕਿ `Auto` 10 ਸਕਿੰਟ ਉਡੀਕ ਕਰਦਾ ਹੈ
ਚੁੱਪ ਪੀਅਰ ਲਈ, ਫਿਰ ਹੀ ਇਹ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। ਹਰ ਸ਼ੁਰੂਆਤ ਸਮਾਂ-ਸੀਮਾ ਅੰਦਰ ਚੱਲਦੀ ਹੈ,
ਇਸ ਲਈ ਖਰਾਬ ਪੀਅਰ ਟੈਸਟ ਨੂੰ ਅਟਕਾਉਣ ਦੀ ਬਜਾਏ ਅਸਫਲ ਕਰਦਾ ਹੈ।

## ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਕੀ ਹੈ

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) ਵਿੱਚ ਸਹਾਇਕ ਫੰਕਸ਼ਨ ਹਨ। ਇਹ ਨਕਲ ਕਰਦੇ ਹਨ
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ਕਿਸੇ ਵੀ rmcp ਕਲਾਇੰਟ ਟ੍ਰਾਂਸਪੋਰਟ ਨੂੰ ਲਪੇਟਦਾ ਹੈ ਅਤੇ ਹਰ ਸੁਨੇਹਾ ਇੱਕ
    `Trace`ਵਿੱਚ ਲਿਖਦਾ ਹੈ, ਉਸੇ `{"dir", "message"}` ਰੂਪ ਵਿੱਚ ਜਿਸ ਵਿੱਚ Python ਟ੍ਰੇਸ ਹਨ।
  - `connect` ਕਾਲ ਕਰਦਾ ਹੈ `serve_with_lifecycle` ਦੇ ਅੰਦਰ `tokio::time::timeout`.
  - `refuse_downgrade` ਅਸਫਲ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਤੱਕ rmcp 2026-07-28 ਨਹੀਂ ਚੁਣਦਾ।
  - `prove_revision` ਅਤੇ `require_modern` ਸਿਰਫ਼ ਟ੍ਰੇਸ ਤੋਂ ਤੈਅ ਕਰਦੇ ਹਨ ਕਿ ਕਿਹੜਾ
    ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ।
  - `try_tool` ਅਤੇ `try_resources` ਵਾਪਸ ਕਰਦੇ ਹਨ `ok`, `unsupported`, ਜਾਂ `failed`.
  - `check_output` ਜਾਂਚਦਾ ਹੈ `structuredContent` ਟੂਲ ਦੇ
    `outputSchema`ਦੇ ਮੁਕਾਬਲੇ। ਇਹ ਸਮੇਟਦਾ ਹੈ `type`, `properties`, `required`, ਅਤੇ `items`,
    ਜੋ ਇਸ ਪਾਠ ਦੇ ਟੂਲ ਲਈ ਕਾਫ਼ੀ ਹੈ। ਉਤਪਾਦਨ ਵਿੱਚ ਪੂਰਾ JSON Schema ਵੈਲੀਡੇਟਰ
    ਵਰਤੋ।
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ਦੱਸਦਾ ਹੈ ਕਿ ਕਿਵੇਂ `Discover` ਅਤੇ `Auto`
  ਰਿਵਿਜ਼ਨ ਚੁਣਦੇ ਹਨ।
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP ਜਵਾਬਾਂ ਨੂੰ ਸਮੇਟਦਾ ਹੈ।
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ਅਸਮਰਥਿਤ ਅਤੇ ਅਸਫਲ
  ਨਤੀਜਿਆਂ ਅਤੇ ਆਉਟਪੁੱਟ ਸਕੀਮਾ ਨੂੰ ਸਮੇਟਦਾ ਹੈ।

ਪੀਅਰ ਇਹ ਹਨ:

| ਪੀਅਰ | ਵਿਹਾਰ |
| --- | --- |
| `auth_error_peer.py` ਦੇ ਨਾਲ `WEATHER_TOKEN=let-me-in` | ਸਖ਼ਤ 2026-07-28 ਸਰਵਰ। ਇਹ ਇਨਕਾਰ ਕਰਦਾ ਹੈ `initialize` ਦੇ ਨਾਲ `-32022`। ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ, `get_forecast` ਵਾਪਸ ਕਰਦਾ ਹੈ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | ਜਮਾ ਕੀਤਾ ਹੋਇਆ 2025-11-25 ਸਰਵਰ, ਜਿਸ ਵਿੱਚ ਸਿਰਫ਼ `tools` ਸਮਰੱਥਾ ਹੈ। `<reply>` ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਇਹ ਕਿਵੇਂ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover`. |
| `broken_peer.py --mode silent` | ਬੇਨਤੀਆਂ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਕਦੇ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ। |
| `http_peer.py --discover-status <status>` | ਜਮਾ ਕੀਤਾ ਹੋਇਆ 2025-11-25 Streamable HTTP ਸਰਵਰ, ਜੋ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover` ਦੇ ਨਾਲ `<status>`. |

## ਹਰ ਟੈਸਟ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ

| ਟੈਸਟ | ਇਹ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ | ਵਿਸ਼ੇਸ਼ਤਾ ਦਾ ਨਿਯਮ |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 ਚੁਣਦਾ ਹੈ। ਵਾਇਰ 'ਤੇ `server/discover`, `tools/list`, `tools/call`ਹੈ, ਬਿਨਾਂ `initialize`. `get_forecast` ਵਾਪਸ ਕਰਦਾ ਹੈ `structuredContent` ਜੋ ਇਸਦੇ `outputSchema`ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਅਤੇ `require_modern` ਟ੍ਰੇਸ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ। | ਦੋਹਾਂ ਯੁੱਗਾਂ ਦਾ ਕਲਾਇੰਟ "**ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਨਾਲ ਜਾਂਚ ਕਰਨੀ `server/discover` ਕੋਈ ਹੋਰ ਬੇਨਤੀ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | ਦੇ ਮੁਕਾਬਲੇ `-32601`, `-32602`, ਅਤੇ `-32000`, `Discover` ਸਿਰਫ਼ `server/discover`. `Auto` ਭੇਜਣ ਤੋਂ ਬਾਅਦ ਪੀਅਰ ਦੀ ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ `initialize` 2025-11-25 'ਤੇ ਭੇਜਦਾ ਹੈ ਅਤੇ 2025-11-25 ਚੁਣਦਾ ਹੈ, ਅਤੇ `refuse_downgrade` ਇਸ ਨੂੰ ਪਕੜ ਲੈਂਦਾ ਹੈ। ਇੱਕ `{}` ਨਤੀਜਾ ਦੋਹਾਂ ਮੋਡਾਂ ਨੂੰ ਇਸ ਨਾਲ ਰੋਕਦਾ ਹੈ `ExpectedInitResult`। ਆਧੁਨਿਕ ਪੀਅਰ ਦੇ ਮੁਕਾਬਲੇ, `Auto` 2026-07-28 ਵੀ ਚੁਣਦਾ ਹੈ। | "ਫਾਲਬੈਕ **ਨਹੀਂ** ਕਿਸੇ ਇੱਕ ਖ਼ਾਸ ਗਲਤੀ ਕੋਡ 'ਤੇ ਨਿਰਭਰ ਹੋਣਾ ਚਾਹੀਦਾ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। ਪੁਰਾਣੇ ਸਰਵਰ ਦੇ ਮੁਕਾਬਲੇ ਆਧੁਨਿਕ-ਮਾਤਰ ਕਲਾਇੰਟ ਅਸਫਲ ਹੁੰਦਾ ਹੈ: "stdio 'ਤੇ, ਕਲਾਇੰਟਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ** ਪਹਿਲਾਂ ਭੇਜਣਾ `server/discover` ਤਾਂ ਜੋ ਨਿਰਧਾਰਤ ਤਰੀਕੇ ਨਾਲ ਅਸਫਲ ਹੋਵੇ; ਫਿਰ ਕਲਾਇੰਟ ਵਰਤੋਂਕਾਰ ਨੂੰ ਕਾਰਵਾਈਯੋਗ ਗਲਤੀ ਦਿਖਾਉਂਦਾ ਹੈ" ([ਵਰਜਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ਦੇ ਬਿਨਾਂ `legacy_version`, ਫਾਲਬੈਕ `initialize` 2026-07-28 ਮੰਗਦਾ ਹੈ, ਜੋ `ClientConfig` ਵਰਜਨ ਹੈ। ਪੁਰਾਣਾ ਪੀਅਰ ਫਿਰ ਵੀ 2025-11-25 ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। | SDK ਦਾ ਵਿਹਾਰ। ਵੇਖੋ [ਕਾਰਡ](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | ਟ੍ਰੇਸ ਗਾਰਡ 2025-11-25 ਵਾਲੀ ਟ੍ਰੇਸ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ, ਭਾਵੇਂ ਟੂਲ ਕਾਲ ਸਫਲ ਰਹੀ ਹੋਵੇ। ਇੱਕ ਅਸਫਲ `Discover` ਅਪ੍ਰਮਾਣਿਤ ਟ੍ਰੇਸ ਛੱਡ ਜਾਂਦੀ ਹੈ, ਜਿਸਨੂੰ ਗਾਰਡ ਵੀ ਰੱਦ ਕਰਦਾ ਹੈ। | ਵਰਜਨਿੰਗ ਦਾ ਇਹੀ ਨਿਯਮ: ਕਾਰਵਾਈਯੋਗ ਗਲਤੀ ਦਿਖਾਓ, ਚੁੱਪਚਾਪ ਨਾ ਚਲਾਓ। |
| `silent_peers_are_bounded` | `Auto` 10 ਸਕਿੰਟ ਦੀ ਚੁੱਪ ਤੋਂ ਬਾਅਦ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। `Discover` ਆਪਣੇ ਆਪ ਕਦੇ ਵਾਪਸ ਨਹੀਂ ਆਉਂਦਾ, ਇਸ ਲਈ ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਸਮਾਂ-ਸੀਮਾ (ਇੱਥੇ 3 ਸਕਿੰਟ) ਇਸਨੂੰ ਰੋਕਦੀ ਹੈ। ਫਾਲਬੈਕ ਤੋਂ ਬਾਅਦ, `Auto` ਇਸ 'ਤੇ ਉਡੀਕ ਕਰਦਾ ਹੈ `initialize` ਜਿਸਦੀ ਆਪਣੀ ਕੋਈ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ, ਇਸ ਲਈ ਮਰੇ ਹੋਏ ਪੀਅਰ ਨੂੰ ਸਿਰਫ਼ ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਹੀ ਰੋਕਦੀ ਹੈ (ਇੱਥੇ 13 ਸਕਿੰਟ). | ਜੋ ਪੀਅਰ "ਵਾਜਬ ਸਮਾਂ-ਸੀਮਾ ਅੰਦਰ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ" ਉਹ ਪੁਰਾਣਾ ਹੈ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 'ਤੇ 401 ਜਾਂ 403 `server/discover` ਦੋਹਾਂ ਮੋਡਾਂ ਨੂੰ ਰੋਕਦਾ ਹੈ, ਅਤੇ `WWW-Authenticate` ਚੁਣੌਤੀ `auth_challenge()`। ਕੋਈ ਵੀ `initialize`. | 401 ਅਤੇ 403 [ਅਧਿਕਾਰ-ਜਾਂਚ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ਤੋਂ ਆਉਂਦੇ ਹਨ, ਵਰਜਨਿੰਗ ਤੋਂ ਨਹੀਂ, ਇਸ ਲਈ ਇਹ ਯੁੱਗ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹਨ (ਪਾਠ ਦੀ ਨੀਤੀ). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ਖਾਲੀ 400 ਨੂੰ `-32600`. `Discover` ਵਾਪਸ ਕਰਦਾ ਹੈ; `Auto` 2025-11-25 'ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। | ਦੋਹਾਂ ਯੁੱਗਾਂ ਦਾ ਕਲਾਇੰਟ "**ਕਰ ਸਕਦਾ ਹੈ** ਪਹਿਲਾਂ ਆਧੁਨਿਕ ਬੇਨਤੀ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਕੇ ਪਤਾ ਲਗਾਉਣਾ ਕਿ ਸਰਵਰ ਕਿਹੜਾ ਯੁੱਗ ਲਾਗੂ ਕਰਦਾ ਹੈ। `400 Bad Request`'ਤੇ, ਕਲਾਇੰਟ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ** ਫਾਲਬੈਕ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬ ਦਾ ਬਾਡੀ ਜਾਂਚਣਾ" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | ਪੁਰਾਣੇ ਪੀਅਰ ਕੋਲ `resources` ਸਮਰੱਥਾ ਨਹੀਂ ਅਤੇ `get_alerts` ਟੂਲ ਨਹੀਂ। ਦੋਵੇਂ `unsupported`ਹਨ, ਅਤੇ ਵਾਇਰ 'ਤੇ `resources/list` ਨਹੀਂ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਇੱਕ `tools/call`ਹੈ, ਲਈ `get_forecast`. | ਦੋਵੇਂ ਧਿਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ** "ਸਿਰਫ਼ ਉਹੀ ਸਮਰੱਥਾਵਾਂ ਵਰਤੋ ਜਿਨ੍ਹਾਂ ਬਾਰੇ ਸਫਲਤਾਪੂਰਵਕ ਸਹਿਮਤੀ ਹੋਈ ਹੋਵੇ" ([2025-11-25 ਲਾਈਫ਼ਸਾਈਕਲ](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ, `get_forecast` ਵਾਪਸ ਕਰਦਾ ਹੈ `-32010`। ਨਤੀਜਾ `failed`ਹੈ, ਕਲਾਇੰਟ 2026-07-28 'ਤੇ ਹੀ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਕੋਈ ਵੀ `initialize`ਦੋਹਾਂ ਮੋਡਾਂ ਵਿੱਚ ਨਹੀਂ ਭੇਜਦਾ। | ਯੁੱਗ ਦਾ ਫੈਸਲਾ ਸਿਰਫ਼ ਜਾਂਚ ਕਰਦੀ ਹੈ। ਅਸਫਲ ਕਾਲ, ਜਾਂਚ ਨਾ ਹੋਣ ਦੀ ਅਸਫਲਤਾ ਹੈ (ਪਾਠ ਦੀ ਨੀਤੀ). |
| `a_guarded_discover_fails_both_modes` | ਜਦੋਂ ਪੀਅਰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ `server/discover` ਦੇ ਨਾਲ `-32010`, `Discover` ਵਾਪਸ ਕਰਦਾ ਹੈ `-32010`. `Auto` ਇਸਨੂੰ ਪੁਰਾਣਾ ਮੰਨਦਾ ਹੈ, ਭੇਜਦਾ ਹੈ `initialize`, ਅਤੇ ਵਾਪਸ ਕਰਦਾ ਹੈ `LegacyFallbackFailed` ਦੇ ਨਾਲ `-32010` ਅਤੇ ਸਖ਼ਤ ਪੀਅਰ ਦਾ `-32022`. | ਪਛਾਣੀ ਗਈ ਆਧੁਨਿਕ ਗਲਤੀ ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਕੁਝ ਵੀ "ਪੁਰਾਣੇ ਸਰਵਰ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ" ([ਵਰਜਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))। ਪਾਠ ਦੀ ਨੀਤੀ ਅਧਿਕਾਰ-ਗਲਤੀ 'ਤੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦੀ; Rust ਵਿੱਚ ਇਸ ਲਈ ਵਰਤੋ `Discover` । |
| `output_that_breaks_the_schema_is_a_failure` | ਦੇ ਨਾਲ `--bad-output`, rmcp ਦਾ `call_tool` ਖ਼ਰਾਬ `structuredContent` ਨੂੰ ਸਫਲਤਾ ਵਜੋਂ ਵਾਪਸ ਕਰਦਾ ਹੈ। `try_tool` ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `failed`, ਦੋਹਾਂ ਯੁੱਗਾਂ ਵਿੱਚ। | "ਸਰਵਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ** ਇਸ ਸਕੀਮਾ ਦੇ ਅਨੁਕੂਲ ਸੰਰਚਿਤ ਨਤੀਜੇ ਦੇਣੇ। ਕਲਾਇੰਟਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ** ਇਸ ਸਕੀਮਾ ਦੇ ਮੁਕਾਬਲੇ ਸੰਰਚਿਤ ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕਰਨੀ" ([ਟੂਲ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ਵਿੱਚ ਦੋ ਯੂਨਿਟ ਟੈਸਟ `src/lib.rs` ਜਾਂਚਦੇ ਹਨ `check_output` ਅਤੇ ਇਹ ਕਿ
`prove_revision` 2026-07-28 `_meta` ਵਰਜਨ ਤੋਂ ਬਿਨਾਂ ਬੇਨਤੀ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕਰਦਾ ਹੈ।

## rmcp ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕੀ ਨਹੀਂ

ਅਸੀਂ ਇਹ ਵਿਹਾਰ rmcp 3.12.1 ਵਿੱਚ ਵੇਖੇ। ਸਰੋਤ ਦੀਆਂ ਲਾਈਨਾਂ ਇੱਥੇ ਹਨ
[Rust ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ](../../cards/rust.md).

- `Discover` ਕਦੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ। ਇਹ ਪੀਅਰ ਦੀ ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਦੀ ਆਪਣੀ
  ਕੋਈ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ।
- `Auto` ਆਧੁਨਿਕ
  ਗਲਤੀਆਂ ਤੋਂ ਇਲਾਵਾ, ਜਾਂਚ ਲਈ ਆਈ ਕਿਸੇ ਵੀ JSON-RPC ਗਲਤੀ 'ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ `-32022`, `-32021`, ਅਤੇ `-32020`। ਟੈਸਟ HTTP ਲਈ ਇਹ ਦਿਖਾਉਂਦੇ ਹਨ `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), ਅਤੇ `-32010`। ਇਹ ਫਾਲਬੈਕ ਵੀ ਕਰਦਾ ਹੈ
  10 ਸਕਿੰਟ ਦੀ ਚੁੱਪ ਤੋਂ ਬਾਅਦ। ਇਸ ਸਮਾਂ-ਸੀਮਾ ਨੂੰ ਸੰਰਚਿਤ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।
- ਦੇ ਬਾਅਦ `Auto` ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ, `initialize` ਬੇਨਤੀ ਦੀ ਕੋਈ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ ਹੁੰਦੀ। ਲਪੇਟੋ
  ਸ਼ੁਰੂਆਤ ਨੂੰ `tokio::time::timeout` ਦੋਹਾਂ ਮੋਡਾਂ ਵਿੱਚ।
- ਅਜਿਹੀ ਸਫਲਤਾ ਜੋ `DiscoverResult`ਨਾ ਹੋਵੇ, ਜਿਵੇਂ `{}`, ਦੋਹਾਂ ਮੋਡਾਂ ਨੂੰ ਰੋਕਦੀ ਹੈ
  ਦੇ ਨਾਲ `ExpectedInitResult`। ਪਾਠ ਦੀ stdio ਸਾਰਣੀ ਉਸ ਜਵਾਬ ਨੂੰ
  ਪੁਰਾਣਾ ਮੰਨਦੀ ਹੈ, ਇਸ ਲਈ `Auto` ਉੱਥੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ ਜਿੱਥੇ ਪਾਠ ਮੁਤਾਬਕ ਇਹ ਕਰ ਸਕਦਾ ਹੈ।
- HTTP ਉੱਤੇ, 401 ਜਾਂ 403 ਟ੍ਰਾਂਸਪੋਰਟ ਗਲਤੀ ਹੀ ਰਹਿੰਦੀ ਹੈ, ਇਸ ਲਈ `Auto` ਪੁਰਾਣੇ ਵਰਜਨ ਵੱਲ
  ਨਹੀਂ ਜਾਂਦਾ। `auth_challenge()` ਵਾਪਸ ਕਰਦਾ ਹੈ `WWW-Authenticate` ਦੋਹਾਂ ਲਈ ਮੁੱਲ,
  ਪਰ `is_authorization_required()` ਸਿਰਫ਼ 401 ਲਈ `true` ਹੈ।
- rmcp ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `structuredContent` ਦੇ ਮੁਕਾਬਲੇ `outputSchema` 'ਤੇ
  ਕਲਾਇੰਟ। ਇਸਦੀ ਜਾਂਚ ਖੁਦ ਕਰੋ, ਜਿਵੇਂ `try_tool` ਕਰਦਾ ਹੈ।

## ਗੈਰ-ਪੜਤਾਲਿਆ

- **ਹੋਰ ਪਲੇਟਫਾਰਮ.** ਅਸੀਂ ਟੈਸਟ ਸਿਰਫ਼ Windows ਉੱਤੇ
  `x86_64-pc-windows-gnu` ਟੂਲਚੇਨ ਨਾਲ ਚਲਾਏ। Linux, macOS ਅਤੇ MSVC ਬਿਲਡ
  ਨਹੀਂ ਚਲਾਏ ਗਏ।
- **ਫਾਰਮੈਟਿੰਗ ਅਤੇ ਲਿੰਟ.** `rustfmt` ਅਤੇ `clippy` ਪੜਤਾਲ ਵਾਲੀ ਟੂਲਚੇਨ ਵਿੱਚ ਇੰਸਟਾਲ ਨਹੀਂ ਸਨ, ਇਸ ਲਈ
  ਅਤੇ `cargo fmt --check` ਨਹੀਂ `cargo clippy` ਸਨ
  ਚਲਾਏ ਗਏ।
- **ਸ਼ਾਮਲ ਨਹੀਂ.** ਟੈਸਟ ਕਿਸੇ `-32022` ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਨੂੰ
  `-32020` ਜਾਂ `-32021` ਜਾਂਚ ਦੌਰਾਨ MRTR `input_required` ਰਾਊਂਡਾਂ, ਜਾਂ
  Tasks ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਨਹੀਂ ਪਰਖਦੇ। ਇਸ ਪਾਠ ਵਿੱਚ ਕੋਈ ਵੀ ਜਮਾ ਕੀਤਾ ਪੀਅਰ ਇਹ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->