# Move one November peer go Python

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Test old and new MCP peers wey freeze, fall back to 2025-11-25 only when you allow am
am, and show from the wire which revision run. Read the
[lesson overview](../../README.md) first.

## Wetin dey inside dis folder

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am with `source .venv/bin/activate` instead. Na only
pin be MCP SDK 2.3.0. The tests still use `jsonschema`, wey the SDK don already
depend on. To run dem with pytest, install `"pytest>=9.2.0,<10"` too.

## Wetin dey inside dis folder

| File | Work |
| --- | --- |
| `modern_peer.py` | The server wey don migrate. `MCPServer` from SDK 2.3.0 dey serve 2026-07-28 and still accept one `initialize` handshake. |
| `legacy_peer.py` | One frozen 2025-11-25 server. `--discover-error` dey choose how e go answer `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, or `silent`. |
| `broken_peer.py` | One peer wey no dey ever answer (`--mode silent`) or write non-JSON (`--mode garbage`). |
| `auth_error_peer.py` | One strict 2026-07-28 peer wey dey reject calls with -32010 unless `WEATHER_TOKEN=let-me-in` dey set. `--guard-discover` e still dey reject the probe. |
| `http_peer.py` | One local Streamable HTTP peer wey dey answer the probe with 401, 403, or empty 400. Na tests only. |
| `frozen_wire.py` | JSON-RPC helpers wey use standard library for the frozen peers. Dem no import the SDK, so upgrade no fit change their bytes. |
| `probe_client.py` | The client: one recording transport, the fallback policy, and `prove_revision`. |
| `observe_learn.py` | Optional, clear `--live` observation of the public Learn endpoint: discovery or one legacy catalog listing wey dem select by themselves, never tool call. |
| `traces/*.jsonl` | Traces wey dem commit before, after, and for fallback. |
| `test_migration.py` | 25 offline tests, including how to interpret dated remote evidence. |

## Run

Try every peer. The default probe timeout na 10 seconds, because one cold
`MCPServer` fit take some seconds to start.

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

The second and fourth commands dey exit with code 1. Add `--trace my-run.jsonl` to
any command to keep its JSON Lines trace.

To rewrite the traces wey dem commit, run `python -W error probe_client.py --record-traces`.
The output no dey change by byte, so `git diff traces` go remain empty unless the SDK or one
peer change wetin e dey send for the wire.

The optional [remote observation](../../remote-observations/README.md) dey compare
the frozen peers with one public endpoint wey get date. Its network commands need
`--live`; none of the tests below dey contact that service.

## Verify

```powershell
python -W error -m unittest -v test_migration
```

Or, if you don install pytest, `python -m pytest -q`. Expect
`Ran 25 tests` and `OK`. The
suite dey take about 20–60 seconds, mostly to start peer processes. Every peer
dey run locally, so e no need network. Tests wey dey wait for silent peer use
0.5-second timeout wey the test dey pass in, and nothing dey sleep.

| Test | Wetin e dey prove |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` dey select 2026-07-28, and the only request before tool use na `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) One recognized `-32022` with `data.supported` dey retry once for one version both sides support and never send `initialize`. E dey run against the SDK peer and the strict peer. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` wey no get any version both sides support dey raise `NoMutualVersionError`, no be fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` and `-32021` dey prove say the peer na modern, so dem no go ever trigger fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, and result wey no show discovery all dey cause fallback, so fallback no dey depend on one error code. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) If no reply come within the timeout wey dem pass in, e dey fall back when dem allow am, and dem dey reject am otherwise. |
| `test_dead_peer_fails_within_the_bound` | One peer wey no answer the probe or `initialize` dey fail within the limit, and the trace still no get proof. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Silent downgrade no work: client wey require 2026-07-28 dey raise `DowngradeRefusedError`, and `require_modern` dey raise `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` no dey send probe. The old peer dey run `tools/call`, then the SDK dey reject the reply, and the trace guard dey flag am. |
| `test_permission_error_on_the_probe_never_falls_back` | -32010 permission error for the probe no dey ever trigger `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Call wey dem reject na failure for the modern era, no be reason to downgrade. With the token, the same call dey succeed. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 and 403 for the probe dey raise `PermissionDeniedError` even when dem allow legacy. |
| `test_http_empty_400_falls_back_only_when_allowed` | Empty HTTP 400 na evidence of legacy, so e dey fall back only when dem allow am. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documents why the lab policy strict pass: SDK 2.3.0 `mode="auto"` dey downgrade when e see bare 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` dey validate against the advertised `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negative case. Dem dey reject content wey break the schema for both eras. |
| `test_unsupported_feature_is_reported_not_failed` | Dem dey report missing capability or tool as `unsupported` and e no send anything. |
| `test_committed_traces_prove_old_and_new` | The traces wey dem commit dey prove 2025-11-25 (before), 2026-07-28 (after), and one intentional fallback. |
| `test_fresh_captures_match_the_committed_traces` | Fresh capture dey match the trace wey dem commit, so silent change to the wire go fail CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` on one `float` parameter dey raise `InvalidSignature` when you register the tool. |
| `test_observer_refuses_legacy_without_sending_initialize` | Failed modern observation no dey silently start legacy handshake. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Separate legacy opt-in dey record the negotiated revision and list one catalog page without running any tool. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 and 403 still be errors, no be successful compatibility observations. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | If you leave out `--live` e dey fail before any network connection or output file. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | The dated Learn captures no fit pass the July wire-evidence gate. |

To compile-check the folder, run `python -m compileall -q .`.

Go back to the [lesson overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->