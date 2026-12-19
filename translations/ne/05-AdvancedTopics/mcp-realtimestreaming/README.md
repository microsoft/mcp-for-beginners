# MCP मार्फत वास्तविक-समयको डेटा प्रशोधन गर्नुहोस्

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

चलाउन मिल्ने उदाहरणहरूले Python प्रयोग गर्छन् **3.13.17** र `mcp` **2.3.0** बाट
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**चरण ५ · उन्नत · अनुमानित ६०–१२० मिनेट**, सेटअप, डाउनलोडहरू,
र क्लाउडको व्यवस्था गर्नुपर्ने समयबाहेक। पूरा गर्नुहोस् [Module 09](../../09-CaseStudy/README.md)
र तयार गर्नुहोस् [स्थानीय परीक्षण वातावरण](../README.md#run-and-validate).
ब्रोकर एउटा सेवा हो, जसले अनुप्रयोगहरूबीचका घटनाहरू प्राप्त र वितरण गर्छ।
Pulsar सदस्यताले उपभोक्ताहरूले सन्देशहरू कसरी साझा गर्ने र तिनको पुष्टि गर्ने भन्ने परिभाषित गर्छ।
सर्भर-सेन्ट इभेन्टहरू (SSE) सर्भरले HTTP मार्फत घटनाहरू पठाउने एउटा तरिका हो।

## सिकाइका उद्देश्यहरू

- ब्रोकर डेटा स्ट्रिमिङ र MCP प्रतिक्रिया स्ट्रिमिङबीचको भिन्नता छुट्याउनुहोस्।
- अनुरोधको दायराभित्रको प्रगतिसहित सीमित घटनाहरूको ब्याच प्रशोधन गर्नुहोस्।
- ब्याकप्रेसर, रद्दीकरण, क्रमबद्धता र पुनःचलाउने नीतिहरू लागू गर्नुहोस्।
- टास्क ह्यान्डल, सदस्यता र अनुरोध प्रगतिमध्ये छनोट गर्नुहोस्, र
  प्रत्येकको विफलताबाट पुनःप्राप्त गर्नुहोस्।
- Kafka/MCP सँग अन्तरसञ्चालनीय अन्तबिन्दुको पछाडि Pulsar एकीकरण डिजाइन गर्नुहोस्।

## उदाहरण चलाउनुहोस्

सुरु गर्नुहोस् `stream_observations` मा
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)। यसले १–१० वटा
कृत्रिम अवलोकनहरू प्रशोधन गर्छ, प्रत्येकपछि प्रगति देखाउँछ र अन्तिम
संरचित नतिजा फर्काउँछ। कृत्रिम मानहरू स्पष्ट परीक्षण-नमुना हुन्,
ब्रोकर विफल हुँदा प्रयोग हुने उत्पादन विकल्प होइनन्।

बाट `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

परीक्षणले आधिकारिक SDK मार्फत कल गर्छ, अवलोकनहरूको क्रम र
तीनवटा प्रगति अद्यावधिकहरू जाँच गर्छ, र अन्तिम `resultType: "complete"`.
क्लाइन्टको नतिजामा तीनवटा अवलोकन भएको नतिजा खोज्नुहोस्, जसका क्रम
मानहरू `0`, `1`र `2`छन्। Python आयात असफल भएमा, सक्रिय गर्नुहोस्
यसबाट वातावरण [मोड्युल सेटअप](../README.md#run-and-validate).
। [क्यु एडाप्टर](../../../../05-AdvancedTopics/samples/queue_transport.py) सीमित आकारका
एक-सन्देशीय क्युहरू र निश्चित यातायात सफाइ देखाउँछ।

## तीन फरक स्ट्रिमहरू

| स्ट्रिम | उद्देश्य | अवधि |
| --- | --- | --- |
| ब्रोकर विषय | स्थायी घटनाहरू र चेकपोइन्टहरू | MCP बाट स्वतन्त्र |
| उपकरण प्रतिक्रिया/प्रगति | एउटा सञ्चालनको कामको रिपोर्ट गर्नुहोस् | त्यो अनुरोध |
| `subscriptions/listen` | सहमति दिइएका परिवर्तन सूचनाहरू | एउटा POST स्ट्रिम |

मनलाग्दी टेलिमेट्रीलाई MCP स्रोत-परिवर्तन सूचनाका रूपमा नपठाउनुहोस्, वा
सामान्य ब्रोकर सदस्यताका रूपमा उपकरण अनुरोधलाई अनन्त समय खुला नराख्नुहोस्। सीमित
क्वेरी, स्न्यापसट वा अनुप्रयोगअनुकूल सर्भरले सिर्जना गरेका कर्सर ह्यान्डलहरू उपलब्ध गराउनुहोस्।
ह्यान्डलको म्याद सकिने रद्द गर्न मिल्ने हुनुपर्छ, र प्रत्येक प्रयोगमा प्राधिकरण जाँचिनुपर्छ।

MCP मा जडानभरि लागू हुने प्रारम्भिकरण वा प्रोटोकल सत्र हुँदैन। बिग्रिएको
प्रतिक्रिया स्ट्रिमले त्यसमा रहेको अनुरोध गुमाउँछ; हालको Streamable HTTP ले
SSE घटना ID वा `Last-Event-ID`मार्फत पुनःसुरु गर्दैन। अनुप्रयोगको कर्सरले
जानाजानी पुनःचलाउन मद्दत गर्न सक्छ, तर यो यातायात पुनःसुरु गर्ने सुविधा होइन।

## पछि फेरि सोध्नुहोस्, परिवर्तन हुँदा मलाई भन्नुहोस्, वा कामको प्रगति बताउनुहोस्

जब क्लाइन्टले जवाफ पर्खेर बस्न मात्र सक्दैन, उसले तीनमध्ये एउटा
प्रश्न सोधिरहेको हुन्छ। MCP 2026-07-28 ले प्रत्येकको जवाफ फरक संयन्त्रबाट दिन्छ, र
प्रत्येक संयन्त्र फरक तरिकाले विफल हुन्छ। आफूले सोधेको प्रश्नअनुसार छनोट गर्नुहोस्,
“स्ट्रिमिङ” भन्ने शब्दका आधारमा होइन:

| ढाँचा | MCP संयन्त्र | यसले प्रयोग गर्ने स्ट्रिम | कसले सुरु गर्छ | विफलतामा के हुन्छ | क्लाइन्टले त्यसपछि के गर्छ | प्रयोगशाला |
| --- | --- | --- | --- | --- | --- | --- |
| **पछि फेरि सोध्नुहोस्** | Tasks विस्तार, `io.modelcontextprotocol/tasks`. यो तपाईंले रोजेर प्रयोग गर्ने बिटा विस्तार हो, मूल प्रोटोकल होइन। कलले टास्क ह्यान्डल फर्काउँछ; त्यसपछि तपाईं प्रयोग गर्नुहुन्छ `tasks/get`, `tasks/update`, र `tasks/cancel`. | कुनै पनि स्ट्रिम खुला राखिँदैन। प्रत्येक पोल आफ्नै प्रतिक्रियासहितको छोटो अनुरोध हुन्छ। | क्लाइन्टले विस्तार घोषणा गर्छ। सर्भरले प्रत्येक अनुरोधमा ह्यान्डल फर्काउने कि नफर्काउने निर्णय गर्छ। | अर्को कलरको `tasks/get` पाउँछ `-32602`। एउटा `tasks/cancel` टास्क चलिरहेकै बेला स्वीकृत हुन्छ `working`. | टास्क ID स्थायी भण्डारणमा राख्नुहोस्, र टास्कको अन्तिम अवस्था नपुगेसम्म `pollIntervalMs` मा पोल गर्नुहोस्। | [Tasks प्रयोगशाला](../mcp-tasks/README.md#run-the-lab) |
| **सूचीमा परिवर्तन हुँदा मलाई भन्नुहोस्** | मूल `subscriptions/listen`, जस्तै `toolsListChanged` वा `resourceSubscriptions`जस्ता फिल्टरसहित, साथै स्वीकृति र सदस्यता ID ट्याग गरिएका सूचनाहरू। | सुनुवाइ अनुरोधको आफ्नै लामो समय खुला रहने प्रतिक्रिया स्ट्रिम। | क्लाइन्टले आफूले चाहेका सूचना प्रकारको नाम दिएर। | नतिजा नआउँदै स्ट्रिम समाप्त हुन्छ। बन्द रहेको बेला भएको परिवर्तन पुनःपठाइँदैन। `subscriptions/listen` नयाँ अनुरोध ID सहित फेरि सुनुवाइ गर्नुहोस्, नयाँ स्वीकृति पर्खनुहोस्, त्यसपछि आफू निर्भर भएको कुरा फेरि पढ्नुहोस्। | सदस्यता प्रयोगशाला | [सदस्यता प्रयोगशाला](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **यो अनुरोधको प्रगति बताउनुहोस्** | मूल `notifications/progress`, अनुरोधले पठाएको `progressToken` अनुरोधसँग मेल खाने `_meta`. | त्यही अनुरोधको प्रतिक्रिया स्ट्रिम। | क्लाइन्टले एउटा `progressToken`पठाएर। रिपोर्ट गर्ने कि नगर्ने सर्भरले निर्णय गर्छ। | प्रगति २ मध्ये २ पुगेपछि जवाफ हराउँछ। स्ट्रिम फेरि सुरु हुँदैन र जवाफ पुनःपठाइँदैन। | नतिजा थाहा पाउन फेरि पढ्नुहोस्, वा नयाँ अनुरोध ID सहित नयाँ अनुरोध पठाउनुहोस्। लेखन कार्यमा सञ्चालन कुञ्जी पठाउनुहोस्। | [सदस्यता प्रयोगशाला, कल स्ट्रिम](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

तपाईंले यी सँगसँगै प्रयोग गर्न सक्नुहुन्छ। सदस्यता प्रयोगशालाले एउटा सुनुवाइ स्ट्रिम खुला राख्छ
जबकि यसले प्रगति रिपोर्ट गर्ने उपकरण कल गर्छ, र क्लाइन्टले ती दुईलाई
द्वारा छुट्याउँछ `subscriptionId` र `progressToken`.

### ट्रेसहरू सङ्कलन र जाँच गर्नुहोस्

तलका प्रत्येक विफलता ट्रेस प्रयोगशालाकै सर्भर कोडको वास्तविक रनबाट आएको हो,
हातैले लेखिएको उदाहरण होइन। [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) चलाउँछ
प्रत्येक परिदृश्य छुट्टै Python प्रक्रियामा, प्रत्येक सन्देश अभिलेख गरेर र
एउटा विफलता गराएर। `05-AdvancedTopics/mcp-realtimestreaming/traces`बाट चलाउनुहोस्:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` दुवै प्रयोगशाला फेरि चलाउँछ र नयाँ सङ्कलनलाई सुरक्षित
नमुना फाइलहरूसँग तुलना गर्छ। यसले छाप्छ `Checked 3 fixtures: a fresh capture of each lab matches.`
स्क्रिप्ट `--check` बिना चलाउनुहोस्, ताकि प्रयोगशाला परिवर्तन भएपछि नमुना फाइलहरू पुनर्लेखन होऊन्।
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ले सुरक्षित नमुना फाइलहरू मात्र पढ्छ, त्यसैले यसलाई
नेटवर्क चाहिँदैन। यो `Ran 19 tests` र `OK`सहित समाप्त हुन्छ, र प्रत्येक परीक्षणले जाँच्ने दाबीअनुसार नाम दिइएको हुन्छ, जस्तै
।
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

प्रत्येक अंशलाई प्रति सन्देश एउटा लाइनमा छोट्याइएको छ:

- `->` क्लाइन्टबाट सर्भरतर्फ हो, `<-` सर्भरबाट क्लाइन्टतर्फ हो, र `XX` सर्भरको
  सन्देश हो, जसलाई परीक्षण रिलेले खसाल्यो।
- `#` लाइनहरूले क्लाइन्ट एपले देखेको कुरा वा प्रयोगशालाले चालेको कदम देखाउँछन्।
- अंशहरूमा `jsonrpc`, प्रति-अनुरोध `_meta` (प्रोटोकल संस्करण,
  क्लाइन्ट जानकारी र क्षमताहरू), क्यास संकेत, TTL, टास्कका टाइमस्ट्याम्प,
  `isError: false`, सामग्री `type`, र स्रोतको `uri` र `mimeType` पढ्ने नतिजामा रहेका
  पनि छुटेका छन्। साथै, `server/discover` र `tools/list`
  आदानप्रदान पनि छुटेका छन्। तिनमा `progressToken` र सदस्यता ID भने राखिएका छन्। नमुना फाइलहरूमा
  सबै सन्देश छन्, र `test_readme_excerpts_come_from_the_fixtures`
  ले प्रत्येक अंशको लाइनसँग तिनको तुलना गर्छ।

### विफलता ट्रेस: पछि फेरि सोध्नुहोस्

स्रोत: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
बाट सङ्कलित [Python Tasks प्रयोगशाला](../mcp-tasks/solution/python/README.md)
मेमोरीभित्रको Streamable HTTP मार्फत। प्रत्येक `->` र `<-` जोडी एउटा POST र त्यसको
HTTP प्रतिक्रिया हो। एलिस र बब आफ्नै बेयरर टोकन भएका अलग-अलग क्लाइन्ट हुन्, त्यसैले
प्रत्येकले अनुरोध ID १ बाट सुरु गर्छ; `server/discover`. `<taskId>`
ले अनियमित टास्क ID प्रतिस्थापन गर्छ, र नमुना फाइलले कहिल्यै `Authorization`
हेडर अभिलेख गर्दैन।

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

**यसले के देखाउँछ:** टास्क ह्यान्डल प्रमाणपत्र होइन, र रद्दीकरणको
स्वीकृति कामको अन्त्य होइन। बबलाई अस्वीकार गरिन्छ, र एलिसको टास्क
रहिरहन्छ `working` पछिको पोलले `cancelled`.

नदेखाएसम्म। एउटा `tasks/get` प्रतिक्रियामा, `resultType: "complete"` ले प्रतिक्रिया आफैँलाई जनाउँछ,
र `status` ले टास्क जनाउँछ। यी नियम
[Tasks विनिर्देशन](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [टास्क रद्दीकरण](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “सफल भएमा, सर्भरले **अवश्य** खाली
  नतिजासहित अनुरोध स्वीकार गरेको पुष्टि गर्नुपर्छ।” टास्कको देखिने अवस्था "**सक्छ** रहिरहन `working` (वा कुनै
  अन्य गैर-अन्तिम अवस्था) पुष्टिपछि।” “रद्दीकरण
  **सहकार्यात्मक**: अनुरोधले अभिप्राय जनाउँछ, र त्यसलाई
  कहिले र कसरी मान्ने भन्ने सर्भरले निर्णय गर्छ।”
- [सुरक्षा विचारहरू](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “सर्भरहरूले **अवश्य** टास्कसम्बन्धी प्रत्येक अनुरोधमा प्रमाणीकरण र प्राधिकरण जाँच गर्नुपर्छ, ताकि
  क्लाइन्टसँग टास्क पहुँच गर्ने अनुमति छ भन्ने सुनिश्चित होस्।”
  ”
- [टास्क पोलिङ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “क्लाइन्टहरूले **गर्नु उपयुक्त हुन्छ** क्र्यास वा पुनःसुरुपछि पोलिङ
  फेरि सुरु गर्न टास्क ID स्थायी भण्डारणमा राख्नु।”

“अवैध वा अस्तित्वमा नभएको `taskId`” का लागि विनिर्देशनका
[प्रोटोकल त्रुटिहरू](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
भन्छन्: “सर्भरहरूले **अवश्य** यसका लागि यो त्रुटि `tasks/get`फर्काउनुपर्छ”, अर्थात् `-32602`।
अरू कसैको टास्कका लागि एउटै
`-32602` त्रुटि विनिर्देशनले तोकेको छैन। त्यही त्रुटि फर्काउनु प्रयोगशालाको
[अभ्यास](../mcp-tasks/README.md#practice-in-this-lab)हो, ताकि कलरले अरू कसैको टास्क छ कि छैन भन्ने
थाहा पाउन नसकोस्। विनिर्देशनले क्लाइन्टलाई
आह्वान गरेपछि पोलिङ रोक्न पनि अनुमति दिन्छ। `tasks/cancel`।
यदि नतिजा तपाईंका लागि महत्त्वपूर्ण छ भने पोलिङ जारी राख्नुहोस्: काम अझै `completed`.

### विफलता ट्रेस: सूचीमा परिवर्तन हुँदा मलाई भन्नुहोस्

स्रोत:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
बाट सङ्कलित [सदस्यता प्रयोगशाला](../../03-GettingStarted/19-subscriptions/README.md)
आधिकारिक SDK का मेमोरीभित्रका स्ट्रिमहरू मार्फत, जसले
stdio जस्तै सन्देशहरू बोक्छन्। `A`, `writer`, र `B` एउटै सर्भर र
एउटै बोर्डमा तीनवटा क्लाइन्ट जडानहरू हुन्। अनुरोध ID हरू SDK कै हुन्, र केही पनि लुकाइएको छैन।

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

**यसले के देखाउँछ:** नयाँ सुनुवाइ स्ट्रिमले नयाँ ID र नयाँ
स्वीकृति पाउँछ, तर छुटेको परिवर्तन पाउँदैन। क्लाइन्टले
`Missed during disconnect` बोर्ड फेरि पढेर मात्र थाहा पाउँछ, जुन
संशोधन ० बाट संशोधन १ मा पुगेको थियो।

यी नियमहरू
[सदस्यताहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
पृष्ठबाट आएका हुन्:

- [स्वीकृति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “सर्भरले **अवश्य** पठाउनुपर्छ `notifications/subscriptions/acknowledged` सदस्यताको ID बोकेको पहिलो सन्देशका रूपमा
  लाई `_meta` अन्तर्गत
  `io.modelcontextprotocol/subscriptionId`".
- [सहज बन्द](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  पूरा हुने नतिजाबिना बन्द हुने यातायातले “
  अनपेक्षित विच्छेद जनाउँछ, जसलाई क्लाइन्टले **सक्छ** सुरु गर्ने संकेतका रूपमा
  लिन।” stdio मा, “क्लाइन्टले **अवश्य** फेरि पठाउनुपर्छ `subscriptions/listen` ताकि
  सदस्यताहरू पुनःस्थापित होऊन् — पुनःजडानपछि सर्भरले सदस्यता अवस्था राख्दैन।”
  ”

नयाँ स्ट्रिममा छुटेको परिवर्तन पुनःपठाइँदैन, त्यसैले
नयाँ स्वीकृतिपछि फेरि पढ्नु नै क्लाइन्टले नयाँ अवस्थासम्म पुग्ने उपाय हो। प्रयोगशालाले एउटा
स्रोतका अद्यावधिकहरूको सदस्यता लिन्छ। `toolsListChanged`, `promptsListChanged`र
`resourcesListChanged` फिल्टरहरूले त्यही सुनुवाइ स्ट्रिम, स्वीकृति र
पुनःप्राप्ति प्रयोग गर्छन्, तर यो ट्रेसले तिनको परीक्षण गर्दैन।

### विफलता ट्रेस: यो अनुरोधको प्रगति बताउनुहोस्

स्रोत: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
बाट सङ्कलित, सदस्यता प्रयोगशालाका `import_tasks` र `add_task` उपकरणहरू
उही मेमोरीभित्रका स्ट्रिमहरूमा। जडान `C` मा सुनुवाइ स्ट्रिम पहिल्यै
`listen-1` खुला छ। रिलेले दुईवटा जवाफ खसाल्छ: `import_tasks` पछि आउने नतिजा
दुवै प्रगति सूचनापछि, र कुञ्जी भएको `add_task`को जवाफ। SDK को
एक-सेकेन्डको समयसीमाले त्यसपछि रिपोर्ट गर्छ `-32001`.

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

**यसले के देखाउँछ:** प्रगति २ मध्ये २ पुगेको थियो, तर जवाफ कहिल्यै आएन, त्यसैले
प्रगतिले ग्राहकलाई काम भइरहेको छ भन्ने बतायो, यसको अन्त्य कसरी भयो भन्ने होइन। ग्राहकले
पढेर आयातको नतिजा थाहा पाउँछ, र लेखनलाई नयाँ अनुरोधका रूपमा पुनः प्रयास गर्छ
(ID 3 होइन, ID 4) उही सञ्चालन कुञ्जीसहित, जसलाई सर्भरले
दुई पटक लागू गर्दैन।

यी नियमहरू विनिर्देशबाट आएका हुन्:

- [परिवर्तन सूची, प्रमुख परिवर्तन 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "अनुरोध-विशिष्ट सूचनाहरू, जस्तै `notifications/progress` र
  `notifications/message` सम्बन्धित अनुरोधको प्रतिक्रिया स्ट्रिममा प्रवाहित भइरहन्छन्,
  तिनीहरूसँग सम्बन्धित अनुरोधको स्ट्रिममा, त्यसमा होइन `subscriptions/listen` स्ट्रिममा"।
- [परिवर्तन सूची, प्रमुख परिवर्तन 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "प्रतिक्रिया स्ट्रिम बिग्रिएमा चलिरहेको अनुरोध हराउँछ; ग्राहकहरूले **अनिवार्य रूपमा**
  नयाँ अनुरोध ID सहित त्यसलाई नयाँ अनुरोधका रूपमा पुनः जारी गर्नुपर्छ"।
- [प्रगति](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "प्रगति सूचनाहरू **अनिवार्य रूपमा** काम पूरा भएपछि रोकिनुपर्छ"।
- [रद्द गर्ने कार्य](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio मा, "ग्राहकले **अनिवार्य रूपमा** अनुरोध ID उल्लेख गर्ने सूचना `notifications/cancelled`
  पठाउनुपर्छ।" Streamable HTTP मा, "
  SSE प्रतिक्रिया स्ट्रिम बन्द गर्नु नै रद्द गर्ने सङ्केत हो।"

stdio मा जस्तै, यी इन-मेमोरी स्ट्रिमहरूमा पनि सुन्ने अद्यावधिक र प्रगति
एउटै च्यानल साझा गर्छन्; `subscriptionId` र `progressToken` तिनलाई अलग राख्छन्।
Streamable HTTP मा, प्रगति `tools/call` POST को आफ्नै SSE
प्रतिक्रिया स्ट्रिममा प्रवाहित हुने थियो। `-32001` यो Python SDK को टाइमआउट कोड हो, विनिर्देशको त्रुटि होइन:
परिवर्तन सूचीले `-32000` लाई `-32019` कार्यान्वयनले निर्धारण गर्ने छोडेको छ।
`operation_key` तर्क ल्याबको इन्जिनियरिङ अभ्यास हो, प्रोटोकलको
विशेषता होइन; हेर्नुहोस् [विश्वसनीयता साइडकारहरू](../../08-BestPractices/reliability-sidecars/README.md).

## टुलपछाडि Kafka वा Pulsar जडान गर्नुहोस्

मानक MCP सर्भरलाई सार्वजनिक इन्टरफेसका रूपमा राख्नुहोस् र भित्र ब्रोकर
उपभोक्ता प्रयोग गर्नुहोस्। Kafka का लागि, टपिक/पार्टिसन प्राधिकरण,
उपभोक्ता-समूहको स्वामित्व, अफसेट कमिट, र दोहोरिएको सन्देशको व्यवस्थापन परिभाषित गर्नुहोस्। Pulsar का लागि,
सदस्यता प्रकार, स्वीकृतिहरू, नकारात्मक स्वीकृतिहरू, र
पुनःप्रेषण नीति परिभाषित गर्नुहोस्। अनुमति सूची छल्न मोडेलले दिएको टपिक वा सदस्यता
प्रयोग नगर्नुहोस्।

भित्री लामहरूको आकार सीमित राख्नुहोस् र असीमित मेमोरीको सट्टा ब्याकप्रेसर प्रयोग गर्नुहोस्।
समयसीमा र रद्द गर्ने कार्य अगाडि पठाउनुहोस्, र जीवनचक्र
सफा गर्ने क्रममा उपभोक्ताहरू बन्द गर्नुहोस्। प्राप्तिको स्वीकृति र सफल प्रशोधनलाई अलग राख्नुहोस्।
तपाईंको अनुप्रयोगको अपरिवर्तनीय सर्त पूरा भएपछि मात्र सुरक्षित चेकपोइन्ट अभिलेख गर्नुहोस्।
MCP वा ब्रोकरमध्ये कुनैले पनि साइड इफेक्ट एकपटक मात्र हुने सुनिश्चित गर्दैन।

IoT का लागि, घटना समय प्रयोग गर्नुहोस् र ढिलो आउने रिडिङहरू स्वीकार गर्नुहोस्। वित्तीय वा सञ्चालनसम्बन्धी
निर्णयका लागि, कम विलम्बतालाई शुद्धतासँग बराबर नमान्नुहोस्; पुरानो डेटासम्बन्धी र
क्रमबाहिर आएका डेटासम्बन्धी नीति परिभाषित गर्नुहोस्। विश्लेषणका लागि, पुनःप्रसारण/ब्याकफिल कार्यभारलाई
अन्तरक्रियात्मक अनुरोधहरूबाट अलग राख्नुहोस् र साझा कोटा सुरक्षित राख्नुहोस्।

## सीमाहरूको परीक्षण र प्रमाण

कृत्रिम अवलोकन उत्पादकलाई तपाईंको नियन्त्रणमा रहेको ब्रोकरले बदल्नुहोस्, तर
सीमित टुल इन्टरफेस कायम राख्नुहोस्। दोहोरिएका र क्रमबाहिरका घटना, उपभोक्ता
विफलता, म्याद सकिएको कर्सर, रद्द गर्ने कार्य, र भरिएको भित्री लामको परीक्षण गर्नुहोस्।
अनुरोध विलम्बताका साथै सुरुदेखि अन्त्यसम्मको घटना उमेर मापन गर्नुहोस्।

स्थानीय उदाहरणले MCP सीमाको परीक्षण गर्छ; यसले प्रत्यक्ष
Kafka/वा Pulsar जडान, टिकाउ पुनःप्रसारण, क्लाउड परिनियोजन, थ्रुपुट, वा पूर्ण
घटना-प्रशोधन प्लेटफर्म प्रमाणित गर्दैन। यी कुराहरूको परीक्षण जडान गरिएका ब्रोकरमार्फत गर्नुहोस्।

विफलताका ट्रेसहरूले इन-मेमोरी ट्रान्सपोर्ट र नक्कली घडी प्रयोग गर्छन्। तिनले
वास्तविक नेटवर्क विच्छेद, Streamable HTTP प्रतिक्रिया स्ट्रिम बीचमै
प्रगतिका क्रममा टुटेको, वा# C Tasks ल्याब देखाउँदैनन्।

## जाँच र पुनरावलोकन

एउटा टुल कलको प्रगति स्ट्रिम टिकाउ ब्रोकर सदस्यता हो?
होइन। यो त्यस अनुरोधसँग सम्बन्धित हुन्छ; टिकाउ पुनःप्रसारण र चेकपोइन्टहरू छुट्टै
अनुप्रयोग र ब्रोकरका विषय हुन्। स्थानीय उदाहरणले सीमित
कृत्रिम ब्याच प्रशोधन गर्छ, प्रत्यक्ष घटनाहरू होइन।

सर्भरले तपाईंको `tasks/cancel`लाई स्वीकृति दिएको छ। के काम रोकिएको छ?
जरूरी छैन। रद्द गर्ने कार्य सहकार्यमा आधारित हुन्छ, त्यसैले नतिजा
महत्त्वपूर्ण छ भने सोधिरहनुहोस्। र तपाईंको सुन्ने स्ट्रिम खस्यो भने, फेरि सुन्नुहोस् र पुनः पढ्नुहोस्: नयाँ
स्ट्रिमले तपाईंले छुटाएका कुराहरू पुनःप्रसारण गर्दैन।

## अब के गर्ने

**अघिल्लो:** [वेब खोज](../web-search-mcp/README.md) ·
**अर्को:** [वास्तविक-समय वेब खोज](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->