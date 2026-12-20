# စာရင်းသွင်းမှုများနှင့် ပြောင်းလဲမှုဖြစ်ရပ်များ

ဤသင်ခန်းစာသည် ပစ်မှတ်ထားသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

polling လုပ်မည့်အစား ပြောင်းလဲမှုများအကြောင်း အသိပေးချက်ရယူနည်းကို လေ့လာပါ။ client တစ်ခုက
`subscriptions/listen` stream တစ်ခုကို ဖွင့်ပြီး စိတ်ဝင်စားသည့် ပြောင်းလဲမှုများကို သတ်မှတ်ကာ ပြန်လည်ရယူသည်
server က ပြောင်းလဲမှုရှိကြောင်း အသိပေးမှသာ data ကို
stream ပြီးဆုံးသွားသည့်အခါ မည်သို့လုပ်ဆောင်ရမည်ကိုလည်း လေ့လာမည်၊ အဘယ်ကြောင့်ဆိုသော် လွတ်သွားသော event များကို ပြန်လည်ပေးပို့မည်မဟုတ်သောကြောင့်ဖြစ်သည်။

subscription တစ်ခုကို ပစ္စည်းပို့ဆောင်မှု အသိပေးချက်တစ်ခုလို စဉ်းစားကြည့်ပါ။ သင်သည်
အိမ်ရှေ့တံခါးကို အမြဲစစ်ဆေးနေမည်မဟုတ်ပါ။ အသိပေးချက်ကို စောင့်ပြီးမှ ပါဆယ်ကို သွားယူသည်။ သင့်
ဖုန်းပိတ်ထားခဲ့လျှင် ပြန်ဖွင့်သည့်အခါ အိမ်ရှေ့တံခါးကို တစ်ကြိမ်စစ်ဆေးသည်။

## သင်ယူမှု ရည်မှန်းချက်များ

- ဖွင့်ပါ `subscriptions/listen` အသိပေးချက် filter ပါသော stream တစ်ခု။
- အတည်ပြုလက်ခံထားသော filter နှင့် subscription ID ကို စစ်ဆေးပါ။
- တစ်ခု `ResourceUpdated` event ရောက်လာသောအခါ resource ကို ပြန်လည်ရယူပြီး၊
  SDK သည် cache ထဲရှိ မိတ္တူကို ဦးစွာဖယ်ရှားရသည့် အကြောင်းရင်းကို နားလည်ပါ။
- စနစ်တကျ ပိတ်သိမ်းခြင်းနှင့် stream ပြတ်တောက်သွားခြင်းကို ခွဲခြားသိပါ။
- ထပ်မံနားထောင်ပြီး stream ပြီးဆုံးသွားတိုင်း ပြန်လည်ရယူပါ။
- နားထောင်သည့် stream နှင့် တိုးတက်မှုအခြေအနေကို အသိပေးသည့် သီးခြားခေါ်ဆိုမှုကို
  မှတ်တမ်းတင်ထားသော wire trace ကို အသုံးပြု၍ ခွဲခြားသိပါ။
- ပြန်စာပျောက်သွားသော write တစ်ခုကို နှစ်ကြိမ်မလုပ်ဆောင်စေဘဲ ပြန်ကြိုးစားရန်
  application အဆင့် operation key ကို အသုံးပြုပါ။

## ကြိုတင်လိုအပ်ချက်များ

ပြီးမြောက်အောင် လုပ်ပါ [client သင်ခန်းစာ](../02-client/README.md) နှင့်
[stateless requests](../17-stateless-core/README.md)။
[caching lab](../../04-PracticalImplementation/caching/README.md) တွင် ရှင်းပြထားသည်
`ttlMs` နှင့် `cache_mode`ဤသင်ခန်းစာက အသုံးပြုသည့်အရာ။

| ဘာသာစကား | Runtime | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |

cloud resource များ သို့မဟုတ် model အထောက်အထားများ မလိုအပ်ပါ။ ဤလက်တွေ့သင်ခန်းစာတွင် stdio
transport ကိုသာ အသုံးပြုသည်။ TypeScript နှင့် C# မူကွဲများကို ဤနေရာတွင် အကောင်အထည်မဖော်ထားပါ။ ၎င်းတို့
မပါရှိခြင်းသည် SDK ၏ ကန့်သတ်ချက်ရှိကြောင်း သက်သေမဟုတ်ပါ။

## Subscription တစ်ခု အလုပ်လုပ်ပုံ

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

client သည် ဤ filter field များကို အသုံးပြုပြီး လိုချင်သော event များကို ရွေးချယ်သည်။ အားလုံးသည်
ရွေးချယ်နိုင်သည်။ တစ်ခုကို ချန်ထားလျှင် ထို event ကို လက်ခံရရှိမည်မဟုတ်ပါ။

| Filter field | client က လက်ခံရရှိသည့် event |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` ဖော်ပြထားသော URI များအတွက် |

ဤ [subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
တွင် အောက်ပါစည်းမျဉ်းများ သတ်မှတ်ထားသည်။

- server သည် **မဖြစ်မနေ** client က တောင်းဆိုမထားသော notification အမျိုးအစားကို မပို့ရပါ။
- server သည် **မဖြစ်မနေ** ပို့ရမည် `notifications/subscriptions/acknowledged` ဦးစွာ။
  ၎င်း၏ filter သည် server က လိုက်နာရန် သဘောတူထားသည့် အပိုင်းဖြစ်သည်။ client သည် **သင့်သည်**
  မိမိတောင်းဆိုထားသည့်အရာနှင့် ၎င်းကို နှိုင်းယှဉ်စစ်ဆေးရန်။
- stream ပေါ်ရှိ message တိုင်းတွင်
  `io.modelcontextprotocol/subscriptionId` အတွင်းရှိ `_meta`။ ၎င်း၏တန်ဖိုးသည်
  request ၏ JSON-RPC ID ဖြစ်သည်။ stdio တွင် client များသည် `subscriptions/listen` request ၏ JSON-RPC ID ဖြစ်သည်။ stdio တွင် client များသည်
  **မဖြစ်မနေ** notification များကို ၎င်းတို့၏ subscription နှင့် ကိုက်ညီအောင် ချိတ်ဆက်ရန် ၎င်းကို အသုံးပြုရမည်။
- client တစ်ခုသည် **လုပ်နိုင်သည်** subscription အများအပြားကို တစ်ပြိုင်နက် ထားရှိနိုင်သည်။
- subscription တစ်ခုကို server က ကိုယ်တိုင်အဆုံးသတ်ပါက **သင့်သည်** မူလ
  `subscriptions/listen` request ကို `complete` result ဖြင့် ပြန်ဖြေသင့်သည်။ ယင်းသည် စနစ်တကျ
  ပိတ်သိမ်းခြင်းဖြစ်သည်။
- stdio တွင် reconnect လုပ်ပြီးနောက် client သည် **မဖြစ်မနေ** ထပ်မံပို့ရမည်
  `subscriptions/listen` ။ server သည် subscription အခြေအနေကို မသိမ်းဆည်းထားပါ။

## လက်တွေ့လုပ်ဆောင်ပါ

လိုက်နာပါ [Python solution README](solution/python/README.md)။ client သည်
server ကို subprocess အဖြစ် စတင်ပြီးနောက် အောက်ပါအတိုင်း လုပ်ဆောင်သည်။

1. ဗလာ board ကို ဖတ်သည်။
2. အပ်ဒိတ်များကို နားထောင်သည် `board://tasks`.
3. task တစ်ခုထည့်ပြီး event ကို စောင့်ကာ board ကို ထပ်ဖတ်သည်။
4. ခေါ်ဆိုသည် `import_tasks` တိုးတက်မှု callback တစ်ခုနှင့်အတူ၊ နားထောင်သည့် stream ကို
   ဖွင့်ထားစဉ်။ ခေါ်ဆိုမှုနှင့်အတူ တိုးတက်မှုအချက်အလက် ရောက်လာပြီး၊ ပြောင်းလဲမှု event တစ်ခုက
   နားထောင်သည့် stream ပေါ်တွင် ရောက်လာသည်။
5. ခေါ်ဆိုသည် `drain_subscriptions`၊ ၎င်းကြောင့် server သည် ဖွင့်ထားသည့်
   stream အားလုံးကို စနစ်တကျ ပိတ်သိမ်းသည်။ deployment ပြုလုပ်ချိန်တွင်လည်း ထိုသို့ဖြစ်နိုင်သည်။
6. မည်သူမျှ နားထောင်နေစဉ် task တစ်ခု ထပ်ထည့်သည်။
7. ထပ်မံနားထောင်ပြီး board ကို နှစ်ကြိမ်ဖတ်သည်။ တစ်ကြိမ်မှာ cache မှဖြစ်ပြီး နောက်တစ်ကြိမ်မှာ
   ဖြင့် `cache_mode="refresh"`.

မျှော်လင့်ထားသော output ကို whitespace ချုံ့ပြထားသည်။ board ၏ `revision` သည် ၎င်း၏ task
အရေအတွက်ဖြစ်သည်။

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Output | ပြသထားသည့်အရာ |
| --- | --- |
| `honored` | server သည် filter အပြည့်အစုံကို သဘောတူလက်ခံခဲ့သည်။ သင့်တောင်းဆိုချက်နှင့် နှိုင်းယှဉ်ပါ။ |
| `board_after_event` | board ၏ `ttlMs` သည် ၆၀ စက္ကန့်ဖြစ်သော်လည်း ဖတ်ရှုမှုက အသစ်သော data ကို ပြန်ပေးခဲ့သည်။ event ကို သင့်ထံပေးအပ်မီ SDK သည် cache ထဲရှိ board မိတ္တူကို ဖယ်ရှားခဲ့သည်။ |
| `import_progress` | `[done, total]` သည် `notifications/progress`မှ pair များဖြစ်သည်။ ၎င်းတို့သည် `import_tasks` ခေါ်ဆိုမှုနှင့် သက်ဆိုင်ပြီး subscription နှင့် မသက်ဆိုင်ပါ။ |
| `import_event` | batch ကြောင့် နားထောင်သည့် stream ပေါ်တွင် ပြောင်းလဲမှု event တစ်ခု ဖြစ်ပေါ်ခဲ့သည်။ |
| `first_stream_end` | အမှားမရှိဘဲ loop ပြီးဆုံးသွားသဖြင့် server သည် stream ကို ရည်ရွယ်ချက်ရှိရှိ ပိတ်ခဲ့သည်။ |
| `cached_board_revision` | စတုတ္ထ task ကို မည်သူမျှ နားမထောင်နေချိန်တွင် ထည့်ခဲ့သည်။ event မရောက်လာသဖြင့် cache ထဲတွင် revision 3 ရှိနေဆဲဖြစ်သည်။ |
| `refetched_board` | ထပ်မံနားထောင်ပြီးနောက် ပြန်လည်ရယူခြင်းက လွတ်သွားသော ပြောင်းလဲမှုကို ပြန်ရစေသည်။ |

## နားထောင်သည့် stream နှင့် ခေါ်ဆိုမှု stream ကို ခွဲခြားပါ

subscription တစ်ခုနှင့် တိုးတက်မှုအစီရင်ခံသည့် ခေါ်ဆိုမှုတစ်ခုသည် သီးခြား request များဖြစ်ပြီး တစ်ခုစီတွင်
ကိုယ်ပိုင် message များရှိသည်။ ၎င်းတို့ကို မရောထွေးပါနှင့်။

| သိလိုသည့်အရာ | ဤအတိုင်း တောင်းဆိုပါ | message များတွင် ပါဝင်သည် |
| --- | --- | --- |
| “board ပြောင်းလဲသည့်အခါ အသိပေးပါ” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`၊ နားထောင်သည့် request ၏ ID နှင့် တူညီသည် |
| “ဤ request အခြေအနေကို ပြောပြပါ” | မည်သည့် request မဆို `_meta.progressToken` | `params.progressToken`၊ ထို request က ပေးပို့ခဲ့သော token နှင့် တူညီသည် |

ကြည့်ရှုရန် အမှန်တကယ် traffic ကို မှတ်တမ်းတင်ပါ။ `--record` သည် server ကို နောက်ကွယ်တွင် အလုပ်လုပ်စေသည်
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)၊ message တစ်ခုစီအတွက် JSON object တစ်ခုစီကို
ရေးသားပေးသော stdio proxy ဖြစ်သည်။

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

ဤမှတ်တမ်းတင်ထားသော run မှ အပိုင်းတွင် stream နှစ်ခုကို stdio ချိတ်ဆက်မှုတစ်ခုပေါ်၌ ရောယှက်နေသည်ကို ပြထားပြီး၊ message တစ်ခုလျှင် တစ်ကြောင်းစီအဖြစ် ချုံ့ထားသည်။
message တစ်ခုလျှင် တစ်ကြောင်းစီအဖြစ် ချုံ့ထားသည်။

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

စစ်ဆေးသည့်ကိရိယာသည် `server/discover` တွင်
protocol version `2026-07-28`မပါပါက၊ acknowledgment တွင် subscription ID မပါပါက၊
အပ်ဒိတ်တစ်ခုကို နားထောင်သည့် request နှင့် မချိတ်ဆက်ထားပါက၊ တိုးတက်မှုအစီရင်ခံသည့်
ခေါ်ဆိုမှုက နားထောင်မှု ID ကို ပြန်သုံးပါက၊ တိုးတက်မှုအချက်အလက်တွင် subscription ID ပါပါက သို့မဟုတ်
ခေါ်ဆိုမှုက result ကို ပြန်မပေးပါက trace ကို မအောင်မြင်ဟု သတ်မှတ်သည်။ trace အပြည့်အစုံ၏ နောက်ဆုံးစာကြောင်းသည် မကြာခဏ ဖွင့်ထားသည့်
request အတွက် `listen-2` ဖြစ်သည် `-32000 Connection closed`။ client သည်
နားထောင်မှုကို ဦးစွာမဆုံးသတ်ဘဲ ချိတ်ဆက်မှုကို ပိတ်ခဲ့သည်။

မှတ်တမ်းတင်ကိရိယာသည် မည်သည့်ဘာသာစကားနှင့်မဆို အလုပ်လုပ်သည်။ သင့် client က စတင်သည့် server command ရှေ့တွင် ထည့်ပါ။
သင့် client က စတင်သည့် server command ရှေ့တွင် ထည့်ပါ။

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## ပြန်စာပျောက်သွားသော write ကို ထပ်မလုပ်ဘဲ ပြန်ကြိုးစားပါ

2026-07-28 transports များသည် ပျောက်ဆုံးသွားသော တုံ့ပြန်မှုကို ပြန်ဆက်လုပ်ပေးမည်မဟုတ်ပါ။ ပြန်စာ
မရောက်လာပါက client သည် request ကို ထပ်မံပို့ရုံသာ လုပ်နိုင်ပြီး ပြန်ကြိုးစားမှုသည် **အသစ်သော
JSON-RPC ID အသစ်ပါသည့် request ဖြစ်သည်**. ပထမအကြိမ် ကြိုးစားမှုကို လုပ်ဆောင်ပြီးပြီလားဆိုသည်ကို protocol က client ကို မပြောနိုင်ပါ။
read တစ်ခုအတွက်တော့ အန္တရာယ်မရှိပါ။ write တစ်ခုအတွက်မူ ၎င်းသည်
ပြောင်းလဲမှုကို နှစ်ကြိမ် သက်ရောက်စေနိုင်သည်။

`add_task` ရွေးချယ်နိုင်သော `operation_key` စာလုံး ၈ လုံးမှ ၁၂၈ လုံးအထိရှိသော
ကို လက်ခံသည်။ client သည် ပြုလုပ်ရန် ရည်ရွယ်သည့် ပြောင်းလဲမှုတစ်ခုစီအတွက် key တစ်ခုဖန်တီးပြီး
ထိုပြောင်းလဲမှုကို ပြန်ကြိုးစားတိုင်း key တစ်ခုတည်းကို ပို့သည်။ server သည် key တစ်ခုစီအတွက် ရလဒ်ကို မှတ်တမ်းတင်ထားသည်။ ထပ်တူတောင်းဆိုမှုတစ်ခုက
ပြန်ပေးပြီး `Already applied: <original message>` ထပ်မံရေးသားခြင်း သို့မဟုတ်
ထပ်မံထုတ်လွှင့်ခြင်း မပြုပါ။

စမ်းသပ်မှုများသည် ပျောက်ဆုံးသွားသော ပြန်စာကို အတုယူသည်။ မှတ်တမ်းတင်သည့် relay သည် ပထမ
`add_task` တုံ့ပြန်မှုကို ပစ်ချသဖြင့် client သည် တစ်စက္ကန့်အကြာတွင်
`MCPError(-32001, "Request 'tools/call' timed out")`ဖြင့် timeout ဖြစ်သွားပြီး SDK က
`notifications/cancelled`ကို ပို့သည်။ write ကို လုပ်ဆောင်ပြီးဖြစ်သည်။ ထို့နောက် client က ပြန်ကြိုးစားသည်။

| ပြန်ကြိုးစားမှု | နောက်ပိုင်းရှိ Board | wire ပေါ်ရှိ အပ်ဒိတ်များ | ပြန်ကြိုးစားမှု၏ ပြန်စာ |
| --- | --- | --- | --- |
| Key ဖြင့် `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Key မပါဘဲ | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK သည် သင်မဖတ်ရသေးသော ထပ်တူ event များကို ပေါင်းစည်းပေးသဖြင့်
> နားထောင်သည့် stream မှ run နှစ်ခုစလုံးတွင် event တစ်ခုသာ ရရှိခဲ့သည်။ **နှစ်ခုစလုံး** တွင် server က key မပါဘဲ နှစ်ခု ပို့ခဲ့သော်လည်း
> ။ event ကို ပြောင်းလဲမှုမှတ်တမ်းအဖြစ်မဟုတ်ဘဲ ပြန်လည်ရယူရန် အရိပ်အမြွက်အဖြစ် သဘောထားပါ။
> ပြောင်းလဲမှုအရေအတွက်ကို data မှဖြစ်စေ wire မှဖြစ်စေ ရေတွက်ပါ၊ ရရှိလာသော event များမှ မရေတွက်ပါနှင့်။

ဤအရာများသည် အင်ဂျင်နီယာအလေ့အကျင့်များဖြစ်ပြီး protocol စည်းမျဉ်းများ မဟုတ်ပါ။

- timeout နှင့် ပြတ်တောက်သွားသော connection များကို key တစ်ခုတည်းဖြင့် ပြန်ကြိုးစားပါ။
  Authentication သို့မဟုတ် authorization မအောင်မြင်မှုများကို တိတ်တဆိတ်
  `isError: true` ထပ်မကြိုးစားပါနှင့်။ tool result တစ်ခုတွင်
- ပါရှိပါက ခေါ်ဆိုမှုကို လုပ်ဆောင်ပြီးဖြစ်သည်။ မစဉ်းစားဘဲ ထပ်မကြိုးစားပါနှင့်။
  ပယ်ဖျက်ခြင်းသည် တောင်းဆိုမှုသာဖြစ်ပြီး အာမခံချက်မဟုတ်ပါ။ server သည် `notifications/cancelled`.
- ကို မတွေ့မီ write ကို အပြီးသတ်နိုင်သည်။
  ဤ board တွင် user တစ်ဦးတည်းရှိသောကြောင့် ၎င်း၏ key များသည် board တစ်ခုလုံးအတွက်ဖြစ်သည်။ တကယ့်ဝန်ဆောင်မှုတစ်ခုတွင် key များကို ခေါ်ဆိုသူနှင့် tool အလိုက် သတ်မှတ်၍
  သိမ်းဆည်းထားရမည့်ကာလတစ်ခုပြီးနောက် သက်တမ်းကုန်စေပြီး write နှင့်အတူ transaction တစ်ခုတည်းတွင် သိမ်းဆည်းသည်။

## stream ပြီးဆုံးနိုင်သည့် နည်းလမ်းအားလုံးကို ကိုင်တွယ်ပါ

event များကို ဘယ်တော့မှ ပြန်မပို့သောကြောင့် stream မည်သို့ပင်ပြီးဆုံးစေကာမူ ပြန်လည်ရယူပုံမှာ တူညီသည်။ ထပ်မံနားထောင်ပြီး
မူတည်နေသည့်အရာများကို cache ထဲရှိ မိတ္တူကို ကျော်လွှားကာ ပြန်လည်ရယူပါ။ ကွာခြားချက်မှာ
stream ပြီးဆုံးသွားကြောင်း သိရှိပုံသာဖြစ်သည်။

| ပြီးဆုံးပုံ | Python SDK က လုပ်ဆောင်ပုံ | သင်လုပ်ဆောင်ရမည့်အရာ |
| --- | --- | --- |
| စနစ်တကျ ပိတ်သိမ်းခြင်း။ server က `complete` result တစ်ခု ပို့သည် | ထို့နောက် `async for` loop သည် ပုံမှန်အတိုင်း ပြီးဆုံးသည် | အဆင်သင့်ဖြစ်သောအခါ ထပ်မံနားထောင်ပြီးနောက် ပြန်လည်ရယူပါ |
| stream ပြတ်တောက်ခြင်း။ connection ပျက်သွားပြီး result မရှိပါ | loop တွင် exception ဖြစ်ပေါ်သည် `SubscriptionLost` | လိုအပ်ပါက reconnect လုပ်ပြီး ထပ်မံနားထောင်ကာ ပြန်လည်ရယူပါ |
| သင့် code သည် `async with` block မှ ထွက်သွားသည် | SDK သည် `subscriptions/listen` request ကို ပယ်ဖျက်သည် | event များကို ဆက်လက်လိုအပ်နေမှသာ တစ်ခုခုလုပ်ပါ |
| မဖတ်ရသေးသော event ၁,၀၂၄ ခုထက် ပိုများသည် | SDK သည် stream ကို ပျောက်ဆုံးသွားသည်ဟု သတ်မှတ်ကာ exception ဖြစ်စေသည် `SubscriptionLost` | event များကို အချိန်မီဖတ်ပါ။ ထပ်မံနားထောင်ပြီး ပြန်လည်ရယူပါ |

အဆက်ပြတ်နေသော client ပေါ်တွင် `listen()` ကို ထပ်ခါတလဲလဲ မခေါ်ပါနှင့်။
[connection ပြတ်တောက်မှု စမ်းသပ်မှု](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) ပြန်လည်ရယူမှု အစီအစဉ်ကို
သရုပ်ပြသည်။

1. server ၏ transport output သည် နောက်ဆုံး `SubscriptionLost` မပါဘဲ ပိတ်သွားသည့်အခါ
   နောက်ဆုံး `subscriptions/listen` result ကို စောင့်ကြည့်ပါ။
2. ယခင် subscription နှင့် client context များကို ထားခဲ့ပါ၊ ၎င်းတို့၏ task များကို ရှင်းလင်းနိုင်စေရန်။
3. အသစ်သော **transport နှင့် client ကို ဖွင့်ပါ**. မျှဝေထားသော response cache တွင်
   အသစ်ဟု ထင်ရသော်လည်း ခေတ်မမီတော့သော board တစ်ခု ရှိနေနိုင်သည်။ reconnect လုပ်ရုံဖြင့် ၎င်းကို လက်ရှိအခြေအနေသို့ မပြောင်းလဲစေပါ။
4. ထပ်မံပို့ပြီး `subscriptions/listen` acknowledgment အသစ်နှင့် filter ကို စစ်ဆေးပါ။
5. ဖြင့် board ကို ဖတ်ပြီး `cache_mode="refresh"` လွတ်သွားသော ပြောင်းလဲမှုများကို ပြန်လည်ညှိနှိုင်းပါ။
6. နောက်ပိုင်း event များကို ပုံမှန်အတိုင်း ကိုင်တွယ်ပါ။ SDK သည် event တစ်ခုစီကို
   သင့်ထံ မပေးပို့မီ ကိုက်ညီသော entry ကို ဖယ်ရှားသဖြင့် ထိုဖတ်ရှုမှုများတွင် မလိုအပ်ပါ `refresh`.

ချိတ်ဆက်မှုကို အစားထိုးနေစဉ် စမ်းသပ်မှုသည် board ကို memory ထဲတွင် ထိန်းထားသည်။ EOF ဖြစ်စေရန် SDK ၏ memory-stream transport ကို ပိတ်ပြီး
ထည့်သွင်းမပေးဘဲ၊ ပထမ stream ပေါ်ရှိ graceful-drain tool ကိုလည်း မခေါ်ပါ။
`SubscriptionLost` ထည့်သွင်းမပေးဘဲ၊ ပထမ stream ပေါ်ရှိ graceful-drain tool ကိုလည်း မခေါ်ပါ။
ထို့နောက် ချိတ်ဆက်မှုပြတ်နေစဉ် ပြောင်းလဲမှုတစ်ခု ပြုလုပ်ပြီး လွတ်သွားသော event ကို ပြန်မပို့ကြောင်း သက်သေပြကာ
ပြန်လည်ရယူပြီးနောက် အပ်ဒိတ်အသစ်ကို လက်ခံရရှိသည်။ ဤသည်မှာ သတ်မှတ်ချက်တိကျသော
transport ပျောက်ဆုံးမှု စမ်းသပ်မှုဖြစ်ပြီး TCP ပျက်ကွက်မှု သို့မဟုတ် subprocess ပြန်စတင်မှု စမ်းသပ်မှု မဟုတ်ပါ။

ထုတ်လုပ်ရေးအတွက် ပြန်လည်ရယူမှု loop တစ်ခုသည် ချိတ်ဆက်မှုပြတ်တောက်မှုကို အသိပေးရမည်၊ ကန့်သတ်ထားသော
jitter ပါသည့် backoff ကို အသုံးပြုကာ ပယ်ဖျက်မှုကို လိုက်နာရမည်။ authentication သို့မဟုတ် authorization မအောင်မြင်မှုများကို တိတ်တဆိတ်
ထပ်မကြိုးစားပါနှင့်။ မျှဝေထားသော cache ကို ပြန်လည်အသုံးမပြုမီ authorization context ကို ပြန်လည်စစ်ဆေးပါ။
; [cache ခွဲခြားထားမှု](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
သည် reconnect လုပ်ပြီးနောက်တွင်လည်း ဆက်လက်သက်ဆိုင်သည်။

> [!TIP]
> ပြန်လည်ရယူပါ *ပြီးနောက်* stream အသစ်ကို အတည်ပြုလက်ခံပြီးမှ၊ အရင်မလုပ်ပါနှင့်။ သင်ပြန်လည်ရယူသည့်အချိန်နှင့် အတည်ပြုလက်ခံမှုကြားတွင် ပြုလုပ်သော ပြောင်းလဲမှုတစ်ခုကို
> မဟုတ်ပါက လွတ်သွားနိုင်သည်။

## server ကို နားလည်ပါ

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) သည် အဆင့်နိမ့် `Server` ကို အသုံးပြုသောကြောင့် ၎င်းသည်
နားထောင်မှု handler ကို ရည်ညွှန်းထားနိုင်သည်။

- `InMemorySubscriptionBus` လုပ်ငန်းစဉ်တစ်ခုတည်းအတွင်း event များကို သယ်ဆောင်သည်။ `add_task`
  ၎င်းပေါ်တွင် `ResourceUpdated(uri="board://tasks")` ကို ပြောင်းလဲပြီးနောက်
  board ကို ထုတ်လွှင့်သည်။
- `ListenHandler(bus)` သည် `subscriptions/listen`။ ၎င်းသည်
  acknowledgment ကို ပို့ပြီး stream တစ်ခုစီအလိုက် event များကို စစ်ထုတ်ကာ frame တစ်ခုစီတွင်
  subscription ID ကို ထည့်သွင်းပေးသည်။ `drain_subscriptions` ၎င်း၏ `close()` method ကို ခေါ်ပြီး
  stream အားလုံးကို စနစ်တကျ ပိတ်သိမ်းစေသော်လည်း ၎င်းတို့ပြီးဆုံးသည်အထိ မစောင့်ပါ။
- ဘုတ်ရလဒ်တွင် `ttlMs: 60000`။ ပေးပို့ရရှိသော အပ်ဒိတ်ဖြစ်ရပ်များက client ၏
  မိတ္တူကို သက်တမ်းမကုန်မီ ဖယ်ရှားပေးသော်လည်း လွတ်သွားသောဖြစ်ရပ်များကိုတော့ ထိုသို့မလုပ်နိုင်ပါ။ ပြန်လည်နားထောင်ပြီးနောက် အသစ်ပြန်ရယူပါ။

`MCPServer` သင့်အတွက် bus နှင့် handler တစ်ခုကို ဖန်တီးပေးသည်။ ပါဝင်သော tool တစ်ခုမှ publish လုပ်ပါ
`await ctx.notify_resource_updated(uri)` သို့မဟုတ်
`await ctx.notify_tools_changed()`။ `subscriptions=False` ကို ပိတ်ရန်
`subscriptions/listen` ။

ဘုတ်နှင့် bus ကို memory ထဲတွင် သိမ်းထားသည်။ ဥပမာ subprocess ကို ပြန်စတင်ပါက ၎င်း၏
လုပ်ဆောင်စရာများ ပျောက်သွားမည်။ server တစ်ခု
ပြန်စတင်ပြီးနောက် state ကို ပြန်လည်ရယူရန် လိုအပ်ပါက persistent application storage ကို အသုံးပြုပါ။ ပြန်လည်ချိတ်ဆက်ရုံဖြင့် ဒေတာကို အမြဲတမ်းသိမ်းဆည်းထားနိုင်မည်မဟုတ်ပါ။

Memory ထဲရှိ bus သည် တူညီသော process နှင့် ချိတ်ဆက်ထားသော client များထံသို့သာ ရောက်ရှိသည်။ သင်
load balancer တစ်ခုနောက်တွင် replica အများအပြားကို လုပ်ဆောင်ပါက `MCPServer` သို့မဟုတ်
`ListenHandler` တစ်ခုကို `SubscriptionBus` မျှဝေသုံးစွဲသော publish-subscribe
ဝန်ဆောင်မှုဖြင့် ပံ့ပိုးထားပြီး replica တိုင်းက ဖြစ်ရပ်တိုင်းကို မြင်နိုင်စေရန် လုပ်ဆောင်ပါ။

## လုပ်ဆောင်ပုံကို စစ်ဆေးပါ

မှ [`solution/python`](solution/python/README.md)တွင် ရှိသော စမ်းသပ်မှု ၁၄ ခုကို လုပ်ဆောင်ပါ
`test_subscriptions.py`။ ၎င်းတို့သည် အမှန်တကယ် SDK client များကို အသုံးပြုပြီး အောက်ပါတို့ကို စစ်ဆေးသည်-

- အတည်ပြုချက်တွင် subscription ID နှင့် တောင်းဆိုထားသော filter ပါဝင်သည်။
- အပ်ဒိတ်ဖြစ်ရပ်တစ်ခုက cache ထဲရှိ ဘုတ်ကို ဖယ်ရှားပေးသဖြင့် နောက်တစ်ကြိမ်ဖတ်သည့်အခါ server ကို ဆက်သွယ်ရသည်။
- subscription မရှိပါက cache ထဲရှိ ဘုတ်သည် TTL သက်တမ်းကုန်သည့်အထိ
  သို့မဟုတ် သင်ပြန်လည်ရယူသည့်အထိ ခေတ်မမီဘဲ ကျန်နေသည်။
- ဖြစ်ရပ်တစ်ခုသည် ၎င်း၏ filter နှင့် ကိုက်ညီသော stream များထံသို့သာ ရောက်ရှိသည်။
- သပ်ရပ်စွာပိတ်ခြင်းက loop ကို အမှားမရှိဘဲ အဆုံးသတ်စေသည်။ ဒုတိယအကြိမ် listen လုပ်သည့်အခါ ID အသစ်ရရှိပြီး
  ပြန်လည်ရယူပါက လွတ်သွားသော အပြောင်းအလဲကို ပြန်ရရှိသည်။
- Transport EOF ဖြစ်ပါက `SubscriptionLost`ကို ဖြစ်စေသည်။ client နှင့် transport အသစ်တစ်ခုက
  ID အသစ်ဖြင့် ပြန်လည် listen လုပ်ပြီး cache ထဲတွင် ရှိနေဆဲဖြစ်သော ဘုတ်ကို ပြန်လည်ရယူသည်။ လွတ်သွားသောဖြစ်ရပ်များကို ပြန်လည်ပေးပို့ခြင်း မရှိသော်လည်း
  နောက်ပိုင်း အပ်ဒိတ်များကို ပုံမှန်အတိုင်း လက်ခံရရှိသည်။
- မှ တိုးတက်မှုအချက်အလက်သည် `import_tasks` ခေါ်ဆိုမှု၏ progress token ကို သယ်ဆောင်ပြီး
  subscription ID မပါဝင်ပါ။ ၎င်း၏ အပြောင်းအလဲဖြစ်ရပ်သည် listen stream ပေါ်တွင် ရောက်ရှိလာသည်။
- ပြန်စာပျောက်ဆုံးပြီးနောက် ထပ်မံကြိုးစားရာတွင် JSON-RPC ID အသစ်ကို အသုံးပြုသည်။ operation key တစ်ခုရှိလျှင်
  ဘုတ်တွင် task တစ်ခုသာရှိပြီး wire ပေါ်တွင် အပ်ဒိတ်တစ်ခုသာ ပါရှိသည်။ key မရှိလျှင်
  ဘုတ်တွင် task နှစ်ခုရှိပြီး wire ပေါ်တွင် အပ်ဒိတ်နှစ်ခု ပါရှိသည်။
- trace စစ်ဆေးသည့်ကိရိယာသည် ဆက်စပ်မှုမရှိသော အပ်ဒိတ်တစ်ခု၊
  subscription ID သယ်ဆောင်သော progress တစ်ခုနှင့် `2025-11-25`.
- `add_task` ခေါင်းစဉ်အလွတ်ကို ပယ်ချပြီး စာလုံးရှစ်လုံးထက်တိုသော operation key ကိုလည်း
  ပယ်ချသည်။ `import_tasks` အလွတ် batch တစ်ခုကို ပယ်ချသည်။
- မှတ်တမ်းတင်ထားသော client သည် အစောပိုင်းတွင် ပြထားသော output ကို ထုတ်ပေးပြီး ၎င်း၏ မှတ်တမ်းတင်ထားသော
  stdio trace သည် စစ်ဆေးကိရိယာကို အောင်မြင်စွာ ဖြတ်သန်းသည်။

## ဤအရာက အစားထိုးပေးသည့်အရာများ

`subscriptions/listen` ကို အစားထိုးပေးသည် `resources/subscribe`,
`resources/unsubscribe`နှင့် သီးခြား HTTP GET event stream ကိုလည်း အစားထိုးပေးသည်။ HTTP တွင်
listen တောင်းဆိုမှုတိုင်းသည် ကိုယ်ပိုင် response stream တစ်ခုကို ရရှိပြီး client သည် ၎င်းကို
ပိတ်ခြင်းဖြင့် ပယ်ဖျက်သည်။ အစောပိုင်း protocol ဗားရှင်းတစ်ခုကို ညှိနှိုင်းအသုံးပြုထားသော connection တွင်
Python SDK သည် `ListenNotSupportedError` ကို ဖြစ်စေပြီး အဟောင်း
`subscribe_resource()` API ကို အသုံးပြုရန် ညွှန်ပြသည်။ ကြည့်ရန်
[2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
နှင့် [2026-07-28 တွင် ပြောင်းလဲခဲ့သည့်အရာများ](../../01-CoreConcepts/mcp-2026-07-28.md).

## ရင်းမြစ်အထောက်အထား

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`နှင့်
  `src/mcp/server/mcpserver/context.py`.
- Transport ပျောက်ဆုံးမှုအတွက် fixture တွင်
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

သို့ ပြန်သွားရန် [module သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->