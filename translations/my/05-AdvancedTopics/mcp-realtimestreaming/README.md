# MCP မှတစ်ဆင့် အချိန်နှင့်တစ်ပြေးညီ ဒေတာများကို လုပ်ဆောင်ပါ

> ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

လုပ်ဆောင်နိုင်သော ဥပမာများတွင် Python **3.13.17** နှင့် `mcp` **2.3.0** မှ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**အဆင့် ၅ · အဆင့်မြင့် · ခန့်မှန်းခြေ မိနစ် ၆၀–၁၂၀**, တပ်ဆင်ခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်း၊
နှင့် cloud ပံ့ပိုးမှုများ ပြင်ဆင်ခြင်း မပါဝင်ပါ။ [Module 09](../../09-CaseStudy/README.md)
ကို ပြီးမြောက်အောင်လုပ်ပြီး [ပြည်တွင်း စမ်းသပ်မှုပတ်ဝန်းကျင်](../README.md#run-and-validate).
တစ်ခုကို ပြင်ဆင်ပါ။ Broker ဆိုသည်မှာ အက်ပ်များအကြား event များကို လက်ခံပြီး ဖြန့်ဝေပေးသည့် ဝန်ဆောင်မှုတစ်ခုဖြစ်သည်။
Pulsar subscription တစ်ခုသည် consumer များက မက်ဆေ့ချ်များကို မည်သို့မျှဝေပြီး အတည်ပြုမည်ကို သတ်မှတ်ပေးသည်။
Server-sent event (SSE) များသည် server တစ်ခုက HTTP မှတစ်ဆင့် event များ ပေးပို့နိုင်သည့် နည်းလမ်းဖြစ်သည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- Broker ဒေတာစီးဆင်းမှုနှင့် MCP တုံ့ပြန်မှုစီးဆင်းမှုကို ခွဲခြားသိရှိပါ။
- တောင်းဆိုမှုတစ်ခုနှင့် သက်ဆိုင်သည့် တိုးတက်မှုအချက်အလက်ဖြင့် ကန့်သတ်ထားသော event အစုတစ်စုကို လုပ်ဆောင်ပါ။
- ဖိအားပြန်တုံ့ပြန်မှု၊ ပယ်ဖျက်ခြင်း၊ အစီအစဉ်ထိန်းသိမ်းခြင်းနှင့် ပြန်လည်ဖွင့်ခြင်းဆိုင်ရာ မူဝါဒများကို အသုံးချပါ။
- task handle၊ subscription နှင့် တောင်းဆိုမှုတိုးတက်မှုတို့အနက် တစ်ခုကို ရွေးချယ်ပြီး
  တစ်ခုစီ၏ ချို့ယွင်းမှုမှ ပြန်လည်ထူထောင်ပါ။
- Kafka/နှင့်

## Pulsar ပေါင်းစည်းမှုကို အပြန်အလှန်အသုံးပြုနိုင်သော MCP endpoint နောက်ကွယ်တွင် ဒီဇိုင်းဆွဲပါ။

ဥပမာကို `stream_observations` နှင့်
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)တွင် စတင်ပါ။ ၎င်းသည် စမ်းသပ်ဖန်တီးထားသော observation ၁ ခုမှ ၁၀ ခုအထိကို လုပ်ဆောင်ပြီး တစ်ခုစီအပြီးတွင် တိုးတက်မှုကို သတင်းပို့ကာ နောက်ဆုံး
ဖွဲ့စည်းပုံကျသော ရလဒ်ကို ပြန်ပေးသည်။ စမ်းသပ်ဖန်တီးထားသော တန်ဖိုးများသည် တိကျစွာ သတ်မှတ်ထားသော fixture များဖြစ်ပြီး
broker ချို့ယွင်းသည့်အခါ အသုံးပြုမည့်
ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အစားထိုးနည်းလမ်း မဟုတ်ပါ။

မှ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

စမ်းသပ်မှုသည် တရားဝင် SDK ကို အသုံးပြု၍ ခေါ်ဆိုပြီး observation အစီအစဉ်နှင့် တိုးတက်မှုအပ်ဒိတ် သုံးခုကို စစ်ဆေးကာ နောက်ဆုံး
ရလဒ်ကိုလည်း စစ်ဆေးသည်။ `resultType: "complete"`.
Client ရလဒ်ထဲတွင် အစီအစဉ်
တန်ဖိုးများ `0`, `1`ပါဝင်ပြီး `2`ဆိုသည့် observation သုံးခုပါသော ရလဒ်ကို ရှာပါ။ Python import မအောင်မြင်ပါက
module setup [မှ ပတ်ဝန်းကျင်ကို](../README.md#run-and-validate).
ဖွင့်ပါ။ [queue adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) သည် ကန့်သတ်ထားသော
မက်ဆေ့ချ်တစ်ခုစီပါ queue များနှင့် သတ်မှတ်နိုင်သော transport ရှင်းလင်းမှုကို ပြသသည်။

## မတူညီသော စီးဆင်းမှု သုံးမျိုး

| စီးဆင်းမှု | ရည်ရွယ်ချက် | သက်တမ်း |
| --- | --- | --- |
| Broker topic | တည်မြဲသော event များနှင့် checkpoint များ | MCP နှင့် သီးခြား |
| Tool တုံ့ပြန်မှု/တိုးတက်မှု | လုပ်ဆောင်ချက်တစ်ခုအတွက် လုပ်ဆောင်မှုကို သတင်းပို့ရန် | ထိုတောင်းဆိုမှု |
| `subscriptions/listen` | ရွေးချယ်ဖွင့်ထားသော အပြောင်းအလဲ အသိပေးချက်များ | POST စီးဆင်းမှုတစ်ခု |

ကျပန်း telemetry ကို MCP resource-change အသိပေးချက်များအဖြစ် မပို့ပါနှင့်၊
သို့မဟုတ် broker subscription အထွေထွေအဖြစ် tool တောင်းဆိုမှုကို အကန့်အသတ်မရှိ ဖွင့်မထားပါနှင့်။
အက်ပ်နှင့် သင့်လျော်သော ကန့်သတ်ထားသည့် query များ၊ snapshot များ သို့မဟုတ် server က ထုတ်ပေးသည့် cursor handle များကို ဖော်ထုတ်ပါ။
Handle များသည် သက်တမ်းကုန်နိုင်ရမည်၊ ပြန်လည်ရုပ်သိမ်းနိုင်ရမည်၊ အသုံးပြုမှုတိုင်းတွင် ခွင့်ပြုချက် စစ်ဆေးရမည်။

MCP တွင် ချိတ်ဆက်မှုတစ်ခုလုံးအတွက် initialization သို့မဟုတ် protocol session မရှိပါ။
တုံ့ပြန်မှုစီးဆင်းမှု ပြတ်တောက်ပါက ဆောင်ရွက်ဆဲတောင်းဆိုမှု ပျောက်ဆုံးသွားသည်။ လက်ရှိ Streamable HTTP သည် SSE event ID သို့မဟုတ်
မှတစ်ဆင့် ပြန်လည်စတင်ခြင်း မပြုနိုင်ပါ။ `Last-Event-ID`အက်ပ် cursor တစ်ခုက
ရည်ရွယ်ချက်ရှိရှိ ပြန်လည်ဖွင့်ခြင်းကို ပံ့ပိုးနိုင်သော်လည်း transport ကို ပြန်လည်ဆက်လက်နိုင်ခြင်း မဟုတ်ပါ။

## နောက်မှ ထပ်မေးပါ၊ ပြောင်းလဲသည့်အခါ ပြောပြပါ၊ သို့မဟုတ် အခြေအနေကို ပြောပြပါ

Client တစ်ခုက အဖြေကိုသာ စောင့်နေရုံဖြင့် မဖြစ်နိုင်သည့်အခါ၊ ၎င်းက မေးခွန်း သုံးမျိုးအနက် တစ်ခုကို မေးနေခြင်းဖြစ်သည်။
MCP 2026-07-28 သည် မေးခွန်းတစ်ခုစီကို မတူညီသော ယန္တရားတစ်ခုစီဖြင့် ဖြေရှင်းပြီး၊
ယန္တရားတစ်ခုစီတွင် ချို့ယွင်းပုံလည်း မတူပါ။ ရွေးချယ်ရာတွင်
“streaming” ဟူသောစကားလုံးကိုမဟုတ်ဘဲ မေးနေသည့်မေးခွန်းကို အခြေခံပါ-

| ပုံစံ | MCP ယန္တရား | အသုံးပြုသည့် စီးဆင်းမှု | မည်သူက စတင်သနည်း | ချို့ယွင်းသည့်အခါ ဘာဖြစ်သနည်း | Client က နောက်တစ်ဆင့် ဘာလုပ်သနည်း | လက်တွေ့ခန်း |
| --- | --- | --- | --- | --- | --- | --- |
| **နောက်မှ ထပ်မေးပါ** | Tasks extension ဖြစ်ပြီး `io.modelcontextprotocol/tasks`၎င်းသည် ရွေးချယ်ဖွင့်သုံးရသော Beta extension ဖြစ်ပြီး core protocol ၏ အစိတ်အပိုင်း မဟုတ်ပါ။ ခေါ်ဆိုမှုတစ်ခုက task handle ကို ပြန်ပေးပြီးနောက် `tasks/get`, `tasks/update`နှင့် `tasks/cancel`. | အသုံးပြုရသည်။ ဖွင့်ထားသည့် စီးဆင်းမှု မရှိပါ။ Poll တစ်ခုစီသည် ကိုယ်ပိုင်တုံ့ပြန်မှုရှိသော တိုတောင်းသည့် တောင်းဆိုမှုဖြစ်သည်။ | Client က extension ကို ကြေညာသည်။ တောင်းဆိုမှုတစ်ခုစီအတွက် handle ပြန်ပေးမပေးကို server က ဆုံးဖြတ်သည်။ | အခြားခေါ်ဆိုသူ၏ `tasks/get` သည် `-32602`ကို ရရှိသည်။ `tasks/cancel` သည် task ဆက်လက် `working`. | လုပ်ဆောင်နေစဉ် အသိအမှတ်ပြုခံရသည်။ `pollIntervalMs` Task သည် နောက်ဆုံးအခြေအနေသို့ ရောက်သည်အထိ task ID ကို တည်မြဲသော သိုလှောင်မှုတွင် သိမ်းထားပြီး | [အချိန်ခြား၍ poll လုပ်ပါ။](../mcp-tasks/README.md#run-the-lab) |
| **Tasks လက်တွေ့ခန်း** | Catalog ပြောင်းလဲသည့်အခါ ပြောပြပါ `subscriptions/listen`Core `toolsListChanged` ဖြစ်ပြီး `resourceSubscriptions`သို့မဟုတ် | ကဲ့သို့သော filter များ၊ အသိအမှတ်ပြုတုံ့ပြန်ချက်တစ်ခုနှင့် subscription ID ဖြင့် အမှတ်အသားပြုထားသော အသိပေးချက်များ ပါဝင်သည်။ | Listen တောင်းဆိုမှု၏ ရေရှည်ဖွင့်ထားသော ကိုယ်ပိုင်တုံ့ပြန်မှုစီးဆင်းမှု။ | Client က လိုချင်သည့် အသိပေးချက်အမျိုးအစားများကို အမည်ပေးခြင်းဖြင့် စတင်သည်။ `subscriptions/listen` စီးဆင်းမှုသည် | ရလဒ်မပါဘဲ အဆုံးသတ်သွားသည်။ ၎င်းရပ်နေစဉ် ဖြစ်ပေါ်ခဲ့သည့် အပြောင်းအလဲကို ပြန်လည်မပို့ပါ။ | [တောင်းဆိုမှု ID အသစ်ဖြင့် ထပ်မံနားထောင်ပါ၊ အသိအမှတ်ပြုချက်အသစ်ကို စောင့်ပါ၊ ထို့နောက် မိမိအပေါ် မူတည်နေသည့် အရာကို ပြန်လည်ဖတ်ပါ။](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Subscriptions လက်တွေ့ခန်း** | ဤတောင်းဆိုမှု အခြေအနေကို ပြောပြပါ `notifications/progress`Core `progressToken` ဖြစ်ပြီး `_meta`. | တောင်းဆိုမှုက | ပို့ထားသည့် `progressToken`ဖြင့် ကိုက်ညီသတ်မှတ်သည်။ | တစ်ခုတည်းသော တောင်းဆိုမှု၏ တုံ့ပြန်မှုစီးဆင်းမှု။ | Client က | [တစ်ခု ပို့ခြင်းဖြင့် စတင်သည်။ သတင်းပို့မပို့ကို server က ရွေးချယ်သည်။](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

တိုးတက်မှုသည် ၂ ခုအနက် ၂ ခုအထိ ရောက်ပြီးနောက် အဖြေ ပျောက်ဆုံးသွားသည်။ စီးဆင်းမှုကို ပြန်လည်စတင်ပေးခြင်း သို့မဟုတ် အဖြေကို ပြန်ပို့ပေးခြင်း မရှိပါ။
ရလဒ်ကို သိရန် ပြန်ဖတ်ပါ၊ သို့မဟုတ် တောင်းဆိုမှု ID အသစ်ဖြင့် တောင်းဆိုမှုအသစ် ပို့ပါ။ ရေးသားသည့်လုပ်ဆောင်ချက်နှင့်အတူ operation key ကို ပို့ပါ။
Subscriptions လက်တွေ့ခန်း၊ ခေါ်ဆိုမှုစီးဆင်းမှု `subscriptionId` ၎င်းတို့ကို အတူတကွ အသုံးပြုနိုင်သည်။ Subscriptions လက်တွေ့ခန်းတွင် listen စီးဆင်းမှုကို ဖွင့်ထားစဉ် တိုးတက်မှုသတင်းပို့သော tool တစ်ခုကို ခေါ်ဆိုပြီး၊ client က နှစ်ခုကို `progressToken`.

### နှင့်

ခွဲခြားသတ်မှတ်သည်။
Trace များကို ဖမ်းယူစစ်ဆေးပါ [capture_tracesအောက်ပါ ချို့ယွင်းမှု trace တစ်ခုစီသည် လက်တွေ့ခန်းများ၏ ကိုယ်ပိုင် server code ကို အမှန်တကယ် လုပ်ဆောင်ရာမှ ရရှိလာခြင်းဖြစ်ပြီး](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) လက်ဖြင့်ရေးထားသော ဥပမာ မဟုတ်ပါ။
.py
သည် အခြေအနေတစ်ခုစီကို သီးခြား Python process တစ်ခုတွင် လုပ်ဆောင်ပြီး မက်ဆေ့ချ်တိုင်းကို မှတ်တမ်းတင်ကာ ချို့ယွင်းမှုတစ်ခု ထည့်သွင်းသည်။ `05-AdvancedTopics/mcp-realtimestreaming/traces`မှ

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ကို လုပ်ဆောင်ပါ။
၎င်းသည် လက်တွေ့ခန်းနှစ်ခုစလုံးကို ပြန်လုပ်ဆောင်ပြီး အသစ်ဖမ်းယူထားသည့် မှတ်တမ်းကို သိမ်းဆည်းထားသော `Checked 3 fixtures: a fresh capture of each lab matches.`
fixture များနှင့် နှိုင်းယှဉ်သည်။ ၎င်းက `--check` ကို ပုံနှိပ်ထုတ်ပေးသည်။
[test_tracesလက်တွေ့ခန်းတစ်ခု ပြောင်းလဲပြီးနောက် fixture များကို ပြန်ရေးရန်](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) မပါဘဲ script ကို လုပ်ဆောင်ပါ။
.py `Ran 19 tests` သည် သိမ်းဆည်းထားသော fixture များကိုသာ ဖတ်သောကြောင့် `OK`ကွန်ရက် မလိုအပ်ပါ။ ၎င်းသည်
နှင့်
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ဖြင့် အဆုံးသတ်ပြီး စမ်းသပ်မှုတစ်ခုစီကို စစ်ဆေးသည့် အဆိုအမည်ဖြင့် သတ်မှတ်ထားသည်။ ဥပမာ

- `->` အောက်ပါအတိုင်းဖြစ်သည်။ `<-` ကောက်နုတ်ချက်တစ်ခုစီကို မက်ဆေ့ချ်တစ်ခုလျှင် တစ်ကြောင်းတည်းအဖြစ် ချုံ့ထားသည်- `XX` သည် client မှ server သို့၊
  သည် server မှ client သို့၊
- `#` နှင့်
- သည် စမ်းသပ်မှု relay က ပို့ချခြင်းမပြုခဲ့သော server မက်ဆေ့ချ်ဖြစ်သည်။ `jsonrpc`လိုင်းများက client အက်ပ်မြင်ခဲ့သည့်အရာ သို့မဟုတ် လက်တွေ့ခန်း လုပ်ဆောင်ခဲ့သည့် အဆင့်ကို ပြသသည်။ `_meta` (ကောက်နုတ်ချက်များတွင်
  တစ်ခုစီအတွက် protocol version၊)client အချက်အလက်နှင့် စွမ်းဆောင်ရည်ကြေညာချက်များ၊
  `isError: false`cache အရိပ်အမြွက်များ၊ TTL များ၊ task timestamp များ၊ `type`content `uri` များနှင့် resource ၏ `mimeType` တို့ကို ချန်လှပ်ထားသည်။
  read ရလဒ်များထဲရှိ `server/discover` နှင့် `tools/list`
  ဖလှယ်မှုများကိုလည်း ချန်လှပ်ထားသည်။ ၎င်းတို့တွင် `progressToken` နှင့် subscription ID ကို ထည့်သွင်းထားသည်။ Fixture များ
  တွင် မက်ဆေ့ချ်တိုင်း ပါဝင်ပြီး `test_readme_excerpts_come_from_the_fixtures`
  က ကောက်နုတ်ချက်ရှိ စာကြောင်းတိုင်းကို ၎င်းတို့နှင့် တိုက်စစ်သည်။

### ချို့ယွင်းမှု trace- နောက်မှ ထပ်မေးပါ

ရင်းမြစ်- [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ကို [Python Tasks လက်တွေ့ခန်း](../mcp-tasks/solution/python/README.md)
မှတ်ဉာဏ်အတွင်းရှိ Streamable HTTP မှတစ်ဆင့် ဖမ်းယူထားသည်။ `->` တစ်ခုစီနှင့် `<-` တွဲဖက်မှုသည် POST တစ်ခုနှင့် ၎င်း၏
HTTP တုံ့ပြန်မှုတစ်ခုဖြစ်သည်။ Alice နှင့် Bob သည် ကိုယ်ပိုင် bearer token ရှိသော သီးခြား client များဖြစ်သဖြင့်၊ တစ်ဦးစီသည် တောင်းဆိုမှု ID 1 မှ စတင်ပြီး
က ကျပန်း task ID ကို အစားထိုးကာ fixture တွင် `server/discover`. `<taskId>`
header ကို မှတ်တမ်းတင်ခြင်း မရှိပါ။ `Authorization`
ရလဒ်က ပြသသည်မှာ

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**task handle တစ်ခုသည် အထောက်အထား မဟုတ်သကဲ့သို့ cancel:** အသိအမှတ်ပြုချက်သည် လုပ်ဆောင်မှု၏ အဆုံးလည်း မဟုတ်ပါ။ Bob ကို ငြင်းပယ်လိုက်ပြီး Alice ၏ task သည်
နောက်ပိုင်း poll တစ်ခုက
ကို ပြသသည်အထိ `working` အခြေအနေတွင် ရှိနေသည်။ `cancelled`.

တစ်ခုတွင် `tasks/get` တုံ့ပြန်မှု၌ `resultType: "complete"` က တုံ့ပြန်မှုကိုယ်တိုင်ကို ဖော်ပြပြီး
နှင့် `status` က task ကို ဖော်ပြသည်။ ဤစည်းမျဉ်းများသည်
[Tasks သတ်မှတ်ချက်](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [မှ လာခြင်းဖြစ်သည်။](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  Task ပယ်ဖျက်ခြင်း **“အောင်မြင်ပါက server သည်** MUST
  တောင်းဆိုမှုကို ရလဒ်အလွတ်ဖြင့် အသိအမှတ်ပြုရမည်။” Task ၏ မြင်နိုင်သော အခြေအနေသည် "**MAY** ဆက်လက်တည်ရှိနိုင်သည် `working` (သို့မဟုတ်
  အခြား နောက်ဆုံးမဟုတ်သည့် အခြေအနေတစ်ခုအဖြစ်) အသိအမှတ်ပြုချက်ပေးပြီးနောက်။” “ပယ်ဖျက်ခြင်းသည်
  **ပူးပေါင်းဆောင်ရွက်မှု**: ဖြစ်သည်။ တောင်းဆိုမှုက ရည်ရွယ်ချက်ကို အချက်ပြပြီး server က
  လိုက်နာမလား၊ မည်သည့်အချိန်တွင် လိုက်နာမလဲကို ဆုံးဖြတ်သည်။”
- [လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “Server များသည် **MUST** task နှင့် သက်ဆိုင်သော တောင်းဆိုမှုတိုင်းတွင် authentication နှင့် authorization စစ်ဆေးမှုများ ပြုလုပ်ရမည်၊
  သို့မှသာ client သည်
  task ကို ဝင်ရောက်အသုံးပြုရန် ခွင့်ပြုချက်ရှိကြောင်း သေချာစေနိုင်မည်။”
- [Task polling](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “Client များသည် **SHOULD** ပျက်ကျခြင်း သို့မဟုတ် ပြန်လည်စတင်ခြင်းပြီးနောက် polling
  ဆက်လုပ်နိုင်ရန် task ID များကို တည်မြဲသော သိုလှောင်မှုတွင် သိမ်းဆည်းထားသင့်သည်။”

“မမှန်ကန်သော သို့မဟုတ် မရှိတော့သော `taskId`” အတွက် သတ်မှတ်ချက်၏
[protocol အမှားများတွင်](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
“Server များသည် **MUST** ဤအမှားကို `tasks/get`ပြန်ပေးရမည်” ဟု ဆိုထားပြီး၊ ဆိုလိုသည်မှာ `-32602`ဖြစ်သည်။
သတ်မှတ်ချက်တွင် အခြားခေါ်ဆိုသူ၏ task ဖြစ်သည့်အခါ အမှားတစ်ခုကို သတ်မှတ်မထားပါ။ အလားတူ
`-32602` ကို ပြန်ပေးခြင်းသည် လက်တွေ့ခန်း၏
[လုပ်ထုံးလုပ်နည်းဖြစ်သောကြောင့်](../mcp-tasks/README.md#practice-in-this-lab)ခေါ်ဆိုသူတစ်ဦးက အခြားသူ၏ task ရှိမရှိကို မသိနိုင်ပါ။ သတ်မှတ်ချက်ကလည်း client တစ်ခုအား
ကို ခေါ်ပြီးသည်နှင့် polling ရပ်ရန် ခွင့်ပြုထားသည်။ ရလဒ်သည် သင့်အတွက် အရေးကြီးပါက
ကို ဆက်လုပ်ပါ၊ အလုပ်သည် `tasks/cancel`အဖြစ် ဆက်လက်ပြီးမြောက်နိုင်သည်။
ချို့ယွင်းမှု trace- Catalog ပြောင်းလဲသည့်အခါ ပြောပြပါ `completed`.

### ရင်းမြစ်-

subscriptions-catalog-changes.json
[ကို](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
Subscriptions လက်တွေ့ခန်း [မှတ်ဉာဏ်အတွင်းရှိ တရားဝင် SDK stream များမှ ဖမ်းယူထားပြီး၊ ၎င်းတို့တွင်](../../03-GettingStarted/19-subscriptions/README.md)
stdio
နှင့် တူညီသော မက်ဆေ့ချ်များ ပါဝင်သည်။ `A`, `writer`တို့နှင့် `B` တို့သည် server တစ်ခုတည်းနှင့်
board တစ်ခုကို ချိတ်ဆက်ထားသည့် client ချိတ်ဆက်မှု သုံးခုဖြစ်သည်။ တောင်းဆိုမှု ID များသည် SDK ကိုယ်တိုင် သတ်မှတ်ပေးထားခြင်းဖြစ်ပြီး မည်သည့်အရာကိုမျှ ဖုံးကွယ်ထားခြင်း မရှိပါ။

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**ရလဒ်က ပြသသည်မှာ:** listen စီးဆင်းမှုအသစ်သည် ID အသစ်နှင့် အသိအမှတ်ပြုချက်အသစ်ကို ရရှိသော်လည်း လွတ်သွားသော အပြောင်းအလဲကို မရရှိပါ။ Client သည်
ကို board ကို ပြန်ဖတ်ခြင်းမှသာ သိရှိပြီး၊ board သည်
`Missed during disconnect` ပြန်လည်ပြင်ဆင်မှု 0 မှ ပြင်ဆင်မှု 1 သို့ ရွေ့သွားသည်။
ဤစည်းမျဉ်းများသည်

Subscriptions
[စာမျက်နှာမှ လာခြင်းဖြစ်သည်-](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
အသိအမှတ်ပြုခြင်း

- [“Server သည်](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  MUST **subscription ID ပါဝင်သည့်** ၏ ပထမဆုံး မက်ဆေ့ချ်အဖြစ် `notifications/subscriptions/acknowledged` ကို ပို့ရမည်၊
  အောက်တွင် `_meta` ဖြင့်။
  `io.modelcontextprotocol/subscriptionId`".
- [ပုံမှန်ပိတ်သိမ်းခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ပြီးဆုံးမှုရလဒ်မပါဘဲ ပိတ်သွားသော transport တစ်ခုသည် “မမျှော်လင့်ထားသော ချိတ်ဆက်မှုပြတ်တောက်မှုကို ညွှန်ပြပြီး၊ client က
  ကို **MAY** ပြန်လည်ချိတ်ဆက်ရန် လှုံ့ဆော်ချက်အဖြစ် သတ်မှတ်နိုင်သည်။” stdio တွင် “client သည်
  ကို **MUST** subscription များကို `subscriptions/listen` ပြန်လည်တည်ဆောက်ရန်
  ပြန်ပို့ရမည် — server သည် ပြန်လည်ချိတ်ဆက်မှုများအကြား subscription အခြေအနေကို မထိန်းသိမ်းထားပါ။”
  စီးဆင်းမှုအသစ်တွင် လွတ်သွားသော အပြောင်းအလဲကို ပြန်လည်ပို့ပေးခြင်းမရှိသောကြောင့် အသိအမှတ်ပြုချက်အသစ်ရပြီးနောက် ပြန်ဖတ်ခြင်းဖြင့် client က အမီလိုက်နိုင်သည်။ လက်တွေ့ခန်းသည် resource တစ်ခု၏ အပ်ဒိတ်များကို subscribe လုပ်ထားသည်။

နှင့်
filter များသည် listen စီးဆင်းမှု၊ အသိအမှတ်ပြုချက်နှင့် ပြန်လည်ရယူမှုတို့ကို တူညီစွာ အသုံးပြုသော်လည်း ဤ trace တွင် ၎င်းတို့ကို စမ်းသပ်ထားခြင်း မရှိပါ။
ချို့ယွင်းမှု trace- ဤတောင်းဆိုမှု အခြေအနေကို ပြောပြပါ `toolsListChanged`, `promptsListChanged`ရင်းမြစ်-
`resourcesListChanged` progress-request-status.json
ကို Subscriptions လက်တွေ့ခန်း၏

### နှင့်

tools များမှတစ်ဆင့် တူညီသော မှတ်ဉာဏ်အတွင်းရှိ stream များပေါ်တွင် ဖမ်းယူထားသည်။ ချိတ်ဆက်မှု [တွင် listen စီးဆင်းမှု](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ဖွင့်ထားပြီးသားဖြစ်သည်။ Relay သည် တုံ့ပြန်မှုနှစ်ခုကို ပို့ချသည်- `import_tasks` တိုးတက်မှုအသိပေးချက်နှစ်ခုလုံးအပြီးရှိ `add_task` ရလဒ်နှင့် key ပါသော
တောင်းဆိုမှုကို ပြန်ကြားသည့် တုံ့ပြန်ချက်။ SDK ၏ `C` တစ်စက္ကန့် timeout သည်
`listen-1` ကို အစီရင်ခံသည်။ `import_tasks` ရလဒ်က ပြသသည်မှာ
တိုးတက်မှုသည် ၂ ခုအနက် ၂ ခုအထိ ရောက်ခဲ့သော်လည်း အဖြေ မရောက်လာခဲ့သောကြောင့် `add_task`.
အရာကို ပြသသည်။ `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ရလဒ်က ပြသသည်မှာ:** တိုးတက်မှုသည် ၂ ခုအနက် ၂ ခုအထိ ရောက်ခဲ့သော်လည်း အဖြေ မရောက်လာခဲ့သောကြောင့်
တိုးတက်မှုအကြောင်းကြားချက်က အလုပ်လုပ်နေကြောင်းကိုသာ client ကို ပြောပြခဲ့ပြီး၊ ဘယ်လိုပြီးဆုံးသွားကြောင်းကို မပြောပြခဲ့ပါ။ client က
ဖတ်ရှုခြင်းဖြင့် import ၏ရလဒ်ကို သိရှိပြီး၊ အရေးအသားကို request အသစ်အဖြစ် ပြန်လည်ကြိုးစားသည်
(ID 4 ဖြင့်ဖြစ်ပြီး 3 မဟုတ်ပါ) server က တူညီသော operation key ဖြင့် ထပ်မံလုပ်ဆောင်မည်မဟုတ်ပါ
။

ဤစည်းမျဉ်းများသည် သတ်မှတ်ချက်မှ ဆင်းသက်လာသည်-

- [Changelog၊ အဓိကပြောင်းလဲမှု 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ကဲ့သို့သော request တစ်ခုနှင့်သက်ဆိုင်သည့် အသိပေးချက်များသည် `notifications/progress` နှင့်
  `notifications/message` တို့သည် သက်ဆိုင်ရာ
  request ၏ response stream ပေါ်တွင် ဆက်လက်စီးဆင်းရမည်ဖြစ်ပြီး၊ ၎င်းတို့နှင့်မသက်ဆိုင်သော `subscriptions/listen` stream ပေါ်တွင် မဟုတ်ပါ"။
- [Changelog၊ အဓိကပြောင်းလဲမှု 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "response stream ပျက်သွားပါက လုပ်ဆောင်ဆဲ request ပျောက်ဆုံးသွားမည်ဖြစ်သည်။ client များသည် **မဖြစ်မနေ**
  request ID အသစ်ဖြင့် request အသစ်တစ်ခုအဖြစ် ပြန်လည်ပေးပို့ရမည်"။
- [တိုးတက်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "တိုးတက်မှုအသိပေးချက်များသည် **မဖြစ်မနေ** ပြီးဆုံးပြီးနောက် ရပ်တန့်ရမည်"။
- [ပယ်ဖျက်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio တွင် "client သည် **မဖြစ်မနေ** request ID ကို ကိုးကားထားသော အသိပေးချက်တစ်ခုကို ပေးပို့ရမည်"။ Streamable HTTP တွင် " `notifications/cancelled`
  SSE response stream ကို ပိတ်ခြင်းသည် ပယ်ဖျက်ခြင်းအချက်ပြဖြစ်သည်"။
  ။

ဤ memory အတွင်းရှိ stream များတွင်လည်း stdio ကဲ့သို့ listen အပ်ဒိတ်နှင့် တိုးတက်မှုအသိပေးချက်တို့သည်
ချန်နယ်တစ်ခုတည်းကို မျှဝေသုံးစွဲသည်။ `subscriptionId` နှင့် `progressToken` ၎င်းတို့ကို သီးခြားထားသည်။
Streamable HTTP တွင် တိုးတက်မှုအသိပေးချက်သည် `tools/call` POST ၏ ကိုယ်ပိုင် SSE
response stream ပေါ်တွင် စီးဆင်းမည်ဖြစ်သည်။ `-32001` သည် Python SDK ၏ timeout ကုဒ်ဖြစ်ပြီး သတ်မှတ်ချက်အမှား မဟုတ်ပါ-
changelog တွင် `-32000` မှ `-32019` implementation-defined အဖြစ် သတ်မှတ်ထားသည်။
`operation_key` argument သည် ဓာတ်ခွဲခန်း၏ အင်ဂျင်နီယာကျင့်သုံးမှုဖြစ်ပြီး protocol
လုပ်ဆောင်ချက် မဟုတ်ပါ။ ကြည့်ရန် [ယုံကြည်စိတ်ချရမှု အထောက်အကူစနစ်များ](../../08-BestPractices/reliability-sidecars/README.md).

## Kafka သို့မဟုတ် Pulsar ကို tool နောက်ကွယ်တွင် ချိတ်ဆက်ခြင်း

ပုံမှန် MCP server ကို အများပြည်သူသုံး interface အဖြစ် ထားရှိပြီး broker
consumer ကို အတွင်းပိုင်းတွင် အသုံးပြုပါ။ Kafka အတွက် topic/partition ခွင့်ပြုချက်၊
consumer-group ပိုင်ဆိုင်မှု၊ offset commit များနှင့် ထပ်နေသည့်အရာများကို ကိုင်တွယ်ပုံတို့ကို သတ်မှတ်ပါ။ Pulsar အတွက်
subscription အမျိုးအစား၊ acknowledgement များ၊ negative acknowledgement များနှင့်
ပြန်လည်ပေးပို့မှုမူဝါဒတို့ကို သတ်မှတ်ပါ။ ခွင့်ပြုစာရင်းမှ ရှောင်ထွက်ရန် model က ပေးသည့် topic သို့မဟုတ် subscription ကို
အသုံးမပြုပါနှင့်။

အတွင်းပိုင်း queue များကို ကန့်သတ်ထားပြီး အကန့်အသတ်မရှိ memory အသုံးပြုခြင်းအစား backpressure ကို အသုံးပြုပါ။
deadline နှင့် ပယ်ဖျက်ခြင်းကို ဆက်လက်လွှဲပြောင်းပေးပြီး lifecycle
cleanup လုပ်စဉ် consumer များကို ပိတ်ပါ။ လက်ခံရရှိကြောင်း အတည်ပြုခြင်းကို အောင်မြင်စွာလုပ်ဆောင်ပြီးကြောင်း အတည်ပြုခြင်းမှ ခွဲထားပါ။
သင့် application ၏ မပြောင်းလဲရမည့်စည်းမျဉ်း ပြည့်မီပြီးမှသာ လုံခြုံသော checkpoint ကို မှတ်တမ်းတင်ပါ။
MCP နှင့် broker နှစ်ခုစလုံးက side effect ကို အလိုအလျောက် exactly-once ဖြစ်စေမည်မဟုတ်ပါ။

IoT အတွက် event time ကို အသုံးပြုပြီး နောက်ကျမှရောက်လာသော ဖတ်ရှုချက်များကို လက်ခံနိုင်အောင် စီမံပါ။ ငွေကြေး သို့မဟုတ် လုပ်ငန်းဆိုင်ရာ
ဆုံးဖြတ်ချက်များအတွက် latency နည်းခြင်းကို မှန်ကန်မှုနှင့် မတူညီသည်ဟု မယူဆပါနှင့်။ ဒေတာဟောင်းခြင်းနှင့်
အစဉ်လိုက်မဟုတ်ခြင်းဆိုင်ရာ မူဝါဒများကို သတ်မှတ်ပါ။ analytics အတွက် replay/နှင့် backfill လုပ်ငန်းများကို
အပြန်အလှန်တုံ့ပြန်မှုရှိသော request များမှ ခွဲထားပြီး မျှဝေသုံးစွဲသည့် quota များကို ကာကွယ်ပါ။

## ကန့်သတ်ချက်များကို စမ်းသပ်ပြီး သက်သေပြခြင်း

synthetic observation ထုတ်လုပ်သည့်စနစ်ကို သင်ထိန်းချုပ်ထားသော broker ဖြင့် အစားထိုးပြီး၊
ကန့်သတ်ထားသည့် tool interface ကို ဆက်လက်ထားရှိပါ။ ထပ်နေသောနှင့် အစဉ်လိုက်မဟုတ်သော event များ၊ consumer
ပျက်ကွက်မှု၊ သက်တမ်းကုန်သွားသော cursor၊ ပယ်ဖျက်ခြင်းနှင့် အတွင်းပိုင်း queue ပြည့်နေခြင်းတို့ကို စမ်းသပ်ပါ။
request latency အပြင် event တစ်ခုလုံး၏ သက်တမ်းကိုလည်း တိုင်းတာပါ။

ဒေသတွင်း ဥပမာသည် MCP နယ်နိမိတ်ကို စမ်းသပ်ပေးသော်လည်း တိုက်ရိုက်
Kafka/Pulsar ချိတ်ဆက်မှု၊ တာရှည်ခံ replay၊ cloud ဖြန့်ချိမှု၊ throughput သို့မဟုတ်
ပြည့်စုံသော event-processing ပလက်ဖောင်းကို သက်သေမပြပါ။ ထိုအရာများကို provision လုပ်ထားသော broker များဖြင့် စမ်းသပ်ပါ။

ပျက်ကွက်မှု trace များတွင် memory အတွင်းရှိ transport များနှင့် fake clock ကို အသုံးပြုထားသည်။ ၎င်းတို့က
တကယ့် network ပြတ်တောက်မှု၊ Streamable HTTP response stream သည် တိုးတက်မှုအသိပေးချက်ပို့နေစဉ်
တစ်ဝက်တစ်ပျက် ပြတ်တောက်မှု သို့မဟုတ် C# Tasks ဓာတ်ခွဲခန်းကို မပြသပါ။

## စစ်ဆေးပြီး ပြန်လည်သုံးသပ်ခြင်း

tool call တစ်ခုမှလာသော တိုးတက်မှု stream သည် တာရှည်ခံသော broker subscription လား။
မဟုတ်ပါ။ ၎င်းသည် ထို request နှင့်သက်ဆိုင်သည်။ တာရှည်ခံ replay နှင့် checkpoint များသည် သီးခြား
application နှင့် broker ဆိုင်ရာကိစ္စများဖြစ်သည်။ ဒေသတွင်း ဥပမာသည် ကန့်သတ်ထားသော
synthetic batch ကို လုပ်ဆောင်ခြင်းဖြစ်ပြီး တိုက်ရိုက် event များ မဟုတ်ပါ။

server က သင့် `tasks/cancel`ကို အတည်ပြုပြီးပြီ။ အလုပ်ရပ်သွားပြီလား။
မလိုအပ်ပါ။ ပယ်ဖျက်ခြင်းသည် ပူးပေါင်းဆောင်ရွက်မှုပေါ် မူတည်သဖြင့် ရလဒ်
အရေးကြီးပါက ဆက်လက်စစ်ဆေးပါ။ သင်၏ listen stream ပြတ်တောက်ပါက listen ပြန်လုပ်ပြီး ထပ်ဖတ်ပါ။ stream အသစ်သည် သင်လွတ်သွားသည့်အရာများကို
ပြန်မပို့ပေးပါ။

## နောက်တစ်ဆင့်

**ယခင်:** [ဝဘ်ရှာဖွေမှု](../web-search-mcp/README.md) ·
**နောက်တစ်ခု:** [အချိန်နှင့်တစ်ပြေးညီ ဝဘ်ရှာဖွေမှု](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->