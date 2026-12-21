# ដំណើរការការហៅដូចគ្នានៅលើ replica ពិតពីរ

> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

មេរៀនជ្រើសរើសនេះបន្តពី [មន្ទីរពិសោធន៍ 10, យុទ្ធសាស្ត្រដាក់ឱ្យប្រើ](../README.md). អ្នកចាប់ផ្តើមដោយ
ម៉ាស៊ីនមេ MCP ពីរ ជាដំណើរការប្រព័ន្ធប្រតិបត្តិការដាច់ដោយឡែកពីគ្នា ដាក់ប្រូកស៊ី round-robin
នៅខាងមុខពួកវា ហើយផ្តល់ឱ្យពួកវានូវ store រួមមួយ។ បន្ទាប់មក អ្នកបិទដំណើរការម៉ាស៊ីនមេមួយដោយ
ចេតនា ហើយពិនិត្យថាអ្នកហៅរបស់អ្នកមិនកត់សម្គាល់ទេ។

ស្រមៃថាជាកន្លែងទទួលអាវ ដែលមានអ្នកបម្រើពីរនាក់ និងរ៉ាកែមួយ។ លេខសំបុត្ររបស់អ្នកស្ថិត
នៅលើរ៉ាកែ មិនមែនក្នុងការចងចាំរបស់អ្នកបម្រើណាម្នាក់ទេ ដូច្នេះអ្នកបម្រើម្នាក់ណាក៏អាចយកអាវ
របស់អ្នកមកឱ្យបាន។ អ្នកបម្រើនៅតែពិនិត្យថាសំបុត្រនោះជារបស់អ្នក។ ប្រសិនបើអ្នកបម្រើម្នាក់
ឈប់សម្រាក អ្នកបម្រើម្នាក់ទៀតនៅតែបន្តធ្វើការពីរ៉ាកែដដែល។

ចំណាយពេល 45–60 នាទីសម្រាប់ផ្នែកក្នុងម៉ាស៊ីនផ្ទាល់។ ផ្នែក Azure គឺជាជម្រើស។

## អ្វីដែលអ្នកនឹងរៀន

- ហេតុអ្វីបានជាម៉ាស៊ីនមេ 2026-07-28 មិនត្រូវការភាពស្អិតជាប់នឹងសម័យ ហើយអ្វីដែលមកជំនួសវា។
- របៀបដែល handle ដែលម៉ាស៊ីនមេចេញឱ្យ នៅតែភ្ជាប់នឹងអ្នកហៅដែលបានបង្កើតវា នៅលើ
  replica នីមួយៗ។
- របៀប retry ដោយសុវត្ថិភាព នៅពេល replica ស្លាប់បន្ទាប់ពី commit៖ JSON-RPC
  `id`ថ្មីមួយ សោប្រតិបត្តិការកម្មវិធីដដែល និងគ្មានផលប៉ះពាល់ស្ទួន។
- របៀបដែល `traceparent` W3C `_meta` អនុញ្ញាតឱ្យអ្នកភ្ជាប់ span ពី
  replica ផ្សេងៗគ្នា។
- របៀបវាស់ latency ពេលចាប់ផ្តើមត្រជាក់ និងក្តៅ ចំនួនការហៅក្នុង replica នីមួយៗ និងប្រតិបត្តិការ
  store បន្ទាប់មកបម្លែងចំនួនទាំងនោះទៅជាការប៉ាន់ស្មាន *ចំណាយ*.
- ហេតុអ្វីបានជា `subscriptions/listen` stream វែង និងកម្រិតពេលវេលា serverless ទាញទៅ
  ទិសដៅផ្សេងគ្នា។

## តម្រូវការជាមុន

- បញ្ចប់ [សំណើគ្មានសភាព និង handle ច្បាស់លាស់](../../../03-GettingStarted/17-stateless-core/README.md).
  មន្ទីរពិសោធន៍នេះផ្លាស់ទី replica ក្នុងដំណើរការទៅជាដំណើរការពិត។
- អាន [ការជាវ និងព្រឹត្តិការណ៍ផ្លាស់ប្តូរ](../../../03-GettingStarted/19-subscriptions/README.md)
  សម្រាប់តារាងប្រៀបធៀបនៅពេលក្រោយក្នុងមន្ទីរពិសោធន៍នេះ។
- CPython 3.13.17 (គោលដៅនៃវគ្គសិក្សា) និង `mcp==2.3.0`. ការដំណើរការដែលបានកត់ត្រា
  ខាងក្រោមប្រើ CPython 3.13.14 នៅលើ Windows។
- មិនត្រូវការ Docker គណនី cloud API ម៉ូដែល ឬព័ត៌មានសម្ងាត់សម្រាប់ផ្នែកក្នុងម៉ាស៊ីនផ្ទាល់ទេ។

## របៀបដែល fixture ត្រូវបានរៀបចំ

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

| ឯកសារ | តួនាទី |
| --- | --- |
| `server.py` | replica មួយ។ Streamable HTTP គ្មានសភាព `MCPServer` ជាមួយការឆ្លើយតប JSON។ ឧបករណ៍ `create_basket`, `add_item`និង `view_basket`. ផ្គូផ្គង bearer token ទៅនឹង principal បន្ថែម `x-replica` និង `x-replica-pid` បឋមកថាការឆ្លើយតប ហើយបង្ហាញ `/healthz`. |
| `balancer.py` | ប្រូកស៊ី reverse round-robin តូចមួយ។ វាមិនដែលចាក់សោអ្នកហៅឱ្យនៅជាមួយ replica ណាមួយទេ។ ប្រសិនបើវាមិនអាចភ្ជាប់បាន វាសាកល្បង replica បន្ទាប់។ ប្រសិនបើ replica ស្លាប់បន្ទាប់ពីបានផ្ញើសំណើ វាត្រឡប់ `502` ជាមួយ `x-upstream-error: after-send`ព្រោះវាមិនអាចដឹងថាឧបករណ៍បាន commit ឬអត់ទេ។ |
| `fleet.py` | ចាប់ផ្តើម replica ទាំងពីរ និង load balancer នៅលើ loopback port ដែលកំណត់ដោយចៃដន្យ រង់ចាំ `/healthz` ដោយមានកំណត់ពេលវេលា ហើយបិទ ឬចាប់ផ្តើម replica ឡើងវិញ។ |
| `client.py` | ដំណើរការសេណារីយ៉ូ កត់ត្រា replica ដែលបម្រើសំណើនីមួយៗ retry ដោយសុវត្ថិភាព និងបង្ហាញការវាស់វែង។ |
| `cost_estimate.py` | បម្លែងចំនួនដែលបានវាស់ទៅជាការប៉ាន់ស្មានចំណាយដែលមានស្លាក។ |
| `test_two_replicas.py` | តេស្តចំនួនប្រាំពីរដែលបញ្ជាក់ invariants។ |
| `Dockerfile`, `../infra/` | ការដាក់ឱ្យប្រើ Azure Container Apps ជាជម្រើស។ អ្នកនិពន្ធវគ្គសិក្សាមិនបានដំណើរការវាទេ។ |

balancer គឺជាដំណើរការដាច់ដោយឡែក ជំនួសឱ្យការធ្វើ round robin ខាង client។
Loop ខាង client អាចជ្រើស replica ដោយខ្លួនឯងបាន ប៉ុន្តែបន្ទាប់មក client របស់អ្នកនឹងដឹង
អំពី replica ដែលផ្ទុយពីអ្វីដែល load balancer ពិតលាក់បាំង។ ជាមួយប្រូកស៊ី
client មើលឃើញ URL តែមួយ ដូចដែលវានឹងមើលឃើញនៅ Azure ដែរ។

## ដំណើរការវា

ពី root របស់ repository៖

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

នៅលើ macOS ឬ Linux ប្រើ `python3` ប្រសិនបើ `python` មិនមាននៅក្នុង path របស់អ្នក។

### លទ្ធផលដែលរំពឹងទុក

លេខសម្គាល់ដំណើរការ port trace ID និងពេលវេលា ខុសគ្នារាល់ពេលដំណើរការ។ លំដាប់ replica
អាចចាប់ផ្តើមដោយ `B`. នេះជាលទ្ធផលពីការដំណើរការដែលបានកត់ត្រា៖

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

ខ្សែ `[A#9:502 -> B#10:200]` បង្ហាញ replica, JSON-RPC `id`និង
ស្ថានភាព HTTP សម្រាប់ការប៉ុនប៉ងនីមួយៗ។ លេខកូដចេញរបស់ Windows សម្រាប់ដំណើរការដែលត្រូវបានបិទគឺ
`1`. លេខកូដចេញ `70` មកពី test hook ដែលធ្វើឱ្យ replica គាំងបន្ទាប់ពីវា
commit។

## ហេតុអ្វីមិនត្រូវការភាពស្អិតជាប់នឹងសម័យ

លក្ខណៈបច្ចេកទេសកំណត់ឱ្យ MCP ជាពិធីការគ្មានសភាព។ ក្នុង
[ភាពគ្មានសភាព](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ម៉ាស៊ីនមេ **មិនគួរ** តម្រូវឱ្យ client ប្រើការតភ្ជាប់ដដែល ឬ
ដំណើរការដដែលទេ ហើយសភាពដែលលាតសន្ធឹងលើសំណើជាច្រើន **ត្រូវតែ** ត្រូវបានយោងដោយ
អត្តសញ្ញាណដែល client ផ្ញើក្នុងសំណើនីមួយៗ។
[ការដឹកជញ្ជូន Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
បានដក session កម្រិតពិធីការចេញ ដូច្នេះមិនមាន `Mcp-Session-Id` សម្រាប់ធ្វើ routing ទេ។

ដូច្នេះ កូដរបស់អ្នកមានការងារពីរ៖

1. **រក្សាទុកសភាពនៅខាងក្រៅដំណើរការ.** replica ទាំងពីរបើកឯកសារ SQLite ដូចគ្នា។
   ការហៅឧបករណ៍នីមួយៗបើក transaction ខ្លីផ្ទាល់ខ្លួន ហើយការសរសេរប្រើ
   `BEGIN IMMEDIATE`ដូច្នេះដំណើរការទាំងពីរមិនអាចធ្វើឱ្យការសរសេរមិនទាន់ចប់ជាន់គ្នាបានទេ។
2. **ផ្ទៀងផ្ទាត់សិទ្ធិរាល់ពេលប្រើ handle.** `create_basket` ត្រឡប់
   ដែលមិនអាចទាយបាន `basket_id`ហើយ store កត់ត្រា principal ដែលជាម្ចាស់
   វា។ `view_basket` និង `add_item` ស្វែងរកកន្ត្រក *និង* ម្ចាស់។ bob
   ទទួលបាន `Basket unavailable` ចម្លើយដូចគ្នាសម្រាប់កន្ត្រករបស់អ្នកដទៃ និងសម្រាប់កន្ត្រកដែល
   មិនមាន ដូច្នេះកំហុសនេះមិនបញ្ជាក់ថា handle នោះ
   មានពិតទេ។

ដោយសារការងារទាំងពីរស្ថិតនៅក្នុងកូដ និងទិន្នន័យ ការកំណត់ Azure Container Apps សម្រាប់
[ភាពស្អិតជាប់នឹងសម័យ](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
នៅតែប្រើតម្លៃលំនាំដើមរបស់វា `none`.

## ចាប់ផ្ដើម replica ឡើងវិញ ហើយរក្សាសភាព

`fleet.kill("A")` បញ្ចប់ដំណើរការរបស់ replica A។ ការព្យាយាមភ្ជាប់របស់ balancer
បរាជ័យ ដូច្នេះវាផ្ញើសំណើទៅ B ដែលអានកន្ត្រកពី store។
`fleet.restart("A")` ចាប់ផ្តើមដំណើរការថ្មីមួយ ជាមួយលេខសម្គាល់ដំណើរការថ្មី និង
port ថ្មី ហើយ balancer ត្រូវបានជូនដំណឹងអំពីអាសយដ្ឋានថ្មី។ បន្ទាប់មក A ដែលបានចាប់ផ្តើមឡើងវិញ បម្រើ
កន្ត្រកដែលវាមិនធ្លាប់ឃើញការបង្កើត។ នេះជាលក្ខណៈសម្បត្តិនៃការពង្រីកសមត្ថភាព៖ គ្មាន replica
ជាម្ចាស់អ្វីមួយទេ។

## Retry ដោយគ្មានផលប៉ះពាល់ស្ទួន

ករណីបរាជ័យដ៏គ្រោះថ្នាក់គឺ replica ដែល commit រួច ហើយស្លាប់មុនពេលវា
ឆ្លើយតប។ test hook ធ្វើដូច្នេះចំពោះការហៅ `cheese` ៖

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

ច្បាប់ពីរធ្វើឱ្យការសាកល្បងឡើងវិញមានសុវត្ថិភាព៖

- **JSON-RPC ថ្មីមួយ `id` សម្រាប់ការប៉ុនប៉ងនីមួយៗ.** គឺ `id` ផ្គូផ្គងការឆ្លើយតប
  តែជាមួយសំណើរបស់វាប៉ុណ្ណោះ។ លក្ខណៈបច្ចេកទេសតម្រូវឱ្យវាខុសពីសំណើណាមួយ
  ដែលអ្នកផ្ញើកំពុងរង់ចាំ ហើយវាមិនប្រាប់ថាការងារនោះ
  បានកើតឡើងរួចហើយឬអត់ទេ។ SDK បង្កើត `id` ថ្មីសម្រាប់ការប៉ុនប៉ងនីមួយៗ ដូច្នេះកុំ
  ប្រើ `id` ដើម្បីរកឃើញសំណើស្ទួន។
- **ប្រើសោប្រតិបត្តិការដដែលសម្រាប់ចេតនាដដែល.** `add_item` ហើយ
  `create_basket` តម្រូវឱ្យមាន `operation_key`. store រក្សាទុកសោនីមួយៗ តាម
  principal ជាមួយ fingerprint នៃ arguments និងលទ្ធផល ក្នុង transaction ដូចគ្នា
  នឹងការផ្លាស់ប្តូរ។ ការធ្វើម្តងទៀតដោយប្រើ arguments ដូចគ្នា នឹងត្រឡប់លទ្ធផល
  ដែលបានរក្សាទុក ជាមួយ `replayed: true`. ការធ្វើម្តងទៀតដោយប្រើ *arguments ខុសគ្នា* នឹងត្រូវបាន
  បដិសេធជាមួយ `Operation key already used for a different request`.

`client.py` retry តែឧបករណ៍អានតែប៉ុណ្ណោះ ឬការហៅដែលមានសោប្រតិបត្តិការប៉ុណ្ណោះ។
សោ និងកន្ត្រកមានពេលផុតកំណត់ ដូច្នេះទំហំ store នៅតែមានដែនកំណត់។

## ភ្ជាប់ trace ឆ្លងកាត់ replica

លក្ខណៈបច្ចេកទេសបម្រុងទុក `traceparent`, `tracestate`និង `baggage` សោ
នៅក្នុង [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
សម្រាប់ W3C Trace Context។ `client.py` ផ្ញើ trace ID មួយសម្រាប់ប្រតិបត្តិការទាំងមូល និង span ID ថ្មីមួយសម្រាប់ការប៉ុនប៉ងនីមួយៗ៖ `cheese`
ប្រតិបត្តិការ

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

balancer កត់ត្រា trace ID ដែលវាបានបញ្ជូនបន្ត ហើយ replica នីមួយៗសរសេរបន្ទាត់ log JSON
`tool_call` ជាមួយ `trace_id`, `parent_span_id`, `jsonrpc_id`និង
`operation_key`. ក្នុងលទ្ធផលដែលរំពឹងទុក replica A កត់ត្រា
ការប៉ុនប៉ងដែលបាន commit ហើយ replica B កត់ត្រាការចាក់ឡើងវិញ ទាំងពីរនៅក្រោម trace
`ba68082fee58d280957fa593d06a6a0d`. ស្វែងរក ID នោះ នោះអ្នកនឹងទទួលបាន span ទាំងពីរ។
ដែលមានទម្រង់មិនត្រឹមត្រូវ `traceparent` ត្រូវបានមិនអើពើ ហើយ replica ចាប់ផ្តើម trace ថ្មី។

មន្ទីរពិសោធន៍នេះសរសេរបន្ទាត់ log ជំនួសឱ្យការនាំចេញ span របស់ OpenTelemetry ដូច្នេះអ្នក
អាចអានវាដោយមិនចាំបាច់មាន collector។ ឈ្មោះ field ត្រូវគ្នានឹងអ្វីដែល
exporter នឹងផ្ញើ។

## វាស់ latency ចំនួនការហៅ និងប្រតិបត្តិការ store

តារាង latency មានមួយជួរសម្រាប់ replica នីមួយៗ *ក្នុងដំណើរការ*, ដូច្នេះ replica ដែលចាប់ផ្ដើមឡើងវិញ
ទទួលបានជួរថ្មី៖

- **ពេលចាប់ផ្តើម ms**: ពីការបង្កើតដំណើរការរហូតដល់វាមានសុខភាពល្អ `/healthz`.
- **ពេលត្រជាក់ ms**: សំណើ MCP ដំបូងដែលដំណើរការនោះបានបម្រើ។
- **Warm p50 ms**: តម្លៃមេដ្យាននៃការហៅដែលនៅសល់។
- **សំណើ** និង **ប្រតិបត្តិការ store**: ដែល client រាប់ តាម
  route របស់ `/stats` replica នីមួយៗ និងតាមបន្ទាត់ log។ តេស្តពិនិត្យថា
  ចំនួនទាំងបីត្រូវគ្នា។

ទាំងនេះជាការវាស់វែង loopback នៅលើម៉ាស៊ីនតែមួយ។ វាបង្ហាញថាពេលវេលាត្រូវចំណាយទៅលើអ្វី
ដូចជាការចាប់ផ្តើម interpreter ប៉ុន្តែវាមិនមែនជា latency របស់ cloud ទេ។ តេស្តពិនិត្យ
invariants មិនមែនកម្រិតពេលវេលាទេ៖ replica ទាំងពីរបានបម្រើ ហើយសភាពនៅតែមាន។

## ប៉ាន់ស្មានចំណាយពីអ្វីដែលអ្នកបានវាស់

`cost_estimate.py` គឺជា **ការប៉ាន់ស្មាន**, ដែលមានស្លាកថាជាការអនុវត្តផ្នែកវិស្វកម្ម។ វា
មិនមែនជាវិក្កយបត្រ បញ្ជីតម្លៃ ឬតម្រូវការពិធីការទេ៖

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

វគ្គសិក្សាមិនផ្តល់តម្លៃមកជាមួយទេ ព្រោះតម្លៃប្រែប្រួល និងអាស្រ័យលើតំបន់ និង
រូបិយប័ណ្ណ។ ចម្លង `prices.example.json` ទៅ `prices.json`បំពេញតម្លៃឯកតា
ពីទំព័រតម្លៃ Azure ដែលបានភ្ជាប់ ហើយដំណើរការ៖

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ការប៉ាន់ស្មានប្រើទំហំ vCPU និង memory ដែលត្រូវគ្នានឹង `infra/main.bicep`. វា
មិនដកការផ្តល់ឥតគិតថ្លៃប្រចាំខែចេញទេ ព្រោះការផ្តល់នោះត្រូវបានចែករំលែកដោយ
app ទាំងអស់ក្នុង subscription របស់អ្នក។ ការពង្រីកតាមសមាមាត្រលើសការប៉ាន់ស្មាន compute សម្រាប់ app ដែលរវល់ ហើយ
ប៉ាន់ស្មានទាបពេកនៅពេល `minReplicas` រក្សា replica ទំនេរឱ្យដំណើរការ ដូច្នេះប្រៀបធៀបវា
ជាមួយតួលេខពិត ប្រសិនបើអ្នកដាក់ឱ្យប្រើ។

## stream ដែលដំណើរការយូរ ប្រៀបធៀបនឹងកម្រិតកំណត់នៃ hosting

ការហៅឧបករណ៍ខ្លីៗសមនឹង host ស្ទើរតែគ្រប់ប្រភេទ។ `subscriptions/listen` stream គឺ
ខុសគ្នា៖ វាជាសំណើតែមួយដែលការឆ្លើយតបរបស់វានៅតែបើក។

| សំណួរ | `subscriptions/listen` (ពិធីការ) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| តើសំណើតែមួយអាចដំណើរការបានយូរប៉ុនណា? | គ្មានដែនកំណត់អតិបរមាតាមពិធីការ។ stream នៅតែបើករហូតដល់ client បោះបង់ ម៉ាស៊ីនមេបញ្ចប់វា ឬការដឹកជញ្ជូនបិទ។ | Ingress [ពេលអស់កំណត់នៃសំណើគឺ 240 វិនាទី](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium ingress ដែលដំណើរការលើ workload profile ពិសេសដែលគិតថ្លៃ បន្ថែម [ពេលអស់កំណត់នៃសំណើនៅពេលអសកម្ម 4–30 នាទី](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (លំនាំដើម 4). | មុខងារដែលកេះដោយ HTTP ត្រូវតែឆ្លើយតបក្នុងរយៈពេល [230 វិនាទី](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) លើគ្រប់គម្រោង។ បន្ទាប់ពីនោះ អ្នកហៅនឹងទទួលបាន `502` ខណៈពេលដែលមុខងារនៅតែដំណើរការ។ |
| ដែនកំណត់ពេលដំណើរការដាច់ដោយឡែក | គ្មាន។ | គ្មានក្នុងមួយសំណើ លើសពី ingress ទេ។ Replica ដំណើរការរហូតដល់វាត្រូវបានបន្ថយចំនួន។ | ពេលអស់កំណត់មុខងារ៖ Consumption គឺ 5 នាទីតាមលំនាំដើម និងអតិបរមា 10 នាទី។ Flex Consumption, Premium និង Dedicated៖ 30 នាទីតាមលំនាំដើម។ |
| តើមានអ្វីកើតឡើងនៅពេល stream បញ្ចប់ដោយមិនបានរំពឹងទុក? | ការដឹកជញ្ជូន [បិទដោយគ្មានលទ្ធផលបញ្ចប់](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Client អាចភ្ជាប់ឡើងវិញ ត្រូវផ្ញើ `subscriptions/listen` ម្តងទៀត ហើយគួរទាញយកសភាពបច្ចុប្បន្ន ព្រោះការជូនដំណឹងដែលខកខានមិនត្រូវបានចាក់ឡើងវិញទេ។ | ច្បាប់ពិធីការដូចគ្នា។ ការបន្ថយចំនួន replica ឬ revision ថ្មីក៏អាចបញ្ចប់ stream ដែលនៅបើកផងដែរ។ | ច្បាប់ពិធីការដូចគ្នា ប៉ុន្តែជួបញឹកញាប់ជាងច្រើន។ |
| សមស្របសម្រាប់មន្ទីរពិសោធន៍នេះ | មិនបានប្រើទេ។ ឧបករណ៍ក្នុងមន្ទីរពិសោធន៍នេះជាការហៅខ្លីៗ។ | សមស្របសម្រាប់ការហៅខ្លីៗ។ stream វែងៗត្រូវការ client ដែលភ្ជាប់ឡើងវិញ និងទាញយកទិន្នន័យម្តងទៀត។ | ការហៅខ្លីៗសមស្រប។ stream ស្តាប់បន្តដែលមានអាយុកាលវែងមិនសមនឹងកម្រិតកំណត់ HTTP ទេ។ |

កម្រិតកំណត់នៃ hosting គឺជាការពិតរបស់ platform។ ថាតើគួរទទួលយកការភ្ជាប់ឡើងវិញញឹកញាប់ឬអត់ គឺជា
ការអនុវត្តផ្នែកវិស្វកម្ម មិនមែនជាតម្រូវការពិធីការទេ។ ថាតើកម្រិតកំណត់ 240 វិនាទីរបស់
Container Apps បញ្ចប់ stream ដែលបន្តផ្ញើព្រឹត្តិការណ៍ឬអត់ មិនទាន់ត្រូវបានផ្ទៀងផ្ទាត់
នៅទីនេះទេ។ សាកល្បងវានៅលើការដាក់ឱ្យប្រើរបស់អ្នកផ្ទាល់ មុនពេលពឹងផ្អែកលើវា។

## ជាជម្រើស៖ ដាក់ឱ្យប្រើនៅលើ Azure Container Apps ដោយសន្សំសំចៃ

> [!IMPORTANT]
> **ការដាក់ឱ្យប្រើដែលមិនបានផ្ទៀងផ្ទាត់.** អ្នកនិពន្ធវគ្គសិក្សាបានចងក្រង និងពិនិត្យ lint
> `infra/main.bicep` ដោយប្រើ Bicep CLI 0.49.2 ប៉ុន្តែមិនបានបង្កើត image ឬ
> ដាក់ពង្រាយវា។ ជំហានទាំងនេះបង្កើតធនធានដែលមានការគិតថ្លៃ៖
> container registry ប្រភេទ Basic, គណនីផ្ទុកទិន្នន័យមួយ, workspace Log Analytics មួយ និង
> container app មួយ។ ថវិកានឹងផ្ញើការជូនដំណឹង ប៉ុន្តែមិនបញ្ឈប់ការចំណាយទេ ហើយទិន្នន័យថ្លៃដើម
> អាចយឺតរហូតដល់ 8–24 ម៉ោង។ លុបធនធានទាំងអស់ចោលនៅពេលអ្នកបញ្ចប់។

`infra/main.bicep` រក្សាការដាក់ពង្រាយឱ្យតូច៖

- `minReplicas: 0` តាមលំនាំដើម ដូច្នេះកម្មវិធី [ធ្វើមាត្រដ្ឋានចុះដល់សូន្យ](https://learn.microsoft.com/azure/container-apps/scale-app)
  ហើយមិនគិតថ្លៃការប្រើប្រាស់នៅពេលទំនេរទេ។
- `maxReplicas: 2`, ដែលជាចំនួនអតិបរមាដែលពុម្ពអនុញ្ញាត។
- ភាពស្អិតជាប់នៃសម័យ `none`, របៀបកែប្រែតែមួយ និង 0.25 vCPU ជាមួយ 0.5 GiB ក្នុងមួយ
  replica។
- កំណត់ពិដានការបញ្ចូលទិន្នន័យប្រចាំថ្ងៃរបស់ Log Analytics និងរក្សាទុកទិន្នន័យរយៈពេល 30 ថ្ងៃ។
- ថវិកាប្រចាំខែដែលមានការជូនដំណឹងនៅ 50% និង 90% នៃថ្លៃដើមជាក់ស្តែង និងនៅ 100% នៃ
  ថ្លៃដើមដែលបានព្យាករណ៍។
- រូបភាពដែលទាញយកដោយប្រើអត្តសញ្ញាណដែលបានគ្រប់គ្រង និងតូខឹន bearer ចៃដន្យដែលបានបញ្ជូនជា
  សម្ងាត់។ ម៉ាស៊ីនមេបដិសេធមិនចាប់ផ្តើម ប្រសិនបើមិនប្រើ loopback ជាមួយតូខឹន
  សាកល្បងសាធារណៈ។

> [!WARNING]
> ពុម្ពនេះភ្ជាប់ឯកសារ SQLite ពី Azure Files share។ វាធ្វើឱ្យ
> លំហាត់នេះមានតែផ្នែកប្រែប្រួលមួយប៉ុណ្ណោះ ប៉ុន្តែការប្រើ SQLite លើប្រព័ន្ធឯកសារបណ្តាញគឺ
> មានសុវត្ថិភាពតែសម្រាប់ការប្រើប្រាស់ស្របគ្នាក្នុងបរិមាណទាបប៉ុណ្ណោះ តាម
> [ការណែនាំផ្ទាល់របស់ SQLite](https://www.sqlite.org/useovernet.html)។ សម្រាប់
> ចរាចរណ៍ពិត សូមដាក់កិច្ចសន្យាផ្ទុកទិន្នន័យដដែលទៅក្នុងមូលដ្ឋានទិន្នន័យដែលបានគ្រប់គ្រង។

ដាក់ពង្រាយដោយប្រើ PowerShell 7 និង Azure CLI។ `az acr build` បង្កើតរូបភាពនៅក្នុង
Azure ដូច្នេះអ្នកមិនចាំបាច់ប្រើ Docker ទេ៖

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

ស្គ្រីបបង្ហាញ MCP URL ហើយកំណត់ `TWO_REPLICAS_TOKEN` និង
`TWO_REPLICAS_BOB_TOKEN` នៅក្នុងសម័យ PowerShell របស់អ្នក ដោយមិនបង្ហាញតម្លៃទាំងនោះ។

ដើម្បីវាស់ replica ក្តៅចំនួនពីរ សូមបង្កើនចំនួនអប្បបរមាតែក្នុងអំឡុងពេលវាស់ប៉ុណ្ណោះ៖

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

ដើម្បីវាស់ការចាប់ផ្តើមត្រជាក់ សូមរង់ចាំរហូតដល់កម្មវិធីធ្វើមាត្រដ្ឋានចុះដល់សូន្យ។ ការបន្ថយចំនួន replica
កើតឡើងបន្ទាប់ពីរយៈពេលរង់ចាំ ដូច្នេះសូមពិនិត្យដោយប្រើ
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
បន្ទាប់មកដំណើរការកម្មវិធី client ម្តងទៀត។ សំណើដំបូងរបស់វារួមបញ្ចូលការចាប់ផ្តើម replica។

ឈ្មោះ replica ទាញយកពីអថេរបរិស្ថាន `CONTAINER_APP_REPLICA_NAME` ។
ប្រតិបត្តិការផ្ទុកទិន្នន័យ និងការផ្គូផ្គង trace មកពី
[កំណត់ហេតុកុងសូលនៅក្នុង Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

វាស់ថ្លៃដើមពិតនៅក្នុង Azure portal៖ បើក **ការគ្រប់គ្រងថ្លៃដើម** > **ការវិភាគ
ថ្លៃដើម**, កំណត់វិសាលភាពជា resource group របស់អ្នក ដាក់ជាក្រុមតាម **ម៉ែត្រ**, ហើយប្រើ
កម្រិតលម្អិតប្រចាំថ្ងៃ។ ប្រៀបធៀបវាជាមួយលទ្ធផល `cost_estimate.py` របស់អ្នក ហើយកែសម្រួល
ការសន្មតរបស់អ្នក។ ទុកពេលមួយថ្ងៃឱ្យទិន្នន័យមកដល់។

លុបធនធានទាំងអស់ចោល៖

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

ពាក្យបញ្ជាទីពីរបង្ហាញ `false` នៅពេលការលុបចប់។

## ផ្ទៀងផ្ទាត់

ដំណើរការតេស្តពី `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

លទ្ធផលដែលរំពឹងទុក៖ `7 passed`. តេស្តនីមួយៗចាប់ផ្តើម replica មួយគូដោយឡែក ដូច្នេះ
ឈុតតេស្តចំណាយពេលមួយឬពីរនាទី។ បន្ថែម `-s` ដើម្បីមើលតារាងរយៈពេលឆ្លើយតប។

| លក្ខណៈវិនិច្ឆ័យ | តេស្ត |
| --- | --- |
| ការហៅប្តូរវេនគ្នារវាងដំណើរការពីរ ហើយ handle ពី replica មួយអាចប្រើបានលើ replica មួយទៀត ដោយមិនចាំបាច់មាន session header | `test_calls_alternate_and_handle_works_on_both_replicas` |
| principal មួយទៀតត្រូវបានបដិសេធលើ replica ទាំងពីរ ហើយសំណើដែលគ្មានតូខឹនទទួលបាន `401` | `test_other_principal_is_denied_on_either_replica` |
| បញ្ឈប់ replica ដែលបង្កើត handle បន្តធ្វើការលើ replica មួយទៀត ចាប់ផ្តើមវាឡើងវិញ ហើយអាន state ដដែលលើទាំងពីរ; bob នៅតែត្រូវបានបដិសេធ | `test_recycling_a_replica_preserves_authorized_state` |
| ការគាំងបន្ទាប់ពី commit ត្រូវបានសាកល្បងម្តងទៀតដោយប្រើ JSON-RPC ថ្មី `id` និងសោប្រតិបត្តិការដដែល ដោយមិនបង្កើតធាតុស្ទួន; ការប្រើសោដដែលជាមួយអាគុយម៉ង់ផ្សេងត្រូវបានបដិសេធ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Trace ID មួយភ្ជាប់ balancer និង replica ទាំងពីរ; សំណើ `traceparent` មិនត្រឹមត្រូវចាប់ផ្តើម trace ថ្មី | `test_traceparent_correlates_spans_across_replicas` |
| រយៈពេលឆ្លើយតបពេលត្រជាក់និងក្តៅ ចំនួនសំណើក្នុងមួយ replica និងប្រតិបត្តិការផ្ទុកទិន្នន័យ ត្រូវបានវាស់ រាប់តាមវិធីបី និងបញ្ចូលក្នុងការប៉ាន់ប្រមាណដែលមានស្លាក | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| replica ដែលភ្ជាប់ក្រៅ loopback បដិសេធតូខឹនសាកល្បងសាធារណៈ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

សាកល្បងចំណេះដឹងរបស់អ្នក៖

- ហេតុអ្វីបានជា balancer អាចប្តូរទៅប្រើជំនួសនៅពេលមានកំហុសការតភ្ជាប់ ប៉ុន្តែមិនអាចប្តូរបានក្រោយពេលវា
  បានផ្ញើសំណើ?
- តើមានអ្វីខុសប្រសិនបើការសាកល្បងម្តងទៀតប្រើសោប្រតិបត្តិការដដែល ប៉ុន្តែប្តូរ
  ធាតុ?
- តើលេខណាខ្លះក្នុងតារាងនឹងផ្លាស់ប្តូរនៅលើ Azure ហើយលេខណាខ្លះនឹងនៅ
  ដដែល?

## ប្រភពឯកសារយោង

លក្ខណៈបញ្ជាក់ (2026-07-28):

- [ភាពគ្មានស្ថានភាព](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  និង [`_meta` បរិបទ trace](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [ការដឹកជញ្ជូន Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [ការជាវ និងការបោះបង់](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([កំណែចេញផ្សាយ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, និង `streamable_http_app()` ជាមួយ
  `stateless_http=True` និង `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` បញ្ជូនរបស់ client `_meta`, រួមទាំង
  `traceparent`: `src/mcp/server/mcpserver/context.py` និង
  `src/mcp/server/context.py`.
- JSON-RPC ថ្មី `id` សម្រាប់សំណើនីមួយៗ៖ `src/mcp/shared/jsonrpc_dispatcher.py`.
- កំហុស `502` ពី balancer ត្រូវបានបង្ហាញជា `MCPError` ជាមួយកូដ `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure នៅលើ Microsoft Learn៖

- [ទិដ្ឋភាពទូទៅនៃ Ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [ភាពស្អិតជាប់នៃសម័យ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  និង [ការកំណត់ ingress របស់បរិស្ថាន](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [ច្បាប់ធ្វើមាត្រដ្ឋាន និងដែនកំណត់ replica](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ការស្ទង់សុខភាព](https://learn.microsoft.com/azure/container-apps/health-probes),
  និង [ការភ្ជាប់ Azure Files storage](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ការទូទាត់ និងឥណទានឥតគិតថ្លៃ](https://learn.microsoft.com/azure/container-apps/billing)
  និង [អថេរបរិស្ថានដែលមានស្រាប់](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [រយៈពេលអស់សុពលភាពរបស់ Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  និង [ដែនកំណត់ HTTP trigger](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [បង្កើតថវិកា](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  និង [ពិដានប្រចាំថ្ងៃរបស់ Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- តម្លៃ៖ [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), និង
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

អ្នកនិពន្ធវគ្គសិក្សាបានចងក្រង និងពិនិត្យ lint `infra/main.bicep` (ដោយប្រើ Bicep CLI 0.49.2,
គ្មានការព្រមាន) ហើយបាន parse `infra/deploy.ps1` ដោយគ្មានកំហុស។ មិនបានផ្ទៀងផ្ទាត់៖
ការដាក់ពង្រាយពុម្ព ការបង្កើតរូបភាព ការដំណើរការស្គ្រីបដាក់ពង្រាយ
ការចាក់សោ SQLite នៅលើ Azure Files ការលុបថវិកា សំណួរ KQL ថ្លៃដើមពិត
និងរបៀបដែល Container Apps ឬ Functions ដោះស្រាយ `subscriptions/listen`
stream វែង។

## ជំហានបន្ទាប់

ត្រឡប់ទៅ [មន្ទីរពិសោធន៍ 10 យុទ្ធសាស្ត្រដាក់ពង្រាយ](../README.md), ឬអាន
[ធ្វើមាត្រដ្ឋានកម្មវិធី MCP ដែលគ្មានស្ថានភាព](../../../05-AdvancedTopics/mcp-scaling/README.md)
សម្រាប់លំនាំប្រើប្រាស់ក្នុងបរិស្ថានផលិតកម្ម។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->