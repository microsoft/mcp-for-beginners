# တကယ့် replica နှစ်ခုတွင် တူညီသော call ကို လုပ်ဆောင်ပါ

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤရွေးချယ်သင်ခန်းစာသည် [lab 10, deployment strategies](../README.md)ကို ဆက်လက်တိုးချဲ့ထားသည်။ သင်သည်
MCP server နှစ်ခုကို သီးခြား operating-system process များအဖြစ် စတင်ပြီး၊ ၎င်းတို့ရှေ့တွင် round-robin proxy တစ်ခုကို ထားကာ
shared store တစ်ခုတည်းကို အသုံးပြုစေမည်။ ထို့နောက် တစ်ခုကို ရည်ရွယ်ချက်ရှိရှိ
ပျက်စီးစေပြီး သင့် caller က သတိမထားမိကြောင်း စစ်ဆေးပါ။

ဝန်ထမ်းနှစ်ဦးနှင့် အင်္ကျီချိတ်တန်းတစ်ခုရှိသော အင်္ကျီအပ်သိမ်းဌာနတစ်ခုဟု စိတ်ကူးကြည့်ပါ။ သင့်လက်မှတ်နံပါတ်သည်
ဝန်ထမ်းတစ်ဦး၏ မှတ်ဉာဏ်ထဲတွင်မဟုတ်ဘဲ အင်္ကျီချိတ်တန်းပေါ်တွင် ရှိသောကြောင့် ဝန်ထမ်းနှစ်ဦးထဲမှ မည်သူမဆို သင့်
အင်္ကျီကို ယူပေးနိုင်သည်။ ဝန်ထမ်းကတော့ လက်မှတ်သည် သင့်ဟာဖြစ်ကြောင်း စစ်ဆေးဆဲဖြစ်သည်။ ဝန်ထမ်းတစ်ဦး
နားချိန်ယူသွားလျှင် အခြားတစ်ဦးက ထိုအင်္ကျီချိတ်တန်းကိုပင် အသုံးပြုပြီး ဆက်လုပ်နိုင်သည်။

စက်တွင်းပိုင်းအတွက် ၄၅–၆၀ မိနစ်ခန့် အချိန်ပေးပါ။ Azure အပိုင်းမှာ ရွေးချယ်နိုင်သည်။

## သင်လေ့လာရမည့်အရာများ

- 2026-07-28 server တစ်ခုတွင် session affinity မလိုအပ်ရသည့်အကြောင်းနှင့် ၎င်းအစား ဘာကိုသုံးရမည်။
- server က ထုတ်ပေးသော handle သည် ၎င်းကိုဖန်တီးခဲ့သည့် caller နှင့် မည်သို့ချိတ်ဆက်နေသည်၊
  replica တိုင်းတွင်။
- commit လုပ်ပြီးနောက် replica တစ်ခုသေဆုံးသွားသည့်အခါ လုံခြုံစွာ မည်သို့ retry လုပ်မည်—JSON-RPC အသစ်တစ်ခု၊
  `id`တူညီသော application operation key နှင့် side effect ထပ်မဖြစ်စေခြင်း။
- W3C `traceparent` အတွင်းရှိ `_meta` က မတူညီသော
  replica များမှ span များကို မည်သို့ချိတ်ဆက်ပေးသည်။
- cold နှင့် warm latency၊ replica တစ်ခုချင်းစီ၏ call အရေအတွက်နှင့် store
  operation များကို မည်သို့တိုင်းတာပြီး ထိုအရေအတွက်များကို ကုန်ကျစရိတ် *ခန့်မှန်းချက်*.
- ရှည်လျားသော `subscriptions/listen` stream နှင့် serverless အချိန်ကန့်သတ်ချက်များသည် မည်သို့
  ဆန့်ကျင်ဘက်ဖြစ်နေသည်။

## ကြိုတင်လိုအပ်ချက်များ

- ပြီးမြောက်ပါ [stateless requests and explicit handles](../../../03-GettingStarted/17-stateless-core/README.md).
  ဤ lab တွင် ၎င်း၏ in-process replica များကို တကယ့် process များအဖြစ် ပြောင်းလဲထားသည်။
- ဖတ်ပါ [subscriptions and change events](../../../03-GettingStarted/19-subscriptions/README.md)
  ဤ lab နောက်ပိုင်းရှိ နှိုင်းယှဉ်ဇယားအတွက်။
- CPython 3.13.17 (သင်တန်း၏ သတ်မှတ်ထားသော ဗားရှင်း) နှင့် `mcp==2.3.0`. မှတ်တမ်းတင်ထားသော run များ
  သည် Windows ပေါ်ရှိ CPython 3.13.14 ကို အသုံးပြုထားသည်။
- စက်တွင်းပိုင်းအတွက် Docker၊ cloud account၊ model API သို့မဟုတ် အထောက်အထားများ မလိုအပ်ပါ။

## fixture အစိတ်အပိုင်းများ အတူတကွ အလုပ်လုပ်ပုံ

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| ဖိုင် | လုပ်ဆောင်ချက် |
| --- | --- |
| `server.py` | Replica တစ်ခု။ JSON response များဖြင့် stateless Streamable HTTP။ `MCPServer` ပါဝင်သော tool များ `create_basket`, `add_item`နှင့် `view_basket`. bearer token ကို principal တစ်ခုနှင့် ချိတ်ဆက်ပေးပြီး `x-replica` နှင့် `x-replica-pid` response header များကို ထည့်သွင်းကာ `/healthz`. |
| `balancer.py` | သေးငယ်သော round-robin reverse proxy တစ်ခု။ caller ကို replica တစ်ခုတည်းတွင် အမြဲတမ်းမချိတ်ထားပါ။ ချိတ်ဆက်၍မရလျှင် နောက် replica ကို စမ်းကြည့်သည်။ request ပို့ပြီးနောက် replica သေဆုံးသွားလျှင် `502` ကို `x-upstream-error: after-send`ဖြင့် ပြန်ပေးသည်၊ အကြောင်းမှာ tool က commit လုပ်ပြီးပြီလားဆိုသည်ကို မသိနိုင်သောကြောင့်ဖြစ်သည်။ |
| `fleet.py` | replica နှစ်ခုနှင့် balancer ကို မသတ်မှတ်ထားသော loopback port များတွင် စတင်ပြီး `/healthz` ကို သတ်မှတ်ချိန်အတွင်း စောင့်ကာ replica တစ်ခုကို ရပ်တန့်ခြင်း သို့မဟုတ် ပြန်စတင်ခြင်း ပြုလုပ်သည်။ |
| `client.py` | scenario ကို လုပ်ဆောင်ကာ၊ request တစ်ခုချင်းစီကို မည်သည့် replica က ဆောင်ရွက်သည်ကို မှတ်တမ်းတင်ပြီး၊ လုံခြုံစွာ retry လုပ်ကာ တိုင်းတာချက်များကို ပြသသည်။ |
| `cost_estimate.py` | တိုင်းတာထားသော အရေအတွက်များကို အမည်တပ်ထားသည့် ကုန်ကျစရိတ် ခန့်မှန်းချက်အဖြစ် ပြောင်းလဲပေးသည်။ |
| `test_two_replicas.py` | မပြောင်းလဲရမည့် စည်းမျဉ်းများကို သက်သေပြသော test ခုနစ်ခု။ |
| `Dockerfile`, `../infra/` | ရွေးချယ်နိုင်သော Azure Container Apps deployment။ သင်တန်းရေးသားသူများက မလုပ်ဆောင်ထားပါ။ |

balancer သည် client-side round robin မဟုတ်ဘဲ သီးခြား process တစ်ခုဖြစ်သည်။
client-side loop တစ်ခုက replica များကို ကိုယ်တိုင်ရွေးချယ်နိုင်သော်လည်း ထိုအခါ သင့် client က replica များအကြောင်း သိနေရမည်၊
အမှန်တကယ် load balancer က ဖုံးကွယ်ပေးထားသည့်အရာမှာ အတိအကျ ထိုအရာပင်ဖြစ်သည်။ proxy သုံးလျှင်
Azure တွင်ရှိသကဲ့သို့ client သည် URL တစ်ခုတည်းကိုသာ မြင်ရသည်။

## စတင်လုပ်ဆောင်ပါ

repository root မှ-

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS သို့မဟုတ် Linux တွင် `python3` ကို အသုံးပြုပါ၊ `python` သင့် path ထဲတွင် မရှိလျှင်။

### မျှော်မှန်းထားသော output

လုပ်ဆောင်မှုတိုင်းတွင် process ID၊ port၊ trace ID နှင့် အချိန်တိုင်းတာချက်များ ကွဲပြားသည်။ replica
အစဉ်သည် `B`ဖြင့် စတင်နိုင်သည်။ ဤသည်မှာ မှတ်တမ်းတင်ထားသော run တစ်ခုမှ ဖြစ်သည်-

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

trail တစ်ခုစီတွင် `[A#9:502 -> B#10:200]` replica၊ JSON-RPC `id`နှင့်
ကြိုးစားမှုတစ်ခုချင်းစီအတွက် HTTP status ကို ဖော်ပြထားသည်။ Windows တွင် သတ်ထားသော process ၏ exit code သည်
`1`ဖြစ်သည်။ Exit code `70` သည် replica တစ်ခုကို
commit လုပ်ပြီးနောက် crash ဖြစ်စေသည့် test hook မှ ရရှိသည်။

## session affinity မလိုအပ်သည့်အကြောင်း

သတ်မှတ်ချက်အရ MCP သည် stateless protocol ဖြစ်သည်။
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
အရ server များသည် **မလုပ်သင့်ပါ** client တစ်ခုက တူညီသော connection သို့မဟုတ်
process ကို ပြန်လည်အသုံးပြုရန် လိုအပ်သည်ဟုဆိုခြင်း၊ ထို့ပြင် request များကို ဖြတ်ကျော်နေသော state ကို **မဖြစ်မနေ** client က request တစ်ခုချင်းစီတွင် ပေးပို့သည့် တိကျသော
identifier ဖြင့် ရည်ညွှန်းရမည်ဟု ဖော်ပြထားသည်။
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
သည် protocol-level session များကို ဖယ်ရှားထားသောကြောင့် လမ်းကြောင်းသတ်မှတ်ရန် `Mcp-Session-Id` မရှိပါ။

ဒါကြောင့် သင့် code အတွက် အလုပ်နှစ်ခု ကျန်ရှိသည်-

1. **process အပြင်ဘက်တွင် state ကို ထားပါ.** replica နှစ်ခုလုံးက SQLite ဖိုင်တစ်ခုတည်းကို ဖွင့်သည်။
   tool call တစ်ခုစီသည် သီးခြား transaction အတိုတစ်ခုကို ဖွင့်ပြီး write များတွင်
   `BEGIN IMMEDIATE`ကို အသုံးပြုသဖြင့် process နှစ်ခုသည် write တစ်ခု၏ အစိတ်အပိုင်းများကို အပြန်အလှန် ရောနှောမလုပ်ဆောင်နိုင်ပါ။
2. **handle အသုံးပြုမှုတိုင်းကို ခွင့်ပြုချက်စစ်ဆေးပါ.** `create_basket` သည်
   ခန့်မှန်းရခက်သော `basket_id`ကို ပြန်ပေးပြီး store က ၎င်းကို ပိုင်ဆိုင်သည့် principal ကို မှတ်တမ်းတင်ထားသည်။
   ။ `view_basket` နှင့် `add_item` basket ကို ရှာဖွေသည် *နှင့်* ပိုင်ရှင်ကိုလည်း ရှာဖွေသည်။ bob
   သည် အခြားသူ၏ basket အတွက်လည်း `Basket unavailable` မရှိသည့် basket အတွက်လည်း တူညီသော
   အဖြေကို ရရှိသည်။ ထို့ကြောင့် error က handle တစ်ခု
   အမှန်တကယ်ရှိကြောင်း အတည်မပြုပါ။

အလုပ်နှစ်ခုလုံးကို code နှင့် data ထဲတွင် ကိုင်တွယ်ထားသောကြောင့် Azure Container Apps ရှိ
[session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ဆက်တင်ကို မူလတန်ဖိုးအတိုင်း ထားနိုင်သည်၊ `none`.

## replica တစ်ခုကို ပြန်စတင်ပြီး state ကို ထိန်းသိမ်းပါ

`fleet.kill("A")` သည် replica A ၏ process ကို အဆုံးသတ်သည်။ balancer ၏ ချိတ်ဆက်ရန် ကြိုးစားမှု
မအောင်မြင်သဖြင့် request ကို B သို့ ပို့ကာ B သည် store မှ basket ကို ဖတ်ယူသည်။
`fleet.restart("A")` သည် process ID အသစ်နှင့်
port အသစ်တစ်ခုဖြင့် process အသစ်ကို စတင်ပြီး balancer ကို လိပ်စာအသစ် အသိပေးသည်။ ထို့နောက် ပြန်စတင်ထားသော A သည် ဖန်တီးနေသည်ကို တစ်ခါမျှ မမြင်ခဲ့ဖူးသော
basket ကို ဆောင်ရွက်ပေးသည်။ ဤသည်မှာ scale-out လုပ်နိုင်မှုဖြစ်သည်- replica တစ်ခုမျှ
မည်သည့်အရာကိုမျှ ပိုင်ဆိုင်မထားပါ။

## side effect ထပ်မဖြစ်စေဘဲ retry လုပ်ပါ

အန္တရာယ်ရှိသော အခြေအနေမှာ replica တစ်ခုက commit လုပ်ပြီးနောက်
အဖြေမပေးမီ သေဆုံးသွားခြင်းဖြစ်သည်။ test hook သည် `cheese` call အတွက် အတိအကျ ထိုသို့လုပ်ဆောင်သည်-

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

စည်းမျဉ်းနှစ်ခုကြောင့် retry ကို လုံခြုံစေသည်-

- **JSON-RPC အသစ်တစ်ခု `id` ကြိုးစားမှုတစ်ခုစီအတွက်.** သည် `id` response တစ်ခုကို ၎င်း၏ request နှင့်သာ တွဲပေးသည်။ သတ်မှတ်ချက်အရ ၎င်းသည်
  ပေးပို့သူက တုံ့ပြန်မှုကို စောင့်နေဆဲဖြစ်သော အခြား request များနှင့် မတူရမည်ဖြစ်ပြီး၊ အလုပ်
  ပြီးဆုံးသွားပြီလားဆိုသည်ကိုတော့ မဖော်ပြပါ။ SDK သည် ကြိုးစားမှုတိုင်းအတွက်
  အသစ်တစ်ခုကို ခွဲဝေပေးသောကြောင့် ထပ်နေမှုကို ရှာဖွေရန် `id` ကို
  အသုံးမပြုပါနှင့်။ ထပ်နေမှုရှာဖွေရန် `id` ကို မသုံးပါနှင့်။
- **တူညီသော ရည်ရွယ်ချက်အတွက် တူညီသည့် operation key ကို အသုံးပြုပါ.** `add_item` နှင့်
  `create_basket` တစ်ခု လိုအပ်စေပါ။ Store သည် key တစ်ခုစီကို principal `operation_key`တစ်ခုချင်းစီအလိုက်၊ arguments ၏ fingerprint နှင့် result တို့နှင့်အတူ မှတ်တမ်းတင်ပြီး
  ပြောင်းလဲမှုနှင့်အတူ transaction တစ်ခုတည်းတွင် သိမ်းဆည်းသည်။ arguments တူညီစွာ ထပ်မံခေါ်ဆိုလျှင်
  သိမ်းထားသည့် result ကို
  ဖြင့် ပြန်ပေးသည်။ arguments `replayed: true`မတူညီပါက *ကွဲပြားသော* ဖြစ်ပြီး
  ဖြင့် ငြင်းပယ်သည်။ `Operation key already used for a different request`.

`client.py` သည် read-only tool များ သို့မဟုတ် operation key ပါဝင်သော call များကိုသာ retry လုပ်သည်။
Key များနှင့် basket များ သက်တမ်းကုန်ဆုံးသဖြင့် store အရွယ်အစားကို ကန့်သတ်ထားနိုင်သည်။

## replica များအကြား trace များကို ဆက်စပ်ပါ

သတ်မှတ်ချက်သည် `traceparent`, `tracestate`ကို သီးသန့်ထားပြီး `baggage` key များကို
တွင် [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context အတွက် သတ်မှတ်ထားသည်။ `client.py` သည် operation တစ်ခုလုံးအတွက် trace ID တစ်ခုတည်းနှင့် ကြိုးစားမှုတစ်ခုစီအတွက် span ID အသစ်တစ်ခုကို ပေးပို့သည်- `cheese`
။

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

balancer သည် ၎င်းပို့လွှတ်ခဲ့သော trace ID ကို log မှတ်တမ်းတင်ပြီး replica တစ်ခုစီသည် JSON log
`tool_call` စာကြောင်းတစ်ကြောင်းကို `trace_id`, `parent_span_id`, `jsonrpc_id`နှင့်
`operation_key`တို့ဖြင့် ရေးသားသည်။ မျှော်မှန်းထားသော output တွင် replica A သည် commit လုပ်ခဲ့သော
ကြိုးစားမှုကို မှတ်တမ်းတင်ပြီး replica B သည် replay ကို trace
`ba68082fee58d280957fa593d06a6a0d`တစ်ခုတည်းအောက်တွင် မှတ်တမ်းတင်ထားသည်။ ထို ID ကို ရှာလျှင် span နှစ်ခုလုံးကို တွေ့ရမည်။
ပုံစံမမှန်သော `traceparent` ကို လျစ်လျူရှုပြီး replica သည် trace အသစ်တစ်ခု စတင်သည်။

ဤ lab သည် OpenTelemetry span များကို export လုပ်မည့်အစား log စာကြောင်းများကို ရေးသားထားသောကြောင့်
collector မရှိဘဲ ဖတ်ရှုနိုင်သည်။ field အမည်များသည်
exporter က ပေးပို့မည့်အရာများနှင့် ကိုက်ညီသည်။

## latency၊ call နှင့် store operation များကို တိုင်းတာပါ

latency ဇယားတွင် replica *process တစ်ခုစီအတွက်*, ပြန်စတင်ထားသော replica တစ်ခုသည်
အတန်းအသစ်တစ်ခု ရရှိစေရန် အတန်းတစ်တန်းစီ ပါဝင်သည်-

- **စတင်ချိန် ms**: process ကို စတင်သည့်အချိန်မှ ကျန်းမာသည့် `/healthz`.
- **Cold ms**: ထို process က ဆောင်ရွက်ပေးသည့် ပထမဆုံး MCP request အထိ။
- **Warm p50 ms**: ကျန်ရှိသောအရာများ၏ အလယ်တန်ဖိုး။
- **Request အရေအတွက်** နှင့် **store operation များကို**: client၊ replica တစ်ခုစီ၏
  route `/stats` နှင့် log စာကြောင်းများမှ ရေတွက်သည်။ test များက
  သုံးခုလုံး တူညီကြောင်း စစ်ဆေးသည်။

ဤတိုင်းတာချက်များသည် စက်တစ်လုံးပေါ်ရှိ loopback အတွက် ဖြစ်သည်။ interpreter စတင်ချိန်ကဲ့သို့ အချိန်ကုန်သည့်နေရာများကို ပြသသော်လည်း
cloud latency မဟုတ်ပါ။ test များသည် အချိန်ကန့်သတ်ချက်မဟုတ်ဘဲ မပြောင်းလဲရမည့် စည်းမျဉ်းများကို စစ်ဆေးသည်- replica နှစ်ခုလုံး ဆောင်ရွက်ခဲ့ပြီး state ကို ထိန်းသိမ်းထားသည်။
။

## တိုင်းတာထားသည့်အရာများမှ ကုန်ကျစရိတ် ခန့်မှန်းပါ

`cost_estimate.py` သည် **ခန့်မှန်းချက်**, ဖြစ်ပြီး engineering လုပ်ထုံးလုပ်နည်းအဖြစ် အမှတ်အသားပြုထားသည်။ ၎င်း
သည် ဘီလ်၊ ဈေးနှုန်းစာရင်း သို့မဟုတ် protocol လိုအပ်ချက် မဟုတ်ပါ-

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

ဈေးနှုန်းများသည် ပြောင်းလဲနိုင်ပြီး ဒေသနှင့်
သင်တန်းတွင် ဈေးနှုန်းများ မပါဝင်ပါ။ Copy `prices.example.json` ကို `prices.json`သို့ ကူးယူပြီး ယူနစ်
ဈေးနှုန်းများကို လင့်ခ်ချိတ်ထားသော Azure ဈေးနှုန်းစာမျက်နှာများမှ ဖြည့်ကာ အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ခန့်မှန်းချက်သည် `infra/main.bicep`နှင့် ကိုက်ညီသော vCPU နှင့် memory အရွယ်အစားများကို အသုံးပြုသည်။ ၎င်း
သည် လစဉ်အခမဲ့သုံးစွဲခွင့်ပမာဏကို မနုတ်ယူပါ၊ အကြောင်းမှာ ထိုခွင့်ပြုချက်ကို သင့် subscription ရှိ
app အားလုံးက မျှဝေသုံးစွဲသောကြောင့်ဖြစ်သည်။ အလုပ်များသော app တစ်ခုအတွက် linear scaling က compute ကို ပိုတွက်မိပြီး
အခြေအနေတွင် `minReplicas` idle replica များကို ဆက်လက်လည်ပတ်စေသောကြောင့် လျော့တွက်မိသည်။ ထို့ကြောင့် deployment လုပ်ပါက ခန့်မှန်းချက်ကို အမှန်တကယ် ကိန်းဂဏန်းများနှင့်
နှိုင်းယှဉ်ပါ။

## ရေရှည်ဖွင့်ထားသော stream များနှင့် hosting ကန့်သတ်ချက်များ

တိုတောင်းသော tool call များသည် host အမျိုးအစားအများစုတွင် အဆင်ပြေသည်။ `subscriptions/listen` stream တစ်ခုကတော့
ကွဲပြားသည်- ၎င်းသည် response ကို ဖွင့်ထားဆဲဖြစ်သော request တစ်ခုတည်းဖြစ်သည်။

| မေးခွန်း | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions၊ HTTP trigger |
| --- | --- | --- | --- |
| request တစ်ခုသည် ဘယ်လောက်ကြာနိုင်သနည်း။ | protocol အရ အများဆုံးအချိန်ကန့်သတ်ချက်မရှိပါ။ client က cancel လုပ်ခြင်း၊ server က အဆုံးသတ်ခြင်း သို့မဟုတ် transport ပိတ်ခြင်းအထိ stream သည် ဖွင့်ထားသည်။ | Ingress [request timeout သည် 240 စက္ကန့်ဖြစ်သည်](https://learn.microsoft.com/azure/container-apps/ingress-overview)။ သီးသန့် workload profile တစ်ခုပေါ်တွင် လည်ပတ်ပြီး ငွေကောက်ခံသည့် Premium ingress တွင် [idle request timeout ကို 4–30 မိနစ်အထိ တိုးမြှင့်နိုင်သည်](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (၊ မူလတန်ဖိုးမှာ 4 မိနစ်ဖြစ်သည်). | HTTP-triggered function တစ်ခုသည် [230 စက္ကန့်အတွင်း](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) အစီအစဉ်တိုင်းတွင် တုံ့ပြန်ရမည်။ ထို့နောက် caller သည် `502` ကို ရရှိပြီး function က ဆက်လက်လည်ပတ်နေသည်။ |
| သီးခြား execution ကန့်သတ်ချက် | မရှိပါ။ | ingress ကန့်သတ်ချက်အပြင် request တစ်ခုစီအတွက် မရှိပါ။ replica များသည် scale in မလုပ်မချင်း လည်ပတ်နေသည်။ | Function timeout- Consumption တွင် မူလ 5 မိနစ်၊ အများဆုံး 10 မိနစ်။ Flex Consumption၊ Premium နှင့် Dedicated တွင် မူလ 30 မိနစ်။ |
| stream မမျှော်လင့်ဘဲ အဆုံးသတ်သွားလျှင် ဘာဖြစ်သနည်း။ | သည် [ပြီးဆုံးမှုရလဒ်မရှိဘဲ transport ကို ပိတ်လိုက်သည်](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)။ client သည် ပြန်လည်ချိတ်ဆက်နိုင်ပြီး `subscriptions/listen` ကို ထပ်မံပို့ရမည်။ လွတ်သွားသော အသိပေးချက်များကို ပြန်မပို့သောကြောင့် လက်ရှိ state ကိုလည်း ရယူသင့်သည်။ | protocol စည်းမျဉ်းများက အတူတူပင်ဖြစ်သည်။ scale-in သို့မဟုတ် revision အသစ်တစ်ခုကလည်း ဖွင့်ထားသော stream များကို အဆုံးသတ်နိုင်သည်။ | protocol စည်းမျဉ်းများက အတူတူပင်ဖြစ်သော်လည်း ထိုသို့ဖြစ်ရခြင်းကို ပိုမိုမကြာခဏ ကြုံရသည်။ |
| ဤ lab အတွက် သင့်လျော်မှု | အသုံးမပြုပါ။ ဤ lab ရှိ tool များသည် တိုတောင်းသော call များဖြစ်သည်။ | တိုတောင်းသော call များအတွက် သင့်လျော်သည်။ ရှည်လျားသော stream များအတွက် ပြန်လည်ချိတ်ဆက်ပြီး ပြန်လည်ရယူနိုင်သော client လိုအပ်သည်။ | တိုတောင်းသော call များအတွက် သင့်လျော်သည်။ ကြာရှည်ဖွင့်ထားသော listen stream သည် HTTP ကန့်သတ်ချက်နှင့် မကိုက်ညီပါ။ |

Hosting ကန့်သတ်ချက်များသည် platform ဆိုင်ရာ အချက်အလက်များဖြစ်သည်။ မကြာခဏ ပြန်လည်ချိတ်ဆက်မှုများကို လက်ခံမလားဆိုသည်မှာ
protocol လိုအပ်ချက်မဟုတ်ဘဲ engineering လုပ်ထုံးလုပ်နည်းဖြစ်သည်။ 240 စက္ကန့်
Container Apps ကန့်သတ်ချက်သည် event များ ဆက်လက်ပို့နေသော stream ကို ဖြတ်တောက်မလားဆိုသည်ကို
ဤနေရာတွင် အတည်မပြုရသေးပါ။ အားကိုးအသုံးမပြုမီ ကိုယ်ပိုင် deployment တွင် စမ်းသပ်ပါ။

## ရွေးချယ်နိုင်သည်- ဘတ်ဂျက်ချွေတာပြီး Azure Container Apps သို့ deploy လုပ်ပါ

> [!IMPORTANT]
> **အတည်မပြုရသေးသော deployment.** သင်တန်းရေးသားသူများက Bicep CLI 0.49.2 ဖြင့် compile လုပ်ပြီး lint စစ်ဆေးထားသော်လည်း
> `infra/main.bicep` ကို build မလုပ်ခဲ့ပါ သို့မဟုတ်
> ၎င်းကို deploy လုပ်ပါ။ ဤအဆင့်များတွင် ငွေကောက်ခံနိုင်သော Basic
> container registry၊ storage account၊ Log Analytics workspace နှင့်
> container app တို့ကို ဖန်တီးပါသည်။ ဘတ်ဂျက်က သတိပေးချက်များ ပို့ပေးသော်လည်း အသုံးစရိတ်ကို မတားဆီးနိုင်ပါ။ ကုန်ကျစရိတ်
> ဒေတာသည် ၈–၂၄ နာရီအထိ နောက်ကျနိုင်သည်။ ပြီးဆုံးသည့်အခါ အားလုံးကို ဖျက်ပစ်ပါ။

`infra/main.bicep` deployment ကို သေးငယ်စေသည်-

- `minReplicas: 0` မူလအတိုင်း သတ်မှတ်ထားသောကြောင့် app သည် [သုညအထိ scale လုပ်နိုင်ပြီး](https://learn.microsoft.com/azure/container-apps/scale-app)
  အသုံးမပြုဘဲ ရပ်နားနေချိန်တွင် အသုံးပြုခ မရှိပါ။
- `maxReplicas: 2`template က ခွင့်ပြုထားသည့် အများဆုံးပမာဏဖြစ်သည်။
- Session affinity `none`၊ single revision mode နှင့် replica တစ်ခုလျှင် 0.25 vCPU၊ 0.5 GiB
  ဖြစ်သည်။
- Log Analytics အတွက် နေ့စဉ် ingestion ကန့်သတ်ချက်နှင့် ၃၀ ရက်ကြာ ထိန်းသိမ်းမှု။
- လစဉ်ဘတ်ဂျက်ကို အမှန်တကယ်ကုန်ကျစရိတ်၏ ၅၀% နှင့် ၉၀% တွင်၊ ခန့်မှန်း
  ကုန်ကျစရိတ်၏ ၁၀၀% တွင် သတိပေးချက်များ ပို့ရန် သတ်မှတ်ထားသည်။
- ပုံကို managed identity ဖြင့် ဆွဲယူပြီး၊ ကျပန်း bearer token များကို
  secret အဖြစ် ပေးပို့ထားသည်။ အများသုံး fixture token များဖြင့် loopback မဟုတ်သောနေရာတွင် server ကို
  စတင်ခွင့်မပြုပါ။

> [!WARNING]
> template သည် SQLite ဖိုင်ကို Azure Files share မှ mount လုပ်ထားသည်။ ထိုသို့လုပ်ခြင်းဖြင့်
> ဤလေ့ကျင့်ခန်းတွင် ပြောင်းလဲစရာတစ်ခုတည်းသာ ရှိစေသော်လည်း၊ ကွန်ရက်ဖိုင်စနစ်ပေါ်ရှိ SQLite ကို
> တစ်ပြိုင်နက်တည်း အသုံးပြုမှုနည်းသောအခါမှသာ လုံခြုံစွာ အသုံးပြုနိုင်ကြောင်း၊
> [SQLite ၏ ကိုယ်ပိုင် လမ်းညွှန်ချက်](https://www.sqlite.org/useovernet.html)တွင် ဖော်ပြထားသည်။ အမှန်တကယ်
> အသွားအလာအတွက် တူညီသော store contract ကို managed database တွင် ထည့်သွင်းပါ။

PowerShell 7 နှင့် Azure CLI ကို အသုံးပြု၍ deploy လုပ်ပါ။ `az acr build` ပုံကို
Azure တွင် တည်ဆောက်ပေးသဖြင့် Docker မလိုအပ်ပါ-

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

script သည် MCP URL ကို ပြသပြီး `TWO_REPLICAS_TOKEN` နှင့်
`TWO_REPLICAS_BOB_TOKEN` တို့ကို PowerShell session တွင် သတ်မှတ်ပေးသော်လည်း ၎င်းတို့ကို မပြသပါ။

အသုံးပြုနေပြီးသား replica နှစ်ခုကို တိုင်းတာရန်၊ တိုင်းတာနေစဉ်တွင်သာ အနည်းဆုံး replica အရေအတွက်ကို မြှင့်ပါ-

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

စတင်ချိန်အေးနေမှုကို တိုင်းတာရန် app ကို သုညအထိ scale down ဖြစ်သည့်အထိ စောင့်ပါ။ Scale-in
သည် cooldown ပြီးနောက် ဖြစ်ပေါ်သောကြောင့်
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ထို့နောက် client ကို ထပ်မံ run ပါ။ ၎င်း၏ ပထမဆုံး request တွင် replica စတင်မှု ပါဝင်သည်။

Replica အမည်များကို `CONTAINER_APP_REPLICA_NAME` environment variable မှ ရယူသည်။
Store လုပ်ဆောင်ချက်များနှင့် trace ချိတ်ဆက်မှုကို
[Log Analytics ရှိ console log များမှ ရယူသည်](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

အမှန်တကယ်ကုန်ကျစရိတ်ကို Azure portal တွင် တိုင်းတာပါ- **Cost Management** > **Cost
analysis ကို ဖွင့်ပါ။**, scope ကို သင့် resource group သို့ သတ်မှတ်ပြီး၊ **Meter အလိုက် အုပ်စုဖွဲ့ကာ**, နှင့်
နေ့စဉ်အလိုက် အသေးစိတ်ကို သုံးပါ။ ၎င်းကို သင့် `cost_estimate.py` ရလဒ်နှင့် နှိုင်းယှဉ်ပြီး
သင့်ယူဆချက်များကို ပြင်ဆင်ပါ။ ဒေတာရောက်လာရန် တစ်ရက်ခန့် စောင့်ပါ။

အားလုံးကို ဖျက်ပစ်ပါ-

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

ဒုတိယ command သည် ဖျက်ခြင်းပြီးဆုံးသောအခါ `false` ကို ပြသသည်။

## အတည်ပြုပါ

စမ်းသပ်မှုများကို `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

မှ run ပါ။ မျှော်မှန်းရလဒ်- `7 passed`။ စမ်းသပ်မှုတစ်ခုစီသည် replica နှစ်ခုစီကို ကိုယ်တိုင်စတင်သောကြောင့်
suite တစ်ခုလုံးကြာချိန်မှာ တစ်မိနစ်၊ နှစ်မိနစ်ခန့် ဖြစ်သည်။ latency ဇယားကို ကြည့်ရန် `-s` ကို ထည့်ပါ။

| စံသတ်မှတ်ချက် | စမ်းသပ်မှု |
| --- | --- |
| ခေါ်ဆိုမှုများသည် process နှစ်ခုအကြား အလှည့်ကျဖြစ်ပြီး replica တစ်ခုမှ handle ကို အခြား replica တွင် session header မပါဘဲ အသုံးပြုနိုင်သည် | `test_calls_alternate_and_handle_works_on_both_replicas` |
| အခြား principal ကို replica နှစ်ခုလုံးတွင် ငြင်းပယ်ပြီး token မပါသော request ကိုလည်း `401` | `test_other_principal_is_denied_on_either_replica` |
| handle ဖန်တီးခဲ့သော replica ကို ရပ်လိုက်ပါ၊ အခြား replica တွင် ဆက်လုပ်ပါ၊ ၎င်းကို ပြန်စတင်ပြီး state တူညီကြောင်း နှစ်ခုလုံးတွင် ဖတ်ပါ။ bob ကို ဆက်လက်ငြင်းပယ်ထားသည် | `test_recycling_a_replica_preserves_authorized_state` |
| commit ပြီးနောက် crash ဖြစ်ပါက JSON-RPC အသစ်ဖြင့် ပြန်လည်ကြိုးစားသည် `id` နှင့် operation key တူညီစွာ အသုံးပြုသဖြင့် item ထပ်မပွားပါ။ မတူညီသော argument များအတွက် key ကို ပြန်သုံးပါက ငြင်းပယ်သည် | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| trace ID တစ်ခုတည်းက balancer နှင့် replica နှစ်ခုလုံးကို ချိတ်ဆက်ပေးသည်။ ပုံစံမမှန်သော `traceparent` တစ်ခုက trace အသစ်တစ်ခုကို စတင်စေသည် | `test_traceparent_correlates_spans_across_replicas` |
| အေးနေချိန်နှင့် အသုံးပြုနေချိန် latency၊ replica တစ်ခုလျှင် request အရေအတွက်နှင့် store လုပ်ဆောင်ချက်များကို တိုင်းတာ၊ နည်းလမ်းသုံးမျိုးဖြင့် ရေတွက်ပြီး အညွှန်းတပ်ထားသော ခန့်မှန်းချက်ထဲသို့ ထည့်သွင်းသည် | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| loopback မဟုတ်သောနေရာတွင် ချိတ်ထားသည့် replica သည် အများသုံး fixture token များကို ငြင်းပယ်သည် | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

ကိုယ်တိုင် စဉ်းစားကြည့်ပါ-

- balancer သည် connection error ဖြစ်ပါက အခြားနေရာသို့ ပြောင်းလဲပေးနိုင်သော်လည်း request ကို
  ပို့ပြီးနောက် ဘာကြောင့် မလုပ်နိုင်သနည်း။
- ပြန်လည်ကြိုးစားရာတွင် operation key ကို ပြန်သုံးသော်လည်း
  item ကို ပြောင်းလိုက်ပါက ဘာမှားသွားနိုင်သနည်း။
- ဇယားထဲမှ မည်သည့်ကိန်းဂဏန်းများသည် Azure တွင် ပြောင်းလဲမည်ဖြစ်ပြီး၊ မည်သည့်ကိန်းဂဏန်းများက
  မပြောင်းလဲဘဲ ရှိနေမည်နည်း။

## ရင်းမြစ်အချက်အလက်

သတ်မှတ်ချက် (2026-07-28):

- [အခြေအနေမသိမ်းဆည်းသော လုပ်ဆောင်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  နှင့် [`_meta` trace context](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Subscriptions နှင့် cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`၊ နှင့် `streamable_http_app()` ကို အသုံးပြု၍
  `stateless_http=True` နှင့် `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` client ၏ `_meta`ကို သယ်ဆောင်ပေးပြီး၊ ၎င်းတွင်
  `traceparent`: `src/mcp/server/mcpserver/context.py` နှင့်
  `src/mcp/server/context.py`.
- JSON-RPC အသစ်တစ်ခုကို `id` request တစ်ခုစီအတွက် အသုံးပြုသည်- `src/mcp/shared/jsonrpc_dispatcher.py`.
- balancer မှ `502` တစ်ခုအဖြစ် ပေါ်လာသည် `MCPError` code `-32603`:
  `src/mcp/client/streamable_http.py`.

ဖြင့် Azure အကြောင်းကို Microsoft Learn တွင် ဖတ်ရှုပါ-

- [Ingress အကျဉ်းချုပ်](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  နှင့် [environment ingress ဆက်တင်များ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Scaling စည်းမျဉ်းများနှင့် replica ကန့်သတ်ချက်များ](https://learn.microsoft.com/azure/container-apps/scale-app),
  [health probe များ](https://learn.microsoft.com/azure/container-apps/health-probes),
  နှင့် [Azure Files storage mount များ](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ငွေတောင်းခံမှုနှင့် အခမဲ့ခွင့်ပြုချက်](https://learn.microsoft.com/azure/container-apps/billing)
  နှင့် [ထည့်သွင်းပြီးသား environment variable များ](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions timeout များ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  နှင့် [HTTP trigger ကန့်သတ်ချက်များ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ဘတ်ဂျက်များ ဖန်တီးရန်](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  နှင့် [Log Analytics နေ့စဉ်ကန့်သတ်ချက်](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- စျေးနှုန်းများ- [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)နှင့်
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

သင်တန်းရေးသားသူများက `infra/main.bicep` (Bicep CLI 0.49.2 ဖြင့် စုစည်းပြီး lint လုပ်ခဲ့ရာ
သတိပေးချက်မရှိခဲ့ပါ။) နှင့် parse လုပ်ရာတွင် `infra/deploy.ps1` အမှားမရှိခဲ့ပါ။ စစ်ဆေးအတည်ပြုထားခြင်းမရှိသောအရာများမှာ-
template ကို deploy လုပ်ခြင်း၊ image တည်ဆောက်ခြင်း၊ deployment script ကို run လုပ်ခြင်း၊
Azure Files ပေါ်ရှိ SQLite locking၊ ဘတ်ဂျက်ဖျက်ခြင်း၊ KQL query များ၊ အမှန်တကယ်ကုန်ကျစရိတ်၊
နှင့် Container Apps သို့မဟုတ် Functions က ရှည်လျားသော `subscriptions/listen`
stream တစ်ခုကို မည်သို့ကိုင်တွယ်သည်တို့ ဖြစ်သည်။

## နောက်တစ်ဆင့်

ပြန်သွားရန် [lab 10၊ deployment နည်းဗျူဟာများ](../README.md)သို့မဟုတ်
[stateless MCP application ကို production အတွက် scale လုပ်ခြင်း](../../../05-AdvancedTopics/mcp-scaling/README.md)
နှင့် ထုတ်လုပ်မှုပုံစံများအကြောင်း ဖတ်ရှုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->