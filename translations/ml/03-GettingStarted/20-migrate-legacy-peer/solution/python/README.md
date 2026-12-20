# Python-ൽ നവംബർ പിയറിനെ മൈഗ്രേറ്റ് ചെയ്യുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പഴയതും പുതിയതുമായ ഫ്രീസ് ചെയ്ത MCP പിയറുകൾ പരിശോധിക്കുക; നിങ്ങൾ അനുവദിച്ചാൽ മാത്രം 2025-11-25-ലേക്ക് പിന്മാറുക
അത്, വയറിൽ ഏത് പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് തെളിയിക്കുക. ആദ്യം
[പാഠത്തിന്റെ അവലോകനം](../../README.md) വായിക്കുക.

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

Python 3.13.17 ഉപയോഗിക്കുക. ഈ ഡയറക്ടറിയിൽ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-ൽ/Linux-ൽ, സജീവമാക്കാൻ `source .venv/bin/activate` പകരം ഉപയോഗിക്കുക. ഒരേയൊരു
പിൻ MCP SDK 2.3.0 ആണ്. ടെസ്റ്റുകൾ ഉപയോഗിക്കുന്നതും `jsonschema`SDK ഇതിനകം ആശ്രയിക്കുന്ന
തന്നെയാണ്. pytest ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കാൻ, അതും ഇൻസ്റ്റാൾ ചെയ്യുക `"pytest>=9.2.0,<10"` കൂടി.

## ഈ ഫോൾഡറിലുള്ളത്

| ഫയൽ | പങ്ക് |
| --- | --- |
| `modern_peer.py` | മൈഗ്രേറ്റ് ചെയ്ത സെർവർ. `MCPServer` SDK 2.3.0-ൽ നിന്നുള്ളത് 2026-07-28 നൽകുകയും ഇപ്പോഴും ഒരു `initialize` ഹാൻഡ്‌ഷേക്ക് സ്വീകരിക്കുകയും ചെയ്യുന്നു. |
| `legacy_peer.py` | ഫ്രീസ് ചെയ്ത 2025-11-25 സെർവർ. `--discover-error` അത് എങ്ങനെ മറുപടി നൽകണമെന്ന് തിരഞ്ഞെടുക്കുന്നു `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`അല്ലെങ്കിൽ `silent`. |
| `broken_peer.py` | ഒരിക്കലും മറുപടി നൽകാത്ത (`--mode silent`) അല്ലെങ്കിൽ JSON അല്ലാത്തത് എഴുതുന്ന ഒരു പിയർ (`--mode garbage`). |
| `auth_error_peer.py` | ഒരു കർശനമായ 2026-07-28 പിയർ; `WEATHER_TOKEN=let-me-in` സജ്ജമാക്കിയില്ലെങ്കിൽ അത് -32010 ഉപയോഗിച്ച് കോളുകൾ നിരസിക്കുന്നു. `--guard-discover` പ്രോബിനെയും നിരസിക്കുന്നു. |
| `http_peer.py` | പ്രോബിന് 401, 403, അല്ലെങ്കിൽ ശൂന്യമായ 400 ഉപയോഗിച്ച് മറുപടി നൽകുന്ന പ്രാദേശിക Streamable HTTP പിയർ. ടെസ്റ്റുകൾക്കായി മാത്രം. |
| `frozen_wire.py` | ഫ്രീസ് ചെയ്ത പിയറുകൾക്കുള്ള സ്റ്റാൻഡേർഡ്-ലൈബ്രറി JSON-RPC സഹായകങ്ങൾ. അവ SDK ഇറക്കുമതി ചെയ്യുന്നില്ല; അതിനാൽ അപ്‌ഗ്രേഡ് അവയുടെ ബൈറ്റുകൾ മാറ്റില്ല. |
| `probe_client.py` | ക്ലയന്റ്: റെക്കോർഡിങ് ട്രാൻസ്‌പോർട്ട്, ഫാൾബാക്ക് നയം, കൂടാതെ `prove_revision`. |
| `observe_learn.py` | ഐച്ഛികവും വ്യക്തമായി പ്രവർത്തനക്ഷമമാക്കേണ്ടതുമായ `--live` പൊതു Learn എൻഡ്‌പോയിന്റിന്റെ നിരീക്ഷണം: കണ്ടെത്തൽ, അല്ലെങ്കിൽ സ്വതന്ത്രമായി തിരഞ്ഞെടുത്ത ലെഗസി കാറ്റലോഗ് ലിസ്റ്റിങ്; ഒരിക്കലും ടൂൾ കോൾ അല്ല. |
| `traces/*.jsonl` | കമ്മിറ്റ് ചെയ്ത മുൻപും ശേഷവും ഫാൾബാക്ക് ട്രേസുകളും. |
| `test_migration.py` | തീയതിയുള്ള റിമോട്ട് തെളിവിന്റെ വ്യാഖ്യാനം ഉൾപ്പെടെ, നെറ്റ്‌വർക്ക് ആവശ്യമില്ലാത്ത 25 ടെസ്റ്റുകൾ. |

## പ്രവർത്തിപ്പിക്കുക

ഓരോ പിയറും പരീക്ഷിക്കുക. ഡിഫോൾട്ട് പ്രോബ് ടൈംഔട്ട് 10 സെക്കൻഡാണ്, കാരണം തണുത്ത
`MCPServer` ആരംഭിക്കാൻ കുറച്ച് സെക്കൻഡ് എടുത്തേക്കാം.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്, ക്രമത്തിൽ:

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

രണ്ടാമത്തെയും നാലാമത്തെയും കമാൻഡുകൾ കോഡ് 1-ൽ എക്സിറ്റ് ചെയ്യും. ചേർക്കുക `--trace my-run.jsonl` ലേക്ക്
അതിന്റെ JSON Lines ട്രേസ് നിലനിർത്താൻ ഏത് കമാൻഡിനോടും.

കമ്മിറ്റ് ചെയ്ത ട്രേസുകൾ വീണ്ടും എഴുതാൻ, പ്രവർത്തിപ്പിക്കുക `python -W error probe_client.py --record-traces`.
ഔട്ട്‌പുട്ട് ബൈറ്റ്-സ്ഥിരതയുള്ളതാണ്; അതിനാൽ `git diff traces` SDK അല്ലെങ്കിൽ ഒരു
പിയർ വയറിലൂടെ പോകുന്ന കാര്യങ്ങൾ മാറ്റിയില്ലെങ്കിൽ ശൂന്യമായിരിക്കും.

ഐച്ഛികമായ [റിമോട്ട് നിരീക്ഷണം](../../remote-observations/README.md) ഇവയെ താരതമ്യം ചെയ്യുന്നു
ഫ്രീസ് ചെയ്ത പിയറുകളെ തീയതിയുള്ള പൊതു എൻഡ്‌പോയിന്റുമായി. അതിലെ നെറ്റ്‌വർക്ക് കമാൻഡുകൾക്ക്
`--live`ആവശ്യമുണ്ട്; താഴെയുള്ള ടെസ്റ്റുകളൊന്നും ആ സേവനവുമായി ബന്ധപ്പെടുന്നില്ല.

## പരിശോധിക്കുക

```powershell
python -W error -m unittest -v test_migration
```

അല്ലെങ്കിൽ pytest ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെങ്കിൽ, `python -m pytest -q`പ്രതീക്ഷിക്കുക
`Ran 25 tests` ഒപ്പം `OK`. ഈ
സ്യൂട്ട് പൂർത്തിയാകാൻ ഏകദേശം 20–60 സെക്കൻഡ് എടുക്കും; കൂടുതലും പിയർ പ്രോസസ്സുകൾ ആരംഭിക്കാനാണ്. ഓരോ പിയറും
പ്രാദേശികമായി പ്രവർത്തിക്കുന്നതിനാൽ നെറ്റ്‌വർക്ക് ആവശ്യമില്ല. മൗനമായ പിയറിനായി കാത്തിരിക്കുന്ന ടെസ്റ്റുകൾ ഉപയോഗിക്കുന്നത്
ടെസ്റ്റ് നൽകുന്ന 0.5-സെക്കൻഡ് ടൈംഔട്ടാണ്; ഒന്നും ഉറങ്ങുന്നില്ല.

| ടെസ്റ്റ് | അത് തെളിയിക്കുന്നത് |
| --- | --- |
| `test_discover_success_runs_modern` | (ഒരു) ഒരു `DiscoverResult` 2026-07-28 തിരഞ്ഞെടുക്കുന്നു; ടൂൾ ഉപയോഗിക്കുന്നതിനു മുമ്പുള്ള ഏക അഭ്യർത്ഥന `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ബി) തിരിച്ചറിഞ്ഞ ഒരു `-32022` ഉപയോഗിച്ച് `data.supported` പരസ്പര പതിപ്പിൽ ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുകയും ഒരിക്കലും അയയ്ക്കാതിരിക്കുകയും ചെയ്യുന്നു `initialize`. ഇത് SDK പിയറിലും കർശനമായ പിയറിലും പ്രവർത്തിക്കുന്നു. |
| `test_no_mutual_version_never_falls_back` | (ബി) ഒരു `-32022` പരസ്പര പതിപ്പില്ലാത്തപ്പോൾ `NoMutualVersionError`ഉയർത്തുന്നു; ഫാൾബാക്ക് ചെയ്യുന്നില്ല. |
| `test_other_modern_errors_never_fall_back` | `-32020` ഒപ്പം `-32021` പിയർ ആധുനികമാണെന്ന് തെളിയിക്കുന്നു; അതിനാൽ അവ ഒരിക്കലും ഫാൾബാക്ക് ഉണ്ടാക്കില്ല. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (സി) -32601, -32602, -32000, കൂടാതെ കണ്ടെത്തൽ ഫലമല്ലാത്ത മറുപടിയും ഫാൾബാക്ക് ചെയ്യും; അതിനാൽ ഫാൾബാക്ക് ഒരു പിശക് കോഡിനെ മാത്രം ആശ്രയിച്ചല്ല. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (ഡി) നൽകിയ ടൈംഔട്ടിനുള്ളിൽ മറുപടി ലഭിക്കാത്തത് അനുവദിച്ചാൽ ഫാൾബാക്ക് ചെയ്യും; അല്ലെങ്കിൽ നിരസിക്കപ്പെടും. |
| `test_dead_peer_fails_within_the_bound` | പ്രോബിനോ `initialize` മറുപടി നൽകാത്ത പിയർ നിശ്ചയിച്ച പരിധിക്കുള്ളിൽ പരാജയപ്പെടുകയും ട്രേസ് തെളിയിക്കപ്പെടാത്ത നിലയിൽ തുടരുകയും ചെയ്യുന്നു. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | നിശ്ശബ്ദമായ ഡൗൺഗ്രേഡ് പരാജയപ്പെടുന്നു: 2026-07-28 ആവശ്യപ്പെടുന്ന ക്ലയന്റ് ഉയർത്തുന്നു `DowngradeRefusedError`, കൂടാതെ `require_modern` ഉയർത്തുന്നു `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` പ്രോബ് അയയ്ക്കുന്നില്ല. പഴയ പിയർ പ്രവർത്തിപ്പിക്കുന്നു `tools/call`, തുടർന്ന് SDK മറുപടി നിരസിക്കുന്നു; ട്രേസ് ഗാർഡ് ഇത് കണ്ടെത്തുന്നു. |
| `test_permission_error_on_the_probe_never_falls_back` | പ്രോബിലെ -32010 അനുമതി പിശക് ഒരിക്കലും `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | നിരസിച്ച കോൾ ആധുനിക കാലഘട്ടത്തിലെ പരാജയമാണ്; ഡൗൺഗ്രേഡ് ചെയ്യാനുള്ള കാരണമല്ല. ടോക്കൺ ഉപയോഗിച്ചാൽ അതേ കോൾ വിജയിക്കും. |
| `test_http_401_and_403_never_trigger_downgrade` | പ്രോബിലെ HTTP 401, 403 എന്നിവ ഉയർത്തുന്നു `PermissionDeniedError` ലെഗസി അനുവദിച്ചിട്ടുണ്ടെങ്കിലും. |
| `test_http_empty_400_falls_back_only_when_allowed` | ശൂന്യമായ HTTP 400 ലെഗസി തെളിവാണ്; അതിനാൽ അനുവദിച്ചാൽ മാത്രമേ ഫാൾബാക്ക് ചെയ്യൂ. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ലാബിന്റെ നയം എന്തുകൊണ്ട് കൂടുതൽ കർശനമാണെന്ന് രേഖപ്പെടുത്തുന്നു: SDK 2.3.0 `mode="auto"` വെറും 401 വന്നാൽ ഡൗൺഗ്രേഡ് ചെയ്യുന്നു. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` പ്രഖ്യാപിച്ചിരിക്കുന്നതിനെതിരെ സാധുത പരിശോധിക്കുന്നു `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | നെഗറ്റീവ് കേസ്. സ്കീമ തകർക്കുന്ന ഉള്ളടക്കം രണ്ട് കാലഘട്ടങ്ങളിലും നിരസിക്കപ്പെടുന്നു. |
| `test_unsupported_feature_is_reported_not_failed` | കാണാതായ ശേഷിയോ ടൂളോ ആയി റിപ്പോർട്ട് ചെയ്യപ്പെടുന്നു `unsupported` ഒന്നും അയയ്ക്കുന്നില്ല. |
| `test_committed_traces_prove_old_and_new` | കമ്മിറ്റ് ചെയ്ത ട്രേസുകൾ 2025-11-25 എന്ന് തെളിയിക്കുന്നു (മുമ്പ്), 2026-07-28 (ശേഷം)കൂടാതെ മനഃപൂർവമായ ഒരു ഫാൾബാക്കും. |
| `test_fresh_captures_match_the_committed_traces` | പുതിയ ക്യാപ്ചർ കമ്മിറ്റ് ചെയ്ത ട്രേസിനോട് തുല്യമാണ്; അതിനാൽ വയറിലെ നിശ്ശബ്ദമായ മാറ്റം CI പരാജയപ്പെടുത്തും. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ഒരു `float` പാരാമീറ്റർ ചേർത്താൽ ഉയർത്തുന്നു `InvalidSignature` ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോൾ. |
| `test_observer_refuses_legacy_without_sending_initialize` | ആധുനിക നിരീക്ഷണം പരാജയപ്പെട്ടാൽ ലെഗസി ഹാൻഡ്‌ഷേക്ക് നിശ്ശബ്ദമായി ആരംഭിക്കില്ല. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | പ്രത്യേകമായ ലെഗസി ഓപ്റ്റ്-ഇൻ, ചർച്ച ചെയ്ത് നിശ്ചയിച്ച പതിപ്പ് രേഖപ്പെടുത്തുകയും ടൂൾ പ്രവർത്തിപ്പിക്കാതെ കാറ്റലോഗ് പേജ് ലിസ്റ്റ് ചെയ്യുകയും ചെയ്യുന്നു. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401, 403 എന്നിവ പിശകുകളായി തുടരുന്നു; വിജയകരമായ അനുയോജ്യതാ നിരീക്ഷണങ്ങളല്ല. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ഒഴിവാക്കുന്നത് `--live` ഏതെങ്കിലും നെറ്റ്‌വർക്ക് കണക്ഷനോ ഔട്ട്‌പുട്ട് ഫയലോ ഉണ്ടാകുന്നതിനു മുമ്പ് പരാജയപ്പെടുന്നു. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | തീയതിയുള്ള Learn ക്യാപ്ചറുകൾക്ക് ജൂലൈയിലെ വയർ-തെളിവ് പരിശോധന വിജയിക്കാനാവില്ല. |

ഈ ഫോൾഡറിന്റെ കംപൈൽ പരിശോധന നടത്താൻ, പ്രവർത്തിപ്പിക്കുക `python -m compileall -q .`.

തിരികെ പോകുക [പാഠത്തിന്റെ അവലോകനം](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->