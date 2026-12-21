# రెండు నిజమైన ప్రతిరూపాలపై ఒకే కాల్‌ను అమలు చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ ఐచ్ఛిక పాఠం విస్తరించేది [ల్యాబ్ 10, డిప్లాయ్‌మెంట్ వ్యూహాలు](../README.md). మీరు ప్రారంభించేది
రెండు MCP సర్వర్‌లను వేర్వేరు ఆపరేటింగ్-సిస్టమ్ ప్రాసెస్‌లుగా అమలు చేసి, వాటి ముందు రౌండ్-రాబిన్ ప్రాక్సీని
ఉంచి, రెండింటికీ ఒకే స్టోర్‌ను ఇస్తారు. ఆ తర్వాత వాటిలో ఒకదాన్ని ఉద్దేశపూర్వకంగా
విఫలం చేసి, మీ కాలర్‌కు అది తెలియదని నిర్ధారిస్తారు.

ఇద్దరు అటెండెంట్లు, ఒకే ర్యాక్ ఉన్న కోట్ చెక్‌ను ఊహించండి. మీ టికెట్ నంబర్
అటెండెంట్ జ్ఞాపకంలో కాకుండా ర్యాక్‌లో ఉంటుంది, కాబట్టి ఏ అటెండెంట్ అయినా మీ
కోటును తీసివ్వగలరు. అయినా అటెండెంట్ టికెట్ మీదేనని తనిఖీ చేస్తారు. ఒక అటెండెంట్
విరామానికి వెళ్లినా, మరొకరు అదే ర్యాక్ నుంచి పని కొనసాగిస్తారు.

స్థానిక భాగానికి 45–60 నిమిషాలు కేటాయించండి. Azure భాగం ఐచ్ఛికం.

## మీరు నేర్చుకునేవి

- 2026-07-28 సర్వర్‌కు సెషన్ అఫినిటీ ఎందుకు అవసరం లేదు, దాని స్థానంలో ఏముంటుంది.
- సర్వర్ జారీ చేసిన హ్యాండిల్‌ను సృష్టించిన కాలర్‌కే ఎలా కట్టిపెడతారు,
  ప్రతి ప్రతిరూపంలోనూ.
- ప్రతిరూపం కమిట్ చేసిన తర్వాత మరణిస్తే సురక్షితంగా మళ్లీ ప్రయత్నించడం ఎలా: కొత్త JSON-RPC
  `id`, అదే అప్లికేషన్ ఆపరేషన్ కీ, డూప్లికేట్ సైడ్ ఎఫెక్ట్ లేకుండా.
- W3C `traceparent` లోని `_meta` వేర్వేరు
  ప్రతిరూపాల స్పాన్‌లను కలపడానికి ఎలా ఉపయోగపడుతుందో.
- కోల్డ్, వార్మ్ లేటెన్సీ, ప్రతి ప్రతిరూపానికి కాల్‌ల సంఖ్య, స్టోర్
  ఆపరేషన్‌లను ఎలా కొలిచి, ఆ లెక్కలను ఖర్చు *అంచనాగా*.
- దీర్ఘమైన `subscriptions/listen` స్ట్రీమ్, సర్వర్‌లెస్ కాల పరిమితులు ఎలా
  వేర్వేరు దిశల్లో లాగుతాయో.

## ముందస్తు అవసరాలు

- పూర్తి చేయండి [స్టేట్‌లెస్ అభ్యర్థనలు, స్పష్టమైన హ్యాండిళ్లు](../../../03-GettingStarted/17-stateless-core/README.md).
  ఈ ల్యాబ్‌లో ఇన్-ప్రాసెస్ ప్రతిరూపాలను నిజమైన ప్రాసెస్‌లుగా మార్చుతారు.
- చదవండి [సబ్‌స్క్రిప్షన్‌లు, మార్పు ఈవెంట్‌లు](../../../03-GettingStarted/19-subscriptions/README.md)
  ఈ ల్యాబ్‌లోని తర్వాతి తులనాత్మక పట్టిక కోసం.
- CPython 3.13.17 (కోర్సు లక్ష్యం) మరియు `mcp==2.3.0`. రికార్డు చేసిన అమలులు
  Windowsలో CPython 3.13.14 ఉపయోగించాయి.
- స్థానిక భాగానికి Docker, క్లౌడ్ ఖాతా, మోడల్ API లేదా ఆధారాలు అవసరం లేదు.

## ఫిక్చర్ పరస్పరం ఎలా సరిపోతుంది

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

| ఫైల్ | పాత్ర |
| --- | --- |
| `server.py` | ఒక ప్రతిరూపం. స్టేట్‌లెస్ Streamable HTTP `MCPServer` JSON ప్రతిస్పందనలతో. టూల్స్ `create_basket`, `add_item`, మరియు `view_basket`. బేరర్ టోకెన్‌ను ఒక ప్రిన్సిపల్‌కు మ్యాప్ చేసి, `x-replica` మరియు `x-replica-pid` ప్రతిస్పందన హెడర్‌లను జోడించి, వీటిని అందిస్తుంది `/healthz`. |
| `balancer.py` | చిన్న రౌండ్-రాబిన్ రివర్స్ ప్రాక్సీ. ఇది కాలర్‌ను ఏ ప్రతిరూపానికీ స్థిరంగా కట్టిపెట్టదు. కనెక్ట్ కాలేకపోతే, తదుపరి ప్రతిరూపాన్ని ప్రయత్నిస్తుంది. అభ్యర్థన పంపిన తర్వాత ప్రతిరూపం మరణిస్తే, ఇది `502` తో `x-upstream-error: after-send`తిరిగి ఇస్తుంది, ఎందుకంటే టూల్ కమిట్ అయిందో లేదో దీనికి తెలియదు. |
| `fleet.py` | రెండు ప్రతిరూపాలు, లోడ్ బ్యాలెన్సర్‌ను తాత్కాలిక లూప్‌బ్యాక్ పోర్ట్‌లపై ప్రారంభించి, `/healthz` గడువుతో వేచి ఉండి, ప్రతిరూపాన్ని నిలిపివేస్తుంది లేదా పునఃప్రారంభిస్తుంది. |
| `client.py` | సన్నివేశాన్ని అమలు చేసి, ప్రతి అభ్యర్థనను ఏ ప్రతిరూపం అందించిందో నమోదు చేసి, సురక్షితంగా మళ్లీ ప్రయత్నించి, కొలతలను ముద్రిస్తుంది. |
| `cost_estimate.py` | కొలిచిన లెక్కలను లేబుల్ చేసిన ఖర్చు అంచనాగా మారుస్తుంది. |
| `test_two_replicas.py` | ఇన్‌వేరియంట్‌లను నిరూపించే ఏడు పరీక్షలు. |
| `Dockerfile`, `../infra/` | ఐచ్ఛిక Azure Container Apps డిప్లాయ్‌మెంట్. కోర్సు రచయితలు అమలు చేయలేదు. |

బ్యాలెన్సర్ క్లయింట్-సైడ్ రౌండ్-రాబిన్ కాకుండా వేరే ప్రాసెస్. క్లయింట్-సైడ్
లూప్ ప్రతిరూపాలను తానే ఎంచుకోగలదు, కానీ అప్పుడు మీ క్లయింట్‌కు ప్రతిరూపాల
గురించి తెలుస్తుంది; నిజమైన లోడ్ బ్యాలెన్సర్ దాచేది అదే. ప్రాక్సీతో,
Azureలో ఉన్నట్లే క్లయింట్‌కు ఒకే URL కనిపిస్తుంది.

## దీన్ని అమలు చేయండి

రిపాజిటరీ రూట్ నుంచి:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS లేదా Linuxలో, ఉపయోగించండి `python3` ఒకవేళ `python` మీ పాత్‌లో లేకపోతే.

### ఆశించిన అవుట్‌పుట్

ప్రాసెస్ IDలు, పోర్ట్‌లు, ట్రేస్ IDలు, సమయాలు ప్రతి అమలులో మారుతాయి. ప్రతిరూపాల
క్రమం దీనితో ప్రారంభం కావచ్చు `B`. ఇది రికార్డు చేసిన అమలు నుంచి తీసుకున్నది:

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

ప్రతి `[A#9:502 -> B#10:200]` ట్రయల్‌లో ప్రతిరూపం, JSON-RPC `id`, మరియు
ప్రతి ప్రయత్నానికి HTTP స్థితి ఉంటాయి. నిలిపివేసిన ప్రాసెస్‌కు Windows ఎగ్జిట్ కోడ్
`1`అవుతుంది. ఎగ్జిట్ కోడ్ `70` కమిట్ చేసిన తర్వాత ప్రతిరూపాన్ని క్రాష్ చేసే టెస్ట్ హుక్ నుంచి
వస్తుంది.

## సెషన్ అఫినిటీ ఎందుకు అవసరం లేదు

స్పెసిఫికేషన్ MCPని స్టేట్‌లెస్ ప్రోటోకాల్‌గా చేస్తుంది. ఇందులో
[స్టేట్‌లెస్‌నెస్](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
సర్వర్‌లు **చేయకూడదు** క్లయింట్ అదే కనెక్షన్ లేదా ప్రాసెస్‌ను మళ్లీ ఉపయోగించాలని కోరడం, అలాగే అభ్యర్థనలను దాటి ఉండే స్థితి
ప్రతి అభ్యర్థనలో క్లయింట్ పంపే స్పష్టమైన **తప్పనిసరిగా** ఐడెంటిఫయర్‌తో సూచించబడాలి. ఈ
Streamable HTTP ట్రాన్స్‌పోర్ట్
[ప్రోటోకాల్-స్థాయి సెషన్‌లను తొలగించింది, కాబట్టి మార్గనిర్దేశం చేయడానికి](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ఏదీ `Mcp-Session-Id` లేదు.

దాంతో మీ కోడ్‌కు రెండు పనులు మిగులుతాయి:

1. **ప్రాసెస్ వెలుపల స్థితిని ఉంచండి.** రెండు ప్రతిరూపాలూ అదే SQLite ఫైల్‌ను తెరుస్తాయి.
   ప్రతి టూల్ కాల్ తన స్వంత చిన్న ట్రాన్సాక్షన్‌ను తెరుస్తుంది, రైట్లు
   `BEGIN IMMEDIATE`ఉపయోగిస్తాయి; కాబట్టి రెండు ప్రాసెస్‌లు సగం రైట్‌ను పరస్పరం కలపవు.
2. **హ్యాండిల్‌ను ఉపయోగించే ప్రతిసారీ అధికారం తనిఖీ చేయండి.** `create_basket` ఒక
   ఊహించలేని `basket_id`దాన్ని తిరిగి ఇస్తుంది, స్టోర్ దాని యజమాని ప్రిన్సిపల్‌ను నమోదు చేస్తుంది
   . `view_basket` మరియు `add_item` బాస్కెట్‌ను వెతుకుతాయి *మరియు* యజమానిని. bob
   ఇదే `Basket unavailable` ఇతరుల బాస్కెట్‌కు, లేదా లేని
   బాస్కెట్‌కు సమాధానాన్ని పొందుతాడు; అందువల్ల ఆ ఎర్రర్ హ్యాండిల్
   నిజమైనదని నిర్ధారించదు.

రెండు పనులూ కోడ్, డేటాలో ఉండటం వల్ల, Azure Container Apps‌లోని
[సెషన్ అఫినిటీ సెట్టింగ్](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
దాని డిఫాల్ట్ విలువలోనే ఉంటుంది, `none`.

## ప్రతిరూపాన్ని రీసైకిల్ చేసి స్థితిని కొనసాగించండి

`fleet.kill("A")` ప్రతిరూపం A ప్రాసెస్‌ను ముగిస్తుంది. బ్యాలెన్సర్ కనెక్షన్ ప్రయత్నం
విఫలమవుతుంది, కాబట్టి అది అభ్యర్థనను Bకి పంపుతుంది; B స్టోర్ నుంచి బాస్కెట్‌ను చదువుతుంది.
`fleet.restart("A")` కొత్త ప్రాసెస్ ID, కొత్త
పోర్ట్‌తో కొత్త ప్రాసెస్‌ను ప్రారంభిస్తుంది; బ్యాలెన్సర్‌కు కొత్త చిరునామా తెలియజేయబడుతుంది. పునఃప్రారంభించిన A, తాను సృష్టించబడటం చూడని
బాస్కెట్‌ను అందిస్తుంది. ఇదే స్కేల్-అవుట్ లక్షణం: ఏ ప్రతిరూపమూ
దేనికీ యజమాని కాదు.

## డూప్లికేట్ సైడ్ ఎఫెక్ట్ లేకుండా మళ్లీ ప్రయత్నించండి

ప్రమాదకరమైన వైఫల్యం ఏమిటంటే, ప్రతిరూపం కమిట్ చేసి, ఆ తర్వాత
సమాధానం ఇవ్వకముందే మరణించడం. టెస్ట్ హుక్ ఇదే పని చేస్తుంది `cheese` కాల్ కోసం:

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

రెండు నియమాలు మళ్లీ ప్రయత్నించడాన్ని సురక్షితం చేస్తాయి:

- **ప్రతి ప్రయత్నానికి కొత్త JSON-RPC `id` రిక్వెస్ట్ ID.** అనేది `id` ప్రతిస్పందనను
  దాని అభ్యర్థనతో మాత్రమే జత చేస్తుంది. పంపినవారు ఇంకా సమాధానం కోసం వేచి ఉన్న ఏ అభ్యర్థన IDకైనా ఇది భిన్నంగా ఉండాలని స్పెసిఫికేషన్ కోరుతుంది; పని
  ఇప్పటికే జరిగిందా లేదా అనే విషయాన్ని ఇది చెప్పదు. SDK ప్రతి ప్రయత్నానికి కొత్త
  ను కేటాయిస్తుంది; కాబట్టి డూప్లికేట్‌లను గుర్తించడానికి `id` దీనిని
  ఉపయోగించవద్దు `id` .
- **అదే ఉద్దేశానికి అదే ఆపరేషన్ కీ.** `add_item` మరియు
  `create_basket` తప్పనిసరి చేయండి `operation_key`. స్టోర్ ప్రతి కీని, ప్రతి
  ప్రిన్సిపల్‌కు, ఆర్గ్యుమెంట్‌ల వేలిముద్ర, ఫలితంతో సహా, మార్పు జరిగిన అదే ట్రాన్సాక్షన్‌లో భద్రపరుస్తుంది. అదే ఆర్గ్యుమెంట్‌లతో మళ్లీ వస్తే,
  నిల్వ చేసిన ఫలితాన్ని
  తో తిరిగి ఇస్తుంది `replayed: true`. వేరే *ఆర్గ్యుమెంట్‌లతో* మళ్లీ వస్తే
  తో తిరస్కరిస్తుంది `Operation key already used for a different request`.

`client.py` రీట్రైలు చదవడానికి మాత్రమే ఉన్న టూల్స్‌ను లేదా ఆపరేషన్ కీ ఉన్న కాల్‌లను మాత్రమే మళ్లీ ప్రయత్నిస్తుంది.
కీలు, బాస్కెట్‌ల గడువు ముగుస్తుంది; అందువల్ల స్టోర్ పరిమిత పరిమాణంలో ఉంటుంది.

## ప్రతిరూపాల మధ్య ట్రేస్‌లను పరస్పరం అనుసంధానించండి

స్పెసిఫికేషన్ `traceparent`, `tracestate`ను కేటాయించి, `baggage` కీలను
లో [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context కోసం ఉంచుతుంది. `client.py` మొత్తం `cheese`
ఆపరేషన్‌కు ఒక ట్రేస్ IDను, ప్రతి ప్రయత్నానికి కొత్త స్పాన్ IDను పంపుతుంది:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

బ్యాలెన్సర్ తాను ఫార్వర్డ్ చేసిన ట్రేస్ IDను లాగ్ చేస్తుంది; ప్రతి ప్రతిరూపం
`tool_call` ఉన్న JSON `trace_id`, `parent_span_id`, `jsonrpc_id`లాగ్ లైన్‌ను రాస్తుంది, అలాగే
`operation_key`ను కూడా. ఆశించిన అవుట్‌పుట్‌లో, ప్రతిరూపం A కమిట్ చేసిన
ప్రయత్నాన్ని, ప్రతిరూపం B రీప్లేను లాగ్ చేశాయి; రెండింటిలోనూ ట్రేస్
`ba68082fee58d280957fa593d06a6a0d`ఉంది. ఆ ID కోసం వెతికితే రెండు స్పాన్‌లూ లభిస్తాయి.
చెల్లని `traceparent` ను పట్టించుకోరు; ప్రతిరూపం కొత్త ట్రేస్‌ను ప్రారంభిస్తుంది.

ఈ ల్యాబ్ OpenTelemetry స్పాన్‌లను ఎగుమతి చేయకుండా లాగ్ లైన్‌లను రాస్తుంది; కాబట్టి
కలెక్టర్ లేకుండానే వాటిని చదవవచ్చు. ఫీల్డ్ పేర్లు ఎగుమతిదారు
పంపే వాటితో సరిపోతాయి.

## లేటెన్సీ, కాల్‌లు, స్టోర్ ఆపరేషన్‌లను కొలవండి

లేటెన్సీ పట్టికలో ప్రతి ప్రతిరూప *ప్రాసెస్‌కు*, ఒక వరుస ఉంటుంది; కాబట్టి పునఃప్రారంభించిన ప్రతిరూపానికి
కొత్త వరుస వస్తుంది:

- **ప్రారంభ సమయం ms**: ప్రాసెస్‌ను ప్రారంభించినప్పటి నుంచి ఆరోగ్యంగా ఉన్న `/healthz`.
- **కోల్డ్ ms**: ఆ ప్రాసెస్ అందించిన మొదటి MCP అభ్యర్థన.
- **వార్మ్ p50 ms**: మిగిలిన వాటి మధ్యస్థం.
- **అభ్యర్థనలు** మరియు **స్టోర్ ఆపరేషన్‌లు**: క్లయింట్, ప్రతి
  ప్రతిరూపం యొక్క `/stats` రూట్, లాగ్ లైన్‌ల ద్వారా లెక్కించబడతాయి. పరీక్షలు ఈ
  మూడు లెక్కలూ సరిపోతాయో తనిఖీ చేస్తాయి.

ఇవి ఒకే యంత్రంపై చేసిన లూప్‌బ్యాక్ కొలతలు. ఇంటర్‌ప్రెటర్ ప్రారంభం వంటి సమయం ఎక్కడ వెచ్చించబడుతుందో చూపుతాయి,
కానీ ఇవి క్లౌడ్ లేటెన్సీ కావు. పరీక్షలు సమయ పరిమితులను కాకుండా
ఇన్‌వేరియంట్‌లను తనిఖీ చేస్తాయి: రెండు ప్రతిరూపాలూ సేవలందించాయి, స్థితి నిలిచింది.

## కొలిచిన దాని నుంచి ఖర్చును అంచనా వేయండి

`cost_estimate.py` ఒక **అంచనా**, ఇది ఇంజినీరింగ్ ఆచరణగా లేబుల్ చేయబడింది. ఇది
బిల్లు, ధరల జాబితా లేదా ప్రోటోకాల్ అవసరం కాదు:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

కోర్సులో ధరలు ఇవ్వము; అవి మారుతాయి, ప్రాంతం మరియు
కరెన్సీపై ఆధారపడతాయి. కాపీ చేయండి `prices.example.json` ను `prices.json`కు, యూనిట్
ధరలను లింక్ చేసిన Azure ధరల పేజీల నుంచి పూరించి, అమలు చేయండి:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ఈ అంచనాలో `infra/main.bicep`కు సరిపోయే vCPU, మెమరీ పరిమాణాలు ఉపయోగిస్తారు. ఇది
నెలవారీ ఉచిత గ్రాంట్‌ను తీసివేయదు; ఎందుకంటే ఆ గ్రాంట్ మీ సబ్‌స్క్రిప్షన్‌లోని ప్రతి
యాప్‌కు ఉమ్మడిగా ఉంటుంది. బిజీ యాప్‌కు లీనియర్ స్కేలింగ్ కంప్యూట్‌ను ఎక్కువగా అంచనా వేస్తుంది;
అయితే `minReplicas` నిష్క్రియ ప్రతిరూపాలను అమలులో ఉంచినప్పుడు తక్కువగా అంచనా వేస్తుంది. కాబట్టి డిప్లాయ్ చేస్తే
నిజమైన సంఖ్యలతో పోల్చండి.

## దీర్ఘకాలం ఉండే స్ట్రీమ్‌లు మరియు హోస్టింగ్ పరిమితులు

చిన్న టూల్ కాల్‌లు దాదాపు ఏ హోస్ట్‌లోనైనా సరిపోతాయి. ఒక `subscriptions/listen` స్ట్రీమ్
వేరు: దాని ప్రతిస్పందన తెరిచి ఉండే ఒకే అభ్యర్థన అది.

| ప్రశ్న | `subscriptions/listen` (ప్రోటోకాల్) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| ఒక అభ్యర్థన ఎంతసేపు కొనసాగవచ్చు? | ప్రోటోకాల్ గరిష్ఠ పరిమితి లేదు. క్లయింట్ రద్దు చేసే వరకు, సర్వర్ ముగించే వరకు లేదా ట్రాన్స్‌పోర్ట్ మూసుకుపోయే వరకు స్ట్రీమ్ తెరిచి ఉంటుంది. | ఇన్‌గ్రెస్ [అభ్యర్థన గడువు 240 సెకన్లు](https://learn.microsoft.com/azure/container-apps/ingress-overview). బిల్ చేయబడే ప్రత్యేక వర్క్‌లోడ్ ప్రొఫైల్‌పై నడిచే ప్రీమియం ఇన్‌గ్రెస్, [నిష్క్రియ అభ్యర్థన గడువును 4–30 నిమిషాలకు](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (జోడిస్తుంది (డిఫాల్ట్ 4 నిమిషాలు).). | HTTP-ట్రిగర్ ఫంక్షన్ తప్పనిసరిగా [230 సెకన్లలో](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) ప్రతి ప్లాన్‌లో స్పందించాలి. ఆ తర్వాత కాలర్‌కు `502` వస్తుంది, ఫంక్షన్ మాత్రం నడుస్తూనే ఉంటుంది. |
| ప్రత్యేక అమలు పరిమితి | ఏదీ లేదు. | ఇన్‌గ్రెస్ పరిమితికి మించి ప్రతి అభ్యర్థనకు ఏదీ లేదు. స్కేల్-ఇన్ అయ్యేవరకు ప్రతిరూపాలు నడుస్తాయి. | ఫంక్షన్ గడువు: Consumptionలో డిఫాల్ట్ 5 నిమిషాలు, గరిష్ఠంగా 10. Flex Consumption, Premium, Dedicatedలో డిఫాల్ట్ 30 నిమిషాలు. |
| స్ట్రీమ్ అనుకోకుండా ముగిస్తే ఏమవుతుంది? | ట్రాన్స్‌పోర్ట్ [పూర్తి ఫలితం లేకుండానే మూసుకుపోతుంది](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). క్లయింట్ మళ్లీ కనెక్ట్ కావచ్చు, మళ్లీ `subscriptions/listen` పంపాలి; తప్పిపోయిన నోటిఫికేషన్‌లు మళ్లీ పంపబడవు కాబట్టి ప్రస్తుత స్థితిని పొందాలి. | అదే ప్రోటోకాల్ నియమాలు. స్కేల్-ఇన్ లేదా కొత్త రివిజన్ కూడా తెరిచి ఉన్న స్ట్రీమ్‌లను ముగించవచ్చు. | అదే ప్రోటోకాల్ నియమాలు, కానీ ఇది చాలా ఎక్కువగా జరుగుతుంది. |
| ఈ ల్యాబ్‌కు సరిపోతుందా | ఉపయోగించలేదు. ఈ ల్యాబ్‌లోని టూల్స్ చిన్న కాల్‌లు. | చిన్న కాల్‌లకు బాగా సరిపోతుంది. దీర్ఘ స్ట్రీమ్‌లకు మళ్లీ కనెక్ట్ అయి తిరిగి పొందే క్లయింట్ అవసరం. | చిన్న కాల్‌లు సరిపోతాయి. దీర్ఘకాలం వినే స్ట్రీమ్ HTTP పరిమితికి సరిపోదు. |

హోస్టింగ్ పరిమితులు ప్లాట్‌ఫారమ్ వాస్తవాలు. తరచుగా మళ్లీ కనెక్ట్ కావడాన్ని అంగీకరించాలా అనేది
ఇంజినీరింగ్ ఆచరణ, ప్రోటోకాల్ అవసరం కాదు. 240-సెకన్ల
Container Apps పరిమితి ఈవెంట్‌లను పంపుతూనే ఉండే స్ట్రీమ్‌ను కత్తిరిస్తుందా అనేది
ఇక్కడ ధృవీకరించలేదు. దానిపై ఆధారపడే ముందు మీ స్వంత డిప్లాయ్‌మెంట్‌లో పరీక్షించండి.

## ఐచ్ఛికం: పరిమిత బడ్జెట్‌తో Azure Container Apps‌కు డిప్లాయ్ చేయండి

> [!IMPORTANT]
> **ధృవీకరించని డిప్లాయ్‌మెంట్.** కోర్సు రచయితలు దీన్ని కంపైల్ చేసి లింట్ చేశారు
> `infra/main.bicep` Bicep CLI 0.49.2తో, కానీ ఇమేజ్‌ను బిల్డ్ చేయలేదు లేదా
> దాన్ని డిప్లాయ్ చేయండి. ఈ దశలు బిల్ అయ్యే వనరులను సృష్టిస్తాయి: ఒక Basic
> కంటైనర్ రిజిస్ట్రీ, ఒక స్టోరేజ్ ఖాతా, ఒక Log Analytics వర్క్‌స్పేస్, మరియు ఒక
> కంటైనర్ యాప్. బడ్జెట్ హెచ్చరికలు పంపుతుంది కానీ ఖర్చును ఆపదు, అలాగే ఖర్చు
> డేటా 8–24 గంటలు ఆలస్యంగా రావచ్చు. పూర్తయ్యాక అన్నింటినీ తొలగించండి.

`infra/main.bicep` డిప్లాయ్‌మెంట్‌ను చిన్నదిగా ఉంచుతుంది:

- `minReplicas: 0` డిఫాల్ట్‌గా, తద్వారా యాప్ [సున్నాకు స్కేల్ అవుతుంది](https://learn.microsoft.com/azure/container-apps/scale-app)
  మరియు నిష్క్రియంగా ఉన్నప్పుడు వినియోగ ఛార్జీలు ఉండవు.
- `maxReplicas: 2`, టెంప్లేట్ అనుమతించే గరిష్ఠ పరిమితి.
- సెషన్ అఫినిటీ `none`, సింగిల్ రివిజన్ మోడ్, మరియు ప్రతి
  రెప్లికాకు 0.25 vCPU, 0.5 GiB.
- Log Analytics రోజువారీ ఇంజెషన్ పరిమితి మరియు 30 రోజుల నిల్వ.
- వాస్తవ ఖర్చులో 50%, 90% వద్ద మరియు అంచనా ఖర్చులో 100% వద్ద హెచ్చరికలు పంపే నెలవారీ
  బడ్జెట్.
- మేనేజ్‌డ్ ఐడెంటిటీతో తీసుకున్న ఇమేజ్, అలాగే సీక్రెట్‌గా పంపిన యాదృచ్ఛిక బేరర్ టోకెన్లు.
  పబ్లిక్ ఫిక్చర్
  టోకెన్లతో లూప్‌బ్యాక్ వెలుపల సర్వర్ ప్రారంభం కావడానికి నిరాకరిస్తుంది.

> [!WARNING]
> టెంప్లేట్ SQLite ఫైల్‌ను Azure Files షేర్ నుంచి మౌంట్ చేస్తుంది. అలా చేస్తే
> ఈ అభ్యాసంలో కదిలే భాగాలు తక్కువగా ఉంటాయి, కానీ నెట్‌వర్క్ ఫైల్ సిస్టమ్‌పై SQLite
> తక్కువ సమకాలీనతకు మాత్రమే సురక్షితం, దాని ప్రకారం
> [SQLite స్వంత మార్గదర్శకం](https://www.sqlite.org/useovernet.html). నిజమైన
> ట్రాఫిక్ కోసం, అదే స్టోర్ కాంట్రాక్ట్‌ను మేనేజ్‌డ్ డేటాబేస్‌లో ఉంచండి.

PowerShell 7 మరియు Azure CLIతో డిప్లాయ్ చేయండి. `az acr build` ఇమేజ్‌ను
Azureలో నిర్మిస్తుంది, కాబట్టి మీకు Docker అవసరం లేదు:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

ఈ స్క్రిప్ట్ MCP URLను ప్రింట్ చేసి, `TWO_REPLICAS_TOKEN` మరియు
`TWO_REPLICAS_BOB_TOKEN` వాటిని ప్రింట్ చేయకుండా మీ PowerShell సెషన్‌లో సెట్ చేస్తుంది.

రెండు వెచ్చని రెప్లికాలను కొలవడానికి, కొలుస్తున్న సమయంలో మాత్రమే కనిష్ఠ పరిమితిని పెంచండి:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

కోల్డ్ స్టార్ట్‌ను కొలవడానికి, యాప్ సున్నాకు స్కేల్ అయ్యే వరకు వేచి ఉండండి. స్కేల్-ఇన్
కూల్‌డౌన్ తర్వాత జరుగుతుంది, కాబట్టి దీనితో తనిఖీ చేయండి
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
తర్వాత క్లయింట్‌ను మళ్లీ అమలు చేయండి. దాని మొదటి అభ్యర్థనలో రెప్లికా ప్రారంభం కూడా ఉంటుంది.

రెప్లికా పేర్లు ఈ `CONTAINER_APP_REPLICA_NAME` ఎన్విరాన్‌మెంట్ వేరియబుల్ నుంచి వస్తాయి.
స్టోర్ ఆపరేషన్లు, ట్రేస్ సహసంబంధం ఇవి
[Log Analyticsలోని కన్సోల్ లాగ్‌ల నుంచి వస్తాయి](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure పోర్టల్‌లో వాస్తవ ఖర్చును కొలవండి: తెరవండి **ఖర్చు నిర్వహణ** > **ఖర్చు
విశ్లేషణ**, స్కోప్‌ను మీ రిసోర్స్ గ్రూప్‌గా సెట్ చేసి, దీని ప్రకారం గ్రూప్ చేయండి **మీటర్**, మరియు ఉపయోగించండి
రోజువారీ గ్రాన్యులారిటీ. దాన్ని మీ `cost_estimate.py` అవుట్‌పుట్‌తో పోల్చి, సర్దుబాటు చేయండి
మీ అంచనాలను. డేటా రావడానికి ఒక రోజు సమయం ఇవ్వండి.

అన్నింటినీ తొలగించండి:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

రెండవ కమాండ్ `false` తొలగింపు పూర్తయినప్పుడు ప్రింట్ చేస్తుంది.

## ధృవీకరించండి

పరీక్షలను ఇక్కడి నుంచి అమలు చేయండి `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

ఆశించిన ఫలితం: `7 passed`. ప్రతి పరీక్ష తనకంటూ ఒక జత రెప్లికాలను ప్రారంభిస్తుంది, కాబట్టి
సూట్‌కు ఒకటి లేదా రెండు నిమిషాలు పడుతుంది. లేటెన్సీ పట్టికను చూడటానికి `-s` జోడించండి.

| ప్రమాణం | పరీక్ష |
| --- | --- |
| కాల్‌లు రెండు ప్రాసెస్‌ల మధ్య మారుతూ ఉంటాయి; సెషన్ హెడర్ లేకుండానే ఒక రెప్లికా నుంచి వచ్చిన హ్యాండిల్ మరొకదానిపై పనిచేస్తుంది | `test_calls_alternate_and_handle_works_on_both_replicas` |
| మరొక ప్రిన్సిపల్‌కు రెండు రెప్లికాలపైనా అనుమతి నిరాకరించబడుతుంది; టోకెన్ లేని అభ్యర్థనకు `401` | `test_other_principal_is_denied_on_either_replica` |
| హ్యాండిల్‌ను సృష్టించిన రెప్లికాను ఆపి, మరొకదానిపై పని కొనసాగించి, దాన్ని పునఃప్రారంభించి, రెండింటిపైనా అదే స్థితిని చదవండి; bobకు ఇంకా అనుమతి నిరాకరించబడుతుంది | `test_recycling_a_replica_preserves_authorized_state` |
| కమిట్ తర్వాత జరిగే క్రాష్‌ను కొత్త JSON-RPCతో మళ్లీ ప్రయత్నిస్తారు `id` మరియు అదే ఆపరేషన్ కీతో; నకిలీ అంశం సృష్టించబడదు. వేర్వేరు ఆర్గ్యుమెంట్‌లకు అదే కీని మళ్లీ ఉపయోగిస్తే నిరాకరించబడుతుంది | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ఒక ట్రేస్ ID బ్యాలెన్సర్‌ను, రెండు రెప్లికాలను కలుపుతుంది; తప్పుగా రూపొందిన `traceparent` కొత్త ట్రేస్‌ను ప్రారంభిస్తుంది | `test_traceparent_correlates_spans_across_replicas` |
| కోల్డ్, వార్మ్ లేటెన్సీ, ప్రతి రెప్లికాకు అభ్యర్థనలు, స్టోర్ ఆపరేషన్లు కొలవబడతాయి; మూడువిధాలుగా లెక్కించి, లేబుల్ చేసిన అంచనాలోకి అందించబడతాయి | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| లూప్‌బ్యాక్‌కు మించి బైండ్ చేసిన రెప్లికా పబ్లిక్ ఫిక్చర్ టోకెన్లను నిరాకరిస్తుంది | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

మిమ్మల్ని మీరు పరీక్షించుకోండి:

- కనెక్షన్ లోపం వచ్చినప్పుడు బ్యాలెన్సర్ ఫెయిల్‌ఓవర్ చేయగలదు, కానీ అభ్యర్థనను
  పంపిన తర్వాత ఎందుకు చేయలేదు?
- మళ్లీ ప్రయత్నించినప్పుడు ఆపరేషన్ కీని అలాగే ఉంచి, కానీ
  ఐటమ్‌ను మార్చితే ఏమి తప్పు జరుగుతుంది?
- పట్టికలోని ఏ సంఖ్యలు Azureలో మారతాయి, ఏవి
  అలాగే ఉంటాయి?

## మూలాల వివరాలు

స్పెసిఫికేషన్ (2026-07-28):

- [స్టేట్‌లెస్‌నెస్](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  మరియు [`_meta` ట్రేస్ సందర్భం](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [స్ట్రీమ్ చేయగల HTTP ట్రాన్స్‌పోర్ట్](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [సబ్‌స్క్రిప్షన్‌లు మరియు రద్దు](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([విడుదల](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, మరియు `streamable_http_app()` దీనితో
  `stateless_http=True` మరియు `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` క్లయింట్ యొక్క `_meta`ను కలిగి ఉంటుంది, వీటిలో
  `traceparent`: `src/mcp/server/mcpserver/context.py` మరియు
  `src/mcp/server/context.py`.
- కొత్త JSON-RPC `id` ప్రతి అభ్యర్థనకు: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ఒక `502` బ్యాలెన్సర్ నుంచి ఇలా బయటపడుతుంది `MCPError` కోడ్‌తో `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learnలోని Azure:

- [ఇన్‌గ్రెస్ అవలోకనం](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [సెషన్ అఫినిటీ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  మరియు [ఎన్విరాన్‌మెంట్ ఇన్‌గ్రెస్ సెట్టింగ్‌లు](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [స్కేలింగ్ నియమాలు మరియు రెప్లికా పరిమితులు](https://learn.microsoft.com/azure/container-apps/scale-app),
  [హెల్త్ ప్రోబ్‌లు](https://learn.microsoft.com/azure/container-apps/health-probes),
  మరియు [Azure Files స్టోరేజ్ మౌంట్‌లు](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [బిల్లింగ్ మరియు ఉచిత క్రెడిట్](https://learn.microsoft.com/azure/container-apps/billing)
  మరియు [అంతర్నిర్మిత ఎన్విరాన్‌మెంట్ వేరియబుల్‌లు](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions టైమ్‌అవుట్‌లు](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  మరియు [HTTP ట్రిగ్గర్ పరిమితులు](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [బడ్జెట్‌లను సృష్టించండి](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  మరియు [Log Analytics రోజువారీ పరిమితి](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- ధరలు: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), మరియు
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

కోర్సు రచయితలు వీటిని కంపైల్ చేసి లింట్ చేశారు `infra/main.bicep` (Bicep CLI 0.49.2,
ఎలాంటి హెచ్చరికలు లేవు) మరియు పార్స్ చేశారు `infra/deploy.ps1` లోపాలు లేకుండా. ధృవీకరించనివి: టెంప్లేట్‌ను
డిప్లాయ్ చేయడం, ఇమేజ్ బిల్డ్, డిప్లాయ్‌మెంట్ స్క్రిప్ట్ అమలు,
Azure Filesలో SQLite లాకింగ్, బడ్జెట్ తొలగింపు, KQL ప్రశ్నలు, వాస్తవ ఖర్చు,
మరియు Container Apps లేదా Functions సుదీర్ఘ `subscriptions/listen`
స్ట్రీమ్‌ను ఎలా నిర్వహిస్తాయనే విషయం.

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [ల్యాబ్ 10, డిప్లాయ్‌మెంట్ వ్యూహాలు](../README.md), లేదా చదవండి
[స్టేట్‌లెస్ MCP అప్లికేషన్‌ను స్కేల్ చేయడం](../../../05-AdvancedTopics/mcp-scaling/README.md)
ప్రొడక్షన్ నమూనాల కోసం.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->