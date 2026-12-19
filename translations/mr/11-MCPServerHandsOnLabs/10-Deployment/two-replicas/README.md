# दोन प्रत्यक्ष प्रतिकृतींवर तीच कॉल चालवा

> हा धडा लक्ष्यित आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हा पर्यायी धडा पुढे विस्तारतो [लॅब 10, deployment strategies](../README.md). तुम्ही सुरू करता
दोन MCP सर्व्हर स्वतंत्र ऑपरेटिंग-सिस्टम प्रक्रिया म्हणून, त्यांच्या
समोर राउंड-रॉबिन प्रॉक्सी ठेवता आणि त्यांना एक सामायिक स्टोअर देता. मग तुम्ही
त्यांपैकी एकाला मुद्दाम बंद पाडता आणि कॉल करणाऱ्याला ते कळत नाही याची खात्री करता.

दोन कर्मचारी आणि एक कपड्यांचा रॅक असलेली कोट चेक सेवा कल्पना करा. तुमचा तिकीट क्रमांक
कर्मचाऱ्याच्या स्मरणात नसून रॅकवर असतो, त्यामुळे कोणताही कर्मचारी तुमचा
कोट आणू शकतो. कर्मचारी तरीही तिकीट तुमचेच आहे याची खात्री करतो. एक कर्मचारी
विश्रांतीला गेला, तरी दुसरा त्याच रॅकवरून काम करत राहतो.

स्थानिक भागासाठी 45–60 मिनिटे ठेवा. Azure भाग ऐच्छिक आहे.

## तुम्ही काय शिकाल

- 2026-07-28 सर्व्हरला सत्र-आधारित चिकटपणाची गरज का नसते आणि त्याऐवजी काय वापरले जाते.
- सर्व्हरने दिलेला हँडल तो तयार करणाऱ्या कॉलरशी प्रत्येक
  प्रतिकृतीवर कसा बांधलेला राहतो.
- प्रतिकृतीने बदल नोंदवल्यानंतर ती बंद पडल्यास सुरक्षितपणे पुन्हा प्रयत्न कसा करायचा: नवीन JSON-RPC
  `id`, तीच ॲप्लिकेशन ऑपरेशन की आणि कोणताही दुहेरी साइड इफेक्ट नाही.
- W3C `traceparent` मधील `_meta` वेगवेगळ्या
  प्रतिकृतींमधील स्पॅन जोडू देते.
- कोल्ड आणि वॉर्म लेटन्सी, प्रत्येक प्रतिकृतीमागील कॉल आणि स्टोअरमधील
  ऑपरेशन्स कसे मोजायचे, आणि मग त्या मोजण्या खर्चाच्या *अंदाजात*.
- लांब `subscriptions/listen` स्ट्रीम आणि सर्व्हरलेस वेळमर्यादा एकमेकांना कसे
  विरोधी दिशांनी नेतात.

## पूर्वतयारी

- पूर्ण करा [स्टेटलेस विनंत्या आणि स्पष्ट हँडल्स](../../../03-GettingStarted/17-stateless-core/README.md).
  या लॅबमध्ये प्रक्रियेतील प्रतिकृती प्रत्यक्ष प्रक्रियांमध्ये हलवल्या जातात.
- वाचा [सबस्क्रिप्शन्स आणि बदल इव्हेंट्स](../../../03-GettingStarted/19-subscriptions/README.md)
  या लॅबमधील तुलनेसाठीचा तक्ता नंतर पहा.
- CPython 3.13.17 (अभ्यासक्रमाचे लक्ष्य) आणि `mcp==2.3.0`. नोंदवलेल्या चाचण्या
  खालील CPython 3.13.14 आणि Windows वर केल्या होत्या.
- स्थानिक भागासाठी Docker, क्लाउड खाते, मॉडेल API किंवा क्रेडेन्शियल्सची गरज नाही.

## फिक्स्चरची रचना कशी आहे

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
| `server.py` | एक प्रतिकृती. स्टेटलेस Streamable HTTP `MCPServer` JSON प्रतिसादांसह. टूल्स `create_basket`, `add_item`, आणि `view_basket`. बेअरर टोकनला प्रिन्सिपलशी जोडते, `x-replica` आणि `x-replica-pid` प्रतिसाद हेडर्स जोडते तसेच उपलब्ध करून देते `/healthz`. |
| `balancer.py` | एक छोटी राउंड-रॉबिन रिव्हर्स प्रॉक्सी. ती कॉलरला कधीही एखाद्या प्रतिकृतीशी बांधून ठेवत नाही. जोडणी होऊ शकली नाही, तर ती पुढील प्रतिकृतीचा प्रयत्न करते. विनंती पाठवल्यानंतर एखादी प्रतिकृती बंद पडली, तर ती `502` सह `x-upstream-error: after-send`परत करते, कारण टूलने बदल नोंदवला आहे की नाही हे तिला कळू शकत नाही. |
| `fleet.py` | दोन्ही प्रतिकृती आणि बॅलन्सर तात्पुरत्या लूपबॅक पोर्ट्सवर सुरू करते, `/healthz` ठरावीक वेळेत प्रतिसादाची वाट पाहते आणि प्रतिकृती बंद करते किंवा पुन्हा सुरू करते. |
| `client.py` | परिस्थिती चालवते, प्रत्येक विनंती कोणत्या प्रतिकृतीने हाताळली ते नोंदवते, सुरक्षितपणे पुन्हा प्रयत्न करते आणि मोजमाप छापते. |
| `cost_estimate.py` | मोजलेल्या संख्यांवरून लेबलसह खर्चाचा अंदाज तयार करते. |
| `test_two_replicas.py` | इनव्हेरियंट्स सिद्ध करणाऱ्या सात चाचण्या. |
| `Dockerfile`, `../infra/` | ऐच्छिक Azure Container Apps डिप्लॉयमेंट. अभ्यासक्रमाच्या लेखकांनी चालवलेले नाही. |

बॅलन्सर हा क्लायंट-साइड राउंड-रॉबिनऐवजी स्वतंत्र प्रक्रिया आहे. क्लायंट-साइड
लूप स्वतः प्रतिकृती निवडू शकतो, पण मग तुमच्या क्लायंटला प्रतिकृतींबद्दल माहिती असेल,
आणि खरा लोड बॅलन्सर नेमके हेच लपवतो. प्रॉक्सीमुळे
क्लायंटला एकच URL दिसतो, Azure मध्ये जसा दिसेल तसा.

## चालवा

रिपॉझिटरीच्या मूळ फोल्डरमधून:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS किंवा Linux वर, वापरा `python3` जर `python` तुमच्या PATH मध्ये नसेल.

### अपेक्षित आउटपुट

प्रोसेस आयडी, पोर्ट्स, ट्रेस आयडी आणि वेळा प्रत्येक रनमध्ये वेगळ्या असतात. प्रतिकृतींचा
क्रम सुरुवात करू शकतो `B`. हे नोंदवलेल्या रनमधून घेतले आहे:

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

प्रत्येक `[A#9:502 -> B#10:200]` ट्रेलमध्ये प्रतिकृती, JSON-RPC `id`आणि
प्रत्येक प्रयत्नासाठीचा HTTP स्टेटस असतो. बंद केलेल्या प्रक्रियेचा Windows एक्झिट कोड
`1`आहे. एक्झिट कोड `70` त्या चाचणी हुकमधून येतो जो प्रतिकृतीने बदल
नोंदवल्यानंतर तिला बंद पाडतो.

## सत्र-आधारित चिकटपणाची गरज का नाही

स्पेसिफिकेशननुसार MCP हा स्टेटलेस प्रोटोकॉल आहे. मध्ये
[स्टेटलेसपणा](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
सर्व्हर **नको** की क्लायंटने तीच जोडणी किंवा
प्रक्रिया पुन्हा वापरावी, आणि विनंत्यांमध्ये टिकणारी स्थिती **आवश्यकपणे** क्लायंट प्रत्येक विनंतीत पाठवतो अशा स्पष्ट
ओळखचिन्हाने संदर्भित केली पाहिजे. Streamable HTTP
[ट्रान्सपोर्टने](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
प्रोटोकॉल-स्तरीय सत्रे काढून टाकली, त्यामुळे रूटिंगसाठी `Mcp-Session-Id` उरलेले नाही.

त्यामुळे तुमच्या कोडची दोन कामे राहतात:

1. **प्रक्रियेबाहेर स्थिती ठेवा.** दोन्ही प्रतिकृती तीच SQLite फाइल उघडतात.
   प्रत्येक टूल कॉल स्वतःचा लहान ट्रान्झॅक्शन उघडतो आणि लिहिताना
   `BEGIN IMMEDIATE`वापरतो, त्यामुळे दोन प्रक्रिया अपूर्ण लेखन एकमेकांत मिसळत नाहीत.
2. **हँडलचा प्रत्येक वापर अधिकृत करा.** `create_basket` एक
   अंदाज न लावता येणारा `basket_id`परत करते आणि स्टोअरमध्ये त्याचा मालक असलेला प्रिन्सिपल नोंदवला जातो
   . `view_basket` आणि `add_item` बास्केट शोधतात *तसेच* ला
   इतराच्या बास्केटसाठी तेच `Basket unavailable` उत्तर मिळते, जे एखादे
   अस्तित्वात नसलेले बास्केट असल्यास मिळेल; त्यामुळे त्रुटीवरून हँडल
   खरे आहे याची पुष्टी होत नाही.

दोन्ही कामे कोड आणि डेटामध्ये असल्यामुळे Azure Container Apps मधील
[सत्र-आधारित चिकटपणा](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
त्याच्या डीफॉल्ट मूल्यावरच राहतो, `none`.

## प्रतिकृती पुन्हा सुरू करा आणि स्थिती कायम ठेवा

`fleet.kill("A")` मुळे प्रतिकृती A ची प्रक्रिया संपते. बॅलन्सरचा जोडणीचा प्रयत्न
अयशस्वी होतो, म्हणून तो विनंती B कडे पाठवतो; B स्टोअरमधून बास्केट वाचतो.
`fleet.restart("A")` नवीन प्रोसेस आयडी आणि नवीन
पोर्टसह नवीन प्रक्रिया सुरू करते आणि बॅलन्सरला नवीन पत्ता कळवला जातो. पुन्हा सुरू झालेली A नंतर अशी
बास्केट हाताळते जी तयार होताना तिने कधीच पाहिली नव्हती. हाच स्केल-आउटचा गुणधर्म: कोणत्याही प्रतिकृतीच्या
मालकीची कोणतीही गोष्ट नसते.

## दुहेरी साइड इफेक्ट न होता पुन्हा प्रयत्न करा

धोकादायक अपयश म्हणजे प्रतिकृतीने बदल नोंदवणे आणि उत्तर देण्यापूर्वीच
बंद पडणे. चाचणी हुक हेच करतो `cheese` कॉलसाठी:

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

दोन नियमांमुळे पुन्हा प्रयत्न सुरक्षित होतो:

- **नवीन JSON-RPC `id` प्रत्येक प्रयत्नासाठी.** हा `id` फक्त प्रतिसादाची जोडणी
  त्याच्या विनंतीशी करतो. पाठवणारा ज्या विनंतीच्या प्रतिसादाची अजून वाट पाहत आहे, त्यापेक्षा तो वेगळा असणे आवश्यक आहे, असे स्पेसिफिकेशन सांगते; पण काम
  आधीच झाले आहे की नाही याबद्दल ते काहीही सांगत नाही. SDK प्रत्येक प्रयत्नासाठी नवीन
  तयार करते, त्यामुळे डुप्लिकेट ओळखण्यासाठी `id` वापरू नका
  चा `id` वापर.
- **त्याच उद्देशासाठी तीच ऑपरेशन की.** `add_item` आणि
  `create_basket` ची आवश्यकता ठेवा `operation_key`. स्टोअर प्रत्येक की, प्रत्येक
  प्रिन्सिपलसाठी, आर्ग्युमेंट्सचा फिंगरप्रिंट आणि निकालासह, बदलासोबतच्या त्याच
  ट्रान्झॅक्शनमध्ये जतन करते. तीच आर्ग्युमेंट्स देऊन पुन्हा विनंती केल्यास
  जतन केलेला निकाल `replayed: true`सह परत केला जातो. पण *वेगळी* आर्ग्युमेंट्स असल्यास विनंती
  सह नाकारली जाते. `Operation key already used for a different request`.

`client.py` फक्त वाचनीय टूल्स किंवा ऑपरेशन की असलेल्या कॉल्सच पुन्हा प्रयत्न करते.
की आणि बास्केट कालबाह्य होतात, त्यामुळे स्टोअरचा आकार मर्यादित राहतो.

## प्रतिकृतींमधील ट्रेसेस परस्पर जोडा

स्पेसिफिकेशनमध्ये `traceparent`, `tracestate`आणि `baggage` की राखीव आहेत
मध्ये [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context साठी. `client.py` संपूर्ण ऑपरेशनसाठी एक ट्रेस आयडी आणि प्रत्येक प्रयत्नासाठी नवीन स्पॅन आयडी पाठवते: `cheese`
प्रयत्नासाठी:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

बॅलन्सर पुढे पाठवलेला ट्रेस आयडी लॉग करतो आणि प्रत्येक प्रतिकृती JSON
`tool_call` लॉग ओळ लिहिते ज्यात `trace_id`, `parent_span_id`, `jsonrpc_id`आणि
`operation_key`असतात. अपेक्षित आउटपुटमध्ये प्रतिकृती A ने बदल नोंदवलेला
प्रयत्न नोंदवला आणि प्रतिकृती B ने त्याच ट्रेसखाली पुन्हा चालवलेला प्रयत्न नोंदवला
`ba68082fee58d280957fa593d06a6a0d`. तो आयडी शोधल्यास दोन्ही स्पॅन्स मिळतील.
अवैध `traceparent` दुर्लक्षित केला जातो आणि प्रतिकृती नवीन ट्रेस सुरू करते.

ही लॅब OpenTelemetry स्पॅन्स निर्यात करण्याऐवजी लॉग ओळी लिहिते, त्यामुळे तुम्ही
कलेक्टरशिवाय त्या वाचू शकता. फील्डची नावे निर्यातक
पाठवेल त्याच्याशी जुळतात.

## लेटन्सी, कॉल्स आणि स्टोअर ऑपरेशन्स मोजा

लेटन्सी तक्त्यात प्रत्येक प्रतिकृती प्रक्रियेसाठी *एक*, ओळ आहे, त्यामुळे पुन्हा सुरू केलेल्या प्रतिकृतीला
नवीन ओळ मिळते:

- **स्टार्टअप ms**: प्रक्रिया सुरू करण्यापासून ती निरोगी `/healthz`.
- **कोल्ड ms**: त्या प्रक्रियेने हाताळलेल्या पहिल्या MCP विनंतीपर्यंतचा वेळ.
- **वॉर्म p50 ms**: उर्वरित विनंत्यांचा मध्यक.
- **विनंत्या** आणि **स्टोअर ऑपरेशन्स**: क्लायंटने मोजलेली, प्रत्येक प्रतिकृतीने
  च्या `/stats` रूटमधून मोजलेली आणि लॉग ओळींमधून मोजलेली संख्या. चाचण्या खात्री करतात की
  ही तिन्ही मोजमापे जुळतात.

ही एका मशीनवरील लूपबॅक मोजमापे आहेत. इंटरप्रिटर सुरू होण्यासारख्या गोष्टींमध्ये वेळ कुठे जातो हे ती दाखवतात,
पण ती क्लाउड लेटन्सी नाहीत. चाचण्या वेळेच्या मर्यादा नव्हे, तर इनव्हेरियंट्स तपासतात: दोन्ही प्रतिकृतींनी विनंत्या हाताळल्या आणि स्थिती टिकून राहिली.
तसेच.

## मोजलेल्या आकड्यांवरून खर्चाचा अंदाज लावा

`cost_estimate.py` हा **अंदाज**, अभियांत्रिकी पद्धती म्हणून लेबल केलेला आहे. तो
बिल, किंमतसूची किंवा प्रोटोकॉलची आवश्यकता नाही:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

किंमती बदलतात आणि प्रदेश व चलनावर अवलंबून असतात, म्हणून अभ्यासक्रमात त्या दिलेल्या नाहीत.
कॉपी करा `prices.example.json` मध्ये `prices.json`, प्रति युनिट
किंमती लिंक केलेल्या Azure किंमत पृष्ठांवरून भरा आणि चालवा:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

अंदाजात जुळणारे vCPU आणि मेमरी आकार वापरले आहेत `infra/main.bicep`. तो
मासिक मोफत वापर वजा करत नाही, कारण तो अनुदान तुमच्या सबस्क्रिप्शनमधील प्रत्येक
ॲपमध्ये सामायिक असतो. रेषीय स्केलिंगमुळे व्यस्त ॲपसाठी संगणकीय खर्च जास्त भासतो आणि
जेव्हा `minReplicas` निष्क्रिय प्रतिकृती चालू ठेवते तेव्हा तो कमी भासतो; त्यामुळे डिप्लॉय केल्यास त्याची तुलना
प्रत्यक्ष आकड्यांशी करा.

## दीर्घकाळ चालणारे स्ट्रीम विरुद्ध होस्टिंग मर्यादा

लहान टूल कॉल्स जवळजवळ कोणत्याही होस्टवर चालतात. एक `subscriptions/listen` स्ट्रीम मात्र
वेगळा असतो: ही अशी एक विनंती असते जिचा प्रतिसाद उघडाच राहतो.

| प्रश्न | `subscriptions/listen` (प्रोटोकॉल) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| एक विनंती किती वेळ चालू शकते? | प्रोटोकॉलमध्ये कमाल मर्यादा नाही. क्लायंट रद्द करेपर्यंत, सर्व्हर संपवेपर्यंत किंवा ट्रान्सपोर्ट बंद होईपर्यंत स्ट्रीम उघडा राहतो. | इनग्रेस [विनंती टाइमआउट 240 सेकंद आहे](https://learn.microsoft.com/azure/container-apps/ingress-overview). बिल आकारल्या जाणाऱ्या समर्पित वर्कलोड प्रोफाइलवर चालणाऱ्या प्रीमियम इनग्रेसमध्ये [4–30 मिनिटांचा निष्क्रिय विनंती टाइमआउट असतो](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (डीफॉल्ट 4). | HTTP-triggered फंक्शनने प्रतिसाद द्यायलाच हवा [230 सेकंदांच्या आत](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) प्रत्येक प्लॅनवर. त्यानंतर कॉलरला `502` मिळते, जरी फंक्शन चालू राहत असले तरी. |
| स्वतंत्र एक्झिक्यूशन मर्यादा | नाही. | इनग्रेसच्या पलीकडे प्रत्येक विनंतीसाठी नाही. स्केल-इन होईपर्यंत प्रतिकृती चालू राहतात. | फंक्शन टाइमआउट: Consumption मध्ये डीफॉल्ट 5 मिनिटे, कमाल 10. Flex Consumption, Premium आणि Dedicated मध्ये डीफॉल्ट 30 मिनिटे. |
| स्ट्रीम अनपेक्षितपणे संपल्यास काय होते? | ट्रान्सपोर्ट [पूर्णत्वाचा निकाल न देता बंद होतो](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). क्लायंट पुन्हा जोडू शकतो, त्याने पुन्हा `subscriptions/listen` पाठवले पाहिजे आणि सध्याची स्थिती मिळवली पाहिजे, कारण चुकलेल्या सूचना पुन्हा पाठवल्या जात नाहीत. | तेच प्रोटोकॉल नियम. स्केल-इन किंवा नवीन रिव्हिजनमुळेही उघडे स्ट्रीम संपुष्टात येऊ शकतात. | तेच प्रोटोकॉल नियम, पण ही परिस्थिती खूप अधिक वेळा उद्भवते. |
| या लॅबसाठी उपयुक्तता | वापरलेले नाही. या लॅबमधील टूल्स लहान कॉल्स आहेत. | लहान कॉल्ससाठी योग्य. दीर्घ स्ट्रीमसाठी पुन्हा जोडणी करून माहिती परत मिळवणारा क्लायंट आवश्यक आहे. | लहान कॉल्स चालतात. दीर्घकाळ ऐकत राहणारा स्ट्रीम HTTP मर्यादेत बसत नाही. |

होस्टिंग मर्यादा या प्लॅटफॉर्मच्या वस्तुस्थिती आहेत. वारंवार पुन्हा जोडण्या स्वीकारायच्या की नाही, हे
अभियांत्रिकीचा निर्णय आहे; प्रोटोकॉलची आवश्यकता नाही. 240 सेकंदांची
Container Apps मर्यादा सतत इव्हेंट पाठवणारा स्ट्रीम खंडित करते का, याची येथे
पडताळणी केलेली नाही. त्यावर अवलंबून राहण्यापूर्वी स्वतःच्या डिप्लॉयमेंटवर तपासा.

## ऐच्छिक: मर्यादित बजेटमध्ये Azure Container Apps वर डिप्लॉय करा

> [!IMPORTANT]
> **अप्रमाणित डिप्लॉयमेंट.** अभ्यासक्रमाच्या लेखकांनी संकलित केले आणि लिंट केले
> `infra/main.bicep` Bicep CLI 0.49.2 वापरून, पण इमेज बिल्ड केली नाही किंवा
> ते तैनात करा. या पायऱ्यांमुळे बिल आकारले जाणारे संसाधने तयार होतात: एक Basic
> कंटेनर रजिस्ट्री, स्टोरेज खाते, Log Analytics कार्यक्षेत्र आणि
> कंटेनर अॅप. बजेट सूचना पाठवते, पण खर्च थांबवत नाही; तसेच खर्चाचा
> डेटा 8–24 तास उशिरा येऊ शकतो. काम पूर्ण झाल्यावर सर्व संसाधने हटवा.

`infra/main.bicep` तैनाती लहान ठेवते:

- `minReplicas: 0` मूलभूतरित्या, त्यामुळे अॅप [शून्यापर्यंत स्केल होते](https://learn.microsoft.com/azure/container-apps/scale-app)
  आणि निष्क्रिय असताना वापराचे शुल्क आकारले जात नाही.
- `maxReplicas: 2`, टेम्पलेट जितकी कमाल परवानगी देते तितकी.
- सत्र-संबद्धता `none`, सिंगल रिव्हिजन मोड आणि प्रत्येक
  प्रतिकृतीसाठी 0.25 vCPU आणि 0.5 GiB.
- Log Analytics मध्ये दररोजच्या अंतर्ग्रहणाची मर्यादा आणि 30 दिवसांची डेटा-धारणा.
- प्रत्यक्ष खर्चाच्या 50% आणि 90% वर, तसेच
  अंदाजित खर्चाच्या 100% वर सूचना देणारे मासिक बजेट.
- मॅनेज्ड आयडेंटिटीने आणलेली इमेज आणि सिक्रेट म्हणून दिलेले यादृच्छिक बेअरर टोकन. सर्वसाधारण
  टोकन वापरून लूपबॅकच्या बाहेर सर्व्हर सुरू होण्यास नकार देतो;
  सार्वजनिक फिक्स्चर टोकन वापरूनही.

> [!WARNING]
> टेम्पलेट SQLite फाइल Azure Files शेअरमधून माउंट करते. त्यामुळे
> या सरावात एकच बदलणारा घटक राहतो; पण नेटवर्क फाइल सिस्टमवरील SQLite
> प्रति
> [SQLite ची स्वतःची मार्गदर्शक तत्त्वे](https://www.sqlite.org/useovernet.html)नुसारच सुरक्षित आहे. प्रत्यक्ष
> ट्रॅफिकसाठी, हाच स्टोअर करार मॅनेज्ड डेटाबेसमध्ये ठेवा.

PowerShell 7 आणि Azure CLI वापरून तैनात करा. `az acr build` इमेज तयार करते
Azure मध्ये, त्यामुळे Docker ची गरज नाही:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

स्क्रिप्ट MCP URL दाखवते आणि सेट करते `TWO_REPLICAS_TOKEN` आणि
`TWO_REPLICAS_BOB_TOKEN` तुमच्या PowerShell सत्रात, ती मूल्ये न दाखवता.

दोन उबदार प्रतिकृतींचे मोजमाप करण्यासाठी, मोजमाप करत असतानाच किमान प्रतिकृतींची संख्या वाढवा:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

कोल्ड स्टार्ट मोजण्यासाठी, अॅप शून्यापर्यंत स्केल होईपर्यंत थांबा. स्केल-इन
कूलडाउननंतर होते, त्यामुळे हे तपासा
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
त्यानंतर क्लायंट पुन्हा चालवा. त्याच्या पहिल्या विनंतीमध्ये प्रतिकृती सुरू होण्याचा वेळ समाविष्ट असतो.

प्रतिकृतींची नावे या `CONTAINER_APP_REPLICA_NAME` पर्यावरण चलातून मिळतात.
स्टोअरमधील ऑपरेशन्स आणि ट्रेस सहसंबंध हे
[Log Analytics मधील कन्सोल लॉगमधून मिळतात](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure पोर्टलमध्ये प्रत्यक्ष खर्च मोजा: उघडा **खर्च व्यवस्थापन** > **खर्च
विश्लेषण**, व्याप्ती म्हणून तुमचा संसाधन गट निवडा आणि यानुसार गटबद्ध करा **मीटर**, आणि वापरा
दैनिक सूक्ष्मता. त्याची तुलना तुमच्या `cost_estimate.py` आउटपुटशी करा आणि
तुमचे अंदाज समायोजित करा. डेटा येण्यासाठी एक दिवस द्या.

सर्व संसाधने हटवा:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

दुसरी कमांड दाखवते `false` हटवणे पूर्ण झाल्यावर.

## पडताळणी

चाचण्या येथून चालवा `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

अपेक्षित परिणाम: `7 passed`. प्रत्येक चाचणी स्वतःच्या दोन प्रतिकृती सुरू करते, त्यामुळे
चाचणी संचाला एक-दोन मिनिटे लागतात. हे जोडा `-s` विलंबतेची सारणी पाहण्यासाठी.

| निकष | चाचणी |
| --- | --- |
| कॉल दोन प्रक्रियांमध्ये आळीपाळीने जातात आणि एका प्रतिकृतीचा हँडल दुसऱ्या प्रतिकृतीवर सत्र शीर्षकाशिवाय चालतो | `test_calls_alternate_and_handle_works_on_both_replicas` |
| दुसऱ्या प्रिन्सिपलला दोन्ही प्रतिकृतींवर प्रवेश नाकारला जातो आणि टोकन नसलेल्या विनंतीलाही `401` | `test_other_principal_is_denied_on_either_replica` |
| हँडल तयार करणारी प्रतिकृती बंद करा, दुसऱ्यावर काम सुरू ठेवा, ती पुन्हा सुरू करा आणि दोन्हीवर तीच स्थिती वाचा; bob ला तरीही प्रवेश नाकारला जातो | `test_recycling_a_replica_preserves_authorized_state` |
| कमिटनंतरचा क्रॅश नव्या JSON-RPC ने पुन्हा प्रयत्न केला जातो `id` आणि त्याच ऑपरेशन कीसह; डुप्लिकेट आयटम तयार होत नाही. वेगळ्या आर्ग्युमेंट्ससाठी तीच की वापरल्यास विनंती नाकारली जाते | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| एक ट्रेस ID लोड बॅलन्सर आणि दोन्ही प्रतिकृतींना जोडतो; चुकीच्या स्वरूपाचा `traceparent` नवा ट्रेस सुरू करतो | `test_traceparent_correlates_spans_across_replicas` |
| कोल्ड आणि वॉर्म विलंबता, प्रत्येक प्रतिकृतीच्या विनंत्या आणि स्टोअर ऑपरेशन्स मोजल्या जातात, तीन पद्धतींनी गणल्या जातात आणि लेबल केलेल्या अंदाजात वापरल्या जातात | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| लूपबॅकच्या पलीकडे बांधलेली प्रतिकृती सार्वजनिक फिक्स्चर टोकन नाकारते | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

स्वतःची तपासणी करा:

- कनेक्शन त्रुटीवर लोड बॅलन्सर फेलओव्हर का करू शकतो, पण विनंती
  पाठवल्यानंतर का करू शकत नाही?
- पुन्हा प्रयत्नात ऑपरेशन की तीच ठेवली, पण
  आयटम बदलला, तर काय बिघडेल?
- सारणीतील कोणते आकडे Azure वर बदलतील आणि कोणते
  तसेच राहतील?

## स्रोताची पार्श्वभूमी

विशिष्ट तपशील (2026-07-28):

- [स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  आणि [`_meta` ट्रेस संदर्भ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [स्ट्रीम करण्यायोग्य HTTP ट्रान्सपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [सबस्क्रिप्शन्स आणि रद्द करणे](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([प्रकाशन](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, आणि `streamable_http_app()` सह
  `stateless_http=True` आणि `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` क्लायंटचा `_meta`वहन करते, यासह
  `traceparent`: `src/mcp/server/mcpserver/context.py` आणि
  `src/mcp/server/context.py`.
- प्रति विनंती नवा JSON-RPC `id` प्रत्येक विनंतीसाठी: `src/mcp/shared/jsonrpc_dispatcher.py`.
- एक `502` लोड बॅलन्सरकडून पुढे पाठवली जाते `MCPError` कोडसह `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure वरील माहितीसाठी Microsoft Learn:

- [इनग्रेसचा आढावा](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [सत्र-संबद्धता](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  आणि [पर्यावरणातील इनग्रेस सेटिंग्ज](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [स्केलिंगचे नियम आणि प्रतिकृतींच्या मर्यादा](https://learn.microsoft.com/azure/container-apps/scale-app),
  [हेल्थ प्रोब्स](https://learn.microsoft.com/azure/container-apps/health-probes),
  आणि [Azure Files स्टोरेज माउंट्स](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [बिलिंग आणि मोफत अनुदान](https://learn.microsoft.com/azure/container-apps/billing)
  आणि [अंगभूत पर्यावरण चल](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions टाइमआउट्स](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  आणि [HTTP ट्रिगर मर्यादा](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [बजेट तयार करा](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  आणि [Log Analytics ची दैनिक मर्यादा](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- किंमती: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), आणि
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

अभ्यासक्रमाच्या लेखकांनी संकलित केले आणि लिंट तपासले `infra/main.bicep` (Bicep CLI 0.49.2,
कोणत्याही चेतावण्यांशिवाय) आणि पार्स केले `infra/deploy.ps1` त्रुटींशिवाय. पडताळणी न केलेल्या गोष्टी:
टेम्पलेटची तैनाती, इमेज बिल्ड, तैनाती स्क्रिप्ट चालवणे,
Azure Files वरील SQLite लॉकिंग, बजेट हटवणे, KQL क्वेरीज, प्रत्यक्ष खर्च,
आणि Container Apps किंवा Functions दीर्घ `subscriptions/listen`
स्ट्रीमचा कसा व्यवहार करतात.

## पुढे काय

परत जा [लॅब 10, तैनाती धोरणे](../README.md), किंवा वाचा
[स्टेटलेस MCP अॅप्लिकेशन स्केल करा](../../../05-AdvancedTopics/mcp-scaling/README.md)
उत्पादनासाठीच्या पद्धती जाणून घेण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->