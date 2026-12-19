# ផ្ទេរ peer ខែវិច្ឆិកា ក្នុង Python

> មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

សាកល្បង peer MCP ចាស់ និងថ្មីដែលបានបង្កក ហើយប្តូរទៅកំណែ 2025-11-25 តែក្នុងករណីដែលអ្នកអនុញ្ញាតប៉ុណ្ណោះ
វា ហើយបញ្ជាក់តាម wire ថាកំណែណាមួយបានដំណើរការ។ អាន
[ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md) ជាមុនសិន។

## តម្រូវការជាមុន និងការដំឡើង

ប្រើ Python 3.13.17។ នៅក្នុងថតនេះ៖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS/Linux សូមធ្វើឱ្យសកម្មដោយប្រើ `source .venv/bin/activate` ជំនួសវិញ។ មានតែ
កំណែដែលបានកំណត់ជាក់លាក់គឺ MCP SDK 2.3.0។ ការធ្វើតេស្តក៏ប្រើ `jsonschema`ផងដែរ ដែល SDK មានស្រាប់
ជាភាពអាស្រ័យ។ ដើម្បីដំណើរការវាដោយប្រើ pytest សូមដំឡើង `"pytest>=9.2.0,<10"` ផងដែរ។

## អ្វីខ្លះនៅក្នុងថតនេះ

| ឯកសារ | តួនាទី |
| --- | --- |
| `modern_peer.py` | ម៉ាស៊ីនមេដែលបានផ្ទេរ។ `MCPServer` ពី SDK 2.3.0 ផ្តល់សេវាកម្ម 2026-07-28 ហើយនៅតែទទួលយកការចាប់ដៃ `initialize` ។ |
| `legacy_peer.py` | ម៉ាស៊ីនមេ 2025-11-25 ដែលបានបង្កក។ `--discover-error` ជ្រើសរើសរបៀបឆ្លើយតប `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`ឬ `silent`. |
| `broken_peer.py` | peer ដែលមិនដែលឆ្លើយតប (`--mode silent`) ឬសរសេរទិន្នន័យមិនមែន JSON (`--mode garbage`). |
| `auth_error_peer.py` | peer 2026-07-28 ដ៏តឹងរ៉ឹង ដែលបដិសេធការហៅដោយប្រើ -32010 លុះត្រាតែ `WEATHER_TOKEN=let-me-in` ត្រូវបានកំណត់។ `--guard-discover` ក៏បដិសេធការសាកល្បងដែរ។ |
| `http_peer.py` | peer Streamable HTTP ក្នុងមូលដ្ឋាន ដែលឆ្លើយតបការសាកល្បងដោយ 401, 403 ឬ 400 ទទេ។ សម្រាប់តែការធ្វើតេស្តប៉ុណ្ណោះ។ |
| `frozen_wire.py` | ជំនួយការ JSON-RPC ស្តង់ដាររបស់ Python សម្រាប់ peer ដែលបានបង្កក។ វាមិននាំចូល SDK ទេ ដូច្នេះការអាប់ក្រេដមិនអាចផ្លាស់ប្តូរបៃរបស់វាបានឡើយ។ |
| `probe_client.py` | ម៉ាស៊ីនភ្ញៀវ៖ transport សម្រាប់កត់ត្រា គោលការណ៍ប្តូរទៅកំណែចាស់ និង `prove_revision`. |
| `observe_learn.py` | ជាជម្រើស ដោយបញ្ជាក់ច្បាស់ `--live` ការសង្កេតមើល Learn endpoint សាធារណៈ៖ ការរកឃើញ ឬការរាយបញ្ជីកាតាឡុកចាស់ដែលបានជ្រើសរើសដោយឯករាជ្យ មិនមែនជាការហៅ tool ទេ។ |
| `traces/*.jsonl` | ដានដែលបាន commit មុន ក្រោយ និងពេលប្តូរទៅកំណែចាស់។ |
| `test_migration.py` | ការធ្វើតេស្ត offline ចំនួន 25 រួមទាំងការបកស្រាយភស្តុតាងពី remote ដែលមានកាលបរិច្ឆេទ។ |

## ដំណើរការ

សាកល្បង peer នីមួយៗ។ ពេលអស់កំណត់នៃការសាកល្បងលំនាំដើមគឺ 10 វិនាទី ព្រោះ
`MCPServer` អាចចំណាយពេលពីរបីវិនាទីដើម្បីចាប់ផ្តើមនៅពេលដំបូង។

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

លទ្ធផលដែលរំពឹងទុក តាមលំដាប់៖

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

ពាក្យបញ្ជាទីពីរ និងទីបួនចេញដោយកូដ 1។ បន្ថែម `--trace my-run.jsonl` ទៅក្នុង
ពាក្យបញ្ជាណាមួយ ដើម្បីរក្សាទុកដាន JSON Lines របស់វា។

ដើម្បីសរសេរដានដែលបាន commit ឡើងវិញ សូមដំណើរការ `python -W error probe_client.py --record-traces`.
លទ្ធផលមានស្ថិរភាពតាមកម្រិតបៃ ដូច្នេះ `git diff traces` នៅទទេ លុះត្រាតែ SDK ឬ
peer ផ្លាស់ប្តូរអ្វីដែលបញ្ជូនតាម wire។

ជម្រើស [ការសង្កេតពីចម្ងាយ](../../remote-observations/README.md) ប្រៀបធៀប
peer ដែលបានបង្កកជាមួយ endpoint សាធារណៈដែលមានកាលបរិច្ឆេទ។ ពាក្យបញ្ជាបណ្តាញរបស់វាទាមទារ
`--live`; គ្មានការធ្វើតេស្តខាងក្រោមនេះភ្ជាប់ទៅសេវាកម្មនោះទេ។

## ផ្ទៀងផ្ទាត់

```powershell
python -W error -m unittest -v test_migration
```

ឬ បើបានដំឡើង pytest រួច `python -m pytest -q`។ រំពឹងថានឹងឃើញ
`Ran 25 tests` និង `OK`។ ឈុត
ត្រូវការពេលប្រហែល 20–60 វិនាទី ដែលភាគច្រើនចំណាយលើការចាប់ផ្តើមដំណើរការ peer។ peer នីមួយៗ
ដំណើរការក្នុងមូលដ្ឋាន ដូច្នេះមិនត្រូវការបណ្តាញទេ។ ការធ្វើតេស្តដែលរង់ចាំ peer ស្ងាត់ប្រើពេលអស់កំណត់
0.5 វិនាទី ដែលការធ្វើតេស្តបញ្ចូលឱ្យ ហើយមិនមានការផ្អាកដោយ sleep ទេ។

| ការធ្វើតេស្ត | អ្វីដែលវាបញ្ជាក់ |
| --- | --- |
| `test_discover_success_runs_modern` | (ក) មួយ `DiscoverResult` ជ្រើសរើស 2026-07-28 ហើយសំណើតែមួយគត់មុនពេលប្រើ tool គឺ `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ខ) មួយដែលទទួលស្គាល់ `-32022` ជាមួយ `data.supported` សាកល្បងម្តងទៀតនៅកំណែដែលភាគីទាំងពីរគាំទ្រ ហើយមិនដែលផ្ញើ `initialize`ទេ។ វាដំណើរការជាមួយ peer SDK និង peer ដ៏តឹងរ៉ឹង។ |
| `test_no_mutual_version_never_falls_back` | (ខ) មួយ `-32022` ដែលគ្មានកំណែរួមគ្នា នឹងបង្កឱ្យមានកំហុស `NoMutualVersionError`មិនមែនប្តូរទៅកំណែចាស់ទេ។ |
| `test_other_modern_errors_never_fall_back` | `-32020` និង `-32021` បញ្ជាក់ថា peer ទំនើប ដូច្នេះវាមិនដែលបង្កឱ្យប្តូរទៅកំណែចាស់ទេ។ |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (គ) -32601, -32602, -32000 និងលទ្ធផលមិនមែន discover សុទ្ធតែប្តូរទៅកំណែចាស់ ដូច្នេះការប្តូរនេះមិនអាស្រ័យលើកូដកំហុសតែមួយទេ។ |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (ឃ) គ្មានការឆ្លើយតបក្នុងរយៈពេលអស់កំណត់ដែលបានបញ្ចូល នឹងប្តូរទៅកំណែចាស់បើបានអនុញ្ញាត ហើយត្រូវបានបដិសេធបើមិនដូច្នោះទេ។ |
| `test_dead_peer_fails_within_the_bound` | peer ដែលមិនឆ្លើយតបទាំងការសាកល្បង ឬ `initialize` នឹងបរាជ័យក្នុងរយៈពេលកំណត់ ហើយដាននៅតែមិនទាន់បានបញ្ជាក់។ |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | ការបន្ទាបកំណែដោយស្ងាត់ៗនឹងបរាជ័យ៖ ម៉ាស៊ីនភ្ញៀវដែលទាមទារ 2026-07-28 នឹងបង្កឱ្យមានកំហុស `DowngradeRefusedError`ហើយ `require_modern` បង្កឱ្យមានកំហុស `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ផ្ញើការសាកល្បងណាមួយទេ។ peer ចាស់ដំណើរការ `tools/call`បន្ទាប់មក SDK បដិសេធការឆ្លើយតប ហើយឧបករណ៍ការពារដានសម្គាល់បញ្ហានេះ។ |
| `test_permission_error_on_the_probe_never_falls_back` | កំហុសសិទ្ធិ -32010 លើការសាកល្បង មិនដែលបង្កឱ្យមាន `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ការហៅដែលត្រូវបានបដិសេធ គឺជាការបរាជ័យនៅក្នុងសម័យទំនើប មិនមែនជាហេតុផលឱ្យបន្ទាបកំណែទេ។ ជាមួយ token ការហៅដដែលនឹងជោគជ័យ។ |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 និង 403 លើការសាកល្បងបង្កឱ្យមានកំហុស `PermissionDeniedError` ទោះបីបានអនុញ្ញាតកំណែចាស់ក៏ដោយ។ |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 ទទេជាភស្តុតាងនៃកំណែចាស់ ដូច្នេះវាប្តូរទៅកំណែចាស់តែក្នុងករណីដែលបានអនុញ្ញាតប៉ុណ្ណោះ។ |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ពន្យល់ពីមូលហេតុដែលគោលការណ៍របស់ lab តឹងរ៉ឹងជាង៖ SDK 2.3.0 `mode="auto"` បន្ទាបកំណែដោយសារតែ 401 ទទេ។ |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ផ្ទៀងផ្ទាត់ជាមួយ `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | ករណីអវិជ្ជមាន។ មាតិកាដែលធ្វើឱ្យ schema ខូច ត្រូវបានបដិសេធក្នុងសម័យទាំងពីរ។ |
| `test_unsupported_feature_is_reported_not_failed` | សមត្ថភាព ឬ tool ដែលបាត់ ត្រូវបានរាយការណ៍ជា `unsupported` ហើយមិនផ្ញើអ្វីទាំងអស់។ |
| `test_committed_traces_prove_old_and_new` | ដានដែលបាន commit បញ្ជាក់ថា 2025-11-25 (មុន), 2026-07-28 (ក្រោយ)និងការប្តូរទៅកំណែចាស់ដោយចេតនា។ |
| `test_fresh_captures_match_the_committed_traces` | ការចាប់យកថ្មីត្រូវគ្នានឹងដានដែលបាន commit ដូច្នេះការផ្លាស់ប្តូរលើ wire ដែលកើតឡើងដោយស្ងាត់ៗនឹងធ្វើឱ្យ CI បរាជ័យ។ |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` លើ `float` ប៉ារ៉ាម៉ែត្របង្កឱ្យមានកំហុស `InvalidSignature` នៅពេលអ្នកចុះបញ្ជី tool។ |
| `test_observer_refuses_legacy_without_sending_initialize` | ការសង្កេតសម័យទំនើបដែលបរាជ័យ មិនចាប់ផ្តើមការចាប់ដៃកំណែចាស់ដោយស្ងាត់ៗទេ។ |
| `test_explicit_legacy_observer_lists_without_calling_tools` | ការបើកប្រើកំណែចាស់ដាច់ដោយឡែក កត់ត្រាកំណែដែលបានចរចា ហើយរាយបញ្ជីទំព័រកាតាឡុកដោយមិនប្រតិបត្តិ tool។ |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 និង 403 នៅតែជាកំហុស មិនមែនជាការសង្កេតភាពឆបគ្នាដែលជោគជ័យទេ។ |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ការមិនបញ្ចូល `--live` នឹងបរាជ័យមុនពេលមានការតភ្ជាប់បណ្តាញ ឬឯកសារលទ្ធផលណាមួយ។ |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ការចាប់យក Learn ដែលមានកាលបរិច្ឆេទ មិនអាចឆ្លងកាត់លក្ខខណ្ឌភស្តុតាង wire ខែកក្កដាបានទេ។ |

ដើម្បីពិនិត្យចងក្រងថតនេះ សូមដំណើរការ `python -m compileall -q .`.

ត្រឡប់ទៅ [ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->