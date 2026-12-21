# Python-இல் November peer-ஐ இடம்பெயர்த்தல்

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

உறைந்த பழைய மற்றும் புதிய MCP peers-ஐச் சோதித்து, நீங்கள் அனுமதிக்கும் போது மட்டுமே 2025-11-25-க்கு
மாற்று வழியாகச் செல்லுங்கள்; எந்தப் பதிப்பு இயங்கியது என்பதை wire-இலிருந்து நிரூபியுங்கள். முதலில்
[பாடத்தின் மேலோட்டத்தை](../../README.md) வாசியுங்கள்.

## முன்தேவைகளும் அமைப்பும்

Python 3.13.17-ஐப் பயன்படுத்துங்கள். இந்தக் கோப்பகத்தில்:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-இல்/Linux-இல், இதைப் பயன்படுத்திச் செயல்படுத்துங்கள் `source .venv/bin/activate` அதற்குப் பதிலாக. ஒரே
நிலையான பதிப்பு MCP SDK 2.3.0. சோதனைகளும் இதைப் பயன்படுத்துகின்றன `jsonschema`; இதை SDK ஏற்கனவே
சார்ந்திருக்கும். pytest மூலம் அவற்றை இயக்க, இதையும் நிறுவுங்கள் `"pytest>=9.2.0,<10"` கூட.

## இந்தக் கோப்புறையில் உள்ளவை

| கோப்பு | பங்கு |
| --- | --- |
| `modern_peer.py` | இடம்பெயர்க்கப்பட்ட சேவையகம். `MCPServer` SDK 2.3.0-இலிருந்து 2026-07-28-ஐ வழங்குவதுடன், ஒரு `initialize` கைகுலுக்கலையும் ஏற்கிறது. |
| `legacy_peer.py` | உறையவைக்கப்பட்ட 2025-11-25 சேவையகம். `--discover-error` அது எப்படிப் பதிலளிக்கிறது என்பதைத் தேர்வுசெய்கிறது `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, அல்லது `silent`. |
| `broken_peer.py` | ஒருபோதும் பதிலளிக்காத (`--mode silent`) அல்லது JSON அல்லாத தரவை எழுதும் peer. (`--mode garbage`). |
| `auth_error_peer.py` | அமைக்கப்படாவிட்டால் -32010 பிழையுடன் அழைப்புகளை மறுக்கும் கடுமையான 2026-07-28 peer. `WEATHER_TOKEN=let-me-in` அமைக்கப்பட்டுள்ளது. `--guard-discover` சோதனையையும் மறுக்கிறது. |
| `http_peer.py` | சோதனைக்கு மட்டும். சோதனைக்கு 401, 403 அல்லது காலியான 400-ஐத் தரும் உள்ளூர் Streamable HTTP peer. |
| `frozen_wire.py` | உறைந்த peers-க்கான நிலையான நூலக JSON-RPC உதவிச் செயல்பாடுகள். இவை SDK-ஐ இறக்குமதி செய்வதில்லை; ஆகவே மேம்படுத்தல் அவற்றின் byte-களை மாற்ற முடியாது. |
| `probe_client.py` | பதிவுசெய்யும் transport, மாற்று வழிக் கொள்கை மற்றும் `prove_revision`. |
| `observe_learn.py` | விருப்பத்திற்குரிய, வெளிப்படையான `--live` பொது Learn endpoint-ஐக் கவனித்தல்: discovery அல்லது தனியாகத் தேர்ந்தெடுக்கப்பட்ட பழைய catalog பட்டியல்; tool அழைப்பு ஒருபோதும் இல்லை. |
| `traces/*.jsonl` | உறுதிசெய்யப்பட்ட முன், பின் மற்றும் மாற்று வழித் தடங்கள். |
| `test_migration.py` | தேதியிட்ட தொலைநிலைச் சான்றுகளின் விளக்கத்தையும் உள்ளடக்கிய 25 offline சோதனைகள். |

## இயக்குதல்

ஒவ்வொரு peer-ஐயும் முயற்சிக்கவும். இயல்புநிலை probe timeout 10 வினாடிகள்; ஏனெனில் குளிர்நிலையில்
`MCPServer` தொடங்கச் சில வினாடிகள் ஆகலாம்.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

எதிர்பார்க்கப்படும் வெளியீடு, வரிசைப்படி:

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

இரண்டாவது மற்றும் நான்காவது கட்டளைகள் exit code 1-உடன் முடிவடையும். இதைச் சேர்க்கவும் `--trace my-run.jsonl` இதில்
எந்தக் கட்டளையிலும் அதன் JSON Lines தடத்தைப் பெறலாம்.

உறுதிசெய்யப்பட்ட தடங்களை மீண்டும் எழுத, இயக்கவும் `python -W error probe_client.py --record-traces`.
வெளியீடு byte-நிலைத்தன்மையுடையது; ஆகவே `git diff traces` SDK அல்லது ஒரு
peer wire வழியாக அனுப்பப்படும் தரவை மாற்றாவிட்டால் காலியாகவே இருக்கும்.

விருப்பத்திற்குரிய [தொலைநிலைக் கவனிப்பு](../../remote-observations/README.md) உறைந்த peers-ஐ தேதியிட்ட பொது endpoint-உடன்
ஒப்பிடுகிறது. அதன் network கட்டளைகளுக்கு
`--live`தேவை; கீழே உள்ள சோதனைகள் எதுவும் அந்தச் சேவையைத் தொடர்புகொள்வதில்லை.

## சரிபார்த்தல்

```powershell
python -W error -m unittest -v test_migration
```

அல்லது pytest நிறுவப்பட்டிருந்தால், `python -m pytest -q`எதிர்பார்க்கவும்
`Ran 25 tests` மற்றும் `OK`. இந்த
தொகுப்பு சுமார் 20–60 வினாடிகள் எடுக்கும்; பெரும்பாலும் peer செயல்முறைகள் தொடங்குவதற்காக. ஒவ்வொரு peer-உம்
உள்ளூரில் இயங்குவதால் network தேவையில்லை. அமைதியாக இருக்கும் peer-க்காகக் காத்திருக்கும் சோதனைகள்
சோதனையால் வழங்கப்படும் 0.5-வினாடி timeout-ஐப் பயன்படுத்துகின்றன; எதுவும் காத்திருப்பு sleep செய்வதில்லை.

| சோதனை | இது நிரூபிப்பது |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ஒரு `DiscoverResult` 2026-07-28-ஐத் தேர்ந்தெடுக்கிறது; tool பயன்பாட்டுக்கு முன் அனுப்பப்படும் ஒரே கோரிக்கை `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) அங்கீகரிக்கப்பட்ட `-32022` உடன் `data.supported` ஒருமுறை மீண்டும் முயன்று, ஒருபோதும் அனுப்புவதில்லை `initialize`. இது SDK peer மற்றும் கடுமையான peer ஆகியவற்றில் இயங்குகிறது. |
| `test_no_mutual_version_never_falls_back` | (b) ஒரு `-32022` பரஸ்பரப் பதிப்பு இல்லாதபோது `NoMutualVersionError`எழுப்புகிறது; மாற்று வழியைப் பயன்படுத்துவதில்லை. |
| `test_other_modern_errors_never_fall_back` | `-32020` மற்றும் `-32021` peer நவீனமானது என்பதை நிரூபிக்கின்றன; எனவே அவை ஒருபோதும் மாற்று வழியைத் தொடங்குவதில்லை. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 மற்றும் discovery அல்லாத முடிவு ஆகிய அனைத்தும் மாற்று வழிக்குச் செல்கின்றன; எனவே அது ஒரே பிழைக் குறியீட்டை மட்டும் சார்ந்ததல்ல. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) உள்ளீடு செய்யப்பட்ட timeout-க்குள் பதில் வராவிட்டால், அனுமதிக்கப்பட்டபோது மாற்று வழிக்குச் செல்லும்; இல்லையெனில் மறுக்கப்படும். |
| `test_dead_peer_fails_within_the_bound` | சோதனைக்கோ `initialize` பதிலளிக்காத peer ஒன்று, காலவரம்புக்குள் தோல்வியடையும்; தடம் நிரூபிக்கப்படாத நிலையிலேயே இருக்கும். |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | அமைதியான தரமிறக்கம் தோல்வியடையும்: 2026-07-28 தேவைப்படும் client `DowngradeRefusedError`எழுப்புகிறது; மேலும் `require_modern` எழுப்புகிறது `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` probe எதையும் அனுப்பாது. பழைய peer `tools/call`இயங்கும்; பின்னர் SDK பதிலை நிராகரிக்கும், மேலும் trace guard அதைக் கண்டறியும். |
| `test_permission_error_on_the_probe_never_falls_back` | probe-இல் வரும் -32010 அனுமதிப் பிழை ஒருபோதும் `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | தூண்டாது. நவீன காலகட்டத்தில் மறுக்கப்பட்ட அழைப்பு தோல்வியாகும்; தரமிறக்குவதற்கான காரணமல்ல. Token இருந்தால் அதே அழைப்பு வெற்றிபெறும். |
| `test_http_401_and_403_never_trigger_downgrade` | probe-இல் HTTP 401 மற்றும் 403 ஆகியவை `PermissionDeniedError` பழைய பதிப்பு அனுமதிக்கப்பட்டிருந்தாலும் எழுப்பும். |
| `test_http_empty_400_falls_back_only_when_allowed` | காலியான HTTP 400 பழைய பதிப்புக்கான சான்று; எனவே அனுமதிக்கப்பட்டால் மட்டுமே மாற்று வழிக்குச் செல்லும். |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ஆய்வகத்தின் கொள்கை ஏன் கடுமையானது என்பதை ஆவணப்படுத்துகிறது: SDK 2.3.0 `mode="auto"` வெறும் 401-இல் தரமிறங்குகிறது. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` விளம்பரப்படுத்தப்பட்ட `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | எதிர்மறைச் சூழல். Schema-ஐ மீறும் உள்ளடக்கம் இரு காலகட்டங்களிலும் நிராகரிக்கப்படும். |
| `test_unsupported_feature_is_reported_not_failed` | விடுபட்ட capability அல்லது tool, `unsupported` எனப் புகாரளிக்கப்படும்; எதையும் அனுப்பாது. |
| `test_committed_traces_prove_old_and_new` | உறுதிசெய்யப்பட்ட தடங்கள் 2025-11-25-ஐ (முன்னும்), 2026-07-28 (பின்னும்)மற்றும் திட்டமிட்ட மாற்று வழியையும் நிரூபிக்கின்றன. |
| `test_fresh_captures_match_the_committed_traces` | புதியதாகப் பதிவுசெய்யப்பட்ட தடம் உறுதிசெய்யப்பட்ட தடத்துடன் பொருந்தும்; எனவே wire-இல் ஏற்படும் அமைதியான மாற்றம் CI-ஐத் தோல்வியடையச் செய்யும். |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ஒரு `float` அளவுருவில் `InvalidSignature` tool-ஐப் பதிவு செய்யும்போது எழுப்பும். |
| `test_observer_refuses_legacy_without_sending_initialize` | நவீனக் கவனிப்பு தோல்வியுற்றால், பழைய கைகுலுக்கல் அமைதியாகத் தொடங்காது. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | தனியான பழைய-பதிப்பு ஒப்புதல், பேச்சுவார்த்தை மூலம் தேர்ந்தெடுக்கப்பட்ட பதிப்பைப் பதிவுசெய்து, tool இயக்கமின்றி catalog பக்கத்தைப் பட்டியலிடும். |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 மற்றும் 403 ஆகியவை வெற்றிகரமான பொருந்தக்கூடிய கவனிப்புகளாக அல்லாமல் பிழைகளாகவே இருக்கும். |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | இதை விடுபடுத்தினால் `--live` எந்த network இணைப்போ வெளியீட்டுக் கோப்போ உருவாகும் முன்பே தோல்வியடையும். |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | தேதியிட்ட Learn பதிவுகள் July wire-evidence gate-ஐக் கடக்க முடியாது. |

இந்தக் கோப்புறையை compile-check செய்ய, இயக்கவும் `python -m compileall -q .`.

திரும்பிச் செல்லுங்கள் [பாடத்தின் மேலோட்டத்திற்கு](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->