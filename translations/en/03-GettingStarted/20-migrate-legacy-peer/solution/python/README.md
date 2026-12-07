# Migrate a November peer in Python

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Probe frozen old and new MCP peers, fall back to 2025-11-25 only when you allow
it, and prove from the wire which revision ran. Read the
[lesson overview](../../README.md) first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead. The only
pin is MCP SDK 2.3.0. The tests also use `jsonschema`, which the SDK already
depends on. To run them with pytest, install `"pytest>=9.2.0,<10"` too.

## What's in this folder

| File | Role |
| --- | --- |
| `modern_peer.py` | The migrated server. `MCPServer` from SDK 2.3.0 serves 2026-07-28 and still accepts an `initialize` handshake. |
| `legacy_peer.py` | A frozen 2025-11-25 server. `--discover-error` picks how it answers `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, or `silent`. |
| `broken_peer.py` | A peer that never answers (`--mode silent`) or writes non-JSON (`--mode garbage`). |
| `auth_error_peer.py` | A strict 2026-07-28 peer that refuses calls with -32010 unless `WEATHER_TOKEN=let-me-in` is set. `--guard-discover` also refuses the probe. |
| `http_peer.py` | A local Streamable HTTP peer that answers the probe with 401, 403, or an empty 400. Tests only. |
| `frozen_wire.py` | Standard-library JSON-RPC helpers for the frozen peers. They don't import the SDK, so an upgrade can't change their bytes. |
| `probe_client.py` | The client: a recording transport, the fallback policy, and `prove_revision`. |
| `observe_learn.py` | Optional, explicit `--live` observation of the public Learn endpoint: discovery or an independently selected legacy catalog listing, never a tool call. |
| `traces/*.jsonl` | Committed before, after, and fallback traces. |
| `test_migration.py` | 25 offline tests, including the interpretation of dated remote evidence. |

## Run

Try each peer. The default probe timeout is 10 seconds, because a cold
`MCPServer` can take a few seconds to start.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Expected output, in order:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

The second and fourth commands exit with code 1. Add `--trace my-run.jsonl` to
any command to keep its JSON Lines trace.

To rewrite the committed traces, run `python -W error probe_client.py --record-traces`.
The output is byte-stable, so `git diff traces` stays empty unless the SDK or a
peer changes what goes on the wire.

The optional [remote observation](../../remote-observations/README.md) contrasts
the frozen peers with a dated public endpoint. Its network commands require
`--live`; none of the tests below contacts that service.

## Verify

```powershell
python -W error -m unittest -v test_migration
```

Or, with pytest installed, `python -m pytest -q`. Expect
`Ran 25 tests` and `OK`. The
suite takes about 20–60 seconds, mostly starting peer processes. Every peer
runs locally, so it needs no network. Tests that wait for a silent peer use a
0.5-second timeout that the test passes in, and nothing sleeps.

| Test | What it proves |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` selects 2026-07-28, and the only request before tool use is `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) A recognized `-32022` with `data.supported` retries once at a mutual version and never sends `initialize`. It runs against the SDK peer and the strict peer. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` with no mutual version raises `NoMutualVersionError`, not a fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` and `-32021` prove the peer is modern, so they never trigger a fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, and a non-discover result all fall back, so the fallback isn't keyed to one error code. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) No reply within the injected timeout falls back when allowed, and is refused otherwise. |
| `test_dead_peer_fails_within_the_bound` | A peer that answers neither the probe nor `initialize` fails within the bound, and the trace stays unproven. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | A silent downgrade fails: a client that requires 2026-07-28 raises `DowngradeRefusedError`, and `require_modern` raises `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` sends no probe. The old peer runs `tools/call`, the SDK then rejects the reply, and the trace guard flags it. |
| `test_permission_error_on_the_probe_never_falls_back` | A -32010 permission error on the probe never triggers `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | A refused call is a failure in the modern era, not a reason to downgrade. With the token, the same call succeeds. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 and 403 on the probe raise `PermissionDeniedError` even when legacy is allowed. |
| `test_http_empty_400_falls_back_only_when_allowed` | An empty HTTP 400 is legacy evidence, so it falls back only when allowed. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documents why the lab's policy is stricter: SDK 2.3.0 `mode="auto"` downgrades on a bare 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validates against the advertised `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negative case. Content that breaks the schema is rejected in both eras. |
| `test_unsupported_feature_is_reported_not_failed` | A missing capability or tool is reported as `unsupported` and sends nothing. |
| `test_committed_traces_prove_old_and_new` | The committed traces prove 2025-11-25 (before), 2026-07-28 (after), and an intentional fallback. |
| `test_fresh_captures_match_the_committed_traces` | A fresh capture equals the committed trace, so a silent change to the wire fails CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` on a `float` parameter raises `InvalidSignature` when you register the tool. |
| `test_observer_refuses_legacy_without_sending_initialize` | A failed modern observation never silently starts a legacy handshake. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | A separate legacy opt-in records the negotiated revision and lists a catalog page without tool execution. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 and 403 remain errors, not successful compatibility observations. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Omitting `--live` fails before any network connection or output file. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | The dated Learn captures cannot pass the July wire-evidence gate. |

To compile-check the folder, run `python -m compileall -q .`.

Return to the [lesson overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->