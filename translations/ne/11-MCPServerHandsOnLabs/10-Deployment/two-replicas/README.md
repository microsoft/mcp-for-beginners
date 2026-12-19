# दुईवटा वास्तविक प्रतिकृतिमा एउटै कल चलाउनुहोस्

> यो पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो वैकल्पिक पाठले विस्तार गर्छ [प्रयोगशाला १०, डिप्लोयमेन्ट रणनीतिहरू](../README.md)। तपाईंले सुरु गर्नुहुन्छ
दुई MCP सर्भरलाई छुट्टाछुट्टै अपरेटिङ सिस्टम प्रक्रियाका रूपमा चलाएर, तिनको अगाडि राउन्ड-रोबिन प्रोक्सी राख्नुहुन्छ
र तिनलाई एउटै साझा स्टोर दिनुहुन्छ। त्यसपछि जानाजानी तिनमध्ये एउटालाई बिगार्नुहुन्छ
र तपाईंको कल गर्ने पक्षले थाहा पाउँदैन भन्ने जाँच गर्नुहुन्छ।

यसलाई दुई जना कर्मचारी र एउटा र्‍याक भएको कोट राख्ने ठाउँजस्तै सम्झनुहोस्। तपाईंको टिकट नम्बर
कर्मचारीको सम्झनामा होइन, र्‍याकमा हुन्छ, त्यसैले जुनसुकै कर्मचारीले तपाईंको
कोट ल्याउन सक्छ। कर्मचारीले अझै पनि टिकट तपाईंको हो कि होइन भनेर जाँच्छ। यदि एक कर्मचारी
विश्राममा जान्छ भने, अर्कोले त्यही र्‍याकबाट काम जारी राख्छ।

स्थानीय भागका लागि ४५–६० मिनेट छुट्याउनुहोस्। Azure भाग वैकल्पिक हो।

## तपाईंले के सिक्नुहुनेछ

- 2026-07-28 सर्भरलाई सेसन अफिनिटी किन चाहिँदैन, र त्यसको सट्टा के प्रयोग हुन्छ।
- सर्भरले जारी गरेको ह्यान्डल सिर्जना गर्ने कलकर्तासँग कसरी बाँधिन्छ,
  हरेक प्रतिकृतिमा।
- प्रतिकृतिले कमिट गरेपछि बन्द भएमा कसरी सुरक्षित रूपमा पुनः प्रयास गर्ने: नयाँ JSON-RPC
  `id`, उही एप्लिकेसन सञ्चालन कुञ्जी, र कुनै दोहोरिएको साइड इफेक्ट नहुने।
- W3C `traceparent` मा `_meta` ले फरक-फरक
  प्रतिकृतिका स्प्यानहरू जोड्न कसरी मद्दत गर्छ।
- चिसो र न्यानो विलम्बता, प्रत्येक प्रतिकृतिका कलहरू र स्टोरका
  सञ्चालनहरू कसरी मापन गर्ने, अनि गणनालाई लागत *अनुमान*.
- लामो `subscriptions/listen` स्ट्रिम र सर्भरलेस समय सीमाबीच किन
  तनाव हुन्छ।

## पूर्वआवश्यकताहरू

- पूरा गर्नुहोस् [स्टेटलेस अनुरोधहरू र स्पष्ट ह्यान्डलहरू](../../../03-GettingStarted/17-stateless-core/README.md).
  यो प्रयोगशालाले यसका इन-प्रोसेस प्रतिकृतिहरूलाई वास्तविक प्रक्रियामा सार्छ।
- पढ्नुहोस् [सब्स्क्रिप्सन र परिवर्तन घटनाहरू](../../../03-GettingStarted/19-subscriptions/README.md)
  यस प्रयोगशालाको पछिल्लो तुलना तालिकाका लागि।
- CPython 3.13.17 (पाठ्यक्रमको लक्षित संस्करण) र `mcp==2.3.0`. रेकर्ड गरिएका रनहरू
  Windows मा CPython 3.13.14 प्रयोग गरेर चलाइएका थिए।
- स्थानीय भागका लागि Docker, क्लाउड खाता, मोडेल API वा प्रमाणपत्र आवश्यक छैन।

## फिक्स्चर कसरी मिलेर काम गर्छ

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

| फाइल | भूमिका |
| --- | --- |
| `server.py` | एउटा प्रतिकृति। स्टेटलेस Streamable HTTP `MCPServer` JSON प्रतिक्रियासहित। उपकरणहरू `create_basket`, `add_item`, र `view_basket`। बियरर टोकनलाई प्रिन्सिपलसँग जोड्छ, `x-replica` र `x-replica-pid` प्रतिक्रिया हेडरहरू, तथा `/healthz`. |
| `balancer.py` | सानो राउन्ड-रोबिन रिभर्स प्रोक्सी। यसले कुनै कलकर्तालाई एउटा प्रतिकृतिमा बाँध्दैन। जडान हुन सकेन भने यसले अर्को प्रतिकृति प्रयास गर्छ। अनुरोध पठाइसकेपछि प्रतिकृति बन्द भयो भने, यसले `502` सहित `x-upstream-error: after-send`फर्काउँछ, किनकि उपकरणले कमिट गर्‍यो कि गरेन भन्ने यसलाई थाहा हुँदैन। |
| `fleet.py` | दुवै प्रतिकृति र ब्यालेन्सरलाई अस्थायी लुपब्याक पोर्टमा सुरु गर्छ, `/healthz` समयसीमाभित्रको प्रतीक्षा गर्छ, र प्रतिकृतिलाई बन्द वा पुनः सुरु गर्छ। |
| `client.py` | परिदृश्य चलाउँछ, प्रत्येक अनुरोध कुन प्रतिकृतिले सेवा गर्‍यो भन्ने अभिलेख राख्छ, सुरक्षित रूपमा पुनः प्रयास गर्छ, र मापनहरू देखाउँछ। |
| `cost_estimate.py` | मापन गरिएका गणनाहरूलाई लेबलसहितको लागत अनुमानमा रूपान्तरण गर्छ। |
| `test_two_replicas.py` | अपरिवर्तनीय सर्तहरू प्रमाणित गर्ने सात परीक्षणहरू। |
| `Dockerfile`, `../infra/` | वैकल्पिक Azure Container Apps डिप्लोयमेन्ट। पाठ्यक्रमका लेखकहरूले चलाएका होइनन्। |

ब्यालेन्सर क्लाइन्ट-साइड राउन्ड-रोबिन नभई छुट्टै प्रक्रिया हो।
क्लाइन्ट-साइड लुपले आफैँ प्रतिकृतिहरू छान्न सक्छ, तर त्यसो गर्दा तपाईंको क्लाइन्टले प्रतिकृतिहरूबारे थाहा पाउँछ,
जबकि वास्तविक लोड ब्यालेन्सरले यही कुरा लुकाउँछ। प्रोक्सी हुँदा,
क्लाइन्टले एउटा URL मात्र देख्छ, Azure मा जस्तै।

## चलाउनुहोस्

रिपोजिटरीको मूल डाइरेक्टरीबाट:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS वा Linux मा, प्रयोग गर्नुहोस् `python3` यदि `python` तपाईंको पाथमा छैन भने।

### अपेक्षित आउटपुट

प्रक्रिया ID, पोर्ट, ट्रेस ID र समय हरेक रनमा फरक हुन्छन्। प्रतिकृतिको
क्रमको सुरुवात `B`बाट हुन सक्छ। यो रेकर्ड गरिएको रनको नतिजा हो:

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

हरेक `[A#9:502 -> B#10:200]` ट्रेलले प्रतिकृति, JSON-RPC `id`र
हरेक प्रयासका लागि HTTP स्थिति देखाउँछ। बन्द गरिएको प्रक्रियाको Windows एक्जिट कोड
`1`हो। एक्जिट कोड `70` परीक्षण हुकबाट आउँछ, जसले प्रतिकृति
कमिट गरेपछि क्र्यास गराउँछ।

## सेसन अफिनिटी किन आवश्यक छैन

विशिष्टताले MCP लाई स्टेटलेस प्रोटोकल बनाउँछ।
[स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
सर्भरहरूले **गर्नु हुँदैन** क्लाइन्टले उही जडान वा
प्रक्रिया पुनः प्रयोग गर्नुपर्ने आवश्यकता राख्नु, र अनुरोधहरूबीच रहने अवस्थालाई **अनिवार्य रूपमा** क्लाइन्टले प्रत्येक अनुरोधमा पठाउने स्पष्ट
पहिचानकर्ताले जनाउनुपर्छ।
[Streamable HTTP ट्रान्सपोर्टले](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
प्रोटोकल-स्तरका सेसन हटाएको छ, त्यसैले राउट गर्नुपर्ने कुनै `Mcp-Session-Id` छैन।

त्यसैले तपाईंको कोडले दुई काम गर्नुपर्छ:

1. **प्रक्रियाबाहिर अवस्था राख्नुहोस्.** दुवै प्रतिकृतिले एउटै SQLite फाइल खोल्छन्।
   हरेक उपकरण कलले आफ्नै छोटो ट्रान्ज्याक्सन खोल्छ, र लेखाइमा
   `BEGIN IMMEDIATE`प्रयोग हुन्छ, त्यसैले दुई प्रक्रियाले लेखाइको आधा भाग एकअर्कासँग मिसाउँदैनन्।
2. **ह्यान्डलको प्रत्येक प्रयोगलाई अधिकार दिनुहोस्.** `create_basket` ले एउटा
   अप्रत्याशित `basket_id`फिर्ता गर्छ, र स्टोरले त्यसको स्वामी प्रिन्सिपल अभिलेख गर्छ
   । `view_basket` र `add_item` बास्केट खोज्छन् *र* । bob ले
   अरू कसैको बास्केटका लागि पनि उही `Basket unavailable` जवाफ पाउँछ, जस्तो अस्तित्वमै नभएको
   बास्केटका लागि पाउँछ। त्यसैले त्रुटिले ह्यान्डल
   वास्तविक हो भन्ने पुष्टि गर्दैन।

दुवै काम कोड र डेटामा हुने भएकाले, Azure Container Apps मा
[सेसन अफिनिटी](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
पूर्वनिर्धारित अवस्थामा नै रहन्छ, `none`.

## प्रतिकृति पुनः सुरु गर्नुहोस् र अवस्था कायम राख्नुहोस्

`fleet.kill("A")` ले प्रतिकृति A को प्रक्रिया अन्त्य गर्छ। ब्यालेन्सरको जडान प्रयास
असफल हुन्छ, त्यसैले यसले अनुरोध B मा पठाउँछ, जसले स्टोरबाट बास्केट पढ्छ।
`fleet.restart("A")` ले नयाँ प्रक्रिया ID र नयाँ पोर्टसहित नयाँ प्रक्रिया सुरु गर्छ,
र ब्यालेन्सरलाई नयाँ ठेगाना दिइन्छ। त्यसपछि पुनः सुरु भएको A ले यस्तो
बास्केट सेवा गर्छ जुन सिर्जना भएको उसले देखेकै थिएन। यही स्केल-आउट गुण हो: कुनै प्रतिकृतिको
स्वामित्वमा केही पनि हुँदैन।

## दोहोरिएको साइड इफेक्टबिना पुनः प्रयास गर्नुहोस्

जोखिमपूर्ण असफलता भनेको कमिट गरेपछि जवाफ दिनुअघि नै बन्द हुने प्रतिकृति हो।
परीक्षण हुकले ठ्याक्कै यही गर्छ `cheese` कलका लागि:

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

दुई नियमले पुनः प्रयासलाई सुरक्षित बनाउँछन्:

- **नयाँ JSON-RPC `id` हरेक प्रयासका लागि.** ले `id` प्रतिक्रियालाई मात्र यसको अनुरोधसँग जोड्छ।
  विशिष्टताले यो अझै जवाफको प्रतीक्षामा रहेको पठाउने पक्षका कुनै पनि अनुरोधभन्दा फरक हुनुपर्ने भन्छ, र यसले काम
  पहिल्यै भइसकेको छ कि छैन भन्नेबारे केही भन्दैन। SDK ले हरेक प्रयासका लागि नयाँ
  बनाउँछ, त्यसैले `id` प्रयोग नगर्नुहोस्
  लाई `id` दोहोरिएका अनुरोध पत्ता लगाउन।
- **एउटै उद्देश्यका लागि उही सञ्चालन कुञ्जी.** `add_item` र
  `create_basket` एउटा `operation_key`अनिवार्य बनाउनुहोस्। स्टोरले प्रत्येक कुञ्जी, प्रति
  प्रिन्सिपल, तर्कहरूको फिङ्गरप्रिन्ट र नतिजासहित, परिवर्तनसँगै एउटै
  ट्रान्ज्याक्सनमा सुरक्षित गर्छ। उही तर्कसहितको दोहोरिएको अनुरोधले
  सुरक्षित गरिएको नतिजा `replayed: true`सहित फर्काउँछ। फरक *तर्कहरू* भएको दोहोरिएको अनुरोधलाई
  सहित अस्वीकार गरिन्छ। `Operation key already used for a different request`.

`client.py` ले पुनः प्रयास गर्दा केवल पढ्ने उपकरण वा सञ्चालन कुञ्जी भएका कल मात्र पुनः प्रयास गर्छ।
कुञ्जी र बास्केटको म्याद सकिन्छ, त्यसैले स्टोरको आकार सीमित रहन्छ।

## प्रतिकृतिहरूमा ट्रेसहरू सम्बन्धित गर्नुहोस्

विशिष्टताले `traceparent`, `tracestate`लाई आरक्षित गर्छ, र `baggage` कुञ्जीहरूलाई
मा [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context का लागि। `client.py` ले पूरै सञ्चालनका लागि एउटा ट्रेस ID र प्रत्येक प्रयासका लागि नयाँ स्प्यान ID पठाउँछ: `cheese`
।

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ब्यालेन्सरले फर्वार्ड गरेको ट्रेस ID लग गर्छ, र प्रत्येक प्रतिकृतिले JSON
`tool_call` लग लाइनमा `trace_id`, `parent_span_id`, `jsonrpc_id`र
`operation_key`लेख्छ। अपेक्षित आउटपुटमा, प्रतिकृति A ले कमिट भएको
प्रयास र प्रतिकृति B ले पुनः चलाइएको प्रयास लग गर्छन्, दुवै ट्रेस
`ba68082fee58d280957fa593d06a6a0d`अन्तर्गत। त्यो ID खोज्नुहोस्, अनि दुवै स्प्यान भेटिन्छन्।
गलत ढाँचाको `traceparent` लाई बेवास्ता गरिन्छ, र प्रतिकृतिले नयाँ ट्रेस सुरु गर्छ।

यो प्रयोगशालाले OpenTelemetry स्प्यान निर्यात गर्नुको सट्टा लग लाइनहरू लेख्छ, त्यसैले तपाईं
कलेक्टरबिना पढ्न सक्नुहुन्छ। फिल्डका नामहरू निर्यातकले पठाउने नामसँग
मेल खान्छन्।

## विलम्बता, कल र स्टोर सञ्चालनहरू मापन गर्नुहोस्

विलम्बता तालिकामा प्रत्येक प्रतिकृति प्रक्रियाका लागि *एउटा पङ्क्ति हुन्छ*, त्यसैले पुनः सुरु भएको प्रतिकृति
ले नयाँ पङ्क्ति पाउँछ:

- **सुरुआत ms**: प्रक्रिया सुरु गरेदेखि स्वस्थ `/healthz`.
- **चिसो ms**: त्यो प्रक्रियाले सेवा गरेको पहिलो MCP अनुरोधसम्मको समय।
- **न्यानो p50 ms**: बाँकीमध्ये मध्यिका।
- **अनुरोधहरू** र **स्टोर सञ्चालनहरू**: क्लाइन्ट, प्रत्येक
  प्रतिकृतिको `/stats` रुट र लग लाइनहरूले गणना गरेका हुन्छन्। परीक्षणले ती
  तीनवटै मिलेको जाँच गर्छ।

यी एउटै मेसिनका लुपब्याक मापन हुन्। यिनले इन्टरप्रिटर सुरु हुने समयजस्ता कुरामा समय कहाँ जान्छ देखाउँछन्,
तर यी क्लाउडको विलम्बता होइनन्। परीक्षणले समयसीमा होइन, अपरिवर्तनीय सर्त जाँच्छन्: दुवै प्रतिकृतिले सेवा गरे र अवस्था कायम रह्यो।
।

## मापनबाट लागत अनुमान गर्नुहोस्

`cost_estimate.py` यो **अनुमान**, हो, जसलाई इन्जिनियरिङ अभ्यास भनेर लेबल गरिएको छ। यो
बिल, मूल्यसूची वा प्रोटोकलको आवश्यकता होइन:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

पाठ्यक्रमले मूल्यहरू उपलब्ध गराउँदैन, किनकि ती परिवर्तन हुन्छन् र क्षेत्र तथा मुद्रामा निर्भर गर्छन्। प्रतिलिपि गर्नुहोस्
लाई `prices.example.json` मा `prices.json`एकाइ
मूल्यहरू लिङ्क गरिएका Azure मूल्य निर्धारण पृष्ठबाट भर्नुहोस्, अनि चलाउनुहोस्:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

अनुमानले `infra/main.bicep`सँग मेल खाने vCPU र मेमोरी आकार प्रयोग गर्छ। यसले
मासिक निःशुल्क अनुदान घटाउँदैन, किनकि त्यो अनुदान तपाईंको सदस्यताका प्रत्येक
एपले साझा गर्छ। व्यस्त एपका लागि रेखीय स्केलिङले कम्प्युट बढी देखाउँछ, र
ले `minReplicas` निष्क्रिय प्रतिकृतिहरू चलाइराख्दा कम देखाउँछ, त्यसैले डिप्लोय गरेमा
यसलाई वास्तविक तथ्याङ्कसँग तुलना गर्नुहोस्।

## लामो समय खुला रहने स्ट्रिम र होस्टिङ सीमाहरू

छोटो उपकरण कलहरू लगभग जुनसुकै होस्टमा चल्छन्। एउटा `subscriptions/listen` स्ट्रिम भने
फरक हुन्छ: यो एउटा अनुरोध हो जसको प्रतिक्रिया खुलै रहन्छ।

| प्रश्न | `subscriptions/listen` (प्रोटोकल) | Azure Container Apps | Azure Functions, HTTP ट्रिगर |
| --- | --- | --- | --- |
| एउटा अनुरोध कति समयसम्म चल्न सक्छ? | प्रोटोकलमा अधिकतम सीमा छैन। क्लाइन्टले रद्द नगरेसम्म, सर्भरले अन्त्य नगरेसम्म वा ट्रान्सपोर्ट बन्द नभएसम्म स्ट्रिम खुला रहन्छ। | इनग्रेश [अनुरोध समयसीमा २४० सेकेन्ड हो](https://learn.microsoft.com/azure/container-apps/ingress-overview)। बिल लाग्ने समर्पित वर्कलोड प्रोफाइलमा चल्ने प्रिमियम इनग्रेशले [निष्क्रिय अनुरोधको समयसीमा ४–३० मिनेट थप्छ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (पूर्वनिर्धारित ४). | HTTP-ट्रिगर भएको फङ्सनले [२३० सेकेन्डभित्र](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) हरेक योजनामा प्रतिक्रिया दिनुपर्छ। त्यसपछि कलकर्ताले `502` पाउँछ, जबकि फङ्सन चलिरहन्छ। |
| छुट्टै कार्यान्वयन सीमा | कुनै छैन। | इनग्रेशबाहेक प्रति अनुरोध कुनै सीमा छैन। स्केल-इन नभएसम्म प्रतिकृतिहरू चलिरहन्छन्। | फङ्सन समयसीमा: Consumption मा पूर्वनिर्धारित ५ मिनेट, अधिकतम १०। Flex Consumption, Premium र Dedicated मा पूर्वनिर्धारित ३० मिनेट। |
| स्ट्रिम अप्रत्याशित रूपमा अन्त्य हुँदा के हुन्छ? | ट्रान्सपोर्ट [समापन नतिजाबिना बन्द हुन्छ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)। क्लाइन्ट पुनः जडान हुन सक्छ, फेरि `subscriptions/listen` पठाउनुपर्छ, र हालको अवस्था ल्याउनुपर्छ, किनकि छुटेका सूचनाहरू फेरि पठाइँदैनन्। | उही प्रोटोकल नियमहरू लागू हुन्छन्। स्केल-इन वा नयाँ रिभिजनले पनि खुला स्ट्रिम अन्त्य गर्न सक्छ। | उही प्रोटोकल नियमहरू लागू हुन्छन्, तर यो धेरै पटक हुन्छ। |
| यो प्रयोगशालाका लागि उपयुक्तता | प्रयोग गरिएको छैन। यस प्रयोगशालाका उपकरणहरू छोटा कल हुन्। | छोटा कलका लागि उपयुक्त। लामो स्ट्रिमका लागि पुनः जडान र पुनः प्राप्त गर्ने क्लाइन्ट चाहिन्छ। | छोटा कलहरू उपयुक्त छन्। लामो समय खुला रहने लिसन स्ट्रिम HTTP सीमाभित्र अट्दैन। |

होस्टिङ सीमाहरू प्लेटफर्मका तथ्य हुन्। बारम्बार पुनः जडान स्वीकार गर्ने कि नगर्ने भन्ने
इन्जिनियरिङ अभ्यास हो, प्रोटोकलको आवश्यकता होइन। २४० सेकेन्डको
Container Apps सीमाले निरन्तर घटना पठाउने स्ट्रिम काट्छ कि काट्दैन भन्ने यहाँ
पुष्टि गरिएको छैन। यसमा भर पर्नुअघि आफ्नै डिप्लोयमेन्टमा परीक्षण गर्नुहोस्।

## वैकल्पिक: कम बजेटमा Azure Container Apps मा डिप्लोय गर्नुहोस्

> [!IMPORTANT]
> **अप्रमाणित डिप्लोयमेन्ट.** पाठ्यक्रमका लेखकहरूले कम्पाइल र लिन्ट गरे
> `infra/main.bicep` Bicep CLI 0.49.2 प्रयोग गरेर, तर इमेज बिल्ड गरेनन् वा
> यसलाई डिप्लोय गर्नुहोस्। यी चरणहरूले बिल लाग्ने स्रोतहरू सिर्जना गर्छन्: एउटा Basic
> कन्टेनर रजिस्ट्री, एउटा भण्डारण खाता, एउटा Log Analytics कार्यक्षेत्र, र एउटा
> कन्टेनर एप। बजेटले चेतावनी पठाउँछ, तर खर्च रोक्दैन, र लागतसम्बन्धी
> डेटा ८–२४ घण्टा ढिलो आउन सक्छ। काम सकिएपछि सबै स्रोतहरू हटाउनुहोस्।

`infra/main.bicep` डिप्लोयमेन्टलाई सानो राख्छ:

- `minReplicas: 0` पूर्वनिर्धारित रूपमा, त्यसैले एप [शून्यमा स्केल हुन्छ](https://learn.microsoft.com/azure/container-apps/scale-app)
  र निष्क्रिय हुँदा प्रयोग शुल्क लाग्दैन।
- `maxReplicas: 2`, टेम्प्लेटले अनुमति दिने अधिकतम सीमा।
- सत्र एफिनिटी `none`, एकल संशोधन मोड, र प्रति
  रेप्लिकामा ०.२५ vCPU र ०.५ GiB।
- Log Analytics मा दैनिक इन्जेसन सीमा र ३० दिनको अवधारण।
- वास्तविक लागतको ५०% र ९०% मा, अनि
  पूर्वानुमानित लागतको १००% मा चेतावनी दिने मासिक बजेट।
- व्यवस्थित पहिचान प्रयोग गरेर पुल गरिएको इमेज, र गोप्य मानका रूपमा पठाइएका अनियमित बियरर टोकनहरू। सर्भरले
  सार्वजनिक फिक्स्चर टोकनसहित लुपब्याकबाहिरबाट सुरु हुन अस्वीकार गर्छ।
  ।

> [!WARNING]
> टेम्प्लेटले SQLite फाइललाई Azure Files सेयरबाट माउन्ट गर्छ। यसले
> यो अभ्यासलाई एउटा मात्र चलायमान भागमा सीमित राख्छ, तर नेटवर्क फाइल प्रणालीमा SQLite
> कम अनुरोध आवृत्तिका लागि मात्र सुरक्षित छ, हेर्नुहोस्
> [SQLite को आफ्नै मार्गदर्शन](https://www.sqlite.org/useovernet.html)। वास्तविक
> ट्राफिकका लागि, उही स्टोर कन्ट्र्याक्टलाई व्यवस्थित डेटाबेसमा राख्नुहोस्।

PowerShell 7 र Azure CLI प्रयोग गरेर डिप्लोय गर्नुहोस्। `az acr build` इमेज निर्माण गर्छ
Azure मा, त्यसैले तपाईंलाई Docker आवश्यक पर्दैन:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

स्क्रिप्टले MCP URL देखाउँछ र सेट गर्छ `TWO_REPLICAS_TOKEN` र
`TWO_REPLICAS_BOB_TOKEN` PowerShell सत्रमा तिनलाई नदेखाई राख्छ।

दुई तातो रेप्लिकाको मापन गर्न, मापन गर्दासम्म मात्र न्यूनतम संख्या बढाउनुहोस्:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

चिसो सुरुआत मापन गर्न, एप शून्यमा स्केल नभएसम्म पर्खनुहोस्। स्केल-इन
कूलडाउनपछि हुन्छ, त्यसैले जाँच गर्नुहोस्
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
त्यसपछि क्लाइन्ट फेरि चलाउनुहोस्। यसको पहिलो अनुरोधमा रेप्लिका सुरु हुने समय समावेश हुन्छ।

रेप्लिकाका नामहरू `CONTAINER_APP_REPLICA_NAME` वातावरणीय चरबाट आउँछन्।
स्टोर सञ्चालन र ट्रेस सहसम्बन्ध प्राप्त हुन्छन्
[Log Analytics का कन्सोल लगहरूबाट](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure पोर्टलमा वास्तविक लागत मापन गर्नुहोस्: खोल्नुहोस् **लागत व्यवस्थापन** > **लागत
विश्लेषण**, स्कोपलाई आफ्नो स्रोत समूहमा सेट गर्नुहोस्, र यसअनुसार समूहबद्ध गर्नुहोस् **मिटर**, र प्रयोग गर्नुहोस्
दैनिक सूक्ष्मता। यसलाई आफ्नो `cost_estimate.py` आउटपुटसँग तुलना गर्नुहोस् र
आफ्ना अनुमानहरू समायोजन गर्नुहोस्। डेटा आउन एक दिन लाग्न सक्छ।

सबै स्रोतहरू हटाउनुहोस्:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

दोस्रो आदेशले देखाउँछ `false` मेटाउने काम पूरा भएपछि।

## पुष्टि गर्नुहोस्

परीक्षणहरू यहाँबाट चलाउनुहोस् `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

अपेक्षित नतिजा: `7 passed`. प्रत्येक परीक्षणले आफ्नै रेप्लिकाको जोडी सुरु गर्छ, त्यसैले
समूह चल्न एक वा दुई मिनेट लाग्छ। थप्नुहोस् `-s` विलम्बताको तालिका हेर्न।

| मापदण्ड | परीक्षण |
| --- | --- |
| कलहरू दुई प्रक्रियाबीच पालैपालो हुन्छन्, र एउटा रेप्लिकाको ह्यान्डल अर्कोमा सत्र हेडरबिना काम गर्छ | `test_calls_alternate_and_handle_works_on_both_replicas` |
| अर्को प्रिन्सिपललाई दुवै रेप्लिकामा अस्वीकार गरिन्छ, र टोकनबिनाको अनुरोधले पाउँछ `401` | `test_other_principal_is_denied_on_either_replica` |
| ह्यान्डल सिर्जना गर्ने रेप्लिकालाई बन्द गर्नुहोस्, अर्कोमा काम जारी राख्नुहोस्, त्यसलाई फेरि सुरु गर्नुहोस्, र दुवैमा उही अवस्था पढ्नुहोस्; bob अझै पनि अस्वीकृत हुन्छ | `test_recycling_a_replica_preserves_authorized_state` |
| कमिटपछि भएको क्र्यासलाई नयाँ JSON-RPC अनुरोधसहित पुनः प्रयास गरिन्छ `id` र उही सञ्चालन कुञ्जी प्रयोग गरिन्छ, दोहोरिएको वस्तु नबनाई; फरक आर्गुमेन्टका लागि कुञ्जी पुनः प्रयोग गर्न अस्वीकार गरिन्छ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| एउटै ट्रेस ID ले ब्यालेन्सर र दुवै रेप्लिकालाई जोड्छ; बिग्रिएको `traceparent` ले नयाँ ट्रेस सुरु गर्छ | `test_traceparent_correlates_spans_across_replicas` |
| चिसो र तातो विलम्बता, प्रति रेप्लिका अनुरोधहरू, र स्टोर सञ्चालनहरू मापन गरिन्छ, तीन तरिकाले गणना गरिन्छ, र लेबल गरिएको अनुमानमा प्रयोग गरिन्छ | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| लुपब्याकबाहिर बाँधिएको रेप्लिकाले सार्वजनिक फिक्स्चर टोकनहरू अस्वीकार गर्छ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

आफैँ जाँच्नुहोस्:

- अनुरोध पठाइसकेपछि ब्यालेन्सरले फेलओभर किन गर्न सक्दैन, जबकि जडान त्रुटिमा
  गर्न सक्छ?
- पुनः प्रयास गर्दा सञ्चालन कुञ्जी उही राखेर
  वस्तु परिवर्तन गरे के समस्या आउँछ?
- तालिकाका कुन सङ्ख्याहरू Azure मा परिवर्तन हुन्छन्, र कुन
  उस्तै रहन्छन्?

## स्रोतको उद्गम

निर्दिष्टीकरण (2026-07-28):

- [स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  र [`_meta` ट्रेस सन्दर्भ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP ट्रान्सपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [सदस्यता र रद्द गर्ने प्रक्रिया](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([संस्करण](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, र `streamable_http_app()` यससँग
  `stateless_http=True` र `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` क्लाइन्टको `_meta`बोक्छ, यसमा समावेश छन्
  `traceparent`: `src/mcp/server/mcpserver/context.py` र
  `src/mcp/server/context.py`.
- प्रत्येक अनुरोधका लागि नयाँ JSON-RPC `id` : `src/mcp/shared/jsonrpc_dispatcher.py`.
- एउटा `502` ब्यालेन्सरबाट आएको `MCPError` कोडसहित `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure का लागि, Microsoft Learn मा:

- [इन्ग्रेसको अवलोकन](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [सत्र एफिनिटी](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  र [वातावरणीय इन्ग्रेस सेटिङहरू](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [स्केलिङ नियम र रेप्लिका सीमाहरू](https://learn.microsoft.com/azure/container-apps/scale-app),
  [स्वास्थ्य जाँच](https://learn.microsoft.com/azure/container-apps/health-probes),
  र [Azure Files भण्डारण माउन्टहरू](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [बिलिङ र निःशुल्क क्रेडिट](https://learn.microsoft.com/azure/container-apps/billing)
  र [अन्तर्निर्मित वातावरणीय चरहरू](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions टाइमआउटहरू](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  र [HTTP ट्रिगर सीमाहरू](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [बजेट सिर्जना गर्नुहोस्](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  र [Log Analytics दैनिक सीमा](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- मूल्यहरू: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), र
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

पाठ्यक्रमका लेखकहरूले कम्पाइल र लिन्ट गरेका छन् `infra/main.bicep` (Bicep CLI 0.49.2,
कुनै चेतावनी छैन) र पार्स गरेका छन् `infra/deploy.ps1` कुनै त्रुटिबिना। पुष्टि नगरिएका कुरा: टेम्प्लेटको
डिप्लोयमेन्ट, इमेज निर्माण, डिप्लोयमेन्ट स्क्रिप्ट चलाइएको अवस्था,
Azure Files मा SQLite लकिङ, बजेट मेटाउने प्रक्रिया, KQL क्वेरीहरू, वास्तविक लागत,
र Container Apps वा Functions ले लामो `subscriptions/listen`
स्ट्रिमलाई कसरी व्यवहार गर्छन्।

## अब के गर्ने

फर्कनुहोस् [प्रयोगशाला १०, डिप्लोयमेन्ट रणनीतिहरूमा](../README.md), वा पढ्नुहोस्
[उत्पादन परिवेशका लागि स्टेटलेस MCP एप्लिकेसन स्केल गर्नुहोस्](../../../05-AdvancedTopics/mcp-scaling/README.md)
उत्पादन ढाँचाहरूका लागि।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->