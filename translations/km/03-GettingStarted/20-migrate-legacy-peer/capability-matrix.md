# តារាងសមត្ថភាព៖ អ្វីដែលភាសានីមួយៗបញ្ជាក់បាន

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ទំព័រនេះបង្ហាញថា MCP `2026-07-28` ឥរិយាបថណាខ្លះដែលវគ្គសិក្សានេះបញ្ជាក់បានក្នុង
ភាសានីមួយៗ និងរបៀបបញ្ជាក់។ ក្រឡានីមួយៗមានស្ថានភាពមួយក្នុងចំណោម៖

- **បានសាកល្បង**: មានការសាកល្បងក្នុង CI គំរូដែលអនុវត្តឥរិយាបថនេះ ហើយបរាជ័យដោយ
  មូលហេតុត្រឹមត្រូវ។ ក្រឡាបញ្ជាក់ឈ្មោះតេស្ត។
- **រំពឹងថាមិនគាំទ្រ**: SDK ដែលបានកំណត់កំណែ មិនផ្តល់លក្ខណៈពិសេសនេះទេ។ នេះជា
  ដែនកំណត់ដែលដឹងច្បាស់ មិនមែនជាការបរាជ័យទេ។
- **មិនបានបង្កើត**: វគ្គសិក្សានេះមិនមានឧទាហរណ៍សម្រាប់គូនេះទេ។ ក្រឡាបញ្ជាក់
  មូលហេតុ។
- **មិនទាន់បានផ្ទៀងផ្ទាត់**: មានឧទាហរណ៍ ឬកំណាត់កូដ ប៉ុន្តែគ្មានតេស្តក្នុងឃ្លាំងនេះ
  អនុវត្តឥរិយាបថនេះទេ។ ក្រឡាបញ្ជាក់មូលហេតុ។

Go គ្រាន់តែជាជួរឈរយោងប៉ុណ្ណោះ។ វគ្គសិក្សានេះមិនមានផ្នែក Go ទេ ដូច្នេះគ្មានក្រឡា Go ណាមួយត្រូវបាន
វាយតម្លៃទេ។ សូមមើលកំណត់ចំណាំយោង [អំពី Go និង Ruby](cards/reference-go-ruby.md).

បានពិនិត្យចុងក្រោយនៅ 2026-12-05 ធៀបនឹងកំណែកំណត់ក្នុង [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 ជាមួយ Node adapter 2.1.2, C# 2.4.1, Java
2.2.0 និង Rust `rmcp` 3.12.1។ ក្រឡាទាំងអស់ដែលមានស្ថានភាព «បានសាកល្បង» បានឆ្លងកាត់ក្នុងការដំណើរការ CI គំរូក្នុងមូលដ្ឋាន
នៅ 2026-12-04 និង 2026-12-05។

> [!IMPORTANT]
> តារាងនេះមិនធានាគ្រប់ក្រឡាទាំងអស់ទេ។ API ទំនើបរបស់ Java 2.2.0 មិនមានការគាំទ្រ Tasks ទេ
> ចំណុចបញ្ចប់ Foundry ដែលបង្ហោះពីរមិនបញ្ជាក់កំណែ wire ទេ ហើយ
> វគ្គសិក្សានេះមិនមានម៉ូឌុល Go ទេ។ កំណត់មូលដ្ឋានទំព័រនេះឡើងវិញ ដោយផ្អែកតែលើ
> កំណែ MCP មានស្លាកថេរប៉ុណ្ណោះ។

## ពិធីការស្នូល

| ឥរិយាបថ | Python | TypeScript | C# | Java | Rust | Go (យោង) |
| --- | --- | --- | --- | --- | --- | --- |
| ប្រតិចារឹក wire រួមដែលមានប្រាំបួនជំហាន៖ ការរកឃើញ, `_meta`, `-32022`, `tools/list` ជាសំណើទំនើបដំបូង, អត្តសញ្ញាណជាជម្រើស | បានសាកល្បង៖ [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) ទល់នឹង `solution/python` | បានសាកល្បង៖ `npm test` ដំណើរការ `test_transcript.py` ទល់នឹង `solution/typescript` | បានសាកល្បង៖ `test_transcript.py` ទល់នឹង `solution/dotnet` | បានសាកល្បង៖ `test_transcript.py` ទល់នឹង `solution/java` | បានសាកល្បង៖ `test_transcript.py` ទល់នឹង `solution/rust` | សម្រាប់យោងប៉ុណ្ណោះ |
| ចំណុចទាញគ្មានស្ថានភាព ដែលភ្ជាប់នឹងអ្នកហៅឆ្លងកាត់ច្បាប់ចម្លងច្រើន (M1) | បានសាកល្បង៖ [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | បានសាកល្បង៖ ស្គ្រីបដូចគ្នាតាមរយៈ `npm test` | បានសាកល្បង៖ ស្គ្រីបដូចគ្នាទល់នឹង `solution/dotnet` | បានសាកល្បង៖ `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | បានសាកល្បង៖ `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | សម្រាប់យោងប៉ុណ្ណោះ |
| ពិនិត្យកំណែតាមសំណើនីមួយៗលើ stdio (M2) | បានសាកល្បង៖ `17 test_protocol.py` | បានសាកល្បង ដោយមានដំណោះស្រាយជំនួសដែលមានស្លាក៖ SDK 2.4.0 `serveStdio` ពិនិត្យតែសំណើដំបូងប៉ុណ្ណោះ។ សូមមើល [កាត TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | បានសាកល្បង៖ `17 test_protocol.py` | បានសាកល្បង៖ `17 test_protocol.py` | បានសាកល្បង៖ `17 test_protocol.py` | សម្រាប់យោងប៉ុណ្ណោះ |
| កម្មវិធីអតិថិជន SDK កំណត់កំណែ (`ProtocolVersion`, លទ្ធផលមានរចនាសម្ព័ន្ធដែលអាចជា null, មាតិកាដែលមានចំណារពន្យល់) | បានសាកល្បង៖ [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | បានសាកល្បង៖ [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | បានសាកល្បង៖ [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | មិនទាន់បានផ្ទៀងផ្ទាត់៖ កាត Java បង្ហាញកម្មវិធីអតិថិជនទំនើប ប៉ុន្តែមានតែម៉ាស៊ីនបម្រើ និងកម្មវិធីអតិថិជន URL ប៉ុណ្ណោះដែលមានតេស្ត | បានសាកល្បង៖ `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | សម្រាប់យោងប៉ុណ្ណោះ |
| ការត្រឡប់ទៅប្រើជំនាន់ចាស់សម្រាប់ peer ចាស់, ការការពារការបន្ថយសមត្ថភាពដោយស្ងាត់ៗ, មិនគាំទ្រធៀបនឹងបរាជ័យ (មេរៀន 3.20) | បានសាកល្បង៖ [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), តេស្ត 25 រួមទាំងការត្រួតពិនិត្យភស្តុតាងពីចម្ងាយដែលមានកាលបរិច្ឆេទ | បានសាកល្បង៖ [`solution/typescript`](solution/typescript/README.md), 30 `node --test` ករណី រួមទាំងកំហុសសិទ្ធិដែលមិនបន្ថយកំណែ និងកំហុស `structuredContent` | បានសាកល្បង៖ [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, ការត្រួតពិនិត្យ 7; SDK ត្រឡប់ទៅប្រើជំនួសនៅពេលមានកំហុស `-32010` ពិនិត្យ stdio ដូច្នេះ wrapper មន្ទីរពិសោធន៍បដិសេធវា | បានសាកល្បង៖ [`solution/java`](solution/java/README.md), តេស្ត JUnit 19 លើ API ទំនើបរបស់ SDK 2.2.0; គ្មានការត្រឡប់ទៅប្រើជំនួសដោយស្វ័យប្រវត្តិទេ ដូច្នេះការបន្ថយកំណែត្រូវជ្រើសចូលដោយច្បាស់ ហើយកម្មវិធីអតិថិជនតឹងរ៉ឹងនឹងបង្ហាញបរាជ័យឱ្យឃើញ | បានសាកល្បង៖ [`solution/rust`](solution/rust/README.md), 13 `cargo test` ករណី; `Discover` បដិសេធ `-32010`, `Auto` ត្រឡប់ទៅប្រើជំនួស | សម្រាប់យោងប៉ុណ្ណោះ |
| ការអនុលោមតាមស្តង់ដារពីប្រភពដើម, `0.2.0-alpha.12` នៅ `c37eec8` | បានសាកល្បង៖ សេណារីយ៉ូកម្មវិធីអតិថិជន SDK ចាំបាច់ចំនួន 32 និងការត្រួតពិនិត្យអវិជ្ជមានសម្រាប់តួនាទីទាំងពីរក្នុង [`conformance.yml`](../../../../.github/workflows/conformance.yml). ឧបករណ៍សាកល្បងយោងឆ្លងកាត់សេណារីយ៉ូម៉ាស៊ីនបម្រើចាំបាច់ចំនួន 37/ដោយគ្មានមូលដ្ឋានកំណត់; វាមិនបញ្ជាក់វិញ្ញាបនបត្រសម្រាប់ម៉ាស៊ីនបម្រើ canonical basket ទេ ដែលនៅតែមានការត្រួតពិនិត្យចំនួន 29 ដែលដាក់ស្លាកថា `not implemented in lesson scope`. [ឧបករណ៍សាកល្បង mock របស់កម្មវិធីអតិថិជនមួយ ត្រូវបានកំណត់ច្បាស់ថាជាជំនាន់ចាស់](../../.github/conformance/README.md#sdk-client-and-negative-client) | មិនបានបង្កើត៖ តាមការរចនាមានភាសា canonical តែមួយ | មិនបានបង្កើត៖ តាមការរចនាមានភាសា canonical តែមួយ | មិនបានបង្កើត៖ តាមការរចនាមានភាសា canonical តែមួយ | មិនបានបង្កើត៖ តាមការរចនាមានភាសា canonical តែមួយ | សម្រាប់យោងប៉ុណ្ណោះ |

## លំនាំអន្តរកម្ម

| ឥរិយាបថ | Python | TypeScript | C# | Java | Rust | Go (យោង) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID សំណើថ្មី, ស្ថានភាពចងភ្ជាប់ដែលមិនបង្ហាញខាងក្នុង (M7) | បានសាកល្បង៖ [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | បានសាកល្បង៖ `npm test` ដំណើរការ `18 test_protocol.py` | បានសាកល្បង៖ `18 test_protocol.py` ទល់នឹង `solution/dotnet` | មិនបានបង្កើត៖ ឧទាហរណ៍ Java 3.18 គឺជាកម្មវិធីអតិថិជនរបៀប URL ប៉ុណ្ណោះ | មិនបានបង្កើត៖ គ្មានឧទាហរណ៍ Rust 3.18; [កាត Rust](cards/rust.md) រៀបរាប់ប្រភេទការឆ្លើយតបដែលយល់ដឹងអំពី MRTR | សម្រាប់យោងប៉ុណ្ណោះ |
| មិនស្គាល់ `resultType` ត្រូវបានបដិសេធ; អវត្តមានមានន័យថាបញ្ចប់ តែសម្រាប់ peer ជំនាន់មុនប៉ុណ្ណោះ (M8) | បានសាកល្បង៖ [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | មិនបានបង្កើត | មិនបានបង្កើត | បានសាកល្បង៖ [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) សរសេរឡើងវិញមួយ `resultType` | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ការស្នើព័ត៌មានក្នុងរបៀប URL៖ គោលដៅត្រឹមត្រូវ, ការយល់ព្រម, មិនទាញយកជាមុន, សាកល្បងម្តងទៀតដើម្បីទទួលលទ្ធផល (m11) | បានសាកល្បង៖ [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | មិនបានបង្កើត | មិនបានបង្កើត | បានសាកល្បង (ភាពស្មើគ្នានៃកម្មវិធីអតិថិជន): `UrlClientTest` និង `parity_check.py` | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| `subscriptions/listen`: បញ្ជាក់, ត្រង, ស្តាប់ឡើងវិញ, មិនចាក់ឡើងវិញ; ដំណើរការនៅលើស្ទ្រីមការហៅ (M4, M9) | បានសាកល្បង៖ [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | មិនបានបង្កើត៖ សេចក្តីសង្ខេបស្នើសុំ TS ឬ Python | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ឃ្លាំងសម្ងាត់ឯកជនឆ្លងកាត់បរិបទការអនុញ្ញាត; `listChanged` ធ្វើឱ្យមិនត្រឹមត្រូវតែម្តង (m5) | បានសាកល្បង៖ [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | បានសាកល្បង៖ [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |

## ផ្នែកបន្ថែម

| ឥរិយាបថ | Python | TypeScript | C# | Java | Rust | Go (យោង) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (មានស្ថិរភាព) មានជម្រើសត្រឡប់ទៅបង្ហាញជាអត្ថបទ | មិនបានបង្កើត | បានសាកល្បង៖ [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| Tasks (បេតា): ជ្រើសចូល, ស្ទង់ស្ថានភាព, `tasks/update`, បោះបង់, ចងភ្ជាប់អ្នកហៅ, ចាប់ផ្តើមឡើងវិញ (M6) | បានសាកល្បង៖ [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | មិនបានបង្កើត | បានសាកល្បង៖ [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ជាមួយ `ModelContextProtocol.Extensions.Tasks` | រំពឹងថាមិនគាំទ្រ៖ API ទំនើបរបស់ Java SDK 2.2.0 មិនមានការគាំទ្រ Tasks ទេ | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ការចរចាផ្នែកបន្ថែម ដោយមាន និងគ្មានផ្នែកបន្ថែម (m1) | បានសាកល្បង៖ `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | មិនបានបង្កើត | បានសាកល្បង៖ `SelfTest.cs` | រំពឹងថាមិនគាំទ្រ៖ គ្មានផ្នែកបន្ថែម Java ណាដែលសាកល្បង | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ព្រឹត្តិការណ៍ (បេតា) ជាជម្រើស | បានសាកល្បង៖ `test_events.py` | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ការអនុញ្ញាតដែលគ្រប់គ្រងដោយសហគ្រាស និងព័ត៌មានសម្ងាត់របស់កម្មវិធីអតិថិជន (មានស្ថិរភាព) | បានសាកល្បង៖ [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | បានសាកល្បង៖ [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), កិច្ចសន្យាស្នូលប៉ុណ្ណោះ | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |

## ការដឹកជញ្ជូន, gateway និងការអនុញ្ញាត

| ឥរិយាបថ | Python | TypeScript | C# | Java | Rust | Go (យោង) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ផ្គូផ្គងនឹងតួអត្ថបទ; `400` ជាមួយ `-32020` (m4) | បានសាកល្បង៖ [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | បានសាកល្បង៖ [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| ក្បាលសំណើដែលបានបញ្ជូនបន្តមិនផ្តល់សិទ្ធិទេ; ការបដិសេធ scope និងការបង្កើនកម្រិត | បានសាកល្បង៖ `test_gateway.py` | បានសាកល្បង៖ `gateway.test.ts` | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| បរិបទ trace របស់ W3C ឆ្លងកាត់ hop (m2) | បានសាកល្បង៖ `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | បានសាកល្បង៖ `gateway.test.ts` | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| RFC 9207 `iss` ពិនិត្យមុនសំណើ token (m7) | បានសាកល្បង៖ `test_gateway.py` តេស្តបង្កើនកម្រិត; `test_enterprise_auth.py` | បានសាកល្បង៖ [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |
| CIMD ជាមុន, DCR ជាជម្រើសត្រឡប់ទៅប្រើសម្រាប់ភាពឆបគ្នា (D4, m8) | បានសាកល្បង៖ `test_enterprise_auth.py` តេស្តចុះឈ្មោះ | បានសាកល្បង៖ [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | មិនបានបង្កើត | មិនបានបង្កើត | មិនបានបង្កើត | សម្រាប់យោងប៉ុណ្ណោះ |

## ការសង្កេតពីចម្ងាយ

នៅ **2026-12-05 ម៉ោង 01:47 UTC**, Python `mcp==2.3.0` បានសង្កេតឃើញចំណុចបញ្ចប់ Microsoft សាធារណៈ
Learn។ ការចាប់យកដែលមាន [កាលបរិច្ឆេទ និងការបង្កើតឡើងវិញ](remote-observations/README.md)
បែងចែកការស្ទង់សាកល្បងទំនើបដែលបរាជ័យ ចេញពីការតភ្ជាប់ជំនាន់ចាស់ដែលបានជ្រើសរើសដោយច្បាស់។

| ឥរិយាបថពីចម្ងាយ | ភស្តុតាង និងស្ថានភាព |
| --- | --- |
| ខែកក្កដា `server/discover` | បានសង្កេតឃើញថាមិនគាំទ្រ៖ HTTP 200 មាន `-32601`. កម្មវិធីអតិថិជនតឹងរ៉ឹងបានបដិសេធការបន្ថយកំណែ; មិនបានបញ្ជាក់ថាខែកក្កដាមានការគាំទ្រទេ។ |
| ការចាប់ផ្តើម និងការរាយបញ្ជីកាតាឡុកជំនាន់ចាស់ | បានសង្កេតឃើញ៖ ការតភ្ជាប់ដាច់ដោយឡែកមួយបានចរចាបាន **2025-06-18** ហើយរាយបញ្ជីឧបករណ៍សាធារណៈចំនួនបី។ មិនបានហៅឧបករណ៍ណាមួយទេ។ |
| ការអនុញ្ញាត, ការជាវ, ផ្នែកបន្ថែម និងការប្រតិបត្តិឧបករណ៍ | មិនទាន់បានផ្ទៀងផ្ទាត់៖ មានតែទិន្នន័យមេតាប៉ុណ្ណោះ; មិនបានសាកល្បងសមត្ថភាពដែលបានប្រកាសទេ។ |
| ចំណុចបញ្ចប់ដែលបង្ហោះដោយ Foundry Toolbox | មិនទាន់បានផ្ទៀងផ្ទាត់៖ មិនបានប្រើចំណុចបញ្ចប់គម្រោង ឬព័ត៌មានសម្ងាត់ទេ។ [3.16](../16-foundry-toolbox/README.md) និង [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) នៅតែមានការកត់សម្គាល់ប្រុងប្រយ័ត្ន; កម្មវិធីអតិថិជនរបស់វាប្រើឯកសារសាកល្បងក្នុងមូលដ្ឋាននៅក្នុង CI។ |
| Inspector, VS Code និង host អន្តរកម្មផ្សេងទៀត | មិនទាន់បានផ្ទៀងផ្ទាត់តាមការសង្កេតនេះទេ៖ វាប្រើកម្មវិធីអតិថិជន Python SDK មិនមែន host ទាំងនោះទេ។ |

ការត្រួតពិនិត្យក្នុងមូលដ្ឋាន `RemoteObservationTests` ពិនិត្យការចាប់យកទាំងនេះដោយមិនភ្ជាប់ទៅ
Microsoft Learn រួមទាំងការអះអាងអវិជ្ជមានដែលមិនបញ្ជាក់ថាខែកក្កដា
គាំទ្រទេ។ ចំណុចបញ្ចប់ដែលបានបង្ហោះអាចផ្លាស់ប្តូរដោយឯករាជ្យពី SDK របស់វា ឬពីរូបថតស្ថានភាពទាំងនេះ
កុំចាត់ទុកការសង្កេតមួយថាជាការធានាអំពីពិធីការឡើយ។

## របៀបធ្វើបច្ចុប្បន្នភាពទំព័រនេះ

1. បន្ថែម ឬផ្លាស់ប្តូរក្រឡាមួយ លុះត្រាតែមានតេស្តដែល CI សម្រាប់គំរូដំណើរការ ឬមានការបញ្ជាក់ពី
   មូលហេតុដែលមិនទាន់បានផ្ទៀងផ្ទាត់។
2. កត់ត្រាកាលបរិច្ឆេទ និងកំណែ SDK ដែលអ្នកបានពិនិត្យ។
3. ប្រសិនបើ SDK បន្ថែមមុខងារមួយដែលត្រូវបាន **រំពឹងថាមិនគាំទ្រ**, ផ្លាស់ប្តូរក្រឡា
   តែបន្ទាប់ពីតេស្តជោគជ័យប៉ុណ្ណោះ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->