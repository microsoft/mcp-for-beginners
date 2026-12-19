# កាតផ្លាស់ប្តូរ Rust

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើកាតនេះដើម្បីផ្លាស់ប្តូរ peer Rust MCP ពីកំណែ 2025-11-25 ទៅ
2026-07-28 ដោយប្រើ SDK ផ្លូវការ `rmcp` 3.12.1។ វាពន្យល់ពីរបៀបដែល client
ជ្រើសរើសកំណែ ប្រភេទការឆ្លើយតបដែលស្គាល់ MRTR និងទីតាំងដែលស្ថានភាព server
ត្រូវបានរក្សាទុក។ វាមិនមានលំហាត់អំពីផ្នែកបន្ថែមទេ។

តំណប្រភពចង្អុលទៅ
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
ផ្លូវគឺទាក់ទងនឹង `crates/rmcp/src`.

## ជ្រើសរើសចំណុចចូល

- **Client.** `ServiceExt::serve` នៅតែដំណើរការ `initialize`
  ការចាប់ដៃ (`service/client.rs`បន្ទាត់ 746)។ ដើម្បីនិយាយជាមួយ 2026-07-28 សូមហៅ
  `ClientServiceExt::serve_with_lifecycle` (បន្ទាត់ 768) ជាមួយ
  `ClientLifecycleMode` (បន្ទាត់ 749–762)។
  [កំណត់ចំណាំចេញផ្សាយ rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  និយាយថា client «ជ្រើសរើសប្រើវដ្តជីវិតនេះដោយ `serve_with_lifecycle` និង
  `ClientLifecycleMode::Discover` ឬ `Auto`".
- **Server.** ត្រឡប់កំណែដែលអ្នកគាំទ្រពី
  `ServerHandler::supported_protocol_versions`។ ប្រសិនបើបញ្ជីគ្មានកំណែ
  ដែលត្រូវគ្នានឹងការចាប់ដៃ នោះ rmcp បដិសេធ `initialize` ជាមួយ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`បន្ទាត់ 478–505)។ សម្រាប់
  HTTP សូមប្រើ `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ដែលប្តូរឈ្មោះពី `with_stateful_mode` ក្នុង
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## របៀបដែល Discover និង Auto ជ្រើសរើសកំណែ

របៀបទាំងពីរផ្ញើ `server/discover` ជាមុន តាមរយៈ `discover_startup`
(`service/client.rs`បន្ទាត់ 1070–1190):

- របស់សំណើ `_meta` ដាក់ឈ្មោះធាតុនីមួយៗនៃ `preferred_versions` តាមលំដាប់។
  កំណែនៅក្នុង `ClientConfig::with_protocol_version` មិនត្រូវបានប្រើនៅទីនេះទេ។
- នៅលើ `DiscoverResult`rmcp ជ្រើសរើសកំណែដែលពេញចិត្តដំបូងគេ ដែល
  server បានរាយបញ្ជី (`select_protocol_version`បន្ទាត់ 326)។ ប្រសិនបើគ្មានកំណែត្រូវគ្នា វា
  ត្រឡប់ `NoCompatibleProtocolVersion` (បន្ទាត់ 1126)។ ការ
  `preferred_versions` ត្រឡប់ `NoPreferredProtocolVersion` (បន្ទាត់ 1083).
- នៅលើ `-32022`rmcp ព្យាយាមម្តងទៀតជាមួយកំណែដែលពេញចិត្តបន្ទាប់ ដែល
  `data.supported` មានក្នុង error ឬក៏ត្រឡប់ `NoCompatibleProtocolVersion`
  (បន្ទាត់ 1169).
- ការឆ្លើយតបជោគជ័យដែលមិនមែនជា `DiscoverResult`ដូចជា `{}`ត្រឡប់
  `ExpectedInitResult` (បន្ទាត់ 1143)។ របៀបទាំងពីរមិនប្តូរទៅវិធីផ្សេងទេ។
- កំហុស JSON-RPC ដែលទាក់ទងគ្នាផ្សេងទៀតណាមួយ បញ្ជាក់ថា peer ប្រើកំណែចាស់ (បន្ទាត់ 1187),
  លើកលែងតែ `-32021` និង `-32020`ដែលជាការបដិសេធបែបទំនើប
  (`is_modern_rejection_code`បន្ទាត់ 973)។ កំហុសដឹកជញ្ជូនត្រូវបានត្រឡប់វិញ មិនមែន
  ចាត់ទុកថាជាកំណែចាស់ទេ។
- លើ Streamable HTTP ការឆ្លើយតប 4xx ចំពោះ `server/discover` ក្លាយជាកំហុស JSON-RPC ដែលទាក់ទងគ្នា។ rmcp រក្សាកំហុសផ្ទាល់ខ្លួនរបស់ server ឬបង្កើត
  សម្រាប់តួសារទទេ ឬជាអក្សរធម្មតា។ 401 និង 403 នៅតែជាកំហុសដឹកជញ្ជូន `-32600`
  បន្ទាត់ 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  របៀបទាំងនេះខុសគ្នាតែត្រង់អ្វីដែលកើតឡើងបន្ទាប់ប៉ុណ្ណោះ).

បន្ទាត់ 886–964 (`service/client.rs`,
មិនដែលផ្ញើ):

- **`Initialize`** ទេ។ វាដំណើរការ `server/discover`ការចាប់ដៃជាមួយកំណែ `initialize`
  ។ `ClientConfig` ត្រឡប់កំហុសរបស់ peer កំណែចាស់៖
- **`Discover { preferred_versions }`** «របៀប Discover មិនប្តូរទៅវិធីផ្សេងទេ»
  បន្ទាត់ 902 (។ វាមិនមានការអស់ពេលដែលភ្ជាប់មកជាមួយទេ)ដូច្នេះវាបន្តរង់ចាំ peer ដែលមិនឆ្លើយតប។
  ដំណើរការ
- **`Auto { preferred_versions, legacy_version }`** បន្ទាប់ពីការឆ្លើយតបពីកំណែចាស់។ ប្រសិនបើវាបរាជ័យ វាត្រឡប់ `initialize` ជាមួយនឹងទាំង
  កំហុស `LegacyFallbackFailed` បន្ទាត់ 924–937
  ។ វាក៏ប្តូរទៅវិធីផ្សេងដែរ ប្រសិនបើ peer មិនឆ្លើយតបក្នុងរយៈពេល (10 វិនាទី)បន្ទាត់ 764
  ហើយបន្ទាប់មកមិនអើពើនឹងការឆ្លើយតប Discover ដែលមកដល់ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`យឺត)បន្ទាត់ 939–951
  ។ ការប្តូរទៅវិធីផ្សេង (ប្រើ)ប្រសិនបើវា `initialize` បើមិនដូច្នោះទេ ប្រើ
  `legacy_version` កំណែ `Some`បន្ទាត់ 926–928 និង 941–943 `ClientConfig` កំណែ
  (បន្ទាត់ 926–928 និង 941–943).

កំណែ `ClientConfig` តាមលំនាំដើមគឺ `ProtocolVersion::LATEST`ដែលជា
2026-07-28 (`model.rs`បន្ទាត់ 156–159 និង 176)។ កំណែនោះគ្មាន
ការចាប់ដៃទេ ដូច្នេះការប្តូរទៅកំណែចាស់ដោយមិនកំណត់ `Auto` ផ្ញើ `initialize` ជាមួយ
`"protocolVersion": "2026-07-28"`។ កំណត់វាដោយប្រើ
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`បន្ទាត់ 201)។ ការអស់ពេល 10 វិនាទីមិនអាចកំណត់រចនាសម្ព័ន្ធតាមរយៈ
`serve_with_lifecycle` (បន្ទាត់ 862).

### ការជ្រើសរើសដែលបានវាស់វែង

យើងបានសាកល្បងគ្រប់របៀបជាមួយ peer ដែលបានរក្សាទុកថេរសម្រាប់មេរៀន ដោយប្រើ `lifecycle`
ឧទាហរណ៍នៅក្នុង
[ដំណោះស្រាយ Rust stateless core](../../17-stateless-core/solution/rust/README.md).
ប្រាំជួរដំបូងប្រើ `legacy_peer.py --discover-error <reply>`។ ជួរ HTTP
ប្រើ `http_peer.py --discover-status <status>`។ កាលបរិច្ឆេទគឺជាកំណែ
ដែល `peer_info().protocol_version` បានរាយការណ៍; អ្វីផ្សេងទៀតគឺជា error ពេលចាប់ផ្តើម។
ផ្តល់លទ្ធផលដូចគ្នា ទោះមានឬគ្មានការកំណត់កំណែជាមុន `Auto` ការឆ្លើយតបពី peer
`legacy_version`.

| គ្មានលទ្ធផលក្រោយ 20 វិនាទី | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 ក្រោយ 10 វិនាទី | HTTP 400, តួសារទទេ |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| server Rust 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| ការកំណត់កំណែជាមុនមានសារៈសំខាន់លើខ្សែទំនាក់ទំនង មិនមែនក្នុងតារាងនេះទេ។ នៅពេលប្តូរទៅវិធីផ្សេង ការមិនកំណត់ជាមុន | `-32022` | 2026-07-28 | 2026-07-28 |

ផ្ញើ `Auto`
ជាមួយ `initialize` ហើយការកំណត់ជាមុន `"protocolVersion": "2026-07-28"`ផ្ញើ 2025-11-25។ `Auto`
អត្ថន័យសម្រាប់ client របស់អ្នក៖

ប្តូរទៅកំណែចាស់នៅពេលមានកំហុសណាមួយដែលមើលទៅដូចកំហុសកំណែចាស់ រួមទាំង

- `Auto` និង `-32602` ហើយក៏នៅពេល peer ឆ្លើយតបយឺតផងដែរ។ បន្ទាប់ពីចាប់ផ្តើមរួច សូមពិនិត្យ
  `-32000`ហើយកត់ត្រា ឬបដិសេធការប្តូរទៅកំណែចាស់។
  `peer_info().protocol_version` មិនប្តូរទៅកំណែចាស់នៅពេល HTTP 401 ឬ 403 ទេ ដូច្នេះ front សម្រាប់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណមិនអាចបង្ខំវា
- `Auto` ឱ្យប្រើការចាប់ដៃកំណែចាស់បានទេ។
  មិនប្តូរទៅកំណែចាស់ទេ ប៉ុន្តែវាមិនអស់ពេលទេ ប្រសិនបើ peer ស្ងាត់មិនឆ្លើយតប។
- `Discover` រុំ
  នៅក្នុង `serve_with_lifecycle` client `tokio::time::timeout`.
- មិនអាចភ្ជាប់ទៅ server ដែលប្រើតែកំណែ 2026-07-28 បានទេ។ `Initialize` Client HTTP Rust ដែលមានស្រាប់ប្រើ Discover

## នៅក្នុងមេរៀន 06 ហៅ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ជាមួយ `serve_with_lifecycle` តាមរយៈ
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
បន្ទាត់ 20–27 `StreamableHttpClientTransport` (។ វាបង្ហាញកំណែដែលបានជ្រើសរើស)ពី
បន្ទាត់ 32 និង 40 `peer_info()` (។ ការហៅ)របស់វា
`with_protocol_version(V_2026_07_28)` បន្ទាត់ 14–18 (មិនប៉ះពាល់ដល់) ការជ្រើសរើស Discover ទេ។
ដោយសារវាគ្មានការប្តូរទៅវិធីផ្សេង វាបរាជ័យចំពោះ peer កំណែចាស់ទាំងអស់។ ចំពោះ

វាបិទដំណើរការដោយមាន
`http_peer.py`សម្រាប់ 400 ដែលមានតួសារទទេ `-32600` សម្រាប់ `AuthRequired` 401 និង
សម្រាប់ 403។ ការសាកល្បង smoke របស់វាពិនិត្យថា សំណើ `InsufficientScope` គឺជា
បន្ទាប់មក `server/discover`, `tools/list`ជាមួយ `tools/call`សម្រាប់មួយសំណើៗ
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`និងគ្មាន `_meta`ប្រភេទការឆ្លើយតបដែលស្គាល់ MRTR
`Mcp-Session-Id`.

## Server

- **ត្រឡប់.** `ServerHandler::call_tool` មិនមែន `CallToolResponse`ទេ បន្ទាត់ 639
  `CallToolResult` (`handler/server.rs`និង). `get_prompt` ត្រឡប់
  `read_resource` និង `GetPromptResponse` បន្ទាត់ 511 និង 553 `ReadResourceResponse`
  (គឺជា). `CallToolResponse` ឬ `Complete`, `InputRequired`បន្ទាត់ 105–113
  `Task` (`model/mrtr.rs`ហើយ)បម្លែងដោយប្រើ `CallToolResult` បន្ទាត់ 115
  `.into()` (។ rmcp ផ្ញើ)ទៅតែ peer កំណែ 2026-07-28 ប៉ុណ្ណោះ `input_required` បន្ទាត់ 86–113
  (`handler/server.rs`Client).
- **ឆ្លើយតប.** `RunningService::call_tool` ជុំ `input_required` តាមរយៈ
  របស់អ្នក រហូតដល់ `ClientHandler`ហើយ `DEFAULT_MRTR_MAX_ROUNDS` (10)ត្រឡប់ចុងក្រោយ
  បន្ទាត់ 2417; `CallToolResult` (`service/client.rs`បន្ទាត់ 53
  `model/mrtr.rs`ផ្ញើតែមួយជុំ ហើយចាត់ទុកការឆ្លើយតប). `Peer::call_tool` MRTR ឬ task ថាជាអ្វីដែលមិនបានរំពឹងទុក
  បន្ទាត់ 1832 (។ ដើម្បីពិនិត្យការឆ្លើយតបដើម សូមប្រើ)បន្ទាត់ 1583
  `call_tool_once` (server មេរៀន 17 ត្រឡប់).

តែលទ្ធផលប៉ុណ្ណោះ។ វាមិនសាកល្បង `Complete` ឬ
`InputRequired` រក្សាស្ថានភាពនៅខាងក្រៅ handler តាមសំណើនីមួយៗ `Task`.

## កំណត់ចំណាំចេញផ្សាយ rmcp-v3.0.0 និយាយថា៖ «RMCP បង្កើត handler ថ្មីសម្រាប់សំណើ

នីមួយៗ ដូច្នេះស្ថានភាពដែលត្រូវរក្សាបន្តត្រូវស្ថិតនៅខាងក្រៅ handler»។ ឯកសារ
បន្ថែមថា សំណើ 2026-07-28 «តែងតែត្រូវបាន
`StreamableHttpServerConfig` បម្រើដោយមិនរក្សាស្ថានភាព» ទោះបីការកំណត់ session កំណែចាស់ជាអ្វីក៏ដោយ
បន្ទាត់ 227–230
(`transport/streamable_http_server/tower.rs`server មេរៀន 17 រក្សា baskets របស់វានៅក្នុង).

មួយ `Store` (ហើយចម្លងវាទៅក្នុង handler នីមួយៗនៅក្នុង service factory
`Arc<Mutex<HashMap>>`) នៅក្នុង
(`replica_app` handle នីមួយៗត្រូវបានភ្ជាប់ជាមួយអ្នកហៅដែលបានបង្កើតវា ដូច្នេះ client ដែលផ្លាស់ទី
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

រវាង replica នៅតែរក្សា basket របស់វា ហើយអ្នកហៅផ្សេងទៀតមិនអាចប្រើវាបានទេ។
កម្រិត និងផ្នែកបន្ថែម

## Rust ស្ថិតនៅ Tier 1 ក្នុង

បញ្ជី SDK [ទំព័រ](https://modelcontextprotocol.io/docs/sdk).
កម្រិត SDK [និយាយថា SDK Tier 1 «អនុវត្តមុខងារទាំងអស់ដែលមិនមែនជាការពិសោធន៍» ហើយថា](https://modelcontextprotocol.io/community/sdk-tiers)
«ផ្នែកបន្ថែមពិធីការ
ដូចជា Tasks និង MCP Apps (មិនត្រូវបានតម្រូវសម្រាប់កម្រិតណាមួយទេ»។ rmcp 3.12.1 មានប្រភេទសម្រាប់) ផ្នែកបន្ថែមនេះ ប៉ុន្តែមេរៀននេះមិនបានសាកល្បងវាទេ។ កុំអះអាងថា Rust គាំទ្រផ្នែកបន្ថែម
ដោយផ្អែកលើកាតនេះ។ `io.modelcontextprotocol/tasks`
ដំណើរការលំហាត់ peer កំណែចាស់
លំហាត់ peer កំណែចាស់របស់ Rust

## ដំណើរការការសាកល្បង peer កំណែចាស់

និង peer កំណែទំនើបរបស់មេរៀនជាមួយ peer Python ដែលបានរក្សាទុកថេរ។ ពី [សូមដំណើរការ](../solution/rust/README.md) ហើយរំពឹងថាការសាកល្បង 13 នឹងជោគជ័យក្នុង binary ចំនួនបួន។
peer កំណែចាស់/ការសាកល្បង
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`បញ្ជាក់តារាងជ្រើសរើសដែលបានវាស់វែង ហើយបន្ថែមថា៖
`cargo test --locked` ត្រឡប់កំហុសរបស់ peer កំណែចាស់ បន្ទាប់ពីផ្ញើតែ

ប៉ុណ្ណោះ ដូច្នេះវាមិនដែលប្តូរទៅកំណែចាស់ដោយស្ងាត់ៗទេ។

- **`Discover`** ត្រឡប់កំហុសរបស់ peer កំណែចាស់ បន្ទាប់ពីផ្ញើតែ
  `server/discover`ប៉ុណ្ណោះ ដូច្នេះវាមិនដែលប្តូរទៅកំណែចាស់ដោយស្ងាត់ៗទេ។
- **`Auto`** ផ្ញើ `initialize` ហើយជ្រើសរើស 2025-11-25 សម្រាប់ `-32601`,
  `-32602`, `-32000`កំហុស HTTP 400 ទទេ និងភាពស្ងាត់រយៈពេល 10 វិនាទី។ វាក៏
  ត្រឡប់ទៅប្រើ `-32010` ពីការស្ទង់។ នៅពេលទាក់ទងនឹង peer ទំនើបដែលតឹងរ៉ឹង នោះ
  បញ្ចប់ដោយ `LegacyFallbackFailed` ជាមួយនឹងកំហុសទាំងពីរ។
- បន្ទាប់ពី `Auto` ត្រឡប់ទៅប្រើវិញ `initialize` គ្មានការអស់ពេលទេ ដូច្នេះត្រូវរុំការចាប់ផ្ដើមនៅក្នុង
  `tokio::time::timeout` ក្នុងរបៀបទាំងពីរ។
- rmcp មិនផ្ទៀងផ្ទាត់ `structuredContent` ធៀបនឹង `outputSchema` លើ
  ម៉ាស៊ីនភ្ញៀវ ដូច្នេះ `try_tool` របស់លំហាត់នេះផ្ទៀងផ្ទាត់។

## ដំណើរការការត្រួតពិនិត្យភាពស្របគ្នា

ប្រើ Rust 1.100.1 និង Python 3.13.17 ជាមួយ `mcp==2.3.0`។ ពី
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

រំពឹងថានឹងឃើញ៖

- **តេស្ត:** `4 passed` (ឯកតា) និង `2 passed` (`tests/wire.rs`).
- **តេស្តពិធីការ:** `Ran 5 tests` និង `OK`.
- **តេស្តប្រតិចារិក:** `Ran 1 test` និង `OK`។ តេស្តនេះដំណើរការឡើងវិញនូវជំហានទាំងប្រាំបួន
  នៃប្រតិចារិក wire ដែលបានចែករំលែក។

ដើម្បីបង្កើតជួរដេកមួយក្នុងតារាងជម្រើសឡើងវិញ សូមដំណើរការ `lifecycle` ឧទាហរណ៍ជាមួយរបៀប
មួយ (`initialize`, `discover`, `auto`ឬ `auto-pinned`) និង peer មួយ៖

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

រំពឹងថានឹងឃើញ `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`។ ជាមួយ
`discover`សូមរំពឹងថានឹងឃើញ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` និងកូដចេញ 1។ រយៈពេលអាចខុសគ្នា។

សម្រាប់ peer HTTP សូមចាប់ផ្ដើម `http_peer.py` ក្នុង terminal មួយ។ វាបង្ហាញ
`Serving http://127.0.0.1:<port>/mcp`។ ក្នុង terminal ទីពីរ សូមបញ្ជូន URL នោះ៖

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

ដើម្បីដំណើរការតេស្ត smoke របស់ client ក្នុង lesson 06 សូមចាប់ផ្ដើមពី
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

រំពឹងថានឹងឃើញ `1 passed` ពី `tests/smoke.rs`.

ការត្រួតពិនិត្យទាំងនេះគ្របដណ្ដប់លើការរកឃើញ ស្រោមសំបុត្រសម្រាប់សំណើនីមួយៗ និងកំហុសកំណែ
ការណែនាំអំពីឃ្លាំងសម្ងាត់ដែលមានលំដាប់ឧបករណ៍ថេរ ចំណុចទាញដែលភ្ជាប់ទៅនឹងអ្នកហៅក្នុងចំណោម replica ពីរ
និងការជ្រើសរើសវដ្តជីវិតនៅពេលទាក់ទងនឹង peer ដែលបានបង្កក។ វាមិនគ្របដណ្ដប់លើ
MRTR `input_required` ជុំ `subscriptions/listen`ធនធាន ឬ
ផ្នែកបន្ថែមណាមួយឡើយ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->