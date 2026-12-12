# Python‌ನಲ್ಲಿ ನವೆಂಬರ್‌ನ peer‌ಗೆ ವಲಸೆ

> ಈ ಪಾಠದ ಗುರಿ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಸ್ಥಿರಗೊಳಿಸಿದ ಹಳೆಯ ಮತ್ತು ಹೊಸ MCP peers‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ, ನೀವು ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ 2025-11-25ಕ್ಕೆ ಹಿಂತಿರುಗಿ, ಯಾವ revision ಚಾಲನೆಯಲ್ಲಿತ್ತು ಎಂಬುದನ್ನು wire‌ನಿಂದ ಸಾಬೀತುಪಡಿಸಿ.
ಇದನ್ನು ಮೊದಲು ಓದಿ:
[ಪಾಠದ ಅವಲೋಕನ](../../README.md) ಮೊದಲಿಗೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

Python 3.13.17 ಬಳಸಿ. ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS‌ನಲ್ಲಿ/Linux‌ನಲ್ಲಿ, ಇದರಿಂದ ಸಕ್ರಿಯಗೊಳಿಸಿ `source .venv/bin/activate` ಬದಲಿಗೆ. ಏಕೈಕ
pin MCP SDK 2.3.0. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನೂ ಬಳಸುತ್ತವೆ `jsonschema`, ಇದನ್ನು SDK ಈಗಾಗಲೇ ಅವಲಂಬಿಸಿದೆ.
pytest ಬಳಸಿ ಅವುಗಳನ್ನು ಚಲಾಯಿಸಲು, ಇದನ್ನೂ ಸ್ಥಾಪಿಸಿ `"pytest>=9.2.0,<10"` ಸಹ.

## ಈ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಏನಿದೆ

| ಫೈಲ್ | ಪಾತ್ರ |
| --- | --- |
| `modern_peer.py` | ವಲಸೆಗೊಳಿಸಿದ server. `MCPServer` SDK 2.3.0 ನಿಂದ 2026-07-28 ಅನ್ನು ಒದಗಿಸುತ್ತದೆ ಮತ್ತು ಇನ್ನೂ ಒಂದು `initialize` handshake ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. |
| `legacy_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 server. `--discover-error` ಅದು ಹೇಗೆ ಉತ್ತರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ಅಥವಾ `silent`. |
| `broken_peer.py` | ಎಂದಿಗೂ ಉತ್ತರಿಸದ peer (`--mode silent`) ಅಥವಾ JSON ಅಲ್ಲದ ದತ್ತಾಂಶವನ್ನು ಬರೆಯುತ್ತದೆ (`--mode garbage`). |
| `auth_error_peer.py` | ಒಂದು ಕಠಿಣ 2026-07-28 peer; ಇದಕ್ಕೆ `WEATHER_TOKEN=let-me-in` ಸೆಟ್ ಆಗಿರದಿದ್ದರೆ, ಇದು -32010 ದೋಷದೊಂದಿಗೆ calls‌ಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. `--guard-discover` ಇದು probe ಅನ್ನೂ ನಿರಾಕರಿಸುತ್ತದೆ. |
| `http_peer.py` | probe‌ಗೆ 401, 403 ಅಥವಾ ಖಾಲಿ 400 ಮೂಲಕ ಉತ್ತರಿಸುವ ಸ್ಥಳೀಯ Streamable HTTP peer. ಪರೀಕ್ಷೆಗಳಿಗೆ ಮಾತ್ರ. |
| `frozen_wire.py` | ಸ್ಥಿರಗೊಳಿಸಿದ peers‌ಗಾಗಿ ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯ JSON-RPC ಸಹಾಯಕಗಳು. ಅವು SDK ಅನ್ನು import ಮಾಡುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ upgrade ಅವುಗಳ bytes ಅನ್ನು ಬದಲಾಯಿಸಲಾರದು. |
| `probe_client.py` | client: ರೆಕಾರ್ಡಿಂಗ್ transport, fallback ನೀತಿ ಮತ್ತು `prove_revision`. |
| `observe_learn.py` | ಐಚ್ಛಿಕ, ಸ್ಪಷ್ಟವಾದ `--live` ಸಾರ್ವಜನಿಕ Learn endpoint‌ನ ವೀಕ್ಷಣೆ: discovery ಅಥವಾ ಸ್ವತಂತ್ರವಾಗಿ ಆಯ್ಕೆಮಾಡಿದ legacy catalog ಪಟ್ಟಿ; ಎಂದಿಗೂ tool call ಅಲ್ಲ. |
| `traces/*.jsonl` | commit ಮಾಡಲಾದ ಮೊದಲು, ನಂತರ ಮತ್ತು fallback traces. |
| `test_migration.py` | ದಿನಾಂಕಿತ remote ಸಾಕ್ಷ್ಯದ ಅರ್ಥೈಸುವಿಕೆಯನ್ನು ಒಳಗೊಂಡ 25 offline ಪರೀಕ್ಷೆಗಳು. |

## ಚಲಾಯಿಸಿ

ಪ್ರತಿ peer ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಡೀಫಾಲ್ಟ್ probe timeout 10 ಸೆಕೆಂಡುಗಳು, ಏಕೆಂದರೆ cold
`MCPServer` ಪ್ರಾರಂಭವಾಗಲು ಕೆಲವು ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗಬಹುದು.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

ಕ್ರಮವಾಗಿ ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:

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

ಎರಡನೇ ಮತ್ತು ನಾಲ್ಕನೇ commands exit code 1 ನೊಂದಿಗೆ ಮುಗಿಯುತ್ತವೆ. ಸೇರಿಸಿ `--trace my-run.jsonl` ಗೆ
ಅದರ JSON Lines trace ಉಳಿಸಿಕೊಳ್ಳಲು ಯಾವುದೇ command‌ಗೆ ಇದನ್ನು ಸೇರಿಸಿ.

commit ಮಾಡಲಾದ traces ಅನ್ನು ಮರುಬರೆಯಲು, ಚಲಾಯಿಸಿ `python -W error probe_client.py --record-traces`.
ಔಟ್‌ಪುಟ್ byte-ಸ್ಥಿರವಾಗಿರುತ್ತದೆ; ಆದ್ದರಿಂದ `git diff traces` SDK ಅಥವಾ ಯಾವುದಾದರೂ
peer wire‌ನಲ್ಲಿ ಕಳುಹಿಸುವುದನ್ನು ಬದಲಾಯಿಸದ ಹೊರತು ಖಾಲಿಯಾಗಿಯೇ ಇರುತ್ತದೆ.

ಐಚ್ಛಿಕ [remote ವೀಕ್ಷಣೆ](../../remote-observations/README.md) ಇವುಗಳನ್ನು ಹೋಲಿಸುತ್ತದೆ
ಸ್ಥಿರಗೊಳಿಸಿದ peers‌ಗಳನ್ನು ದಿನಾಂಕಿತ ಸಾರ್ವಜನಿಕ endpoint‌ನೊಂದಿಗೆ. ಇದರ network commands‌ಗೆ ಅಗತ್ಯವಿದೆ
`--live`; ಕೆಳಗಿನ ಯಾವುದೇ ಪರೀಕ್ಷೆಯು ಆ ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲ.

## ಪರಿಶೀಲಿಸಿ

```powershell
python -W error -m unittest -v test_migration
```

ಅಥವಾ, pytest ಸ್ಥಾಪಿಸಿದ್ದರೆ, `python -m pytest -q`ನಿರೀಕ್ಷಿಸಿ
`Ran 25 tests` ಮತ್ತು `OK`. ಈ
ಪರೀಕ್ಷಾ ಸಮೂಹವು ಸುಮಾರು 20–60 ಸೆಕೆಂಡುಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ; ಬಹುತೇಕ ಸಮಯ peer ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸಲು ಬೇಕಾಗುತ್ತದೆ. ಪ್ರತಿಯೊಂದು peer
ಸ್ಥಳೀಯವಾಗಿ ಚಲಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ network ಅಗತ್ಯವಿಲ್ಲ. ಮೌನವಾಗಿರುವ peer‌ಗಾಗಿ ಕಾಯುವ ಪರೀಕ್ಷೆಗಳು, ಪರೀಕ್ಷೆಯೇ ಒದಗಿಸುವ
0.5-ಸೆಕೆಂಡ್ timeout ಬಳಸುತ್ತವೆ; ಯಾವುದೇ sleep ಇಲ್ಲ.

| ಪರೀಕ್ಷೆ | ಇದು ಸಾಬೀತುಪಡಿಸುವುದು |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ಒಂದು `DiscoverResult` 2026-07-28 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ; tool ಬಳಕೆಗೆ ಮೊದಲು ಕಳುಹಿಸುವ ಏಕೈಕ request `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) ಗುರುತಿಸಲಾದ `-32022` ಇದರೊಂದಿಗೆ `data.supported` ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ version‌ನಲ್ಲಿ ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ ಮತ್ತು ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`. ಇದು SDK peer ಮತ್ತು strict peer ಎರಡರಲ್ಲೂ ಚಲಿಸುತ್ತದೆ. |
| `test_no_mutual_version_never_falls_back` | (b) ಒಂದು `-32022` ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ version ಇಲ್ಲದಿದ್ದರೆ `NoMutualVersionError`ಎಸೆಯುತ್ತದೆ; fallback ಮಾಡುವುದಿಲ್ಲ. |
| `test_other_modern_errors_never_fall_back` | `-32020` ಮತ್ತು `-32021` peer ಆಧುನಿಕವಾಗಿದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವು ಎಂದಿಗೂ fallback‌ಗೆ ಕಾರಣವಾಗುವುದಿಲ್ಲ. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ಮತ್ತು discovery ಅಲ್ಲದ ಫಲಿತಾಂಶ—ಇವೆಲ್ಲವೂ fallback ಮಾಡುತ್ತವೆ; ಹೀಗಾಗಿ fallback ಒಂದು ನಿರ್ದಿಷ್ಟ error code ಆಧಾರಿತವಲ್ಲ. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) ನೀಡಿದ timeout ಒಳಗೆ ಉತ್ತರ ಬಾರದಿದ್ದರೆ, ಅನುಮತಿಸಿದಾಗ fallback ಆಗುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ ಅದನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ. |
| `test_dead_peer_fails_within_the_bound` | probe‌ಗೂ ಉತ್ತರಿಸದ peer `initialize` ಅಥವಾ |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | ಅನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ; trace ಸಾಬೀತಾಗದೆ ಉಳಿಯುತ್ತದೆ. `DowngradeRefusedError`ಮೌನ downgrade ವಿಫಲವಾಗುತ್ತದೆ: 2026-07-28 ಅಗತ್ಯವಿರುವ client `require_modern` ಎಸೆಯುತ್ತದೆ, ಮತ್ತು `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ಎಸೆಯುತ್ತದೆ `tools/call`ಯಾವುದೇ probe ಕಳುಹಿಸುವುದಿಲ್ಲ. ಹಳೆಯ peer |
| `test_permission_error_on_the_probe_never_falls_back` | ಚಲಿಸುತ್ತದೆ, ನಂತರ SDK ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ ಮತ್ತು trace guard ಅದನ್ನು ಗುರುತಿಸುತ್ತದೆ. `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | probe ಮೇಲಿನ -32010 ಅನುಮತಿ ದೋಷವು ಎಂದಿಗೂ |
| `test_http_401_and_403_never_trigger_downgrade` | ಗೆ ಕಾರಣವಾಗುವುದಿಲ್ಲ `PermissionDeniedError` ನಿರಾಕರಿಸಿದ call ಆಧುನಿಕ ಯುಗದಲ್ಲಿ ವೈಫಲ್ಯ; downgrade ಮಾಡಲು ಅದು ಕಾರಣವಲ್ಲ. token ಇದ್ದರೆ, ಅದೇ call ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. |
| `test_http_empty_400_falls_back_only_when_allowed` | probe ಮೇಲಿನ HTTP 401 ಮತ್ತು 403 ದೋಷಗಳು |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | legacy ಅನುಮತಿಸಿದ್ದರೂ ಸಹ. `mode="auto"` ಖಾಲಿ HTTP 400 legacy ಸಾಕ್ಷ್ಯವಾಗಿದೆ; ಆದ್ದರಿಂದ ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ fallback ಆಗುತ್ತದೆ. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ಲ್ಯಾಬ್‌ನ ನೀತಿ ಏಕೆ ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ ಎಂಬುದನ್ನು ದಾಖಲಿಸುತ್ತದೆ: SDK 2.3.0 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | ಸಾಧಾರಣ 401 ಬಂದಾಗ downgrade ಮಾಡುತ್ತದೆ. |
| `test_unsupported_feature_is_reported_not_failed` | ಪ್ರಕಟಿತ `unsupported` ಗೆ ಅನುಗುಣವಾಗಿ ಪರಿಶೀಲಿಸುತ್ತದೆ |
| `test_committed_traces_prove_old_and_new` | ಋಣಾತ್ಮಕ ಪ್ರಕರಣ. schema ಅನ್ನು ಉಲ್ಲಂಘಿಸುವ ವಿಷಯವನ್ನು ಎರಡೂ ಯುಗಗಳಲ್ಲಿ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. (ಕಾಣೆಯಾದ capability ಅಥವಾ tool ಅನ್ನು ಹೀಗೆ ವರದಿ ಮಾಡಲಾಗುತ್ತದೆ), 2026-07-28 (ಮತ್ತು ಏನನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ.)commit ಮಾಡಲಾದ traces, 2025-11-25 ಅನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ |
| `test_fresh_captures_match_the_committed_traces` | ಮೊದಲು |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ನಂತರ `float` ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕ fallback. `InvalidSignature` ಹೊಸ capture commit ಮಾಡಲಾದ trace‌ಗೆ ಸಮನಾಗಿರುತ್ತದೆ; ಆದ್ದರಿಂದ wire‌ನಲ್ಲಿನ ಮೌನ ಬದಲಾವಣೆಯು CI ಅನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ. |
| `test_observer_refuses_legacy_without_sending_initialize` | ಒಂದು |
| `test_explicit_legacy_observer_lists_without_calling_tools` | ನಲ್ಲಿ |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | parameter tool ನೋಂದಾಯಿಸುವಾಗ |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ಎಸೆಯುತ್ತದೆ. `--live` ಆಧುನಿಕ observation ವಿಫಲವಾದರೆ, ಅದು ಮೌನವಾಗಿ legacy handshake ಅನ್ನು ಪ್ರಾರಂಭಿಸುವುದಿಲ್ಲ. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ಪ್ರತ್ಯೇಕ legacy opt-in, negotiated revision ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ ಮತ್ತು tool ಕಾರ್ಯಗತಗೊಳಿಸದೆ catalog ಪುಟವನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. |

HTTP 401 ಮತ್ತು 403 ಯಶಸ್ವಿ compatibility observations ಆಗದೆ ದೋಷಗಳಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ. `python -m compileall -q .`.

ಬಿಡುವುದರಿಂದ [ಯಾವುದೇ network ಸಂಪರ್ಕ ಅಥವಾ ಔಟ್‌ಪುಟ್ ಫೈಲ್ ಸೃಷ್ಟಿಯಾಗುವ ಮೊದಲು ವಿಫಲವಾಗುತ್ತದೆ. dated Learn captures, July wire-evidence gate ಅನ್ನು ತೇರ್ಗಡೆಯಾಗಲಾರವು. ಫೋಲ್ಡರ್‌ನ compile ಪರಿಶೀಲನೆಗೆ, ಚಲಾಯಿಸಿ ಪಾಠದ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->