# លំហាត់ old-peer ក្នុង Rust

> មេរៀននេះផ្តោតលើ [ការបញ្ជាក់លក្ខណៈ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

គម្រោង Cargo នេះដំណើរការលំហាត់/រវាង peer ទំនើប និង peer ចាស់ ដោយប្រើ
SDK ផ្លូវការរបស់ Rust, `rmcp` 3.12.1។ តេស្តចាប់ផ្តើម peer Python ដែលបានបង្កក នៅក្នុង
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ភ្ជាប់ដោយប្រើ lifecycle mode នីមួយៗរបស់ rmcp ហើយកត់ត្រា
សារ JSON-RPC ទាំងអស់។ វាបញ្ជាក់ថាបានដំណើរការ revision ណា បរាជ័យនៅពេល downgrade ដោយស្ងាត់
ហើយរាយការណ៍ feature ដែលមិនគាំទ្រ ខុសពី feature ដែលបរាជ័យ។
សូមអាន [មេរៀន](../../README.md) និង
[កាតផ្លាស់ប្តូរ Rust](../../cards/rust.md) ជាមុនសិន។

## តម្រូវការជាមុន

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`)។ crate កំណត់ជាក់លាក់
  `rmcp = "=3.12.1"`ហើយ `Cargo.lock` ត្រូវបាន commit ដូច្នេះត្រូវបញ្ជូន
  `--locked`.
- Python 3.13 នៅលើ `PATH` ជា `python`។ peer ប្រើតែ standard library ប៉ុណ្ណោះ
  ដូច្នេះមិនចាំបាច់ដំឡើងអ្វីទេ។ ដើម្បីប្រើ interpreter ផ្សេង សូមកំណត់អថេរ `PYTHON`
  បរិស្ថានទៅកាន់ផ្លូវរបស់វា។

តេស្ត HTTP ប្រើ reqwest transport របស់ rmcp ដោយគ្មាន TLS ដូច្នេះការស្ថាបនាមិន
ត្រូវការកម្មវិធីចងក្រង C ទេ។ នៅលើ Windows GNU toolchain សូមអនុវត្តតាម
[កំណត់ចំណាំអំពី Windows GNU toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
ពីមេរៀនទី 17។

## ដំណើរការតេស្ត

ពីថតនេះ៖

```powershell
cargo test --locked
```

រំពឹងថានឹងមានបន្ទាត់លទ្ធផលបួន គឺមួយសម្រាប់ binary តេស្តនីមួយៗ៖

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ត្រូវការពេលប្រហែល 13 វិនាទី ពីព្រោះ `Auto` រង់ចាំ 10 វិនាទី
សម្រាប់ peer ដែលមិនឆ្លើយតប មុនពេលប្តូរទៅវិធីផ្សេង។ ការចាប់ផ្តើមនីមួយៗដំណើរការក្រោមកំណត់ពេល
ដូច្នេះ peer ដែលខូចនឹងធ្វើឱ្យតេស្តបរាជ័យ ជំនួសឱ្យការជាប់គាំង។

## អ្វីខ្លះនៅក្នុងគម្រោង

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) មាន helper functions។ ពួកវាធ្វើត្រាប់តាម
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` រុំព័ទ្ធ transport របស់ client rmcp ណាមួយ ហើយសរសេរសារនីមួយៗទៅក្នុង
    `Trace`ដោយមានទម្រង់ដូចគ្នា `{"dir", "message"}` នឹង trace របស់ Python។
  - `connect` ហៅ `serve_with_lifecycle` នៅក្នុង `tokio::time::timeout`.
  - `refuse_downgrade` បរាជ័យ លុះត្រាតែ rmcp ជ្រើសរើស 2026-07-28។
  - `prove_revision` និង `require_modern` សម្រេចពី trace តែមួយគត់ថា
    បានដំណើរការ revision ណា។
  - `try_tool` និង `try_resources` ត្រឡប់ `ok`, `unsupported`ឬ `failed`.
  - `check_output` ពិនិត្យ `structuredContent` ធៀបនឹង
    `outputSchema`។ វាគ្របដណ្តប់ `type`, `properties`, `required`និង `items`,
    ដែលគ្រប់គ្រាន់សម្រាប់ tool របស់មេរៀននេះ។ ក្នុងបរិស្ថាន production សូមប្រើកម្មវិធីផ្ទៀងផ្ទាត់ JSON Schema ពេញលេញ
    ។
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) គ្របដណ្តប់ពីរបៀបដែល `Discover` និង `Auto`
  ជ្រើសរើស revision។
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) គ្របដណ្តប់ការឆ្លើយតប Streamable HTTP។
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) គ្របដណ្តប់លទ្ធផលដែលមិនគាំទ្រ និងលទ្ធផលបរាជ័យ
  ព្រមទាំង output schema។

peer មានដូចខាងក្រោម៖

| Peer | ឥរិយាបថ |
| --- | --- |
| `auth_error_peer.py` ជាមួយ `WEATHER_TOKEN=let-me-in` | ម៉ាស៊ីនមេ 2026-07-28 ដែលតឹងរ៉ឹង។ វាបដិសេធ `initialize` ជាមួយ `-32022`។ បើគ្មាន token `get_forecast` ត្រឡប់ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | ម៉ាស៊ីនមេ 2025-11-25 ដែលបានបង្កក និងមានតែសមត្ថភាព `tools` ប៉ុណ្ណោះ។ `<reply>` កំណត់របៀបឆ្លើយតបរបស់វា `server/discover`. |
| `broken_peer.py --mode silent` | អានសំណើ ហើយមិនឆ្លើយតបឡើយ។ |
| `http_peer.py --discover-status <status>` | ម៉ាស៊ីនមេ Streamable HTTP 2025-11-25 ដែលបានបង្កក ហើយឆ្លើយតប `server/discover` ជាមួយ `<status>`. |

## អ្វីដែលតេស្តនីមួយៗបញ្ជាក់

| តេស្ត | អ្វីដែលវាបញ្ជាក់ | វិធាន Spec |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` ជ្រើសរើស 2026-07-28។ ទិន្នន័យលើខ្សែបញ្ជូនគឺ `server/discover`, `tools/list`, `tools/call`ដោយគ្មាន `initialize`. `get_forecast` ត្រឡប់ `structuredContent` ដែលត្រូវនឹងរបស់វា `outputSchema`ហើយ `require_modern` ទទួលយក trace។ | client ដែលគាំទ្រទាំងពីរសម័យ "**គួរតែ** សាកសួរដោយប្រើ `server/discover` មុនពេលផ្ញើសំណើផ្សេងទៀតណាមួយ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | ទល់នឹង `-32601`, `-32602`ហើយ `-32000`, `Discover` ត្រឡប់កំហុសរបស់ peer បន្ទាប់ពីផ្ញើតែ `server/discover`. `Auto` ផ្ញើ `initialize` នៅ 2025-11-25 ហើយជ្រើសរើស 2025-11-25 ហើយ `refuse_downgrade` ចាប់កំហុសនោះបាន។ លទ្ធផល `{}` បញ្ឈប់ mode ទាំងពីរដោយមាន `ExpectedInitResult`។ ទល់នឹង peer ទំនើប `Auto` ក៏ជ្រើសរើស 2026-07-28 ដែរ។ | "ការប្តូរទៅវិធីបម្រុង **មិនត្រូវ** ពឹងផ្អែកលើកូដកំហុសជាក់លាក់តែមួយទេ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))។ client ដែលគាំទ្រតែសម័យទំនើប បើប្រើជាមួយម៉ាស៊ីនមេចាស់ នឹងបរាជ័យ៖ "នៅលើ stdio client **គួរតែ** ផ្ញើ `server/discover` ជាមុន ដើម្បីឱ្យបរាជ័យដោយអាចកំណត់បាន។ បន្ទាប់មក client បង្ហាញកំហុសដែលអាចចាត់វិធានការបានទៅអ្នកប្រើ" ([ការកំណត់កំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | បើគ្មាន `legacy_version`ការប្តូរទៅវិធីបម្រុង `initialize` ស្នើសុំ 2026-07-28 ដែលជា `ClientConfig` កំណែ។ peer ចាស់នៅតែឆ្លើយតបជា 2025-11-25។ | ឥរិយាបថរបស់ SDK។ សូមមើល [កាត](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | ការការពារ trace បដិសេធ trace 2025-11-25 ទោះបីការហៅ tool ដំណើរការក៏ដោយ។ ការហៅដែលបរាជ័យ `Discover` ទុកឱ្យមាន trace ដែលមិនទាន់បានបញ្ជាក់ ហើយការការពារក៏បដិសេធវាដែរ។ | វិធានការកំណត់កំណែដូចគ្នា៖ បង្ហាញកំហុសដែលអាចចាត់វិធានការបាន កុំដំណើរការដោយស្ងាត់។ |
| `silent_peers_are_bounded` | `Auto` ប្តូរទៅវិធីបម្រុងក្រោយពេលស្ងាត់ 10 វិនាទី។ `Discover` មិនត្រឡប់ដោយខ្លួនឯងទេ ដូច្នេះកំណត់ពេលរបស់អ្នកហៅ (នៅទីនេះគឺ 3 វិនាទី) បញ្ឈប់វា។ បន្ទាប់ពី `Auto` ប្តូរទៅវិធីបម្រុង វារង់ចាំលើ `initialize` ដោយគ្មានកំណត់ពេលផ្ទាល់ខ្លួន ដូច្នេះ peer ដែលឈប់ដំណើរការនឹងត្រូវបញ្ឈប់តែដោយកំណត់ពេលរបស់អ្នកហៅប៉ុណ្ណោះ (នៅទីនេះគឺ 13 វិនាទី). | peer ដែល "មិនឆ្លើយតបក្នុងរយៈពេលកំណត់សមស្រប" គឺជ peer ចាស់ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 ឬ 403 នៅលើ `server/discover` បញ្ឈប់ mode ទាំងពីរ ដោយមាន `WWW-Authenticate` challenge ពី `auth_challenge()`។ គ្មានមួយណាផ្ញើ `initialize`. | 401 និង 403 កើតចេញពី [ការអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)មិនមែនការកំណត់កំណែទេ ដូច្នេះវាមិនមែនជាភស្តុតាងបញ្ជាក់សម័យទេ (គោលការណ៍របស់មេរៀន). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp បម្លែង 400 ទទេឱ្យទៅជា `-32600`. `Discover` ត្រឡប់វា។ `Auto` ប្តូរទៅ 2025-11-25។ | client ដែលគាំទ្រទាំងពីរសម័យ "**អាច** រកឃើញថាម៉ាស៊ីនមេប្រើសម័យណា ដោយសាកល្បងសំណើទំនើបជាមុន។ នៅលើ `400 Bad Request`client **គួរតែ** ពិនិត្យតួសារឆ្លើយតប មុនពេលប្តូរទៅវិធីបម្រុង" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | peer ចាស់គ្មានសមត្ថភាព `resources` និងគ្មាន tool `get_alerts` ទាំងពីរមិន `unsupported`ហើយទិន្នន័យលើខ្សែបញ្ជូនគ្មាន `resources/list` និងមានតែ `tools/call`សម្រាប់ `get_forecast`. | ភាគីទាំងពីរ **ត្រូវតែ** "ប្រើតែសមត្ថភាពដែលបានចរចាព្រមព្រៀងដោយជោគជ័យប៉ុណ្ណោះ" ([lifecycle 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | បើគ្មាន token `get_forecast` ត្រឡប់ `-32010`។ លទ្ធផលគឺ `failed`client នៅតែប្រើ 2026-07-28 ហើយគ្មានអ្វីផ្ញើ `initialize`ក្នុង mode ទាំងពីរ។ | មានតែការសាកសួរប៉ុណ្ណោះដែលសម្រេចថាជាសម័យណា។ ការហៅដែលបរាជ័យ គឺជាការបរាជ័យក្នុងការស៊ើបអង្កេត (គោលការណ៍របស់មេរៀន). |
| `a_guarded_discover_fails_both_modes` | នៅពេល peer បដិសេធ `server/discover` ជាមួយ `-32010`, `Discover` ត្រឡប់ `-32010`. `Auto` ចាត់ទុកវាជា peer ចាស់ ផ្ញើ `initialize`ហើយត្រឡប់ `LegacyFallbackFailed` ជាមួយ `-32010` និងរបស់ peer តឹងរ៉ឹង `-32022`. | អ្វីក៏ដោយក្រៅពីកំហុសទំនើបដែលស្គាល់ "បញ្ជាក់ថាជាម៉ាស៊ីនមេចាស់" ([ការកំណត់កំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))។ គោលការណ៍របស់មេរៀនមិនប្តូរទៅវិធីបម្រុងពេលមានកំហុសសិទ្ធិទេ។ ក្នុង Rust សូមប្រើ `Discover` សម្រាប់ករណីនោះ។ |
| `output_that_breaks_the_schema_is_a_failure` | ជាមួយ `--bad-output`របស់ rmcp `call_tool` ត្រឡប់ `structuredContent` មិនត្រឹមត្រូវ ជាលទ្ធផលជោគជ័យ។ `try_tool` រាយការណ៍ `failed`ក្នុងសម័យទាំងពីរ។ | "ម៉ាស៊ីនមេ **ត្រូវតែ** ផ្តល់លទ្ធផលមានរចនាសម្ព័ន្ធ ដែលអនុលោមតាម schema នេះ។ Client **គួរតែ** ផ្ទៀងផ្ទាត់លទ្ធផលមានរចនាសម្ព័ន្ធធៀបនឹង schema នេះ" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

តេស្ត unit ពីរនៅក្នុង `src/lib.rs` ពិនិត្យ `check_output` និងថា
`prove_revision` កំណត់សម្គាល់សំណើដែលគ្មានកំណែ 2026-07-28 `_meta` ។

## អ្វីដែល rmcp ធ្វើ និងមិនធ្វើ

យើងបានសង្កេតឃើញឥរិយាបថទាំងនេះក្នុង rmcp 3.12.1។ បន្ទាត់កូដប្រភពមាននៅក្នុង
[កាតផ្លាស់ប្តូរ Rust](../../cards/rust.md).

- `Discover` មិនដែលប្តូរទៅវិធីបម្រុងទេ។ វាត្រឡប់កំហុសរបស់ peer ហើយវាគ្មាន
  កំណត់ពេលផ្ទាល់ខ្លួនទេ។
- `Auto` ប្តូរទៅវិធីបម្រុងចំពោះកំហុស JSON-RPC ណាមួយដែលឆ្លើយតបនឹងការសាកសួរ លើកលែងតែកំហុសទំនើប
  ទាំងនេះ `-32022`, `-32021`និង `-32020`។ តេស្តបង្ហាញករណីនេះសម្រាប់ `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)និង `-32010`។ វាក៏ប្តូរទៅវិធីបម្រុងក្រោយ
  ពេលស្ងាត់ 10 វិនាទីផងដែរ។ កំណត់ពេលនេះមិនអាចកំណត់រចនាសម្ព័ន្ធបានទេ។
- បន្ទាប់ពី `Auto` ប្តូរទៅវិធីបម្រុង សំណើ `initialize` គ្មានកំណត់ពេលទេ។ រុំព័ទ្ធ
  ការចាប់ផ្តើមក្នុង `tokio::time::timeout` mode ទាំងពីរ។
- ការឆ្លើយតបជោគជ័យដែលមិនមែនជា `DiscoverResult`ដូចជា `{}`បញ្ឈប់ mode ទាំងពីរ
  ដោយមាន `ExpectedInitResult`។ តារាង stdio របស់មេរៀនចាត់ទុកការឆ្លើយតបនោះថាជា
  peer ចាស់ ដូច្នេះ `Auto` មិនប្តូរទៅវិធីបម្រុងនៅករណីដែលមេរៀនបញ្ជាក់ថាអាចប្តូរបានទេ។
- តាម HTTP 401 ឬ 403 នៅតែជាកំហុស transport ដូច្នេះ `Auto` មិន
  បន្ថយកំណែទេ។ `auth_challenge()` ត្រឡប់តម្លៃ `WWW-Authenticate` សម្រាប់ទាំងពីរ ប៉ុន្តែ
  គឺ `is_authorization_required()` សម្រាប់ `true` តែ 401 ប៉ុណ្ណោះ។
- rmcp មិនពិនិត្យ `structuredContent` ធៀបនឹង `outputSchema` លើ
  client ទេ។ សូមផ្ទៀងផ្ទាត់វាដោយខ្លួនឯង ដូចដែល `try_tool` ធ្វើ។

## មិនបានផ្ទៀងផ្ទាត់

- **វេទិកាផ្សេងៗ.** យើងបានដំណើរការតេស្តតែនៅលើ Windows ជាមួយ
  `x86_64-pc-windows-gnu` toolchain ប៉ុណ្ណោះ។ មិនបាន
  ដំណើរការ build សម្រាប់ Linux, macOS និង MSVC ទេ។
- **ការធ្វើទ្រង់ទ្រាយ និង lint.** `rustfmt` និង `clippy` មិនបានដំឡើងនៅក្នុង
  toolchain សម្រាប់ការផ្ទៀងផ្ទាត់ទេ ដូច្នេះ `cargo fmt --check` និង `cargo clippy` មិនបាន
  ដំណើរការទេ។
- **មិនបានគ្របដណ្តប់.** តេស្តមិនសាកល្បង `-32022` ការសាកល្បងឡើងវិញ
  `-32020` ឬ `-32021` លើការសាកសួរ MRTR `input_required` ជុំ ឬ
  ផ្នែកបន្ថែម Tasks ទេ។ គ្មាន peer ដែលបានបង្កកក្នុងមេរៀននេះបង្កើតការឆ្លើយតបទាំងនោះឡើយ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->