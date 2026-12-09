# Old-peer exercise in Rust

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This Cargo project runs the lesson's old-peer/modern-peer exercise with the
official Rust SDK, `rmcp` 3.12.1. The tests start the frozen Python peers in
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), connect with each rmcp lifecycle mode, and record
every JSON-RPC message. They prove which revision ran, fail on a silent
downgrade, and report an unsupported feature differently from a failed one.
Read the [lesson](../../README.md) and the
[Rust migration card](../../cards/rust.md) first.

## Prerequisites

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). The crate pins
  `rmcp = "=3.12.1"`, and `Cargo.lock` is committed, so always pass
  `--locked`.
- Python 3.13 on `PATH` as `python`. The peers use only the standard library,
  so there's nothing to install. To use another interpreter, set the `PYTHON`
  environment variable to its path.

The HTTP tests use rmcp's reqwest transport without TLS, so the build doesn't
need a C compiler. On the Windows GNU toolchain, follow the
[Windows GNU toolchain notes](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
from lesson 17.

## Run the tests

From this folder:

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

`tests\selection.rs` takes about 13 seconds, because `Auto` waits 10 seconds
for a silent peer before it falls back. Every startup runs under a time limit,
so a broken peer fails a test instead of hanging it.

## What's in the project

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) has the helpers. They mirror
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` wraps any rmcp client transport and writes each message to a
    `Trace`, in the same `{"dir", "message"}` shape as the Python traces.
  - `connect` calls `serve_with_lifecycle` inside `tokio::time::timeout`.
  - `refuse_downgrade` fails unless rmcp selected 2026-07-28.
  - `prove_revision` and `require_modern` decide from the trace alone which
    revision ran.
  - `try_tool` and `try_resources` return `ok`, `unsupported`, or `failed`.
  - `check_output` checks `structuredContent` against the tool's
    `outputSchema`. It covers `type`, `properties`, `required`, and `items`,
    which is enough for this lesson's tool. Use a full JSON Schema validator
    in production.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) covers how `Discover` and `Auto`
  select a revision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) covers Streamable HTTP replies.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) covers unsupported and failed
  outcomes and the output schema.

The peers are:

| Peer | Behavior |
| --- | --- |
| `auth_error_peer.py` with `WEATHER_TOKEN=let-me-in` | Strict 2026-07-28 server. It refuses `initialize` with `-32022`. Without the token, `get_forecast` returns `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Frozen 2025-11-25 server with only the `tools` capability. `<reply>` sets how it answers `server/discover`. |
| `broken_peer.py --mode silent` | Reads requests and never answers. |
| `http_peer.py --discover-status <status>` | Frozen 2025-11-25 Streamable HTTP server that answers `server/discover` with `<status>`. |

## What each test proves

| Test | What it proves | Spec rule |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selects 2026-07-28. The wire is `server/discover`, `tools/list`, `tools/call`, with no `initialize`. `get_forecast` returns `structuredContent` that matches its `outputSchema`, and `require_modern` accepts the trace. | A dual-era client "**SHOULD** probe with `server/discover` before sending any other request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Against `-32601`, `-32602`, and `-32000`, `Discover` returns the peer's error after sending only `server/discover`. `Auto` sends `initialize` at 2025-11-25 and selects 2025-11-25, and `refuse_downgrade` catches it. A `{}` result stops both modes with `ExpectedInitResult`. Against the modern peer, `Auto` also selects 2026-07-28. | "The fallback **MUST NOT** be keyed to one specific error code" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). A modern-only client against a legacy server fails: "On stdio, clients **SHOULD** send `server/discover` first to fail deterministically; the client then surfaces an actionable error to the user" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Without `legacy_version`, the fallback `initialize` asks for 2026-07-28, the `ClientConfig` version. The legacy peer still answers 2025-11-25. | SDK behavior. See [the card](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | The trace guard rejects a 2025-11-25 trace even though the tool call worked. A failed `Discover` leaves an unproven trace, which the guard also rejects. | Same versioning rule: surface an actionable error, don't run on silently. |
| `silent_peers_are_bounded` | `Auto` falls back after 10 seconds of silence. `Discover` never returns on its own, so the caller's limit (3 seconds here) stops it. After `Auto` falls back, it waits on `initialize` with no limit of its own, so a dead peer is stopped only by the caller's limit (13 seconds here). | A peer that "does not respond within a reasonable timeout" is legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | A 401 or 403 on `server/discover` stops both modes, with the `WWW-Authenticate` challenge from `auth_challenge()`. Neither sends `initialize`. | 401 and 403 come from [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), not versioning, so they aren't era evidence (lesson policy). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp turns an empty 400 into `-32600`. `Discover` returns it; `Auto` falls back to 2025-11-25. | A dual-era client "**MAY** detect which era the server implements by attempting a modern request first. On `400 Bad Request`, the client **SHOULD** inspect the response body before falling back" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | The legacy peer has no `resources` capability and no `get_alerts` tool. Both are `unsupported`, and the wire has no `resources/list` and only one `tools/call`, for `get_forecast`. | Both parties **MUST** "Only use capabilities that were successfully negotiated" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Without the token, `get_forecast` returns `-32010`. The outcome is `failed`, the client stays on 2026-07-28, and nothing sends `initialize`, in both modes. | Only the probe decides the era. A failed call is a failure to investigate (lesson policy). |
| `a_guarded_discover_fails_both_modes` | When the peer refuses `server/discover` with `-32010`, `Discover` returns `-32010`. `Auto` treats it as legacy, sends `initialize`, and returns `LegacyFallbackFailed` with `-32010` and the strict peer's `-32022`. | Anything other than a recognized modern error "identifies a legacy server" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). The lesson's policy doesn't fall back on a permission error; in Rust, use `Discover` for that. |
| `output_that_breaks_the_schema_is_a_failure` | With `--bad-output`, rmcp's `call_tool` returns the bad `structuredContent` as a success. `try_tool` reports `failed`, in both eras. | "Servers **MUST** provide structured results that conform to this schema. Clients **SHOULD** validate structured results against this schema" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

The two unit tests in `src/lib.rs` check `check_output` and that
`prove_revision` flags a request without the 2026-07-28 `_meta` version.

## What rmcp does and doesn't do

We observed these behaviors in rmcp 3.12.1. Source lines are in the
[Rust migration card](../../cards/rust.md).

- `Discover` never falls back. It returns the peer's error, and it has no
  timeout of its own.
- `Auto` falls back on any JSON-RPC error to the probe except the modern
  errors `-32022`, `-32021`, and `-32020`. The tests show it for `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), and `-32010`. It also falls back after
  10 seconds of silence. That timeout isn't configurable.
- After `Auto` falls back, the `initialize` request has no timeout. Wrap
  startup in `tokio::time::timeout` in both modes.
- A success that isn't a `DiscoverResult`, such as `{}`, stops both modes
  with `ExpectedInitResult`. The lesson's stdio table rules that reply
  legacy, so `Auto` doesn't fall back where the lesson says it may.
- Over HTTP, a 401 or 403 stays a transport error, so `Auto` doesn't
  downgrade. `auth_challenge()` returns the `WWW-Authenticate` value for both,
  but `is_authorization_required()` is `true` only for 401.
- rmcp doesn't check `structuredContent` against `outputSchema` on the
  client. Validate it yourself, as `try_tool` does.

## UNVERIFIED

- **Other platforms.** We ran the tests only on Windows with the
  `x86_64-pc-windows-gnu` toolchain. Linux, macOS, and MSVC builds weren't
  run.
- **Formatting and lints.** `rustfmt` and `clippy` weren't installed in the
  validation toolchain, so `cargo fmt --check` and `cargo clippy` weren't
  run.
- **Not covered.** The tests don't exercise a `-32022` retry,
  `-32020` or `-32021` on the probe, MRTR `input_required` rounds, or the
  Tasks extension. No frozen peer in this lesson produces those replies.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->