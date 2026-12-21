# C# ရွှေ့ပြောင်းရေး လမ်းညွှန်ကတ်

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤကတ်ကို အသုံးပြု၍ C# MCP peer ကို 2025-11-25 revision မှ
2026-07-28 သို့ တရားဝင် C# SDK 2.4.1 ဖြင့် ရွှေ့ပြောင်းပါ။ 2.4.0 မှ 2.4.1 သို့
patch၊ stateless HTTP၊ discovery-first client များ၊ deprecated API များနှင့်
Tasks extension တည်ရှိရာနေရာတို့ကို ဖော်ပြထားသည်။

## စာကြည့်တိုက်ကို ရွေးချယ်ပါ

- **တရားဝင် SDK.** C ကို အသုံးပြုပါ# SDK 2.4.1 ကို .NET SDK 10.0.404 (runtime 10.0.15),
  ဖြင့် target လုပ်ထားသည် `net10.0`။ C# သည်
  [SDK စာရင်းတွင်](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting၊ dependency injection နှင့် stdio။
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP server များ
    (`WithHttpTransport` နှင့် `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ကို package နှစ်ခုစလုံးမှ ရရှိနိုင်သည်။
- **package တစ်ခုတည်း၊ revision နှစ်မျိုးစလုံး.** Java နှင့် မတူဘဲ သီးခြား “modern”
  package မရှိပါ။ revision ကို `ProtocolVersion` server ပေါ်တွင်
  နှင့် client options များဖြင့် ရွေးချယ်ပါ။

## 2.4.0 မှ 2.4.1 သို့

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
ကို 2026-12-04 တွင် ထုတ်ဝေခဲ့သည်။ ၎င်းသည် serialization patch ဖြစ်ပြီး protocol ပြောင်းလဲမှု မဟုတ်ပါ။
[နှိုင်းယှဉ်ကြည့်ရန်](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
တွင် client ၏ discovery သို့မဟုတ် negotiation code ကို မထိခိုက်ပါ။ ပြောင်းလဲမှု သုံးခုမှာ-

- **မှတ်ချက်အချက်အလက်ပါသော content
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 တွင် `annotations` နှင့် resource link ပါသော content များသည် `icons`
  serialize လုပ်၍မရခဲ့ပါ။ Client တွင် `-32603` “အမှားတစ်ခု ဖြစ်ပွားခဲ့သည်။” ဟု ပြသခဲ့သည်။ 2.4.1 က
  ဤပြဿနာကို ဖြေရှင်းထားသည်။
- **Null property များ
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ပုံမှန် serializer option များသည် ယခုအခါ `null` အသုံးပြုသူ သတ်မှတ်ထားသော property များကို
  တွင် `structuredContent` နှင့် client များပေးပို့သော tool argument များတွင် ရေးသားပေးသည်။ Protocol
  type များတွင် null member များကို ချန်လှပ်ထားဆဲဖြစ်သည်။ ယခုအခါ Tasks server သည် အမြဲရေးသားပေးသည် `ttlMs`
  (`null` ဆိုသည်မှာ အကန့်အသတ်မရှိခြင်း)ဖြစ်ပြီး 2.4.0 Tasks client သည်
  `"ttlMs": null`ကို ဖတ်၍မရပါ။ Tasks client များကို အရင်အဆင့်မြှင့်ပါ၊ သို့မဟုတ် store အတွက် ကန့်သတ်ချက်ရှိသော
  `DefaultTimeToLive`.
- **Sampling media
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling image နှင့် audio data များကို base64 ဖြင့် နှစ်ကြိမ် encode လုပ်တော့မည် မဟုတ်ပါ။

ဤပြောင်းလဲမှုများထဲမှ တစ်ခုမျှ သင်ခန်းစာတွင် စမ်းသပ်ထားသော call များကို မထိခိုက်ပါ။ C# နမူနာတစ်ခုစီကို
ဖြင့် တည်ဆောက်ထားပြီး `0 Warning(s)` နှင့် `0 Error(s)` တို့ဖြင့် တည်ဆောက်ကာ
version နှစ်မျိုးစလုံးတွင် test suite ကို အောင်မြင်ခဲ့သည်။
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ရှိ contract check များက ပြုပြင်ချက်နှစ်ခုကို
သက်သေပြသည်။ 2.4.0 တွင် မျှော်လင့်ထားသည့်အကြောင်းရင်းကြောင့် ကျရှုံးသည်-

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: stateless HTTP သည် ပုံမှန်အခြေအနေဖြစ်သည်

`HttpServerTransportOptions.SessionMode` ၏ ပုံမှန်တန်ဖိုးသည်
`HttpServerSessionMode.Stateless` 2026-07-28 မှစ၍ (SEP-2567). `Stateless` သည်
အပေါ်ရှိ အသုံးပြုရလွယ်ကူသော property တစ်ခုဖြစ်သည်။ `SessionMode`: `Stateless = true` က ရွေးချယ်ပေးသည်
`HttpServerSessionMode.Stateless`။ ရည်ရွယ်ချက်ကို မြင်သာစေရန် သင်ခန်းစာနမူနာများတွင် ၎င်းကို အတိအလင်း သတ်မှတ်ထားသည်-
ရည်ရွယ်ချက်ကို မြင်သာအောင် ပြထားသည်-

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 တောင်းဆိုချက်များ | `initialize` client များ |
| --- | --- | --- |
| `Stateless` (မူလ) | တောင်းဆိုမှုတစ်ခုစီအလိုက် ဆောင်ရွက်သည်။ `Mcp-Session-Id`မရှိပါ။ GET၊ DELETE နှင့် `/sse` တို့ကို ပိတ်ထားသည်။ | Session မရှိပါ။ တောင်းဆိုမှုတစ်ခုစီသည် သီးခြားဖြစ်သည်။ |
| `Stateful` | ကို အသုံးပြုပြီး ပယ်ချသည် `-32022`ဖြစ်သောကြောင့် လမ်းကြောင်းနှစ်မျိုး ပံ့ပိုးသော client သည် အဆင့်လျှော့အသုံးပြုသည်။ | Session တစ်ခု ရယူပါ။ |
| `StatefulForInitializeClients` | endpoint တစ်ခုတည်းတွင် တောင်းဆိုမှုတစ်ခုစီအလိုက် ဆောင်ရွက်သည်။ | Session တစ်ခု ရယူပါ။ Client များကို တဖြည်းဖြည်း ပြောင်းရွှေ့ရန် ဤနည်းကို သုံးပါ။ |

Stateless mode သည် server-to-client request များ ပေးပို့၍မရပါ။ Multi round-trip
request များကို (`input_required`) အစား အသုံးပြုပါ။ ကြည့်ပါ
[သင်ခန်းစာ 18](../../18-multi-round-trip/README.md)။ Session များနှင့်သာ
သက်ဆိုင်သော option များဖြစ်သည့် `IdleTimeout`, `MaxIdleSessionCount`နှင့်
`EventStreamStore`တို့သည် `MCP9006`.

`McpServerOptions.ProtocolVersion` အောက်တွင် သုံးမရတော့ပါ။ Server က လက်ခံမည့်အရာကို

- `null`က ဆုံးဖြတ်သည်- revision ငါးမျိုးစလုံး။ `initialize` Client များသည် မိမိတို့တောင်းဆိုသည့် version ကို ရရှိသည်
  သို့မဟုတ် `2025-11-25`။ Discovery client များသည် `2026-07-28`.
- `"2026-07-28"`ကို ရရှိသည်- server က ပယ်ချသည် `initialize`.
- အစောပိုင်းတန်ဖိုးတစ်ခုဖြစ်သည်- server သည် 2026-07-28 per-request metadata ကို ပယ်ချသည်။

## Client: အရင်ရှာဖွေပြီး၊ ထို့နောက် အစားထိုးနည်းသုံးပါ

`McpClientOptions.ProtocolVersion` က negotiation ကို ထိန်းချုပ်သည်-

- **`null` (မူလတန်ဖိုး).** Client သည် 2026-07-28 ကို ဦးစားပေးပြီး
  `server/discover`ဖြင့် စမ်းသပ်သည်။ စမ်းသပ်မှုတွင် error ဖြစ်ခြင်း သို့မဟုတ် အချိန်ကုန်ဆုံးခြင်း ဖြစ်ပါက
  `initialize` handshake ကို အသုံးပြုပြီး server က ကမ်းလှမ်းသည့် version သို့ အဆင့်လျှော့သည်။
- **`"2026-07-28"`.** ဤသည်မှာ တောင်းဆိုထားသော version နှင့် အနည်းဆုံး version နှစ်ခုစလုံးဖြစ်သည်။
  Client သည် အဆင့်လျှော့မလုပ်ဘဲ `McpException` ကို ပစ်လွှတ်သည်။ Request တိုင်းတွင်
  ပါဝင်သည် `io.modelcontextprotocol/protocolVersion` ကို `_meta`.
- **အစောပိုင်း version တစ်ခုဖြစ်သည့် `"2025-11-25"`.** Client သည် စမ်းသပ်မှုကို ကျော်သွားပြီး
  ကို အသုံးပြုသည် `initialize`.

စမ်းသပ်မှုသည် စောင့်ဆိုင်းသည် `DiscoverProbeTimeout`။ ပုံမှန်အားဖြင့် 5 စက္ကန့်ဖြစ်သည်။ အစမှ စတင်ဖွင့်သော
stdio child တစ်ခုဖြစ်သည့် `dotnet` build agent အလုပ်များနေချိန် DLL ကို load လုပ်နေပါက
၎င်းကို အချိန်မီ မရနိုင်ပါ။ သတ်မှတ်ထားသော client သည် “Server သည် တောင်းဆိုထားသော
protocol version '2026-07-28' ကို မပံ့ပိုးပါ” ဟူသော error ကို ပစ်လွှတ်ပြီး၊ version မသတ်မှတ်ထားသော client သည် တိတ်တဆိတ် အဆင့်လျှော့ကာ
`initialize`သို့ ပြောင်းသွားသည်။ အစမှစတင်သော peer များအတွက် timeout ကို တိုးမြှင့်ပါ-

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

ဤပြဿနာသည် 2.4.1 ကို အတည်ပြုစမ်းသပ်နေစဉ် ဖြစ်ပွားခဲ့သည်။ Test suite အများအပြား တစ်ပြိုင်နက် လုပ်ဆောင်နေချိန်တွင်
သင်ခန်းစာ 17 နှင့် 18 ရှိ stdio SDK client test များသည် ထို error ကြောင့် ကျရှုံးခဲ့သည်။ ၎င်းတို့ကို
တစ်ခုချင်းစီ သီးသန့်လုပ်ဆောင်သောအခါ suite နှစ်ခုစလုံး နှစ်ကြိမ်တိုင် အောင်မြင်ခဲ့သည်။

## Deprecated API များသည် compile လုပ်ချိန်တွင် သတိပေးချက်ပေးသည်

Roots၊ sampling နှင့် logging တို့သည် diagnostic `MCP9005`ကို မျှဝေသုံးစွဲသည်။ Message တစ်ခုစီတွင်
“ *feature* feature ကို specification version 2026-07-28 မှစ၍ deprecated လုပ်ထားပြီး
နောင် version တစ်ခုတွင် ဖယ်ရှားနိုင်သည်။ နောက်ထပ်အချက်အလက်အတွက် SEP-2577 ကို ကြည့်ပါ။” ဟု ဖော်ပြထားသည်။
သက်ရောက်မှုရှိသော member များမှာ-

- Roots: `McpClientHandlers.RootsHandler` နှင့် `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`၊ နှစ်ခုစလုံး `McpServer.SampleAsync`
  overload များ၊ `McpServer.AsSamplingChatClient`နှင့်
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

သတိပေးချက်တစ်ခုစီကို ပြောင်းရွှေ့ရန် လုပ်ဆောင်ရမည့်အလုပ်အဖြစ် သတ်မှတ်ပါ။ သတိပေးချက်ကို ပိတ်ထားမည့်အစား
server-to-client request များကို multi round-trip request များသို့ ပြောင်းရွှေ့ပါ။ အကယ်၍
peer အဟောင်းများအတွက် call တစ်ခုကို ဆက်လက်ထားရန် လိုအပ်ပါက `MCP9005` ထို call တစ်ခုတည်းပတ်လည်တွင်သာ အသုံးပြုပါ။ ရှာဖွေရန် အခြား
obsolete API များမှာ- `MCP9004` (legacy SSE), `MCP9006` (session သာသုံးနိုင်သော
HTTP option များ)နှင့် `MCP9007` (`AuthorizationRedirectDelegate`တို့ဖြစ်သည်။ အသုံးပြုရန်မှာ
`AuthorizationCallbackHandler`)ဖြစ်သည်။ ကြည့်ပါ
[diagnostic စာရင်း](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ဤ repository ရှိ C# နမူနာများကို သတိပေးချက်မရှိဘဲ build လုပ်နိုင်သောကြောင့် ၎င်းတို့ထဲမှ မည်သည့်နမူနာမျှ
ဤ API များကို မခေါ်ပါ။

## Tasks သည် သီးခြား package ဖြစ်သည်

Tasks extension ကို
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
အပေါ်တွင် အတိအကျ မှီခိုသော ၎င်း၏ package အဖြစ် ထုတ်ဝေထားသည် `ModelContextProtocol [2.4.1]`ဖြစ်သောကြောင့် နှစ်ခုစလုံးကို
တစ်ပြိုင်နက် အဆင့်မြှင့်ပါ။ ၎င်းကို experimental ဟု အမှတ်အသားမပြုထားပါ။

- Server: `WithTasks(store)` ကို ကြေညာပေးပြီး `io.modelcontextprotocol/tasks` နှင့်
  ကို ဆောင်ရွက်ပေးသည် `tasks/get`, `tasks/update`တို့ကိုလည်း ဆောင်ရွက်ပေးပြီး `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`နှင့်
  `CallToolWithPollingAsync`.

သင်ကိုယ်တိုင် ဖြည့်ဆည်းရမည့် အချက်နှစ်ချက်-

- `InMemoryMcpTaskStore` သည် task တစ်ခုကို ၎င်း၏ caller နှင့် ချိတ်ဆက်ပေးခြင်း မရှိပါ။
- သည် `tasks/cancel` handler သည် store က
  ငြင်းပယ်သည့်အခါတွင်ပင် request ကို လက်ခံကြောင်း ပြန်လည်အတည်ပြုသည်။ Cancel ကို ငြင်းပယ်ရန် store သည် exception ပစ်လွှတ်ရမည်။

သည် [C# Tasks နမူနာတွင်](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
opt-in၊ polling၊ cancel နှင့် task တစ်ခုစီကို ၎င်း၏ caller နှင့် ချိတ်ဆက်ပေးသော store တို့ကို ပြသထားသည်။

## ၎င်းကို လုပ်ဆောင်ပါ

.NET SDK 10.0.404 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။ Python test များသည်
standard library ကိုသာ သုံးသည်။ Code block တစ်ခုစီသည် repository root မှ စတင်သည်။

Stateless core
([သင်ခန်းစာ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Multi round-trip
([သင်ခန်းစာ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 smoke test များနှင့် SDK contract check များ- စာရင်းပါ project ခုနစ်ခုကို build လုပ်ပါ
ရှိ [.NET test လမ်းညွှန်](../../tests/dotnet/README.md)ထို့နောက် အောက်ပါတို့ကို လုပ်ဆောင်ပါ-

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 တွင် အောက်ပါရလဒ်များကို မျှော်လင့်ပါ-

- **Build လုပ်သည်:** `0 Warning(s)` နှင့် `0 Error(s)` project တစ်ခုစီအတွက်။
- **သင်ခန်းစာ 17 protocol test:** `Ran 5 tests` နှင့် `OK`.
- **သင်ခန်းစာ 17 transcript test:** `Ran 1 test` နှင့် `OK`။ Test သည် မျှဝေထားသော wire transcript ၏
  အဆင့် ကိုးဆင့်လုံးကို ပြန်လည်လုပ်ဆောင်သည်။
  `first-request-without-discovery` မှ `missing-envelope`.
- **သင်ခန်းစာ 18 protocol test:** `Ran 5 tests` နှင့် `OK`.
- **Smoke test များ:** သုံး `PASS contract` လိုင်း (protocol pin၊ nullable
  structured output နှင့် မှတ်ချက်အချက်အလက်ပါသော content)၊ ထို့နောက်
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** စစ်ဆေးချက် ငါးခု `PASS` ကို စစ်ဆေးသည်၊ ထို့နောက်
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ဤစစ်ဆေးမှုများတွင် discovery၊ per-request envelope နှင့် version error များ၊
cache hint များ၊ caller-bound handle များ၊ multi round-trip request များနှင့် Tasks
extension တို့ကို စစ်ဆေးထားသည်။ ၎င်းတို့တွင် `subscriptions/listen` သို့မဟုတ် authorization ကို မစစ်ဆေးထားပါ။

## peer အဟောင်းနှင့် စမ်းသပ်မှုကို လုပ်ဆောင်ပါ

ဤ [C# ရွှေ့ပြောင်းမှု ကိုယ်တိုင်စမ်းသပ်မှုသည်](../solution/csharp/README.md) ပြင်ဆင်ပြီးသား
ရှိ Python peer များကို [`solution/python`](../solution/python/README.md) SDK
2.4.1 ဖြင့် မောင်းနှင်သည်။ ၎င်းသည် wire ကို မှတ်တမ်းတင်ပြီး မည်သည့် revision ကို အသုံးပြုခဲ့သည်ကို သက်သေပြသည်။ သင့်
စက်တွင် Python 3.10 သို့မဟုတ် နောက်ပိုင်း version လိုအပ်သည် `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

စစ်ဆေးချက် ခုနစ်ခုကို မျှော်လင့်ပါ `PASS` ထို့နောက်
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ဤလုပ်ဆောင်မှုက အထက်တွင်ဖော်ပြထားသော client အပြုအမူကို အတည်ပြုပြီး၊ ဤ
ကတ်တွင် အခြားနေရာ၌ မဖော်ပြထားသော အသေးစိတ်အချက်များကို ပြသသည်-

- **စမ်းသပ်မှုအတွင်း JSON-RPC error ဖြစ်သည့်အခါတိုင်း အဆင့်လျှော့အသုံးပြုသည်,** အောက်ပါတို့အပါအဝင် `-32601`,
  `-32602`, `-32000`နှင့် ခွင့်ပြုချက်ဆိုင်ရာ error `-32010`တို့ဖြစ်သည်။ stdio မှတစ်ဆင့်
  version မသတ်မှတ်ထားသော client သည် `initialize` ကို ပို့ပြီးနောက် `-32010`ဖြစ်သည်။ Lab ၏
  `ConnectAsync` wrapper သည် ၎င်းကို ရပ်တန့်ပေးသဖြင့် `initialize` wire သို့ မရောက်ပါ။
- **HTTP 401 နှင့် 403 သည် အဆင့်လျှော့ခြင်း မလုပ်ပါ.** ၎င်းတို့ကို
  `HttpRequestException`အဖြစ် ဖော်ပြပြီး၊ `server/discover` သာ ပို့သည်။ ဗလာဖြစ်သော
  HTTP 400 သည် အဆင့်လျှော့အသုံးပြုသည်။
- **စမ်းသပ်မှု timeout ဖြစ်ပါက `notifications/cancelled`,** ကို ပို့ပြီးနောက် `initialize`.
- **သတ်မှတ်ထားသော client သည် စမ်းသပ်မှုကို ဆက်လက်လုပ်ဆောင်ပြီး,** ထို့နောက် `McpException` မတိုင်မီ ပစ်လွှတ်သည်
  `initialize`။ `-32010`ဖြစ်ပြီးနောက်
  message တွင် server သည် “initialize handshake လိုအပ်နေပုံရသည်” ဟု ရေးထားဆဲဖြစ်သောကြောင့် အကြောင်းရင်းအမှန်ကို trace မှ ဖတ်ပါ။
- **ဗလာဖြစ်သော `{}` ရှာဖွေမှုရလဒ်သည် `JsonException`** အဆင့်လျှော့မလုပ်ဘဲ
  ပစ်လွှတ်သည်။
- **Client သည် `structuredContent` ကို အတည်မပြုပါ `outputSchema`.**
  သင်ကိုယ်တိုင် အတည်ပြုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->