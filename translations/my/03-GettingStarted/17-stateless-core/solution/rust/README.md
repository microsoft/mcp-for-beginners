# Rust ရှိ Stateless core

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ရှာဖွေတွေ့ရှိမှု၊ ခေါ်ဆိုမှုတစ်ကြိမ်စီအလိုက် metadata၊ အတိအလင်းသတ်မှတ်ထားသော handle များနှင့် replica များကြား
တရားဝင် Rust SDK ဖြင့် ခွင့်ပြုချက်စစ်ဆေးခြင်း (`rmcp`)ကို လေ့လာပါ။
[သင်ခန်းစာနှင့် စက်တွင်းသီးသန့် identity သတိပေးချက်](../../README.md) HTTP
မုဒ်ကို မလုပ်ဆောင်မီ ဖတ်ပါ။ ဤ port တွင် Python၊
TypeScript နှင့် C# ဖြေရှင်းချက်များနည်းတူ tools၊ wire အပြုအမူနှင့် စမ်းသပ်မှုများ ပါဝင်သည်။

## လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Rust 1.100.1 ကို အသုံးပြုပါ (edition 2024၊ `rust-version = "1.100"`)။ crate တွင်
`rmcp = "=3.12.1"`; `Cargo.lock` ကို commit လုပ်ထားသောကြောင့် အမြဲတမ်း `--locked`ကို ထည့်ပေးပါ။
ဤလမ်းညွှန်ထဲတွင်:

```powershell
cargo build --locked
```

client ကို မလုပ်ဆောင်မီ build လုပ်ပါ။ ၎င်းသည် ဘေးချင်းကပ်ရှိ `server` binary ကို
တူညီသော `target` ဖိုင်တွဲမှ စတင်သည်။ Python 3.13.17 ကို `mcp==2.3.0` အတွက်သာ လိုအပ်သည်
မျှဝေသုံးစွဲသော protocol စမ်းသပ်မှုများအတွက် [အတည်ပြုပါ](#verify).

## လုပ်ဆောင်ပါ

```powershell
cargo run --locked --quiet --bin client
```

မျှော်လင့်ထားသော output:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP အတွက် ဤ server ကို ဆက်လက်လုပ်ဆောင်နေစေပါ။ ၎င်းက
`{"url":"http://127.0.0.1:8017/mcp"}`ကို ထုတ်ပေးမည်။ ယာယီ port အတွက် `--port 0` ကို ထည့်ပါ။

```powershell
cargo run --locked --quiet --bin server -- --http
```

အခြား terminal တစ်ခုတွင်:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

တူညီသောစာကြောင်းများကို မျှော်လင့်ပါ၊ သို့သော် `Created on A; continued on B` (အစီအစဉ်ကို
ပြောင်းပြန်)ဖြစ်နိုင်သည်။ Ctrl+C ဖြင့် server ကို ရပ်ပါ။

## အတည်ပြုပါ

ဤဖိုင်တွဲမှ ဤအရာများကို လုပ်ဆောင်ပါ `cargo build --locked`ပြီးနောက်။ macOS သို့မဟုတ် Linux တွင်
ကို အသုံးပြုပါ `target/debug/server`.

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

မျှော်လင့်ရမည့်အရာ `4 passed` (unit) နှင့် `2 passed` (`tests/wire.rs`) Cargo မှ၊ အောင်မြင်သော protocol စမ်းသပ်မှု ငါးခု၊ အောင်မြင်သော transcript စမ်းသပ်မှုတစ်ခု
အောင်မြင်သော protocol စမ်းသပ်မှု ငါးခု၊ အောင်မြင်သော transcript စမ်းသပ်မှုတစ်ခု (wire အဆင့် ကိုးဆင့်)နှင့်
ဖော်ပြထားသော tools နှစ်ခု။ `tools/call` ရလဒ်တွင် `basket_id` နှင့်
`"replica": "stdio"`.

Python harness များကို build လုပ်ပြီးသော binary ကို ညွှန်ပြပါ၊ `cargo run`ကို မဟုတ်ပါ။ harness တစ်ခုစီသည်
အဖြေတစ်ခုစီအတွက် ၁၅ စက္ကန့် စောင့်သည်။ ပထမဆုံး `cargo run` compile လုပ်ချိန်သည်
ထိုစောင့်ချိန်အတွင်း ထည့်တွက်သည်။

## ဤနေရာတွင် rmcp က လုပ်ဆောင်ပေးသည့်အရာနှင့် မလုပ်ဆောင်ပေးသည့်အရာ

rmcp 3.12.1 သည် ဤနမူနာတွင် အပိုကုဒ်မလိုဘဲ အောက်ပါတို့ကို ပံ့ပိုးပေးသည်:

- `server/discover` နှင့် တောင်းဆိုမှုတစ်ခုစီအလိုက် `_meta` စစ်ဆေးမှုများ။ မပံ့ပိုးသော version တစ်ခုဆိုလျှင်
  ကို ပြန်ပေးသည် `-32022`; metadata မရှိပါက `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`၊ cache အတွက် အရိပ်အမြွက် field များနှင့် `Mcp-Method`/`Mcp-Name`
  header အတည်ပြုမှုကို ပြန်ပေးသည် (`-32020`).
- client lifecycle၊ တောင်းဆိုမှုတစ်ခုစီအလိုက် metadata၊
  `RunningService::call_tool`ရှိ MRTR အဆင့်များနှင့် ပုံမှန် HTTP header များ။
- Loopback `Host` နှင့် `Origin` စစ်ဆေးမှုများ။ `localhost` နှင့် `127.0.0.1` origin များကိုသာ
  HTTP သုံးသည့်အခါ လက်ခံသည်။

ဤနမူနာက အောက်ပါတို့ကို အကောင်အထည်ဖော်ထားသည်:

- **Tool အစီအစဉ်.** `ToolRouter::list_all()` tools များကို အမည်အလိုက် စီသည်
  (`handler/server/router/tool.rs`)၊ ထို့ကြောင့် `list_tools` ကို အစီအစဉ်ကို ထိန်းထားရန် ကိုယ်တိုင်ရေးသားထားသည်
  `create_basket` ရှေ့တွင် `add_document`။ ၎င်းက `ttlMs: 0` နှင့်
  `cacheScope: "private"`.
- **ရည်ရွယ်ချက်ရှိရှိ ထည့်ထားသော `1900-01-01` စမ်းသပ်မှု.** STDIO မှတစ်ဆင့် client သည်
  `_meta` ကို တောင်းဆိုမှုတစ်ခုအတွက် `PeerRequestOptions::with_meta`ဖြင့် အစားထိုးသည်။ HTTP မှတစ်ဆင့် ၎င်းသည်
  raw POST တစ်ခုကို ပို့သည်။ SDK transport က `Mcp-Method` ကိုသာ ထည့်ပေးသည်
  2026-07-28 သို့မဟုတ် နောက်ပိုင်း version များအတွက် (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identity၊ replica များနှင့် gateway.** axum middleware သည်
  သင်ကြားရေး token များကို စစ်ဆေးပြီး loopback Origin များကိုသာ လက်ခံသည်။ rmcp သည် HTTP request ကို request context ထဲသို့ ကူးယူထားပြီး၊ handler က ခေါ်ဆိုသူကို ဖတ်ယူပုံမှာ ထိုနည်းဖြစ်သည်။
  `Parts` request context ထဲသို့ ကူးယူထားပြီး၊ handler က ခေါ်ဆိုသူကို ဖတ်ယူပုံမှာ ထိုနည်းဖြစ်သည်။
  replica နှစ်ခုနှင့် round-robin gateway ကို rmcp မဟုတ်ဘဲ axum ဖြင့် တည်ဆောက်ထားသည်။
- **Handle များ.** store၊ ၂၄ byte ကျပန်း handle များ၊ ငါးမိနစ်သက်တမ်းကုန်ချိန်နှင့်
  basket ၁၀၀ ခု ကန့်သတ်ချက်တို့ကို `Store`တွင် ထားရှိပြီး `Arc`.

ဤနမူနာတွင် resource များကို ဖော်ပြမထားသောကြောင့် `resources/read`
မရှိသော resource အတွက် `-32602` ကို ပြန်ပေးကြောင်း မစစ်ဆေးပါ။ MRTR
`input_required` ရလဒ်များ၊ `subscriptions/listen`သို့မဟုတ် Tasks extension ကိုလည်း မစမ်းသပ်ပါ။ rmcp
တွင် ၎င်းတို့အားလုံးအတွက် type များရှိသော်လည်း ဤသင်ခန်းစာတွင် အတည်မပြုထားပါ။

### Windows GNU toolchain မှတ်စုများ

ကျွန်ုပ်တို့က `x86_64-pc-windows-gnu`ဖြင့် အတည်ပြုခဲ့သည်၊ အကြောင်းမှာ MSVC toolchain အတွက်
Visual Studio Build Tools လိုအပ်သောကြောင့်ဖြစ်သည်။ GNU toolchain ဖြင့်:

- ဤ `windows-link` dependency အတွက် `dlltool`လိုအပ်ပြီး ၎င်းအတွက် assembler တစ်ခု လိုအပ်သည်
  (`as.exe`) Rust GNU toolchain တွင် မပါဝင်ပါ။ toolchain ၏
  `dlltool` သည် `as` မှ မဟုတ်ဘဲ ၎င်း၏ကိုယ်ပိုင်ဖိုင်တွဲမှ `PATH`အလုပ်လုပ်သောကြောင့် MinGW-w64
  binutils `as.exe` (နှင့် DLL များကို ၎င်းဘေးတွင်) သို့ ကူးယူပါ
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`။ ပြန်လည်လုပ်ဆောင်မှုတစ်ခု
  ကို `as.exe` တွင်သာ ထည့်ထားခြင်းကြောင့် `PATH` ဖြင့် မအောင်မြင်ခဲ့ပါ `CreateProcess`.
- MinGW `dlltool` လမ်းကြောင်းအရှည် ၂၆၀ စာလုံးထက်ကျော်လျှင် မအောင်မြင်ပါ။ build က
  ကို ပြပါက `Can't open def file`တိုသော `CARGO_TARGET_DIR`ကို သတ်မှတ်ပါ၊ ဥပမာ
  `C:\t`။ ထို့နောက် binary များကို `target\debug`.

အစား ထိုနေရာတွင် ထားရှိမည်။ ဤအဆင့်များသည် Windows GNU toolchain အတွက်သာ ဖြစ်သည်။ Linux၊ macOS နှင့် MSVC
build များကို ဤနမူနာအတွက် မလုပ်ဆောင်ခဲ့ပါ။

## ပြောင်းလဲမှုများ

ဤအရာများသည် 2025-11-25 ခေတ် rmcp 2.x server နှင့် client မှ ဤ
2026-07-28 နမူနာသို့ ပြောင်းလဲထားသည့်အချက်များ ဖြစ်သည်။ 2026-07-28 ကို ပံ့ပိုးသည့် ပထမဆုံး release မှာ rmcp 3.0.0 ဖြစ်သည်။

- **Client စတင်ခြင်း.** rmcp 2.x တွင် `client_config.serve(transport)` က လုပ်ဆောင်သည်
  `initialize`၊ ထို့နောက် `notifications/initialized`။ ဤ client သည်
  `serve_with_lifecycle` ကို
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ဖြင့် ခေါ်သည်။ ၎င်းက `server/discover` ကို ပို့ပြီး
  server က စာရင်းပြုစုထားသော ဦးစားပေး version များထဲမှ ပထမဆုံးတစ်ခုကို ရွေးသည်။
- **Handshake.** 2025-11-25 session တစ်ခုကို တစ်ကြိမ်သာ ညှိနှိုင်းသတ်မှတ်သည်။ 2026-07-28 တွင်
  handshake မရှိပါ။ ဤ server သည် 2026-07-28 ကိုသာ စာရင်းပြုစုထားသောကြောင့် rmcp က legacy
  `initialize` ကို `-32022`.
- **ဖြင့် ပယ်ချသည်.** တောင်းဆိုမှု metadata
  2025-11-25 တွင် session က version နှင့် `_meta` capability များကို သယ်ဆောင်သည်။ ယခုတွင် တောင်းဆိုမှုတိုင်းက
  protocol version၊ client အချက်အလက်နှင့် client capability များကို သယ်ဆောင်သည်။ server သည် မပံ့ပိုးသော
  version (`-32022`) သို့မဟုတ် မပါရှိသော field များကို ပယ်ချသည် (`-32602`).
- **HTTP.** 2025-11-25 server များသည် `Mcp-Session-Id`၊ GET stream တစ်ခုနှင့်
  `with_stateful_mode`ကို အသုံးပြုသည်။ ဤ server သည် session header မပို့ပါ။ ၎င်းက
  `with_legacy_session_mode(false)` (မှ အမည်ပြောင်းထားသော `with_stateful_mode`) နှင့်
  `with_stateless_protocol_metadata_required(true)`.
- **Server state.** Handler state သည် ယခင်က session တစ်ခုအထိသာ အသက်ရှင်နေတတ်သည်။ HTTP မှတစ်ဆင့် rmcp
  သည် ယခု request တစ်ခုစီအတွက် handler အသစ်တစ်ခုကို တည်ဆောက်သောကြောင့် basket store သည်
  ပြင်ပတွင် ရှိနေသည်။
- **Tool ရလဒ်များ.** `call_tool` ယခင်က `CallToolResult`ကို ပြန်ပေးသည်။ ယခု
  MRTR ကို သိရှိနားလည်သော `CallToolResponse`; `.into()` ကို ပြန်ပေးသည်
  `CallToolResult`.
- **Version မူဝါဒ.** Version ကို ယခင်က အတိအလင်းမဖော်ပြခဲ့ပါ။ ယခု
  `supported_protocol_versions()` နှင့် `get_info().with_protocol_version(...)`
  တို့က 2026-07-28 ဟု သတ်မှတ်ထားသည်။ client သည် `Discover`ကို အသုံးပြုပြီး `Auto`ကို မသုံးပါ။ ထို့ကြောင့် legacy peer
  တစ်ခုသည် တိတ်တဆိတ် အဆင့်လျှော့ချခြင်းမဟုတ်ဘဲ အမှားတစ်ခု ဖြစ်သည်။

မည်သို့ `Discover` နှင့် `Auto` က protocol တစ်ခုကို ရွေးချယ်ပုံအတွက်
[Rust ပြောင်းရွှေ့မှုကတ်](../../../20-migrate-legacy-peer/cards/rust.md)ကို ကြည့်ပါ။
မုဒ်များကို ကိုယ်တိုင် နှိုင်းယှဉ်ရန် `lifecycle` ဤဥပမာကို peer တစ်ခုနှင့် လုပ်ဆောင်ပါ:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

မျှော်လင့်ရမည့်အရာ `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`။
မုဒ်များမှာ `initialize`, `discover`, `auto`၊ နှင့် `auto-pinned`ဖြစ်သည်။ HTTP
peer အတွက် `http <url>` ကို command အစား ထည့်ပေးပါ။

ရင်းမြစ်များ:

- [rmcp-v3.0.0 release notes](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  နှင့် [RMCP 3.0 migration guide](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  နှင့် ၎င်း၏ [changelog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- သတ်မှတ်ချက်၏ [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  နှင့် [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->