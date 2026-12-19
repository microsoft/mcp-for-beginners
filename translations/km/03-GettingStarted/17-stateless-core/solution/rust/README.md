# ស្នូលគ្មានស្ថានភាពក្នុង Rust

> មេរៀននេះផ្តោតលើ [សេចក្តីបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ស្វែងយល់អំពីការរកឃើញ ទិន្នន័យមេតាតាមការហៅនីមួយៗ handles ច្បាស់លាស់ និងការផ្ទៀងផ្ទាត់សិទ្ធិឆ្លងកាត់ replica
ដោយប្រើ Rust SDK ផ្លូវការ (`rmcp`). អាន
[មេរៀន និងការព្រមានអំពីអត្តសញ្ញាណដែលប្រើបានតែក្នុងម៉ាស៊ីនមូលដ្ឋាន](../../README.md) មុនពេលដំណើរការ HTTP
។ ការផ្ទេរនេះមានឧបករណ៍ ឥរិយាបថតាម wire និងតេស្តដូចគ្នានឹងកំណែ Python,
TypeScript និង C# ។

## តម្រូវការជាមុន និងការដំឡើង

ប្រើ Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). crate កំណត់
`rmcp = "=3.12.1"`; `Cargo.lock` ត្រូវបានដាក់បញ្ចូលក្នុងឃ្លាំង ដូច្នេះត្រូវបញ្ជូន `--locked`. ក្នុង
ថតនេះ៖

```powershell
cargo build --locked
```

សាងសង់មុនពេលដំណើរការ client៖ វាចាប់ផ្ដើម `server` binary ដែលនៅថតជាប់គ្នាពី
ថតដូចគ្នា។ `target` ត្រូវការ Python 3.13.17 ជាមួយ `mcp==2.3.0` សម្រាប់តែ
តេស្ត protocol រួមនៅក្នុង [ផ្ទៀងផ្ទាត់](#verify).

## ដំណើរការ

```powershell
cargo run --locked --quiet --bin client
```

លទ្ធផលរំពឹងទុក៖

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

សម្រាប់ HTTP សូមទុក server នេះឱ្យដំណើរការ។ វាបង្ហាញ
`{"url":"http://127.0.0.1:8017/mcp"}`; បញ្ជូន `--port 0` សម្រាប់ port បណ្ដោះអាសន្ន។

```powershell
cargo run --locked --quiet --bin server -- --http
```

ក្នុង terminal មួយទៀត៖

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

រំពឹងថានឹងឃើញបន្ទាត់ដូចគ្នា លើកលែងតែ `Created on A; continued on B` (លំដាប់អាចត្រូវបាន
បញ្ច្រាស). បញ្ឈប់ server ដោយចុច Ctrl+C។

## ផ្ទៀងផ្ទាត់

ដំណើរការពាក្យបញ្ជាទាំងនេះពីថតនេះ បន្ទាប់ពី `cargo build --locked`. នៅលើ macOS ឬ Linux,
ប្រើ `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

រំពឹងថានឹងឃើញ `4 passed` (តេស្ត unit) និង `2 passed` (`tests/wire.rs`) ពី Cargo, តេស្ត protocol ចំនួនប្រាំ
ដែលជោគជ័យ តេស្ត transcript មួយដែលជោគជ័យ (ជំហាន wire ចំនួនប្រាំបួន), និងឧបករណ៍ចំនួនពីរ
ដែលបានរាយបញ្ជី។ លទ្ធផល `tools/call` មាន `basket_id` និង
`"replica": "stdio"`.

កំណត់ Python harness ឱ្យប្រើ binary ដែលបានសាងសង់ មិនមែន `cargo run`ទេ។ harness នីមួយៗ
រង់ចាំ 15 វិនាទីសម្រាប់ការឆ្លើយតបនីមួយៗ ហើយការចងក្រង `cargo run` ក៏ត្រូវរាប់បញ្ចូលក្នុង
រយៈពេលរង់ចាំនោះដែរ។

## អ្វីដែល rmcp ធ្វើ និងមិនធ្វើនៅទីនេះ

rmcp 3.12.1 ផ្ដល់ជូន ដោយមិនត្រូវការកូដបន្ថែមក្នុងឧទាហរណ៍នេះ៖

- `server/discover` និងការត្រួតពិនិត្យតាមសំណើ `_meta` ។ កំណែដែលមិនគាំទ្រ
  ត្រឡប់ `-32022`; ទិន្នន័យមេតាដែលបាត់ត្រឡប់ `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`វាលជំនួយឃ្លាំងសម្ងាត់ និង `Mcp-Method`/`Mcp-Name`
  ការផ្ទៀងផ្ទាត់ header (`-32020`).
- វដ្តជីវិត client ទិន្នន័យមេតាតាមសំណើនីមួយៗ ជុំ MRTR ក្នុង
  `RunningService::call_tool`និង header HTTP ស្តង់ដារ។
- Loopback `Host` និង `Origin` ការត្រួតពិនិត្យ; ទទួលយកតែ `localhost` និង `127.0.0.1` ប្រភពដែល
  ប្រើ HTTP ប៉ុណ្ណោះ។

ឧទាហរណ៍នេះអនុវត្ត៖

- **លំដាប់ឧបករណ៍.** `ToolRouter::list_all()` តម្រៀបឧបករណ៍តាមឈ្មោះ
  (`handler/server/router/tool.rs`), ដូច្នេះ `list_tools` ត្រូវបានសរសេរដោយដៃ ដើម្បីរក្សា
  `create_basket` មុន `add_document`។ វាកំណត់ `ttlMs: 0` និង
  `cacheScope: "private"`.
- **ការសាកល្បងដោយចេតនា `1900-01-01` probe.** លើ STDIO, client ប្ដូរតម្លៃ
  `_meta` សម្រាប់សំណើមួយទៅជា `PeerRequestOptions::with_meta`។ លើ HTTP វា
  ផ្ញើ POST ដើម៖ transport របស់ SDK បន្ថែម `Mcp-Method` តែសម្រាប់
  2026-07-28 ឬថ្មីជាងនេះ (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **អត្តសញ្ញាណ replica និង gateway.** middleware របស់ axum អនុវត្ត
  token សម្រាប់ការបង្រៀន និងទទួលយកតែ Origins របស់ loopback ប៉ុណ្ណោះ។ rmcp ចម្លងសំណើ HTTP
  `Parts` ទៅក្នុងបរិបទសំណើ ដែល handler ប្រើដើម្បីអានអ្នកហៅ។
  replica ទាំងពីរ និង gateway ប្ដូរវេនគ្នា គឺជា axum មិនមែន rmcp ទេ។
- **Handles.** ឃ្លាំងទិន្នន័យ handles ចៃដន្យ 24 បៃ ការផុតកំណត់ប្រាំនាទី និង
  ដែនកំណត់ 100 កន្ត្រក ស្ថិតនៅក្នុង `Store`ហើយចែករំលែកតាមរយៈ `Arc`.

ឧទាហរណ៍នេះមិនបង្ហាញ resources ទេ ដូច្នេះវាមិនត្រួតពិនិត្យថា `resources/read`
ត្រឡប់ `-32602` សម្រាប់ resource ដែលបាត់ទេ។ វាក៏មិនសាកល្បងលទ្ធផល MRTR
`input_required` ដែរ `subscriptions/listen`ឬផ្នែកបន្ថែម Tasks ទេ។ rmcp
មាន type សម្រាប់វាទាំងអស់ ប៉ុន្តែមេរៀននេះមិនផ្ទៀងផ្ទាត់វាទេ។

### កំណត់សម្គាល់អំពី toolchain Windows GNU

យើងបានផ្ទៀងផ្ទាត់ដោយប្រើ `x86_64-pc-windows-gnu`ព្រោះ toolchain MSVC ត្រូវការ
Visual Studio Build Tools។ ជាមួយ toolchain GNU៖

- dependency `windows-link` ត្រូវការ `dlltool`, ដែលត្រូវការកម្មវិធី assembler
  (`as.exe`) ដែល toolchain Rust GNU មិនបានដាក់បញ្ចូលមកជាមួយ។
  `dlltool` ដំណើរការ `as` ពីថតផ្ទាល់ខ្លួន មិនមែនពី `PATH`ទេ ដូច្នេះចម្លង MinGW-w64
  binutils `as.exe` (និង DLLs ទៅដាក់នៅជាប់វា) ក្នុង
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`។ ការដំណើរការឡើងវិញ
  ដែលដាក់ `as.exe` តែនៅលើ `PATH` បានបរាជ័យដោយមានកំហុស `CreateProcess`.
- MinGW `dlltool` បរាជ័យនៅលើផ្លូវដែលវែងជាង 260 តួអក្សរ។ ប្រសិនបើការសាងសង់
  រាយការណ៍ថា `Can't open def file`, កំណត់ `CARGO_TARGET_DIR`ខ្លី ដូចជា
  `C:\t`។ បន្ទាប់មក binary នឹងស្ថិតនៅទីនោះ ជំនួសឱ្យ `target\debug`.

ជំហានទាំងនេះអនុវត្តតែចំពោះ toolchain Windows GNU ប៉ុណ្ណោះ។ ការសាងសង់ Linux, macOS និង MSVC
មិនត្រូវបានដំណើរការសម្រាប់ឧទាហរណ៍នេះទេ។

## ភាពខុសគ្នាក្នុងការផ្លាស់ប្ដូរ

នេះគឺជាការផ្លាស់ប្ដូរពី server និង client rmcp 2.x សម័យប្រហែល 2025-11-25 មកកាន់
ឧទាហរណ៍ 2026-07-28 នេះ។ rmcp 3.0.0 គឺជាកំណែដំបូងដែលគាំទ្រ 2026-07-28។

- **ការចាប់ផ្ដើម client.** ក្នុង rmcp 2.x, `client_config.serve(transport)` ដំណើរការ
  `initialize`បន្ទាប់មក `notifications/initialized`។ client នេះហៅ
  `serve_with_lifecycle` ដោយប្រើ
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  វាផ្ញើ `server/discover` ហើយជ្រើសរើសកំណែដែលចូលចិត្តបំផុតដំបូងគេ ដែល
  server រាយបញ្ជី។
- **ការចាប់ដៃ.** សម័យ 2025-11-25 ត្រូវបានចរចាម្ដង។ 2026-07-28 មិនមាន
  ការចាប់ដៃទេ។ server នេះរាយតែ 2026-07-28 ដូច្នេះ rmcp បដិសេធ
  `initialize` ដែលចាស់ `-32022`.
- **ទិន្នន័យមេតានៃសំណើ.** ក្នុង 2025-11-25 សម័យនោះផ្ទុកកំណែ និង
  សមត្ថភាព។ ឥឡូវនេះ សំណើនីមួយៗផ្ទុក `_meta` រួមជាមួយកំណែ protocol,
  ព័ត៌មាន client និងសមត្ថភាពរបស់ client។ server បដិសេធ
  កំណែដែលមិនគាំទ្រ (`-32022`) ឬវាលដែលបាត់ (`-32602`).
- **HTTP.** server 2025-11-25 ប្រើ `Mcp-Session-Id`, ស្ទ្រីម GET និង
  `with_stateful_mode`។ server នេះមិនផ្ញើ header session ទេ។ វាប្រើ
  `with_legacy_session_mode(false)` (ដែលប្ដូរឈ្មោះពី `with_stateful_mode`) និង
  `with_stateless_protocol_metadata_required(true)`.
- **ស្ថានភាព server.** ស្ថានភាព handler ធ្លាប់មានរយៈពេលរហូតដល់ចប់ session។ លើ HTTP ឥឡូវនេះ rmcp
  បង្កើត handler ថ្មីសម្រាប់សំណើនីមួយៗ ដូច្នេះឃ្លាំងទិន្នន័យកន្ត្រកស្ថិតនៅខាងក្រៅ
  វា។
- **លទ្ធផលឧបករណ៍.** `call_tool` ធ្លាប់ត្រឡប់ `CallToolResult`។ ឥឡូវនេះវា
  ត្រឡប់លទ្ធផលដែលស្គាល់ MRTR `CallToolResponse`; `.into()` បម្លែង
  `CallToolResult`.
- **គោលការណ៍កំណែ.** កំណែធ្លាប់ត្រូវបានកំណត់ដោយប្រយោល។ ឥឡូវនេះ
  `supported_protocol_versions()` និង `get_info().with_protocol_version(...)`
  បញ្ជាក់ថាជា 2026-07-28។ client ប្រើ `Discover`មិនមែន `Auto`ទេ ដូច្នេះ peer ចាស់
  នឹងបង្កកំហុស មិនមែនបន្ថយកំណែដោយស្ងាត់ៗទេ។

អំពីរបៀបដែល `Discover` និង `Auto` ជ្រើសរើស protocol សូមមើល
[កាតផ្លាស់ប្ដូរ Rust](../../../20-migrate-legacy-peer/cards/rust.md)។ ដើម្បី
ប្រៀបធៀបរបៀបទាំងនេះដោយខ្លួនឯង សូមដំណើរការ `lifecycle` ឧទាហរណ៍ជាមួយ peer៖

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

រំពឹងថានឹងឃើញ `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
របៀបទាំងនេះគឺ `initialize`, `discover`, `auto`, និង `auto-pinned`។ សម្រាប់ peer HTTP,
បញ្ជូន `http <url>` ជំនួសឱ្យពាក្យបញ្ជា។

ប្រភព៖

- [កំណត់ចំណាំការចេញផ្សាយ rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  និង [មគ្គុទ្ទេសក៍ការផ្លាស់ប្ដូរ RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [ការចេញផ្សាយ rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  និង [កំណត់ហេតុនៃការផ្លាស់ប្ដូរ](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- កំណត់ហេតុនៃការផ្លាស់ប្ដូររបស់សេចក្តីបញ្ជាក់ [កំណត់ហេតុនៃការផ្លាស់ប្ដូរ](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [វដ្តជីវិត](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  និង [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->