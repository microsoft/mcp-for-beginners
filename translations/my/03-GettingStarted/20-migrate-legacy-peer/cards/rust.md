# Rust ပြောင်းရွှေ့ရေးကတ်

> ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤကတ်ကို အသုံးပြုပြီး Rust MCP peer တစ်ခုကို 2025-11-25 revision မှ
တရားဝင် SDK ဖြင့် 2026-07-28 သို့ `rmcp` 3.12.1 ကို အသုံးပြုထားသည်။ ၎င်းတွင် client တစ်ခုက
revision ကို ရွေးချယ်ပုံ၊ MRTR ကို နားလည်သော response အမျိုးအစားများနှင့် server state
မည်သည့်နေရာတွင် ရှိသည်တို့ကို ဖော်ပြထားသည်။ extension လေ့ကျင့်ခန်းများ မပါဝင်ပါ။

ရင်းမြစ်လင့်ခ်များသည်
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
သို့ ညွှန်ပြထားသည်။ လမ်းကြောင်းများသည် `crates/rmcp/src`.

## စတင်မည့်နေရာကို ရွေးချယ်ပါ

- **Client.** `ServiceExt::serve` သည် legacy `initialize`
  handshake ကို ဆက်လက်အသုံးပြုသည် (`service/client.rs`, လိုင်း 746)။ 2026-07-28 ကို အသုံးပြုရန်
  `ClientServiceExt::serve_with_lifecycle` (လိုင်း 768) ဖြင့်
  `ClientLifecycleMode` (လိုင်း 749–762)ကို ခေါ်ပါ။
  [rmcp-v3.0.0 ထုတ်ဝေမှု မှတ်စုများ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  client များသည် ဤ lifecycle ကို ရွေးချယ်အသုံးပြုရန် `serve_with_lifecycle` နှင့်
  `ClientLifecycleMode::Discover` သို့မဟုတ် `Auto`".
- **Server.** သင်ပံ့ပိုးသည့် version များကို
  `ServerHandler::supported_protocol_versions`မှ ပြန်ပေးပါ။ စာရင်းတွင် version မပါလျှင်
  handshake တစ်ခုဖြင့် တောင်းဆိုသောအခါ rmcp က `initialize` ကို `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, လိုင်း 478–505)တွင် ပယ်ချသည်။
  HTTP တွင် `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (မှ အမည်ပြောင်းထားသော `with_stateful_mode` ကို အသုံးပြုပါ။
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover နှင့် Auto တို့က revision တစ်ခုကို ရွေးချယ်ပုံ

မုဒ်နှစ်ခုစလုံးသည် `server/discover` မှတစ်ဆင့် ဦးစွာ `discover_startup`
(`service/client.rs`, လိုင်း 1070–1190):

- တောင်းဆိုချက်၏ `_meta` သည် `preferred_versions` အတွင်းရှိ entry တစ်ခုစီကို အလှည့်ကျ အမည်ပေးသည်။
  အတွင်းရှိ version ကို `ClientConfig::with_protocol_version` ဤနေရာတွင် အသုံးမပြုပါ။
- တစ်ခုတွင် `DiscoverResult`rmcp သည်
  တွင် server က စာရင်းသွင်းထားသော နှစ်သက်ရာ version များထဲမှ ပထမဆုံးကို ရွေးသည် (`select_protocol_version`, လိုင်း 326)။ ကိုက်ညီမှုမရှိလျှင်
  သည် `NoCompatibleProtocolVersion` (လိုင်း 1126)ကို ပြန်ပေးသည်။
  `preferred_versions` အလွတ် `NoPreferredProtocolVersion` (သည်).
- တွင် `-32022`rmcp သည် error ၏
  `data.supported` တွင် ဖော်ပြထားသော နောက်ထပ်နှစ်သက်ရာ version ဖြင့် ထပ်မံကြိုးစားသည်၊ သို့မဟုတ် `NoCompatibleProtocolVersion`
  (လိုင်း 1169).
- ကဲ့သို့ `DiscoverResult`မဟုတ်သော အောင်မြင်မှုတစ်ခုသည် `{}`ကို ပြန်ပေးသည်
  `ExpectedInitResult` (လိုင်း 1143)။ မုဒ်နှစ်ခုစလုံးတွင် fallback မလုပ်ပါ။
- အခြား ဆက်စပ်နေသော JSON-RPC error မည်သည့်တစ်ခုမဆို peer ကို legacy ဟု သတ်မှတ်စေသည် (လိုင်း 1187),
  မှအပ `-32021` နှင့် `-32020`တို့သည် ခေတ်မီ rejection များဖြစ်သည်
  (`is_modern_rejection_code`, လိုင်း 973)။ Transport error များကို legacy ဟု သတ်မှတ်ခြင်းမပြုဘဲ ပြန်ပေးသည်။
  ။
- Streamable HTTP တွင် `server/discover` သို့ပေးသော 4xx တုံ့ပြန်ချက်သည် ဆက်စပ်နေသော
  JSON-RPC error ဖြစ်လာသည်။ rmcp သည် server ၏ မူရင်း error ကို ထိန်းသိမ်းထားသည်၊ သို့မဟုတ် `-32600`
  ကိုယ်ထည်အလွတ် သို့မဟုတ် ရိုးရိုးစာသားဖြစ်လျှင် ဖန်တီးပေးသည်။ 401 နှင့် 403 သည် transport error အဖြစ် ဆက်ရှိနေသည်
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  လိုင်း 412–454).

မုဒ်များသည် နောက်ဆက်တွဲ လုပ်ဆောင်ပုံတွင်သာ ကွာခြားသည် (`service/client.rs`,
လိုင်း 886–964):

- **`Initialize`** သည် `server/discover`ကို ဘယ်တော့မျှ မပို့ပါ။ ၎င်းသည် `initialize`
  ကို `ClientConfig` version ဖြင့် လုပ်ဆောင်သည်။
- **`Discover { preferred_versions }`** သည် legacy peer ၏ error ကို ပြန်ပေးသည်-
  “Discover mode သည် fallback မလုပ်ပါ” (လိုင်း 902)။ ၎င်းတွင် built-in timeout မရှိသောကြောင့်
  တုံ့ပြန်မှုမရှိသော peer ကို ဆက်လက်စောင့်နေသည်။
- **`Auto { preferred_versions, legacy_version }`** သည် `initialize` legacy တုံ့ပြန်ချက်တစ်ခုရပြီးနောက်
  ကို လုပ်ဆောင်သည်။ ၎င်းမအောင်မြင်ပါက `LegacyFallbackFailed` နှင့်
  error နှစ်ခုလုံးကို (လိုင်း 924–937)ပြန်ပေးသည်။ peer က
  10 စက္ကန့် (`DEFAULT_AUTO_DISCOVER_TIMEOUT`အတွင်း မတုံ့ပြန်လျှင်လည်း fallback လုပ်ပြီး)နောက်ကျမှရောက်လာသော
  Discover တုံ့ပြန်ချက်ကို လျစ်လျူရှုသည် (လိုင်း 939–951)။ fallback သည် `initialize` ကို အသုံးပြုသည်
  `legacy_version` ၎င်းရှိလျှင် `Some`မရှိလျှင် `ClientConfig` version ကို အသုံးပြုသည်
  (လိုင်း 926–928 နှင့် 941–943).

မူရင်း `ClientConfig` version သည် `ProtocolVersion::LATEST`သို့ သတ်မှတ်ထားပြီး၊ ယင်းမှာ
2026-07-28 (`model.rs`လိုင်း 156–159 နှင့် 176)ဖြစ်သည်။ ထို revision တွင်
handshake မရှိသောကြောင့် သတ်မှတ်မထားသော `Auto` fallback သည် `initialize` ကို ပို့ပြီး
`"protocolVersion": "2026-07-28"`ဖြင့် သတ်မှတ်ပါ
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, လိုင်း 201)။ 10 စက္ကန့် timeout ကို
`serve_with_lifecycle` (လိုင်း 862).

### ဖြင့် ပြင်ဆင်၍မရပါ။

ရွေးချယ်မှု တိုင်းတာချက် `lifecycle`
ဤသင်ခန်းစာတွင် သတ်မှတ်ထားသော peer များအားလုံးကို
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
ရှိ နမူနာကို အသုံးပြု၍ `legacy_peer.py --discover-error <reply>`ပထမငါးတန်းတွင်
ကို အသုံးပြုထားသည်။ HTTP `http_peer.py --discover-status <status>`တန်းများတွင်
ကို အသုံးပြုထားသည်။ ရက်စွဲသည် `peer_info().protocol_version` က ဖော်ပြခဲ့သော revision ဖြစ်ပြီး၊ အခြားအရာအားလုံးသည် စတင်ချိန်
error ဖြစ်သည်။ `Auto` သတ်မှတ်ထားသော
`legacy_version`.

| Peer တုံ့ပြန်ချက် | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | စက္ကန့် 20 အတွင်း ရလဒ်မရှိ | 10 စက္ကန့်အကြာတွင် 2025-11-25 |
| HTTP 400၊ ကိုယ်ထည်အလွတ် | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 server | `-32022` | 2026-07-28 | 2026-07-28 |

ဤဇယားတွင်မဟုတ်ဘဲ network ပေါ်တွင် သတ်မှတ်ခြင်းက အရေးကြီးသည်။ fallback ဖြစ်သောအခါ သတ်မှတ်မထားသော `Auto`
သည် `initialize` ဖြင့် ပို့ပြီး `"protocolVersion": "2026-07-28"`ဖြစ်ကာ၊ သတ်မှတ်ထားသော `Auto`
သည် 2025-11-25 ကို ပို့သည်။

သင့် client အတွက် ဤအချက်က ဆိုလိုသည်မှာ-

- `Auto` အပါအဝင် legacy နှင့်တူသော error မည်သည့်တစ်ခုကြောင့်မဆို အောက်သို့ ပြောင်းသုံးသည် `-32602` နှင့်
  `-32000`အပြင် peer နှေးကွေးလျှင်လည်းဖြစ်သည်။ စတင်ပြီးနောက်
  `peer_info().protocol_version` ကို စစ်ဆေးပြီး အောက်သို့ပြောင်းသုံးမှုကို မှတ်တမ်းတင်ပါ သို့မဟုတ် ငြင်းပယ်ပါ။
- `Auto` သည် HTTP 401 သို့မဟုတ် 403 တွင် အောက်သို့ပြောင်းမသုံးသောကြောင့် authentication ကြားခံစနစ်က ၎င်းကို တွန်းပို့၍မရပါ
  legacy handshake သို့။
- `Discover` သည် အောက်သို့ ဘယ်တော့မျှ မပြောင်းသုံးသော်လည်း တုံ့ပြန်မှုမရှိသော peer အတွက် timeout မရှိပါ။
  ကို `serve_with_lifecycle` အတွင်း ထည့်ပတ်ပါ `tokio::time::timeout`.
- သတ်မှတ်မထားသော `Initialize` client သည် 2026-07-28 သီးသန့် server ကို မရောက်နိုင်ပါ။

## ရှိပြီးသား Rust HTTP client သည် Discover ကို အသုံးပြုသည်

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
သင်ခန်းစာ 06 တွင် `serve_with_lifecycle` ကို ခေါ်သည်
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ကို အသုံးပြု၍ `StreamableHttpClientTransport` (လိုင်း 20–27)။ ၎င်းသည် ရွေးချယ်ထားသော
revision ကို `peer_info()` (လိုင်း 32 နှင့် 40)မှ ပုံနှိပ်ထုတ်ပေးသည်။ ၎င်း၏
`with_protocol_version(V_2026_07_28)` ခေါ်ဆိုမှုသည် (လိုင်း 14–18) ကို မသက်ရောက်စေပါ
Discover ရွေးချယ်မှုကို။

fallback မရှိသောကြောင့် legacy peer အားလုံးနှင့် ချိတ်ဆက်ရာတွင် မအောင်မြင်ပါ။
`http_peer.py`နှင့် ချိတ်ဆက်ရာတွင် 400 တုံ့ပြန်ချက်အလွတ်အတွက် `-32600` ဖြင့်၊ `AuthRequired` အတွက်
401 အတွက်၊ `InsufficientScope` 403 အတွက် ထွက်သည်။ ၎င်း၏ smoke test သည်
တောင်းဆိုချက်များကို `server/discover`, `tools/list`အဖြစ် ပို့ကြောင်း၊ ထို့နောက် `tools/call`ဖြင့်
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`နှင့် request တစ်ခုစီအတွက် `_meta`ဖြင့် ဆက်လက်လုပ်ဆောင်ပြီး
`Mcp-Session-Id`.

## မရှိကြောင်း စစ်ဆေးသည်။

- **MRTR ကို နားလည်သော response အမျိုးအစားများ.** `ServerHandler::call_tool` Server `CallToolResponse`သည်
  `CallToolResult` (`handler/server.rs`မဟုတ်ဘဲ). `get_prompt` ကို ပြန်ပေးသည်
  `read_resource` နှင့် `GetPromptResponse` ကိုလည်း ပြန်ပေးသည် `ReadResourceResponse`
  (လိုင်း 511 နှင့် 553). `CallToolResponse` သည် `Complete`, `InputRequired`သို့မဟုတ်
  `Task` (`model/mrtr.rs`လိုင်း 105–113)ဖြစ်ပြီး `CallToolResult` ဖြင့် ပြောင်းလဲပေးသည်
  `.into()` (လိုင်း 115)။ rmcp သည် `input_required` ကို 2026-07-28 peer များထံသို့သာ ပို့သည်
  (`handler/server.rs`, လိုင်း 86–113).
- **Client.** `RunningService::call_tool` သည် `input_required` round များကို
  သင့် `ClientHandler`တစ်လျှောက် အများဆုံး `DEFAULT_MRTR_MAX_ROUNDS` (10)အထိ ဆောင်ရွက်ပြီး
  နောက်ဆုံး `CallToolResult` (`service/client.rs`ကို ပြန်ပေးသည်၊ လိုင်း 2417;
  `model/mrtr.rs`လိုင်း 53). `Peer::call_tool` သည် round တစ်ကြိမ်သာ ပို့ပြီး
  MRTR သို့မဟုတ် task တုံ့ပြန်ချက်ကို မမျှော်လင့်ထားသောအရာဟု သတ်မှတ်သည် (လိုင်း 1832)။ မူရင်းတုံ့ပြန်ချက်ကို စစ်ဆေးရန်
  `call_tool_once` (လိုင်း 1583).

ကို အသုံးပြုပါ။ `Complete` သင်ခန်းစာ 17 server သည်
`InputRequired` ရလဒ်များကိုသာ ပြန်ပေးသည်။ ၎င်းသည် `Task`.

## သို့မဟုတ်

ကို လေ့ကျင့်စမ်းသပ်ခြင်း မရှိပါ။
per-request handler ၏ အပြင်ဘက်တွင် state ကို ထားရမည်” ဟု rmcp-v3.0.0 ထုတ်ဝေမှု မှတ်စုများတွင် ဖော်ပြထားသည်။
`StreamableHttpServerConfig` မှတ်စုများတွင် ဆက်လက်၍ 2026-07-28 တောင်းဆိုချက်များကို
ဟု ဖော်ပြထားပြီး၊ legacy session ဆက်တင် မည်သို့ပင်ရှိစေကာမူ
(`transport/streamable_http_server/tower.rs`အခြေအနေမသိမ်းဘဲ အမြဲဆောင်ရွက်သည်” ဟု docs တွင် ရေးထားသည်).

, လိုင်း 227–230 `Store` (။ သင်ခန်းစာ 17 server သည် ၎င်း၏ basket များကို
`Arc<Mutex<HashMap>>`) တစ်ခုတွင် သိမ်းထားပြီး service factory ရှိ handler တစ်ခုစီထဲသို့ ၎င်းကို clone လုပ်ပေးသည်
(`replica_app` ။
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

handle တစ်ခုစီသည် ၎င်းကို ဖန်တီးသော caller နှင့် ချိတ်ဆက်ထားသောကြောင့် replica များအကြား ပြောင်းရွှေ့သော client သည် ၎င်း၏ basket ကို ဆက်လက်ရရှိပြီး အခြား caller များက ၎င်းကို အသုံးမပြုနိုင်ပါ။
အဆင့်နှင့် extension များ

## Rust သည်

SDK စာရင်းတွင် Tier 1 ဖြစ်သည် [။](https://modelcontextprotocol.io/docs/sdk).
SDK အဆင့်သတ်မှတ်ချက် စာမျက်နှာတွင် [Tier 1 SDK များသည် “စမ်းသပ်ဆဲမဟုတ်သော feature အားလုံးကို အကောင်အထည်ဖော်ထားသည်” ဟု ဖော်ပြထားပြီး](https://modelcontextprotocol.io/community/sdk-tiers)
“Tasks နှင့် MCP Apps ကဲ့သို့သော
protocol extension များကို (မည်သည့်) အဆင့်အတွက်မျှ မဖြစ်မနေလိုအပ်သည်မဟုတ်” ဟု ဆိုထားသည်။ rmcp 3.12.1 တွင်
extension အတွက် type များရှိသော်လည်း ဤသင်ခန်းစာက ၎င်းတို့ကို မစမ်းသပ်ပါ။ ဤကတ်ကို အခြေခံ၍ Rust extension `io.modelcontextprotocol/tasks`
ပံ့ပိုးမှုရှိသည်ဟု မဆိုပါနှင့်။
peer အဟောင်းနှင့် လေ့ကျင့်ခန်းကို လုပ်ဆောင်ပါ

## Rust peer အဟောင်း လေ့ကျင့်ခန်း

သည် [သင်ခန်းစာ၏](../solution/rust/README.md) peer အဟောင်းနှင့် peer အသစ် စမ်းသပ်မှုများကို သတ်မှတ်ထားသော Python peer များနှင့် လုပ်ဆောင်သည်။
မှ/ကို လုပ်ဆောင်ပြီး
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`တွင်
`cargo test --locked` ကို လုပ်ဆောင်ပါ။ binary လေးခုတွင် စမ်းသပ်မှု 13 ခု အောင်မြင်မည်ဟု မျှော်လင့်ပါ။

စမ်းသပ်မှုများက တိုင်းတာထားသော ရွေးချယ်မှုဇယားကို အတည်ပြုပြီး အောက်ပါတို့ကို ထပ်မံပြသသည်-

- **`Discover`** သည်
  `server/discover`တစ်ခုတည်းကိုသာ ပို့ပြီးနောက် legacy peer ၏ error ကို ပြန်ပေးသဖြင့် တိတ်တဆိတ် အောက်သို့ပြောင်းသုံးခြင်း မဖြစ်ပါ။
- **`Auto`** ပို့သည် `initialize` နှင့် 2025-11-25 ကို ရွေးချယ်သည် `-32601`,
  `-32602`, `-32000`၊ HTTP 400 အလွတ်တစ်ခုနှင့် 10 စက္ကန့်ကြာ တိတ်ဆိတ်နေမှုကို ဖြစ်စေသည်။ ထို့အပြင်
  ကို အရန်အဖြစ် အသုံးပြုသည် `-32010` probe မှ ရရှိသော။ တင်းကျပ်သော ခေတ်မီ peer တစ်ခုနှင့်ဆိုလျှင် ၎င်းသည်
  တွင် အဆုံးသတ်ပြီး `LegacyFallbackFailed` အမှားနှစ်ခုစလုံးဖြင့် ဖြစ်သည်။
- ပြီးနောက် `Auto` အရန်အဖြစ် အသုံးပြုပါက၊ `initialize` တွင် timeout မရှိသောကြောင့် စတင်မှုကို
  `tokio::time::timeout` မုဒ်နှစ်မျိုးစလုံးတွင်။
- rmcp သည် `structuredContent` နှင့် နှိုင်းယှဉ်၍ `outputSchema` ရှိ
  client တွင်၊ ထို့ကြောင့် လေ့ကျင့်ခန်း၏ `try_tool` အတည်ပြုသည်။

## တူညီမှုစစ်ဆေးချက်ကို လုပ်ဆောင်ပါ

Rust 1.100.1 နှင့် Python 3.13.17 ကို အသုံးပြုပြီး `mcp==2.3.0`မှ။
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

မျှော်လင့်ရလဒ်များ:

- **Cargo:** `4 passed` (ယူနစ်စမ်းသပ်မှုများ) နှင့် `2 passed` (`tests/wire.rs`).
- **ပရိုတိုကောစမ်းသပ်မှု:** `Ran 5 tests` နှင့် `OK`.
- **မှတ်တမ်းစာသားစမ်းသပ်မှု:** `Ran 1 test` နှင့် `OK`။ စမ်းသပ်မှုသည် အဆင့်ကိုးဆင့်စလုံးကို ပြန်လည်လုပ်ဆောင်သည်
  မျှဝေထားသော wire မှတ်တမ်းစာသား၏။

ရွေးချယ်မှုဇယားရှိ အတန်းတစ်တန်းကို ပြန်လည်ထုတ်လုပ်ရန်၊ `lifecycle` ဥပမာကို
မုဒ် (`initialize`, `discover`, `auto`၊ သို့မဟုတ် `auto-pinned`) နှင့် peer တစ်ခုကို:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

မျှော်လင့်ရလဒ် `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`တွင်။
`discover`အတွက်၊ မျှော်လင့်ရလဒ်မှာ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` နှင့် ထွက်ကုဒ် 1 ဖြစ်သည်။ ကြာချိန်များ ကွဲပြားနိုင်သည်။

HTTP peer တစ်ခုအတွက်၊ `http_peer.py` ကို terminal တစ်ခုတွင် စတင်ပါ။ ၎င်းက
`Serving http://127.0.0.1:<port>/mcp`ကို ပြသသည်။ ဒုတိယ terminal တွင် ထို URL ကို ထည့်သွင်းပါ:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06 client ၏ smoke test ကို လုပ်ဆောင်ရန်၊
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

မျှော်လင့်ရလဒ် `1 passed` မှ `tests/smoke.rs`.

ဤစစ်ဆေးမှုများတွင် ရှာဖွေတွေ့ရှိမှု၊ တောင်းဆိုချက်တစ်ခုချင်းစီ၏ envelope နှင့် ဗားရှင်းဆိုင်ရာ အမှားများ၊
သတ်မှတ်ထားသော tool အစီအစဉ်ဖြင့် cache အရိပ်အမြွက်များ၊ replica နှစ်ခုကို ဖြတ်၍ ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသော handle တစ်ခု၊
နှင့် မပြောင်းလဲသော peer များအပေါ် lifecycle ရွေးချယ်မှုတို့ ပါဝင်သည်။ ၎င်းတို့တွင် မပါဝင်သည်မှာ
MRTR `input_required` အလှည့်များ၊ `subscriptions/listen`၊ resource များ သို့မဟုတ် မည်သည့်
extension မဆို ဖြစ်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->