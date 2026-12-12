# Python-ൽ നവംബർ പിയറിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പഴയതും പുതിയതുമായ ഫ്രീസ് ചെയ്ത MCP പിയറുകൾ പരിശോധിക്കുക; നിങ്ങൾ അനുവദിച്ചാൽ മാത്രം 2025-11-25-ലേക്ക് fallback ചെയ്യുക,
വയറിലൂടെ ഏത് റിവിഷനാണ് പ്രവർത്തിച്ചതെന്ന് തെളിയിക്കുക. ആദ്യം
[പാഠത്തിന്റെ അവലോകനം](../../README.md) വായിക്കുക.

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

Python 3.13.17 ഉപയോഗിക്കുക. ഈ ഡയറക്ടറിയിൽ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-ൽ/Linux-ൽ, സജീവമാക്കാൻ `source .venv/bin/activate` പകരം ഉപയോഗിക്കുക. ഏക
പിൻ MCP SDK 2.3.0 ആണ്. പരിശോധനകൾ `jsonschema`യും ഉപയോഗിക്കുന്നു; SDK ഇതിനകം
അതിനെ ആശ്രയിക്കുന്നു. pytest ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കാൻ, `"pytest>=9.2.0,<10"` അതും ഇൻസ്റ്റാൾ ചെയ്യുക.

## ഈ ഫോൾഡറിലുള്ളത്

| ഫയൽ | പങ്ക് |
| --- | --- |
| `modern_peer.py` | മൈഗ്രേറ്റ് ചെയ്ത സെർവർ. `MCPServer` SDK 2.3.0-ൽ നിന്നുള്ള ഇത് 2026-07-28 നൽകുകയും ഒരു `initialize` ഹാൻഡ്‌ഷേക്ക് ഇപ്പോഴും സ്വീകരിക്കുകയും ചെയ്യുന്നു. |
| `legacy_peer.py` | ഫ്രീസ് ചെയ്ത 2025-11-25 സെർവർ. `--discover-error` എങ്ങനെ മറുപടി നൽകണമെന്ന് തിരഞ്ഞെടുക്കുന്നു `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, അല്ലെങ്കിൽ `silent`. |
| `broken_peer.py` | ഒരിക്കലും മറുപടി നൽകാത്ത (`--mode silent`) അല്ലെങ്കിൽ JSON അല്ലാത്ത ഡാറ്റ എഴുതുന്ന ഒരു പിയർ (`--mode garbage`). |
| `auth_error_peer.py` | കർശനമായ 2026-07-28 പിയർ; `WEATHER_TOKEN=let-me-in` സജ്ജമാക്കിയില്ലെങ്കിൽ ഇത് കോളുകൾ -32010 ഉപയോഗിച്ച് നിരസിക്കുന്നു. `--guard-discover` പ്രോബ് ചെയ്യുന്നതും ഇത് നിരസിക്കുന്നു. |
| `http_peer.py` | പ്രോബ്‌ക്ക് 401, 403, അല്ലെങ്കിൽ ശൂന്യമായ 400 ഉപയോഗിച്ച് മറുപടി നൽകുന്ന പ്രാദേശിക Streamable HTTP പിയർ. പരിശോധനകൾക്കായി മാത്രം. |
| `frozen_wire.py` | ഫ്രീസ് ചെയ്ത പിയറുകൾക്കുള്ള സ്റ്റാൻഡേർഡ്-ലൈബ്രറി JSON-RPC സഹായികൾ. അവ SDK ഇറക്കുമതി ചെയ്യുന്നില്ല, അതിനാൽ അപ്‌ഗ്രേഡ് അവയുടെ ബൈറ്റുകൾ മാറ്റില്ല. |
| `probe_client.py` | ക്ലയന്റ്: റെക്കോർഡിംഗ് ട്രാൻസ്‌പോർട്ട്, fallback നയം, കൂടാതെ `prove_revision`. |
| `observe_learn.py` | ഐച്ഛികവും വ്യക്തമായി ആവശ്യപ്പെടേണ്ടതുമായ `--live` പൊതു Learn എൻഡ്‌പോയിന്റിന്റെ നിരീക്ഷണം: കണ്ടെത്തൽ അല്ലെങ്കിൽ സ്വതന്ത്രമായി തിരഞ്ഞെടുത്ത ലെഗസി കാറ്റലോഗ് ലിസ്റ്റിംഗ്; ഒരിക്കലും ടൂൾ കോൾ അല്ല. |
| `traces/*.jsonl` | കമ്മിറ്റ് ചെയ്ത മുൻപുള്ള, ശേഷമുള്ള, fallback ട്രേസുകൾ. |
| `test_migration.py` | തീയതിയുള്ള റിമോട്ട് തെളിവിന്റെ വ്യാഖ്യാനം ഉൾപ്പെടെ, നെറ്റ്‌വർക്ക് ആവശ്യമില്ലാത്ത 25 പരിശോധനകൾ. |

## പ്രവർത്തിപ്പിക്കുക

ഓരോ പിയറും പരീക്ഷിക്കുക. ഡിഫോൾട്ട് പ്രോബ് സമയപരിധി 10 സെക്കൻഡാണ്, കാരണം തണുത്ത
`MCPServer` ആരംഭിക്കാൻ കുറച്ച് സെക്കൻഡുകൾ എടുത്തേക്കാം.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്, ക്രമത്തിൽ:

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

രണ്ടാമത്തെയും നാലാമത്തെയും കമാൻഡുകൾ കോഡ് 1 ഉപയോഗിച്ച് പുറത്തുകടക്കും. ഏതെങ്കിലും കമാൻഡിലേക്ക് `--trace my-run.jsonl` ചേർക്കുക,
അതിന്റെ JSON Lines ട്രേസ് നിലനിർത്താൻ.

കമ്മിറ്റ് ചെയ്ത ട്രേസുകൾ വീണ്ടും എഴുതാൻ, പ്രവർത്തിപ്പിക്കുക `python -W error probe_client.py --record-traces`.
ഔട്ട്പുട്ട് ബൈറ്റ്-സ്ഥിരമാണ്, അതിനാൽ `git diff traces` SDK അല്ലെങ്കിൽ ഒരു
പിയർ വയറിലൂടെ പോകുന്ന ഡാറ്റ മാറ്റിയില്ലെങ്കിൽ ശൂന്യമായിരിക്കും.

ഐച്ഛികമായ [റിമോട്ട് നിരീക്ഷണം](../../remote-observations/README.md) താരതമ്യം ചെയ്യുന്നു
ഫ്രീസ് ചെയ്ത പിയറുകളെ തീയതി രേഖപ്പെടുത്തിയ പൊതു എൻഡ്‌പോയിന്റുമായി. അതിലെ നെറ്റ്‌വർക്ക് കമാൻഡുകൾക്ക്
`--live`ആവശ്യമാണ്; താഴെയുള്ള പരിശോധനകളൊന്നും ആ സേവനവുമായി ബന്ധപ്പെടുന്നില്ല.

## പരിശോധിക്കുക

```powershell
python -W error -m unittest -v test_migration
```

അല്ലെങ്കിൽ pytest ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെങ്കിൽ, `python -m pytest -q`പ്രതീക്ഷിക്കുക
`Ran 25 tests` യും `OK`യും. പരിശോധനാ
സമുച്ചയത്തിന് ഏകദേശം 20–60 സെക്കൻഡ് എടുക്കും; കൂടുതലും പിയർ പ്രോസസ്സുകൾ ആരംഭിക്കാനാണ്. എല്ലാ പിയറുകളും
പ്രാദേശികമായി പ്രവർത്തിക്കുന്നതിനാൽ നെറ്റ്‌വർക്ക് ആവശ്യമില്ല. നിശ്ശബ്ദ പിയറിനായി കാത്തിരിക്കുന്ന പരിശോധനകളിൽ, പരിശോധന നൽകുന്ന
0.5 സെക്കൻഡ് സമയപരിധിയാണ് ഉപയോഗിക്കുന്നത്; ഇടയിൽ കാത്തിരിക്കലൊന്നുമില്ല.

| പരിശോധന | തെളിയിക്കുന്നത് |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ഒരു `DiscoverResult` 2026-07-28 തിരഞ്ഞെടുക്കുന്നു; ടൂൾ ഉപയോഗിക്കുന്നതിന് മുമ്പുള്ള ഏക അഭ്യർത്ഥന `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) തിരിച്ചറിഞ്ഞ `-32022` ഉണ്ടെങ്കിൽ, `data.supported` പരസ്പരമുള്ള ഒരു പതിപ്പിൽ ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുകയും ഒരിക്കലും അയക്കാതിരിക്കുകയും ചെയ്യുന്നു `initialize`. ഇത് SDK പിയറിലും കർശന പിയറിലും പ്രവർത്തിക്കുന്നു. |
| `test_no_mutual_version_never_falls_back` | (b) ഒരു `-32022` പരസ്പര പതിപ്പില്ലാത്തപ്പോൾ, ഇത് `NoMutualVersionError`ഉയർത്തുന്നു; fallback ചെയ്യുന്നില്ല. |
| `test_other_modern_errors_never_fall_back` | `-32020` യും `-32021` പിയർ ആധുനികമാണെന്ന് തെളിയിക്കുന്നു; അതിനാൽ അവ ഒരിക്കലും fallback ആരംഭിക്കില്ല. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, കൂടാതെ കണ്ടെത്തൽ അല്ലാത്ത ഫലവും എല്ലാം fallback ചെയ്യുന്നു; അതിനാൽ fallback ഒരു പിശക് കോഡിനെ മാത്രം ആശ്രയിച്ചുള്ളതല്ല. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) ചേർത്ത സമയപരിധിക്കുള്ളിൽ മറുപടി ലഭിക്കാത്തപ്പോൾ അനുവദിച്ചിട്ടുണ്ടെങ്കിൽ fallback ചെയ്യും; അല്ലാത്തപക്ഷം നിരസിക്കും. |
| `test_dead_peer_fails_within_the_bound` | പ്രോബ്‌ക്കോ `initialize` ക്കോ മറുപടി നൽകാത്ത പിയർ പരിധിക്കുള്ളിൽ പരാജയപ്പെടുന്നു; ട്രേസ് തെളിയിക്കപ്പെടാത്ത നിലയിൽ തുടരുന്നു. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | നിശ്ശബ്ദമായ downgrade പരാജയപ്പെടുന്നു: 2026-07-28 ആവശ്യപ്പെടുന്ന ക്ലയന്റ് `DowngradeRefusedError`ഉയർത്തുന്നു; കൂടാതെ `require_modern` ഉയർത്തുന്നു `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` പ്രോബ് ഒന്നും അയയ്ക്കുന്നില്ല. പഴയ പിയർ പ്രവർത്തിപ്പിക്കുന്നു `tools/call`, തുടർന്ന് SDK മറുപടി നിരസിക്കുകയും ട്രേസ് ഗാർഡ് അത് കണ്ടെത്തുകയും ചെയ്യുന്നു. |
| `test_permission_error_on_the_probe_never_falls_back` | പ്രോബ്‌ക്കുള്ള -32010 അനുമതി പിശക് ഒരിക്കലും `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | നിരസിച്ച കോൾ ആധുനിക കാലഘട്ടത്തിലെ പരാജയമാണ്; downgrade ചെയ്യാനുള്ള കാരണമല്ല. ടോക്കൺ നൽകിയാൽ അതേ കോൾ വിജയിക്കും. |
| `test_http_401_and_403_never_trigger_downgrade` | പ്രോബ്‌ക്കുള്ള HTTP 401, 403 എന്നിവ `PermissionDeniedError` ഉയർത്തുന്നു; ലെഗസി അനുവദിച്ചാലും. |
| `test_http_empty_400_falls_back_only_when_allowed` | ശൂന്യമായ HTTP 400 ലെഗസി തെളിവാണ്; അതിനാൽ അനുവദിച്ചാൽ മാത്രമേ fallback ചെയ്യൂ. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ലാബിന്റെ നയം എന്തുകൊണ്ട് കൂടുതൽ കർശനമാണെന്ന് രേഖപ്പെടുത്തുന്നു: SDK 2.3.0 `mode="auto"` ഒറ്റ 401 ലഭിച്ചാൽ downgrade ചെയ്യുന്നു. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` പരസ്യപ്പെടുത്തിയതിനെതിരെ സാധുത പരിശോധിക്കുന്നു `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | നെഗറ്റീവ് കേസ്. സ്കീമ തകർക്കുന്ന ഉള്ളടക്കം രണ്ട് കാലഘട്ടങ്ങളിലും നിരസിക്കപ്പെടുന്നു. |
| `test_unsupported_feature_is_reported_not_failed` | കഴിവോ ടൂളോ ഇല്ലെങ്കിൽ, അത് `unsupported` എന്ന് അറിയിക്കുകയും ഒന്നും അയയ്ക്കാതിരിക്കുകയും ചെയ്യുന്നു. |
| `test_committed_traces_prove_old_and_new` | കമ്മിറ്റ് ചെയ്ത ട്രേസുകൾ 2025-11-25-ന് (മുമ്പും), 2026-07-28 (ശേഷവും)ഉദ്ദേശ്യപൂർവമായ fallback-ഉം ഉണ്ടായിരുന്നുവെന്ന് തെളിയിക്കുന്നു. |
| `test_fresh_captures_match_the_committed_traces` | പുതിയ ക്യാപ്ചർ കമ്മിറ്റ് ചെയ്ത ട്രേസിനോട് തുല്യമാണ്; അതിനാൽ വയറിലെ നിശ്ശബ്ദമായ മാറ്റം CI പരാജയപ്പെടുത്തും. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ഒരു `float` പാരാമീറ്ററിലെ `InvalidSignature` ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോൾ പിശക് ഉയർത്തുന്നു. |
| `test_observer_refuses_legacy_without_sending_initialize` | ആധുനിക നിരീക്ഷണം പരാജയപ്പെട്ടാൽ ലെഗസി ഹാൻഡ്‌ഷേക്ക് നിശ്ശബ്ദമായി ആരംഭിക്കില്ല. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | പ്രത്യേക ലെഗസി opt-in, ചർച്ചചെയ്ത റിവിഷൻ രേഖപ്പെടുത്തുകയും ടൂൾ പ്രവർത്തിപ്പിക്കാതെ കാറ്റലോഗ് പേജ് ലിസ്റ്റ് ചെയ്യുകയും ചെയ്യുന്നു. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401, 403 എന്നിവ വിജയകരമായ അനുയോജ്യതാ നിരീക്ഷണങ്ങളല്ല; പിശകുകളായി തുടരുന്നു. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ഒഴിവാക്കിയാൽ `--live` നെറ്റ്‌വർക്ക് കണക്ഷനോ ഔട്ട്പുട്ട് ഫയലോ ഉണ്ടാകുന്നതിന് മുമ്പ് പരാജയപ്പെടുന്നു. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | തീയതി രേഖപ്പെടുത്തിയ Learn ക്യാപ്ചറുകൾക്ക് ജൂലൈയിലെ വയർ-തെളിവ് പരിശോധന പാസാകില്ല. |

ഫോൾഡർ കംപൈൽ-ചെക്ക് ചെയ്യാൻ, പ്രവർത്തിപ്പിക്കുക `python -m compileall -q .`.

തിരികെ പോകുക [പാഠത്തിന്റെ അവലോകനത്തിലേക്ക്](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->