# Python ನಲ್ಲಿ November peer ಅನ್ನು ಸ್ಥಳಾಂತರಿಸಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಸ್ಥಿರಗೊಳಿಸಿದ ಹಳೆಯ ಮತ್ತು ಹೊಸ MCP peers ಅನ್ನು ಪರೀಕ್ಷಿಸಿ, ನೀವು ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ 2025-11-25 ಗೆ ಹಿಂತಿರುಗಿ,
ಅದನ್ನು ಅನುಮತಿಸಿ, ಮತ್ತು ಯಾವ revision ಕಾರ್ಯನಿರ್ವಹಿಸಿತು ಎಂಬುದನ್ನು wire‌ನಿಂದ ಸಾಬೀತುಪಡಿಸಿ. ಮೊದಲು
[ಪಾಠದ ಅವಲೋಕನವನ್ನು](../../README.md) ಓದಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

Python 3.13.17 ಬಳಸಿ. ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ನಲ್ಲಿ/Linux ನಲ್ಲಿ, ಸಕ್ರಿಯಗೊಳಿಸಲು `source .venv/bin/activate` ಬದಲಿಗೆ ಬಳಸಿ. ಏಕೈಕ
pin MCP SDK 2.3.0. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನೂ ಬಳಸುತ್ತವೆ `jsonschema`, ಇದನ್ನು SDK ಈಗಾಗಲೇ
ಅವಲಂಬಿಸಿದೆ. pytest ಮೂಲಕ ಅವುಗಳನ್ನು ಚಲಾಯಿಸಲು, ಇದನ್ನೂ `"pytest>=9.2.0,<10"` ಸ್ಥಾಪಿಸಿ.

## ಈ ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವುದು

| ಫೈಲ್ | ಪಾತ್ರ |
| --- | --- |
| `modern_peer.py` | ಸ್ಥಳಾಂತರಿಸಿದ ಸರ್ವರ್. `MCPServer` SDK 2.3.0‌ನಿಂದ 2026-07-28 ಅನ್ನು ಒದಗಿಸುತ್ತದೆ ಮತ್ತು ಇನ್ನೂ `initialize` handshake ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. |
| `legacy_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 ಸರ್ವರ್. `--discover-error` ಅದು ಹೇಗೆ ಉತ್ತರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ಅಥವಾ `silent`. |
| `broken_peer.py` | ಎಂದಿಗೂ ಉತ್ತರಿಸದ (`--mode silent`) ಅಥವಾ JSON ಅಲ್ಲದ ಡೇಟಾವನ್ನು ಬರೆಯುವ peer (`--mode garbage`). |
| `auth_error_peer.py` | -32010 ದೋಷದೊಂದಿಗೆ calls ಅನ್ನು ನಿರಾಕರಿಸುವ ಕಟ್ಟುನಿಟ್ಟಿನ 2026-07-28 peer; ಇದಕ್ಕೆ `WEATHER_TOKEN=let-me-in` ಸೆಟ್ ಆಗಿರಬೇಕು. `--guard-discover` ಇದು probe ಅನ್ನು ಕೂಡ ನಿರಾಕರಿಸುತ್ತದೆ. |
| `http_peer.py` | probe ಗೆ 401, 403 ಅಥವಾ ಖಾಲಿ 400 ಮೂಲಕ ಉತ್ತರಿಸುವ ಸ್ಥಳೀಯ Streamable HTTP peer. ಪರೀಕ್ಷೆಗಳಿಗಾಗಿ ಮಾತ್ರ. |
| `frozen_wire.py` | ಸ್ಥಿರಗೊಳಿಸಿದ peers ಗಾಗಿ standard-library JSON-RPC ಸಹಾಯಕಗಳು. ಅವು SDK ಅನ್ನು import ಮಾಡುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ upgrade ಅವುಗಳ bytes ಅನ್ನು ಬದಲಾಯಿಸಲಾರದು. |
| `probe_client.py` | ಕ್ಲೈಂಟ್: recording transport, fallback policy, ಮತ್ತು `prove_revision`. |
| `observe_learn.py` | ಐಚ್ಛಿಕ, ಸ್ಪಷ್ಟವಾದ `--live` ಸಾರ್ವಜನಿಕ Learn endpoint‌ನ ವೀಕ್ಷಣೆ: discovery ಅಥವಾ ಸ್ವತಂತ್ರವಾಗಿ ಆಯ್ಕೆಮಾಡಿದ legacy catalog ಪಟ್ಟಿ; ಎಂದಿಗೂ tool call ಅಲ್ಲ. |
| `traces/*.jsonl` | ಬದ್ಧಗೊಳಿಸಿದ ಮೊದಲು, ನಂತರ ಮತ್ತು fallback traces. |
| `test_migration.py` | ದಿನಾಂಕಿತ remote ಸಾಕ್ಷ್ಯದ ಅರ್ಥೈಸುವಿಕೆ ಸೇರಿದಂತೆ, offline‌ನಲ್ಲಿ ಚಲಾಯಿಸಬಹುದಾದ 25 ಪರೀಕ್ಷೆಗಳು. |

## ಚಲಾಯಿಸಿ

ಪ್ರತಿಯೊಂದು peer ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಡೀಫಾಲ್ಟ್ probe timeout 10 ಸೆಕೆಂಡುಗಳು, ಏಕೆಂದರೆ ತಣ್ಣನೆಯ
`MCPServer` ಪ್ರಾರಂಭವಾಗಲು ಕೆಲವು ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗಬಹುದು.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್, ಕ್ರಮವಾಗಿ:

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

ಎರಡನೇ ಮತ್ತು ನಾಲ್ಕನೇ commands ಕೋಡ್ 1 ನೊಂದಿಗೆ ನಿರ್ಗಮಿಸುತ್ತವೆ. ಅವುಗಳ JSON Lines trace ಉಳಿಸಿಕೊಳ್ಳಲು ಯಾವುದೇ command ಗೆ `--trace my-run.jsonl` ಸೇರಿಸಿ
.

ಬದ್ಧಗೊಳಿಸಿದ traces ಅನ್ನು ಮರುಬರೆಯಲು, ಚಲಾಯಿಸಿ `python -W error probe_client.py --record-traces`.
ಔಟ್‌ಪುಟ್ byte-ಸ್ಥಿರವಾಗಿರುವುದರಿಂದ, SDK ಅಥವಾ `git diff traces` peer wire ಮೂಲಕ ಕಳುಹಿಸುವುದನ್ನು ಬದಲಾಯಿಸದಿದ್ದರೆ
ಖಾಲಿಯಾಗಿಯೇ ಇರುತ್ತದೆ.

ಐಚ್ಛಿಕವಾದ [remote ವೀಕ್ಷಣೆ](../../remote-observations/README.md) ಇವುಗಳ ಹೋಲಿಕೆ ಮಾಡುತ್ತದೆ
ಸ್ಥಿರಗೊಳಿಸಿದ peers ಅನ್ನು ದಿನಾಂಕಿತ ಸಾರ್ವಜನಿಕ endpoint‌ನೊಂದಿಗೆ. ಇದರ network commands ಗೆ
`--live`ಅಗತ್ಯವಿದೆ; ಕೆಳಗಿನ ಯಾವುದೇ ಪರೀಕ್ಷೆಯು ಆ ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲ.

## ಪರಿಶೀಲಿಸಿ

```powershell
python -W error -m unittest -v test_migration
```

ಅಥವಾ, pytest ಸ್ಥಾಪಿಸಿದ್ದರೆ, `python -m pytest -q`ಚಲಾಯಿಸಿ. ನಿರೀಕ್ಷಿಸಿ
`Ran 25 tests` ಮತ್ತು `OK`.
ಪರೀಕ್ಷಾ ಸಮೂಹವು ಸುಮಾರು 20–60 ಸೆಕೆಂಡುಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ; ಬಹುಪಾಲು ಸಮಯ peer ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸಲು ಬೇಕಾಗುತ್ತದೆ. ಪ್ರತಿಯೊಂದು peer
ಸ್ಥಳೀಯವಾಗಿ ಚಲಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ network ಅಗತ್ಯವಿಲ್ಲ. ಮೌನವಾಗಿರುವ peer ಗಾಗಿ ಕಾಯುವ ಪರೀಕ್ಷೆಗಳು, ಪರೀಕ್ಷೆಯೇ ಒದಗಿಸುವ
0.5-ಸೆಕೆಂಡಿನ timeout ಅನ್ನು ಬಳಸುತ್ತವೆ; ಯಾವುದೇ sleep ಇಲ್ಲ.

| ಪರೀಕ್ಷೆ | ಅದು ಸಾಬೀತುಪಡಿಸುವುದು |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ಒಂದು `DiscoverResult` 2026-07-28 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ, ಮತ್ತು tool ಬಳಕೆಗೆ ಮೊದಲು ಕಳುಹಿಸುವ ಏಕೈಕ request `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) ಗುರುತಿಸಲಾದ `-32022` ಇದರೊಂದಿಗೆ `data.supported` ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ version‌ನಲ್ಲಿ ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ ಮತ್ತು ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`. ಇದು SDK peer ಮತ್ತು strict peer ಎರಡರ ಮೇಲೂ ಚಲಿಸುತ್ತದೆ. |
| `test_no_mutual_version_never_falls_back` | (b) ಒಂದು `-32022` ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ version ಇಲ್ಲದಿದ್ದಾಗ `NoMutualVersionError`ಎಸೆಯುತ್ತದೆ; fallback ಮಾಡುವುದಿಲ್ಲ. |
| `test_other_modern_errors_never_fall_back` | `-32020` ಮತ್ತು `-32021` peer ಆಧುನಿಕವಾಗಿದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವು ಎಂದಿಗೂ fallback ಅನ್ನು ಪ್ರೇರೇಪಿಸುವುದಿಲ್ಲ. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ಮತ್ತು discovery ಅಲ್ಲದ ಫಲಿತಾಂಶ—ಎಲ್ಲವೂ fallback ಮಾಡುತ್ತವೆ; ಹೀಗಾಗಿ fallback ಒಂದೇ error code‌ಗೆ ಸೀಮಿತವಾಗಿಲ್ಲ. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) ಒಳಸೇರಿಸಿದ timeout ಒಳಗೆ ಉತ್ತರ ಬರದಿದ್ದರೆ, ಅನುಮತಿಸಿದಾಗ fallback ಆಗುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ ಅದನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ. |
| `test_dead_peer_fails_within_the_bound` | probe ಅಥವಾ `initialize` ಯಾವುದಕ್ಕೂ ಉತ್ತರಿಸದ peer ನಿಗದಿತ ಮಿತಿಯೊಳಗೆ ವಿಫಲವಾಗುತ್ತದೆ, ಮತ್ತು trace ಸಾಬೀತಾಗದೆ ಉಳಿಯುತ್ತದೆ. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | ಮೌನ downgrade ವಿಫಲವಾಗುತ್ತದೆ: 2026-07-28 ಅಗತ್ಯವಿರುವ ಕ್ಲೈಂಟ್ `DowngradeRefusedError`ಎಸೆಯುತ್ತದೆ, ಮತ್ತು `require_modern` ಎಸೆಯುತ್ತದೆ `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ಯಾವುದೇ probe ಕಳುಹಿಸುವುದಿಲ್ಲ. ಹಳೆಯ peer `tools/call`ಚಲಿಸುತ್ತದೆ, ನಂತರ SDK ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ, ಮತ್ತು trace guard ಅದನ್ನು ಗುರುತಿಸುತ್ತದೆ. |
| `test_permission_error_on_the_probe_never_falls_back` | probe ಮೇಲಿನ -32010 permission error ಎಂದಿಗೂ ಪ್ರೇರೇಪಿಸುವುದಿಲ್ಲ `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ಆಧುನಿಕ ಯುಗದಲ್ಲಿ ನಿರಾಕರಿಸಿದ call ಒಂದು ವೈಫಲ್ಯ; downgrade ಮಾಡಲು ಕಾರಣವಲ್ಲ. token ಜೊತೆಗೆ ಅದೇ call ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. |
| `test_http_401_and_403_never_trigger_downgrade` | probe ಮೇಲಿನ HTTP 401 ಮತ್ತು 403 ಎಸೆಯುತ್ತವೆ `PermissionDeniedError` legacy ಅನುಮತಿಸಿದ್ದರೂ. |
| `test_http_empty_400_falls_back_only_when_allowed` | ಖಾಲಿ HTTP 400 legacy ಸಾಕ್ಷ್ಯವಾಗಿರುವುದರಿಂದ, ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ fallback ಆಗುತ್ತದೆ. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ಲ್ಯಾಬ್‌ನ policy ಏಕೆ ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ ಎಂಬುದನ್ನು ದಾಖಲಿಸುತ್ತದೆ: SDK 2.3.0 `mode="auto"` ಬರಿಯ 401 ಬಂದಾಗ downgrade ಮಾಡುತ್ತದೆ. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ಜಾಹೀರಾತು ಮಾಡಲಾದ `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | ಋಣಾತ್ಮಕ ಪ್ರಕರಣ. schema ಅನ್ನು ಉಲ್ಲಂಘಿಸುವ ವಿಷಯವನ್ನು ಎರಡೂ ಯುಗಗಳಲ್ಲಿ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `test_unsupported_feature_is_reported_not_failed` | ಕಾಣೆಯಾದ capability ಅಥವಾ tool ಅನ್ನು `unsupported` ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ. |
| `test_committed_traces_prove_old_and_new` | ಬದ್ಧಗೊಳಿಸಿದ traces 2025-11-25 ಅನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ (ಮೊದಲು), 2026-07-28 (ನಂತರ), ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕ fallback ಅನ್ನು. |
| `test_fresh_captures_match_the_committed_traces` | ಹೊಸ capture ಬದ್ಧಗೊಳಿಸಿದ trace‌ಗೆ ಸಮವಾಗಿರುತ್ತದೆ; ಆದ್ದರಿಂದ wire‌ನಲ್ಲಿನ ಮೌನ ಬದಲಾವಣೆ CI ಅನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ಒಂದು `float` ನೋಂದಾಯಿಸುವಾಗ parameter ಮೇಲೆ `InvalidSignature` ಎಸೆಯುತ್ತದೆ. |
| `test_observer_refuses_legacy_without_sending_initialize` | ಆಧುನಿಕ ವೀಕ್ಷಣೆ ವಿಫಲವಾದರೆ, legacy handshake ಮೌನವಾಗಿ ಪ್ರಾರಂಭವಾಗುವುದಿಲ್ಲ. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | ಪ್ರತ್ಯೇಕ legacy opt-in, ಮಾತುಕತೆಯ ಮೂಲಕ ಒಪ್ಪಿಗೆಯಾದ revision ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ ಮತ್ತು tool ಕಾರ್ಯಗತಗೊಳಿಸದೆ catalog ಪುಟವನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ಮತ್ತು 403 ಯಶಸ್ವಿ compatibility ವೀಕ್ಷಣೆಗಳಾಗದೆ, ದೋಷಗಳಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ಬಿಟ್ಟುಬಿಟ್ಟರೆ `--live` ಯಾವುದೇ network ಸಂಪರ್ಕ ಅಥವಾ ಔಟ್‌ಪುಟ್ ಫೈಲ್‌ಗೆ ಮುಂಚೆಯೇ ವಿಫಲವಾಗುತ್ತದೆ. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ದಿನಾಂಕಿತ Learn captures, July wire-evidence gate ಅನ್ನು ತೇರ್ಗಡೆಯಾಗಲಾರವು. |

ಫೋಲ್ಡರ್‌ನ compile-check ಮಾಡಲು, ಚಲಾಯಿಸಿ `python -m compileall -q .`.

ಹಿಂತಿರುಗಿ [ಪಾಠದ ಅವಲೋಕನಕ್ಕೆ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->