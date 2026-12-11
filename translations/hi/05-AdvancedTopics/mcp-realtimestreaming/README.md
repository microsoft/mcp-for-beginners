# MCP के माध्यम से रीयल-टाइम डेटा संसाधित करें

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

चलाने योग्य उदाहरण Python का उपयोग करते हैं **3.13.17** और `mcp` **2.3.0** से
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**चरण 5 · उन्नत · अनुमानित 60–120 मिनट**, सेटअप, डाउनलोड,
और क्लाउड प्रावधान को छोड़कर। पूरा करें [मॉड्यूल 09](../../09-CaseStudy/README.md)
और तैयार करें [स्थानीय परीक्षण परिवेश](../README.md#run-and-validate).
ब्रोकर एक सेवा है जो अनुप्रयोगों के बीच इवेंट प्राप्त और वितरित करती है।
Pulsar सब्सक्रिप्शन यह निर्धारित करता है कि उपभोक्ता संदेशों को कैसे साझा और स्वीकार करते हैं।
सर्वर-सेंट इवेंट (SSE) सर्वर द्वारा HTTP पर इवेंट भेजने का एक तरीका है।

## अधिगम उद्देश्य

- ब्रोकर डेटा स्ट्रीमिंग और MCP प्रतिक्रिया स्ट्रीमिंग के बीच अंतर पहचानें।
- अनुरोध-विशिष्ट प्रगति के साथ सीमित इवेंट बैच संसाधित करें।
- बैकप्रेशर, रद्दीकरण, क्रम और रीप्ले नीतियाँ लागू करें।
- टास्क हैंडल, सब्सक्रिप्शन और अनुरोध प्रगति में से चुनें, और
  हर एक की विफलता से उबरें।
- Kafka/Pulsar एकीकरण को एक इंटरऑपरेबल MCP एंडपॉइंट के पीछे डिज़ाइन करें।

## उदाहरण चलाएँ

शुरुआत करें `stream_observations` में
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). यह 1-10
कृत्रिम प्रेक्षणों को संसाधित करता है, हर एक के बाद प्रगति की सूचना देता है, और अंतिम
संरचित परिणाम लौटाता है। कृत्रिम मान स्पष्ट परीक्षण फिक्स्चर हैं, न कि
ब्रोकर विफल होने पर उत्पादन-स्तरीय वैकल्पिक व्यवस्था।

से `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

परीक्षण आधिकारिक SDK के माध्यम से कॉल करता है, प्रेक्षणों का क्रम और
तीन प्रगति अपडेट सत्यापित करता है, और अंतिम `resultType: "complete"`.
क्लाइंट आउटपुट में ऐसा परिणाम देखें जिसमें तीन प्रेक्षण हों और
क्रमांक मान `0`, `1`और `2`हों। यदि Python इंपोर्ट विफल हो, तो सक्रिय करें
से परिवेश [मॉड्यूल सेटअप](../README.md#run-and-validate).
को [कतार एडाप्टर](../../../../05-AdvancedTopics/samples/queue_transport.py) सीमित
एक-संदेश वाली कतारों और नियतात्मक ट्रांसपोर्ट सफ़ाई का प्रदर्शन करता है।

## तीन अलग-अलग स्ट्रीम

| स्ट्रीम | उद्देश्य | अवधि |
| --- | --- | --- |
| ब्रोकर टॉपिक | टिकाऊ इवेंट और चेकपॉइंट | MCP से स्वतंत्र |
| टूल प्रतिक्रिया/प्रगति | एक ऑपरेशन के कार्य की रिपोर्ट करें | वह अनुरोध |
| `subscriptions/listen` | चयनित परिवर्तन सूचनाएँ | एक POST स्ट्रीम |

मनमाने टेलीमेट्री डेटा को MCP संसाधन-परिवर्तन सूचनाओं के रूप में न भेजें और
किसी टूल अनुरोध को सामान्य ब्रोकर सब्सक्रिप्शन की तरह हमेशा खुला न रखें। सीमित
क्वेरी, स्नैपशॉट या अनुप्रयोग के अनुकूल सर्वर द्वारा जारी किए गए कर्सर हैंडल उपलब्ध कराएँ।
हैंडल की समय-सीमा होनी चाहिए, उन्हें रद्द किया जा सकना चाहिए, और हर उपयोग पर उनका प्राधिकरण जाँचा जाना चाहिए।

MCP में सभी कनेक्शनों पर लागू होने वाला इनिशियलाइज़ेशन या प्रोटोकॉल सेशन नहीं है। टूटी हुई
प्रतिक्रिया स्ट्रीम में उड़ान के दौरान मौजूद अनुरोध खो जाता है; मौजूदा Streamable HTTP
SSE इवेंट ID या `Last-Event-ID`के ज़रिए फिर से शुरू नहीं होता। एक अनुप्रयोग कर्सर
जानबूझकर रीप्ले का समर्थन कर सकता है, लेकिन यह ट्रांसपोर्ट को फिर से शुरू करना नहीं है।

## बाद में फिर पूछो, बदलाव होने पर बताओ, या बताओ कि काम कैसा चल रहा है

जब क्लाइंट केवल उत्तर की प्रतीक्षा नहीं कर सकता, तो वह तीन में से एक
सवाल पूछ रहा होता है। MCP 2026-07-28 हर सवाल का उत्तर अलग तंत्र से देता है, और हर
तंत्र अलग तरह से विफल होता है। आप कौन-सा सवाल पूछ रहे हैं, उसी के आधार पर चुनें—
"स्ट्रीमिंग" शब्द के आधार पर नहीं:

| पैटर्न | MCP तंत्र | यह किस स्ट्रीम का उपयोग करता है | इसे कौन शुरू करता है | विफलता पर क्या होता है | इसके बाद क्लाइंट क्या करता है | प्रयोगशाला |
| --- | --- | --- | --- | --- | --- | --- |
| **बाद में फिर पूछो** | Tasks एक्सटेंशन, `io.modelcontextprotocol/tasks`. यह एक Beta एक्सटेंशन है जिसे आप वैकल्पिक रूप से सक्षम करते हैं, यह कोर प्रोटोकॉल का हिस्सा नहीं है। कॉल एक टास्क हैंडल लौटाता है; फिर आप उपयोग करते हैं `tasks/get`, `tasks/update`, और `tasks/cancel`. | कोई स्ट्रीम खुली नहीं रखी जाती। हर पोल एक छोटा अनुरोध होता है जिसकी अपनी प्रतिक्रिया होती है। | क्लाइंट एक्सटेंशन घोषित करता है। सर्वर हर अनुरोध के लिए तय करता है कि हैंडल लौटाना है या नहीं। | किसी अन्य कॉलर का `tasks/get` पाता है `-32602`। एक `tasks/cancel` को तब स्वीकार किया जाता है जब टास्क अभी भी `working`. | टास्क ID को टिकाऊ स्टोरेज में रखें, और पोल करें `pollIntervalMs` जब तक टास्क अंतिम स्थिति तक न पहुँच जाए। | [Tasks प्रयोगशाला](../mcp-tasks/README.md#run-the-lab) |
| **कैटलॉग में बदलाव होने पर बताओ** | कोर `subscriptions/listen`, जैसे फ़िल्टर के साथ `toolsListChanged` या `resourceSubscriptions`, एक स्वीकृति, और सब्सक्रिप्शन ID से टैग की गई सूचनाएँ। | सुनने के अनुरोध की अपनी दीर्घकालिक प्रतिक्रिया स्ट्रीम। | क्लाइंट, उन सूचना प्रकारों के नाम देकर जिन्हें वह चाहता है। | स्ट्रीम बिना किसी `subscriptions/listen` परिणाम के समाप्त हो जाती है। इसके बंद रहने के दौरान हुआ बदलाव दोबारा नहीं भेजा जाता। | नई अनुरोध ID के साथ फिर सुनें, नई स्वीकृति की प्रतीक्षा करें, फिर उस डेटा को दोबारा पढ़ें जिस पर आप निर्भर हैं। | [सब्सक्रिप्शन प्रयोगशाला](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **बताओ कि यह अनुरोध कैसा चल रहा है** | कोर `notifications/progress`, अनुरोध द्वारा भेजे गए `progressToken` से मेल खाता है `_meta`. | उस एक अनुरोध की प्रतिक्रिया स्ट्रीम। | क्लाइंट, एक `progressToken`भेजकर। सर्वर तय करता है कि रिपोर्ट करनी है या नहीं। | 2 में से 2 तक प्रगति पहुँचने के बाद उत्तर खो जाता है। स्ट्रीम को फिर शुरू करने या उत्तर दोबारा भेजने का कोई तरीका नहीं है। | नतीजा जानने के लिए फिर से पढ़ें, या नई अनुरोध ID के साथ नया अनुरोध भेजें। लिखने वाले ऑपरेशन के साथ ऑपरेशन कुंजी भेजें। | [सब्सक्रिप्शन प्रयोगशाला, कॉल स्ट्रीम](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

आप इन्हें साथ में इस्तेमाल कर सकते हैं। सब्सक्रिप्शन प्रयोगशाला एक सुनने वाली स्ट्रीम खुली रखती है
जबकि वह प्रगति की रिपोर्ट करने वाले टूल को कॉल करती है, और क्लाइंट दोनों में अंतर
इनके आधार पर बताता है `subscriptionId` और `progressToken`.

### ट्रेस कैप्चर करें और जाँचें

नीचे दिया गया प्रत्येक विफलता ट्रेस प्रयोगशालाओं के अपने सर्वर कोड के वास्तविक रन से आता है,
न कि हाथ से लिखे गए उदाहरण से। [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) चलाता है
हर परिदृश्य को एक अलग Python प्रक्रिया में, हर संदेश रिकॉर्ड करता है, और एक
विफलता उत्पन्न करता है। `05-AdvancedTopics/mcp-realtimestreaming/traces`से चलाएँ:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` दोनों प्रयोगशालाओं को फिर चलाता है और नए कैप्चर की तुलना सहेजे गए
फिक्स्चर से करता है। यह प्रिंट करता है `Checked 3 fixtures: a fresh capture of each lab matches.`
स्क्रिप्ट को बिना `--check` चलाएँ, ताकि प्रयोगशाला बदलने के बाद फिक्स्चर फिर से लिखे जा सकें।
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) केवल सहेजे गए फिक्स्चर पढ़ता है, इसलिए इसे
नेटवर्क की आवश्यकता नहीं होती। यह समाप्त होता है `Ran 19 tests` और `OK`के साथ, और हर परीक्षण का नाम
उस दावे के अनुसार होता है जिसकी वह जाँच करता है, जैसे
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

हर अंश को प्रति संदेश एक पंक्ति में संक्षिप्त किया गया है:

- `->` क्लाइंट से सर्वर तक है, `<-` सर्वर से क्लाइंट तक है, और `XX` एक सर्वर
  संदेश है जिसे परीक्षण रिले ने गिरा दिया।
- `#` पंक्तियाँ दिखाती हैं कि क्लाइंट ऐप ने क्या देखा, या प्रयोगशाला ने कौन-सा कदम उठाया।
- अंशों में ये शामिल नहीं हैं `jsonrpc`, प्रति-अनुरोध `_meta` (प्रोटोकॉल संस्करण,
  क्लाइंट जानकारी और क्षमताएँ), कैश संकेत, TTL, टास्क टाइमस्टैम्प,
  `isError: false`, सामग्री `type`, और संसाधन का `uri` और `mimeType` में
  पढ़ने के परिणाम। इनमें `server/discover` और `tools/list`
  आदान-प्रदान भी शामिल नहीं हैं। इनमें `progressToken` और सब्सक्रिप्शन ID रखे गए हैं। फिक्स्चर में
  हर संदेश है, और `test_readme_excerpts_come_from_the_fixtures`
  हर अंश पंक्ति की उनसे जाँच करता है।

### विफलता ट्रेस: बाद में फिर पूछो

स्रोत: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
से कैप्चर किया गया [Python Tasks प्रयोगशाला](../mcp-tasks/solution/python/README.md)
मेमरी में Streamable HTTP पर। हर `->` और `<-` युग्म एक POST और उसकी
HTTP प्रतिक्रिया है। Alice और Bob अलग-अलग क्लाइंट हैं, जिनके अपने bearer
टोकन हैं, इसलिए हर एक अनुरोध ID 1 से शुरू होता है; `server/discover`. `<taskId>`
रैंडम टास्क ID की जगह लेता है, और फिक्स्चर कभी भी `Authorization`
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

**इससे क्या पता चलता है:** टास्क हैंडल कोई क्रेडेंशियल नहीं है, और रद्दीकरण की
स्वीकृति का अर्थ काम का अंत नहीं है। Bob को मना कर दिया जाता है, और Alice का टास्क
बना रहता है `working` जब तक बाद के पोल में `cancelled`.

नहीं दिखता। `tasks/get` प्रतिक्रिया में, `resultType: "complete"` प्रतिक्रिया का ही वर्णन करता है,
और `status` टास्क का वर्णन करता है। ये नियम यहाँ से आते हैं
[Tasks विनिर्देश](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [टास्क रद्दीकरण](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "सफल होने पर, सर्वर **अनिवार्य रूप से** खाली
  परिणाम के साथ अनुरोध की स्वीकृति देगा।" टास्क की दिखाई देने वाली स्थिति "**हो सकती है** बनी रहे `working` (या कोई
  अन्य गैर-अंतिम स्थिति) स्वीकृति के बाद।" "रद्दीकरण
  **सहकारी**: अनुरोध इरादे का संकेत देता है, और सर्वर तय करता है कि उसे स्वीकार करना है या नहीं,
  और कब करना है।"
- [सुरक्षा संबंधी विचार](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "सर्वर **अनिवार्य रूप से** टास्क-संबंधी हर अनुरोध पर प्रमाणीकरण और प्राधिकरण जाँच
  करें, ताकि सुनिश्चित हो कि क्लाइंट को उस
  टास्क तक पहुँचने की अनुमति है।"
- [टास्क पोलिंग](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "क्लाइंट को **चाहिए कि वे** टास्क ID को टिकाऊ स्टोरेज में सहेजें, ताकि पोलिंग
  क्रैश या रीस्टार्ट के बाद फिर शुरू हो सके।"

"अमान्य या अस्तित्वहीन `taskId`" के लिए, विनिर्देश के
[प्रोटोकॉल त्रुटियाँ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
में कहा गया है: "सर्वर **अनिवार्य रूप से** यह त्रुटि लौटाएँ `tasks/get`", जिसका अर्थ है `-32602`।
विनिर्देश किसी दूसरे कॉलर के टास्क के लिए त्रुटि परिभाषित नहीं करता। वही
`-32602` लौटाना प्रयोगशाला का
[तरीका है](../mcp-tasks/README.md#practice-in-this-lab), ताकि कॉलर यह न जान सके
कि किसी और का टास्क मौजूद है या नहीं। विनिर्देश क्लाइंट को यह भी अनुमति देता है कि
का आह्वान करने के बाद वह पोलिंग रोक दे। `tasks/cancel`यदि नतीजा आपके लिए मायने रखता है, तो
पोलिंग जारी रखें: काम फिर भी इस रूप में पूरा हो सकता है `completed`.

### विफलता ट्रेस: कैटलॉग में बदलाव होने पर बताओ

स्रोत:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
से कैप्चर किया गया [सब्सक्रिप्शन प्रयोगशाला](../../03-GettingStarted/19-subscriptions/README.md)
आधिकारिक SDK की इन-मेमरी स्ट्रीम पर, जो वही संदेश ले जाती हैं जो
stdio में जाते हैं। `A`, `writer`, और `B` एक सर्वर और
एक बोर्ड से जुड़े तीन क्लाइंट कनेक्शन हैं। अनुरोध ID SDK की अपनी ID हैं, और कुछ भी छिपाया नहीं गया है।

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

**इससे क्या पता चलता है:** नई सुनने वाली स्ट्रीम को एक नई ID और नई
स्वीकृति मिलती है, लेकिन वह छूटा हुआ बदलाव नहीं मिलता। क्लाइंट को इसके बारे में पता चलता है
`Missed during disconnect` केवल बोर्ड को फिर से पढ़ने पर, जो
संशोधन 0 से संशोधन 1 पर चला गया।

ये नियम यहाँ से आते हैं
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
पृष्ठ:

- [स्वीकृति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "सर्वर को **अनिवार्य रूप से** भेजना चाहिए `notifications/subscriptions/acknowledged` के रूप में
  सब्सक्रिप्शन ID वाला पहला संदेश `_meta` के अंतर्गत
  `io.modelcontextprotocol/subscriptionId`".
- [सुगम समापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ऐसा ट्रांसपोर्ट जो समापन परिणाम के बिना बंद हो जाता है, उसका अर्थ है कि
  अप्रत्याशित डिस्कनेक्ट हुआ है, जिसे क्लाइंट **कर सकता है** का संकेत मान सकता है
  फिर से कनेक्ट करने का।" stdio पर, "क्लाइंट को **अनिवार्य रूप से** दोबारा भेजना चाहिए `subscriptions/listen` ताकि
  अपने सब्सक्रिप्शन फिर से स्थापित किए जा सकें—सर्वर
  रीकनेक्शन के बीच सब्सक्रिप्शन की स्थिति नहीं रखता।"

नई स्ट्रीम पर छूटा हुआ बदलाव दोबारा नहीं भेजा जाता, इसलिए
नई स्वीकृति के बाद फिर से पढ़ना क्लाइंट को नवीनतम स्थिति तक पहुँचने देता है। प्रयोगशाला एक
संसाधन के अपडेट सब्सक्राइब करती है। `toolsListChanged`, `promptsListChanged`, और
`resourcesListChanged` फ़िल्टर उसी सुनने वाली स्ट्रीम, स्वीकृति और
पुनर्प्राप्ति का उपयोग करते हैं, लेकिन इस ट्रेस में उनकी जाँच नहीं होती।

### विफलता ट्रेस: बताओ कि यह अनुरोध कैसा चल रहा है

स्रोत: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
सब्सक्रिप्शन प्रयोगशाला के `import_tasks` और `add_task` टूल से कैप्चर किया गया,
उन्हीं इन-मेमरी स्ट्रीम पर। कनेक्शन `C` में सुनने वाली स्ट्रीम पहले से
`listen-1` खुली है। रिले दो उत्तर गिरा देता है: `import_tasks` के बाद का परिणाम
दोनों प्रगति सूचनाएँ, और कुंजीयुक्त `add_task`का उत्तर। SDK का
एक-सेकंड का टाइमआउट फिर यह रिपोर्ट करता है `-32001`.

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

**इससे क्या पता चलता है:** प्रगति 2 में से 2 तक पहुँची, लेकिन उत्तर कभी नहीं आया, इसलिए
प्रगति ने क्लाइंट को बताया कि काम चल रहा था, यह नहीं कि उसका अंत कैसे हुआ। क्लाइंट
पढ़कर आयात का परिणाम जानता है, और उसी operation key के साथ write को एक नए अनुरोध के रूप में फिर से भेजता है
(ID 4, 3 नहीं) उसी operation key के साथ, जिसे सर्वर लागू नहीं करता
दो बार।

ये नियम विनिर्देश से आते हैं:

- [चेंजलॉग, बड़ा बदलाव 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "अनुरोध-विशिष्ट सूचनाएँ, जैसे `notifications/progress` और
  `notifications/message` अनुरोध की प्रतिक्रिया स्ट्रीम पर प्रवाहित होती रहती हैं,
  जिससे वे संबंधित होती हैं, न कि उस `subscriptions/listen` स्ट्रीम पर"।
- [चेंजलॉग, बड़ा बदलाव 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "टूटी हुई प्रतिक्रिया स्ट्रीम से इन-फ़्लाइट अनुरोध खो जाता है; क्लाइंट को **अवश्य**
  इसे नई अनुरोध ID के साथ एक नए अनुरोध के रूप में फिर से भेजना चाहिए"।
- [प्रगति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "प्रगति सूचनाएँ **अवश्य** पूरा होने के बाद रुक जानी चाहिए"।
- [रद्दीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio पर, "क्लाइंट को **अवश्य** एक सूचना भेजनी चाहिए, जो `notifications/cancelled`
  अनुरोध ID का संदर्भ देती हो।" Streamable HTTP पर, "
  SSE प्रतिक्रिया स्ट्रीम बंद करना ही रद्दीकरण का संकेत है"।

इन इन-मेमोरी स्ट्रीम पर, stdio की तरह, listen अपडेट और प्रगति
एक ही चैनल साझा करते हैं; `subscriptionId` और `progressToken` उन्हें अलग-अलग रखते हैं।
Streamable HTTP पर, प्रगति `tools/call` POST की अपनी SSE
प्रतिक्रिया स्ट्रीम पर प्रवाहित होती। `-32001` यह Python SDK का टाइमआउट कोड है, विनिर्देश की त्रुटि नहीं:
चेंजलॉग `-32000` को `-32019` कार्यान्वयन-निर्धारित छोड़ता है।
`operation_key` तर्क लैब की इंजीनियरिंग प्रथा है, प्रोटोकॉल की
विशेषता नहीं; देखें [विश्वसनीयता साइडकार](../../08-BestPractices/reliability-sidecars/README.md).

## किसी टूल के पीछे Kafka या Pulsar कनेक्ट करें

मानक MCP सर्वर को सार्वजनिक इंटरफ़ेस के रूप में रखें और आंतरिक रूप से एक ब्रोकर
उपभोक्ता इस्तेमाल करें। Kafka के लिए, topic/partition प्राधिकरण,
consumer-group स्वामित्व, offset कमिट और डुप्लिकेट प्रबंधन तय करें। Pulsar के लिए,
subscription प्रकार, acknowledgements, negative acknowledgements और
redelivery नीति तय करें। allowlist से बच निकलने के लिए मॉडल द्वारा दिया गया topic या subscription
इस्तेमाल न करें।

आंतरिक कतारों को सीमित रखें और असीमित मेमोरी के बजाय backpressure इस्तेमाल करें।
समय-सीमाएँ और रद्दीकरण आगे भेजें, और lifecycle
सफ़ाई के दौरान consumers बंद करें। प्राप्ति की पुष्टि को सफल प्रोसेसिंग से अलग रखें।
सुरक्षित checkpoint तभी दर्ज करें, जब आपका एप्लिकेशन invariant पूरा हो जाए।
न तो MCP और न ही कोई ब्रोकर अपने-आप किसी side effect को exactly-once बनाता है।

IoT के लिए, event time इस्तेमाल करें और देर से आने वाली readings को सहन करें। वित्तीय या परिचालन
निर्णयों के लिए, कम latency को शुद्धता के बराबर न मानें; पुराने डेटा और
क्रम से बाहर आने वाले डेटा की नीतियाँ तय करें। Analytics के लिए, replay/backfill वर्कलोड को
इंटरैक्टिव अनुरोधों से अलग रखें और साझा कोटा सुरक्षित रखें।

## सीमाओं का अभ्यास और साक्ष्य

कृत्रिम observation निर्माता की जगह अपने नियंत्रण वाले ब्रोकर का इस्तेमाल करें, और
सीमित टूल इंटरफ़ेस बनाए रखें। डुप्लिकेट और क्रम से बाहर आने वाले इवेंट, consumer
की विफलता, समाप्त हो चुका cursor, रद्दीकरण और भरी हुई आंतरिक कतार की जाँच करें।
अनुरोध latency के साथ-साथ end-to-end इवेंट की आयु भी मापें।

स्थानीय उदाहरण MCP सीमा का अभ्यास कराता है; यह लाइव
Kafka/या Pulsar कनेक्टिविटी, टिकाऊ replay, क्लाउड परिनियोजन, throughput या एक
पूर्ण event-processing प्लेटफ़ॉर्म स्थापित नहीं करता। इनकी जाँच प्रावधानित ब्रोकरों के साथ करें।

विफलता के ट्रेस इन-मेमोरी ट्रांसपोर्ट और नकली घड़ी का इस्तेमाल करते हैं। वे वास्तविक
नेटवर्क डिस्कनेक्शन, बीच प्रगति में टूटती Streamable HTTP प्रतिक्रिया
स्ट्रीम, या C# Tasks लैब नहीं दिखाते।

## जाँच और पुनरावलोकन

क्या किसी एक टूल कॉल की प्रगति स्ट्रीम एक टिकाऊ ब्रोकर subscription है?
नहीं। यह उसी अनुरोध से संबंधित होती है; टिकाऊ replay और checkpoint अलग
एप्लिकेशन और ब्रोकर से जुड़े विषय हैं। स्थानीय उदाहरण एक सीमित
कृत्रिम बैच प्रोसेस करता है, लाइव इवेंट नहीं।

सर्वर ने आपके `tasks/cancel`की पुष्टि की है। क्या काम रुक गया है? ज़रूरी नहीं।
रद्दीकरण सहयोगात्मक होता है, इसलिए यदि परिणाम मायने रखता है तो polling जारी रखें।
और यदि आपकी listen स्ट्रीम टूट जाए, तो फिर से listen करें और दोबारा पढ़ें: नई
स्ट्रीम छूटी हुई चीज़ों को फिर से नहीं चलाएगी।

## आगे क्या है

**पिछला:** [वेब खोज](../web-search-mcp/README.md) ·
**अगला:** [रीयल-टाइम वेब खोज](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->