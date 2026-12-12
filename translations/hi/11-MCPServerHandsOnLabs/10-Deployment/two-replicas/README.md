# दो वास्तविक प्रतिकृतियों पर एक ही कॉल चलाएँ

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह वैकल्पिक पाठ आगे बढ़ाता है [लैब 10, परिनियोजन रणनीतियाँ](../README.md). आप शुरू करते हैं
दो MCP सर्वर अलग-अलग ऑपरेटिंग-सिस्टम प्रक्रियाओं के रूप में, उनके आगे एक राउंड-रॉबिन प्रॉक्सी रखते हैं
और उन्हें एक साझा स्टोर देते हैं। फिर आप जानबूझकर उनमें से एक को बंद करते हैं
और जाँचते हैं कि आपके कॉलर को इसका पता न चले।

इसे दो परिचारकों और एक रैक वाले कोट चेक की तरह समझें। आपका टिकट नंबर
रैक पर होता है, किसी परिचारक की याददाश्त में नहीं, इसलिए कोई भी परिचारक आपका
कोट ला सकता है। परिचारक फिर भी जाँचता है कि टिकट आपका ही है। अगर कोई परिचारक
अवकाश पर चला जाए, तो दूसरा उसी रैक से काम करता रहता है।

स्थानीय भाग के लिए 45–60 मिनट रखें। Azure वाला भाग वैकल्पिक है।

## आप क्या सीखेंगे

- 2026-07-28 सर्वर को सत्र-अफ़िनिटी की ज़रूरत क्यों नहीं होती और उसकी जगह क्या आता है।
- सर्वर द्वारा जारी किया गया हैंडल, उसे बनाने वाले कॉलर से हर
  प्रतिकृति पर कैसे जुड़ा रहता है।
- प्रतिकृति के कमिट करने के बाद बंद हो जाने पर सुरक्षित रूप से पुनः प्रयास कैसे करें: एक नया JSON-RPC
  `id`, वही एप्लिकेशन ऑपरेशन कुंजी, और कोई डुप्लिकेट साइड इफ़ेक्ट नहीं।
- W3C `traceparent` में `_meta` अलग-अलग से
  प्रतिकृतियों के स्पैन को जोड़ने देता है।
- कोल्ड और वार्म लेटेंसी, प्रति प्रतिकृति कॉल और स्टोर
  ऑपरेशन कैसे मापें, फिर इन गिनतियों को लागत *अनुमान*.
- लंबी `subscriptions/listen` स्ट्रीम और सर्वरलेस समय-सीमाएँ किस तरह
  एक-दूसरे के विपरीत हैं।

## पूर्वापेक्षाएँ

- पूरा करें [स्टेटलेस अनुरोध और स्पष्ट हैंडल](../../../03-GettingStarted/17-stateless-core/README.md).
  इस लैब में इसकी इन-प्रोसेस प्रतिकृतियों को वास्तविक प्रक्रियाओं में ले जाया जाता है।
- पढ़ें [सदस्यताएँ और परिवर्तन इवेंट](../../../03-GettingStarted/19-subscriptions/README.md)
  इस लैब की बाद वाली तुलना-सारणी के लिए।
- CPython 3.13.17 (पाठ का लक्षित संस्करण) और `mcp==2.3.0`. रिकॉर्ड किए गए रन
  नीचे Windows पर CPython 3.13.14 का उपयोग करते हैं।
- स्थानीय भाग के लिए Docker, क्लाउड खाता, मॉडल API या क्रेडेंशियल की ज़रूरत नहीं है।

## फ़िक्स्चर एक साथ कैसे काम करता है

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

| फ़ाइल | भूमिका |
| --- | --- |
| `server.py` | एक प्रतिकृति। JSON प्रतिक्रियाओं वाला स्टेटलेस Streamable HTTP `MCPServer` । टूल `create_basket`, `add_item`, और `view_basket`। बियरर टोकन को प्रिंसिपल से जोड़ता है, `x-replica` और `x-replica-pid` प्रतिक्रिया हेडर, तथा `/healthz`. |
| `balancer.py` | एक छोटा राउंड-रॉबिन रिवर्स प्रॉक्सी। यह किसी कॉलर को किसी प्रतिकृति से बाँधकर नहीं रखता। कनेक्ट न कर पाने पर यह अगली प्रतिकृति आज़माता है। अनुरोध भेजे जाने के बाद कोई प्रतिकृति बंद हो जाए, तो यह लौटाता है `502` के साथ `x-upstream-error: after-send`, क्योंकि उसे पता नहीं चल सकता कि टूल ने कमिट किया था या नहीं। |
| `fleet.py` | दोनों प्रतिकृतियाँ और बैलेंसर अस्थायी लूपबैक पोर्ट पर शुरू करता है, समय-सीमा के साथ `/healthz` का इंतज़ार करता है, और किसी प्रतिकृति को बंद या फिर से शुरू करता है। |
| `client.py` | परिदृश्य चलाता है, हर अनुरोध को संभालने वाली प्रतिकृति रिकॉर्ड करता है, सुरक्षित रूप से पुनः प्रयास करता है, और माप प्रिंट करता है। |
| `cost_estimate.py` | मापी गई गिनतियों को लेबल वाले लागत अनुमान में बदलता है। |
| `test_two_replicas.py` | सात परीक्षण जो इन अपरिवर्तनीय शर्तों को साबित करते हैं। |
| `Dockerfile`, `../infra/` | वैकल्पिक Azure Container Apps परिनियोजन। पाठ के लेखकों ने इसे नहीं चलाया। |

बैलेंसर क्लाइंट-साइड राउंड-रॉबिन के बजाय एक अलग प्रक्रिया है।
क्लाइंट-साइड लूप स्वयं प्रतिकृतियाँ चुन सकता है, लेकिन तब आपके क्लाइंट को प्रतिकृतियों के बारे में पता होगा,
और वास्तविक लोड बैलेंसर ठीक इसी जानकारी को छिपाता है। प्रॉक्सी के साथ,
क्लाइंट को एक URL दिखता है, जैसा कि Azure में दिखेगा।

## इसे चलाएँ

रिपॉज़िटरी के रूट से:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS या Linux पर, उपयोग करें `python3` यदि `python` आपके पाथ में नहीं है।

### अपेक्षित आउटपुट

प्रोसेस ID, पोर्ट, ट्रेस ID और समय हर रन में अलग होते हैं। प्रतिकृति
का क्रम इसकी शुरुआत से हो सकता है `B`. यह रिकॉर्ड किए गए रन से है:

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

हर `[A#9:502 -> B#10:200]` ट्रेल में हर प्रयास के लिए प्रतिकृति, JSON-RPC `id`और
HTTP स्थिति दर्ज होती है। बंद की गई प्रक्रिया का Windows निकास कोड है
`1`. निकास कोड `70` टेस्ट हुक से आता है, जो प्रतिकृति को उसके
कमिट करने के बाद क्रैश करता है।

## सत्र-अफ़िनिटी की ज़रूरत क्यों नहीं है

विनिर्देश MCP को स्टेटलेस प्रोटोकॉल बनाता है।
[स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
सर्वरों को **नहीं** क्लाइंट से उसी कनेक्शन या
प्रक्रिया का दोबारा उपयोग करने की अपेक्षा करनी चाहिए, और अनुरोधों के बीच रहने वाली स्थिति को **ज़रूर** एक स्पष्ट
पहचानकर्ता से संदर्भित करना चाहिए, जिसे क्लाइंट हर अनुरोध पर भेजता है।
[Streamable HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ने प्रोटोकॉल-स्तरीय सत्र हटा दिए, इसलिए रूट करने के लिए कोई `Mcp-Session-Id` नहीं है।

इससे आपके कोड के लिए दो काम बचते हैं:

1. **स्थिति को प्रक्रिया के बाहर रखें.** दोनों प्रतिकृतियाँ एक ही SQLite फ़ाइल खोलती हैं।
   हर टूल कॉल अपना छोटा ट्रांज़ैक्शन खोलता है, और लिखने के लिए उपयोग होता है
   `BEGIN IMMEDIATE`, ताकि दोनों प्रक्रियाएँ कभी आधे-अधूरे लेखन को आपस में न मिलाएँ।
2. **हैंडल के हर उपयोग को अधिकृत करें.** `create_basket` एक
   अप्रत्याशित `basket_id`लौटाता है, और स्टोर उस प्रिंसिपल को रिकॉर्ड करता है जिसका स्वामित्व
   उस पर है। `view_basket` और `add_item` बास्केट तथा *और* मालिक को खोजते हैं। bob
   किसी और के बास्केट के लिए वही `Basket unavailable` जवाब पाता है जो उसे ऐसे
   बास्केट के लिए मिलता है जिसका अस्तित्व नहीं है, इसलिए त्रुटि से यह पुष्टि नहीं होती कि हैंडल
   वास्तविक है।

चूँकि दोनों काम कोड और डेटा में होते हैं, Azure Container Apps में
[सत्र-अफ़िनिटी](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
की सेटिंग अपने डिफ़ॉल्ट पर रहती है, `none`.

## प्रतिकृति को फिर से शुरू करें और स्थिति बनाए रखें

`fleet.kill("A")` से प्रतिकृति A की प्रक्रिया समाप्त होती है। बैलेंसर का कनेक्शन प्रयास
विफल होता है, इसलिए वह अनुरोध B को भेजता है, जो स्टोर से बास्केट पढ़ता है।
`fleet.restart("A")` एक नई प्रक्रिया को नई प्रोसेस ID और नए
पोर्ट के साथ शुरू करता है, और बैलेंसर को नया पता दिया जाता है। फिर दोबारा शुरू हुई A ऐसे
बास्केट को संभालती है जिसे बनते हुए उसने कभी नहीं देखा। यही स्केल-आउट का गुण है: किसी प्रतिकृति
के पास किसी चीज़ का स्वामित्व नहीं होता।

## बिना डुप्लिकेट साइड इफ़ेक्ट के पुनः प्रयास करें

खतरनाक स्थिति तब होती है जब कोई प्रतिकृति कमिट करके जवाब देने से पहले
बंद हो जाती है। टेस्ट हुक ठीक यही करता है `cheese` कॉल के लिए:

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

दो नियम पुनः प्रयास को सुरक्षित बनाते हैं:

- **हर प्रयास के लिए एक नया JSON-RPC `id` ।.** यह `id` केवल किसी प्रतिक्रिया को
  उसके अनुरोध के साथ जोड़ता है। विनिर्देश के अनुसार यह उस हर अनुरोध से अलग होना चाहिए
  जिसकी प्रेषक अभी भी प्रतीक्षा कर रहा हो, और यह कुछ नहीं बताता कि काम
  पहले ही हो चुका है या नहीं। SDK हर प्रयास के लिए एक नया `id` आवंटित करता है, इसलिए
  का उपयोग `id` डुप्लिकेट पहचानने के लिए न करें।
- **एक ही इरादे के लिए वही ऑपरेशन कुंजी.** `add_item` और
  `create_basket` एक `operation_key`की आवश्यकता रखें। स्टोर प्रत्येक कुंजी को प्रति
  प्रिंसिपल, तर्कों के फ़िंगरप्रिंट और परिणाम के साथ, बदलाव वाले उसी
  ट्रांज़ैक्शन में सहेजता है। समान तर्कों के साथ दोहराने पर
  सहेजा गया परिणाम `replayed: true`के साथ लौटाया जाता है। *अलग* तर्कों के साथ दोहराए गए अनुरोध को
  के साथ अस्वीकार किया जाता है। `Operation key already used for a different request`.

`client.py` केवल रीड-ओनली टूल या ऑपरेशन कुंजी वाले कॉल का ही पुनः प्रयास करता है।
कुंजियाँ और बास्केट समाप्त हो जाते हैं, इसलिए स्टोर का आकार सीमित रहता है।

## प्रतिकृतियों में ट्रेस को सहसंबंधित करें

विनिर्देश `traceparent`, `tracestate`को सुरक्षित रखता है, और `baggage` कुंजियाँ
में [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context के लिए। `client.py` पूरे ऑपरेशन के लिए एक ट्रेस ID और हर प्रयास के लिए एक नई स्पैन ID भेजता है: `cheese`
पूरे

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

बैलेंसर उस ट्रेस ID को लॉग करता है जिसे उसने आगे भेजा, और हर प्रतिकृति एक JSON
`tool_call` लॉग लाइन लिखती है जिसमें `trace_id`, `parent_span_id`, `jsonrpc_id`और
`operation_key`होता है। अपेक्षित आउटपुट में, प्रतिकृति A ने कमिट किया हुआ
प्रयास लॉग किया और प्रतिकृति B ने रीप्ले लॉग किया, दोनों ट्रेस
`ba68082fee58d280957fa593d06a6a0d`के अंतर्गत। उस ID को खोजें और आपको दोनों स्पैन मिल जाएँगे।
विकृत `traceparent` को अनदेखा किया जाता है, और प्रतिकृति नया ट्रेस शुरू करती है।

यह लैब OpenTelemetry स्पैन निर्यात करने के बजाय लॉग लाइनें लिखती है, ताकि आप
उन्हें कलेक्टर के बिना पढ़ सकें। फ़ील्ड के नाम वही हैं जो कोई
एक्सपोर्टर भेजेगा।

## लेटेंसी, कॉल और स्टोर ऑपरेशन मापें

लेटेंसी तालिका में हर प्रतिकृति *प्रक्रिया*, के लिए एक पंक्ति होती है, इसलिए दोबारा शुरू की गई प्रतिकृति
को नई पंक्ति मिलती है:

- **शुरुआत का समय ms**: प्रक्रिया शुरू करने से लेकर स्वस्थ `/healthz`.
- **कोल्ड ms**: उस प्रक्रिया द्वारा संभाली गई पहली MCP रिक्वेस्ट।
- **वार्म p50 ms**: बाकी अनुरोधों का माध्य।
- **अनुरोध** और **स्टोर ऑपरेशन**: क्लाइंट द्वारा, हर प्रतिकृति के
  रूट द्वारा `/stats` और लॉग लाइनों से गिने जाते हैं। परीक्षण जाँचते हैं कि
  तीनों के आँकड़े मेल खाते हैं।

ये एक मशीन पर लूपबैक माप हैं। ये दिखाते हैं कि समय कहाँ लगता है,
जैसे इंटरप्रेटर शुरू होने में, लेकिन ये क्लाउड लेटेंसी नहीं हैं। परीक्षण
समय-सीमाएँ नहीं, बल्कि अपरिवर्तनीय शर्तें जाँचते हैं: दोनों प्रतिकृतियों ने अनुरोध संभाले, और स्थिति बनी रही।

## मापे गए आँकड़ों से लागत का अनुमान लगाएँ

`cost_estimate.py` एक **अनुमान**, है, जिसे इंजीनियरिंग के व्यावहारिक तरीके के रूप में लेबल किया गया है। यह
बिल, मूल्य-सूची या प्रोटोकॉल की आवश्यकता नहीं है:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

पाठ में कीमतें शामिल नहीं हैं, क्योंकि वे बदलती रहती हैं और क्षेत्र तथा
मुद्रा पर निर्भर करती हैं। कॉपी करें `prices.example.json` को `prices.json`, इकाई
की कीमतें लिंक किए गए Azure मूल्य निर्धारण पृष्ठों से भरें, और चलाएँ:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

अनुमान में vCPU और मेमोरी के वही आकार उपयोग होते हैं जो `infra/main.bicep`से मेल खाते हैं। यह
मासिक मुफ़्त अनुदान घटाता नहीं है, क्योंकि यह अनुदान आपकी सदस्यता के हर
ऐप द्वारा साझा किया जाता है। व्यस्त ऐप के लिए रैखिक स्केलिंग कंप्यूट लागत को बढ़ा-चढ़ाकर बताती है और
जब `minReplicas` निष्क्रिय प्रतिकृतियों को चालू रखता है, तो उसे कम करके बताती है; इसलिए परिनियोजन करने पर
इसकी तुलना वास्तविक आँकड़ों से करें।

## लंबे समय तक चलने वाली स्ट्रीम बनाम होस्टिंग सीमाएँ

छोटी टूल कॉल लगभग किसी भी होस्ट पर चल जाती हैं। एक `subscriptions/listen` स्ट्रीम
अलग होती है: यह एक अनुरोध है जिसका जवाब खुला रहता है।

| प्रश्न | `subscriptions/listen` (प्रोटोकॉल) | Azure Container Apps | Azure Functions, HTTP ट्रिगर |
| --- | --- | --- | --- |
| एक अनुरोध कितनी देर तक चल सकता है? | प्रोटोकॉल में कोई अधिकतम सीमा नहीं। स्ट्रीम तब तक खुली रहती है जब तक क्लाइंट रद्द न करे, सर्वर उसे समाप्त न करे, या ट्रांसपोर्ट बंद न हो जाए। | इनग्रेश [अनुरोध का टाइमआउट 240 सेकंड है](https://learn.microsoft.com/azure/container-apps/ingress-overview). प्रीमियम इनग्रेश, जो बिल किए जाने वाले समर्पित वर्कलोड प्रोफ़ाइल पर चलता है, [4–30 मिनट का निष्क्रिय अनुरोध टाइमआउट](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (जोड़ता है; डिफ़ॉल्ट 4). | HTTP-ट्रिगर फ़ंक्शन को [230 सेकंड](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) के भीतर जवाब देना होगा, किसी भी प्लान पर। इसके बाद कॉलर को `502` मिलता है, जबकि फ़ंक्शन चलता रहता है। |
| अलग निष्पादन सीमा | कोई नहीं। | इनग्रेश के अलावा प्रति अनुरोध कोई सीमा नहीं। स्केल-इन होने तक प्रतिकृतियाँ चलती रहती हैं। | फ़ंक्शन टाइमआउट: Consumption में डिफ़ॉल्ट 5 मिनट, अधिकतम 10। Flex Consumption, Premium और Dedicated में डिफ़ॉल्ट 30 मिनट। |
| स्ट्रीम अप्रत्याशित रूप से समाप्त होने पर क्या होता है? | ट्रांसपोर्ट [पूरा होने का परिणाम दिए बिना बंद हो जाता है](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). क्लाइंट फिर से कनेक्ट कर सकता है, उसे दोबारा `subscriptions/listen` भेजना होगा, और उसे वर्तमान स्थिति फिर से प्राप्त करनी चाहिए, क्योंकि छूटे हुए नोटिफ़िकेशन दोबारा नहीं भेजे जाते। | प्रोटोकॉल के वही नियम लागू होते हैं। स्केल-इन या नया रिविज़न भी खुली स्ट्रीम समाप्त कर सकता है। | प्रोटोकॉल के वही नियम लागू होते हैं, लेकिन यह बहुत अधिक बार होता है। |
| इस लैब के लिए उपयुक्तता | उपयोग नहीं किया गया। इस लैब के टूल छोटी कॉल हैं। | छोटी कॉल के लिए अच्छा विकल्प। लंबी स्ट्रीम के लिए फिर से कनेक्ट करके डेटा दोबारा लाने वाला क्लाइंट चाहिए। | छोटी कॉल उपयुक्त हैं। लंबे समय तक चलने वाली लिसन स्ट्रीम HTTP सीमा के अनुकूल नहीं है। |

होस्टिंग सीमाएँ प्लेटफ़ॉर्म से जुड़े तथ्य हैं। बार-बार फिर से कनेक्ट करना स्वीकार करना है या नहीं, यह
इंजीनियरिंग का व्यावहारिक तरीका है, प्रोटोकॉल की आवश्यकता नहीं। यह कि 240-सेकंड की
Container Apps सीमा लगातार इवेंट भेजती रहने वाली स्ट्रीम को काटती है या नहीं, इसकी यहाँ
जाँच नहीं की गई है। इस पर निर्भर होने से पहले अपने परिनियोजन में इसका परीक्षण करें।

## वैकल्पिक: सीमित बजट में Azure Container Apps परिनियोजित करें

> [!IMPORTANT]
> **असत्यापित परिनियोजन.** पाठ के लेखकों ने संकलित किया और लिंट चलाया
> `infra/main.bicep` Bicep CLI 0.49.2 के साथ, लेकिन इमेज नहीं बनाई या
> इसे डिप्लॉय करें। इन चरणों से बिल योग्य संसाधन बनते हैं: एक Basic
> कंटेनर रजिस्ट्री, एक स्टोरेज खाता, एक Log Analytics वर्कस्पेस, और एक
> कंटेनर ऐप। बजट अलर्ट भेजता है, लेकिन खर्च रोकता नहीं है, और लागत का
> डेटा आने में 8–24 घंटे लग सकते हैं। काम पूरा होने पर सभी संसाधन हटा दें।

`infra/main.bicep` डिप्लॉयमेंट को छोटा रखता है:

- `minReplicas: 0` डिफ़ॉल्ट रूप से, इसलिए ऐप [शून्य तक स्केल हो जाता है](https://learn.microsoft.com/azure/container-apps/scale-app)
  और निष्क्रिय रहने पर उपयोग शुल्क नहीं लगता।
- `maxReplicas: 2`टेम्पलेट जितनी अधिकतम अनुमति देता है।
- सेशन एफिनिटी `none`एकल रिविज़न मोड, और प्रति
  रेप्लिका 0.25 vCPU और 0.5 GiB।
- Log Analytics में दैनिक इनजेशन सीमा और 30-दिन की डेटा अवधारण अवधि।
- मासिक बजट, जिसमें वास्तविक लागत के 50% और 90% तथा अनुमानित लागत के 100% पर अलर्ट हैं।
  अनुमानित लागत।
- मैनेज्ड आइडेंटिटी से प्राप्त की गई इमेज, और सीक्रेट के रूप में पास किए गए रैंडम बेयरर टोकन। सर्वर लूपबैक से बाहर
  सार्वजनिक फ़िक्स्चर टोकन के साथ शुरू होने से इनकार करता है।
  टोकन।

> [!WARNING]
> टेम्पलेट SQLite फ़ाइल को Azure Files शेयर से माउंट करता है। इससे
> इस अभ्यास में केवल एक ही बदलता हुआ घटक रहता है, लेकिन नेटवर्क फ़ाइल सिस्टम पर SQLite का उपयोग
> केवल कम समवर्तीता के लिए सुरक्षित है, जैसा कि
> [SQLite के अपने दिशानिर्देशों में बताया गया है](https://www.sqlite.org/useovernet.html)। वास्तविक
> ट्रैफ़िक के लिए, इसी स्टोर कॉन्ट्रैक्ट को किसी मैनेज्ड डेटाबेस में रखें।

PowerShell 7 और Azure CLI से डिप्लॉय करें। `az acr build` इमेज को
Azure में बनाता है, इसलिए आपको Docker की ज़रूरत नहीं है:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

स्क्रिप्ट MCP URL प्रिंट करती है और `TWO_REPLICAS_TOKEN` तथा
`TWO_REPLICAS_BOB_TOKEN` को प्रिंट किए बिना आपके PowerShell सत्र में सेट करती है।

दो चालू रेप्लिकाओं का मापन करने के लिए, मापते समय ही न्यूनतम संख्या बढ़ाएँ:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

कोल्ड स्टार्ट का मापन करने के लिए, ऐप के शून्य तक स्केल हो जाने तक प्रतीक्षा करें। स्केल-इन
कूलडाउन के बाद होता है, इसलिए जाँचें
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
फिर क्लाइंट दोबारा चलाएँ। इसके पहले अनुरोध में रेप्लिका का स्टार्टअप समय शामिल होता है।

रेप्लिका के नाम `CONTAINER_APP_REPLICA_NAME` एनवायरनमेंट वेरिएबल से आते हैं।
स्टोर ऑपरेशन और ट्रेस सहसंबंध
[Log Analytics में कंसोल लॉग से आते हैं](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure पोर्टल में वास्तविक लागत मापें: खोलें **Cost Management** > **Cost
analysis**, स्कोप को अपने संसाधन समूह पर सेट करें और इनके आधार पर समूह बनाएँ **Meter**, और उपयोग करें
दैनिक बारीकी। इसकी तुलना अपने `cost_estimate.py` आउटपुट से करें और
अपनी धारणाएँ समायोजित करें। डेटा आने के लिए एक दिन का समय दें।

सभी संसाधन हटा दें:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

दूसरा कमांड प्रिंट करता है `false` जब हटाने की प्रक्रिया पूरी हो जाती है।

## सत्यापन

टेस्ट चलाएँ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

अपेक्षित परिणाम: `7 passed`। हर टेस्ट रेप्लिकाओं की अपनी जोड़ी शुरू करता है, इसलिए
टेस्ट सूट में एक या दो मिनट लगते हैं। देखने के लिए जोड़ें `-s` लेटेंसी तालिका।

| मानदंड | टेस्ट |
| --- | --- |
| कॉल दो प्रक्रियाओं के बीच बारी-बारी से जाती हैं, और एक रेप्लिका का हैंडल दूसरी पर बिना सेशन हेडर के काम करता है | `test_calls_alternate_and_handle_works_on_both_replicas` |
| दूसरे प्रिंसिपल को दोनों रेप्लिकाओं पर अस्वीकार कर दिया जाता है, और बिना टोकन वाले अनुरोध को `401` | `test_other_principal_is_denied_on_either_replica` |
| जिस रेप्लिका ने हैंडल बनाया था उसे बंद करें, दूसरी पर काम जारी रखें, उसे रीस्टार्ट करें, और दोनों पर वही स्थिति पढ़ें; bob को अब भी अस्वीकार किया जाता है | `test_recycling_a_replica_preserves_authorized_state` |
| कमिट के बाद क्रैश होने पर नए JSON-RPC के साथ दोबारा प्रयास किया जाता है `id` और वही ऑपरेशन कुंजी इस्तेमाल होती है, इसलिए डुप्लिकेट आइटम नहीं बनता; अलग तर्कों के लिए उसी कुंजी का दोबारा उपयोग अस्वीकार किया जाता है | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| एक ट्रेस ID बैलेंसर और दोनों रेप्लिकाओं को जोड़ता है; एक गलत फ़ॉर्मैट वाला `traceparent` नया ट्रेस शुरू करता है | `test_traceparent_correlates_spans_across_replicas` |
| कोल्ड और वॉर्म लेटेंसी, प्रति रेप्लिका अनुरोध, और स्टोर ऑपरेशन मापे जाते हैं, तीन तरीकों से गिने जाते हैं, और लेबल वाले अनुमान में दिए जाते हैं | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| लूपबैक से बाहर बाइंड की गई रेप्लिका सार्वजनिक फ़िक्स्चर टोकन अस्वीकार करती है | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

खुद जाँचें:

- कनेक्शन त्रुटि होने पर बैलेंसर फ़ेलओवर क्यों कर सकता है, लेकिन अनुरोध
  भेज दिए जाने के बाद क्यों नहीं?
- अगर रीट्राय में ऑपरेशन कुंजी वही रहती, लेकिन
  आइटम बदल जाता, तो क्या गड़बड़ होती?
- तालिका में कौन-से आँकड़े Azure पर बदलेंगे, और कौन-से
  वही रहेंगे?

## स्रोत का विवरण

विशिष्टता (2026-07-28):

- [स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  और [`_meta` ट्रेस कॉन्टेक्स्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [स्ट्रीम करने योग्य HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [सब्सक्रिप्शन और कैंसलेशन](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([रिलीज़](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, और `streamable_http_app()` के साथ
  `stateless_http=True` और `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` क्लाइंट का `_meta`ले जाता है, जिसमें शामिल हैं
  `traceparent`: `src/mcp/server/mcpserver/context.py` और
  `src/mcp/server/context.py`.
- हर अनुरोध के लिए एक नया JSON-RPC `id` प्रति अनुरोध: `src/mcp/shared/jsonrpc_dispatcher.py`.
- बैलेंसर से आने वाला एक `502` इस रूप में सामने आता है `MCPError` कोड के साथ `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure के लिए, Microsoft Learn पर:

- [इनग्रेशन का अवलोकन](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [सेशन एफिनिटी](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  और [एनवायरनमेंट इनग्रेशन सेटिंग](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [स्केलिंग नियम और रेप्लिका सीमाएँ](https://learn.microsoft.com/azure/container-apps/scale-app),
  [हेल्थ प्रोब](https://learn.microsoft.com/azure/container-apps/health-probes),
  और [Azure Files स्टोरेज माउंट](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [बिलिंग और मुफ़्त क्रेडिट](https://learn.microsoft.com/azure/container-apps/billing)
  और [बिल्ट-इन एनवायरनमेंट वेरिएबल](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions टाइमआउट](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  और [HTTP ट्रिगर सीमाएँ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [बजट बनाएँ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  और [Log Analytics की दैनिक सीमा](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- कीमतें: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), और
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

कोर्स के लेखकों ने संकलित किया और लिंटर चलाया `infra/main.bicep` (Bicep CLI 0.49.2,
कोई चेतावनी नहीं) और पार्स किया `infra/deploy.ps1` बिना त्रुटियों के। सत्यापित नहीं किया गया:
टेम्पलेट का डिप्लॉयमेंट, इमेज बिल्ड, डिप्लॉयमेंट स्क्रिप्ट का रन,
Azure Files पर SQLite लॉकिंग, बजट हटाना, KQL क्वेरी, वास्तविक लागत,
और Container Apps या Functions लंबे `subscriptions/listen`
स्ट्रीम के साथ कैसा व्यवहार करते हैं।

## आगे क्या

वापस जाएँ [लैब 10, डिप्लॉयमेंट रणनीतियाँ](../README.md)या पढ़ें
[स्टेटलेस MCP एप्लिकेशन को स्केल करना](../../../05-AdvancedTopics/mcp-scaling/README.md)
प्रोडक्शन पैटर्न के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->