# Tasks တိုးချဲ့မှု- promise မဟုတ်ဘဲ task တစ်ခုကို ပြန်ပေးခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အချို့ tool ခေါ်ဆိုမှုများသည် client က စောင့်သင့်သည့်အချိန်ထက် ပိုကြာတတ်သည်။ Tasks
တိုးချဲ့မှုဖြင့် server သည် `tools/call` အစား task handle တစ်ခုကို
တုံ့ပြန်နိုင်သည်။ သင့် client သည် ထို handle ကို သိမ်းဆည်းပြီး ချိတ်ဆက်မှုဖြုတ်ကာ နောက်မှ ထပ်မေးနိုင်သည်။
ပြန်လည်စတင်ပြီးနောက်တွင်လည်း ထပ်မေးနိုင်သည်။

task တစ်ခုကို အင်္ကျီအပ်နှံရာမှ ရသည့်လက်မှတ်တစ်စောင်လို သဘောထားပါ။ သင့်အင်္ကျီကို အပ်ပြီး ကောင်တာမှာ စောင့်နေမည့်အစား
လက်မှတ်တစ်စောင်ရသည်။ ထွက်သွားနိုင်ပြီး နောက်မှ လက်မှတ်တစ်ခုတည်းဖြင့် ပြန်လာကာ
သင့်အင်္ကျီအဆင်သင့်ဖြစ်ပြီလားဟု မေးနိုင်သည်။ သို့သော် လက်မှတ်က
အင်္ကျီသည် သင့်ဟာဖြစ်ကြောင်း မသက်သေပြသဖြင့် ဝန်ထမ်းက သင်မည်သူဖြစ်ကြောင်း စစ်ဆေးနေဆဲဖြစ်သည်။

> [!IMPORTANT]
> Tasks သည် တရားဝင် MCP **တိုးချဲ့မှုတစ်ခုဖြစ်ပြီး**, အဓိက protocol ၏ အစိတ်အပိုင်းမဟုတ်ပါ။
> [တိုးချဲ့မှုများ၏ ခြုံငုံသုံးသပ်ချက်](https://modelcontextprotocol.io/extensions/overview)
> ၎င်းကို **Beta**, အဆင့်မှ Core သို့ ဦးတည်နေသည်ဟု ဖော်ပြထားသည်။ (2026-12-04 တွင် စစ်ဆေးခဲ့သည်။ ထိုစာမျက်နှာတွင်
> အဆင့်ပြောင်းမည့်ရက်ကို)မဖော်ပြထားပါ။ Client နှင့် server များသည်
> ညှိနှိုင်းပြီးမှသာ ၎င်းကို အသုံးပြုကြသည်။ Python SDK 2.3.0 တွင် Tasks ကို အဆင်သင့်အသုံးပြုနိုင်သည့် အကောင်အထည်ဖော်မှု မပါဝင်ပါ။
> ၎င်းတွင် 2025-11-25 ၏ အဟောင်းဖြစ်သော စမ်းသပ်အဆင့် task အမျိုးအစားများသာ ပါဝင်သည်။ ဤ lab သည်
> SDK ၏ extension hook များကို အသုံးပြုပြီး တိုးချဲ့မှု၏ wire contract ကို ကိုယ်တိုင်
> အကောင်အထည်ဖော်သည်- `Extension` နှင့် `MethodBinding` server ဘက်တွင်၊ `ClientExtension`
> နှင့် `ResultClaim` client ဘက်တွင်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- တောင်းဆိုမှုတစ်ခုချင်းစီအလိုက် `io.modelcontextprotocol/tasks` သဘောတူအသုံးပြုရန် ရွေးချယ်ပြီး၊
  သဘောတူမထားသော client အတွက် server က Tasks ကို ဘယ်တော့မှ မသုံးကြောင်း ပြသပါ။
- tool တစ်ခုတည်းမှ ရလဒ်ပုံစံနှစ်မျိုးစလုံးကို ကိုင်တွယ်ပါ- ချက်ချင်းရသော `CallToolResult` ရလဒ်တစ်ခုနှင့်
  တစ်ခု `CreateTaskResult` ပါဝင်သည့် `resultType: "task"`.
- task handle တစ်ခုကို သိမ်းဆည်းပြီး client နှင့် server ကို ပြန်စတင်ကာ တူညီသော
  handle ကို အသုံးပြု၍ `tasks/get`.
- server က အကြံပြုထားသော `pollIntervalMs`ကာလကို လိုက်နာပြီး၊ အကြံပြုထားခြင်းမရှိလျှင် backoff
  တွင် jitter ထည့်သုံးပါ။
- လုပ်ဆောင်နေစဉ် အလယ်ပိုင်းတွင် task က တောင်းဆိုသော အချက်အလက်ကို `tasks/update`.
- ဖြေကြားပါ။ နောက်ဆုံးအခြေအနေရှိ ရလဒ်နှင့် အမှားများကို ဖတ်ပြီး `tasks/cancel` ကို တောင်းဆိုမှု
  တစ်ခုအဖြစ်သာ သဘောထားပါ၊ အာမခံချက်အဖြစ် မယူဆပါနှင့်။
- မတူညီသော ခေါ်ဆိုသူတစ်ဦးအား task handle ကို အသုံးပြုခွင့်မပြုပါနှင့်။
- SEP-2133 မှ အထွေထွေ extension ညှိနှိုင်းမှုစည်းမျဉ်းများကို
  Tasks တစ်ခုတည်းမဟုတ်ဘဲ မည်သည့် extension အတွက်မဆို အသုံးချပါ။

## လိုအပ်ချက်များ

ပြီးစီးထားပါ- [state မသိမ်းသော တောင်းဆိုမှုများ](../../03-GettingStarted/17-stateless-core/README.md),
[အပြန်အလှန်အဆင့်များစွာပါ တောင်းဆိုမှုများ](../../03-GettingStarted/18-multi-round-trip/README.md),
နှင့် [အဆင့်မြင့် protocol လုပ်ဆောင်ချက်များ](../mcp-protocol-features/README.md)။
အပြန်အလှန်အဆင့်များစွာပါ သင်ခန်းစာတွင် `inputRequests` နှင့် `inputResponses`တို့ကို ရှင်းပြထားပြီး၊
၎င်းတို့ကို Tasks က ပြန်လည်အသုံးပြုသည်။

| ဘာသာစကား | Runtime | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |

cloud ရင်းမြစ်များ သို့မဟုတ် model အထောက်အထားများ မလိုအပ်ပါ။ သရုပ်ပြမှုသည်
stdio transport ကို အသုံးပြုသည်။ စမ်းသပ်မှုများတွင် server ကို Streamable HTTP ဖြင့် memory အတွင်း၊ သရုပ်ပြခေါ်ဆိုသူနှစ်ဦးဖြင့်လည်း လုပ်ဆောင်သည်။
မိနစ် ၆၀ မှ ၇၅ ခန့် အချိန်ပေးပါ။

## task ကို မည်သည့်အခါ အသုံးပြုရမည်ကို သိပါ

MCP လုပ်ဆောင်ချက်အများအပြားသည် “ဒီဟာက အချိန်ကြာတယ်” ဆိုသည့်ကိစ္စကို ကိုင်တွယ်သည်။ ၎င်းတို့သည်
မတူညီသော မေးခွန်းများကို ဖြေကြားသည်။

| ယန္တရား | ဖြေကြားသည့် မေးခွန်း | ကြာချိန် |
| --- | --- | --- |
| တိုးတက်မှု အသိပေးချက်များ | “ဤတောင်းဆိုမှု ဘယ်လိုလုပ်ဆောင်နေသလဲ။” | တောင်းဆိုမှု၏ တုံ့ပြန်မှု stream ဖွင့်ထားစဉ်သာ။ ကြည့်ရန်- [အဆင့်မြင့် protocol လုပ်ဆောင်ချက်များ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| စာရင်းသွင်းမှုများ | “catalog ပြောင်းလဲတဲ့အခါ အသိပေးပါ။” | တောင်းဆိုမှုတစ်ခု၏ `subscriptions/listen` stream ဖွင့်ထားစဉ်သာ။ ကြည့်ရန်- [စာရင်းသွင်းမှုများ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “နောက်မှ ထပ်မေးမယ်။” | server သည် task ၏ အခြေအနေကို ထိန်းသိမ်းထားသဖြင့် TTL ကုန်ဆုံးသည်အထိ ချိတ်ဆက်မှုပြတ်တောက်သော်လည်း ဆက်လက်တည်ရှိသည်။ |
| Idempotency key သို့မဟုတ် operation key | “ဒါကို လုပ်ပြီးပြီလား။” | သင့်အက်ပ်က ၎င်းကို သိမ်းထားသရွေ့။ ၎င်းသည် အက်ပ်ဒီဇိုင်းရွေးချယ်မှုဖြစ်ပြီး MCP လုပ်ဆောင်ချက်မဟုတ်ပါ။ |

Idempotency key သည် ပြန်လည်ကြိုးစားခေါ်ဆိုမှုကြောင့် ဘေးထွက်သက်ရောက်မှု ထပ်မဖြစ်စေရန် တားဆီးပေးသည်။ tool တစ်ခုက စာသားအဖြစ် ပြန်ပေးသည့် job
ID သည် သာမန်ရလဒ်ထဲက အကြောင်းအရာမျှသာ ဖြစ်သည်။ နှစ်မျိုးစလုံးတွင်
ယေဘုယျ MCP client သည် ရလဒ်ကို စစ်ဆေးရန် poll မလုပ်နိုင်သလို server ကလည်း
ကို ပြန်မပေးပါ `resultType: "task"`။ Tasks တွင် protocol ကိုယ်တိုင်က
handle၊ poll လုပ်သည့်နည်းလမ်း၊ input ဖလှယ်မှုနှင့် နောက်ဆုံးအခြေအနေများကို သတ်မှတ်ထားသဖြင့်
ဤတိုးချဲ့မှုကို ပံ့ပိုးသော မည်သည့် client မဆို task ကို လိုက်လံဆောင်ရွက်နိုင်သည်။

## Extension တစ်ခုကို ညှိနှိုင်းအသုံးပြုခြင်း

မည်သည့် extension ကို သုံးသည်ဖြစ်စေ extension များသည် တူညီသော စည်းမျဉ်းများကို လိုက်နာသည်။
[ဗားရှင်းသတ်မှတ်ခြင်း စာမျက်နှာ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
တွင် ဖော်ပြထားသည်မှာ-

- Extension identifier များသည် **မဖြစ်မနေ** အောက်ပါ `_meta` key အမည်ပေးစည်းမျဉ်းများကို လိုက်နာပြီး
  မဖြစ်မနေပါဝင်ရမည့် prefix တစ်ခု ရှိရမည်။ `tasks` တစ်ခုတည်းဖြစ်သော identifier သည် မမှန်ကန်ပါ။
- တစ်ဖက်က extension ကို ပံ့ပိုးပြီး အခြားတစ်ဖက်က မပံ့ပိုးပါက ပံ့ပိုးသည့်
  ဘက်သည် **မဖြစ်မနေ** အဓိက protocol အပြုအမူသို့ ပြန်လည်ဆုတ်ခွာရမည်၊ သို့မဟုတ်
  သင့်လျော်သော အမှားတစ်ခုဖြင့် တောင်းဆိုမှုကို ပယ်ချရမည်။
- Extension များသည် **သင့်သည်** မျှော်မှန်းထားသော fallback အပြုအမူကို မှတ်တမ်းတင်ဖော်ပြရန်။

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) က ထပ်မံဖြည့်စွက်ထားသည်မှာ
vendor prefix သည် **သင့်သည်** ပြောင်းပြန်လှန်ထားသော domain name ဖြစ်ရန်၊ ဥပမာ
`io.modelcontextprotocol` သို့မဟုတ် `com.example`။ တရားဝင် extension များသည်
`io.modelcontextprotocol` prefix ကို အသုံးပြုသည်။

2026-07-28 တွင် handshake မရှိသဖြင့် တောင်းဆိုမှုတိုင်းတွင် ညှိနှိုင်းမှုလုပ်ဆောင်သည်။
Client သည် တောင်းဆိုမှု၏ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

အတွင်း extension ကို ကြေညာသည်။ Server သည် တူညီသော identifier ကို `capabilities.extensions` အောက်တွင်
၎င်း၏ `server/discover` ရလဒ်၌ ကြေညာသည်။ တန်ဖိုး `{}` သည် “ပံ့ပိုးသည်၊ သတ်မှတ်ချက်မရှိ” ဟု ဆိုလိုသည်။

ဤ lab တွင် fallback ကို ဤသို့ မှတ်တမ်းတင်ထားသည်-

| Client က Tasks ကို မကြေညာဘဲ ... ကို ခေါ်ဆိုသည် | Server က ... | အကြောင်းရင်း |
| --- | --- | --- |
| `generate_report` | အစီရင်ခံစာကို synchronous အနေဖြင့် လုပ်ဆောင်ပြီး ပြီးပြည့်စုံသော သာမန်ရလဒ်တစ်ခုကို ပြန်ပေးသည်။ | အဓိက protocol အပြုအမူသို့ ပြန်သွားခြင်း အလုပ်ဖြစ်သဖြင့် server သည် အဆင်ပြေစွာ အဆင့်လျှော့နိုင်သည်။ |
| `generate_report` ဖြင့် `require_approval: true` | အမှားတစ်ခုကို ပြန်ပေးသည် `-32021` ဖြင့် `data.requiredCapabilities.extensions`. | လုပ်ဆောင်နေစဉ် အတည်ပြုချက်လိုအပ်သောကြောင့် task တစ်ခုလိုအပ်ပြီး server သည် တောင်းဆိုမှုကို ပယ်ချရမည်။ |
| `tasks/get`, `tasks/update`သို့မဟုတ် `tasks/cancel` | အမှားတစ်ခုကို ပြန်ပေးသည် `-32021`. | Tasks သတ်မှတ်ချက်အရ extension ကို မကြေညာသော client များအတွက် ဤသို့လုပ်ရန် လိုအပ်သည်။ |

SDK သည် prefix စည်းမျဉ်းကိုလည်း အတည်ပြုသည်။ `Extension` ကို သတ်မှတ်ခြင်းသည်
prefix မပါသော identifier ဖြင့် subclass တစ်ခုကို သတ်မှတ်ပါက `TypeError` Python က
class ကို ဖတ်သည့်အချိန်တွင်ပင် အမှားတက်စေသည်။

## task တစ်ခု အလုပ်လုပ်ပုံ

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

task တစ်ခုသည် အခြေအနေငါးမျိုးထဲမှ တစ်မျိုးတွင် အမြဲရှိသည်။

| အခြေအနေ | နောက်ဆုံးဖြစ်/မဖြစ် | အတွင်း `tasks/get` ပါဝင်သည် |
| --- | --- | --- |
| `working` | မပါ | `pollIntervalMs` server က တစ်ခုကို အကြံပြုထားသောအခါ |
| `input_required` | မပါ | `inputRequests`၊ မပြီးသေးသော တောင်းဆိုမှုအားလုံးကို ထိန်းထားသည် |
| `completed` | ပါ | `result`မူလတောင်းဆိုမှု၏ ရလဒ်၊ ၎င်းတွင် ပါဝင်နေသော်လည်း `isError: true` |
| `failed` | ပါ | `error`task ကို အဆုံးသတ်စေသော JSON-RPC အမှား |
| `cancelled` | ပါ | အပိုဘာမှမရှိ |

## lab ကို လုပ်ဆောင်ပါ

ကို စီစဉ်သတ်မှတ်ပြီး [Python ဖြေရှင်းချက်](solution/python/README.md)၊ ထို့နောက် ဤနေရာမှ အောက်ပါ command ကို လုပ်ဆောင်ပါ
`solution/python`:

```powershell
python -W error client.py
```

Client သည် stdio မှတစ်ဆင့် သီးခြား server process သုံးခုကို စတင်သည်။ သုံးခုစလုံးသည်
တူညီသော SQLite ဖိုင်ကို အသုံးပြုသည်။ အောက်ပါကဲ့သို့ output ကို တွေ့ရမည်-

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Output | ပြသထားသည့်အရာ |
| --- | --- |
| `protocolVersion` | Client နှင့် server တို့သည် 2026-07-28 ကို အသုံးပြုခဲ့သည်။ |
| `withoutExtension` | သဘောတူအသုံးပြုရန် မရွေးချယ်ဘဲ ခေါ်ဆိုသည့်အခါ တူညီသော tool က သာမန်ရလဒ်ကို ပြန်ပေးခဲ့သည်။ task မဖန်တီးခဲ့ပါ။ |
| `approvalWithoutExtension` | task မရှိဘဲ မပြီးဆုံးနိုင်သည့် ခေါ်ဆိုမှုကို `-32021`. |
| `handle` | သဘောတူပြီးနောက် server က task handle ကို ပြန်ပေးခဲ့သည်။ Client က ၎င်းကို သိမ်းဆည်းပြီး ချိတ်ဆက်မှုဖြုတ်ခဲ့သည်။ |
| `input requested` | Client အသစ်တစ်ခုသည် server process အသစ်တစ်ခုနှင့် ဆက်သွယ်ကာ သိမ်းထားသော handle ကို poll လုပ်ပြီး task သည် အတည်ပြုချက်လိုအပ်ကြောင်း တွေ့ရှိခဲ့သည်။ |
| `resumed` | အတည်ပြုပြီးနောက် task သည် အစီရင်ခံစာစာသားတူညီစွာဖြင့် ပြီးဆုံးခဲ့သည်။ |

### wire trace ကို ဖတ်ပါ

Streamable HTTP မှတစ်ဆင့် လုပ်ဆောင်ထားသည့် run ကို
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
တွင် သိမ်းထားသည်။ ၎င်းတွင် ဖလှယ်မှုရှစ်ခု ပါဝင်သည်- `server/discover`, `tools/call` တစ်ခုကို ပြန်ပေးသည့်
task၊ `tasks/get` poll လုပ်မှုလေးခု၊ `tasks/update`တစ်ခုနှင့် နောက်ဆုံး `tasks/get`.
တောင်းဆိုမှုတိုင်းတွင် `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ပါဝင်သည် `_meta`။ Task ID များကို `<taskId>`ဖြင့် အစားထိုးထားသည်။ ဤသည်မှာ
input စောင့်နေသည့် task ကို တွေ့သည့် poll ဖြစ်သည်-

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

ဤကောက်နုတ်ချက်တွင် အချို့သော field များကို ချန်လှပ်ထားသည်၊ ဥပမာ `createdAt`, `ttlMs`၊
elicitation ၏ `requestedSchema`နှင့် server ၏ `_meta`တို့ဖြစ်သည်။ သတိပြုရန်မှာ
`tasks/get` ရလဒ်တွင် `resultType: "complete"`ကို အသုံးပြုထားသည်။ `CreateTaskResult`
မှ `tools/call` ကို အသုံးပြုသည်။ `"task"`.

commit လုပ်ထားသော trace ကို စစ်ဆေးရန် `python -W error wire_trace.py --check`
မှ လုပ်ဆောင်ပါ `solution/python`.

## စည်းမျဉ်းများကို သိရှိပါ

ဤစည်းမျဉ်းများသည် အောက်ပါ
[Tasks သတ်မှတ်ချက်](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
မှ လာပြီး ဇယားတွင် အခြားသတ်မှတ်ထားခြင်းမရှိလျှင် သက်ဆိုင်သည်။ သော့ချက်စကားလုံးများသည် သတ်မှတ်ချက်ပါအတိုင်း အတိအကျဖြစ်သည်။

| စည်းမျဉ်း | သော့ချက်စကားလုံး | lab တွင် တွေ့ရသည့်နေရာ | ရင်းမြစ် |
| --- | --- | --- | --- |
| Server သည် တောင်းဆိုမှုတွင် extension ကို မထည့်သွင်းထားသော client ထံ `CreateTaskResult` ကို ပြန်ပေးသည် | **မဖြစ်ရ** | `intercept_tool_call` တောင်းဆိုမှုတွင် ကြေညာထားသော extension များကို အရင်စစ်ဆေးသည်။ | [လုပ်ဆောင်နိုင်မှု ညှိနှိုင်းခြင်း][spec-negotiation] |
| Server သည် `CreateTaskResult` ကို တောင်းဆိုမှုတစ်ခုချင်းအလိုက် မိမိဆုံးဖြတ်ချက်ဖြင့် ပြန်ပေးသည် | **ပြုနိုင်သည်** | `word_count` အမြဲ ချက်ချင်းဖြေကြားသည်။ `generate_report` task တစ်ခုကို ပြန်ပေးသည်။ | [လုပ်ဆောင်နိုင်မှု ညှိနှိုင်းခြင်း][spec-negotiation] |
| ကြေညာထားသော client သည် `CallToolResult` သို့မဟုတ် `CreateTaskResult` | **မဖြစ်မနေ** | `TasksClientExtension` ကို ကိုင်တွယ်နိုင်ရန် အသင့်ဖြစ်နေသည်ဟု ဖော်ပြသည် `resultType: "task"`. | [လုပ်ဆောင်နိုင်မှု ညှိနှိုင်းခြင်း][spec-negotiation] |
| ကြေညာမထားသော client အတွက် task မပါဘဲ ဝန်ဆောင်မှုပေး၍မရသော server သည် `-32021` ကို ပြန်ပေးပြီး extension အမည်ကို ဖော်ပြသည် | **မဖြစ်မနေ** | `require_approval` သဘောတူရွေးချယ်ထားခြင်းမရှိလျှင် | [လုပ်ဆောင်နိုင်မှု ညှိနှိုင်းခြင်း][spec-negotiation] |
| `resultType` သည် `"task"` တွင်သာ ရှိပြီး `CreateTaskResult` အခြားမည်သည့်ရလဒ်တွင်မျှ မပါဝင်ပါ | **မဖြစ်မနေ**, **မဖြစ်ရ** | Handle များတွင် `"task"`. `tasks/*` ရလဒ်များတွင် `"complete"`. | [အမျိုးအစားစုံ ရလဒ်များ][spec-polymorphic] |
| Server သည် `CreateTaskResult` task ကို အမြဲတမ်းသိမ်းဆည်းပြီးမှသာ ပြန်ပေးသည် | **မဖြစ်ရ** | handle ပြန်မပေးမီ SQLite ထည့်သွင်းမှုကို commit လုပ်သည်။ | [Task ဖန်တီးခြင်း][spec-creation] |
| Client များသည် `pollIntervalMs`ကို လိုက်နာသည်။ task တစ်ခု လုပ်ဆောင်နေစဉ် ၎င်းသည် ပြောင်းလဲနိုင်သည် | **သင့်သည်**, **ပြုနိုင်သည်** | `TaskClient.wait` နောက်ဆုံး interval ကို အသုံးပြုသည်- လုပ်ဆောင်နေစဉ် 250 ms၊ input စောင့်နေစဉ် 1000 ms။ | [Task ကို poll လုပ်ခြင်း][spec-polling] |
| ပြန်လည်စတင်ပြီးနောက် poll ဆက်လုပ်နိုင်ရန် Client များသည် task ID များကို သိမ်းဆည်းသည် | **သင့်သည်** | `save_handle` နှင့် `load_handle` | [Task ကို poll လုပ်ခြင်း][spec-polling] |
| အတွက် `input_required`, `inputRequests` မပြီးသေးသော တောင်းဆိုမှုအားလုံး ပါဝင်သည် | **မဖြစ်မနေ** | `tasks/get` ကို ပြန်ပေးသည် `approval-1` အဖြေမရမချင်း။ | [Task ကို poll လုပ်ခြင်း][spec-polling] |
| Client များသည် တစ်ခုချင်းစီသော `inputRequests` entry ကို သီးခြားတောင်းဆိုမှုနှင့် ညီမျှသည့်အတိုင်း ကိုင်တွယ်သည် | **မဖြစ်မနေ** | ပုံမှန်အဖြေမူဝါဒဖြစ်သော `decline_all`သည် လူတစ်ဦးက မစစ်ဆေးရသေးသည့်အရာများကို ငြင်းပယ်သည်။ | [Task အပ်ဒိတ်တောင်းဆိုမှုများ][spec-update] |
| တစ်ခုချင်းစီသော `inputRequests` key သည် task ၏ သက်တမ်းတစ်လျှောက် ထူးခြားရမည် | **မဖြစ်မနေ** | `approval-1` ကို တစ်ကြိမ်သာ ထုတ်ပေးသည်။ Client သည် key တစ်ခုစီကို တစ်ကြိမ်သာ ဖြေကြားသည်။ | [Task အပ်ဒိတ်တောင်းဆိုမှုများ][spec-update] |
| ဆာဗာက အသိအမှတ်ပြုသည် `tasks/update` ရလဒ်အလွတ်ဖြင့်၊ ဆိုင်းငံ့နေခြင်းမရှိသော key များကို လျစ်လျူရှုသည် | **မဖြစ်မနေ**, **လုပ်သင့်သည်** | မသိသော key များနှင့် ထပ်နေသော key များကို အသိအမှတ်ပြုသော်လည်း အကျိုးသက်ရောက်မှုမရှိပါ။ | [လုပ်ဆောင်စရာ အပ်ဒိတ်တောင်းဆိုမှုများ][spec-update] |
| ပယ်ဖျက်ရာတွင် `tasks/cancel`ကို မသုံးဘဲ `notifications/cancelled` | **မဖြစ်မနေ မလုပ်ရ** | `TaskClient.cancel` | [လုပ်ဆောင်စရာ ပယ်ဖျက်ခြင်း][spec-cancel] |
| ပယ်ဖျက်မှုကို အသိအမှတ်ပြုပြီးနောက် အခြေအနေသည် `working` အဖြစ် ဆက်ရှိနေနိုင်ပြီး၊ `cancelled` | **လုပ်နိုင်သည်** | လုပ်ဆောင်နေသော လုပ်ဆောင်စရာသည် နောက်တစ်ဆင့်တွင် ရပ်တန့်သွားသည်။ ပြီးဆုံးသွားသော လုပ်ဆောင်စရာသည် `completed`. | [လုပ်ဆောင်စရာ ပယ်ဖျက်ခြင်း][spec-cancel] |
| `failed` ကိရိယာရလဒ်အတွက် မည်သည့်အခါမျှ မသုံးရ `isError: true`။ မအောင်မြင်သော လုပ်ဆောင်စရာတွင် `error`ပါဝင်ပြီး၊ ထည့်သွင်းသင့်သည် `statusMessage` | **မဖြစ်မနေ မလုပ်ရ**, **မဖြစ်မနေ**, **လုပ်သင့်သည်** | ငြင်းပယ်ထားသော အတည်ပြုချက်သည် `completed` ဖြစ်သည် `isError`။ Renderer အမှားတစ်ခုသည် `failed` ဖြစ်သည် `-32603`. | [လုပ်ဆောင်စရာ လုပ်ဆောင်မှုအမှားများ][spec-exec-errors] |
| Streamable HTTP တွင် client က `Mcp-Name` အဖြစ် သတ်မှတ်သည် `params.taskId` အတွက် `tasks/get`, `tasks/update`၊ ထို့အပြင် `tasks/cancel` | **မဖြစ်မနေ** | တောင်းဆိုမှုမော်ဒယ်များက `name_param = "taskId"`အဖြစ် သတ်မှတ်ထားသဖြင့် SDK က header ကို ဖြည့်ပေးသည်။ | [လမ်းကြောင်းသတ်မှတ်ရေး header များ][spec-routing] |
| မမှန်ကန်သော သို့မဟုတ် မသိသော `taskId` သည် ပြန်ပေးသည် `-32602` | **မဖြစ်မနေ** အတွက် `tasks/get`, **လုပ်သင့်သည်** အပ်ဒိတ်နှင့် ပယ်ဖျက်ခြင်းအတွက် | နည်းလမ်းသုံးခုစလုံးက ပြန်ပေးသည် `-32602` "Failed to retrieve task: Task not found"။ | [ပရိုတိုကော အမှားများ][spec-protocol-errors] |
| ကြေညာချက်မပေးထားသော client က `tasks/get`, `tasks/update`သို့မဟုတ် `tasks/cancel` ပေးပို့လျှင် `-32021` | **မဖြစ်မနေ** | `_load` SDK ၏ `require_client_extension`. | [ပရိုတိုကော အမှားများ][spec-protocol-errors] |
| လုပ်ဆောင်စရာ ID များတွင် တတိယပုဂ္ဂိုလ်က ခန့်မှန်း၍မရလောက်အောင် entropy လုံလောက်စွာ ပါဝင်သည် | **မဖြစ်မနေ** | `secrets.token_urlsafe(32)` | [လုံခြုံရေးဆိုင်ရာ စဉ်းစားချက်များ][spec-security] |
| ဆာဗာသည် လုပ်ဆောင်စရာတောင်းဆိုမှုတိုင်းအတွက် အထောက်အထားကို စစ်ဆေးပြီး ခွင့်ပြုချက်ပေးသည် | **မဖြစ်မနေ** | လုပ်ဆောင်စရာတစ်ခုစီကို ၎င်း၏ပိုင်ရှင်နှင့်အတူ သိမ်းဆည်းပြီး ထိုပိုင်ရှင်အတွက်သာ တင်ယူသည်။ | [လုံခြုံရေးဆိုင်ရာ စဉ်းစားချက်များ][spec-security] |
| TTL ကုန်ဆုံးပြီးနောက် ဆာဗာသည် လုပ်ဆောင်စရာတစ်ခုကို `failed` အဖြစ် မှတ်သားပြီး ဖျက်နိုင်သည် | **လုပ်နိုင်သည်** | lab သည် သက်တမ်းကုန်သွားသော လုပ်ဆောင်စရာကို ဖျက်ပြီး `-32602` "Task has expired" ကို ပြန်ပေးသည်။ | [လုပ်ဆောင်စရာကို အခြေအနေစစ်ဆေးခြင်း][spec-polling] |
| HTTP တွင် ဆာဗာသည် `Mcp-Name` body နှင့် မကိုက်ညီသော header ကို HTTP 400 ဖြင့် ပယ်ချပြီး `-32020` | **မဖြစ်မနေ** (core) | `check_routing_header` | [Streamable HTTP ဆာဗာ အတည်ပြုစစ်ဆေးမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ဤ lab တွင် လက်တွေ့လေ့ကျင့်ခြင်း

ဤရွေးချယ်မှုများသည် spec ၏ လိုအပ်ချက်များမဟုတ်ပါ။ ၎င်းတို့သည် အင်ဂျင်နီယာဆိုင်ရာ လက်တွေ့ကျင့်သုံးမှုများဖြစ်ပြီး
lab ကို ပိုမိုလုံခြုံစေသည် သို့မဟုတ် လိုက်နာရန် ပိုမိုလွယ်ကူစေသည်။

- **အခြားခေါ်ဆိုသူ၏ လုပ်ဆောင်စရာအတွက်လည်း အလားတူအမှားပြခြင်း.** spec တွင်
  လုပ်ဆောင်စရာတောင်းဆိုမှုတိုင်း၌ ခွင့်ပြုချက်စစ်ဆေးရန် လိုအပ်သည်ဟု ဆိုထားသော်လည်း မှားယွင်းသော
  ခေါ်ဆိုသူအတွက် မည်သည့်အမှားပြရမည်ကို မသတ်မှတ်ထားပါ။ lab က `-32602` လုပ်ဆောင်စရာ မရှိသည့်အခါ ပြသသည့် "Task not found" အမှားနှင့် တူညီသော
  အမှားကို ပြသသဖြင့် ခေါ်ဆိုသူသည် အခြားသူ၏ လုပ်ဆောင်စရာ
  ရှိမရှိ မသိနိုင်ပါ။
- **ကျပန်းအတိုးအလျှော့ပါသော စောင့်ဆိုင်းချိန်.** ဆာဗာက ကြားကာလတစ်ခုကို အကြံပြုသည့်အခါ client သည်
  သတ်မှတ်ထားသည့် အချိန်အပြင် ကျပန်း jitter ၁၀% အထိ ထပ်ပေါင်းစောင့်သည်။ ၎င်းက
  client အများအပြားကို အချိန်ခွဲ၍ လုပ်ဆောင်စေသည်။ အကြံပြုချက်မရှိလျှင် စောင့်ချိန်ကို ၁ စက္ကန့်မှစ၍ အများဆုံး ၃၀
  စက္ကန့်အထိ တိုးစေသည်။
- **`Mcp-Name` အတွက် အတည်ပြုစစ်ဆေးခြင်း `tasks/*`.** core header ဇယားတွင်
  `Mcp-Name` အတွက်သာ စာရင်းပြုစုထားသည် `tools/call`, `resources/read`နှင့် `prompts/get`တို့ဖြစ်ပြီး
  SDK သည် ထိုနည်းလမ်းများကိုသာ စစ်ဆေးသည်။ Tasks spec တွင် client များက
  ပေးပို့ရန် `Mcp-Name` လမ်းကြောင်းသတ်မှတ်မှုအတွက် သတ်မှတ်ထားသောကြောင့် lab သည် core Server Validation
  စည်းမျဉ်းကို `tasks/*` တွင်လည်း အသုံးချသည်။ ထို့ကြောင့် router နှင့် ဆာဗာတို့သည်
  တောင်းဆိုမှုတစ်ခုက မည်သည့်လုပ်ဆောင်စရာကို ရည်ညွှန်းသည်ဆိုသည်မှာ မကွဲလွဲပါ။
- **အလုပ်လုပ်ချိန်တွင်သာ တိုးတက်သော worker.** နာရီကို အခြေခံ၍ task ကို
  တင်ယူတိုင်း အစီရင်ခံစာတုသည် အဆင့်တစ်ဆင့် တိုးတက်သည်။ ထိုသို့လုပ်ခြင်းဖြင့် စမ်းသပ်မှုများ၏ ရလဒ်ကို တသမတ်တည်း ဖြစ်စေသည်။
  တကယ့်ဆာဗာတစ်ခုသည် အလုပ်ကို နောက်ခံတွင် သို့မဟုတ် queue တစ်ခု၌ လုပ်ဆောင်သည်။
- **SQLite သိုလှောင်မှု.** SQLite သည် task တစ်ခုကို ဆာဗာ
  ပြန်စပြီးနောက်တွင်ပါ ဆက်လက်ရှိနေကြောင်း သက်သေပြရန် လုံလောက်သည်။ ဆာဗာ instance အများအပြားပါဝင်သည့် deployment တစ်ခုတွင် မျှဝေသိုလှောင်မှု
  လိုအပ်သည်၊ သို့မဟုတ် `Mcp-Name` task ကို သိမ်းထားသည့် instance သို့ လမ်းကြောင်းပြောင်းပေးရန် လိုအပ်သည်။
- **stdio တွင် ဒေသတွင်း principal.** stdio တွင် authentication မရှိသောကြောင့်
  stdio task အားလုံးသည် ဒေသတွင်းအသုံးပြုသူနှင့် သက်ဆိုင်သည်။ HTTP မှတစ်ဆင့်ဆိုလျှင် task များသည်
  အထောက်အထားစစ်ဆေးပြီးသော ခေါ်ဆိုသူနှင့် သက်ဆိုင်သည်။
- **သတ်မှတ်ထားသော demo token များ.** HTTP စမ်းသပ်မှုများက `alice-token` နှင့်
  `bob-token`ကို လက်ခံသည်။ တကယ့်ဆာဗာတစ်ခုသည် authorization server က
  ထုတ်ပေးသော token များကို အတည်ပြုသည်။

> [!WARNING]
> လုပ်ဆောင်စရာ ID ရှိခြင်းသည် ခေါ်ဆိုသူက ထိုလုပ်ဆောင်စရာကို ကြည့်ရှုခွင့်ရှိကြောင်း သက်သေမပြပါ။ spec အရ
> ဆာဗာသည် ၎င်း၏သိမ်းဆည်းထားသော state အတွက် task ID များကို bearer token များအဖြစ် သဘောထားနိုင်သော်လည်း
> လုပ်ဆောင်စရာတောင်းဆိုမှုတိုင်းအတွက် authentication နှင့် authorization ကို စစ်ဆေးရန်
> လိုအပ်နေဆဲဖြစ်သည်။ လုပ်ဆောင်စရာတစ်ခုစီကို ဖန်တီးခဲ့သူနှင့် ချိတ်ဆက်ထားပါ။

## ဆာဗာ၏ လုပ်ဆောင်ပုံကို နားလည်ခြင်း

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) extension class တစ်ခုကို သတ်မှတ်သည်။
`intercept_tool_call` SDK ၏ ပုံမှန် tool ကိုင်တွယ်မှုမတိုင်မီ အလုပ်လုပ်သဖြင့်
ရလဒ်ပုံစံကို ရွေးချယ်နိုင်သည်။

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` မှတ်ပုံတင်သည် `tasks/get`, `tasks/update`နှင့် `tasks/cancel` အဖြစ်
`MethodBinding` SDK က ပရိုတိုကောဗားရှင်း
2026-07-28 တွင်သာ ဆောင်ရွက်ပေးသည့် object များဖြစ်သည်။ လုပ်ဆောင်စရာနည်းလမ်းတိုင်းသည် task ကို အစဉ်လိုက် တူညီစွာ တင်ယူသည်။

1. ကို စစ်ဆေးပါ `Mcp-Name` နှင့် ကိုက်ညီမှုရှိမရှိ `params.taskId` HTTP တွင်။
2. ဤတောင်းဆိုမှုက extension ကို ကြေညာထားခြင်း ရှိမရှိ စစ်ဆေးပါ။
3. လုပ်ဆောင်စရာကို ၎င်းပိုင်ဆိုင်သူအတွက်သာ တင်ယူပါ။
4. TTL ကုန်ဆုံးသွားပါက လုပ်ဆောင်စရာကို ဖျက်ပြီး အမှားတစ်ခု ပြန်ပေးပါ။
5. တုပထားသော အလုပ်ကို လက်ရှိအချိန်အထိ ရှေ့တိုးလုပ်ဆောင်ပါ။

`tasks/cancel` သည် ရည်ရွယ်ချက်ကိုသာ မှတ်တမ်းတင်သည်။ လုပ်ဆောင်နေသော task သည် နောက်တစ်ကြိမ်
အဆင့်နယ်နိမိတ်သို့ရောက်လျှင် ရပ်တန့်သွားသည်။ ထည့်သွင်းချက်ကို စောင့်နေသော task တွင် လုပ်ဆောင်ဆဲအလုပ်မရှိသဖြင့်
ချက်ချင်း ပယ်ဖျက်သည်။ ပြီးဆုံးပြီးသား task သည် ၎င်း၏ နောက်ဆုံးအခြေအနေအတိုင်း ဆက်ရှိနေသည်။

lab သည် `tasks/result` သို့မဟုတ် `tasks/list`ကို မအကောင်အထည်ဖော်ထားပါ။ ၎င်းတို့သည်
ယခင် စမ်းသပ်ဆဲ tasks API ၏ အစိတ်အပိုင်းဖြစ်ပြီး ဤ extension တွင် မပါဝင်ပါ။

## client ၏ လုပ်ဆောင်ပုံကို နားလည်ခြင်း

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) သည် task ကို အသုံးပြုရန် နည်းလမ်းနှစ်မျိုး ပေးထားသည်။

- **အလိုအလျောက် ကိုင်တွယ်မှု.** `TasksClientExtension` extension ကို ကြေညာပြီး
  ရလဒ်များကို `resultType: "task"`. `Client.call_tool` ထို့နောက် task ကို အခြေအနေစစ်ဆေးပေးကာ
  နောက်ဆုံး `CallToolResult`ကို ပြန်ပေးသည်။ ထို့ကြောင့် သင့်ကုဒ်သည်
  task မသုံးဘဲ ခေါ်ဆိုထားသကဲ့သို့ပင် ဖြစ်နေသည်။
- **ကိုယ်တိုင် ကိုင်တွယ်မှု.** `session.call_tool(..., allow_claimed=True)` raw
  handle ကို ပြန်ပေးသည်။ ၎င်းကို သိမ်းထားပြီး နောက်ပိုင်းတွင် `TaskClient.wait`သို့ ပေးပို့ပါ။ ၎င်းက အခြေအနေစစ်ဆေးခြင်းနှင့် အဖြေ
  တစ်ကြိမ်စီပေးခြင်းတို့ကို လုပ်ဆောင်ပြီး နောက်ဆုံးအခြေအနေကို ပြန်ပေးသည်။

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` သည် နောက်ဆုံးအခြေအနေရှိ task ကို `tools/call` ပြန်ပေးမည့်အရာအဖြစ်
ပြောင်းပေးသည်။ ၎င်းသည် `MCPError` အတွက် `failed` နှင့် `TaskCancelledError` အတွက်
`cancelled`.

> [!NOTE]
> demo တွင် ထည့်သွင်းချက်တောင်းဆိုမှုကို အလိုအလျောက် အတည်ပြုထားသဖြင့် သင့်အကူအညီမလိုဘဲ
> လုပ်ဆောင်နိုင်သည်။ တကယ့် host တစ်ခုတွင် တိုက်ရိုက်
> တောင်းဆိုမှုတစ်ခုကဲ့သို့ပင် elicitation ကို လူတစ်ဦးထံ ပြသပါ။ `elicitation/create` task သည် ယုံကြည်မှု ပိုမြင့်သော ဆက်သွယ်ရေးလမ်းကြောင်း မဟုတ်ပါ။

## လုပ်ဆောင်ပုံကို စစ်ဆေးအတည်ပြုခြင်း

မှ [`solution/python`](solution/python/README.md)စတင်ပြီး
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

စမ်းသပ်မှု ၂၁ ခုကို လုပ်ဆောင်ပါ။ စမ်းသပ်မှုအများစုသည် မအောင်မြင်ရမည့်အခြေအနေတစ်ခုကိုပါ စစ်ဆေးထားသောကြောင့်
လုပ်ဆောင်ပုံ ပျက်သွားပါက မှန်ကန်သောအကြောင်းပြချက်ဖြင့် မအောင်မြင်မည်ဖြစ်သည်။

| စမ်းသပ်မှု | သက်သေပြသည့်အချက် |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ရွေးချယ်စရာဖွင့်မထားလျှင် ခေါ်ဆိုမှုသည် ပြည့်စုံသောရလဒ်ကို ပြန်ပေးပြီး task store သည် ဗလာအတိုင်း ရှိနေသည်။ ရွေးချယ်စရာဖွင့်ထားသော အလားတူခေါ်ဆိုမှုက task တစ်ခု ဖန်တီးသည်။ |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`နှင့် `tasks/cancel` ကြေညာချက်မပေးထားသော client မှလာလျှင် `-32021` ပြန်ပေးပြီး extension ၏အမည်ကို ဖော်ပြသည်။ ပယ်ချခံရသော cancel သည် အကျိုးသက်ရောက်မှုမရှိပါ။ |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | task မသုံးဘဲ လုပ်ဆောင်၍မရသော ခေါ်ဆိုမှုကို ပယ်ချပြီး task မဖန်တီးပါ။ |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` သည် 2026-07-28 တွင် extension ရှိကြောင်း ကြေညာသည်။ ရှေ့ဆက်စာလုံးမပါသော identifier ကို ငြင်းပယ်သည်။ |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ရွေးချယ်ထားသော client သည် `word_count` မှ ချက်ချင်းရလဒ်ရပြီး `generate_report`မှ task ရလဒ်ရသည်။ အငြင်းပွားဖွယ်မဟုတ်သော argument များအတွက် task မဟုတ်ဘဲ tool error ပြန်ပေးသည်။ |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` သည် task ၏ နောက်ဆုံးရလဒ်ကို ပြန်ပေးသည်။ |
| `test_task_survives_client_and_server_restart` | SQLite ဖိုင်တစ်ခုတည်းကို အသုံးပြုသည့် ဆာဗာအသစ်နှင့် client အသစ်သည် သိမ်းထားသော handle ကို အသုံးပြုပြီး အပြီးသတ်သည်။ သိမ်းထားသော handle တွင် ပိုင်ရှင်မပါဝင်ပါ။ store အလွတ်က "Task not found" ကို ပြန်ပေးသည်။ |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | jitter ကို ပိတ်ထားပြီး fake clock ကို အသုံးပြုသည့်အခါ client သည် အကြံပြုထားသော ကြားကာလများအတိုင်း တိတိကျကျ စောင့်သည် (ထည့်သွင်းချက်ကို စောင့်နေစဉ် ပထမ 250 ms၊ ထို့နောက် 1000 ms)။ တိုင်း `tasks/*` တောင်းဆိုမှုတွင် ၎င်း၏ task ID ကို `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | လက်တွေ့နည်းလမ်း။ jitter သည် စောင့်ချိန်ကိုသာ တိုးစေပြီး ၁၀% အောက်တွင် ရှိသည်။ အကြံပြုချက်မရှိလျှင် နှောင့်နှေးချိန်သည် ၃၀ စက္ကန့်အထိ နှစ်ဆတိုးလာသည်။ |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | မမှန်ကန်သော သို့မဟုတ် မပါရှိသော `Mcp-Name` သည် HTTP 400 ကို ပြန်ပေးပြီး `-32020`ဖြစ်သည်။ မှန်ကန်သောတစ်ခုက task ကို ပြန်ပေးသည်။ |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` က အဖြေများကို ပေးပို့ `approval-1`ပြီး task သည် ပြန်လည်စတင်ကာ ပြီးဆုံးသည်။ မသိသော key များနှင့် ထပ်နေသော key များကို လျစ်လျူရှုသည်။ |
| `test_declined_input_completes_with_tool_error_not_failed` | ငြင်းပယ်ထားသော အတည်ပြုချက်သည် `completed` ဖြင့် အဆုံးသတ်ပြီး `isError: true`ဖြစ်ကာ၊ `failed`. |
| `test_completed_task_carries_the_tool_result` | ပြီးဆုံးသော task တွင် tool ရလဒ်ပါဝင်သည်။ လုပ်ဆောင်နေဆဲ task တွင် ရလဒ်မရှိသေးပါ။ |
| `test_failed_task_carries_the_json_rpc_error` | မအောင်မြင်သော task တွင် `-32603` နှင့် အခြေအနေသတင်းစကား ပါဝင်သည်။ `final_result` က ထိုအရာကို ပြန်ပစ်သည်။ |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ပယ်ဖျက်မှုကို အသိအမှတ်ပြုပြီးနောက် task သည် `working`အဖြစ် ရှိနေဆဲဖြစ်သည်။ ၎င်းသည် `cancelled` နောက်တစ်ဆင့်ပြီးမှသာ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ပြီးဆုံးပြီးသား task ကို ပယ်ဖျက်သော်လည်း ၎င်းသည် `completed`အတိုင်း ရှိနေသည်။ ထည့်သွင်းချက်ကို စောင့်နေသော task ကို ချက်ချင်း ပယ်ဖျက်သည်။ |
| `test_different_principal_is_denied_the_handle` | မှန်ကန်သော task ID ရှိသော်လည်း အခြားခေါ်ဆိုသူတစ်ဦးဖြစ်ပါက task နည်းလမ်းသုံးခုစလုံးမှ "Task not found" ကို ရရှိသည်။ ပိုင်ရှင်၏ task သည် ပုံမှန်အတိုင်း ပြီးဆုံးသည်။ |
| `test_unknown_and_expired_task_ids_are_invalid_params` | မသိသောနှင့် သက်တမ်းကုန်ဆုံးသော task ID များသည် `-32602`ကို ပြန်ပေးပြီး သက်တမ်းကုန်ဆုံးသော task ကို ဖျက်ပစ်သည်။ |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | သိမ်းဆည်းထားသော trace တစ်ခုလုံးတွင် တောင်းဆိုမှုတိုင်း၌ 2026-07-28 ကို ပေးပို့ခဲ့သည်။ အဆင့်နှိမ့်ထားသောဗားရှင်း သို့မဟုတ် မပါရှိသော `Mcp-Name` ကို ရှာဖွေတွေ့ရှိသည်။ |
| `test_fresh_capture_matches_the_committed_trace` | အသစ်ဖမ်းယူထားသော trace သည် သိမ်းဆည်းထားသော trace နှင့် ကိုက်ညီသည်။ |
| `test_documented_client_resumes_in_new_processes` | `client.py` ကို အမှန်တကယ် subprocess များတွင် လုပ်ဆောင်ပြီး အထက်တွင် ပြထားသော အစီရင်ခံစာကို ပုံနှိပ်ကာ ၎င်း၏ state directory ကို ဖယ်ရှားသည်။ |

## ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ | အကြောင်းရင်းနှင့် ဖြေရှင်းနည်း |
| --- | --- |
| `-32021` "Client did not declare required extension" | တောင်းဆိုမှုတွင် `io.modelcontextprotocol/tasks`ကို မကြေညာထားပါ။ `extensions=[TasksClientExtension()]` ကို `Client`သို့ ပေးပို့ပါ။ ကြေညာချက်သည် တောင်းဆိုမှုတစ်ခုချင်းစီအတွက်ဖြစ်သောကြောင့် task တောင်းဆိုမှုတိုင်းတွင် ၎င်းကို ထည့်သွင်းရမည်။ |
| `-32602` "Failed to retrieve task: Task not found" | ID မှားနေခြင်း၊ task သည် အခြားခေါ်ဆိုသူနှင့် သက်ဆိုင်နေခြင်း၊ သို့မဟုတ် ဆာဗာကို အခြား `--db` ဖိုင်ဖြင့် စတင်ထားခြင်း ဖြစ်နိုင်သည်။ |
| `-32602` "Failed to retrieve task: Task has expired" | task ၏ ၁၅ မိနစ် TTL ကုန်ဆုံးသွားသည်။ task အသစ်တစ်ခု စတင်ပါ။ |
| HTTP 400 ဖြင့် `-32020` | `Mcp-Name` သည် `params.taskId`နှင့် မကိုက်ညီပါ။ `client.py`မှ task request model များကို ပေးပို့ပါ။ ၎င်းတို့က header ကို သင့်အစား သတ်မှတ်ပေးသည်။ |
| `UnexpectedClaimedResult` | ကို ခေါ်ဆိုထားသည် `session.call_tool` မပါသော task ရလဒ်တစ်ခုတွင် `allow_claimed=True`။ `Client.call_tool`ကို သုံးပါ `allow_claimed=True` သို့မဟုတ် ကိုယ်တိုင် handle ကိုင်တွယ်ရန်အတွက် ၎င်းကို ပေးပို့ပါ။ |
| `test_fresh_capture_matches_the_committed_trace` SDK ကို အဆင့်မြှင့်ပြီးနောက် အလုပ်မလုပ်တော့ပါ | Trace တွင် SDK client ၏ အမည်နှင့် ဗားရှင်းကို မှတ်တမ်းတင်ထားသည်။ ၎င်းကို အောက်ပါအရာဖြင့် ပြန်လည်ထုတ်လုပ်ပြီး `python -W error wire_trace.py` ကွာခြားချက်များကို ပြန်လည်စစ်ဆေးပါ။ |

## ဤအရာက အစားထိုးထားသည့်အရာ

2025-11-25 သတ်မှတ်ချက်တွင် စမ်းသပ်ဆဲ
[tasks အသုံးဝင်ကိရိယာ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ကို core protocol တွင် ထည့်သွင်းထားခဲ့သည်။ ၎င်းတွင် request ပေါ်၌ `task` ပါရာမီတာတစ်ခု၊ တုံ့ဆိုင်းစေသော
`tasks/result` နည်းလမ်းတစ်ခုနှင့် `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ကို
tasks များကို ဤ extension ထဲသို့ ရွှေ့ပြောင်းပြီး ဒီဇိုင်းကို ပြောင်းလဲခဲ့သည်။

- server သည် request တစ်ခုချင်းစီအတွက် task တစ်ခု ပြန်ပေးမည်၊ မပေးမည်ကို ဆုံးဖြတ်သည်။ client က
  task တစ်ခုကို ကိုင်တွယ်နိုင်ကြောင်းသာ ကြေညာသည်။
- `tasks/get` နောက်ဆုံးရလဒ်ကို တစ်ပါတည်း ပြန်ပေးသဖြင့် `tasks/result`.
- မရှိပါ `tasks/list`၊ ထို့ကြောင့် ခေါ်ဆိုသူတစ်ဦးက အခြားခေါ်ဆိုသူ၏
  tasks များကို ရှာဖွေမတွေ့နိုင်ပါ။
- လုပ်ဆောင်နေစဉ်အတွင်း ထည့်သွင်းသည့်ဒေတာအတွက် `inputRequests` နှင့် `tasks/update`တို့ကို အသုံးပြုပြီး၊ ပုံစံတူများသည်
  အကြိမ်များစွာ အပြန်အလှန်ဆက်သွယ်ရသော request များနှင့် တူညီသည်။

ဤ extension သည် စမ်းသပ်ဆဲဗားရှင်းနှင့် wire အဆင့်တွင် ကိုက်ညီမှုမရှိပါ။ ယခင်ဗားရှင်းမှ
ဥပမာများကို `tasks/result` သို့မဟုတ် `tasks/list` လက်ရှိ
အကောင်အထည်ဖော်မှုထဲသို့ ကူးယူမထည့်ပါနှင့်။ ဤ lab ၏ server သည် method နှစ်ခုလုံးကို `-32601` မတွေ့
ပါ။

ဤ lab သည်
[အဆင့်မြင့် protocol အင်္ဂါရပ်များ](../mcp-protocol-features/README.md#logging-and-extensions),
အတွင်းရှိ Tasks စာပိုဒ်၏ လက်တွေ့နောက်ဆက်တွဲဖြစ်ပြီး၊ ထိုစာပိုဒ်တွင် Tasks ကို ရည်ရွယ်ချက်ရှိရှိ မကြေညာထားပါ။ အခြား Beta extension များအတွက်
[Beta extensions](../mcp-beta-extensions/README.md).

## ကန့်သတ်ချက်များ

ဤအပိုင်းများကို စမ်းသပ်အသုံးမပြုခဲ့ပါ။ ၎င်းတို့ကို **အတည်မပြုရသေးသော**.

- အခြားဘာသာစကားများ။ ဤနေရာတွင် Python ဖြေရှင်းချက်ကိုသာ မှတ်တမ်းတင်ထားသည်။
- တကယ့် OAuth၊ TLS နှင့် network listener များ။ HTTP စမ်းသပ်မှုများတွင် မှတ်ဉာဏ်အတွင်းရှိ
  ASGI transport နှင့် ကြိုတင်သတ်မှတ်ထားသော demo token များကို အသုံးပြုထားသည်။
- `notifications/tasks` ကို အသုံးပြု၍ `subscriptions/listen`မှတစ်ဆင့် server တစ်ခုသည် **လုပ်ဆောင်နိုင်သော်လည်း** ပေးပို့
  နိုင်သည်။ သို့သော် ဤ lab တွင် polling ကိုသာ လုပ်ဆောင်သည်။
- အောက်ပါနှုန်းထက် ပိုမိုမြန်ဆန်စွာ polling လုပ်သော client များကို server ဘက်မှ နှုန်းကန့်သတ်ခြင်း
  `pollIntervalMs`.
- ဖြင့် လမ်းကြောင်းသတ်မှတ်ခြင်း `Mcp-Name` server instance အများအပြားအနှံ့။
- နှင့် `-32601` အတွက် တုံ့ပြန်မှုများကို `tasks/result` နှင့် `tasks/list` စမ်းသပ်မှုဖြင့်မဟုတ်ဘဲ
  ကိုယ်တိုင် request ပို့၍ စစ်ဆေးခဲ့သည်။

## ရင်းမြစ်အချက်အလက်

- [Tasks extension အကျဉ်းချုပ်](https://modelcontextprotocol.io/extensions/tasks/overview)
  နှင့် [extension များအကျဉ်းချုပ်](https://modelcontextprotocol.io/extensions/overview),
  တို့တွင် Beta အဆင့်ကို ဖော်ပြထားသည်။ အဆင့်များကို
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- တွင် သတ်မှတ်ထားသည်။ Tasks သတ်မှတ်ချက်နှင့် schema ကို `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  တွင် သတ်မှတ်ထားပြီး
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  နှင့် [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 စာမျက်နှာများ-
  [extension ညှိနှိုင်းမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [အမှားကုဒ်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  နှင့် [Streamable HTTP server အတည်ပြုစစ်ဆေးခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ထည့်သွင်းထားသော wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ကိုင်တွယ်ခြင်း),
  `mcp/server/request_state.py` (`authenticated_principal`)နှင့်
  `mcp_types/_types.py` (2025-11-25 တွင်သာ ပါဝင်သော task အမျိုးအစားများ).

သို့ ပြန်သွားရန် [မော်ဂျူးသင်ယူမှုလမ်းကြောင်း](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->