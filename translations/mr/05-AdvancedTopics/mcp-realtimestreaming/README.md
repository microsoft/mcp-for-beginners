# MCP द्वारे रिअल-टाइम डेटावर प्रक्रिया करा

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

चालवता येणारी उदाहरणे Python वापरतात **3.13.17** आणि `mcp` **2.3.0** यामधून
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**टप्पा ५ · प्रगत · अंदाजे ६०–१२० मिनिटे**, सेटअप, डाउनलोड आणि
क्लाउड तरतूद वगळून. पूर्ण करा [Module 09](../../09-CaseStudy/README.md)
आणि तयार करा [स्थानिक चाचणी वातावरण](../README.md#run-and-validate).
ब्रोकर ही अशी सेवा आहे जी अनुप्रयोगांमधील इव्हेंट स्वीकारते आणि वितरित करते.
Pulsar सदस्यता ग्राहक संदेश कसे सामायिक करतात आणि त्यांची पावती कशी देतात हे ठरवते.
सर्व्हर-सेंट इव्हेंट्स (SSE) ही सर्व्हरला HTTP द्वारे इव्हेंट पाठवण्याची पद्धत आहे.

## अध्ययनाची उद्दिष्टे

- ब्रोकर डेटा स्ट्रीमिंग आणि MCP प्रतिसाद स्ट्रीमिंग यांतील फरक ओळखा.
- विनंतीच्या मर्यादेत प्रगती नोंदवत, मर्यादित इव्हेंट बॅचवर प्रक्रिया करा.
- बॅकप्रेशर, रद्दीकरण, क्रम आणि रीप्ले धोरणे लागू करा.
- टास्क हँडल, सदस्यता आणि विनंतीची प्रगती यांपैकी निवडा, आणि
  प्रत्येकाच्या अपयशातून सावरून पुन्हा कार्यरत व्हा.
- Kafka/आंतरकार्यक्षम MCP एंडपॉइंटमागे Pulsar एकत्रीकरण तयार करा.

## उदाहरण चालवा

सुरुवात करा `stream_observations` मधून
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). हे १–१०
कृत्रिम निरीक्षणांवर प्रक्रिया करते, प्रत्येकानंतर प्रगती नोंदवते आणि अंतिम
संरचित परिणाम परत करते. कृत्रिम मूल्ये स्पष्ट चाचणी-नमुने आहेत; ब्रोकर अयशस्वी झाल्यास वापरला जाणारा
उत्पादन पर्याय नाहीत.

पासून `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

चाचणी अधिकृत SDK द्वारे कॉल करते, निरीक्षणांचा क्रम आणि तीन प्रगती अद्यतने पडताळते, तसेच अंतिम
तपासते `resultType: "complete"`.
क्लायंटच्या आउटपुटमध्ये तीन निरीक्षणे आणि
क्रमांकाची मूल्ये `0`, `1`आणि `2`असलेला परिणाम शोधा. Python आयात अयशस्वी झाल्यास,
यामधील वातावरण सक्रिय करा [मॉड्यूल सेटअप](../README.md#run-and-validate).
ही [रांग अडॅप्टर](../../../../05-AdvancedTopics/samples/queue_transport.py) मर्यादित
एक-संदेशाच्या रांगा आणि निर्धारक ट्रान्सपोर्ट साफसफाई दाखवतो.

## तीन वेगवेगळे प्रवाह

| प्रवाह | उद्देश | कालावधी |
| --- | --- | --- |
| ब्रोकर विषय | टिकाऊ इव्हेंट्स आणि चेकपॉइंट्स | MCP पासून स्वतंत्र |
| टूल प्रतिसाद/प्रगती | एका ऑपरेशनचे काम नोंदवा | ती विनंती |
| `subscriptions/listen` | निवडून चालू केलेल्या बदलांच्या सूचना | एक POST प्रवाह |

मनमानी टेलिमेट्री MCP संसाधन-बदल सूचना म्हणून पाठवू नका किंवा
सामान्य ब्रोकर सदस्यता म्हणून टूल विनंती कायमची उघडी ठेवू नका. मर्यादित
क्वेरी, स्नॅपशॉट किंवा अनुप्रयोगाला अनुरूप सर्व्हरने तयार केलेले कर्सर हँडल उघडे करा.
हँडलची मुदत संपणारी असावीत, ती रद्द करता येण्याजोगी असावीत आणि प्रत्येक वापरावेळी अधिकृतता तपासली पाहिजे.

MCP मध्ये सर्व कनेक्शनसाठीचे प्रारंभिकरण किंवा प्रोटोकॉल सत्र नसते. प्रतिसाद
प्रवाह खंडित झाल्यास त्यातील चालू विनंती हरवते; सध्याचे Streamable HTTP
SSE इव्हेंट ID द्वारे पुन्हा सुरू होत नाही किंवा `Last-Event-ID`वापरत नाही. अनुप्रयोगाचा कर्सर
जाणीवपूर्वक रीप्ले करण्यास मदत करू शकतो, पण तो ट्रान्सपोर्ट पुन्हा सुरू करण्याची क्षमता नाही.

## नंतर पुन्हा विचारा, बदलल्यावर मला कळवा किंवा त्याची प्रगती कशी आहे ते सांगा

जेव्हा क्लायंटला उत्तराची साधी प्रतीक्षा करता येत नाही, तेव्हा तो तीनपैकी एक
प्रश्न विचारत असतो. MCP 2026-07-28 प्रत्येक प्रश्नाचे उत्तर वेगळ्या यंत्रणेने देते आणि प्रत्येक
यंत्रणा वेगळ्या प्रकारे अयशस्वी होते. तुम्ही विचारत असलेल्या प्रश्नानुसार निवडा;
“स्ट्रीमिंग” या शब्दानुसार नाही:

| पद्धत | MCP यंत्रणा | वापरला जाणारा प्रवाह | कोण सुरू करतो | अपयश झाल्यास काय होते | क्लायंट पुढे काय करतो | प्रयोगशाळा |
| --- | --- | --- | --- | --- | --- | --- |
| **नंतर पुन्हा विचारा** | Tasks विस्तार, `io.modelcontextprotocol/tasks`. हा बीटा विस्तार आहे; तो ऐच्छिकपणे सुरू करावा लागतो, तो मुख्य प्रोटोकॉलचा भाग नाही. कॉलमधून टास्क हँडल मिळते; त्यानंतर तुम्ही वापरता `tasks/get`, `tasks/update`, आणि `tasks/cancel`. | कोणताही प्रवाह उघडा ठेवलेला नाही. प्रत्येक पोल ही स्वतंत्र प्रतिसाद असलेली छोटी विनंती असते. | क्लायंट विस्तार घोषित करतो. सर्व्हर प्रत्येक विनंतीनुसार हँडल परत करायचे की नाही हे ठरवतो. | दुसऱ्या कॉलरचे `tasks/get` मिळते `-32602`. एक `tasks/cancel` टास्क सुरू असतानाच त्याची पावती दिली जाते `working`. | टास्क ID टिकाऊ संचयनात ठेवा आणि टास्क अंतिम स्थितीपर्यंत पोहोचेपर्यंत `pollIntervalMs` या अंतराने पोल करा. | [Tasks प्रयोगशाळा](../mcp-tasks/README.md#run-the-lab) |
| **कॅटलॉग बदलल्यावर मला कळवा** | मुख्य `subscriptions/listen`, यांसारख्या फिल्टरसह `toolsListChanged` किंवा `resourceSubscriptions`, पावती आणि सदस्यता ID असलेल्या सूचना. | ऐकण्याच्या विनंतीचा स्वतःचा दीर्घकाळ उघडा राहणारा प्रतिसाद प्रवाह. | क्लायंट, त्याला हव्या असलेल्या सूचना प्रकारांची नावे देऊन. | प्रवाहाचा शेवट `subscriptions/listen` निकालाशिवाय होतो. तो बंद असताना झालेला बदल पुन्हा पाठवला जात नाही. | नव्या विनंती ID सह पुन्हा ऐका, नव्या पावतीची प्रतीक्षा करा आणि मग तुम्ही अवलंबून असलेली माहिती पुन्हा वाचा. | [सदस्यता प्रयोगशाळा](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **या विनंतीची प्रगती कशी आहे ते सांगा** | मुख्य `notifications/progress`, विनंतीने पाठवलेल्या `progressToken` शी जुळवलेले `_meta`. | त्या एकाच विनंतीचा प्रतिसाद प्रवाह. | क्लायंट, `progressToken`पाठवून. नोंद द्यायची की नाही हे सर्व्हर ठरवतो. | २ पैकी २ प्रगती नोंदवल्यानंतर प्रतिसाद हरवतो. प्रवाह पुन्हा सुरू होत नाही किंवा प्रतिसाद पुन्हा वितरित होत नाही. | परिणाम जाणून घेण्यासाठी पुन्हा वाचा किंवा नव्या विनंती ID सह नवी विनंती पाठवा. लेखन विनंतीसोबत ऑपरेशन की पाठवा. | [सदस्यता प्रयोगशाळा, कॉल प्रवाह](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

तुम्ही या यंत्रणा एकत्र वापरू शकता. सदस्यता प्रयोगशाळेत ऐकण्याचा प्रवाह उघडा ठेवला जातो
आणि प्रगती नोंदवणारे टूल कॉल केले जाते; क्लायंट हे दोन्ही वेगळे ओळखतो
यांच्या आधारे `subscriptionId` आणि `progressToken`.

### ट्रेस कॅप्चर करा आणि तपासा

खालील प्रत्येक अपयश ट्रेस प्रयोगशाळांच्या स्वतःच्या सर्व्हर कोडच्या प्रत्यक्ष रनमधून आला आहे,
हाताने लिहिलेल्या उदाहरणातून नाही. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) प्रत्येक परिस्थिती
वेगळ्या Python प्रक्रियेत चालवते, प्रत्येक संदेशाची नोंद करते आणि
एक अपयश घडवते. येथून `05-AdvancedTopics/mcp-realtimestreaming/traces`, चालवा:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` दोन्ही प्रयोगशाळा पुन्हा चालवते आणि नव्या कॅप्चरची जतन केलेल्या
चाचणी-नमुन्यांशी तुलना करते. हे छापते `Checked 3 fixtures: a fresh capture of each lab matches.`
स्क्रिप्ट `--check` शिवाय चालवा, म्हणजे प्रयोगशाळा बदलल्यानंतर चाचणी-नमुने पुन्हा लिहिले जातील.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) फक्त जतन केलेले चाचणी-नमुने वाचते, त्यामुळे त्याला
नेटवर्कची गरज नाही. ते शेवटी `Ran 19 tests` आणि `OK`दाखवते; प्रत्येक चाचणीचे नाव ती तपासत असलेल्या दाव्यानुसार दिलेले असते, जसे की
प्रत्येक उतारा प्रति संदेश एका ओळीत संक्षिप्त केला आहे:
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

प्रत्येक उतारा प्रति संदेश एका ओळीत संक्षिप्त केला आहे:

- `->` क्लायंटकडून सर्व्हरकडे, `<-` सर्व्हरकडून क्लायंटकडे, आणि `XX` सर्व्हरकडून आलेला
  चाचणी रिलेने टाकून दिलेला संदेश.
- `#` ओळी क्लायंट अॅपने काय पाहिले किंवा प्रयोगशाळेने केलेली एखादी पायरी दाखवतात.
- उताऱ्यांमधून `jsonrpc`प्रति-विनंती `_meta` (प्रोटोकॉल आवृत्ती,
  क्लायंट माहिती आणि क्षमता)कॅशे सूचना, TTL, टास्क टाइमस्टॅम्प,
  `isError: false`सामग्री `type`आणि संसाधनाचे `uri` आणि `mimeType` यांचा
  वाचन परिणामांमध्ये समावेश नाही. तसेच `server/discover` आणि `tools/list`
  विनिमयही वगळले आहेत. त्यात `progressToken` आणि सदस्यता ID ठेवले आहेत. चाचणी-नमुन्यांमध्ये
  प्रत्येक संदेश असतो आणि `test_readme_excerpts_come_from_the_fixtures`
  प्रत्येक उतारा ओळ त्यांच्याशी तपासते.

### अपयश ट्रेस: नंतर पुन्हा विचारा

स्रोत: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
यामधून कॅप्चर केले [Python Tasks प्रयोगशाळेतून](../mcp-tasks/solution/python/README.md)
मेमरीमधील Streamable HTTP वर. प्रत्येक `->` आणि `<-` जोडीमध्ये एक POST आणि त्याचा
HTTP प्रतिसाद असतो. Alice आणि Bob हे स्वतंत्र क्लायंट असून प्रत्येकाचे स्वतःचे bearer
टोकन आहेत, त्यामुळे प्रत्येकाची विनंती ID 1 पासून सुरू होते आणि `server/discover`. `<taskId>`
यादृच्छिक टास्क ID ची जागा घेते; चाचणी-नमुन्यात कधीही `Authorization`
हेडर नोंदवला जात नाही.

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

**यातून काय दिसते:** टास्क हँडल ही प्रमाणीकरणाची माहिती नाही आणि रद्दीकरणाची
पावती म्हणजे काम संपले असे नाही. Bob ला नकार दिला जातो आणि Alice चे टास्क
राहते `working` जोपर्यंत नंतरच्या पोलमध्ये `cancelled`.

स्थिती दिसत नाही `tasks/get` उत्तरात, `resultType: "complete"` उत्तराचे वर्णन करते,
आणि `status` टास्कचे वर्णन करते. हे नियम
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [टास्क रद्दीकरण](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “यशस्वी झाल्यास, सर्व्हरने **करणे आवश्यक आहे** रिकाम्या
  निकालासह विनंतीची पावती द्यावी.” टास्कची दिसणारी स्थिती "**शकते** तशीच राहू शकते `working` (किंवा इतर
  अंतिम नसलेली स्थिती) पावतीनंतरही.” “रद्दीकरण हे
  **सहकार्यात्मक आहे**: विनंती हेतू दर्शवते आणि सर्व्हर ते
  केव्हा आणि कसे मान्य करायचे हे ठरवतो.”
- [सुरक्षाविषयक विचार](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “सर्व्हरने **करणे आवश्यक आहे** प्रत्येक टास्क-संबंधित विनंतीवर प्रमाणीकरण आणि अधिकृतता तपासणी करणे
  आवश्यक आहे, जेणेकरून क्लायंटला त्या
  टास्कमध्ये प्रवेश करण्याची परवानगी आहे याची खात्री होईल.”
- [टास्क पोलिंग](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “क्लायंटने **करणे उचित आहे** टास्क ID टिकाऊ संचयनात जतन करणे, जेणेकरून पोलिंग
  क्रॅश किंवा रीस्टार्टनंतर पुन्हा सुरू करता येईल.”

“अवैध किंवा अस्तित्वात नसलेल्या `taskId`साठी, specification मधील
[प्रोटोकॉल त्रुटी](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
असे सांगतात: “सर्व्हरने **करणे आवश्यक आहे** ही त्रुटी `tasks/get`साठी परत करणे,” म्हणजे `-32602`.
specification दुसऱ्या कॉलरच्या टास्कसाठी त्रुटी परिभाषित करत नाही. तीच
`-32602` परत करणे ही प्रयोगशाळेची
[पद्धत आहे](../mcp-tasks/README.md#practice-in-this-lab), त्यामुळे कॉलरला दुसऱ्या कोणाचे टास्क अस्तित्वात आहे की नाही हे
कळू शकत नाही. क्लायंटने
वापरल्यावर पोलिंग थांबवण्याचीही specification परवानगी देते. परिणाम महत्त्वाचा असल्यास, `tasks/cancel`पोलिंग सुरू ठेवा: काम अजूनही
पूर्ण होऊ शकते `completed`.

### अपयश ट्रेस: कॅटलॉग बदलल्यावर मला कळवा

स्रोत:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
यामधून कॅप्चर केले [subscriptions प्रयोगशाळेतून](../../03-GettingStarted/19-subscriptions/README.md)
अधिकृत SDK च्या मेमरीतील प्रवाहांवर; त्यांत
stdio प्रमाणेच संदेश असतात. `A`, `writer`, आणि `B` हे एकाच सर्व्हरशी आणि
एका बोर्डशी जोडलेली तीन क्लायंट कनेक्शन्स आहेत. विनंती ID SDK च्याच आहेत; काहीही लपवलेले नाही.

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

**यातून काय दिसते:** नव्या ऐकण्याच्या प्रवाहाला नवी ID आणि नवी
पावती मिळते, पण चुकलेला बदल मिळत नाही. क्लायंटला
`Missed during disconnect` फक्त बोर्ड पुन्हा वाचल्यावरच कळते; बोर्डाची आवृत्ती
० वरून १ झाली होती.

हे नियम
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
पृष्ठावरून आले आहेत:

- [पावती](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “सर्व्हरने **करणे आवश्यक आहे** पाठवणे `notifications/subscriptions/acknowledged` हे सदस्यतेची ID असलेला
  पहिला संदेश म्हणून `_meta` मध्ये
  `io.modelcontextprotocol/subscriptionId`".
- [सौम्यपणे बंद होणे](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  निकालाचा प्रतिसाद न देता बंद होणारा ट्रान्सपोर्ट “
  अनपेक्षितपणे डिस्कनेक्ट झाल्याचे दर्शवतो; क्लायंट **शकतो** पुन्हा कनेक्ट होण्याचे कारण
  मानू शकतो.” stdio वर, “क्लायंटने **करणे आवश्यक आहे** पुन्हा पाठवणे `subscriptions/listen` यासाठी, जेणेकरून
  सदस्यता पुन्हा स्थापित होईल — सर्व्हर पुनर्कनेक्शननंतर सदस्यतेची स्थिती जतन करत नाही.”
  ”

नव्या प्रवाहावर चुकलेला बदल पुन्हा वितरित होत नाही; त्यामुळे
नव्या पावतीनंतर पुन्हा वाचल्याने क्लायंटला अद्ययावत माहिती मिळते. प्रयोगशाळा एका
संसाधनाचे अद्यतने ऐकते. `toolsListChanged`, `promptsListChanged`, आणि
`resourcesListChanged` फिल्टर त्याच ऐकण्याच्या प्रवाहाचा, पावतीचा आणि
पुनर्प्राप्तीचा वापर करतात; मात्र या ट्रेसमध्ये त्यांची चाचणी होत नाही.

### अपयश ट्रेस: या विनंतीची प्रगती कशी आहे ते सांगा

स्रोत: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
subscriptions प्रयोगशाळेच्या `import_tasks` आणि `add_task` टूल्समधून
त्याच मेमरीतील प्रवाहांवर कॅप्चर केले. कनेक्शन `C` वर ऐकण्याचा प्रवाह आधीपासून
`listen-1` उघडा आहे. रिले दोन प्रतिसाद टाकून देते: `import_tasks` नंतरचा निकाल,
दोन्ही प्रगती सूचनांनंतरचा, आणि की दिलेल्या `add_task`चा प्रतिसाद. SDK चा
एक-सेकंदाचा टाइमआउट नंतर अहवाल देतो `-32001`.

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

**यातून काय दिसते:** प्रगती २ पैकी २ पर्यंत पोहोचली, पण प्रतिसाद आला नाही, त्यामुळे
प्रगतीमुळे क्लायंटला काम सुरू असल्याचे कळले, ते कसे संपले हे नाही. क्लायंट
वाचून इम्पोर्टचा निकाल जाणून घेतो आणि तोच लेखन पुन्हा नवीन विनंती म्हणून पाठवतो
(ID 3 नव्हे, ID 4) त्याच ऑपरेशन कीसह; सर्व्हर ते
दोनदा लागू करत नाही.

हे नियम विनिर्देशातून आले आहेत:

- [बदलनोंद, मोठा बदल 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "विनंतीच्या व्याप्तीतील सूचना, जसे की `notifications/progress` आणि
  `notifications/message` या विनंतीच्या प्रतिसाद प्रवाहातून पाठवल्या जात राहतात
  ज्या विनंतीशी त्या संबंधित आहेत, त्या प्रवाहातून; `subscriptions/listen` प्रवाहातून नाहीत."
- [बदलनोंद, मोठा बदल 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "प्रतिसाद प्रवाह खंडित झाल्यास सुरू असलेली विनंती गमावली जाते; क्लायंटनी **करणे**
  ती नवीन विनंती म्हणून, नवीन विनंती ID सह, पुन्हा पाठवलीच पाहिजे."
- [प्रगती](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "प्रगती सूचना **करणे** पूर्ण झाल्यानंतर थांबल्या पाहिजेत."
- [रद्द करणे](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio वर, "क्लायंटने **करणे** एक सूचना `notifications/cancelled`
  विनंती ID चा संदर्भ देणारी पाठवली पाहिजे." Streamable HTTP वर, "
  SSE प्रतिसाद प्रवाह बंद करणे हाच रद्द करण्याचा संकेत आहे."

या इन-मेमरी प्रवाहांमध्ये, stdio प्रमाणेच, लिसन अपडेट आणि प्रगती
एकच चॅनेल वापरतात; `subscriptionId` आणि `progressToken` त्यांना वेगळे ठेवतात. Streamable HTTP वर,
प्रगती `tools/call` POST च्या स्वतःच्या SSE
प्रतिसाद प्रवाहातून गेली असती. `-32001` हा Python SDK मधील टाइमआउट कोड आहे, विनिर्देशातील त्रुटी नाही:
बदलनोंदीत `-32000` हे `-32019` अंमलबजावणीवर अवलंबून ठेवले आहे. हा
`operation_key` युक्तिवाद प्रयोगशाळेतील अभियांत्रिकी पद्धतीचा भाग आहे, प्रोटोकॉलचे
वैशिष्ट्य नाही; पाहा [विश्वसनीयता साइडकार्स](../../08-BestPractices/reliability-sidecars/README.md).

## टूलमागे Kafka किंवा Pulsar जोडा

मानक MCP सर्व्हर सार्वजनिक इंटरफेस म्हणून ठेवा आणि अंतर्गतपणे ब्रोकर
कन्झ्युमर वापरा. Kafka साठी, टॉपिक/पार्टिशन अधिकृतता,
कन्झ्युमर-ग्रुप मालकी, ऑफसेट कमिट आणि डुप्लिकेट हाताळणी निश्चित करा. Pulsar साठी,
सबस्क्रिप्शनचा प्रकार, पावत्या, नकारात्मक पावत्या आणि
पुन्हा वितरणाचे धोरण निश्चित करा. अनुमत यादीतून बाहेर पडण्यासाठी मॉडेलने दिलेला टॉपिक किंवा सबस्क्रिप्शन
वापरू नका.

अंतर्गत रांगा मर्यादित ठेवा आणि अमर्यादित मेमरीऐवजी बॅकप्रेशर वापरा.
डेडलाइन आणि रद्दीकरण पुढे पाठवा, तसेच लाइफसायकल
क्लीनअपमध्ये कन्झ्युमर्स बंद करा. प्राप्तीची पोच आणि यशस्वी प्रक्रिया यांत फरक ठेवा.
तुमच्या अॅप्लिकेशनमधील अट पूर्ण झाल्यानंतरच सुरक्षित चेकपॉइंट नोंदवा.
MCP किंवा ब्रोकर यांपैकी कोणतीही गोष्ट साइड इफेक्ट आपोआप अगदी एकदाच घडेल याची खात्री देत नाही.

IoT साठी, इव्हेंटची वेळ वापरा आणि उशिरा येणारी रीडिंग्स स्वीकारा. आर्थिक किंवा कार्यात्मक
निर्णयांसाठी, कमी विलंब म्हणजे अचूकता असे समजू नका; जुना डेटा आणि
क्रमाबाहेर आलेल्या डेटासाठी धोरणे ठरवा. विश्लेषणासाठी, रीप्ले/आणि बॅकफिल वर्कलोड वेगळे ठेवा
आणि सामायिक कोट्यांचे संरक्षण करा.

## मर्यादांची चाचणी आणि पुरावे

सिंथेटिक निरीक्षण उत्पादकाच्या जागी तुमच्या नियंत्रणातील ब्रोकर वापरा आणि
मर्यादित टूल इंटरफेस कायम ठेवा. डुप्लिकेट आणि क्रमाबाहेर आलेले इव्हेंट, कन्झ्युमर
अपयश, कालबाह्य कर्सर, रद्दीकरण आणि पूर्ण भरलेली अंतर्गत रांग यांची चाचणी घ्या. मोजा
विनंतीचा विलंबच नव्हे, तर सुरुवातीपासून शेवटपर्यंत इव्हेंटचे वयही.

स्थानिक उदाहरण MCP सीमारेषेची चाचणी घेते; ते प्रत्यक्ष
Kafka/Pulsar कनेक्टिव्हिटी, टिकाऊ रीप्ले, क्लाउड डिप्लॉयमेंट, थ्रूपुट किंवा
संपूर्ण इव्हेंट-प्रोसेसिंग प्लॅटफॉर्म सिद्ध करत नाही. तरतूद केलेल्या ब्रोकर्ससह त्यांची चाचणी घ्या.

अपयशाच्या ट्रेसेसमध्ये इन-मेमरी ट्रान्सपोर्ट आणि बनावट घड्याळ वापरले आहे. त्या
खरे नेटवर्क खंडित होणे, Streamable HTTP प्रतिसाद प्रवाह
प्रगती सुरू असताना मध्येच तुटणे किंवा C# टास्क लॅब दाखवत नाहीत.

## तपासा आणि उजळणी करा

एका टूल कॉलमधील प्रगती प्रवाह ही टिकाऊ ब्रोकर सबस्क्रिप्शन असते का?
नाही. तो त्या विनंतीशी संबंधित असतो; टिकाऊ रीप्ले आणि चेकपॉइंट्स या स्वतंत्र
अॅप्लिकेशन आणि ब्रोकरशी संबंधित बाबी आहेत. स्थानिक उदाहरण मर्यादित
सिंथेटिक बॅचवर प्रक्रिया करते; थेट इव्हेंट्सवर नाही.

सर्व्हरने तुमच्या `tasks/cancel`ची पोच दिली आहे. काम थांबले आहे का?
असे आवश्यक नाही. रद्दीकरण सहकार्याने होते, त्यामुळे निकाल
महत्त्वाचा असल्यास तपासत राहा. आणि तुमचा लिसन प्रवाह खंडित झाल्यास, पुन्हा लिसन करा आणि पुन्हा वाचा: नवीन
प्रवाहात तुम्ही चुकवलेले काहीही पुन्हा पाठवले जाणार नाही.

## पुढे काय

**मागील:** [वेब शोध](../web-search-mcp/README.md) ·
**पुढील:** [रिअल-टाइम वेब शोध](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->