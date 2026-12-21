# دو حقیقی ریپلیکا پر یہی کال چلائیں

> یہ سبق ہدف رکھتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ اختیاری سبق توسیع کرتا ہے [لیب 10، deployment strategies](../README.md). آپ شروع کرتے ہیں
دو MCP servers کو الگ operating-system processes کے طور پر چلا کر، ان کے سامنے ایک round-robin proxy رکھ کر
اور انہیں ایک مشترکہ store دے کر۔ پھر آپ ان میں سے ایک کو جان بوجھ کر
خراب کرتے ہیں اور جانچتے ہیں کہ آپ کے caller کو اس کا پتا نہیں چلتا۔

اس کا تصور دو اٹینڈنٹس اور ایک ریک والی کوٹ چیک سروس کی طرح کریں۔ آپ کا ٹکٹ نمبر
ریک پر ہوتا ہے، کسی اٹینڈنٹ کی یادداشت میں نہیں، اس لیے کوئی بھی اٹینڈنٹ آپ کا کوٹ لے سکتا ہے۔
اٹینڈنٹ پھر بھی جانچتا ہے کہ ٹکٹ آپ ہی کا ہے۔ اگر ایک اٹینڈنٹ
وقفے پر چلا جائے تو دوسرا اسی ریک سے کام جاری رکھتا ہے۔

مقامی حصے کے لیے 45–60 منٹ رکھیں۔ Azure والا حصہ اختیاری ہے۔

## آپ کیا سیکھیں گے

- 2026-07-28 کے server کو session affinity کی ضرورت کیوں نہیں، اور اس کی جگہ کیا آتا ہے۔
- server کی طرف سے جاری کردہ handle اسے بنانے والے caller کے ساتھ کیسے منسلک رہتا ہے،
  ہر ریپلیکا پر۔
- ریپلیکا کے commit کرنے کے بعد مرنے پر محفوظ طریقے سے دوبارہ کوشش کیسے کریں: ایک نیا JSON-RPC
  `id`, وہی application operation key، اور کوئی دہرایا ہوا side effect نہیں۔
- W3C `traceparent` میں موجود `_meta` کی مدد سے مختلف
  ریپلیکا کے spans کو کیسے یکجا کیا جائے۔
- cold اور warm latency، فی ریپلیکا calls، اور store
  operations کی پیمائش کیسے کریں، پھر ان گنتیوں کو لاگت کے *تخمینے*.
- میں کیسے بدلیں۔ `subscriptions/listen` طویل
  stream اور serverless کی وقت کی حدود ایک دوسرے سے متصادم کیوں ہیں۔

## پیشگی تقاضے

- مکمل کریں [stateless requests اور explicit handles](../../../03-GettingStarted/17-stateless-core/README.md).
  اس لیب میں اس کے in-process ریپلیکا کو حقیقی processes میں منتقل کیا گیا ہے۔
- پڑھیں [subscriptions اور change events](../../../03-GettingStarted/19-subscriptions/README.md)
  اس لیب میں بعد میں دیے گئے تقابلی جدول کے لیے۔
- CPython 3.13.17 (کورس کا ہدف) اور `mcp==2.3.0`. ریکارڈ کیے گئے نتائج
  نیچے CPython 3.13.14 کو Windows پر استعمال کرتے ہوئے حاصل کیے گئے۔
- مقامی حصے کے لیے Docker، cloud account، model API، یا credentials کی ضرورت نہیں۔

## فکسچر آپس میں کیسے جڑتا ہے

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

| فائل | کردار |
| --- | --- |
| `server.py` | ایک ریپلیکا۔ JSON responses کے ساتھ stateless Streamable HTTP `MCPServer` استعمال کرتا ہے۔ Tools `create_basket`, `add_item`، اور `view_basket`. bearer token کو principal سے جوڑتا ہے، شامل کرتا ہے `x-replica` اور `x-replica-pid` response headers، اور فراہم کرتا ہے `/healthz`. |
| `balancer.py` | ایک چھوٹا round-robin reverse proxy۔ یہ caller کو کبھی کسی ایک ریپلیکا سے منسلک نہیں کرتا۔ اگر یہ connect نہ کر سکے تو اگلا ریپلیکا آزماتا ہے۔ اگر request بھیجے جانے کے بعد کوئی ریپلیکا مر جائے تو یہ واپس کرتا ہے `502` کے ساتھ `x-upstream-error: after-send`، کیونکہ اسے معلوم نہیں ہو سکتا کہ tool نے commit کیا یا نہیں۔ |
| `fleet.py` | دونوں ریپلیکا اور balancer کو عارضی loopback ports پر شروع کرتا ہے، انتظار کرتا ہے `/healthz` ایک مقررہ deadline کے ساتھ، اور ریپلیکا کو ختم یا دوبارہ شروع کرتا ہے۔ |
| `client.py` | منظرنامہ چلاتا ہے، ہر request کو سنبھالنے والے ریپلیکا کا ریکارڈ رکھتا ہے، محفوظ طریقے سے دوبارہ کوشش کرتا ہے، اور پیمائشیں دکھاتا ہے۔ |
| `cost_estimate.py` | ناپی گئی گنتیوں کو لیبل والے لاگت کے تخمینے میں بدلتا ہے۔ |
| `test_two_replicas.py` | سات ٹیسٹ جو invariants ثابت کرتے ہیں۔ |
| `Dockerfile`, `../infra/` | اختیاری Azure Container Apps deployment۔ کورس کے مصنفین نے اسے نہیں چلایا۔ |

balancer کلائنٹ کی طرف round robin کرنے کے بجائے ایک الگ process ہے۔ ایک
کلائنٹ کی طرف کا loop خود ریپلیکا منتخب کر سکتا ہے، لیکن پھر آپ کے client کو ریپلیکا کے بارے میں
معلوم ہوگا، حالانکہ ایک حقیقی load balancer یہی بات چھپاتا ہے۔ proxy کے ساتھ،
کلائنٹ کو ایک URL نظر آتا ہے، بالکل ویسا ہی جیسے Azure میں ہوتا۔

## چلائیں

repository root سے:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS یا Linux پر، استعمال کریں `python3` اگر `python` آپ کے path میں موجود نہ ہو۔

### متوقع آؤٹ پٹ

ہر بار process IDs، ports، trace IDs، اور اوقات مختلف ہوتے ہیں۔ ریپلیکا کی
ترتیب کا آغاز `B`سے ہو سکتا ہے۔ یہ ایک ریکارڈ شدہ run سے ہے:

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

ہر `[A#9:502 -> B#10:200]` trail میں ہر کوشش کے لیے ریپلیکا، JSON-RPC `id`، اور
HTTP status درج ہے۔ ختم کیے گئے process کا Windows exit code
`1`ہے۔ Exit code `70` اس test hook سے آتا ہے جو ریپلیکا کو اس کے
commit کرنے کے بعد crash کرتا ہے۔

## session affinity کی ضرورت کیوں نہیں

specification MCP کو ایک stateless protocol بناتی ہے۔
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servers **کو نہیں چاہیے** کہ client وہی connection یا
process دوبارہ استعمال کرے، اور درخواستوں کے درمیان برقرار رہنے والی state **کا لازمی طور پر** ایک صریح
identifier سے حوالہ دیا جانا چاہیے جسے client ہر request کے ساتھ بھیجتا ہے۔
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
نے protocol-level sessions ہٹا دیے، اس لیے route کرنے کے لیے کوئی `Mcp-Session-Id` موجود نہیں۔

یوں آپ کے code کے لیے دو کام رہ جاتے ہیں:

1. **state کو process سے باہر رکھیں.** دونوں ریپلیکا ایک ہی SQLite file کھولتے ہیں۔
   ہر tool call اپنی مختصر transaction کھولتی ہے، اور writes میں
   `BEGIN IMMEDIATE`استعمال ہوتا ہے، تاکہ دونوں processes کبھی بھی ادھوری write کو باہم نہ ملائیں۔
2. **handle کے ہر استعمال کی اجازت کی توثیق کریں.** `create_basket` ایک
   غیر متوقع `basket_id`واپس کرتا ہے، اور store اس principal کا ریکارڈ رکھتا ہے جس کی ملکیت یہ ہے
   ۔ `view_basket` اور `add_item` basket اور *مالک کو تلاش کرتے ہیں۔ bob* کسی دوسرے کی basket کے لیے وہی
   جواب `Basket unavailable` حاصل کرتا ہے جو ایک غیر موجود
   basket کے لیے ملتا ہے، اس لیے error اس بات کی تصدیق نہیں کرتی کہ handle
   حقیقی ہے۔

چونکہ دونوں کام code اور data میں انجام پاتے ہیں، اس لیے Azure Container Apps میں
[session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
اپنی طے شدہ ترتیب پر رہتی ہے، `none`.

## ریپلیکا کو دوبارہ چلائیں اور state برقرار رکھیں

`fleet.kill("A")` ریپلیکا A کا process ختم کرتا ہے۔ balancer کی connection کی کوشش
ناکام ہو جاتی ہے، اس لیے وہ request کو B کے پاس بھیجتا ہے، جو store سے basket پڑھتا ہے۔
`fleet.restart("A")` ایک نیا process، نئی process ID اور نئے
port کے ساتھ شروع کرتا ہے، اور balancer کو نیا address دیا جاتا ہے۔ دوبارہ شروع ہونے والا A پھر ایسی
basket سنبھالتا ہے جسے بنتے ہوئے اس نے کبھی نہیں دیکھا۔ یہی scale-out کی خاصیت ہے: کوئی ریپلیکا
کسی چیز کا مالک نہیں ہوتا۔

## بغیر side effect دہرائے دوبارہ کوشش کریں

خطرناک ناکامی یہ ہے کہ ریپلیکا commit کر دے اور جواب دینے سے پہلے
مر جائے۔ test hook ایسا ہی کرتا ہے `cheese` call کے لیے:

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

دو اصول دوبارہ کوشش کو محفوظ بناتے ہیں:

- **ہر کوشش کے لیے ایک نیا JSON-RPC `id` ،.** صرف `id` جواب کو اس کی request کے ساتھ جوڑتا ہے۔ specification کے مطابق یہ اس request سے مختلف ہونا چاہیے
  جس کے جواب کا بھیجنے والا ابھی انتظار کر رہا ہو، اور اس سے یہ معلوم نہیں ہوتا کہ کام
  پہلے ہی ہو چکا ہے یا نہیں۔ SDK ہر کوشش کے لیے ایک نیا
  مختص کرتا ہے، اس لیے `id` استعمال نہ کریں
  کو `id` دہری کارروائیوں کا پتا لگانے کے لیے۔
- **ایک ہی ارادے کے لیے وہی operation key.** `add_item` اور
  `create_basket` ایک `operation_key`لازمی بنائیں۔ store ہر key کو، فی
  principal، دلائل کے fingerprint اور نتیجے کے ساتھ اسی
  transaction میں محفوظ کرتا ہے جس میں تبدیلی ہوتی ہے۔ انہی دلائل کے ساتھ دوبارہ آنے پر محفوظ
  نتیجہ `replayed: true`کے ساتھ واپس ملتا ہے۔ *مختلف* دلائل کے ساتھ دوبارہ آنے پر
  انکار کر دیا جاتا ہے۔ `Operation key already used for a different request`.

`client.py` صرف read-only tools یا ایسی calls پر دوبارہ کوشش کرتا ہے جن میں operation key ہو۔
Keys اور baskets کی میعاد ختم ہو جاتی ہے، اس لیے store محدود رہتا ہے۔

## مختلف ریپلیکا کے traces کو باہم مربوط کریں

specification `traceparent`, `tracestate`کو مختص کرتی ہے، اور `baggage` keys
کو [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
میں W3C Trace Context کے لیے۔ `client.py` پورے `cheese`
operation کے لیے ایک trace ID اور ہر کوشش کے لیے ایک نیا span ID بھیجتا ہے:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

balancer آگے بھیجی گئی trace ID کا log رکھتا ہے، اور ہر ریپلیکا ایک JSON
`tool_call` log line لکھتا ہے جس میں `trace_id`, `parent_span_id`, `jsonrpc_id`، اور
`operation_key`درج ہوتے ہیں۔ متوقع آؤٹ پٹ میں، ریپلیکا A نے commit ہونے والی
کوشش کا log درج کیا اور ریپلیکا B نے replay کا، دونوں ایک ہی trace
`ba68082fee58d280957fa593d06a6a0d`کے تحت۔ اس ID کو تلاش کریں اور آپ کو دونوں spans مل جائیں گے۔
خراب وضع والا `traceparent` نظر انداز کیا جاتا ہے، اور ریپلیکا ایک نیا trace شروع کرتا ہے۔

یہ لیب OpenTelemetry spans برآمد کرنے کے بجائے log lines لکھتی ہے، اس لیے آپ
انہیں collector کے بغیر پڑھ سکتے ہیں۔ field کے نام ان سے مطابقت رکھتے ہیں جو کوئی
exporter بھیجے گا۔

## latency، calls، اور store operations کی پیمائش کریں

latency کے جدول میں ہر ریپلیکا *process*, کے لیے ایک قطار ہے، اس لیے دوبارہ شروع ہونے والے ریپلیکا
کی ایک نئی قطار ہوگی:

- **Startup ms**: process شروع کرنے سے لے کر ایک صحت مند `/healthz`.
- **Cold ms**: اس process کی طرف سے سنبھالی گئی پہلی MCP request تک۔
- **Warm p50 ms**: باقی اوقات کا درمیانی عدد۔
- **Requests** اور **store operations**: کلائنٹ، ہر ریپلیکا کے
  route، اور log lines کے ذریعے گنے گئے۔ ٹیسٹ جانچتے ہیں کہ `/stats` یہ
  تینوں گنتیاں باہم مطابقت رکھتی ہیں۔

یہ ایک مشین پر loopback پیمائشیں ہیں۔ یہ دکھاتی ہیں کہ وقت کہاں لگتا ہے،
مثلاً interpreter کے شروع ہونے میں، لیکن یہ cloud latency نہیں ہیں۔ ٹیسٹ
وقت کی حدیں نہیں بلکہ invariants جانچتے ہیں: دونوں ریپلیکا نے کام کیا، اور state برقرار رہی۔

## ناپی گئی مقداروں سے لاگت کا تخمینہ لگائیں

`cost_estimate.py` ایک **تخمینہ**, ہے جسے engineering practice کے طور پر لیبل کیا گیا ہے۔ یہ
بل، قیمتوں کی فہرست، یا protocol کی شرط نہیں ہے:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

کورس قیمتیں فراہم نہیں کرتا، کیونکہ وہ بدلتی رہتی ہیں اور region اور
currency پر منحصر ہوتی ہیں۔ `prices.example.json` کو `prices.json`پر نقل کریں، منسلک Azure pricing pages سے فی یونٹ
قیمتیں درج کریں، اور یہ چلائیں:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

تخمینے میں vCPU اور memory کے وہ سائز استعمال کیے گئے ہیں جو `infra/main.bicep`سے مطابقت رکھتے ہیں۔ یہ
ماہانہ مفت گرانٹ منہا نہیں کرتا، کیونکہ یہ گرانٹ آپ کی subscription کی ہر
app میں مشترک ہوتی ہے۔ مصروف app کے لیے خطی scaling compute کو زیادہ دکھاتی ہے اور
کم دکھاتی ہے جب `minReplicas` غیر فعال ریپلیکا چلتا رکھتا ہے، اس لیے اسے
deploy کرنے پر حقیقی اعداد سے ملائیں۔

## طویل عرصے تک کھلے streams اور hosting کی حدود

مختصر tool calls تقریباً ہر host پر چل جاتی ہیں۔ ایک `subscriptions/listen` stream مختلف
ہے: یہ ایک ہی request ہوتی ہے جس کا response کھلا رہتا ہے۔

| سوال | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions، HTTP trigger |
| --- | --- | --- | --- |
| ایک request کتنی دیر چل سکتی ہے؟ | protocol میں کوئی زیادہ سے زیادہ حد نہیں۔ stream اس وقت تک کھلا رہتا ہے جب تک client اسے منسوخ نہ کرے، server اسے ختم نہ کرے، یا transport بند نہ ہو جائے۔ | Ingress [request timeout 240 seconds ہے](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium ingress، جو بل ہونے والے dedicated workload profile پر چلتا ہے، ایک [idle request timeout 4–30 منٹ تک فراہم کرتا ہے](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (طے شدہ حد 4). | HTTP-triggered function کو [230 seconds](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) کے اندر جواب دینا ہوتا ہے، ہر plan پر۔ اس کے بعد caller کو `502` ملتا ہے، جبکہ function چلتا رہتا ہے۔ |
| عمل درآمد کی الگ حد | کوئی نہیں۔ | ingress کے علاوہ فی request کوئی حد نہیں۔ ریپلیکا اس وقت تک چلتے ہیں جب تک انہیں scale in نہ کیا جائے۔ | Function timeout: Consumption میں طے شدہ حد 5 منٹ، زیادہ سے زیادہ 10۔ Flex Consumption، Premium، اور Dedicated میں طے شدہ حد 30 منٹ۔ |
| stream غیر متوقع طور پر ختم ہو تو کیا ہوتا ہے؟ | transport [بغیر completion result کے بند ہو جاتا ہے](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). کلائنٹ دوبارہ connect کر سکتا ہے، اسے دوبارہ `subscriptions/listen` بھیجنا چاہیے، اور موجودہ state حاصل کرنی چاہیے، کیونکہ چھوٹی ہوئی notifications دوبارہ نہیں بھیجی جاتیں۔ | protocol کے وہی اصول لاگو ہوتے ہیں۔ scale-in یا نئی revision بھی کھلے streams ختم کر سکتی ہے۔ | protocol کے وہی اصول لاگو ہوتے ہیں، مگر ایسا کہیں زیادہ ہوتا ہے۔ |
| اس لیب کے لیے موزونیت | استعمال نہیں کیا گیا۔ اس لیب کے tools مختصر calls ہیں۔ | مختصر calls کے لیے موزوں ہے۔ طویل streams کے لیے ایسا client چاہیے جو دوبارہ connect کرے اور پھر سے state حاصل کرے۔ | مختصر calls موزوں ہیں۔ طویل عرصے تک کھلا رہنے والا listen stream HTTP کی حد میں نہیں سما سکتا۔ |

Hosting کی حدود platform کی حقیقتیں ہیں۔ بار بار reconnect قبول کرنا ہے یا نہیں، یہ
engineering practice ہے، protocol کی شرط نہیں۔ آیا 240 سیکنڈ کی
Container Apps حد ایسے stream کو ختم کرتی ہے جو مسلسل events بھیجتا رہے، اس کی یہاں تصدیق
نہیں کی گئی۔ اس پر انحصار کرنے سے پہلے اپنی deployment پر اسے آزمائیں۔

## اختیاری: کم بجٹ میں Azure Container Apps پر deploy کریں

> [!IMPORTANT]
> **غیر مصدقہ deployment.** کورس کے مصنفین نے اسے Bicep CLI 0.49.2 کے ساتھ compile اور lint کیا،
> `infra/main.bicep` لیکن image نہیں بنائی یا
> اسے تعینات کریں۔ ان مراحل سے ایسے وسائل بنتے ہیں جن پر بل آتا ہے: ایک Basic
> کنٹینر رجسٹری، ایک اسٹوریج اکاؤنٹ، ایک Log Analytics ورک اسپیس، اور ایک
> کنٹینر ایپ۔ بجٹ انتباہات بھیجتا ہے لیکن اخراجات نہیں روکتا، اور لاگت کا
> ڈیٹا 8–24 گھنٹے تاخیر سے آ سکتا ہے۔ کام مکمل ہونے پر تمام وسائل ختم کر دیں۔

`infra/main.bicep` تعیناتی کو مختصر رکھتا ہے:

- `minReplicas: 0` بطورِ طے شدہ، تاکہ ایپ [صفر تک اسکیل ہو جاتی ہے](https://learn.microsoft.com/azure/container-apps/scale-app)
  اور غیر فعال ہونے پر استعمال کے کوئی چارجز نہیں ہوتے۔
- `maxReplicas: 2`، جو ٹیمپلیٹ کی اجازت کردہ زیادہ سے زیادہ حد ہے۔
- سیشن کی وابستگی `none`، سنگل ریویژن موڈ، اور ہر
  ریپلیکا کے لیے 0.25 vCPU اور 0.5 GiB۔
- Log Analytics میں روزانہ ڈیٹا داخل کرنے کی حد اور 30 دن کی برقرار رکھنے کی مدت۔
- ماہانہ بجٹ، جس میں حقیقی لاگت کے 50% اور 90% پر، اور
  متوقع لاگت کے 100% پر انتباہات ہیں۔
- امیج کو منظم شناخت کے ذریعے کھینچا جاتا ہے، اور بے ترتیب بیئرر ٹوکن بطور
  سیکرٹ فراہم کیے جاتے ہیں۔ سرور لوپ بیک کے علاوہ کسی ایڈریس پر عوامی فکسچر
  ٹوکنز کے ساتھ شروع ہونے سے انکار کرتا ہے۔

> [!WARNING]
> ٹیمپلیٹ SQLite فائل کو Azure Files شیئر سے ماؤنٹ کرتا ہے۔ اس سے
> یہ مشق ایک ہی متحرک جزو تک محدود رہتی ہے، لیکن نیٹ ورک فائل سسٹم پر SQLite
> صرف کم ہم وقتی استعمال کے لیے محفوظ ہے، جیسا کہ
> [SQLite کی اپنی رہنمائی](https://www.sqlite.org/useovernet.html)میں بتایا گیا ہے۔ حقیقی
> ٹریفک کے لیے، اسی اسٹور کنٹریکٹ کو کسی منظم ڈیٹابیس میں رکھیں۔

PowerShell 7 اور Azure CLI کے ذریعے تعینات کریں۔ `az acr build` Azure میں امیج بناتا ہے
اس لیے آپ کو Docker کی ضرورت نہیں:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

اسکرپٹ MCP URL پرنٹ کرتا ہے اور `TWO_REPLICAS_TOKEN` اور
`TWO_REPLICAS_BOB_TOKEN` آپ کے PowerShell سیشن میں ان کی قدریں دکھائے بغیر سیٹ کرتا ہے۔

دو فعال ریپلیکا کی پیمائش کرنے کے لیے، صرف پیمائش کے دوران کم از کم حد بڑھائیں:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

کولڈ اسٹارٹ کی پیمائش کرنے کے لیے، ایپ کے صفر تک اسکیل ہونے کا انتظار کریں۔ اسکیل اِن
کول ڈاؤن کے بعد ہوتا ہے، اس لیے تصدیق کریں
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
پھر کلائنٹ دوبارہ چلائیں۔ اس کی پہلی درخواست میں ریپلیکا کا آغاز بھی شامل ہوتا ہے۔

ریپلیکا کے نام اس `CONTAINER_APP_REPLICA_NAME` ماحولیاتی متغیر سے آتے ہیں۔
اسٹور کی کارروائیوں اور ٹریس کے باہمی تعلق کی معلومات
[Log Analytics میں کنسول لاگز سے آتی ہیں](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure پورٹل میں حقیقی لاگت کی پیمائش کریں: کھولیں **Cost Management** > **Cost
analysis**, دائرۂ کار اپنے ریسورس گروپ پر سیٹ کریں، گروپ بندی کریں **Meter**, اور استعمال کریں
روزانہ کی باریکی۔ اس کا موازنہ اپنے `cost_estimate.py` آؤٹ پٹ سے کریں اور
اپنے مفروضات میں ردوبدل کریں۔ ڈیٹا آنے کے لیے ایک دن کا وقت دیں۔

تمام وسائل ختم کریں:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

دوسری کمانڈ `false` حذف مکمل ہونے پر پرنٹ کرتی ہے۔

## تصدیق

ٹیسٹ یہاں سے چلائیں `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

متوقع نتیجہ: `7 passed`. ہر ٹیسٹ ریپلیکا کے اپنے جوڑے کو شروع کرتا ہے، اس لیے
سوٹ میں ایک یا دو منٹ لگتے ہیں۔ شامل کریں `-s` تاکہ تاخیر کی جدول دکھائی دے۔

| معیار | ٹیسٹ |
| --- | --- |
| کالز باری باری دو پراسیسز کو جاتی ہیں، اور ایک ریپلیکا کا ہینڈل دوسرے پر سیشن ہیڈر کے بغیر کام کرتا ہے | `test_calls_alternate_and_handle_works_on_both_replicas` |
| دوسرے پرنسپل کو دونوں ریپلیکا پر رسائی نہیں ملتی، اور بغیر ٹوکن کی درخواست کو `401` | `test_other_principal_is_denied_on_either_replica` |
| جس ریپلیکا نے ہینڈل بنایا اسے بند کریں، دوسرے پر کام جاری رکھیں، اسے دوبارہ شروع کریں، اور دونوں پر وہی حالت پڑھیں؛ bob کو اب بھی رسائی نہیں ملتی | `test_recycling_a_replica_preserves_authorized_state` |
| کمیٹ کے بعد ہونے والا کریش، نئے JSON-RPC `id` اور اسی آپریشن کی کلید کے ساتھ دوبارہ کوشش میں کوئی اضافی آئٹم نہیں بنتا؛ مختلف آرگیومنٹس کے لیے وہی کلید دوبارہ استعمال کرنے کی کوشش مسترد کر دی جاتی ہے | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ایک ٹریس ID بیلنسر اور دونوں ریپلیکا کو جوڑتی ہے؛ ایک ناقص `traceparent` نئی ٹریس شروع کرتا ہے | `test_traceparent_correlates_spans_across_replicas` |
| کولڈ اور وارم تاخیر، فی ریپلیکا درخواستیں، اور اسٹور کی کارروائیاں تین طریقوں سے ناپی، گنی اور لیبل والے تخمینے میں شامل کی جاتی ہیں | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| لوپ بیک سے باہر بائنڈ کی گئی ریپلیکا عوامی فکسچر ٹوکنز کے ساتھ درخواست مسترد کرتی ہے | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

اپنے علم کو جانچیں:

- بیلنسر کنکشن کی خرابی پر فیل اوور کیوں کر سکتا ہے، لیکن اس کے بعد نہیں جب وہ درخواست
  بھیج چکا ہو؟
- اگر دوبارہ کوشش میں آپریشن کی کلید تو وہی رہے لیکن
  آئٹم بدل جائے تو کیا خرابی پیدا ہوگی؟
- ٹیبل کے کون سے اعداد Azure پر بدلیں گے، اور کون سے
  یکساں رہیں گے؟

## ماخذ کی نسبت

تفصیلات (2026-07-28):

- [بے حالتی](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  اور [`_meta` ٹریس کا سیاق](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [اسٹریم ایبل HTTP ٹرانسپورٹ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [سبسکرپشنز اور منسوخی](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([ریلیز](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`، اور `streamable_http_app()` کے ساتھ
  `stateless_http=True` اور `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` کلائنٹ کا `_meta`بھیجتا ہے، بشمول
  `traceparent`: `src/mcp/server/mcpserver/context.py` اور
  `src/mcp/server/context.py`.
- ہر درخواست کے لیے نیا JSON-RPC `id` : `src/mcp/shared/jsonrpc_dispatcher.py`.
- بیلنسر سے ایک `502` سطح پر آتا ہے `MCPError` کوڈ کے ساتھ `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn پر Azure سے متعلق:

- [انگریس کا جائزہ](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [سیشن کی وابستگی](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  اور [ماحولیاتی انگریس کی ترتیبات](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [اسکیلنگ کے قواعد اور ریپلیکا کی حدیں](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ہیلتھ پروبز](https://learn.microsoft.com/azure/container-apps/health-probes),
  اور [Azure Files کے اسٹوریج ماؤنٹس](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [بلنگ اور مفت گرانٹ](https://learn.microsoft.com/azure/container-apps/billing)
  اور [بلٹ اِن ماحولیاتی متغیرات](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions کے ٹائم آؤٹس](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  اور [HTTP ٹرگر کی حدود](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [بجٹ بنائیں](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  اور [Log Analytics کی روزانہ حد](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- قیمتیں: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)، اور
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

کورس کے مصنفین نے مرتب کیا اور لِنٹ کیا `infra/main.bicep` (Bicep CLI 0.49.2،
کوئی تنبیہ نہیں) اور پارس کیا `infra/deploy.ps1` بغیر کسی خرابی کے۔ تصدیق نہیں کی گئی:
ٹیمپلیٹ کی تعیناتی، امیج کی تیاری، تعیناتی اسکرپٹ کا چلنا،
Azure Files پر SQLite لاکنگ، بجٹ حذف کرنا، KQL سوالات، حقیقی لاگت،
اور Container Apps یا Functions کا کسی طویل `subscriptions/listen`
اسٹریم کے ساتھ برتاؤ۔

## اگلا کیا ہے

واپس جائیں [لیب 10، تعیناتی کی حکمتِ عملیاں](../README.md)، یا پڑھیں
[بے حالتی MCP ایپلیکیشن کو اسکیل کریں](../../../05-AdvancedTopics/mcp-scaling/README.md)
پروڈکشن کے طریقوں کے لیے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->