# C ဖြင့် November peer ကို ရွှေ့ပြောင်းခြင်း# SDK

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အေးခဲထားသော MCP peer အဟောင်းနှင့် အသစ်တူညီသော
[Python ဖြေရှင်းချက်](../python/README.md) နှင့်အတူ# SDK၊
`ModelContextProtocol` 2.4.1 ကို အသုံးပြုပြီး မည်သည့် revision ကို လုပ်ဆောင်ခဲ့သည်ကို wire မှ သက်သေပြပါ။ ဖတ်ရန်
ကို [သင်ခန်းစာအကျဉ်းချုပ်](../../README.md) နှင့် [C# ကတ်](../../cards/csharp.md)
ကို အရင်ဖတ်ပါ။

C အတွက် self-test သည် Python# အတွက် Python စမ်းသပ်မှုများက ဖြေဆိုသော
မေးခွန်းများကိုပင် ဖြေဆိုသည်။

- client သည် handshake `initialize` မပါဘဲ 2026-07-28 သို့ ရောက်ရှိနိုင်သလား။
- ခွင့်ပြုထားမှသာ 2025-11-25 သို့ ပြန်လည်ကျဆင်းသလား။
- တိတ်တဆိတ် အဆင့်လျှော့ချခြင်းကို ရှင်းလင်းစွာ အမှားပြသသလား။
- "unsupported" နှင့် "failed" ကို သီးခြားခွဲထားသလား။

## လိုအပ်ချက်များ

- **.NET SDK 10.0.404.** ပရောဂျက်သည် `net10.0`.
- **Python 3.10 နှင့်အထက်** ကို သင့် `PATH` တွင် ပစ်မှတ်ထားပြီး `python`. CI တွင် 3.13.17 ကို အသုံးပြုသည်။
  peer များသည် Python စံစာကြည့်တိုက်ကိုသာ အသုံးပြုသောကြောင့် ထည့်သွင်းစရာမရှိပါ
  အခြား interpreter ကို အသုံးပြုရန် `PYTHON` ပတ်ဝန်းကျင် variable ကို သတ်မှတ်ပါ၊
  ဥပမာ `$env:PYTHON = "py"`.

တစ်ခုတည်းသော NuGet package မှာ `ModelContextProtocol` 2.4.1 ဖြစ်သည်။ ထည့်သွင်းပြီးနောက် `dotnet restore`,
self-test အတွက် ကွန်ရက်မလိုအပ်ပါ။ peer တစ်ခုစီသည် သင့်စက်တွင် အလုပ်လုပ်ပြီး HTTP
peer သည် `127.0.0.1`.

## ဤဖိုင်တွဲတွင် ဘာတွေပါသလဲ

| ဖိုင် | တာဝန် |
| --- | --- |
| `MigrationLab.csproj` | Console app။ သတိပေးချက်များကို အမှားများအဖြစ် သတ်မှတ်ထားသည်။ |
| `Program.cs` | ဝင်ပေါက်နေရာ။ self-test ကို လုပ်ဆောင်သည်။ `--trace-dir <folder>` အခြေအနေတစ်ခုစီအတွက် JSON Lines trace တစ်ခုစီကိုလည်း ရေးသားသည်။ |
| `SelfTest.cs` | စစ်ဆေးချက် ခုနစ်ခု။ တစ်ခုစီအတွက် `PASS` သို့မဟုတ် `FAIL` ကို ပြသပြီး စစ်ဆေးချက်တစ်ခုခု မအောင်မြင်လျှင် exit code 1 ဖြင့် ထွက်သည်။ |
| `LabPolicy.cs` | SDK အပေါ်တွင် သတ်မှတ်ထားသော lab ၏ စည်းမျဉ်းများမှာ `ProveRevision`၊ `RequireModern` trace guard၊ `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`နှင့် အသေးစား `outputSchema` checker တို့ဖြစ်သည်။ |
| `Wire.cs` | မှတ်တမ်းတင်စနစ်များနှင့် peer စတင်ပေးသည့် launcher များ။ |

peer များကို ကူးယူထားခြင်းမရှိပါ။ self-test သည် အေးခဲထားသော peer များကို
[`../python`](../python/README.md) တွင် စတင်ပေးပြီး `python`ဖြင့်၊ ဘာသာစကားတိုင်းက
တူညီသော byte များကို အသုံးပြုစေသည်။

| Peer | အသုံးပြုပုံ |
| --- | --- |
| `auth_error_peer.py` | ခေတ်သစ် peer ဖြစ်ပြီး တင်းကျပ်သော 2026-07-28 server ဖြစ်သည်။ ၎င်းနှင့်အတူ `WEATHER_TOKEN=let-me-in`, `get_forecast` အလုပ်လုပ်သည်။ မပါလျှင် ခေါ်ဆိုမှုသည် `-32010`. `--guard-discover` probe ကိုလည်း ငြင်းပယ်သည့်အတွက် အမှားဖြစ်သည်။ |
| `legacy_peer.py` | အေးခဲထားသော 2025-11-25 server။ `--discover-error` တုံ့ပြန်ပုံကို ရွေးချယ်ပေးသည် `server/discover`. |
| `broken_peer.py` | ဘယ်တော့မှ မတုံ့ပြန်သော peer ပျက်နေခြင်း (`--mode silent`) သို့မဟုတ် JSON မဟုတ်သောအရာကို ရေးသားခြင်း (`--mode garbage`). |
| `http_peer.py` | အေးခဲထားသော 2025-11-25 Streamable HTTP server ဖြစ်ပြီး `server/discover` 400၊ 401 သို့မဟုတ် 403 ဖြင့် တုံ့ပြန်သည်။ |

## လုပ်ဆောင်ရန်

repository ၏ root မှ

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

မျှော်မှန်းထားသော output။ ပထမစာကြောင်းတွင် သင့်စက်ရှိ လမ်းကြောင်းအပြည့်အစုံကို ပြသပြီး
အချိန်များမှာ ကွဲပြားနိုင်သည်။

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

လုပ်ဆောင်ချိန်မှာ ၁၀ စက္ကန့်ခန့်ဖြစ်ပြီး အများစုမှာ Python process များ စတင်ခြင်းကြောင့်ဖြစ်သည်။ စောင့်ဆိုင်းမှုတိုင်း
အချိန်ကန့်သတ်ထားသည်။ တိတ်ဆိတ်နေသော peer များအတွက် probe timeout 0.5 စက္ကန့်၊ peer ပျက်နေပါက 6 စက္ကန့်အတွင်း
အမှားဖြစ်ပြီး အခြေအနေတစ်ခုစီအတွက် နောက်ဆုံးသတ်မှတ်ချိန်မှာ 30 စက္ကန့်ဖြစ်သည်။

wire trace များကို သိမ်းဆည်းရန် ဖိုင်တွဲတစ်ခု ပေးပါ။

```powershell
dotnet run --no-build -- --trace-dir traces
```

ဖိုင်တစ်ခုစီတွင် မက်ဆေ့ချ်တစ်ခုလျှင် JSON object တစ်ခုပါဝင်ပြီး `seq`, `dir`
(`client->server` သို့မဟုတ် `server->client`)၊ HTTP အခြေအနေများအတွက် HTTP status၊
နှင့် JSON-RPC `message`တို့ပါဝင်သည်။ C# trace များကို commit မလုပ်ထားပါ၊ အကြောင်းမှာ လုပ်ဆောင်မှုတိုင်းက
တူညီသောအချက်များကို စစ်ဆေးသောကြောင့်ဖြစ်သည်။ ပြီးသွားလျှင် ဖိုင်တွဲကို ဖျက်ပါ။

## wire ကို မှတ်တမ်းတင်ပုံ

SDK သည် wire ကို သင့်အတွက် log မလုပ်ပေးသောကြောင့် lab သည် client အောက်ခြေတွင် မှတ်တမ်းတင်သည်။

- **stdio.** `RecordingClientTransport` ကို wrap လုပ်သည် `StdioClientTransport`။ ၎င်းသည်
  client ပေးပို့သည့် `JsonRpcMessage` တိုင်းနှင့် SDK က
  ပြန်ဖတ်သည့် မက်ဆေ့ချ်တိုင်းကို မှတ်တမ်းတင်သည်။
- **HTTP.** `RecordingHandler`ကို wrap လုပ်ပြီး `DelegatingHandler` ကို `HttpClient` တွင် အသုံးပြုသည့်အရာဖြစ်ကာ request body တစ်ခုစီနှင့် response
  `HttpClientTransport` status နှင့် body ကို မှတ်တမ်းတင်သည်။
  ထို့နောက် မက်ဆေ့ချ်များကိုသာ အခြေခံ၍ ခေတ်ကာလကို ဆုံးဖြတ်သည်။ အောင်မြင်သော

`ProveRevision` သည် legacy ဖြစ်ကြောင်း သက်သေပြသည်။ အောင်မြင်သော
`initialize` ပြီးနောက် `server/discover`သာ
ပါသော request များ ပေးပို့ခြင်းက `io.modelcontextprotocol/protocolVersion` တွင် `_meta`,
ပါဝင်လျှင် modern ဖြစ်ကြောင်း သက်သေပြသည်။ အခြားအရာအားလုံးမှာ သက်သေမပြနိုင်ပါ။

ခေတ်သစ် trace ကို အတိုချုံးပြထားသည်။ `initialize` မပို့ဘဲ request တစ်ခုစီတွင်
version ပါဝင်သည်။

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

နှင့် စမ်းသပ်သော fallback trace `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## စစ်ဆေးချက်တစ်ခုစီက သက်သေပြသည့်အရာ

ရှိ စည်းမျဉ်းများ **အမည်းစာလုံးများဖြင့်** သတ်မှတ်ထားသည်မှာ specification မှ ကိုးကားချက်များဖြစ်သည်။ *လက်တွေ့လုပ်ထုံးလုပ်နည်း* ဟု မှတ်သားထားသော အတန်းများသည် ဤ
lab ၏ အင်ဂျင်နီယာပိုင်း ရွေးချယ်မှုများဖြစ်ပြီး spec လိုအပ်ချက်များ မဟုတ်ပါ။

| စစ်ဆေးချက် | သက်သေပြသည့်အရာ | စည်းမျဉ်း |
| --- | --- | --- |
| 1. ခေတ်သစ် peer၊ `initialize` | မပါဘဲ `ProtocolVersion` ကျန်ရှိသောအခါ `null`client သည် 2026-07-28 ကို `auth_error_peer.py`ဖြင့် negotiate လုပ်သည်။ wire သည် အတိအကျ `server/discover`, `tools/list`, `tools/call`ဖြစ်သည်။ request တိုင်းတွင် version ပါဝင်ပြီး `_meta`. `structuredContent` သည် `outputSchema`နှင့် ကိုက်ညီကာ `RequireModern` အောင်မြင်သည်။ | ခေတ်ကာလနှစ်မျိုးလုံးကို ပံ့ပိုးသော client သည် **လုပ်သင့်သည်မှာ** ဖြင့် probe လုပ်ပြီး `server/discover` အခြား request များမတိုင်မီ ဖြစ်ရမည် ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer အဟောင်းသို့ fallback လုပ်သည် | `-32601`, `-32602`နှင့် `-32000` probe တွင် နှစ်ခုလုံးကြောင့် `initialize`. `NegotiatedProtocolVersion` သည် `2025-11-25`, `get_forecast` ဆက်လက်အလုပ်လုပ်ပြီး၊ `ProveRevision` legacy ဖြစ်ကြောင်း ပြသကာ `RequireModern` ကို ပစ်သည် `SilentDowngradeException`ဗလာဖြစ်နေသော `{}` ရှာဖွေမှုရလဒ်သည် `JsonException` ကို ပစ်ပြီး `initialize`. | မပို့ပါ။ fallback သည် **မဖြစ်ရ** အမှားကုဒ်တစ်ခုတည်းအပေါ် မူတည်ခြင်း ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. သတ်မှတ်ထားသော client သည် အဆင့်လျှော့ချမှုကို ငြင်းပယ်သည် | နှင့်အတူ `ProtocolVersion = "2026-07-28"`ရှိလျှင် client သည် `McpException` ("does not support the requested protocol version '2026-07-28'") ကို probe ပြီးနောက်၊ `initialize`မတိုင်မီ ပစ်သည်။ wire တွင် `server/discover`သာပါဝင်ပြီး သက်သေမပြနိုင်ပါ။ | ခေတ်သစ်တစ်မျိုးတည်းကိုသာ သုံးသော client သည် **လုပ်သင့်သည်မှာ** အရင် probe လုပ်ရန်ဖြစ်ပြီး ထို့ကြောင့် သတ်မှတ်ချက်အတိုင်း အမှားဖြစ်ကာ "အသုံးပြုသူအတွက် လုပ်ဆောင်နိုင်သော အမှားအချက်အလက်ကို ဖော်ပြပေးသည်" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. တိတ်ဆိတ်သော peer နှင့် ပျက်နေသော peer များကို အချိန်ကန့်သတ်ထားသည် | probe ကို လျစ်လျူရှုသော peer သည် `notifications/cancelled` 0.5 စက္ကန့် `DiscoverProbeTimeout`နောက်တွင် ရရှိပြီး `initialize`ထို့နောက် 2025-11-25 ဖြင့် အဆုံးသတ်သည်။ သတ်မှတ်ထားပါက ထို peer သည် `McpException`ဖြင့် အမှားဖြစ်သည်။ တိတ်ဆိတ်နေသည်ဖြစ်စေ၊ အမှိုက်ဒေတာ ရေးသားသည်ဖြစ်စေ peer ပျက်နေပါက `TimeoutException` ဖြင့် 6 စက္ကန့်အတွင်း အမှားဖြစ်ပြီး ၎င်း၏ trace သည် သက်သေမပြနိုင်သောအခြေအနေတွင် ကျန်ရှိသည်။ | Legacy server များသည် "implementation-defined errors (များသောအားဖြင့် `-32601` သို့မဟုတ် `-32602`) လုံးဝမတုံ့ပြန်ခြင်း" ဖြင့် တုံ့ပြန်သည် ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))။ 6 စက္ကန့်ကန့်သတ်ချက်သည် *လက်တွေ့လုပ်ထုံးလုပ်နည်းဖြစ်သည်*. |
| 5. ခွင့်ပြုချက်သည် ခေတ်ကာလကို ဘယ်တော့မှ မရွေးချယ်ပေးပါ | HTTP ပေါ်တွင် probe ၌ 401 နှင့် 403 ရရှိလျှင် `HttpRequestException`ကို ပစ်ပြီး `server/discover` သာ ပေးပို့သည်။ 400 ဗလာဖြစ်လျှင် 2025-11-25 သို့ fallback လုပ်ပြီး၊ သတ်မှတ်ထားသော client က ငြင်းပယ်သည်။ stdio ပေါ်တွင် SDK သည် `-32010` probe ကို တုံ့ပြန်ရာတွင် `initialize`. `LabPolicy.ConnectAsync` ကို ပို့ကာ wire သို့ မရောက်မီ `initialize` ကို ပိတ်ဆို့ပြီး `-32601` peer အဟောင်းသို့ fallback လုပ်ခွင့်ပေးနေဆဲဖြစ်သည်။ | ခေတ်ကာလနှစ်မျိုးလုံးကို ပံ့ပိုးသော client သည် **လုပ်နိုင်သည်မှာ** ခေတ်သစ် request ကို အရင်စမ်းပြီး `400 Bad Request` ဖြစ်ပါက **လုပ်သင့်သည်မှာ** body ကို စစ်ဆေးရန်ဖြစ်သည် ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))။ 401 နှင့် 403 သည် [ခွင့်ပြုချက်စစ်ဆေးမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)မှလာပြီး versioning ကြောင့် မဟုတ်ပါ။ fallback မလုပ်ရန် ငြင်းဆိုခြင်းသည် `-32010` သည် *လက်တွေ့လုပ်ထုံးလုပ်နည်းဖြစ်ပြီး*: spec ၏ စာသားအတိုင်း လိုက်နာခြင်းမှ lab က ရည်ရွယ်ချက်ရှိရှိ သွေဖည်ထားခြင်းဖြစ်သည်။ |
| 6. Unsupported သည် failed မဟုတ်ပါ | peer အဟောင်းနှင့် စမ်းသပ်ရာတွင် `resources` သည် unsupported ဖြစ်သည်၊ အကြောင်းမှာ `ServerCapabilities.Resources` သည် `null`ဖြစ်ပြီး `resources/list` မည်သည့်အရာမျှ မပို့သောကြောင့်ဖြစ်သည်။ `get_alerts` သည် unsupported ဖြစ်သည်၊ အကြောင်းမှာ `tools/list` တွင် ၎င်းမပါဝင်သည့်အပြင် `tools/call` မည်သည့်အရာမျှ မပို့သောကြောင့်ဖြစ်သည်။ `get_forecast` token မပါဘဲ ခေါ်ဆိုမှုတစ်ခု ပြုလုပ်လျှင် `-32010`ဖြင့် အမှားဖြစ်ပြီး client သည် `initialize`. | *တွင် သက်ဆိုင်ရာအဖြေ မရှိပါ.* Unsupported ဆိုသည်မှာ အခြားနည်းလမ်းကို ရွေးချယ်ရန်ဖြစ်သည်။ Failed ဆိုသည်မှာ စုံစမ်းစစ်ဆေးရန်ဖြစ်သည်။ |
| 7. Output schema အနုတ်လက္ခဏာ စမ်းသပ်မှု | နှင့်အတူ `--bad-output`peer နှစ်ခုလုံးက `"temperature_c": "warm"` ပြန်ပေးပြီး `conditions`. `CallToolAsync` သည် ခေတ်ကာလနှစ်မျိုးလုံးတွင် အမှားမရှိဘဲ ထိုရလဒ်ကို ပြန်ပေးသည်။ `TryToolAsync` သည် ၎င်းကို `outputSchema` နှင့်တိုက်စစ်ပြီး `failed`. | Server များသည် **မဖြစ်မနေ** output schema နှင့် ကိုက်ညီသော structured result များကို ပြန်ပေးရပြီး client များ **လုပ်သင့်သည်မှာ** ၎င်းတို့ကို အတည်ပြုစစ်ဆေးရန်ဖြစ်သည် ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

စစ်ဆေးချက်တစ်ခုစီသည် သင့်လျော်သောအကြောင်းရင်းကြောင့် အောင်မြင်မှုမရှိပါ။
`RefusePermissionDowngrade` ရှိ ခွင့်ပြုချက်စစ်ဆေးမှုနှင့် schema စစ်ဆေးမှုကို ပိတ်ထားသောအခါ စစ်ဆေးချက် 5 နှင့် 7
မအောင်မြင်ဘဲ လုပ်ဆောင်မှုသည် exit code 1 ဖြင့် ထွက်ခဲ့သည်။

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ၏ လုပ်ဆောင်ပုံ

ဤအပြုအမူများသည် အထက်ပါ လုပ်ဆောင်မှုများနှင့်
[`McpClientImpl.cs` v2.4.1 ရှိ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
တို့မှ ရရှိလာသည်။ self-test သည် တစ်ခုစီကို အတည်ပြုစစ်ဆေးသောကြောင့် ၎င်းတို့ကို ပြောင်းလဲစေသော SDK အပြောင်းအလဲသည်
လုပ်ဆောင်မှုကို မအောင်မြင်စေသည်။

- **probe တွင် JSON-RPC အမှားတစ်ခုခု ဖြစ်ပါက fallback လုပ်သည်,** မှလွဲ၍ `-32020`, `-32021`,
  နှင့် `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  တွင် ထိုအရာလည်း ပါဝင်သည် `-32010`။ SDK သည် ခွင့်ပြုချက်အမှားကို သီးခြားမဆက်ဆံသောကြောင့်
  ကို lab က wrap လုပ်ထားသည် `ConnectAsync`.
- **HTTP 400 နှင့် 404 တို့သည် fallback လုပ်သည်။ အခြား status များ မလုပ်ပါ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 သို့မဟုတ် 403 သည် `HttpRequestException`အဖြစ် ပြသသောကြောင့် HTTP ပေါ်တွင် SDK သည်
  ခွင့်ပြုချက်အမှားကို ခေတ်ကာလပြောင်းရန် အကြောင်းပြချက်အဖြစ် အသုံးပြုရန် ငြင်းဆိုထားပြီးဖြစ်သည်။
- **Probe timeout ဖြစ်ပါက fallback လုပ်သည်**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  client သည်လည်း `notifications/cancelled` ကို probe အတွက် ပေးပို့သည်။
- **သတ်မှတ်ထားသော client သည် probe လုပ်နေဆဲဖြစ်ပြီး,** ထို့နောက် `McpException` မတိုင်မီ အမှားပစ်သည်
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  probe ကို ငြင်းပယ်ခဲ့သော်လည်း မက်ဆေ့ချ်တွင် server သည် "initialize handshake ကို လိုအပ်နေပုံရသည်" ဟု ဆိုထားသည်
  ဖြင့် ငြင်းပယ်ခံရသည့်အခါတွင်ပင် `-32010`ကို ရှာရန် trace ကို ဖတ်ပါ
  အကြောင်းရင်းအမှန်။
- **ရှာဖွေမှုရလဒ် ဗလာဖြစ်ခြင်းသည် fallback အချက်ပြမှုမဟုတ်ပါ.** `{}` အမှားပစ်သည်
  `JsonException` လိုအပ်သော `DiscoverResult` အဖွဲ့ဝင်များ မရှိသောကြောင့်ဖြစ်သည်။
  သင်ခန်းစာ၏ stdio ဇယားတွင် "ရလဒ်သည် `DiscoverResult`မဟုတ်သော" အရာကို
  legacy ဟု သတ်မှတ်ထားပြီး Python lab သည် fallback လုပ်သည်။ C# client ကမူ အမှားကို ရှင်းလင်းစွာ ပြသသည်။
- **client က အတည်ပြုစစ်ဆေးခြင်း မလုပ်ဘူး `structuredContent`.** `CallToolAsync`
  ကို ချိုးဖောက်သော အကြောင်းအရာကို ပြန်ပေးသည် `outputSchema` အမှားမပြဘဲ။ ၎င်းကို အတည်ပြုစစ်ဆေးပါ
  ကိုယ်တိုင်၊ ... ကဲ့သို့ `TryToolAsync` လုပ်ဆောင်သည်။
- **stdio reader သည် JSON မဟုတ်သော လိုင်းများကို ပယ်ချသည်**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  မမှန်ကန်သောဒေတာများကို ရေးပို့သည့် peer သည် ဘာမှမပို့ဘဲနေသည့် peer နှင့် တူညီသကဲ့သို့ မြင်ရပြီး recorder သည်
  parser ၏ အထက်အလွှာတွင် ရှိနေသောကြောင့် ထိုလိုင်းများကို မမြင်နိုင်ပါ။

`SchemaCheck` တွင် `LabPolicy.cs` lab ၏ schema များတွင် သုံးသော keyword များကိုသာ လွှမ်းခြုံထားသည်-
`type`, `enum`, `required`, `properties`, `items`၊ နှင့် `false` schema ဖြစ်သည်။
လုပ်ငန်းသုံးပတ်ဝန်းကျင်တွင် JSON Schema 2020-12 validator အပြည့်အစုံကို အသုံးပြုပါ။

## အတည်မပြုရသေး

ဤအခြေအနေများကို စမ်းသပ်ထားခြင်းမရှိသဖြင့် ဤ README သည် ၎င်းတို့နှင့်ပတ်သက်၍ အောက်ပါအချက်ထက်ပို၍ အာမခံပြောဆိုခြင်း မရှိပါ
SDK source တွင် ဖော်ပြထားသည့်အရာ-

- **`-32022` နှစ်ဖက်လုံးတွင် တူညီသော version ရှိသည့်အခါ သို့မဟုတ် တူညီသော version မရှိသည့်အခါ.** ကြိုတင်သတ်မှတ်ထားသော
  peer များသည် ခေတ်မီ version တစ်မျိုးတည်းကိုသာ ပံ့ပိုးသဖြင့် SDK ၏
  ပြန်လည်ကြိုးစားသည့် လမ်းကြောင်းကို ဖြစ်ပေါ်စေ၍ မရပါ
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` နှင့် `-32021` probe တွင်.** ကြိုတင်သတ်မှတ်ထားသော peer များက ၎င်းတို့ကို မပို့ပါ။ source က
  နှစ်ခုစလုံးကို fallback မပါဘဲ ပြန်လည်ပစ်ချသည်
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404၊ 405၊ 5xx၊ redirect များနှင့် HTTP timeout များ.** `http_peer.py` သာ
  400၊ 401 နှင့် 403 ကိုသာ ပြန်ဖြေသည်။
- **Linux နှင့် macOS.** self-test သည် Windows တွင်သာ အောင်မြင်ခဲ့သည်။ CI သည် ၎င်းကို
  `ubuntu-24.04`တွင် လုပ်ဆောင်သည်။ ဤပရောဂျက်အတွက် ထိုအခြေအနေကို မတွေ့ရှိရသေးပါ။
- **စတင်ဖွင့်ချိန်များ.** တုံ့ပြန်ပေးသော peer များကို ၁၀ စက္ကန့်ကြာ
  `DiscoverProbeTimeout`အချိန်သတ်မှတ်ပေးထားပြီး၊ ... က [C# ကတ်](../../cards/csharp.md) ညွှန်ပြထားသည်။
  ဝန်များနေသော build agent ပေါ်တွင် self-test ကို တိုင်းတာစမ်းသပ်ထားခြင်း မရှိသေးပါ။
- **OAuth နှင့် `subscriptions/listen`.** lab တွင် ၎င်းတို့နှစ်ခုစလုံးကို မစမ်းသပ်ထားပါ။

သို့ ပြန်သွားရန် [သင်ခန်းစာအကျဉ်းချုပ်](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->