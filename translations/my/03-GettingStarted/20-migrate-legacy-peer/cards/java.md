# Java ပြောင်းရွှေ့မှု လမ်းညွှန်ကတ်

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP peer ကို 2025-11-25 revision မှ
2026-07-28 သို့ ပြောင်းရွှေ့ရန် ဤလမ်းညွှန်ကတ်ကို အသုံးပြုပါ။ ၎င်းတွင် အဓိကလုပ်ဆောင်ချက်များ ညီမျှမှုကိုသာ ဖော်ပြထားပြီး extension လေ့ကျင့်ခန်းများ မပါဝင်ပါ။

## library ကို ရွေးချယ်ပါ

- **တရားဝင် SDK.** MCP Java SDK 2.2.0 ကို အသုံးပြုပါ (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API သည် `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) နှင့် `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`)တွင် ရှိသည်။ legacy `io.modelcontextprotocol.server` နှင့်
  `io.modelcontextprotocol.client` package များမှာ မပြောင်းလဲဘဲ
  အစောပိုင်း revision များကို ဆက်လက်အသုံးပြုသည်။ package ကို ရွေးချယ်ခြင်းဖြင့် protocol ကို ရွေးချယ်ပါသည်။
  [2.2.0 ထုတ်ဝေမှုမှတ်စုများ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  နှင့်
  [ခေတ်မီ server လမ်းညွှန်](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ခေတ်မီ protocol ကို အတိအလင်း ရွေးချယ်ပါ။
  ဆက်တင်ကို မသတ်မှတ်ပါက server သို့မဟုတ် connection သည် legacy protocol ကို ဆက်လက်အသုံးပြုသည်။
  - Server: `spring.ai.mcp.server.protocol=MODERN`ကို ကြည့်ပါ။
    [MCP 2026-07-28 ("ခေတ်မီ") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: `protocol: MODERN` တစ်ခုစီတွင်
    `spring.ai.mcp.client.streamable-http.connections.<name>` ကို သတ်မှတ်ပါ။ ကြည့်ရန်
    [MCP 2026-07-28 ("ခေတ်မီ") Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** သည် တရားဝင် MCP SDK မဟုတ်ပါ။
  [SDK စာရင်း](https://modelcontextprotocol.io/docs/sdk) တွင် Java အတွက်
  `modelcontextprotocol/java-sdk` ကို ဖော်ပြထားသည်။ LangChain4j နမူနာတစ်ခုက
  2026-07-28 နှင့် ကိုက်ညီကြောင်း မပြသပါ။

## Legacy stateless သည် July stateless မဟုတ်ပါ

SDK ၏ legacy stateless server (`McpStatelessSyncServer` နှင့်
`HttpServletStatelessServerTransport`) သည် 2025-11-25 နှင့် ၎င်းထက်စောသော revision များကို အသုံးပြုသည်။
session များမပါဘဲ ၎င်းကို လုပ်ဆောင်ခြင်းဖြင့် 2026-07-28 server ဖြစ်သွားသည် မဟုတ်ပါ။
2.2.0 ထုတ်ဝေမှုမှတ်စုများအရ protocol အသစ်ကို ၎င်း၏ ကိုယ်ပိုင် package တွင် ထည့်သွင်းထားသည်။ အကြောင်းမှာ
ဤ 'ခေတ်မီ၊ stateless' protocol ကို 'legacy၊ stateless'
implementation နှင့် ကွဲပြားစေရန် ဖြစ်သည်။

## ပြောင်းလဲမှုများ

- မရှိပါ `initialize` handshake မရှိပါ။ ခေတ်မီ server သည် `initialize`
  ကို unsupported-version error ဖြင့် ငြင်းပယ်သည်။ Client များသည် `server/discover`ကို ခေါ်ဆိုနိုင်သည်၊ သို့မဟုတ်
  request ကို တိုက်ရိုက်ပေးပို့နိုင်သည်။
- request တိုင်းတွင် protocol version၊ client capabilities နှင့် client
  အချက်အလက်များကို `_meta`တွင် ထည့်သွင်းရသည်။ envelope မပါလျှင် Invalid Params (`-32602`)ဖြစ်ပြီး
  unsupported version ဖြစ်ပါက `-32022`.
- မရှိပါ `Mcp-Session-Id` header မရှိပါ။ အခြေအနေကို server က ထုတ်ပေးသော၊ ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသည့် handle များတွင် သိမ်းဆည်းထားသည်။
  ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသည်။
- HTTP client များသည် `Mcp-Method` နှင့် `Mcp-Name`ကို ပေးပို့ပြီး server က ၎င်းတို့ကို
  body ရှိ တန်ဖိုးများနှင့် (`-32020` မကိုက်ညီပါက).
- Server က စတင်ပေးပို့သော request များအစား round-trip အကြိမ်များစွာ လိုအပ်သော request များကို အသုံးပြုသည်။
  server သည် `resultType: "input_required"`ပါဝင်သော ရလဒ်တစ်ခုကို ပြန်ပေးသည်။ Roots၊
  sampling နှင့် logging တို့ကို
  [အသုံးမပြုရန် အကြံပြုထားသည်](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  ကို ကြည့်ပါ
  [ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## အဆင့်နှင့် extension များ

Java သည် [SDK စာရင်း](https://modelcontextprotocol.io/docs/sdk).
ရှိ [SDK အဆင့်များ စာမျက်နှာ](https://modelcontextprotocol.io/community/sdk-tiers) တွင် ဖော်ပြထားသည်မှာ
Tier 2 SDK များကို "တက်ကြွစွာ ထိန်းသိမ်းထားပြီး specification အပြည့်အဝ
ပံ့ပိုးနိုင်ရန် လုပ်ဆောင်နေသည်" ဟု ဆိုထားသည်။ မည်သည့်အဆင့်ကမျှ extension ပံ့ပိုးမှုကို အာမမခံပါ။ ထိုစာမျက်နှာတွင်ပင်
Tasks ကဲ့သို့သော protocol extension များကို "မည်သည့်အဆင့်အတွက်မျှ မဖြစ်မနေလိုအပ်သည် မဟုတ်" ဟု ဖော်ပြထားသည်။ Java SDK
2.2.0 တွင် Tasks ကို
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
အတွက် "မပံ့ပိုးသေးပါ" ဟု စာရင်းပြုထားပြီး၊
[client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
အတွက် "Tasks အပါအဝင် Extensions" ဟု စာရင်းပြုထားသည်။ ဤလမ်းညွှန်ကတ်ကို အခြေခံ၍ Java က extension များကို ပံ့ပိုးသည်ဟု မဆိုပါနှင့်။

## ညီမျှမှု စစ်ဆေးချက်ကို လုပ်ဆောင်ပါ

Java သို့ ပြောင်းထားသော
[stateless core သင်ခန်းစာ](../../17-stateless-core/solution/java/README.md) သည်
Python၊ TypeScript နှင့် C ဖြေရှင်းချက်များကဲ့သို့ ဘာသာစကားမရွေး တူညီသော စမ်းသပ်မှုများကို လုပ်ဆောင်သည်။# ဖြေရှင်းချက်များ။
Temurin JDK 25.0.5.1+2၊ Maven 3.9.x နှင့် Python 3.13.17 ကို အသုံးပြုပါ။
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

မျှော်လင့်ရမည့်ရလဒ်များ။

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol စမ်းသပ်မှု:** `Ran 5 tests` နှင့် `OK`.
- **Transcript စမ်းသပ်မှု:** `Ran 1 test` နှင့် `OK`. စမ်းသပ်မှုသည် အဆင့်ကိုးဆင့်လုံးကို ပြန်လည်လုပ်ဆောင်သည်
  မျှဝေထားသော wire transcript မှ။

ဤစစ်ဆေးမှုများတွင် discovery၊ request တစ်ခုချင်းစီအတွက် envelope နှင့် version error များ၊
တည်ငြိမ်သော tool အစီအစဉ်နှင့် cache အရိပ်အမြွက်များ၊ replica နှစ်ခုတစ်လျှောက် ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသည့် handle တစ်ခုတို့ ပါဝင်သည်။ ၎င်းတို့တွင်
round-trip အကြိမ်များစွာ လိုအပ်သော request များ၊
`subscriptions/listen`resource များ သို့မဟုတ် မည်သည့် extension မျှ မပါဝင်ပါ။

## peer အဟောင်းနှင့် စမ်းသပ်မှုကို လုပ်ဆောင်ပါ

ဤ [Java peer အဟောင်းနှင့် စမ်းသပ်မှု](../solution/java/README.md) သည် SDK 2.2.0 ၏
ခေတ်မီ client နှင့် legacy client များကို Python ဖြေရှင်းချက်တွင် သုံးထားသည့်အတိုင်း ပြောင်းလဲခြင်းမရှိသော Python peer များနှင့် ချိတ်ဆက်ပြီး wire ကို စစ်ဆေးသည်။
JDK နှင့် Maven တူညီသည့်အရာများကို အသုံးပြုပြီး Python 3.10 သို့မဟုတ်
ထို့ထက်နောက်ပိုင်းကို `python`အဖြစ် အသုံးပြုပါ။
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

မျှော်လင့်ရမည့်ရလဒ်များ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. စမ်းသပ်မှုများက
SDK 2.2.0 နှင့်ပတ်သက်၍ အောက်ပါတို့ကို တွေ့ရှိခဲ့သည်။

- **အလိုအလျောက် fallback မရှိပါ.** ခေတ်မီ client သည်
  `initialize`ကို ဘယ်တော့မျှ မပေးပို့ဘဲ legacy client က အမြဲပေးပို့သည်။ package ကို ရွေးချယ်ခြင်းသည်
  အသုံးပြုမည့်ခေတ်ကို ရွေးချယ်ခြင်းဖြစ်သောကြောင့် ဖြေရှင်းချက်သည် သင်ကိုယ်တိုင် ရွေးချယ်မှသာ fallback လုပ်သည်။
- **ခေတ်မီ client သည် ကိုယ်တိုင် စမ်းသပ်မရှာဖွေပါ.** အရင်ဆုံး `discover()` ကို ခေါ်ပါ။
  ၎င်းမပါဘဲ၊ `tools/call` 2025-11-25 peer သို့ ပေးပို့သော request သည် error မရှိဘဲ အောင်မြင်သည်၊
  အကြောင်းမှာ client က မရှိသော `resultType` ကို ပြည့်စုံသည်ဟု ယူဆသောကြောင့် ဖြစ်သည်။ trace
  guard ကသာ ၎င်းကို ဖမ်းယူနိုင်သည်။
- **ခေတ်မီ client သည် `structuredContent`** ကို
  `outputSchema`နှင့် မတိုက်ဆိုင်မှု ရှိမရှိ စစ်ဆေးမထားပါ။ ဖြေရှင်းချက်က SDK ၏
  `JsonSchemaValidator`ကို အသုံးပြု၍ စစ်ဆေးသည်။ legacy client သည် သင်
  `enableCallToolSchemaCaching(true)`.
- **ကို ခေါ်ဆိုမှသာ စစ်ဆေးသည်။ `McpHttpStatusException`** HTTP 401 နှင့် 403 တို့သည် status၊
  header နှင့် body ပါဝင်သည့် `WWW-Authenticate` အဖြစ် ရောက်ရှိလာသဖြင့် challenge ကို ဆက်လက်ထိန်းသိမ်းထားသည်။
  ဖြေရှင်းချက်သည် ၎င်းတို့ပြီးနောက် `initialize` ကို ဘယ်တော့မျှ မပေးပို့ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->