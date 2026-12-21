# दो वास्तविक प्रतिकृतियों पर एक ही कॉल चलाएँ

> यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह वैकल्पिक पाठ आगे बढ़ाता है [लैब 10, परिनियोजन रणनीतियाँ](../README.md). आप शुरू करते हैं
दो MCP सर्वरों को अलग-अलग ऑपरेटिंग-सिस्टम प्रक्रियाओं के रूप में चलाकर, उनके सामने एक राउंड-रॉबिन प्रॉक्सी रखते हैं
और उन्हें एक साझा स्टोर देते हैं। फिर जानबूझकर उनमें से एक को बंद कर देते हैं
और जाँचते हैं कि आपके कॉलर को इसका पता नहीं चलता।

इसे दो परिचारकों और एक रैक वाले कोट चेक की तरह समझें। आपका टिकट नंबर
रैक पर है, किसी परिचारक की याददाश्त में नहीं, इसलिए कोई भी परिचारक आपका
कोट ला सकता है। फिर भी परिचारक जाँचता है कि टिकट आपका ही है। अगर एक परिचारक
विराम लेने चला जाए, तो दूसरा उसी रैक से काम करता रहता है।

स्थानीय भाग के लिए 45–60 मिनट रखें। Azure वाला भाग वैकल्पिक है।

## आप क्या सीखेंगे

- 2026-07-28 सर्वर को सत्र-स्टिकनेस की ज़रूरत क्यों नहीं होती, और उसकी जगह क्या लेता है।
- सर्वर द्वारा जारी हैंडल हर प्रतिकृति पर उसे बनाने वाले कॉलर से कैसे जुड़ा रहता है,
  हर बार।
- प्रतिकृति के कमिट करने के बाद उसके बंद हो जाने पर सुरक्षित तरीके से दोबारा प्रयास कैसे करें: एक नया JSON-RPC
  `id`, वही एप्लिकेशन ऑपरेशन कुंजी, और कोई डुप्लिकेट साइड इफ़ेक्ट नहीं।
- W3C `traceparent` में `_meta` अलग-अलग
  प्रतिकृतियों के स्पैन जोड़ने देता है।
- कोल्ड और वार्म लेटेंसी, प्रति प्रतिकृति कॉल और स्टोर
  ऑपरेशनों को कैसे मापें, फिर इन गणनाओं से लागत का *अनुमान*.
- लंबी `subscriptions/listen` स्ट्रीम और सर्वरलेस समय-सीमाएँ विपरीत दिशाओं में क्यों खींचती हैं।
  अलग-अलग।

## पूर्वापेक्षाएँ

- पूरा करें [स्टेटलेस अनुरोध और स्पष्ट हैंडल](../../../03-GettingStarted/17-stateless-core/README.md).
  इस लैब में इसकी इन-प्रोसेस प्रतिकृतियों को वास्तविक प्रक्रियाओं में बदला जाता है।
- पढ़ें [सब्सक्रिप्शन और परिवर्तन इवेंट](../../../03-GettingStarted/19-subscriptions/README.md)
  इस लैब में आगे दी गई तुलना तालिका के लिए।
- CPython 3.13.17 (कोर्स का लक्षित संस्करण) और `mcp==2.3.0`. रिकॉर्ड किए गए रन
  नीचे Windows पर CPython 3.13.14 का उपयोग करते हैं।
- स्थानीय भाग के लिए Docker, क्लाउड खाता, मॉडल API या क्रेडेंशियल की आवश्यकता नहीं है।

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
| `server.py` | एक प्रतिकृति। JSON प्रतिक्रियाओं वाला स्टेटलेस Streamable HTTP `MCPServer` । टूल `create_basket`, `add_item`, और `view_basket`। यह बेयरर टोकन को प्रिंसिपल से जोड़ता है, जोड़ता है `x-replica` और `x-replica-pid` प्रतिक्रिया हेडर, और उपलब्ध कराता है `/healthz`. |
| `balancer.py` | एक छोटा राउंड-रॉबिन रिवर्स प्रॉक्सी। यह किसी कॉलर को किसी प्रतिकृति से बाँधकर नहीं रखता। कनेक्ट न कर पाने पर यह अगली प्रतिकृति को आज़माता है। अनुरोध भेजे जाने के बाद कोई प्रतिकृति बंद हो जाए, तो यह लौटाता है `502` के साथ `x-upstream-error: after-send`, क्योंकि इसे पता नहीं चल सकता कि टूल ने कमिट किया या नहीं। |
| `fleet.py` | अस्थायी लूपबैक पोर्ट पर दोनों प्रतिकृतियाँ और लोड बैलेंसर शुरू करता है, प्रतीक्षा करता है `/healthz` समय-सीमा तक, और प्रतिकृति को बंद या पुनः शुरू करता है। |
| `client.py` | परिदृश्य चलाता है, दर्ज करता है कि हर अनुरोध को किस प्रतिकृति ने संभाला, सुरक्षित तरीके से पुनः प्रयास करता है और माप के नतीजे दिखाता है। |
| `cost_estimate.py` | मापी गई गणनाओं को लेबल वाले लागत अनुमान में बदलता है। |
| `test_two_replicas.py` | सात परीक्षण जो अपरिवर्तनीय शर्तों को प्रमाणित करते हैं। |
| `Dockerfile`, `../infra/` | वैकल्पिक Azure Container Apps परिनियोजन। कोर्स के लेखकों ने इसे नहीं चलाया। |

लोड बैलेंसर क्लाइंट-साइड राउंड-रॉबिन के बजाय एक अलग प्रक्रिया है।
क्लाइंट-साइड लूप खुद प्रतिकृतियाँ चुन सकता है, लेकिन तब आपके क्लाइंट को प्रतिकृतियों के बारे में पता होगा,
जबकि असली लोड बैलेंसर का काम ठीक यही जानकारी छिपाना है। प्रॉक्सी के साथ,
क्लाइंट को एक ही URL दिखता है, जैसा Azure में दिखता।

## इसे चलाएँ

रिपॉज़िटरी के रूट से:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS या Linux पर, उपयोग करें `python3` अगर `python` आपके पाथ में नहीं है।

### अपेक्षित आउटपुट

हर रन में प्रक्रिया ID, पोर्ट, ट्रेस ID और समय अलग-अलग होंगे। प्रतिकृति
का क्रम शुरू हो सकता है `B`. यह रिकॉर्ड किए गए रन से है:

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

हर `[A#9:502 -> B#10:200]` ट्रेल में प्रत्येक प्रयास के लिए प्रतिकृति, JSON-RPC `id`और
HTTP स्थिति सूचीबद्ध है। बंद की गई प्रक्रिया का Windows एग्ज़िट कोड
`1`है। एग्ज़िट कोड `70` उस टेस्ट हुक से आता है जो प्रतिकृति को उसके
कमिट करने के बाद क्रैश करता है।

## सत्र-स्टिकनेस की आवश्यकता क्यों नहीं है

स्पेसिफ़िकेशन MCP को स्टेटलेस प्रोटोकॉल बनाता है।
[स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
सर्वरों को **नहीं** चाहिए कि वे क्लाइंट से वही कनेक्शन या
प्रक्रिया दोबारा इस्तेमाल करने की अपेक्षा करें, और अनुरोधों के बीच के स्टेट को **ज़रूर** एक स्पष्ट
पहचानकर्ता से संदर्भित किया जाना चाहिए, जिसे क्लाइंट हर अनुरोध पर भेजता है।
[Streamable HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ने प्रोटोकॉल-स्तरीय सत्र हटा दिए, इसलिए रूटिंग के लिए कोई `Mcp-Session-Id` नहीं है।

इससे आपके कोड के लिए दो काम रह जाते हैं:

1. **स्टेट को प्रक्रिया के बाहर रखें.** दोनों प्रतिकृतियाँ एक ही SQLite फ़ाइल खोलती हैं।
   हर टूल कॉल अपना छोटा ट्रांज़ैक्शन खोलता है, और लिखने के लिए उपयोग होता है
   `BEGIN IMMEDIATE`, ताकि दोनों प्रक्रियाएँ किसी अधूखे लेखन को एक-दूसरे के बीच न बाँटें।
2. **हैंडल के हर उपयोग को अधिकृत करें.** `create_basket` एक
   अनुमान लगाना कठिन `basket_id`जारी करता है, और स्टोर उस प्रिंसिपल को दर्ज करता है जिसका स्वामित्व
   उस पर है। `view_basket` और `add_item` बास्केट ढूँढ़ें *और* मालिक। bob
   को किसी दूसरे व्यक्ति के बास्केट के लिए वही `Basket unavailable` उत्तर मिलता है जो ऐसे
   बास्केट के लिए मिलता है जिसका अस्तित्व नहीं है, इसलिए त्रुटि से यह पुष्टि नहीं होती कि हैंडल
   असली है।

क्योंकि दोनों काम कोड और डेटा में होते हैं, Azure Container Apps की
[सत्र-स्टिकनेस](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
सेटिंग अपनी डिफ़ॉल्ट स्थिति पर रहती है, `none`.

## प्रतिकृति को रीसायकल करें और स्टेट बनाए रखें

`fleet.kill("A")` से प्रतिकृति A की प्रक्रिया समाप्त होती है। लोड बैलेंसर का कनेक्शन प्रयास
विफल होता है, इसलिए वह अनुरोध B को भेजता है, जो स्टोर से बास्केट पढ़ता है।
`fleet.restart("A")` एक नई प्रक्रिया शुरू करता है, जिसकी प्रक्रिया ID और
पोर्ट नया होता है, और लोड बैलेंसर को नया पता दिया जाता है। फिर पुनः शुरू हुई A एक ऐसे
बास्केट को संभालती है जिसे बनते हुए उसने कभी नहीं देखा। यही स्केल-आउट की विशेषता है: कोई प्रतिकृति
किसी चीज़ की मालिक नहीं होती।

## डुप्लिकेट साइड इफ़ेक्ट के बिना पुनः प्रयास करें

खतरनाक विफलता तब होती है जब कोई प्रतिकृति कमिट करने के बाद जवाब देने से पहले
बंद हो जाती है। टेस्ट हुक `cheese` कॉल के लिए ठीक यही करता है:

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

- **हर प्रयास के लिए एक नया JSON-RPC `id` ।.** केवल `id` किसी प्रतिक्रिया को
  उसके अनुरोध से जोड़ता है। स्पेसिफ़िकेशन के अनुसार यह उस हर अनुरोध से अलग होना चाहिए
  जिसके जवाब की प्रेषक अभी प्रतीक्षा कर रहा हो, और यह कुछ नहीं बताता कि काम
  पहले ही हो चुका है या नहीं। SDK हर प्रयास के लिए एक नया `id` बनाता है, इसलिए डुप्लिकेट पहचानने के लिए
  का `id` इस्तेमाल न करें।
- **एक ही आशय के लिए वही ऑपरेशन कुंजी.** `add_item` और
  `create_basket` ज़रूरी है कि एक `operation_key`हो। स्टोर प्रत्येक कुंजी को, प्रति
  प्रिंसिपल, तर्कों के फ़िंगरप्रिंट और परिणाम के साथ, परिवर्तन वाले उसी
  ट्रांज़ैक्शन में सहेजता है। उन्हीं तर्कों के साथ दोबारा आने पर
  सहेजा हुआ परिणाम `replayed: true`के साथ लौटाया जाता है। अलग *तर्कों* के साथ दोबारा आने पर अनुरोध
  के साथ अस्वीकार किया जाता है। `Operation key already used for a different request`.

`client.py` केवल रीड-ओनली टूल या ऑपरेशन कुंजी वाले कॉल का ही पुनः प्रयास करता है।
कुंजियाँ और बास्केट समाप्त हो जाते हैं, इसलिए स्टोर का आकार सीमित रहता है।

## प्रतिकृतियों के बीच ट्रेस सहसंबंधित करें

स्पेसिफ़िकेशन आरक्षित रखता है `traceparent`, `tracestate`और `baggage` कुंजियों को
में [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context के लिए। `client.py` पूरे `cheese`
ऑपरेशन के लिए एक ट्रेस ID और हर प्रयास के लिए एक नई स्पैन ID भेजता है:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

लोड बैलेंसर उस ट्रेस ID को लॉग करता है जिसे उसने आगे भेजा, और हर प्रतिकृति JSON
`tool_call` लॉग लाइन लिखती है, जिसमें `trace_id`, `parent_span_id`, `jsonrpc_id`और
`operation_key`शामिल होते हैं। अपेक्षित आउटपुट में, प्रतिकृति A ने कमिट किया हुआ
प्रयास लॉग किया और प्रतिकृति B ने रीप्ले, दोनों ट्रेस
`ba68082fee58d280957fa593d06a6a0d`के अंतर्गत। उस ID को खोजें और दोनों स्पैन मिल जाएँगे।
गलत फ़ॉर्मैट वाला `traceparent` अनदेखा किया जाता है और प्रतिकृति नया ट्रेस शुरू करती है।

यह लैब OpenTelemetry स्पैन एक्सपोर्ट करने के बजाय लॉग लाइनें लिखती है, ताकि आप
उन्हें कलेक्टर के बिना पढ़ सकें। फ़ील्ड नाम उन नामों से मेल खाते हैं जिन्हें
एक एक्सपोर्टर भेजेगा।

## लेटेंसी, कॉल और स्टोर ऑपरेशन मापें

लेटेंसी तालिका में हर प्रतिकृति *प्रक्रिया*, के लिए एक पंक्ति है, इसलिए पुनः शुरू हुई प्रतिकृति
को नई पंक्ति मिलती है:

- **स्टार्टअप ms**: प्रक्रिया शुरू करने से लेकर स्वस्थ `/healthz`.
- **कोल्ड ms**: तक, जो उस प्रक्रिया ने संभाला पहला MCP अनुरोध है।
- **वार्म p50 ms**: बाकी का माध्य।
- **अनुरोध** और **स्टोर ऑपरेशन**: क्लाइंट, प्रत्येक प्रतिकृति के
  रूट `/stats` और लॉग लाइनों द्वारा गिने जाते हैं। परीक्षण जाँचते हैं कि
  तीनों के आँकड़े मेल खाते हैं।

ये एक ही मशीन पर लूपबैक माप हैं। ये दिखाते हैं कि समय कहाँ लगता है,
जैसे इंटरप्रेटर शुरू होने में, लेकिन ये क्लाउड लेटेंसी नहीं हैं। परीक्षण
समय-सीमाएँ नहीं, बल्कि अपरिवर्तनीय शर्तें जाँचते हैं: दोनों प्रतिकृतियों ने सेवा दी और स्टेट बना रहा।

## आपने जो मापा उससे लागत का अनुमान लगाएँ

`cost_estimate.py` एक **अनुमान**, है, जिस पर इंजीनियरिंग अभ्यास का लेबल लगा है। यह
बिल, मूल्य-सूची या प्रोटोकॉल की आवश्यकता

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

नहीं है। कोर्स मूल्य नहीं देता, क्योंकि वे बदलते रहते हैं और क्षेत्र पर निर्भर हैं।
कॉपी करें `prices.example.json` को `prices.json`, लिंक किए गए Azure मूल्य निर्धारण पृष्ठों से इकाई
कीमतें भरें और चलाएँ:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

अनुमान में vCPU और मेमोरी के ऐसे आकार इस्तेमाल होते हैं जो मेल खाते हैं `infra/main.bicep`से। यह
मासिक मुफ़्त अनुदान नहीं घटाता, क्योंकि वह अनुदान आपकी सदस्यता के हर
ऐप के बीच साझा होता है। व्यस्त ऐप के लिए रैखिक स्केलिंग कंप्यूट लागत को बढ़ा-चढ़ाकर आँकती है और
जब `minReplicas` निष्क्रिय प्रतिकृतियाँ चालू रखता है, तब इसे कम आँकती है; इसलिए इसे परिनियोजन करने पर वास्तविक आँकड़ों से तुलना करें।
उनसे तुलना करें।

## लंबे समय तक चलने वाली स्ट्रीम बनाम होस्टिंग सीमाएँ

छोटी टूल कॉल लगभग किसी भी होस्ट पर चल जाती हैं। एक `subscriptions/listen` स्ट्रीम
अलग होती है: यह एक ऐसा अनुरोध है जिसकी प्रतिक्रिया खुली रहती है।

| प्रश्न | `subscriptions/listen` (प्रोटोकॉल) | Azure Container Apps | Azure Functions, HTTP ट्रिगर |
| --- | --- | --- | --- |
| एक अनुरोध कितनी देर तक चल सकता है? | प्रोटोकॉल की कोई अधिकतम सीमा नहीं। स्ट्रीम तब तक खुली रहती है जब तक क्लाइंट रद्द न करे, सर्वर समाप्त न करे या ट्रांसपोर्ट बंद न हो जाए। | इनग्रेस [अनुरोध टाइमआउट 240 सेकंड है](https://learn.microsoft.com/azure/container-apps/ingress-overview). प्रीमियम इनग्रेस, जो बिल किए जाने वाले समर्पित वर्कलोड प्रोफ़ाइल पर चलता है, अनुरोध की निष्क्रियता का टाइमआउट [4–30 मिनट तक बढ़ाता है](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (; डिफ़ॉल्ट 4). | HTTP-ट्रिगर फ़ंक्शन को [230 सेकंड](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) के भीतर जवाब देना होता है, हर प्लान पर। उसके बाद कॉलर को `502` मिलता है, जबकि फ़ंक्शन चलता रहता है। |
| अलग निष्पादन सीमा | कोई नहीं। | इनग्रेस से आगे प्रति अनुरोध कोई सीमा नहीं। प्रतिकृतियाँ तब तक चलती हैं जब तक वे स्केल-इन न हों। | फ़ंक्शन टाइमआउट: Consumption में डिफ़ॉल्ट 5 मिनट, अधिकतम 10। Flex Consumption, Premium और Dedicated में डिफ़ॉल्ट 30 मिनट। |
| स्ट्रीम अप्रत्याशित रूप से समाप्त हो जाए तो क्या होता है? | ट्रांसपोर्ट [पूरा होने का परिणाम दिए बिना बंद हो जाता है](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). क्लाइंट फिर से कनेक्ट हो सकता है, उसे दोबारा भेजना होगा `subscriptions/listen` और वर्तमान स्टेट प्राप्त करना चाहिए, क्योंकि छूटी हुई सूचनाएँ फिर से नहीं भेजी जातीं। | प्रोटोकॉल के वही नियम। स्केल-इन या नया रिविज़न भी खुली स्ट्रीम समाप्त कर सकता है। | प्रोटोकॉल के वही नियम, लेकिन ऐसा कहीं अधिक बार होता है। |
| इस लैब के लिए उपयुक्तता | इस्तेमाल नहीं किया गया। इस लैब के टूल छोटी कॉल हैं। | छोटी कॉल के लिए अच्छा विकल्प। लंबी स्ट्रीम के लिए ऐसा क्लाइंट चाहिए जो दोबारा कनेक्ट करके डेटा फिर से प्राप्त करे। | छोटी कॉल उपयुक्त हैं। लंबे समय तक चलने वाली लिसन स्ट्रीम HTTP सीमा के अनुरूप नहीं है। |

होस्टिंग सीमाएँ प्लेटफ़ॉर्म से जुड़ी वास्तविकताएँ हैं। बार-बार पुनः कनेक्ट करना स्वीकार करना है या नहीं, यह
इंजीनियरिंग अभ्यास है, प्रोटोकॉल की आवश्यकता नहीं। क्या 240-सेकंड की
Container Apps सीमा लगातार इवेंट भेजती रहने वाली स्ट्रीम को काटती है, इसकी यहाँ
जाँच नहीं की गई है। इस पर निर्भर होने से पहले अपने परिनियोजन में इसका परीक्षण करें।

## वैकल्पिक: सीमित बजट में Azure Container Apps पर परिनियोजित करें

> [!IMPORTANT]
> **असत्यापित परिनियोजन.** कोर्स के लेखकों ने संकलित किया और लिंट किया
> `infra/main.bicep` Bicep CLI 0.49.2 के साथ, लेकिन इमेज नहीं बनाई या
> इसे तैनात करें। ये चरण बिल योग्य संसाधन बनाते हैं: एक Basic
> कंटेनर रजिस्ट्री, एक स्टोरेज खाता, एक Log Analytics वर्कस्पेस और एक
> कंटेनर ऐप। बजट अलर्ट भेजता है, लेकिन खर्च रोकता नहीं है, और लागत
> का डेटा 8–24 घंटे तक देर से आ सकता है। काम पूरा होने पर सभी संसाधन हटा दें।

`infra/main.bicep` तैनाती को छोटा रखता है:

- `minReplicas: 0` डिफ़ॉल्ट रूप से, ताकि ऐप [शून्य तक स्केल होता है](https://learn.microsoft.com/azure/container-apps/scale-app)
  और निष्क्रिय रहने पर इसका कोई उपयोग शुल्क नहीं लगता।
- `maxReplicas: 2`, टेम्पलेट द्वारा अनुमत अधिकतम सीमा।
- सेशन एफिनिटी `none`, सिंगल रिविज़न मोड, और प्रति
  रेप्लिका 0.25 vCPU और 0.5 GiB।
- Log Analytics में दैनिक इनजेशन सीमा और 30 दिनों की रिटेंशन।
- मासिक बजट, जिसमें वास्तविक लागत के 50% और 90% पर तथा पूर्वानुमानित लागत के
  100% पर अलर्ट मिलते हैं।
- इमेज को मैनेज्ड आइडेंटिटी से पुल किया जाता है, और रैंडम बेयरर टोकन को
  सीक्रेट के रूप में पास किया जाता है। सर्वर, सार्वजनिक फ़िक्स्चर
  टोकन के साथ, लूपबैक के अलावा किसी अन्य पते पर शुरू होने से इनकार करता है।

> [!WARNING]
> टेम्पलेट SQLite फ़ाइल को Azure Files शेयर से माउंट करता है। इससे
> इस अभ्यास में केवल एक गतिशील घटक रहता है, लेकिन नेटवर्क फ़ाइल सिस्टम पर SQLite का उपयोग
> केवल कम समवर्ती अनुरोधों के लिए सुरक्षित है, जैसा कि
> [SQLite के अपने दिशानिर्देशों में बताया गया है](https://www.sqlite.org/useovernet.html). वास्तविक
> ट्रैफ़िक के लिए, इसी स्टोर कॉन्ट्रैक्ट को किसी मैनेज्ड डेटाबेस में रखें।

PowerShell 7 और Azure CLI से तैनात करें। `az acr build` इमेज को
Azure में बनाता है, इसलिए आपको Docker की ज़रूरत नहीं है:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

स्क्रिप्ट MCP URL प्रिंट करती है और सेट करती है `TWO_REPLICAS_TOKEN` और
`TWO_REPLICAS_BOB_TOKEN` उन्हें प्रिंट किए बिना आपके PowerShell सत्र में।

दो वार्म रेप्लिकाओं का मापन करने के लिए, मापन के दौरान ही न्यूनतम सीमा बढ़ाएँ:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

कोल्ड स्टार्ट का मापन करने के लिए, ऐप के शून्य तक स्केल होने की प्रतीक्षा करें। स्केल-इन
कूलडाउन के बाद होता है, इसलिए इसकी जाँच करें
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
फिर क्लाइंट को दोबारा चलाएँ। इसके पहले अनुरोध में रेप्लिका का स्टार्टअप समय शामिल होता है।

रेप्लिका के नाम इस `CONTAINER_APP_REPLICA_NAME` एनवायरनमेंट वेरिएबल से आते हैं।
स्टोर ऑपरेशन और ट्रेस सहसंबंध यहाँ से प्राप्त होते हैं:
[Log Analytics में कंसोल लॉग](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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
analysis**, स्कोप को अपने रिसोर्स ग्रुप पर सेट करें, और समूह बनाएँ **Meter**, के अनुसार
दैनिक ग्रैन्युलैरिटी चुनें। इसकी तुलना अपने `cost_estimate.py` आउटपुट से करें और
अपनी धारणाओं में बदलाव करें। डेटा आने के लिए एक दिन का समय दें।

सभी संसाधन हटाएँ:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

दूसरी कमांड प्रिंट करती है `false` हटाना पूरा होने पर।

## सत्यापन

टेस्ट यहाँ से चलाएँ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

अपेक्षित परिणाम: `7 passed`. हर टेस्ट रेप्लिकाओं की अपनी जोड़ी शुरू करता है, इसलिए
सूट को पूरा होने में एक-दो मिनट लगते हैं। विलंबता तालिका देखने के लिए `-s` जोड़ें।

| मानदंड | परीक्षण |
| --- | --- |
| कॉल दो प्रक्रियाओं के बीच बारी-बारी से जाती हैं, और एक रेप्लिका का हैंडल दूसरी पर बिना सेशन हेडर के काम करता है | `test_calls_alternate_and_handle_works_on_both_replicas` |
| दूसरे प्रिंसिपल को दोनों रेप्लिकाओं पर अनुमति नहीं मिलती, और बिना टोकन वाला अनुरोध `401` | `test_other_principal_is_denied_on_either_replica` |
| जिस रेप्लिका ने हैंडल बनाया था उसे बंद करें, दूसरी पर काम जारी रखें, उसे फिर शुरू करें और दोनों पर वही स्थिति पढ़ें; bob को अब भी अनुमति नहीं मिलती | `test_recycling_a_replica_preserves_authorized_state` |
| कमिट के बाद क्रैश होने पर, नए JSON-RPC और `id` उसी ऑपरेशन की के साथ पुनः प्रयास किया जाता है, जिससे कोई डुप्लिकेट आइटम नहीं बनता; अलग आर्ग्युमेंट के साथ की का पुनः उपयोग अस्वीकार किया जाता है | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| एक ट्रेस ID बैलेंसर और दोनों रेप्लिकाओं को जोड़ता है; एक malformed `traceparent` नया ट्रेस शुरू करता है | `test_traceparent_correlates_spans_across_replicas` |
| कोल्ड और वार्म विलंबता, प्रति रेप्लिका अनुरोध और स्टोर ऑपरेशन तीन तरीकों से मापे, गिने और लेबल वाले अनुमान में शामिल किए जाते हैं | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| लूपबैक से बाहर बाउंड की गई रेप्लिका सार्वजनिक फ़िक्स्चर टोकन स्वीकार करने से इनकार करती है | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

खुद को परखें:

- बैलेंसर कनेक्शन त्रुटि पर फ़ेलओवर क्यों कर सकता है, लेकिन अनुरोध
  भेज दिए जाने के बाद क्यों नहीं?
- अगर पुनः प्रयास में ऑपरेशन की का पुनः उपयोग किया जाए, लेकिन
  आइटम बदल दिया जाए, तो क्या गड़बड़ होगी?
- तालिका के कौन-से नंबर Azure पर बदलेंगे, और कौन-से
  वही रहेंगे?

## स्रोत का उद्गम

विनिर्देश (2026-07-28):

- [स्टेटलेसनेस](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  और [`_meta` ट्रेस संदर्भ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [स्ट्रीम करने योग्य HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [सब्सक्रिप्शन और रद्दीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([रिलीज़](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, और `streamable_http_app()` के साथ
  `stateless_http=True` और `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` क्लाइंट का `_meta`ले जाता है, जिसमें शामिल हैं
  `traceparent`: `src/mcp/server/mcpserver/context.py` और
  `src/mcp/server/context.py`.
- प्रत्येक अनुरोध के लिए नया JSON-RPC `id` : `src/mcp/shared/jsonrpc_dispatcher.py`.
- बैलेंसर से आया `502` सामने आता है `MCPError` कोड के साथ `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure पर, Microsoft Learn में:

- [इनग्रेशन का परिचय](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [सेशन एफिनिटी](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  और [एनवायरनमेंट इनग्रेशन सेटिंग](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [स्केलिंग नियम और रेप्लिका सीमाएँ](https://learn.microsoft.com/azure/container-apps/scale-app),
  [हेल्थ प्रोब](https://learn.microsoft.com/azure/container-apps/health-probes),
  और [Azure Files स्टोरेज माउंट](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [बिलिंग और निःशुल्क क्रेडिट](https://learn.microsoft.com/azure/container-apps/billing)
  और [बिल्ट-इन एनवायरनमेंट वेरिएबल](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions टाइमआउट](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  और [HTTP ट्रिगर सीमाएँ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [बजट बनाएँ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  और [Log Analytics की दैनिक सीमा](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- कीमतें: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), और
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

पाठ्यक्रम के लेखकों ने `infra/main.bicep` (Bicep CLI 0.49.2 का उपयोग करके संकलित और लिंट किया,
कोई चेतावनी नहीं आई) और इसे `infra/deploy.ps1` बिना त्रुटियों के पार्स किया। इनकी पुष्टि नहीं की गई:
टेम्पलेट की तैनाती, इमेज का निर्माण, तैनाती स्क्रिप्ट का चलना,
Azure Files पर SQLite लॉकिंग, बजट हटाना, KQL क्वेरी, वास्तविक लागत,
और Container Apps या Functions किसी लंबे `subscriptions/listen`
स्ट्रीम के साथ कैसा व्यवहार करते हैं।

## आगे क्या

वापस जाएँ [लैब 10, तैनाती की रणनीतियाँ](../README.md), या पढ़ें
[स्टेटलेस MCP एप्लिकेशन को स्केल करना](../../../05-AdvancedTopics/mcp-scaling/README.md)
प्रोडक्शन के पैटर्न के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->