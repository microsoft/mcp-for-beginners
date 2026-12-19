# MCP के माध्यम से वास्तविक-समय डेटा संसाधित करें

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

चलाए जा सकने वाले उदाहरण Python का उपयोग करते हैं **3.13.17** और `mcp` **2.3.0** से
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**चरण 5 · उन्नत · अनुमानित 60–120 मिनट**, सेटअप, डाउनलोड
और क्लाउड प्रावधान को छोड़कर। पूरा करें [मॉड्यूल 09](../../09-CaseStudy/README.md)
और तैयार करें [स्थानीय परीक्षण परिवेश](../README.md#run-and-validate).
ब्रोकर एक सेवा है जो अनुप्रयोगों के बीच इवेंट प्राप्त और वितरित करती है।
Pulsar सब्सक्रिप्शन यह परिभाषित करता है कि उपभोक्ता संदेश कैसे साझा करते हैं और उनकी पुष्टि कैसे करते हैं।
सर्वर-सेंट इवेंट्स (SSE) सर्वर के लिए HTTP पर इवेंट भेजने का एक तरीका है।

## सीखने के उद्देश्य

- ब्रोकर डेटा स्ट्रीमिंग और MCP प्रतिक्रिया स्ट्रीमिंग के बीच अंतर पहचानें।
- अनुरोध-सीमित प्रगति के साथ सीमित इवेंट बैच संसाधित करें।
- बैकप्रेशर, रद्दीकरण, क्रम और रीप्ले नीतियां लागू करें।
- टास्क हैंडल, सब्सक्रिप्शन और अनुरोध प्रगति में से चुनें, और
  हर एक की विफलता से उबरें।
- Kafka/Pulsar एकीकरण को इंटरऑपरेबल MCP एंडपॉइंट के पीछे डिज़ाइन करें।

## उदाहरण चलाएँ

शुरुआत करें `stream_observations` में
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). यह 1-10
सिंथेटिक ऑब्ज़र्वेशन संसाधित करता है, हर एक के बाद प्रगति बताता है, और अंतिम
संरचित परिणाम लौटाता है। सिंथेटिक मान स्पष्ट टेस्ट फ़िक्स्चर हैं, कोई
ब्रोकर विफल होने पर उपयोग किया जाने वाला प्रोडक्शन फ़ॉलबैक नहीं।

से `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

परीक्षण आधिकारिक SDK के माध्यम से कॉल करता है, ऑब्ज़र्वेशन का क्रम और
तीन प्रगति अपडेट सत्यापित करता है, और अंतिम `resultType: "complete"`.
क्लाइंट आउटपुट में ऐसा परिणाम देखें जिसमें तीन ऑब्ज़र्वेशन हों और उनके
अनुक्रम मान हों `0`, `1`, और `2`। यदि Python इंपोर्ट विफल हो, तो सक्रिय करें
से परिवेश [मॉड्यूल सेटअप](../README.md#run-and-validate).
को [क्यू अडैप्टर](../../../../05-AdvancedTopics/samples/queue_transport.py) सीमित क्षमता वाली
एक-संदेश क्यू और नियतात्मक ट्रांसपोर्ट क्लीनअप प्रदर्शित करता है।

## तीन अलग-अलग स्ट्रीम

| स्ट्रीम | उद्देश्य | अवधि |
| --- | --- | --- |
| ब्रोकर टॉपिक | स्थायी इवेंट और चेकपॉइंट | MCP से स्वतंत्र |
| टूल प्रतिक्रिया/प्रगति | एक ऑपरेशन का काम बताना | वह अनुरोध |
| `subscriptions/listen` | ऑप्ट-इन किए गए बदलाव की सूचनाएँ | एक POST स्ट्रीम |

मनमाने टेलीमेट्री डेटा को MCP संसाधन-बदलाव सूचनाओं के रूप में न भेजें और
किसी टूल अनुरोध को सामान्य ब्रोकर सब्सक्रिप्शन की तरह हमेशा खुला न रखें। सीमित
क्वेरी, स्नैपशॉट या सर्वर द्वारा जारी कर्सर हैंडल दें, जो
अनुप्रयोग के लिए उपयुक्त हों। हैंडल की समय-सीमा होनी चाहिए, उन्हें रद्द किया जा सके, और हर उपयोग पर उनकी अनुमति जाँची जानी चाहिए।

MCP में कनेक्शन-व्यापी इनिशियलाइज़ेशन या प्रोटोकॉल सत्र नहीं होता। टूटी हुई
प्रतिक्रिया स्ट्रीम में उसका चालू अनुरोध खो जाता है; मौजूदा Streamable HTTP
SSE इवेंट ID या `Last-Event-ID`के माध्यम से फिर से शुरू नहीं होती। अनुप्रयोग का कर्सर
जानबूझकर रीप्ले का समर्थन कर सकता है, लेकिन यह ट्रांसपोर्ट को फिर से शुरू करना नहीं है।

## बाद में फिर पूछें, बदलाव होने पर मुझे बताएँ, या बताएँ कि काम कैसा चल रहा है

जब क्लाइंट केवल उत्तर की प्रतीक्षा नहीं कर सकता, तो वह तीन में से एक
सवाल पूछ रहा होता है। MCP 2026-07-28 हर सवाल का जवाब अलग तंत्र से देता है, और
हर तंत्र अलग तरह से विफल होता है। चुनाव अपने सवाल के आधार पर करें, न कि
"स्ट्रीमिंग" शब्द के आधार पर:

| पैटर्न | MCP तंत्र | इसमें प्रयुक्त स्ट्रीम | इसे कौन शुरू करता है | विफलता पर क्या होता है | क्लाइंट आगे क्या करता है | लैब |
| --- | --- | --- | --- | --- | --- | --- |
| **बाद में फिर पूछें** | Tasks एक्सटेंशन, `io.modelcontextprotocol/tasks`. यह Beta एक्सटेंशन है जिसे आप ऑप्ट-इन करते हैं; यह कोर प्रोटोकॉल का हिस्सा नहीं है। कॉल एक टास्क हैंडल लौटाती है; फिर आप उपयोग करते हैं `tasks/get`, `tasks/update`, और `tasks/cancel`. | कोई स्ट्रीम खुली नहीं रखी जाती। हर पोल एक छोटा अनुरोध होता है जिसकी अपनी प्रतिक्रिया होती है। | क्लाइंट एक्सटेंशन घोषित करता है। सर्वर हर अनुरोध के लिए तय करता है कि हैंडल लौटाना है या नहीं। | किसी दूसरे कॉलर का `tasks/get` हो जाता है `-32602`। एक `tasks/cancel` तब स्वीकार किया जाता है जब टास्क अभी भी `working`. | टर्मिनल स्थिति तक पहुँचने तक टास्क ID को स्थायी संग्रहण में रखें और पोल करें `pollIntervalMs` पर। | [Tasks लैब](../mcp-tasks/README.md#run-the-lab) |
| **कैटलॉग बदलने पर मुझे बताएँ** | कोर `subscriptions/listen`, फ़िल्टर सहित, जैसे `toolsListChanged` या `resourceSubscriptions`, एक स्वीकृति और सब्सक्रिप्शन ID से टैग की गई सूचनाएँ। | लिसन अनुरोध की अपनी दीर्घकालिक प्रतिक्रिया स्ट्रीम। | क्लाइंट, उन सूचना प्रकारों के नाम देकर जिन्हें वह चाहता है। | स्ट्रीम बिना `subscriptions/listen` परिणाम के समाप्त होती है। बंद रहने के दौरान हुआ बदलाव फिर से नहीं भेजा जाता। | नई अनुरोध ID के साथ फिर से सुनें, नई स्वीकृति की प्रतीक्षा करें, फिर उस डेटा को दोबारा पढ़ें जिस पर आप निर्भर हैं। | [Subscriptions लैब](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **बताएँ कि यह अनुरोध कैसा चल रहा है** | कोर `notifications/progress`, अनुरोध द्वारा भेजे गए `progressToken` से मेल खाता है `_meta`. | उस एक अनुरोध की प्रतिक्रिया स्ट्रीम। | क्लाइंट, एक `progressToken`भेजकर। सर्वर तय करता है कि रिपोर्ट करनी है या नहीं। | प्रगति 2 में से 2 तक पहुँचने के बाद उत्तर खो जाता है। स्ट्रीम फिर शुरू नहीं होती और उत्तर दोबारा वितरित नहीं किया जाता। | नतीजा जानने के लिए फिर से पढ़ें, या नई अनुरोध ID के साथ नया अनुरोध भेजें। लिखने वाले ऑपरेशन के साथ एक ऑपरेशन कुंजी भेजें। | [Subscriptions लैब, कॉल स्ट्रीम](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

आप इनका साथ में उपयोग कर सकते हैं। Subscriptions लैब एक लिसन स्ट्रीम खुली रखती है
जबकि वह प्रगति बताने वाले टूल को कॉल करती है, और क्लाइंट दोनों को
इनसे अलग पहचानता है `subscriptionId` और `progressToken`.

### ट्रेस कैप्चर करें और जाँचें

नीचे दिया गया हर विफलता ट्रेस लैब के अपने सर्वर कोड के वास्तविक रन से आता है,
न कि हाथ से लिखे गए उदाहरण से। [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) चलाता है
हर परिदृश्य को अलग Python प्रक्रिया में, हर संदेश रिकॉर्ड करते हुए और
एक विफलता शामिल करते हुए। `05-AdvancedTopics/mcp-realtimestreaming/traces`चलाएँ:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` दोनों लैब फिर चलाता है और नए कैप्चर की तुलना सहेजे गए
फ़िक्स्चर से करता है। यह प्रिंट करता है `Checked 3 fixtures: a fresh capture of each lab matches.`
स्क्रिप्ट को बिना `--check` चलाएँ, ताकि लैब बदलने के बाद फ़िक्स्चर दोबारा लिखे जा सकें।
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) केवल सहेजे गए फ़िक्स्चर पढ़ता है, इसलिए इसे
नेटवर्क की ज़रूरत नहीं है। यह अंत में दिखाता है `Ran 19 tests` और `OK`, और हर परीक्षण का नाम
उस दावे के आधार पर रखा गया है जिसकी वह जाँच करता है, जैसे
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

हर अंश को इस तरह संक्षिप्त किया गया है कि हर संदेश एक पंक्ति में हो:

- `->` क्लाइंट से सर्वर की ओर है, `<-` सर्वर से क्लाइंट की ओर है, और `XX` एक सर्वर
  संदेश है जिसे टेस्ट रिले ने छोड़ दिया।
- `#` पंक्तियाँ दिखाती हैं कि क्लाइंट ऐप ने क्या देखा, या लैब ने कौन-सा कदम उठाया।
- अंशों में शामिल नहीं हैं `jsonrpc`, प्रति-अनुरोध `_meta` (प्रोटोकॉल संस्करण,
  क्लाइंट जानकारी और क्षमताएँ), कैश संकेत, TTL, टास्क टाइमस्टैम्प,
  `isError: false`, सामग्री `type`, और किसी संसाधन का `uri` और `mimeType` में
  पढ़ने के परिणाम। इनमें `server/discover` और `tools/list`
  लेन-देन भी शामिल नहीं हैं। इनमें `progressToken` और सब्सक्रिप्शन ID रखे गए हैं। फ़िक्स्चर में
  हर संदेश मौजूद है, और `test_readme_excerpts_come_from_the_fixtures`
  हर अंश-पंक्ति को उनसे मिलाकर जाँचता है।

### विफलता ट्रेस: बाद में फिर पूछें

स्रोत: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
यहाँ से कैप्चर किया गया [Python Tasks लैब](../mcp-tasks/solution/python/README.md)
मेमोरी में Streamable HTTP पर। हर `->` और `<-` जोड़ी एक POST और उसकी
HTTP प्रतिक्रिया है। Alice और Bob अलग-अलग क्लाइंट हैं, जिनके अपने bearer
टोकन हैं, इसलिए हर एक अनुरोध ID 1 से शुरू करता है और `server/discover`. `<taskId>`
यादृच्छिक टास्क ID की जगह लेता है; फ़िक्स्चर कभी भी `Authorization`
हेडर रिकॉर्ड नहीं करता।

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

**यह क्या दिखाता है:** टास्क हैंडल कोई क्रेडेंशियल नहीं है, और रद्दीकरण
की स्वीकृति का अर्थ काम समाप्त होना नहीं है। Bob को मना कर दिया जाता है, और Alice का टास्क
बना रहता है `working` जब तक बाद का पोल यह न दिखाए कि `cancelled`.

किसी `tasks/get` प्रतिक्रिया में, `resultType: "complete"` प्रतिक्रिया का वर्णन करता है,
और `status` टास्क का वर्णन करता है। ये नियम यहाँ से आते हैं
[Tasks विनिर्देश](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [टास्क रद्द करना](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "सफलता पर, सर्वर **अवश्य** खाली
  परिणाम के साथ अनुरोध की पुष्टि करे।" टास्क की दिखाई देने वाली स्थिति "**हो सकती है** बनी रहे `working` (या कोई
  अन्य गैर-टर्मिनल स्थिति) स्वीकृति के बाद।" "रद्द करना
  **सहकारी प्रक्रिया है**: अनुरोध इरादे का संकेत देता है, और सर्वर तय करता है कि उसे
  कब और कैसे स्वीकार करना है।"
- [सुरक्षा संबंधी विचार](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "सर्वर **अवश्य** यह सुनिश्चित करने के लिए हर टास्क-संबंधित अनुरोध पर प्रमाणीकरण और प्राधिकरण की जाँच
  करें कि क्लाइंट को किसी
  टास्क तक पहुँचने की अनुमति है।"
- [टास्क पोलिंग](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "क्लाइंट को **चाहिए** कि पोलिंग क्रैश या रीस्टार्ट के बाद
  फिर शुरू हो सके, इसलिए टास्क ID को स्थायी संग्रहण में सहेजें।"

"अमान्य या अस्तित्वहीन `taskId`" के लिए, विनिर्देश के
[प्रोटोकॉल त्रुटियों](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
में कहा गया है कि सर्वर **अवश्य** यह त्रुटि इनके लिए लौटाएँ `tasks/get`", जिसका अर्थ है `-32602`।
विनिर्देश किसी दूसरे कॉलर के टास्क के लिए त्रुटि परिभाषित नहीं करता। वही
`-32602` लौटाना लैब का
[तरीका](../mcp-tasks/README.md#practice-in-this-lab)है, ताकि कॉलर यह
न जान सके कि किसी और का टास्क मौजूद है या नहीं। विनिर्देश क्लाइंट को यह भी अनुमति देता है कि वह
आह्वान करने के बाद पोलिंग रोक दे `tasks/cancel`। यदि नतीजा आपके लिए महत्वपूर्ण है, तो
पोलिंग जारी रखें: काम फिर भी पूरा हो सकता है `completed`.

### विफलता ट्रेस: कैटलॉग बदलने पर मुझे बताएँ

स्रोत:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
यहाँ से कैप्चर किया गया [Subscriptions लैब](../../03-GettingStarted/19-subscriptions/README.md)
आधिकारिक SDK की इन-मेमोरी स्ट्रीम पर, जो वही संदेश वहन करती हैं जो
stdio। `A`, `writer`, और `B` एक सर्वर से तीन क्लाइंट कनेक्शन हैं और
एक बोर्ड है। अनुरोध ID SDK की अपनी हैं और कुछ भी छिपाया नहीं गया है।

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

**यह क्या दिखाता है:** नई लिसन स्ट्रीम को नई ID और नई
स्वीकृति मिलती है, लेकिन छूटा हुआ बदलाव नहीं। क्लाइंट को
`Missed during disconnect` केवल बोर्ड को फिर से पढ़ने पर पता चलता है; बोर्ड
संशोधन 0 से संशोधन 1 पर चला गया।

ये नियम यहाँ दिए गए
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
पृष्ठ से आते हैं:

- [स्वीकृति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "सर्वर **अवश्य** भेजे `notifications/subscriptions/acknowledged` सब्सक्रिप्शन ID वाला पहला संदेश
  के रूप में `_meta` के अंतर्गत
  `io.modelcontextprotocol/subscriptionId`".
- [सामान्य रूप से बंद होना](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ऐसा ट्रांसपोर्ट जो पूर्णता परिणाम के बिना बंद हो, यह दर्शाता है कि
  अप्रत्याशित डिस्कनेक्ट हुआ है, जिसे क्लाइंट **मान सकता है** फिर से
  कनेक्ट करने का संकेत।" stdio पर, "क्लाइंट को **अवश्य** फिर से भेजना होगा `subscriptions/listen` ताकि
  अपने सब्सक्रिप्शन फिर स्थापित कर सके — सर्वर पुनः कनेक्शन के बीच सब्सक्रिप्शन स्थिति
  सहेजकर नहीं रखता।"

नई स्ट्रीम पर छूटा हुआ बदलाव दोबारा नहीं भेजा जाता, इसलिए नई
स्वीकृति के बाद फिर से पढ़ने पर क्लाइंट छूटी हुई जानकारी पा लेता है। लैब एक
संसाधन के अपडेट सब्सक्राइब करती है। `toolsListChanged`, `promptsListChanged`, और
`resourcesListChanged` फ़िल्टर उसी लिसन स्ट्रीम, स्वीकृति और
पुनर्प्राप्ति का उपयोग करते हैं, लेकिन यह ट्रेस उनकी जाँच नहीं करता।

### विफलता ट्रेस: बताएँ कि यह अनुरोध कैसा चल रहा है

स्रोत: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
यहाँ से कैप्चर किया गया `import_tasks` और `add_task` टूल्स को
उन्हीं इन-मेमोरी स्ट्रीम पर। कनेक्शन `C` में लिसन स्ट्रीम पहले से
`listen-1` खुली है। रिले दो उत्तर छोड़ देता है: `import_tasks` के बाद का परिणाम
दोनों प्रगति सूचनाएँ, और कुंजी वाले `add_task`का उत्तर। SDK का
एक-सेकंड टाइमआउट फिर यह रिपोर्ट करता है `-32001`.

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

**यह क्या दिखाता है:** प्रगति 2 में से 2 तक पहुँची, लेकिन उत्तर कभी नहीं आया, इसलिए
प्रगति ने क्लाइंट को बताया कि काम हो रहा था, यह नहीं कि उसका अंत कैसे हुआ। क्लाइंट
परिणाम जानने के लिए पढ़ता है और उसी ऑपरेशन कुंजी के साथ लिखने का प्रयास एक नए अनुरोध के रूप में दोहराता है
(ID 4, 3 नहीं) जिसे सर्वर
दो बार लागू नहीं करता।

ये नियम विनिर्देश से लिए गए हैं:

- [चेंजलॉग, बड़ा बदलाव 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “अनुरोध-विशिष्ट सूचनाएँ, जैसे `notifications/progress` और
  `notifications/message` अनुरोध की प्रतिक्रिया स्ट्रीम पर प्रवाहित होती रहती हैं
  जिस अनुरोध से वे संबंधित हैं, उसकी स्ट्रीम पर, न कि `subscriptions/listen` स्ट्रीम पर।”
- [चेंजलॉग, बड़ा बदलाव 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “प्रतिक्रिया स्ट्रीम टूटने से उस समय चल रहा अनुरोध खो जाता है; क्लाइंट को **अवश्य**
  नए अनुरोध ID के साथ उसे नए अनुरोध के रूप में फिर से जारी करना होगा।”
- [प्रगति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “प्रगति सूचनाएँ **अवश्य** पूरा होने के बाद रुक जानी चाहिए।”
- [रद्द करना](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio पर, “क्लाइंट को **अवश्य** एक `notifications/cancelled`
  सूचना भेजनी होगी जिसमें अनुरोध ID का संदर्भ हो।” Streamable HTTP पर, “
  SSE प्रतिक्रिया स्ट्रीम बंद करना रद्दीकरण संकेत है।”

इन इन-मेमोरी स्ट्रीम पर, stdio की तरह, लिसन अपडेट और प्रगति
एक ही चैनल साझा करते हैं; `subscriptionId` और `progressToken` उन्हें अलग रखते हैं।
Streamable HTTP पर, प्रगति `tools/call` POST की अपनी SSE
प्रतिक्रिया स्ट्रीम पर यात्रा करती। `-32001` Python SDK का टाइमआउट कोड है, विनिर्देश की त्रुटि नहीं:
चेंजलॉग `-32000` को `-32019` कार्यान्वयन-निर्धारित छोड़ता है।
`operation_key` तर्क लैब की इंजीनियरिंग पद्धति है, प्रोटोकॉल की
विशेषता नहीं; देखें [विश्वसनीयता साइडकार](../../08-BestPractices/reliability-sidecars/README.md).

## किसी टूल के पीछे Kafka या Pulsar कनेक्ट करें

मानक MCP सर्वर को सार्वजनिक इंटरफ़ेस बनाए रखें और अंदरूनी तौर पर ब्रोकर
उपभोक्ता का उपयोग करें। Kafka के लिए, टॉपिक/पार्टिशन प्राधिकरण,
उपभोक्ता-समूह का स्वामित्व, ऑफ़सेट कमिट और डुप्लिकेट हैंडलिंग परिभाषित करें। Pulsar के लिए,
सब्सक्रिप्शन प्रकार, पावती, नकारात्मक पावती और
पुनः-वितरण नीति परिभाषित करें। अनुमति-सूची से बाहर निकलने के लिए मॉडल द्वारा दिए गए टॉपिक या सब्सक्रिप्शन का उपयोग न करें।
अनुमति-सूची से बाहर निकलने के लिए किसी टॉपिक या सब्सक्रिप्शन का उपयोग न करें।

अंदरूनी कतारों की सीमा तय करें और असीमित मेमोरी के बजाय बैकप्रेशर का उपयोग करें।
डेडलाइन और रद्दीकरण आगे भेजें, और जीवनचक्र
सफ़ाई के दौरान उपभोक्ताओं को बंद करें। प्राप्ति की पावती को सफल प्रसंस्करण से अलग रखें।
सुरक्षित चेकपॉइंट तभी दर्ज करें जब आपके एप्लिकेशन का इनवेरिएंट पूरा हो जाए।
न MCP और न ही कोई ब्रोकर अपने-आप किसी साइड इफ़ेक्ट को बिल्कुल एक बार निष्पादित होना सुनिश्चित करते हैं।

IoT के लिए, इवेंट समय का उपयोग करें और देर से आने वाली रीडिंग को स्वीकार करें। वित्तीय या परिचालन
निर्णयों के लिए, कम विलंबता को शुद्धता के बराबर न मानें; पुराने डेटा और
क्रम से बाहर आने वाले डेटा के लिए नीतियाँ तय करें। एनालिटिक्स के लिए, रीप्ले/बैकफ़िल वर्कलोड को
इंटरैक्टिव अनुरोधों से अलग रखें और साझा कोटा की सुरक्षा करें।

## सीमाओं का परीक्षण और प्रमाण

सीमित टूल इंटरफ़ेस को बनाए रखते हुए सिंथेटिक ऑब्ज़र्वेशन प्रोड्यूसर को अपने नियंत्रण वाले ब्रोकर से बदलें।
डुप्लिकेट और क्रम से बाहर आने वाले इवेंट, उपभोक्ता
की विफलता, समाप्त कर्सर, रद्दीकरण और पूरी भरी अंदरूनी कतार का परीक्षण करें।
अनुरोध विलंबता के साथ-साथ शुरू से अंत तक इवेंट की आयु भी मापें।

स्थानीय उदाहरण MCP सीमा का परीक्षण करता है; यह सक्रिय
Kafka/या Pulsar कनेक्टिविटी, टिकाऊ रीप्ले, क्लाउड परिनियोजन, थ्रूपुट या एक
पूर्ण इवेंट-प्रोसेसिंग प्लेटफ़ॉर्म स्थापित नहीं करता। इनका परीक्षण प्रावधानित ब्रोकरों के साथ करें।

विफलता ट्रेस में इन-मेमोरी ट्रांसपोर्ट और नकली घड़ी का उपयोग किया गया है। वे किसी
वास्तविक नेटवर्क व्यवधान, Streamable HTTP प्रतिक्रिया स्ट्रीम के बीच में टूटने,
या C# Tasks लैब में प्रगति के दौरान टूटने को नहीं दिखाते।

## जाँचें और दोहराएँ

क्या एक टूल कॉल की प्रगति स्ट्रीम टिकाऊ ब्रोकर सब्सक्रिप्शन होती है?
नहीं। वह उस अनुरोध से जुड़ी होती है; टिकाऊ रीप्ले और चेकपॉइंट अलग
एप्लिकेशन और ब्रोकर से जुड़े विषय हैं। स्थानीय उदाहरण सीमित
सिंथेटिक बैच को संसाधित करता है, लाइव इवेंट को नहीं।

सर्वर ने आपका `tasks/cancel`स्वीकार कर लिया है। क्या काम रुक गया है? ज़रूरी नहीं
। रद्दीकरण सहयोगात्मक होता है, इसलिए अगर परिणाम
महत्त्वपूर्ण है तो पोलिंग जारी रखें। और अगर आपकी लिसन स्ट्रीम टूट जाए, तो फिर से लिसन करें और दोबारा पढ़ें: नई
स्ट्रीम वह सामग्री फिर से नहीं चलाएगी जो आपसे छूट गई।

## आगे क्या

**पिछला:** [वेब खोज](../web-search-mcp/README.md) ·
**अगला:** [रीयल-टाइम वेब खोज](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->