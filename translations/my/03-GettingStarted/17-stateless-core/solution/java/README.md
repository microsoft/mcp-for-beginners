# Java ဖြင့် state မသိမ်းဆည်းသော core

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ရှာဖွေမှု၊ request တစ်ခုချင်းစီအတွက် metadata၊ သတ်မှတ်ထားသော handle များနှင့် replica များအကြား
authorization ကို တရားဝင် MCP Java SDK ဖြင့် လေ့လာပါ။
[သင်ခန်းစာနှင့် local-only identity သတိပေးချက်ကို ဖတ်ပြီး](../../README.md) HTTP
mode ကို မလုပ်ဆောင်မီ။

ဤ port တွင် SDK ၏ ခေတ်မီ API ကိုသာ အသုံးပြုထားပြီး `io.modelcontextprotocol.modern`ဖြစ်သည်။ ၎င်းသည်
အဟောင်း `io.modelcontextprotocol.server` နှင့်
`io.modelcontextprotocol.client` package များ သို့မဟုတ် Spring ကို အသုံးမပြုပါ။ ၎င်းသည် Python၊
TypeScript နှင့် C# ဖြေရှင်းချက်များနှင့် အပြုအမူတူညီပြီး ဘာသာစကားအပေါ်မမူတည်သော စမ်းသပ်မှုများကို အောင်မြင်သည်။

## လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Eclipse Temurin JDK 25.0.5.1+2၊ Apache Maven 3.9.x နှင့်
standard-library စမ်းသပ်မှု runner များအတွက် Python 3.13.17 ကို အသုံးပြုပါ။ ဤ directory အတွင်းတွင်-

```powershell
mvn -B -ntp clean verify
```

ဤအရာကို compile လုပ်ပြီး `--release 25`ကို အသုံးပြုကာ JUnit စမ်းသပ်မှု သုံးခုကို လုပ်ဆောင်ပြီး
လုပ်ဆောင်နိုင်သော jar နှစ်ခုကို တည်ဆောက်သည်- `target\server.jar` နှင့် `target\client.jar`။ Compile လုပ်ရာတွင်
warning များကို error အဖြစ် သတ်မှတ်ထားသည်။

သတ်မှတ်ထားသော version များမှာ-

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` နှင့် Jackson 3 JSON
  mapper).
- `tomcat-embed-core` 11.0.29 ဖြစ်ပြီး၊ ၎င်းသည် SDK ကို လုပ်ဆောင်ပေးသည့် servlet container ဖြစ်သည်။
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20 ဖြစ်ပြီး၊ STDIO သန့်ရှင်းနေစေရန် stderr သို့ log ရေးသည်။
- JUnit 6.1.3။

SDK ကိုယ်တိုင်က `reactor-core` 3.9.0-RC1 ကို ထည့်သွင်းပေးပြီး၊ ၎င်းသည်
`mcp-core` 2.2.0 က သတ်မှတ်ထားသော version ဖြစ်သည်။ ဤနမူနာက ၎င်းကို အစားထိုးမသတ်မှတ်ပါ။

source ဖိုင်များသည် `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` တွင်ရှိပြီး tool နှစ်ခုနှင့် မျှဝေသုံး basket store ပါဝင်သည်-
  ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသော server က ထုတ်ပေးသည့် handle များ၊ သက်တမ်းကုန်ချိန် 300 စက္ကန့်နှင့်
  basket 100 ခုအထိ ကန့်သတ်ချက်။
- `StatelessServer.java` သည် SDK တစ်ခုကို `McpServer` STDIO တွင် လုပ်ဆောင်ပေးပြီး၊ သို့မဟုတ် `--http`
  သည် Tomcat replica နှစ်ခုကို gateway နောက်ကွယ်တွင် လုပ်ဆောင်ပေးသည်။
- `LocalBoundary.java` သည် Origin၊ Host နှင့်
  သင်ကြားရေး token များကို စစ်ဆေးသည့် servlet filter ဖြစ်သည်။ ၎င်းသည် transport
  context မှတစ်ဆင့် ခေါ်ဆိုသူကို SDK ထံ ပေးပို့သည်။
- `Gateway.java` သည် round-robin HTTP gateway ဖြစ်ပြီး `X-Replica` header တစ်ခုကို
  response တစ်ခုစီတွင် ထည့်ပေးသည်။
- `StatelessClient.java` သည် SDK client ဖြစ်ပြီး ရှာဖွေမှု၊ မပံ့ပိုးသော version ကို စမ်းသပ်ခြင်း၊
  cache hint များနှင့် အခြား replica တစ်ခုတွင် ဆက်လက်အသုံးပြုနိုင်သော handle တစ်ခု ပါဝင်သည်။

## လုပ်ဆောင်ရန်

```powershell
java -jar target\client.jar
```

client သည် `target\server.jar` ကို STDIO မှတစ်ဆင့် စတင်ပြီး အောက်ပါအတိုင်း ပြသသည်-

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

client သည် revision ကို သတ်မှတ်ကာ အမွေအနှစ်
fallback မပါဘဲ အမှန်တကယ် ရှာဖွေမှုကို လုပ်ဆောင်သည်။

HTTP အတွက်၊ ဤ server ကို ဆက်လက်လုပ်ဆောင်ထားပါ-

```powershell
java -jar target\server.jar --http
```

၎င်းသည် `{"url":"http://127.0.0.1:8017/mcp"}`ကို ပြသသည်။ `--port 0` ကို အသုံးပြုပြီး
လွတ်နေသော port တစ်ခုကို ရွေးပါ။ အခြား terminal တစ်ခုတွင်-

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

အောက်ပါအတိုင်း ဖြစ်မည်ဟု မျှော်လင့်ပါ- `Created on A; continued on B` (သို့မဟုတ် `B` ပြီးနောက် `A`) နှင့်
`Documents: guide`။ Ctrl+C ဖြင့် server ကို ရပ်ပါ။

## အတည်ပြုခြင်း

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

အောက်ပါအတိုင်း ဖြစ်မည်ဟု မျှော်လင့်ပါ-

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol စမ်းသပ်မှု:** စမ်းသပ်မှု ငါးခု အောင်မြင်သည်။
- **Transcript စမ်းသပ်မှု:** စမ်းသပ်မှု တစ်ခု အောင်မြင်ပြီး
  အဆင့် ကိုးဆင့်ပါ မျှဝေထားသော wire transcript ကို ပြန်လည်လုပ်ဆောင်သည်။
- **Inspector:** အောက်ပါအစီအစဉ်အတိုင်း tool နှစ်ခု စာရင်းပြထားသည်- `create_basket` ထို့နောက်
  `add_document`.

စမ်းသပ်မှုများသည် ၎င်းတို့၏ server များကို ကိုယ်တိုင်စတင်ပြီး ရပ်တန့်သည်။ API ၏ မူလအချက်အလက်နှင့် အထောက်အထား
ကန့်သတ်ချက်များကို [သင်ခန်းစာတွင် ကြည့်ပါ](../../README.md#inspector-and-source-provenance).

## ဤနေရာတွင် Java SDK က လုပ်ဆောင်နိုင်သည့်အရာနှင့် မလုပ်ဆောင်နိုင်သည့်အရာ

SDK သည် protocol core ကို ကိုင်တွယ်ပေးသည်။ ဤနမူနာတွင် အောက်ပါတို့အတွက် ၎င်းကို အသုံးပြုထားသည်-

- `server/discover` နှင့် request တစ်ခုချင်းစီ၏ `_meta` envelope။
  `_meta` မပါသော request သည် Invalid Params (`-32602`)ကို ရရှိသည်။ မပံ့ပိုးသော version သည်
  `-32022`ကို ရရှိပြီး ပံ့ပိုးထားသော version များကို ဖော်ပြထားသည်။ `data.supported`.
- Cache hint များ။ `ToolsFeature.ofSync` ပုံသေတန်ဖိုး `tools/list` မှာ `ttlMs=0` ဖြစ်ပြီး
  `cacheScope=private`ဖြစ်သည်။ Repository သည် tool များကို သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း ပြန်ပေးသည်။
- စစ်ဆေးခြင်း `Mcp-Method` နှင့် `Mcp-Name` header များသည် body နှင့် ကိုက်ညီမှုရှိမရှိ၊
  `-32020` မကိုက်ညီပါက ပြုလုပ်ခြင်း။
- tool တစ်ခုစီ၏ input
  နှင့် output schema များနှင့် tool argument များ၊ ဖွဲ့စည်းထားသော result များကို အတည်ပြုခြင်း။
- Host-header စစ်ဆေးမှုများကို `DefaultServerTransportSecurityValidator`.
- HTTP တွင် session header မရှိပါ။ Request တစ်ခုစီကို သီးခြားကိုင်တွယ်သောကြောင့်
  gateway သည် ၎င်းကို replica တစ်ခုခုထံ ပေးပို့နိုင်သည်။

နမူနာတွင် အချို့အရာများကို ကိုယ်တိုင်ထည့်သွင်းထားပြီး အချို့အပိုင်းများကို အကောင်အထည်မဖော်ထားပါ-

- **Origin အတည်ပြုခြင်း.** သင်ခန်းစာတွင် `http` Origin များကိုသာ လက်ခံပြီး
  `localhost` သို့မဟုတ် `127.0.0.1`ဖြစ်သည်။ ဗလာဖြစ်သောနှင့် loopback မဟုတ်သော Origin များကို 403 ပြန်ပေးသည်။
- **ခေါ်ဆိုသူ၏ အထောက်အထား.** bearer token မှ ခေါ်ဆိုသူသို့ ချိတ်ဆက်ပေးသည့် mapping သည် နမူနာ code ဖြစ်ပြီး
  မှတ်တမ်းတင်ထားသော local သင်ကြားရေး token နှစ်ခုကိုသာ လက်ခံသည်။ ခေါ်ဆိုသူကို tool များထံ ပေးပို့သည့်
  `contextExtractor` hook ကို SDK က ပံ့ပိုးသည်။ STDIO တွင်
  header များမရှိသဖြင့် ခေါ်ဆိုသူမှာ `local-process`.
- **မပံ့ပိုးသော version ကို စမ်းသပ်ခြင်း.** SDK client သည် ၎င်း၏ ကိုယ်ပိုင် protocol
  version ကို အမြဲပို့သည်။ Client သည် `1900-01-01` request envelope ကို လက်ဖြင့် တည်ဆောက်ပြီး
  SDK transport ၏ `exchange` method မှတစ်ဆင့် ပို့သည်။
- **Replica များနှင့် gateway.** Replica နှစ်ခုလုံးသည် JVM တစ်ခုတည်းတွင် လုပ်ဆောင်ပြီး basket
  store နှင့် request အခြေအနေကို round-trip အကြိမ်များစွာအတွက် ကာကွယ်ပေးသည့် key ကို မျှဝေသုံးသည်။ သီးခြား process များဖြင့် ဖွဲ့ထားသော
  စနစ်တစ်ခုတွင် database နှင့် သတ်မှတ်ထားသော မျှဝေသုံး key လိုအပ်မည်။
  gateway သည် နမူနာ code ဖြစ်ပြီး SDK ၏ အစိတ်အပိုင်းမဟုတ်ပါ။
- **စမ်းသပ်အသုံးမပြုထားသောအရာများ.** round-trip အကြိမ်များစွာပါသော request များ (`input_required`),
  `subscriptions/listen`နှင့် resource များကို SDK က ပံ့ပိုးသော်လည်း ဤသင်ခန်းစာတွင် အသုံးမပြုထားပါ။
  ထို့ကြောင့် စမ်းသပ်မှုများက ၎င်းတို့ကို မစစ်ဆေးပါ။
- **မပံ့ပိုးပါ.** Tasks extension ကို Java SDK 2.2.0 က မပံ့ပိုးပါ။
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ဤနမူနာတွင် extension ပံ့ပိုးမှုရှိသည်ဟု မဆိုထားပါ။
- **API တည်ငြိမ်မှု.** ခေတ်မီ API သည် 3.0 အထိ minor release များတွင် ပြောင်းလဲနိုင်သည်။
- **Scratch directory များ.** Tomcat သည်
  `%TEMP%\mcp-for-beginners-17-java`အောက်တွင် ဗလာ scratch directory များကို ဖန်တီးသည်။ လုပ်ဆောင်ပြီးနောက် ၎င်းတို့ကို ဖျက်နိုင်သည်။

## ပြောင်းလဲမှု ကွာခြားချက်များ

ဤအရာများသည် 2025-11-25 revision အတွက် ရေးသားထားသော Java server မှ ပြောင်းလဲထားသည့်အချက်များဖြစ်သည်။
ရင်းမြစ်များ-
[Java SDK 2.2.0 ထုတ်ဝေမှု မှတ်စုများ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
နှင့် [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x line အတွင်းရှိ API ပြောင်းလဲမှုများအတွက်
[MIGRATION-2.0.md ကို ကြည့်ပါ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API ကို ရွေးချယ်ခြင်း.** 2025-11-25 ခေတ်က server တစ်ခုတွင် အဟောင်း
  `io.modelcontextprotocol.server.McpServer`ကို အသုံးပြုသည်။ ဤ server တွင်
  `io.modelcontextprotocol.modern.server.McpServer`ကို အသုံးပြုသည်။ Protocol ကို
  package ကို ရွေးခြင်းဖြင့် ရွေးချယ်ရပြီး အလိုအလျောက် ပြောင်းလဲသတ်မှတ်ပေးခြင်း မရှိပါ။
- **Handshake.** နှင့် `initialize` အပြန်အလှန်ဖလှယ်မှု `notifications/initialized` မရှိတော့ပါ။ ခေတ်မီ server သည်
  ကို မပံ့ပိုးသော version `initialize` အမှားဖြင့် ပယ်ချသည်။ Client များသည်
  ကို ခေါ်ဆိုနိုင်သည်၊ သို့မဟုတ် request ကို တိုက်ရိုက်ပို့နိုင်သည်။ `server/discover`။
- **စွမ်းဆောင်ရည်များနှင့် version.** ၎င်းတို့ကို ယခင်က connection တစ်ခုစီအတွက် တစ်ကြိမ် ညှိနှိုင်းသတ်မှတ်ခဲ့သည်။ ယခုအခါ
  request တစ်ခုစီတွင် ၎င်းတို့ကို `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`နှင့်
  `clientInfo`).
- **Session များ.** မရှိတော့ပါ `Mcp-Session-Id` header နှင့် session တစ်ခုချင်းစီဆိုင်ရာ အခြေအနေတို့လည်း မရှိပါ။
  server သည် session header မပို့ပါ။ အခြေအနေကို server က ထုတ်ပေးပြီး ခေါ်ဆိုသူနှင့်
  ချိတ်ဆက်ထားသော handle များတွင် သိမ်းဆည်းသည်။
- **HTTP header များ.** Client များသည် `Mcp-Method` နှင့် `Mcp-Name`ကို ပို့ပြီး server သည်
  ၎င်းတို့ကို body နှင့် တိုက်စစ်သည်။
- **Catalog များ.** server တွင် မှတ်ပုံတင်ထားသော Specification များကို
  သင်အကောင်အထည်ဖော်သော repository များဖြင့် အစားထိုးထားသည်။ ဥပမာ `McpSyncToolRepository`ကဲ့သို့ဖြစ်ပြီး cache
  hint များ ပါဝင်သည်။
- **Server မှ client သို့ request များ.** Sampling၊ elicitation၊ roots နှင့် ping တို့ကို
  result များဖြင့် အစားထိုးထားသည်။ `input_required` Roots၊ sampling နှင့် logging တို့ကို
  အသုံးမပြုရန် အကြံပြုထားသည်။

အဟောင်း stateless option (`McpStatelessSyncServer` နှင့်
`HttpServletStatelessServerTransport`) သည် 2026-07-28 protocol မဟုတ်ပါ။ ၎င်းသည်
2025-11-25 နှင့် ထိုထက်စောသော revision များကို ဆက်လက်အသုံးပြုသည်။ 2.2.0 ထုတ်ဝေမှု မှတ်စုများတွင် ခေတ်မီ
package သည် "ဤ 'ခေတ်မီ၊ state မသိမ်းဆည်းသော' protocol ကို
'အဟောင်း၊ state မသိမ်းဆည်းသော' implementation မှ ခွဲခြားသတ်မှတ်ရန်" ရှိသည်ဟု ဖော်ပြထားသည်။ Spring AI 2.1.0 ကို အသုံးပြုပါက
`MODERN` mode ကို အတိအလင်း ရွေးချယ်ပါ။ ပုံမှန်အားဖြင့် အဟောင်းကို ရွေးထားခြင်းက server ကို ၏ စံနှုန်းနှင့် ကိုက်ညီစေမည်မဟုတ်ပါ။
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->