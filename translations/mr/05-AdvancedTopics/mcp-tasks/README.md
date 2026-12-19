# Tasks extension: वचनाऐवजी टास्क परत करा

हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

काही टूल कॉल्सना क्लायंटने वाट पाहावी त्यापेक्षा जास्त वेळ लागतो. Tasks
एक्स्टेंशनसह, सर्व्हर `tools/call` ऐवजी टास्क हँडलसह उत्तर देऊ शकतो
निकाल. तुमचा क्लायंट ते हँडल जतन करतो, डिस्कनेक्ट होतो आणि नंतर पुन्हा विचारतो.
रीस्टार्ट झाल्यानंतरही तो पुन्हा विचारू शकतो.

टास्कची कल्पना कोट-क्लोक तिकिटासारखी करा. तुम्ही कोट देता आणि
काउंटरजवळ थांबण्याऐवजी तिकीट घेता. तुम्ही निघून जाऊ शकता, फक्त
तिकीट घेऊन परत येऊ शकता आणि तुमचा कोट तयार आहे का ते विचारू शकता. मात्र तिकिटावरून
कोट तुमचाच आहे हे सिद्ध होत नाही, त्यामुळे कर्मचारी तरीही तुमची ओळख तपासतो.

> [!IMPORTANT]
> Tasks हे अधिकृत MCP **एक्स्टेंशन**, आहे; ते कोर प्रोटोकॉलचा भाग नाही. येथील
> [एक्स्टेंशन्सचा आढावा](https://modelcontextprotocol.io/extensions/overview)
> त्याला **बीटा**, कोरमध्ये समाविष्ट होण्याच्या मार्गावर (असे नमूद करतो; 2026-12-04 रोजी तपासलेले. त्या पृष्ठावर
> टप्प्याची तारीख दिलेली)नाही. क्लायंट आणि सर्व्हर ते वापरण्यापूर्वी त्यांच्यात वाटाघाटी होतात.
> Python SDK 2.3.0 मध्ये Tasks ची अंगभूत अंमलबजावणी नाही.
> त्यात फक्त जुन्या 2025-11-25 प्रयोगात्मक टास्क प्रकारांचा समावेश आहे. या लॅबमध्ये
> SDK च्या एक्स्टेंशन हुक्सचा वापर करून एक्स्टेंशनचा वायर करार स्वतः
> अंमलात आणला आहे: `Extension` आणि `MethodBinding` सर्व्हरवर, तसेच `ClientExtension`
> आणि `ResultClaim` क्लायंटवर.

## अध्ययनाची उद्दिष्टे

- प्रत्येक विनंतीसाठी `io.modelcontextprotocol/tasks` पर्याय स्वीकारा, आणि दाखवा की
  ज्या क्लायंटने पर्याय स्वीकारला नाही त्याच्यासाठी सर्व्हर Tasks कधीही वापरत नाही.
- एका टूलमधून मिळणारे दोन्ही निकाल स्वरूप हाताळा: तात्काळ `CallToolResult` निकाल
  आणि `CreateTaskResult` असलेला निकाल `resultType: "task"`.
- टास्क हँडल जतन करा, क्लायंट आणि सर्व्हर रीस्टार्ट करा, आणि त्याच
  हँडलला पूर्णत्वापर्यंत पोल करा `tasks/get`.
- सर्व्हरने सुचवलेल्या `pollIntervalMs`अंतराचा आदर करा, आणि सर्व्हरने अंतर सुचवले नसल्यास जिटरसह बॅकऑफ
  वापरा.
- टास्क सुरू असताना आलेल्या इनपुट विनंतीला `tasks/update`.
- टर्मिनल निकाल आणि त्रुटी वाचा, आणि `tasks/cancel` विनंती
  म्हणून घ्या, हमी म्हणून नव्हे.
- वेगळ्या कॉलरला टास्क हँडल देण्यास नकार द्या.
- फक्त Tasks साठीच नव्हे, तर कोणत्याही एक्स्टेंशनसाठी SEP-2133 मधील
  सर्वसाधारण एक्स्टेंशन वाटाघाटीचे नियम लागू करा.

## पूर्वतयारी

पूर्ण करा [स्टेटलेस विनंत्या](../../03-GettingStarted/17-stateless-core/README.md),
[अनेक फेऱ्यांच्या विनंत्या](../../03-GettingStarted/18-multi-round-trip/README.md),
आणि [प्रगत प्रोटोकॉल वैशिष्ट्ये](../mcp-protocol-features/README.md).
अनेक फेऱ्यांच्या विनंत्यांचा धडा `inputRequests` आणि `inputResponses`यांचे स्पष्टीकरण देतो;
Tasks त्यांचा पुन्हा वापर करते.

| भाषा | रनटाइम | निश्चित SDK | सूचना |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python सोल्यूशन](solution/python/README.md) |

क्लाउड संसाधने किंवा मॉडेल क्रेडेन्शियल्सची आवश्यकता नाही. डेमोमध्ये
stdio ट्रान्सपोर्ट वापरला आहे. चाचण्या देखील सर्व्हरला Streamable HTTP वर,
मेमरीमध्ये, दोन डेमो कॉलर्ससह चालवतात. सुमारे 60 ते 75 मिनिटे राखून ठेवा.

## टास्क कधी वापरायचा ते जाणून घ्या

MCP मधील अनेक वैशिष्ट्ये “याला वेळ लागतो” अशा परिस्थितींशी संबंधित आहेत. ती वेगवेगळ्या
प्रश्नांची उत्तरे देतात.

| यंत्रणा | ती कोणत्या प्रश्नाचे उत्तर देते | ती किती काळ टिकते |
| --- | --- | --- |
| प्रगती सूचना | “ही विनंती कशी चालली आहे?” | फक्त विनंतीचा प्रतिसाद प्रवाह उघडा असतानाच. पहा [प्रगत प्रोटोकॉल वैशिष्ट्ये](../mcp-protocol-features/README.md#progress-and-cancellation). |
| सदस्यता | “कॅटलॉग बदलल्यावर मला कळवा.” | फक्त `subscriptions/listen` प्रवाह उघडा असतानाच. पहा [सदस्यता](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “मी नंतर पुन्हा विचारेन.” | सर्व्हर टास्कची स्थिती ठेवतो, त्यामुळे TTL संपेपर्यंत डिस्कनेक्टनंतरही ती टिकून राहते. |
| आयडेम्पोटन्सी की किंवा ऑपरेशन की | “तुम्ही हे आधीच केले आहे का?” | तुमचा अनुप्रयोग ती साठवतो तोपर्यंत. हा अनुप्रयोगाच्या रचनेचा निर्णय आहे, MCP चे वैशिष्ट्य नाही. |

आयडेम्पोटन्सी कीमुळे पुन्हा केलेला कॉल साइड इफेक्टची पुनरावृत्ती करत नाही. टूलने परत केलेला
जॉब ID मजकूर स्वरूपात असेल तर तो सामान्य निकालातील फक्त मजकूर असतो. दोन्ही
प्रकरणांत, सर्वसाधारण MCP क्लायंट निकालासाठी पोल करू शकत नाही आणि सर्व्हर
परत करत नाही `resultType: "task"`. Tasks मध्ये प्रोटोकॉल स्वतःच
हँडल, पोलिंग पद्धत, इनपुटची देवाणघेवाण आणि अंतिम स्थिती परिभाषित करतो, त्यामुळे
एक्स्टेंशनला समर्थन देणारा कोणताही क्लायंट टास्कचा मागोवा घेऊ शकतो.

## एक्स्टेंशनसाठी वाटाघाटी करा

तुम्ही कोणतेही एक्स्टेंशन वापरत असलात तरी त्यासाठीचे नियम सारखेच असतात. येथील
[आवृत्तीकरण पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
असे सांगते:

- एक्स्टेंशन ओळखचिन्हांनी **आवश्यकच** या `_meta` की नामकरण नियमांचे पालन करावे आणि त्यांना
  अनिवार्य उपसर्ग असावा. फक्त `tasks` यासारखे ओळखचिन्ह वैध नाही.
- एका पक्षाला एक्स्टेंशनचे समर्थन असेल आणि दुसऱ्याला नसेल, तर समर्थन करणाऱ्या
  पक्षाने **आवश्यकच** कोर प्रोटोकॉलच्या वर्तनाकडे परत जावे किंवा
  योग्य त्रुटीसह विनंती नाकारावी.
- एक्स्टेंशन्सनी **शक्यतो** अपेक्षित पर्यायी वर्तनाचे दस्तऐवजीकरण करावे.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) पुढे असे सांगते की
विक्रेत्याचा उपसर्ग **शक्यतो** उलट्या डोमेन नावाच्या स्वरूपात असावा, उदाहरणार्थ
`io.modelcontextprotocol` किंवा `com.example`. अधिकृत एक्स्टेंशन्समध्ये
`io.modelcontextprotocol` उपसर्ग वापरला जातो.

2026-07-28 मध्ये हँडशेक नसल्यामुळे, प्रत्येक विनंतीवर वाटाघाटी होतात.
क्लायंट विनंतीच्या `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

मध्ये एक्स्टेंशन घोषित करतो. सर्व्हर तेच ओळखचिन्ह `capabilities.extensions` अंतर्गत
त्याच्या `server/discover` निकालात जाहीर करतो. मूल्याचा अर्थ `{}` “समर्थित, कोणतीही सेटिंग नाही” असा होतो.

ही लॅब पर्यायी वर्तनाचे दस्तऐवजीकरण असे करते:

| क्लायंट Tasks घोषित करत नाही आणि कॉल करतो... | सर्व्हर... | कारण |
| --- | --- | --- |
| `generate_report` | अहवाल समकालिकपणे चालवतो आणि सामान्य पूर्ण निकाल परत करतो. | कोर वर्तनाकडे परतणे शक्य आहे, त्यामुळे सर्व्हर सुयोग्यरीत्या पर्यायी वर्तन करतो. |
| `generate_report` सह `require_approval: true` | त्रुटी परत करतो `-32021` सह `data.requiredCapabilities.extensions`. | काम सुरू असताना मंजुरी आवश्यक असल्यास टास्क लागतो, त्यामुळे सर्व्हरने विनंती नाकारली पाहिजे. |
| `tasks/get`, `tasks/update`, किंवा `tasks/cancel` | त्रुटी परत करतो `-32021`. | ज्या क्लायंटने एक्स्टेंशन घोषित केलेले नाही त्यांच्यासाठी Tasks विनिर्देशानुसार हे आवश्यक आहे. |

SDK उपसर्गाचा नियमही लागू करतो. एखादा `Extension` सबक्लास परिभाषित करताना
उपसर्ग नसलेले ओळखचिन्ह दिल्यास `TypeError` Python ने
वर्ग वाचताच त्रुटी येते.

## टास्क कसे कार्य करते

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

टास्क नेहमी पाचपैकी एका स्थितीत असतो.

| स्थिती | अंतिम | कशाचा `tasks/get` समावेश आहे |
| --- | --- | --- |
| `working` | नाही | `pollIntervalMs` सर्व्हरने अंतर सुचवले असल्यास |
| `input_required` | नाही | `inputRequests`, सर्व प्रलंबित विनंत्या ठेवून |
| `completed` | होय | `result`, मूळ विनंतीचा निकाल, जरी त्यात `isError: true` |
| `failed` | होय | `error`, टास्क संपवणारी JSON-RPC त्रुटी |
| `cancelled` | होय | अतिरिक्त काहीही नाही |

## लॅब चालवा

सेट अप करा [Python सोल्यूशन](solution/python/README.md), नंतर हे येथून चालवा
`solution/python`:

```powershell
python -W error client.py
```

क्लायंट stdio द्वारे तीन स्वतंत्र सर्व्हर प्रक्रिया सुरू करतो. तिन्ही
तीच SQLite फाइल वापरतात. तुम्हाला साधारणपणे असा आउटपुट दिसेल:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| आउटपुट | ते काय दाखवते |
| --- | --- |
| `protocolVersion` | क्लायंट आणि सर्व्हरने 2026-07-28 वापरले. |
| `withoutExtension` | पर्याय स्वीकारल्याशिवाय त्याच टूलने सामान्य निकाल दिला. कोणताही टास्क तयार झाला नाही. |
| `approvalWithoutExtension` | टास्कशिवाय पूर्ण होऊ न शकणारा कॉल नाकारला गेला; त्यात `-32021`. |
| `handle` | पर्याय स्वीकारल्यानंतर सर्व्हरने टास्क हँडल परत केले. क्लायंटने ते जतन केले आणि डिस्कनेक्ट झाला. |
| `input requested` | नवीन सर्व्हर प्रक्रियेशी संवाद साधणाऱ्या नवीन क्लायंटने जतन केलेल्या हँडलसाठी पोल केले आणि टास्कला मंजुरीची आवश्यकता असल्याचे शोधले. |
| `resumed` | मंजुरीनंतर टास्क त्याच अहवाल मजकुरासह पूर्ण झाला. |

### वायर ट्रेस वाचा

Streamable HTTP वरील रन येथे जतन केला आहे
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
त्यात आठ देवाणघेवाणी दिसतात: `server/discover`, `tools/call` परत करणारा
टास्क, चार `tasks/get` पोल, एक `tasks/update`आणि अंतिम `tasks/get`.
प्रत्येक विनंतीत `io.modelcontextprotocol/protocolVersion: 2026-07-28`
अंतर्गत `_meta`असते. टास्क ID बदलून `<taskId>`केले आहेत. इनपुटची
वाट पाहणारा टास्क सापडलेला पोल येथे आहे:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

या उताऱ्यात काही फील्ड्स वगळली आहेत, जसे की `createdAt`, `ttlMs`,
इलिसिटेशनचे `requestedSchema`आणि सर्व्हरचे `_meta`. लक्षात घ्या की
`tasks/get` निकालात `resultType: "complete"`वापरले आहे. फक्त `CreateTaskResult`
मधील `tools/call` वापरतो `"task"`.

कमिट केलेला ट्रेस तपासण्यासाठी चालवा `python -W error wire_trace.py --check`
मधून `solution/python`.

## नियम जाणून घ्या

हे नियम येथून घेतले आहेत
[Tasks विनिर्देश](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
तक्त्यात अन्यथा नमूद केले नसल्यास. कीवर्ड विनिर्देशाशी तंतोतंत जुळतात.

| नियम | कीवर्ड | लॅबमध्ये ते कुठे दिसते | स्रोत |
| --- | --- | --- | --- |
| सर्व्हर परत करतो `CreateTaskResult` ज्या क्लायंटने त्या विनंतीत एक्स्टेंशन समाविष्ट केले नाही त्याला | **करणे आवश्यक नाही** | `intercept_tool_call` आधी विनंतीमध्ये घोषित केलेली एक्स्टेंशन्स तपासतो. | [क्षमता वाटाघाटी][spec-negotiation] |
| सर्व्हर परत करतो `CreateTaskResult` स्वतःच्या निर्णयानुसार, प्रत्येक विनंतीसाठी | **परत करू शकतो** | `word_count` नेहमी त्वरित उत्तर देतो. `generate_report` टास्क परत करतो. | [क्षमता वाटाघाटी][spec-negotiation] |
| घोषणा करणारा क्लायंट यापैकी कोणतेही हाताळण्यास तयार असतो `CallToolResult` किंवा `CreateTaskResult` | **करणे आवश्यक आहे** | `TasksClientExtension` असा दावा करतो `resultType: "task"`. | [क्षमता वाटाघाटी][spec-negotiation] |
| टास्कशिवाय घोषणा न केलेल्या क्लायंटची सेवा देऊ न शकणारा सर्व्हर परत करतो `-32021` आणि एक्स्टेंशनचे नाव देतो | **करणे आवश्यक आहे** | `require_approval` पर्याय न स्वीकारता | [क्षमता वाटाघाटी][spec-negotiation] |
| `resultType` हे असते `"task"` वर `CreateTaskResult` आणि इतर कोणत्याही निकालावर कधीही नसते | **असणे आवश्यक आहे**, **असता कामा नये** | हँडलमध्ये `"task"`. `tasks/*` निकालांमध्ये `"complete"`. | [बहुरूपी निकाल][spec-polymorphic] |
| सर्व्हर परत करतो `CreateTaskResult` टास्क टिकाऊपणे तयार झाल्यानंतरच | **करणे आवश्यक नाही** | हँडल परत करण्यापूर्वी SQLite इन्सर्ट कमिट होते. | [टास्क निर्मिती][spec-creation] |
| क्लायंट आदर करतात `pollIntervalMs`, जे टास्कदरम्यान बदलू शकते | **करणे श्रेयस्कर आहे**, **करू शकतात** | `TaskClient.wait` नवीनतम अंतर वापरते: काम चालू असताना 250 ms, इनपुटची वाट पाहताना 1000 ms. | [टास्क पोलिंग][spec-polling] |
| रीस्टार्टनंतर पोलिंग पुन्हा सुरू करता यावे म्हणून क्लायंट टास्क ID जतन करतात | **करणे श्रेयस्कर आहे** | `save_handle` आणि `load_handle` | [टास्क पोलिंग][spec-polling] |
| साठी `input_required`, `inputRequests` सर्व प्रलंबित विनंत्या असतात | **असणे आवश्यक आहे** | `tasks/get` परत करतो `approval-1` त्याचे उत्तर मिळेपर्यंत. | [टास्क पोलिंग][spec-polling] |
| क्लायंट प्रत्येक `inputRequests` नोंदीला त्याच्याशी समतुल्य स्वतंत्र विनंतीप्रमाणे हाताळतात | **करणे आवश्यक आहे** | डीफॉल्ट उत्तर धोरण, `decline_all`, ज्या गोष्टींचे एखाद्या व्यक्तीने पुनरावलोकन केलेले नाही त्यांना नकार देते. | [टास्क अपडेट विनंत्या][spec-update] |
| प्रत्येक `inputRequests` की टास्कच्या संपूर्ण कालावधीत अद्वितीय असते | **असणे आवश्यक आहे** | `approval-1` एकदाच जारी केली जाते. क्लायंट प्रत्येक कीला एकदाच उत्तर देतो. | [टास्क अपडेट विनंत्या][spec-update] |
| सर्व्हर पावती देतो `tasks/update` रिकाम्या निकालासह, आणि प्रलंबित नसलेल्या कींकडे दुर्लक्ष करतो | **अवश्य**, **करणे उचित** | अज्ञात आणि पुन्हा आलेल्या कींकना पावती दिली जाते, पण त्यांचा काही परिणाम होत नाही. | [टास्क अद्ययावत करण्याच्या विनंत्या][spec-update] |
| रद्द करण्यासाठी वापरले जाते `tasks/cancel`कधीही नाही `notifications/cancelled` | **अवश्य करू नये** | `TaskClient.cancel` | [टास्क रद्द करणे][spec-cancel] |
| रद्द करण्याची पावती दिल्यानंतर, स्थिती अशीच राहू शकते `working` आणि तिचा शेवट यापेक्षा वेगळ्या स्थितीत होऊ शकतो `cancelled` | **करू शकते** | चालू असलेला टास्क पुढील टप्प्यावर थांबतो. पूर्ण झालेला टास्क तसाच राहतो `completed`. | [टास्क रद्द करणे][spec-cancel] |
| `failed` टूल निकालासाठी कधीही वापरले जात नाही `isError: true`यात समाविष्ट असते `error`आणि यात समाविष्ट असावे `statusMessage` | **अवश्य करू नये**, **अवश्य**, **करणे उचित** | नाकारलेली मंजुरी अशी असते `completed` सह `isError`यासह. रेंडररमधील बिघाड असा असतो `failed` सह `-32603`. | [टास्क अंमलबजावणीतील त्रुटी][spec-exec-errors] |
| Streamable HTTP वर, क्लायंट सेट करतो `Mcp-Name` असे `params.taskId` साठी `tasks/get`, `tasks/update`साठी, आणि `tasks/cancel` | **अवश्य** | विनंती मॉडेल्स सेट करतात `name_param = "taskId"`, त्यामुळे SDK हेडर भरतो. | [रूटिंग हेडर्स][spec-routing] |
| अवैध किंवा अज्ञात `taskId` परत करतो `-32602` | **अवश्य** साठी `tasks/get`, **करणे उचित** अद्ययावत आणि रद्द करण्यासाठी | तिन्ही पद्धती परत करतात `-32602` "Failed to retrieve task: Task not found". | [प्रोटोकॉल त्रुटी][spec-protocol-errors] |
| घोषणा न केलेला क्लायंट जो पाठवतो `tasks/get`, `tasks/update`, किंवा `tasks/cancel` मिळवतो `-32021` | **अवश्य** | `_load` SDK च्या `require_client_extension`. | [प्रोटोकॉल त्रुटी][spec-protocol-errors] |
| टास्क आयडीमध्ये पुरेशी यादृच्छिकता असते, त्यामुळे तृतीय पक्षाला त्यांचा अंदाज लावता येत नाही | **अवश्य** | `secrets.token_urlsafe(32)` | [सुरक्षाविषयक विचार][spec-security] |
| सर्व्हर प्रत्येक टास्क विनंतीचे प्रमाणीकरण आणि प्राधिकरण तपासतो | **अवश्य** | प्रत्येक टास्क त्याच्या मालकासह साठवला जातो आणि फक्त त्याच मालकासाठी लोड केला जातो. | [सुरक्षाविषयक विचार][spec-security] |
| TTL संपल्यानंतर, सर्व्हर टास्कला असे चिन्हांकित करू शकतो `failed` आणि तो हटवू शकतो | **करू शकतो** | लॅब कालबाह्य झालेला टास्क हटवते आणि परत करते `-32602` "Task has expired". | [टास्क पोलिंग][spec-polling] |
| HTTP वर, सर्व्हर नाकारतो असा `Mcp-Name` हेडर जो बॉडीशी जुळत नाही, HTTP 400 सह, आणि `-32020` | **अवश्य** (मुख्य) | `check_routing_header` | [Streamable HTTP सर्व्हर प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### या लॅबमधील सराव

हे पर्याय स्पेकच्या आवश्यकता नाहीत. त्या अभियांत्रिकीतील अशा पद्धती आहेत ज्या
लॅब अधिक सुरक्षित किंवा अनुसरण्यास सोपी बनवतात.

- **दुसऱ्या कॉलरच्या टास्कसाठीही तीच त्रुटी.** स्पेकमध्ये आवश्यक आहे
  प्रत्येक टास्क विनंतीवर प्राधिकरण तपासणी, पण चुकीच्या कॉलरसाठी कोणती त्रुटी द्यायची हे ते ठरवत नाही. लॅब तीच
  परत करते `-32602` गहाळ टास्कसाठीच्या
  त्रुटी, त्यामुळे कॉलरला दुसऱ्या व्यक्तीचा टास्क
  आहे की नाही हे कळू शकत नाही.
- **यादृच्छिक बदलासह प्रतीक्षा वाढवणे.** सर्व्हर कालावधी सुचवतो तेव्हा, क्लायंट
  तेवढा वेळ आणि त्यावर 10% पर्यंतचा यादृच्छिक बदल थांबतो, ज्यामुळे अनेक
  क्लायंटच्या विनंत्या पसरतात. सूचना नसल्यास, प्रतीक्षा 1 सेकंदापासून वाढवत जास्तीत जास्त 30
  सेकंदांपर्यंत जाते.
- **`Mcp-Name` चे प्रमाणीकरण `tasks/*`.** मुख्य हेडर तक्त्यात फक्त
  `Mcp-Name` यासाठी `tools/call`, `resources/read`आणि `prompts/get`आणि
  यांचा उल्लेख आहे, आणि SDK फक्त या पद्धती तपासतो. Tasks स्पेकनुसार क्लायंटने
  पाठवणे आवश्यक असल्यामुळे `Mcp-Name` रूटिंगसाठी, लॅब मुख्य Server Validation
  नियम लागू करते `tasks/*` लाही, त्यामुळे राउटर आणि सर्व्हर यांच्यात कधीही मतभेद होत नाहीत
  विनंती कोणत्या टास्कसाठी आहे याबाबत.
- **आळशी वर्कर.** सिम्युलेट केलेला अहवाल प्रत्येक वेळी एक टप्पा पुढे जातो जेव्हा
  घड्याळानुसार टास्क लोड होतो. त्यामुळे चाचण्यांचे निकाल निश्चित राहतात.
  खरा सर्व्हर हे काम पार्श्वभूमीत किंवा क्यूमध्ये करतो.
- **SQLite संचयन.** टास्क रीस्टार्टनंतरही टिकतो हे सिद्ध करण्यासाठी SQLite पुरेसे आहे.
  अनेक सर्व्हर इन्स्टन्स असलेल्या उपयोजनाला सामायिक संचयनाची
  किंवा टास्क असलेल्या इन्स्टन्सकडे `Mcp-Name` रूटिंगची गरज असते.
- **stdio वरील स्थानिक प्रिन्सिपल.** stdio मध्ये प्रमाणीकरण नसते, त्यामुळे प्रत्येक
  stdio टास्क स्थानिक वापरकर्त्याचा असतो. HTTP वर, टास्क
  प्रमाणित कॉलरचे असतात.
- **निश्चित डेमो टोकन्स.** HTTP चाचण्या स्वीकारतात `alice-token` आणि
  `bob-token`. वास्तविक सर्व्हर, अधिकृतता सर्व्हरने जारी केलेले टोकन्स
  प्रमाणित करतो.

> [!WARNING]
> टास्क आयडी म्हणजे कॉलरला टास्क पाहण्याची परवानगी आहे याचा पुरावा नाही. स्पेक
> सर्व्हरला स्वतःच्या साठवलेल्या स्थितीसाठी टास्क आयडींना bearer tokens मानण्याची मुभा देते, पण
> तरीही प्रत्येक टास्क
> विनंतीवर प्रमाणीकरण आणि प्राधिकरण तपासणी आवश्यक आहे. प्रत्येक टास्क तो तयार करणाऱ्या कॉलरशी बांधा.

## सर्व्हर समजून घ्या

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) एक extension वर्ग परिभाषित करते.
`intercept_tool_call` SDK च्या नेहमीच्या टूल हाताळणीपूर्वी चालते, त्यामुळे ते
निकालाचा आकार निवडू शकते:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` नोंदणी करते `tasks/get`, `tasks/update`, आणि `tasks/cancel` म्हणून
`MethodBinding` अशा ऑब्जेक्ट्स जे SDK फक्त प्रोटोकॉल आवृत्तीवरच सेवा देतो
2026-07-28. प्रत्येक टास्क पद्धत त्याच क्रमाने टास्क लोड करते:

1. तपासा की `Mcp-Name` जुळते `params.taskId` HTTP वर.
2. या विनंतीने extension घोषित केले आहे का ते तपासा.
3. फक्त टास्कच्या मालकासाठी तो लोड करा.
4. टास्कचा TTL संपला असल्यास तो हटवा आणि त्रुटी परत करा.
5. सिम्युलेट केलेले काम सध्याच्या वेळेपर्यंत पुढे न्या.

`tasks/cancel` फक्त हेतू नोंदवते. चालू असलेला टास्क त्याच्या पुढील
टप्प्याच्या सीमेवर थांबतो. इनपुटची वाट पाहणाऱ्या टास्कचे कोणतेही काम सुरू नसते, त्यामुळे तो
लगेच रद्द होतो. आधीच संपलेल्या टास्कची अंतिम स्थिती कायम राहते.

या लॅबमध्ये अंमलबजावणी केलेली नाही `tasks/result` किंवा `tasks/list`. ते
जुन्या प्रायोगिक tasks API चा भाग आहेत आणि या extension मध्ये अस्तित्वात नाहीत.

## क्लायंट समजून घ्या

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) टास्क वापरण्याचे दोन मार्ग देते.

- **पारदर्शक.** `TasksClientExtension` extension घोषित करते आणि दावा करते
  निकालांसाठी `resultType: "task"`. `Client.call_tool` त्यानंतर टास्कचे पोलिंग करते
  आणि अंतिम `CallToolResult`परत करते, त्यामुळे तुमचा कोड तसाच दिसतो
  जसा टास्क न वापरलेल्या कॉलमध्ये दिसला असता.
- **स्पष्ट.** `session.call_tool(..., allow_claimed=True)` कच्चा
  हँडल परत करते. तो जतन करा, आणि नंतर तो पास करा `TaskClient.wait`ला; ते पोलिंग करते, उत्तरे देते
  प्रत्येक इनपुट विनंतीला एकदाच, आणि अंतिम स्थिती परत करते.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` अंतिम टास्कचे रूपांतर त्यात करते जे `tools/call` ने
परत केले असते. ते उभे करते `MCPError` साठी `failed` आणि `TaskCancelledError` साठी
`cancelled`.

> [!NOTE]
> डेमो इनपुट विनंतीला आपोआप मंजुरी देते, जेणेकरून ती तुमच्याशिवाय चालू शकते.
> वास्तविक होस्टमध्ये, तुम्ही थेट
> विनंतीप्रमाणेच, एलिसिटेशन एखाद्या व्यक्तीला दाखवा. `elicitation/create` टास्क हे अधिक विश्वासार्हतेचे माध्यम नाही.

## वर्तनाची पडताळणी करा

येथून [`solution/python`](solution/python/README.md), 21 चाचण्या चालवा
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

बहुतेक चाचण्या नकारात्मक परिस्थितीही तपासतात, त्यामुळे वर्तन बिघडल्यास त्या योग्य कारणामुळे अपयशी ठरतात.
वर्तन बिघडते.

| चाचणी | ती काय सिद्ध करते |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | opt-in शिवाय, कॉल पूर्ण निकाल परत करतो आणि टास्क स्टोअर रिकामेच राहते. opt-in सह तोच कॉल एक टास्क तयार करतो. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, आणि `tasks/cancel` घोषणा न केलेल्या क्लायंटकडून आलेले परत करतात `-32021` आणि extension चे नाव देतात. नाकारलेल्या रद्द करण्याचा काही परिणाम होत नाही. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | टास्कशिवाय चालू न शकणारा कॉल नाकारला जातो आणि कोणताही टास्क तयार होत नाही. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28 रोजी extension जाहीर करते. prefix नसलेला identifier नाकारला जातो. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | opt-in केलेल्या क्लायंटला त्वरित निकाल मिळतो `word_count` आणि टास्क मिळतो `generate_report`. अवैध आर्ग्युमेंट्समुळे टूल त्रुटी मिळते, टास्क नाही. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` टास्कचा अंतिम निकाल परत करते. |
| `test_task_survives_client_and_server_restart` | त्याच SQLite फाइलवरचा नवीन सर्व्हर आणि नवीन क्लायंट जतन केलेल्या हँडलचा वापर करून काम पूर्ण करतात. जतन केलेल्या हँडलमध्ये मालकाची माहिती नसते. रिकामे स्टोअर "Task not found" परत करते. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | यादृच्छिक बदल बंद करून आणि बनावट घड्याळ वापरल्यास, क्लायंट सुचवलेल्या कालावधीइतकीच प्रतीक्षा करतो (इनपुटची वाट पाहताना आधी 250 ms, नंतर 1000 ms). प्रत्येक `tasks/*` विनंतीमध्ये त्याचा टास्क आयडी असतो `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | सराव: यादृच्छिक बदल फक्त वेळ वाढवतो आणि तो 10% पेक्षा कमी राहतो. सूचना नसल्यास, विलंब दुप्पट होत 30 सेकंदांपर्यंत जातो. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | चुकीचा किंवा गहाळ `Mcp-Name` HTTP 400 परत करतो आणि `-32020`. योग्य असल्यास टास्क परत करतो. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` उत्तरे देते `approval-1`, आणि टास्क पुन्हा सुरू होऊन पूर्ण होतो. अज्ञात आणि पुन्हा आलेल्या कींकडे दुर्लक्ष केले जाते. |
| `test_declined_input_completes_with_tool_error_not_failed` | नाकारलेली मंजुरी याप्रमाणे संपते `completed` सह `isError: true`, असे नाही `failed`. |
| `test_completed_task_carries_the_tool_result` | पूर्ण झालेल्या टास्कमध्ये टूलचा निकाल असतो. चालू असलेल्या टास्कमध्ये अद्याप निकाल नसतो. |
| `test_failed_task_carries_the_json_rpc_error` | अयशस्वी टास्कमध्ये असते `-32603` आणि स्थिती संदेश. `final_result` ती त्रुटी उभी करते. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | रद्द करण्याची पावती दिल्यानंतरही, टास्क अजूनही `working`असतो. तो `cancelled` फक्त पुढील टप्प्यानंतरच |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | पूर्ण झालेला टास्क रद्द केल्याने तो `completed`राहतो. इनपुटची वाट पाहणारा टास्क लगेच रद्द होतो. |
| `test_different_principal_is_denied_the_handle` | योग्य टास्क आयडी असलेल्या वेगळ्या कॉलरला तिन्ही टास्क पद्धतींकडून "Task not found" मिळते. मालकाचा टास्क तरीही पूर्ण होतो. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | अज्ञात आणि कालबाह्य टास्क आयडी परत करतात `-32602`, आणि कालबाह्य टास्क हटवला जातो. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | कमिट केलेल्या ट्रेसमध्ये प्रत्येक विनंतीवर 2026-07-28 पाठवले होते. कमी आवृत्ती किंवा गहाळ `Mcp-Name` ओळखले जाते. |
| `test_fresh_capture_matches_the_committed_trace` | नवीन कॅप्चर कमिट केलेल्या ट्रेसशी जुळते. |
| `test_documented_client_resumes_in_new_processes` | `client.py` वास्तविक subprocess मध्ये चालते, आधी दाखवलेला अहवाल छापते आणि त्याची स्थिती डिरेक्टरी हटवते. |

## समस्यानिवारण

| लक्षण | कारण आणि उपाय |
| --- | --- |
| `-32021` "Client did not declare required extension" | विनंतीने घोषणा केली नाही `io.modelcontextprotocol/tasks`. पास करा `extensions=[TasksClientExtension()]` ला `Client`. घोषणा प्रत्येक विनंतीसाठी स्वतंत्र असते, त्यामुळे प्रत्येक टास्क विनंतीत ती समाविष्ट असणे आवश्यक आहे. |
| `-32602` "Failed to retrieve task: Task not found" | आयडी चुकीचा आहे, टास्क दुसऱ्या कॉलरचा आहे, किंवा सर्व्हर वेगळ्या `--db` फाइलसह सुरू केला होता. |
| `-32602` "Failed to retrieve task: Task has expired" | टास्कचा 15-मिनिटांचा TTL संपला आहे. नवीन टास्क सुरू करा. |
| HTTP 400 सह `-32020` | `Mcp-Name` जुळत नाही `params.taskId`. येथील टास्क विनंती मॉडेल्स पाठवा `client.py`, जे तुमच्यासाठी हेडर सेट करतात. |
| `UnexpectedClaimedResult` | तुम्ही कॉल केले `session.call_tool` टास्क निकालावर, पण त्यात `allow_claimed=True`नाही. वापरा `Client.call_tool`, किंवा पास करा `allow_claimed=True` आणि हँडल स्वतः हाताळा. |
| `test_fresh_capture_matches_the_committed_trace` SDK अपग्रेडनंतर अयशस्वी होते | ट्रेसमध्ये SDK चे क्लायंट नाव आणि आवृत्ती नोंदवली जाते. हे वापरून ते पुन्हा तयार करा `python -W error wire_trace.py` आणि diff तपासा. |

## हे कशाची जागा घेते

2025-11-25 च्या specification मध्ये प्रायोगिक
[tasks युटिलिटी](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
कोर प्रोटोकॉलमध्ये होती. यात `task` विनंतीवरील पॅरामीटर, अवरोधित करणारी
`tasks/result` पद्धत आणि `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ने
Tasks या extension मध्ये हलवले आणि रचना बदलली:

- सर्व्हर प्रत्येक विनंतीसाठी task परत करायचा की नाही हे ठरवतो. क्लायंट फक्त
  एक task हाताळू शकतो असे घोषित करतो.
- `tasks/get` अंतिम परिणाम थेट परत करते, त्यामुळे `tasks/result`.
- असे कोणतेही `tasks/list`नाही, त्यामुळे एक caller दुसऱ्या callerचे
  tasks.
- प्रक्रियेच्या मध्यातील इनपुटसाठी `inputRequests` आणि `tasks/update`हेच आकार वापरले जातात
  बहु-राउंड-ट्रिप विनंत्यांप्रमाणे.

हा extension प्रायोगिक आवृत्तीशी wire-compatible नाही. जुन्या
कॉपी करू नका `tasks/result` किंवा `tasks/list` उदाहरणे सध्याच्या
अंमलबजावणीत. या लॅबचा सर्व्हर दोन्ही पद्धतींना `-32601` पद्धत
सापडली नाही.

या लॅबमध्ये Tasks परिच्छेदाचा प्रत्यक्ष सराव आहे, जो
[प्रगत प्रोटोकॉल वैशिष्ट्ये](../mcp-protocol-features/README.md#logging-and-extensions),
जाणूनबुजून Tasks चा उल्लेख करत नाही. इतर Beta extensions साठी, पहा
[Beta extensions](../mcp-beta-extensions/README.md).

## मर्यादा

या भागांची चाचणी केली नव्हती. त्यांना **UNVERIFIED**.

- इतर भाषा. येथे फक्त Python सोल्यूशनचे दस्तऐवजीकरण आहे.
- वास्तविक OAuth, TLS आणि नेटवर्क लिसनर. HTTP चाचण्यांमध्ये इन-मेमरी
  ASGI transport आणि ठरावीक डेमो टोकन्स वापरले आहेत.
- `notifications/tasks` वर `subscriptions/listen`. सर्व्हर **MAY** पाठवू
  अशा प्रकारे task स्थिती, पण ही लॅब फक्त polling करते.
- पेक्षा जलद polling करणाऱ्या क्लायंटचे सर्व्हर-साइड दर-नियंत्रण
  `pollIntervalMs`.
- याद्वारे रूटिंग `Mcp-Name` अनेक सर्व्हर उदाहरणांमध्ये.
- साठीचे `-32601` प्रतिसाद `tasks/result` आणि `tasks/list` तपासले गेले
  चाचणीद्वारे नव्हे, तर एका मॅन्युअल विनंतीद्वारे.

## स्रोताचा उगम

- [Tasks extension चा आढावा](https://modelcontextprotocol.io/extensions/tasks/overview)
  आणि [extensions चा आढावा](https://modelcontextprotocol.io/extensions/overview),
  ज्यात Beta टप्पा दिला आहे. टप्प्यांची व्याख्या
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks specification आणि schema, यांना पिन केलेल्या `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  आणि
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  आणि [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 ची पाने:
  [extension negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [error codes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  आणि [Streamable HTTP सर्व्हरचे प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (स्थापित wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` हाताळणी),
  `mcp/server/request_state.py` (`authenticated_principal`), आणि
  `mcp_types/_types.py` (फक्त 2025-11-25 मधील task प्रकार).

परत जा [मॉड्यूलच्या शिकण्याच्या मार्गावर](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->