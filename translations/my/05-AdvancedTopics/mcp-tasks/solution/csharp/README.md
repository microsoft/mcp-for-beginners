# C တွင် Tasks# (.NET)

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤမူကွဲတွင် တရားဝင်
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
package ကို အသုံးပြု၍ extension ကို ကိုယ်တိုင်ရေးသားခြင်း မပြုပါ။
[သင်ခန်းစာအကျဉ်းချုပ်](../../README.md) ကို အရင်ဖတ်ပါ။ [Python ဖြေရှင်းချက်](../python/README.md)
သည် လက်တွေ့ခန်းအပြည့်အစုံဖြစ်သည်။ ဤဥပမာမှာ ပိုမိုသေးငယ်သည်။ ၎င်းတွင် opt-in၊ task
handle၊ polling၊ cancellation နှင့် task တစ်ခုစီကို ၎င်းကို
ဖန်တီးခဲ့သော caller နှင့် ချိတ်ဆက်နည်းတို့ကို ပြသထားသည်။

## လိုအပ်ချက်များ

| ကိရိယာ သို့မဟုတ် package | ဗားရှင်း |
| --- | --- |
| .NET SDK | 10.0.404 (ပစ်မှတ် `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks သည် extension ဖြစ်သောကြောင့် သီးခြား package အဖြစ် ထုတ်ပေးထားသည်။ core
`ModelContextProtocol` package တွင် ၎င်း မပါဝင်ပါ။

## ဖိုင်များ

| ဖိုင် | လုပ်ဆောင်ချက် |
| --- | --- |
| `TasksReport.csproj` | ပရောဂျက်နှင့် ၎င်း၏ package ဗားရှင်းသတ်မှတ်ချက်များ။ |
| `ReportTools.cs` | နှေးကွေးသော `generate_report` ကိရိယာ။ ၎င်းသည် tasks အကြောင်း မသိပါ။ |
| `OwnedTaskStore.cs` | တစ်ခု `IMcpTaskStore` task တစ်ခုစီကို ၎င်းကို ဖန်တီးခဲ့သော caller နှင့် ချိတ်ဆက်ပေးသည့် wrapper။ |
| `Program.cs` | stdio server။ `AddReportServer` ကိရိယာကို မှတ်ပုံတင်ပြီး ခေါ်ဆိုသည် `WithTasks(store)`. |
| `SelfTest.cs` | တကယ့် SDK ကို အသုံးပြု၍ လုပ်ဆောင်သည့် လက်ခံမှုစစ်ဆေးချက် ငါးခု၊ `--self-test`. |

## ကိုယ်တိုင်စမ်းသပ်မှုကို လုပ်ဆောင်ပါ

ဤလမ်းညွှန်ထဲတွင်-

```powershell
dotnet run -- --self-test
```

ထွက်ကုဒ်သည် `0` စစ်ဆေးချက်အားလုံး အောင်မြင်မှသာ ဖြစ်သည်။ ဤရလဒ်ကို မျှော်လင့်ပါ။ Task ID များ
လုပ်ဆောင်မှုတစ်ကြိမ်စီတွင် ကွဲပြားသည်။

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ပထမ စစ်ဆေးချက်လေးခုသည် Alice နှင့် Bob ဟူသော caller နှစ်ဦးကို memory အတွင်းရှိ
stream များမှတစ်ဆင့် ချိတ်ဆက်သည်။ caller တစ်ဦးစီသည် ကိုယ်ပိုင် server instance ကို ရရှိသော်လည်း ၎င်းတို့နှစ်ဦးသည်
deployment တစ်ခုကို အသုံးပြုသည့် အကောင့်ဝင်ထားသော အသုံးပြုသူနှစ်ဦးကဲ့သို့ task
store တစ်ခုတည်းကို မျှဝေသုံးစွဲသည်။ နောက်ဆုံးစစ်ဆေးချက်တွင် ဤပရိုဂရမ်ကို child process တစ်ခုအတွင်းရှိ stdio server အဖြစ် စတင်သည်။

client တိုင်းသည် `McpClientOptions.ProtocolVersion` သို့ `2026-07-28`ကို pin လုပ်ထားသောကြောင့်၊
အဟောင်း revision တစ်ခုတည်းကိုသာ ပြောဆိုနိုင်သော server ဖြင့် လုပ်ဆောင်ပါက စမ်းသပ်မှု မအောင်မြင်ပါ။ ၎င်းသည်
အဟောင်းဗားရှင်းသို့ ပြန်လည်ကျဆင်းမသွားပါ။

## server ကို လုပ်ဆောင်ပါ

မပါဘဲ `--self-test`ပရိုဂရမ်သည် stdio MCP server ဖြစ်သည်။ MCP host တစ်ခုကို
၎င်းထံ ညွှန်ပြပါ-

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

stdout တွင် JSON-RPC မက်ဆေ့ချ်များ ပါဝင်သောကြောင့် log များကို stderr သို့ ပို့သည်။

## အလုပ်လုပ်ပုံ

server သည် တစ်ကြိမ်သာ opt-in လုပ်သည်-

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ကို ကြေညာပြီး `io.modelcontextprotocol/tasks` extension ကို နှင့်
ကို ဝန်ဆောင်မှုပေးသည် `tasks/get`, `tasks/update`၊ နှင့် `tasks/cancel`။ မူလသတ်မှတ်ချက်အရ ကိရိယာတိုင်း
သည် task အဖြစ် လုပ်ဆောင်နိုင်သည်။ request က opt-in လုပ်သည့်အခါမှသာ ခေါ်ဆိုမှုတစ်ခုသည် task ဖြစ်လာသည်-

- `CallToolAsync` opt-in မလုပ်သောကြောင့် ရလဒ်သည်
  `resultType: "complete"`.
- `CallToolAsTaskAsync` request ထဲသို့ extension ကို ထည့်ပေးသည်။ server က
  တစ်ခု `CreateTaskResult` ပါဝင်သော `resultType: "task"`၊ task ID တစ်ခုနှင့် polling
  ကြားကာလတစ်ခုကို ပြန်ပေးပြီးနောက် ကိရိယာကို နောက်ခံတွင် လုပ်ဆောင်သည်။
- `GetTaskAsync(taskId)` ပြန်ပေးသည် `working` task သည်
  `completed`, `failed`အခြေအနေသို့ ရောက်သည်အထိ၊ သို့မဟုတ် `cancelled`ဖြစ်သည်အထိ။ ခေါ်ဆိုမှုများကြားတွင် `PollIntervalMs` စောင့်ပါ။
- `CancelTaskAsync(taskId)` task ကို ရပ်စေလိုကြောင်းသာ ဖော်ပြသည်။
  နောက်ဆုံးအခြေအနေကို ကြည့်ရန် polling ဆက်လုပ်ပါ။ ပြီးဆုံးပြီးသား task သည် ၎င်း၏
  အခြေအနေကို ဆက်လက်ထိန်းသိမ်းထားသည်။

## Tasks များကို caller နှင့် ချိတ်ဆက်ပါ

`InMemoryMcpTaskStore` သည် task တစ်ခုကို မည်သူဖန်တီးခဲ့သည်ကို မှတ်တမ်းမတင်ပါ။ ၎င်းတစ်ခုတည်းဖြင့်
task ID ကို သိရှိသွားသော client မည်သူမဆို ထို task ကို ဖတ်ရှုနိုင်သလို ပယ်ဖျက်နိုင်သည်။ `OwnedTaskStore`
caller တစ်ဦးစီအတွက် မျှဝေထားသော store ကို တစ်ကြိမ်စီ wrapper ဖြင့် ဖုံးအုပ်ထားသည်-

- `CreateTaskAsync` caller ကို ပိုင်ရှင်အဖြစ် မှတ်တမ်းတင်သည်။
- `GetTaskAsync` ပြန်ပေးသည် `null` အခြား caller တစ်ဦး၏ task အတွက်။ ထို့နောက် SDK သည်
  ကို ပြန်ပေးသည် `-32602 Unknown task`၊ ID မရှိသည့်အခါနှင့် တူညီသော error ဖြစ်သောကြောင့်
  အခြား caller များ၏ task ID များကို စုံစမ်းရှာဖွေနိုင်မည် မဟုတ်ပါ။
- `SetCancelledAsync` နှင့် `ResolveInputRequestsAsync` တူညီသော error ကို ပစ်လွှတ်သည်
  အခြား caller တစ်ဦး၏ task အတွက်။

ပယ်ဖျက်မှုကို ငြင်းပယ်သည့်အခါ **ပစ်လွှတ်ရမည်**. SDK 2.4.1 တွင်၊ `tasks/cancel` handler သည်
ကို လျစ်လျူရှုသည် `bool` က `SetCancelledAsync` ပြန်ပေးသည့်အရာ။ ထို့နောက် ၎င်းသည်
ထိုအလုပ်သည် တူညီသော server instance ပေါ်တွင် ရှိပါက လုပ်ဆောင်နေသော အလုပ်ကို ပယ်ဖျက်ပြီး အမြဲတမ်း
အတည်ပြုတုံ့ပြန်သည်။ `different caller denied` စစ်ဆေးချက်သည် store က
caller ကို လျစ်လျူရှုခြင်း သို့မဟုတ် ပစ်လွှတ်မည့်အစား `false` ကို ပြန်ပေးခြင်းရှိပါက မအောင်မြင်ပါ။

## ကန့်သတ်ချက်များ

- **Memory အတွင်းရှိ store.** ပြန်လည်စတင်သည့်အခါ Tasks များ မကျန်ရစ်ပါ။
  [Python ဖြေရှင်းချက်](../python/README.md) သည် တည်မြဲသော SQLite store တစ်ခုကို ပြသထားပြီး၊ ၎င်းသည်
  လုပ်ငန်းစဉ်အသစ်တစ်ခုမှ task ကို ပြန်လည်စတင်နိုင်သည်။
- **caller ၏ အထောက်အထားသည် သတ်မှတ်ထားသော string တစ်ခုဖြစ်သည်.** stdio တွင် ဒေသခံအသုံးပြုသူတစ်ဦးသာ ရှိသောကြောင့်
  server သည် `local:stdio`ကို အသုံးပြုသည်။ HTTP တွင် caller ကို
  အထောက်အထားစစ်ဆေးပြီးသော principal မှ ရယူပါ။ ဤ HTTP ချိတ်ဆက်မှုကို **အတည်မပြုရသေးပါ**: ဤနမူနာသည်
  ၎င်းကို အကောင်အထည်ဖော်ခြင်းလည်း မရှိ၊ စမ်းသပ်ခြင်းလည်း မရှိပါ။
- **package နှစ်ခုလုံးကို အတူတကွ အဆင့်မြှင့်ပါ.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 သည် အတိအကျ `ModelContextProtocol` 2.4.1 (`[2.4.1]`)ကို လိုအပ်သောကြောင့် pin လုပ်ပါ
  နှစ်ခုလုံးကို ဗားရှင်းတူညီအောင်ထားပါ။ အဆင့်မြှင့်မီ
  [ထုတ်ဝေမှုမှတ်တမ်းများ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ကို ဖတ်ပါ။
- **Client များကို အရင်အဆင့်မြှင့်ပါ.** 2.4.1 မှစ၍ Tasks ရလဒ်များတွင် အမြဲပါဝင်သည်
  `ttlMs`၊ အကန့်အသတ်မရှိ သက်တမ်းကို `"ttlMs": null`အဖြစ် ပို့သည်။ Tasks client များ
  2.4.0 တွင် ထိုအရာကို ဖတ်မရပါ။ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ဤ server သည် `DefaultTimeToLive` ကို ၁၅ မိနစ်ဟု သတ်မှတ်ထားသောကြောင့် ဂဏန်းတစ်ခုကို ပို့သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->