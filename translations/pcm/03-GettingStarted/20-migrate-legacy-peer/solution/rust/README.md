# Exercise for old peer for Rust

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis Cargo project dey run di lesson old-peer/modern-peer exercise wit di
official Rust SDK, `rmcp` 3.12.1. Di tests dey start di frozen Python peers inside
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), connect wit each rmcp lifecycle mode, and record
every JSON-RPC message. Dem dey prove which revision run, fail if peer no talk,
downgrade, and report unsupported feature different from failed one.
Read di [lesson](../../README.md) and di
[Rust migration card](../../cards/rust.md) first.

## Wetín you need before you start

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Di crate pin
  `rmcp = "=3.12.1"`, and `Cargo.lock` dey committed, so always pass
  `--locked`.
- Python 3.13 for `PATH` as `python`. Di peers dey use standard library only,
  so you no need install anything. To use another interpreter, set di `PYTHON`
  environment variable to di path wey e dey.

Di HTTP tests dey use rmcp reqwest transport without TLS, so di build no
need C compiler. For Windows GNU toolchain, follow di
[Windows GNU toolchain notes](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
from lesson 17.

## Run di tests

From dis folder:

```powershell
cargo test --locked
```

Expect four result lines, one for each test binary:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` dey take about 13 seconds, because `Auto` dey wait 10 seconds
for peer wey no talk before e fall back. Every startup dey run under time limit,
so broken peer go make test fail instead of make am hang.

## Wetin dey inside di project

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) get di helpers. Dem dey mirror
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` dey wrap any rmcp client transport and write each message to
    `Trace`, for di same `{"dir", "message"}` shape as di Python traces.
  - `connect` dey call `serve_with_lifecycle` inside `tokio::time::timeout`.
  - `refuse_downgrade` dey fail unless rmcp select 2026-07-28.
  - `prove_revision` and `require_modern` dey decide from di trace alone which
    revision run.
  - `try_tool` and `try_resources` dey return `ok`, `unsupported`, or `failed`.
  - `check_output` dey check `structuredContent` against di tool
    `outputSchema`. E cover `type`, `properties`, `required`, and `items`,
    wey dey enough for di tool for dis lesson. Use full JSON Schema validator
    for production.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) dey cover how `Discover` and `Auto`
  dey select revision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) dey cover Streamable HTTP replies.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) dey cover unsupported and failed
  outcomes and di output schema.

Di peers na:

| Peer | Behavior |
| --- | --- |
| `auth_error_peer.py` wit `WEATHER_TOKEN=let-me-in` | Strict 2026-07-28 server. E dey refuse `initialize` wit `-32022`. If token no dey, `get_forecast` dey return `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Frozen 2025-11-25 server wey get only di `tools` capability. `<reply>` dey set how e go answer `server/discover`. |
| `broken_peer.py --mode silent` | Dey read requests and e no dey answer. |
| `http_peer.py --discover-status <status>` | Frozen 2025-11-25 Streamable HTTP server wey dey answer `server/discover` wit `<status>`. |

## Wetin each test dey prove

| Test | Wetin e dey prove | Spec rule |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` dey select 2026-07-28. Di wire na `server/discover`, `tools/list`, `tools/call`, wey no get `initialize`. `get_forecast` dey return `structuredContent` wey match im `outputSchema`, and `require_modern` dey accept di trace. | A client wey fit use both eras "**SHOULD** probe wit `server/discover` before e send any other request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Against `-32601`, `-32602`, and `-32000`, `Discover` dey return di peer error after e send only `server/discover`. `Auto` dey send `initialize` for 2025-11-25 and dey select 2025-11-25, and `refuse_downgrade` dey catch am. A `{}` result dey stop both modes wit `ExpectedInitResult`. Against modern peer, `Auto` dey also select 2026-07-28. | "Di fallback **MUST NOT** depend on one specific error code" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Modern-only client against legacy server go fail: "For stdio, clients **SHOULD** send `server/discover` first so e go fail for sure; di client go then show user an error wey fit help" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Without `legacy_version`, di fallback `initialize` dey ask for 2026-07-28, di `ClientConfig` version. Di legacy peer still dey answer 2025-11-25. | SDK behavior. See [di card](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Di trace guard dey reject 2025-11-25 trace even though di tool call work. A failed `Discover` dey leave trace wey no get proof, and di guard dey reject am too. | Same versioning rule: show an error wey fit help, no run silently. |
| `silent_peers_are_bounded` | `Auto` dey fall back after 10 seconds wey nobody talk. `Discover` no dey return by itself, so di caller time limit (3 seconds for dis example) dey stop am. After `Auto` dey fall back, e dey wait for `initialize` wey no get im own time limit, so only caller time limit fit stop peer wey don die (13 seconds for dis example). | Peer wey "no respond inside reasonable timeout" na legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | A 401 or 403 for `server/discover` dey stop both modes, wit di `WWW-Authenticate` challenge from `auth_challenge()`. Neither one dey send `initialize`. | 401 and 403 dey come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no be versioning, so dem no be proof of era (lesson policy). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp dey change empty 400 to `-32600`. `Discover` dey return am; `Auto` dey fall back to 2025-11-25. | A client wey fit use both eras "**MAY** find out which era di server dey use by trying modern request first. For `400 Bad Request`, di client **SHOULD** check di response body before e fall back" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Di legacy peer no get `resources` capability and no `get_alerts` tool. Both no dey `unsupported`, and di wire no get `resources/list` and e get only one `tools/call`, for `get_forecast`. | Both sides **MUST** "Use only capabilities wey both sides negotiate successfully" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | If token no dey, `get_forecast` dey return `-32010`. Di outcome na `failed`, di client dey stay for 2026-07-28, and nothing dey send `initialize`, for both modes. | Na only di probe dey decide di era. If call fail, investigation no complete (lesson policy). |
| `a_guarded_discover_fails_both_modes` | When peer refuse `server/discover` wit `-32010`, `Discover` dey return `-32010`. `Auto` dey treat am as legacy, dey send `initialize`, and dey return `LegacyFallbackFailed` wit `-32010` and di strict peer `-32022`. | Anything apart from recognized modern error "show say na legacy server" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Di lesson policy no dey fall back for permission error; for Rust, use `Discover` for dat one. |
| `output_that_breaks_the_schema_is_a_failure` | With `--bad-output`, rmcp `call_tool` dey return di bad `structuredContent` as success. `try_tool` dey report `failed`, for both eras. | "Servers **MUST** provide structured results wey follow dis schema. Clients **SHOULD** check structured results against dis schema" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Di two unit tests inside `src/lib.rs` dey check `check_output` and say
`prove_revision` dey flag request wey no get 2026-07-28 `_meta` version.

## Wetin rmcp dey do and wetin e no dey do

We observe dis behavior for rmcp 3.12.1. You fit see source lines for di
[Rust migration card](../../cards/rust.md).

- `Discover` no dey fall back. E dey return di peer error, and e no get im own
  timeout.
- `Auto` dey fall back on any JSON-RPC error for di probe, except modern
  errors `-32022`, `-32021`, and `-32020`. Di tests show am for `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), and `-32010`. E still dey fall back after
  10 seconds wey nobody talk. You no fit configure dat timeout.
- After `Auto` dey fall back, di `initialize` request no get timeout. Wrap
  startup inside `tokio::time::timeout` for both modes.
- Success wey no be `DiscoverResult`, like `{}`, dey stop both modes
  wit `ExpectedInitResult`. Di lesson stdio table dey count dat reply as
  legacy, so `Auto` no dey fall back for di case wey lesson say e fit.
- For HTTP, 401 or 403 dey stay transport error, so `Auto` no dey
  downgrade. `auth_challenge()` dey return di `WWW-Authenticate` value for both,
  but `is_authorization_required()` na `true` only for 401.
- rmcp no dey check `structuredContent` against `outputSchema` for di
  client. Check am yourself, as `try_tool` dey do.

## UNVERIFIED

- **Other platforms.** We run di tests only for Windows wit di
  `x86_64-pc-windows-gnu` toolchain. We no
  run Linux, macOS, and MSVC builds.
- **Formatting and lints.** `rustfmt` and `clippy` no dey installed for di
  validation toolchain, so `cargo fmt --check` and `cargo clippy` no
  run.
- **Wetin dis no cover.** Di tests no dey test `-32022` retry,
  `-32020` or `-32021` for di probe, MRTR `input_required` rounds, or di
  Tasks extension. No frozen peer for dis lesson dey produce those replies.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->