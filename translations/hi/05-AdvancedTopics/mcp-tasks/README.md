# Tasks एक्सटेंशन: प्रॉमिस नहीं, टास्क लौटाएँ

यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

कुछ टूल कॉल में क्लाइंट के इंतज़ार करने की उचित अवधि से अधिक समय लगता है। Tasks
एक्सटेंशन के साथ, सर्वर जवाब में `tools/call` नतीजे के बजाय टास्क हैंडल दे सकता है
आपका क्लाइंट वह हैंडल सहेजता है, डिस्कनेक्ट होता है और बाद में फिर पूछता है।
रीस्टार्ट होने के बाद भी वह पूछ सकता है।

टास्क को क्लोकरूम के टिकट की तरह समझें। आप अपना कोट देते हैं और
काउंटर पर इंतज़ार करने के बजाय टिकट लेते हैं। आप जा सकते हैं, केवल
टिकट लेकर वापस आ सकते हैं और पूछ सकते हैं कि आपका कोट तैयार है या नहीं। लेकिन टिकट यह साबित नहीं करता कि
कोट आपका ही है, इसलिए परिचारक फिर भी आपकी पहचान जाँचता है।

> [!IMPORTANT]
> Tasks एक आधिकारिक MCP **एक्सटेंशन**, है, कोर प्रोटोकॉल का हिस्सा नहीं।
> [एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/overview)
> इसे **बीटा**, से कोर में शामिल होने की राह पर बताता है (2026-12-04 को देखा गया; पृष्ठ
> इस चरण की कोई तारीख नहीं देता). क्लाइंट और सर्वर इसका उपयोग तभी करते हैं जब
> वे इस पर बातचीत करके सहमत हो जाएँ। Python SDK 2.3.0 में Tasks का अंतर्निर्मित कार्यान्वयन नहीं है।
> इसमें केवल पुराने 2025-11-25 के प्रायोगिक टास्क प्रकार हैं। यह लैब
> SDK के एक्सटेंशन
> हुक का उपयोग करके एक्सटेंशन के वायर अनुबंध को स्वयं `Extension` और `MethodBinding` सर्वर पर, तथा `ClientExtension`
> और `ResultClaim` क्लाइंट पर लागू करती है।

## सीखने के उद्देश्य

- प्रति अनुरोध `io.modelcontextprotocol/tasks` को चुनें, और दिखाएँ कि
  सर्वर ऐसे क्लाइंट के लिए कभी Tasks का उपयोग नहीं करता जिसने इसे नहीं चुना हो।
- एक ही टूल से मिलने वाले दोनों नतीजा-रूपों को संभालें: तत्काल `CallToolResult` नतीजा
  और `CreateTaskResult` सहित `resultType: "task"`.
- टास्क हैंडल सहेजें, क्लाइंट और सर्वर रीस्टार्ट करें, और उसी
  हैंडल को पूरा होने तक पोल करें `tasks/get`.
- सर्वर द्वारा सुझाए गए `pollIntervalMs`का सम्मान करें, और सर्वर के सुझाव न देने पर जिटर के साथ बैकऑफ़
  का उपयोग करें।
- टास्क के दौरान आने वाले इनपुट अनुरोध का जवाब दें `tasks/update`.
- अंतिम नतीजों और त्रुटियों को पढ़ें, और `tasks/cancel` को अनुरोध
  मानें, गारंटी नहीं।
- अलग कॉलर को टास्क हैंडल देने से इनकार करें।
- केवल Tasks पर नहीं, किसी भी
  एक्सटेंशन पर SEP-2133 के सामान्य एक्सटेंशन बातचीत नियम लागू करें।

## पूर्वापेक्षाएँ

पूरा करें [स्टेटलेस अनुरोध](../../03-GettingStarted/17-stateless-core/README.md),
[कई राउंड वाले अनुरोध](../../03-GettingStarted/18-multi-round-trip/README.md),
और [उन्नत प्रोटोकॉल सुविधाएँ](../mcp-protocol-features/README.md)।
कई राउंड वाला पाठ समझाता है `inputRequests` और `inputResponses`, जिनका Tasks फिर से उपयोग करता है।
।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |

क्लाउड संसाधनों या मॉडल क्रेडेंशियल की ज़रूरत नहीं है। डेमो में
stdio ट्रांसपोर्ट का उपयोग होता है। परीक्षण भी दो डेमो कॉलरों के साथ सर्वर को
मेमोरी में, Streamable HTTP पर चलाते हैं। लगभग 60 से 75 मिनट रखें।

## जानें कि टास्क का उपयोग कब करना है

कई MCP सुविधाएँ “इसमें थोड़ा समय लगेगा” वाली स्थिति से जुड़ी हैं। वे अलग-अलग
सवालों का जवाब देती हैं।

| तंत्र | यह किस सवाल का जवाब देता है | यह कितनी देर तक रहता है |
| --- | --- | --- |
| प्रगति सूचनाएँ | “यह अनुरोध कैसा चल रहा है?” | केवल तब तक, जब तक अनुरोध की प्रतिक्रिया स्ट्रीम खुली हो। देखें [उन्नत प्रोटोकॉल सुविधाएँ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| सदस्यताएँ | “कैटलॉग में बदलाव होने पर मुझे बताएँ।” | केवल तब तक, जब तक कोई `subscriptions/listen` स्ट्रीम खुली हो। देखें [सदस्यताएँ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “मैं बाद में फिर पूछूँगा।” | सर्वर टास्क की स्थिति सँभालकर रखता है, इसलिए डिस्कनेक्ट होने पर भी वह बनी रहती है—TTL समाप्त होने तक। |
| इडेम्पोटेंसी कुंजी या ऑपरेशन कुंजी | “क्या आपने यह पहले ही कर दिया?” | जब तक आपका एप्लिकेशन इसे सहेजकर रखे। यह एप्लिकेशन डिज़ाइन का चुनाव है, MCP सुविधा नहीं। |

इडेम्पोटेंसी कुंजी दोबारा किए गए कॉल को साइड इफ़ेक्ट दोहराने से रोकती है। टूल द्वारा टेक्स्ट के रूप में लौटाई गई
जॉब ID सामान्य नतीजे की सामग्री मात्र होती है। दोनों ही मामलों में,
सामान्य MCP क्लाइंट नतीजे को पोल नहीं कर सकता और सर्वर कभी
लौटाता `resultType: "task"`नहीं है। Tasks के साथ, प्रोटोकॉल स्वयं
हैंडल, पोलिंग विधि, इनपुट का आदान-प्रदान और अंतिम स्थितियाँ परिभाषित करता है, इसलिए
इस एक्सटेंशन का समर्थन करने वाला कोई भी क्लाइंट टास्क को आगे बढ़ा सकता है।

## एक्सटेंशन पर बातचीत करके सहमति बनाएँ

आप चाहे कोई भी एक्सटेंशन इस्तेमाल करें, नियम समान रहते हैं।
[वर्ज़निंग पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
कहता है:

- एक्सटेंशन पहचानकर्ताओं को **ज़रूर** इनका पालन करना चाहिए `_meta` कुंजी नामकरण नियम, जिनमें एक
  अनिवार्य उपसर्ग शामिल है। इस तरह का पहचानकर्ता `tasks` अकेले मान्य नहीं है।
- यदि एक पक्ष किसी एक्सटेंशन का समर्थन करता है और दूसरा नहीं, तो समर्थन करने वाले
  पक्ष को **ज़रूर** या तो कोर प्रोटोकॉल व्यवहार पर लौटना चाहिए या अनुरोध को उचित त्रुटि के साथ
  अस्वीकार करना चाहिए।
- एक्सटेंशन को **चाहिए** कि वे अपेक्षित फ़ॉलबैक व्यवहार का दस्तावेज़ दें।

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) यह भी जोड़ता है कि
विक्रेता उपसर्ग **होना चाहिए** रिवर्स्ड डोमेन नाम, जैसे
`io.modelcontextprotocol` या `com.example`। आधिकारिक एक्सटेंशन
`io.modelcontextprotocol` उपसर्ग का उपयोग करते हैं।

2026-07-28 में कोई हैंडशेक नहीं है, इसलिए हर अनुरोध पर बातचीत करके सहमति होती है।
क्लाइंट अनुरोध के `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

में एक्सटेंशन घोषित करता है। सर्वर उसी पहचानकर्ता को `capabilities.extensions` के अंतर्गत
अपने `server/discover` नतीजे में विज्ञापित करता है। मान `{}` का अर्थ है “समर्थित, कोई सेटिंग नहीं।”

यह लैब अपने फ़ॉलबैक का दस्तावेज़ इस तरह देती है:

| क्लाइंट Tasks घोषित नहीं करता और कॉल करता है... | सर्वर... | कारण |
| --- | --- | --- |
| `generate_report` | रिपोर्ट को समकालिक रूप से चलाता है और सामान्य पूर्ण नतीजा लौटाता है। | कोर व्यवहार पर लौटना काम करता है, इसलिए सर्वर सुचारु रूप से फ़ॉलबैक करता है। |
| `generate_report` के साथ `require_approval: true` | त्रुटि लौटाता है `-32021` के साथ `data.requiredCapabilities.extensions`. | अनुरोध के दौरान मंज़ूरी के लिए टास्क आवश्यक है, इसलिए सर्वर को अनुरोध अस्वीकार करना होगा। |
| `tasks/get`, `tasks/update`, या `tasks/cancel` | त्रुटि लौटाता है `-32021`. | Tasks विनिर्देश के अनुसार, जिन क्लाइंटों ने एक्सटेंशन घोषित नहीं किया, उनके लिए यह आवश्यक है। |

SDK उपसर्ग नियम भी लागू करता है। ऐसा `Extension` सबक्लास परिभाषित करना
जिसका पहचानकर्ता उपसर्ग रहित हो, उससे `TypeError` त्रुटि होती है, जैसे ही Python
क्लास को पढ़ता है।

## टास्क कैसे काम करता है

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

टास्क हमेशा पाँच में से किसी एक स्थिति में होता है।

| स्थिति | अंतिम | इसमें क्या `tasks/get` शामिल है |
| --- | --- | --- |
| `working` | नहीं | `pollIntervalMs` जब सर्वर कोई सुझाव देता है |
| `input_required` | नहीं | `inputRequests`, सभी लंबित अनुरोधों को रखते हुए |
| `completed` | हाँ | `result`, मूल अनुरोध का नतीजा, भले ही उसमें `isError: true` |
| `failed` | हाँ | `error`, टास्क को समाप्त करने वाली JSON-RPC त्रुटि |
| `cancelled` | हाँ | कुछ अतिरिक्त नहीं |

## लैब चलाएँ

सेटअप करें [Python समाधान](solution/python/README.md), फिर इसे यहाँ से चलाएँ
`solution/python`:

```powershell
python -W error client.py
```

क्लाइंट stdio पर तीन अलग-अलग सर्वर प्रक्रियाएँ शुरू करता है। तीनों एक ही
SQLite फ़ाइल का उपयोग करते हैं। आपको इस तरह का आउटपुट दिखेगा:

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

| आउटपुट | यह क्या दिखाता है |
| --- | --- |
| `protocolVersion` | क्लाइंट और सर्वर ने 2026-07-28 का उपयोग किया। |
| `withoutExtension` | चुनाव किए बिना, उसी टूल ने सामान्य नतीजा लौटाया। कोई टास्क नहीं बनाया गया। |
| `approvalWithoutExtension` | जो कॉल टास्क के बिना पूरा नहीं हो सकता था, उसे इस संदेश के साथ अस्वीकार किया गया: `-32021`. |
| `handle` | चुनाव करने के बाद, सर्वर ने टास्क हैंडल लौटाया। क्लाइंट ने उसे सहेजा और डिस्कनेक्ट हो गया। |
| `input requested` | नया क्लाइंट, नई सर्वर प्रक्रिया से जुड़कर, सहेजे गए हैंडल को पोल करता है और पाता है कि टास्क के लिए मंज़ूरी चाहिए। |
| `resumed` | मंज़ूरी के बाद, टास्क उसी रिपोर्ट टेक्स्ट के साथ पूरा हुआ। |

### वायर ट्रेस पढ़ें

Streamable HTTP पर चलाया गया रन यहाँ सहेजा गया है
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
इसमें आठ आदान-प्रदान दिखते हैं: `server/discover`, एक `tools/call` जो
टास्क लौटाता है, चार `tasks/get` पोल, एक `tasks/update`, और अंतिम `tasks/get`.
हर अनुरोध में `io.modelcontextprotocol/protocolVersion: 2026-07-28`
शामिल है `_meta`। टास्क ID को बदलकर `<taskId>`कर दिया गया है। यहाँ वह पोल है जिसमें पता चलता है कि
टास्क इनपुट की प्रतीक्षा कर रहा है:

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

इस अंश में कुछ फ़ील्ड छोड़े गए हैं, जैसे `createdAt`, `ttlMs`,
एलिसिटेशन का `requestedSchema`और सर्वर का `_meta`। ध्यान दें कि
`tasks/get` नतीजे में `resultType: "complete"`का उपयोग है। केवल `CreateTaskResult`
में से `tools/call` का उपयोग करता है `"task"`.

कमिट किए गए ट्रेस की जाँच करने के लिए, चलाएँ `python -W error wire_trace.py --check`
से `solution/python`.

## नियम जानें

ये नियम यहाँ से लिए गए हैं
[Tasks विनिर्देश](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
जब तक तालिका कुछ और न कहे। कीवर्ड विनिर्देश से हूबहू मेल खाते हैं।

| नियम | कीवर्ड | लैब में यह कहाँ दिखता है | स्रोत |
| --- | --- | --- | --- |
| सर्वर `CreateTaskResult` ऐसे क्लाइंट को लौटाता है जिसने उस अनुरोध में एक्सटेंशन शामिल नहीं किया | **ज़रूर नहीं** | `intercept_tool_call` पहले अनुरोध में घोषित एक्सटेंशन जाँचता है। | [क्षमता वार्ता][spec-negotiation] |
| सर्वर `CreateTaskResult` हर अनुरोध पर अपने विवेक से लौटाता है | **कर सकता है** | `word_count` हमेशा तुरंत जवाब देता है। `generate_report` टास्क लौटाता है। | [क्षमता वार्ता][spec-negotiation] |
| एक्सटेंशन घोषित करने वाला क्लाइंट इनमें से किसी को भी सँभालने के लिए तैयार होता है: `CallToolResult` या `CreateTaskResult` | **ज़रूर** | `TasksClientExtension` दावा करता है `resultType: "task"`. | [क्षमता वार्ता][spec-negotiation] |
| जो सर्वर बिना टास्क के, एक्सटेंशन न घोषित करने वाले क्लाइंट की सेवा नहीं कर सकता, वह `-32021` लौटाता है और एक्सटेंशन का नाम बताता है | **ज़रूर** | `require_approval` बिना ऑप्ट-इन के | [क्षमता वार्ता][spec-negotiation] |
| `resultType` है `"task"` पर `CreateTaskResult` और किसी अन्य नतीजे पर कभी नहीं | **ज़रूर**, **ज़रूर नहीं** | हैंडल में `"task"`. `tasks/*` नतीजों में `"complete"`. | [बहुरूपी नतीजे][spec-polymorphic] |
| सर्वर `CreateTaskResult` केवल टास्क को स्थायी रूप से बनाए जाने के बाद लौटाता है | **ज़रूर नहीं** | हैंडल लौटाने से पहले SQLite इंसर्ट कमिट होता है। | [टास्क निर्माण][spec-creation] |
| क्लाइंट `pollIntervalMs`का सम्मान करते हैं, जो टास्क के दौरान बदल सकता है | **चाहिए**, **कर सकता है** | `TaskClient.wait` नवीनतम अंतराल का उपयोग करता है: काम करते समय 250 ms, इनपुट की प्रतीक्षा के दौरान 1000 ms। | [टास्क पोलिंग][spec-polling] |
| क्लाइंट टास्क ID सहेजते हैं, ताकि रीस्टार्ट के बाद पोलिंग फिर शुरू हो सके | **चाहिए** | `save_handle` और `load_handle` | [टास्क पोलिंग][spec-polling] |
| के लिए `input_required`, `inputRequests` में सभी लंबित अनुरोध शामिल होते हैं | **ज़रूर** | `tasks/get` लौटाता है `approval-1` जब तक उसका जवाब न दिया जाए। | [टास्क पोलिंग][spec-polling] |
| क्लाइंट हर `inputRequests` प्रविष्टि को उसके समकक्ष स्टैंडअलोन अनुरोध की तरह मानते हैं | **ज़रूर** | डिफ़ॉल्ट जवाब नीति, `decline_all`, ऐसी हर चीज़ को अस्वीकार करती है जिसकी किसी व्यक्ति ने समीक्षा नहीं की हो। | [टास्क अपडेट अनुरोध][spec-update] |
| हर `inputRequests` कुंजी टास्क के पूरे जीवनकाल में अद्वितीय होती है | **ज़रूर** | `approval-1` एक बार जारी किया जाता है। क्लाइंट हर कुंजी का जवाब एक बार देता है। | [टास्क अपडेट अनुरोध][spec-update] |
| सर्वर स्वीकार करता है `tasks/update` खाली परिणाम के साथ, और उन कुंजियों को अनदेखा करता है जो लंबित नहीं हैं | **MUST**, **SHOULD** | अज्ञात और दोहराई गई कुंजियों को स्वीकार किया जाता है, लेकिन उनका कोई प्रभाव नहीं पड़ता। | [कार्य अपडेट अनुरोध][spec-update] |
| रद्द करने के लिए `tasks/cancel`का उपयोग होता है, कभी नहीं `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [कार्य रद्द करना][spec-cancel] |
| रद्द करने की स्वीकृति के बाद, स्थिति बनी रह सकती है `working` और ऐसी स्थिति में समाप्त हो सकती है जो `cancelled` | **MAY** | चल रहा कार्य अगले चरण पर रुक जाता है। पूरा हो चुका कार्य बना रहता है `completed`. | [कार्य रद्द करना][spec-cancel] |
| `failed` का उपयोग कभी भी ऐसे टूल परिणाम के लिए नहीं किया जाता जिसका `isError: true`। विफल कार्य में `error`शामिल होता है, और इसमें शामिल होना चाहिए `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | अस्वीकृत स्वीकृति का परिणाम होता है `completed` के साथ `isError`। रेंडरर की त्रुटि का परिणाम होता है `failed` के साथ `-32603`. | [कार्य निष्पादन त्रुटियाँ][spec-exec-errors] |
| Streamable HTTP पर, क्लाइंट सेट करता है `Mcp-Name` पर `params.taskId` के लिए `tasks/get`, `tasks/update`के लिए, और `tasks/cancel` | **MUST** | अनुरोध मॉडल सेट करते हैं `name_param = "taskId"`इसलिए SDK हेडर भर देता है। | [रूटिंग हेडर][spec-routing] |
| अमान्य या अज्ञात `taskId` लौटाता है `-32602` | **MUST** के लिए `tasks/get`, **SHOULD** अपडेट और रद्द करने के लिए | तीनों विधियाँ लौटाती हैं `-32602` "Failed to retrieve task: Task not found"। | [प्रोटोकॉल त्रुटियाँ][spec-protocol-errors] |
| गैर-घोषणा करने वाला क्लाइंट जो भेजता है `tasks/get`, `tasks/update`या `tasks/cancel` उसे मिलता है `-32021` | **MUST** | `_load` SDK के `require_client_extension`. | [प्रोटोकॉल त्रुटियाँ][spec-protocol-errors] |
| कार्य ID में इतनी एन्ट्रॉपी होती है कि कोई तीसरा पक्ष उनका अनुमान नहीं लगा सकता | **MUST** | `secrets.token_urlsafe(32)` | [सुरक्षा संबंधी विचार][spec-security] |
| सर्वर हर कार्य अनुरोध को प्रमाणित और अधिकृत करता है | **MUST** | हर कार्य को उसके स्वामी के साथ संग्रहीत किया जाता है और केवल उसी स्वामी के लिए लोड किया जाता है। | [सुरक्षा संबंधी विचार][spec-security] |
| TTL के बाद, सर्वर किसी कार्य को चिह्नित कर सकता है `failed` और उसे हटा सकता है | **MAY** | लैब एक समय-सीमा पार कर चुके कार्य को हटाता है और लौटाता है `-32602` "Task has expired"। | [कार्य पोलिंग][spec-polling] |
| HTTP पर, सर्वर ऐसे `Mcp-Name` हेडर को अस्वीकार करता है जो बॉडी से मेल नहीं खाता; HTTP 400 के साथ, और `-32020` | **MUST** (कोर) | `check_routing_header` | [Streamable HTTP सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### इस लैब में अभ्यास

ये विकल्प स्पेक की आवश्यकताएँ नहीं हैं। ये इंजीनियरिंग के ऐसे अभ्यास हैं जो
लैब को अधिक सुरक्षित बनाते हैं या उसका अनुसरण आसान करते हैं।

- **किसी अन्य कॉलर के कार्य के लिए भी वही त्रुटि.** स्पेक के अनुसार हर कार्य अनुरोध पर
  प्राधिकरण जाँच आवश्यक है, लेकिन गलत कॉलर के लिए त्रुटि निर्धारित नहीं की गई है। लैब
  वही `-32602` त्रुटि लौटाता है जो
  गुम कार्य के लिए लौटाई जाती है, ताकि कॉलर यह पता न लगा सके कि किसी अन्य व्यक्ति का कार्य
  मौजूद है या नहीं।
- **जिटर के साथ बैकऑफ़.** जब सर्वर कोई अंतराल सुझाता है, तो क्लाइंट
  उस अवधि तक प्रतीक्षा करता है, और उसमें अधिकतम 10% तक का यादृच्छिक जिटर जोड़ता है; इससे कई
  क्लाइंटों के अनुरोध अलग-अलग समय पर होते हैं। सुझाव न मिलने पर, प्रतीक्षा-अवधि 1 सेकंड से बढ़कर अधिकतम 30
  सेकंड तक पहुँचती है।
- **`Mcp-Name` के लिए सत्यापन `tasks/*`.** कोर हेडर तालिका में
  `Mcp-Name` केवल `tools/call`, `resources/read`और `prompts/get`के लिए सूचीबद्ध हैं,
  और SDK केवल उन्हीं विधियों की जाँच करता है। चूँकि Tasks स्पेक क्लाइंटों से
  भेजने को कहता है `Mcp-Name` रूटिंग के लिए, इसलिए लैब कोर Server Validation
  नियम को `tasks/*` पर भी लागू करता है, ताकि राउटर और सर्वर इस बात पर कभी असहमत न हों कि
  अनुरोध किस कार्य के लिए है।
- **एक आलसी वर्कर.** सिम्युलेटेड रिपोर्ट हर बार
  कार्य लोड होने पर घड़ी के आधार पर एक चरण आगे बढ़ती है। इससे परीक्षण नियतात्मक रहते हैं।
  वास्तविक सर्वर कार्य को बैकग्राउंड में या कतार पर चलाता है।
- **SQLite संग्रहण.** यह साबित करने के लिए SQLite पर्याप्त है कि कोई कार्य
  रीस्टार्ट के बाद भी बना रहता है। कई सर्वर इंस्टेंस वाले परिनियोजन को साझा संग्रहण की
  या `Mcp-Name` के आधार पर उस इंस्टेंस तक रूटिंग की आवश्यकता होती है जहाँ कार्य मौजूद है।
- **stdio पर स्थानीय प्रिंसिपल.** stdio में प्रमाणीकरण नहीं होता, इसलिए हर
  stdio कार्य स्थानीय उपयोगकर्ता का होता है। HTTP पर, कार्य
  प्रमाणित कॉलर के होते हैं।
- **निश्चित डेमो टोकन.** HTTP परीक्षण स्वीकार करते हैं `alice-token` और
  `bob-token`। वास्तविक सर्वर ऐसे टोकनों को सत्यापित करता है जिन्हें प्राधिकरण सर्वर
  जारी करता है।

> [!WARNING]
> कार्य ID इस बात का प्रमाण नहीं है कि कॉलर को कार्य देखने की अनुमति है। स्पेक
> सर्वर को अपने संग्रहीत डेटा के लिए कार्य ID को बियरर टोकन मानने देता है, लेकिन
> इसके बावजूद हर कार्य अनुरोध पर प्रमाणीकरण और प्राधिकरण जाँच आवश्यक है। हर कार्य को उस कॉलर से जोड़ें
> जिसने उसे बनाया था।

## सर्वर को समझें

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) एक एक्सटेंशन वर्ग परिभाषित करता है।
`intercept_tool_call` SDK के सामान्य टूल हैंडलिंग से पहले चलता है, इसलिए यह
परिणाम का आकार चुन सकता है:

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

`methods()` पंजीकृत करता है `tasks/get`, `tasks/update`और `tasks/cancel` के रूप में
`MethodBinding` ऐसी वस्तुएँ जिन्हें SDK केवल प्रोटोकॉल संस्करण
2026-07-28 पर उपलब्ध कराता है। हर कार्य विधि इसी क्रम में कार्य लोड करती है:

1. जाँचें कि `Mcp-Name` से मेल खाता है `params.taskId` HTTP पर।
2. जाँचें कि इस अनुरोध ने एक्सटेंशन घोषित किया है।
3. कार्य को केवल उसके स्वामी कॉलर के लिए लोड करें।
4. यदि कार्य की TTL समाप्त हो गई है, तो उसे हटाएँ और त्रुटि लौटाएँ।
5. सिम्युलेटेड कार्य को वर्तमान समय तक आगे बढ़ाएँ।

`tasks/cancel` केवल आशय दर्ज करता है। चल रहा कार्य अपने अगले
चरण की सीमा पर रुकता है। इनपुट की प्रतीक्षा कर रहे कार्य में कोई काम जारी नहीं होता, इसलिए उसे
तुरंत रद्द कर दिया जाता है। जो कार्य पहले ही समाप्त हो चुका है, उसकी अंतिम स्थिति बनी रहती है।

लैब लागू नहीं करता `tasks/result` या `tasks/list`। ये
पुराने प्रायोगिक tasks API का हिस्सा हैं और इस एक्सटेंशन में मौजूद नहीं हैं।

## क्लाइंट को समझें

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) आपको किसी कार्य का उपयोग करने के दो तरीके देता है।

- **पारदर्शी.** `TasksClientExtension` एक्सटेंशन घोषित करता है और
  परिणामों का दावा करता है `resultType: "task"`. `Client.call_tool` फिर आपके लिए कार्य को पोल करता है
  और अंतिम `CallToolResult`लौटाता है, इसलिए आपका कोड वैसा ही दिखता है
  जैसा ऐसे कॉल में जो कार्य का उपयोग नहीं करता।
- **स्पष्ट.** `session.call_tool(..., allow_claimed=True)` कच्चा
  हैंडल लौटाता है। इसे सहेजें, और बाद में इसे `TaskClient.wait`को दें; यह पोल करता है, प्रत्येक इनपुट अनुरोध का एक बार उत्तर देता है
  और अंतिम स्थिति लौटाता है।

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` किसी अंतिम कार्य को उस रूप में बदलता है जो `tools/call` लौटाता
है। यह `MCPError` के लिए `failed` और `TaskCancelledError` के लिए त्रुटि उठाता है
`cancelled`.

> [!NOTE]
> डेमो इनपुट अनुरोध को अपने-आप स्वीकृत करता है, ताकि यह आपके बिना चल सके।
> वास्तविक होस्ट में, एलिसिटेशन किसी व्यक्ति को दिखाएँ, ठीक वैसे ही जैसे आप कोई
> सीधा `elicitation/create` अनुरोध दिखाते। कोई कार्य अधिक भरोसेमंद माध्यम नहीं है।

## व्यवहार सत्यापित करें

से [`solution/python`](solution/python/README.md)शुरू करके, 21 परीक्षण चलाएँ
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

अधिकांश परीक्षण किसी नकारात्मक स्थिति की भी जाँच करते हैं, ताकि व्यवहार
टूटने पर वे सही कारण से विफल हों।

| परीक्षण | यह क्या साबित करता है |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ऑप्ट-इन के बिना, कॉल पूरा परिणाम लौटाता है और कार्य स्टोर खाली रहता है। ऑप्ट-इन के साथ वही कॉल एक कार्य बनाता है। |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, और `tasks/cancel` गैर-घोषणा करने वाले क्लाइंट से आने पर `-32021` लौटाते हैं और एक्सटेंशन का नाम बताते हैं। अस्वीकृत रद्दीकरण का कोई प्रभाव नहीं पड़ता। |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ऐसा कॉल जिसे कार्य के बिना नहीं चलाया जा सकता, अस्वीकार कर दिया जाता है और कोई कार्य नहीं बनाया जाता। |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` एक्सटेंशन को 2026-07-28 पर घोषित करता है। बिना प्रीफ़िक्स वाले पहचानकर्ता को अस्वीकार कर दिया जाता है। |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ऑप्ट-इन करने वाले क्लाइंट को तुरंत परिणाम मिलता है `word_count` से और कार्य मिलता है `generate_report`से। अमान्य आर्ग्युमेंट टूल त्रुटि लौटाते हैं, कार्य नहीं। |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` किसी कार्य का अंतिम परिणाम लौटाता है। |
| `test_task_survives_client_and_server_restart` | उसी SQLite फ़ाइल पर नया सर्वर और नया क्लाइंट सहेजे गए हैंडल से कार्य फिर शुरू करके पूरा करते हैं। सहेजे गए हैंडल में कोई स्वामी नहीं होता। खाली स्टोर "Task not found" लौटाता है। |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | जिटर बंद होने और नकली घड़ी के साथ, क्लाइंट सुझाए गए अंतरालों तक ठीक-ठीक प्रतीक्षा करता है (इनपुट की प्रतीक्षा करते समय पहले 250 ms, फिर 1000 ms)। हर `tasks/*` अनुरोध में उसका कार्य ID होता है `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | अभ्यास: जिटर केवल समय बढ़ाता है और 10% से कम रहता है। सुझाव न मिलने पर, देरी दोगुनी होती है और अधिकतम 30 सेकंड तक पहुँचती है। |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | गलत या अनुपस्थित `Mcp-Name` HTTP 400 लौटाता है और `-32020`। सही हेडर कार्य लौटाता है। |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` उत्तर देता है `approval-1`, और कार्य फिर शुरू होकर पूरा हो जाता है। अज्ञात और दोहराई गई कुंजियों को अनदेखा किया जाता है। |
| `test_declined_input_completes_with_tool_error_not_failed` | अस्वीकृत स्वीकृति का अंत होता है `completed` के रूप में, साथ में `isError: true`, न कि `failed`. |
| `test_completed_task_carries_the_tool_result` | पूरा हुआ कार्य टूल परिणाम रखता है। चल रहे कार्य का अभी कोई परिणाम नहीं होता। |
| `test_failed_task_carries_the_json_rpc_error` | विफल कार्य में होता है `-32603` और स्थिति संदेश। `final_result` इसे उठाता है। |
| `test_cancel_is_intent_and_task_stops_at_next_step` | रद्द करने की स्वीकृति के बाद भी, कार्य `working`बना रहता है। यह `cancelled` अपने अगले चरण के बाद ही होता है। |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | समाप्त हो चुके कार्य को रद्द करने पर उसकी स्थिति `completed`बनी रहती है। इनपुट की प्रतीक्षा कर रहे कार्य को तुरंत रद्द कर दिया जाता है। |
| `test_different_principal_is_denied_the_handle` | सही कार्य ID रखने वाले किसी अन्य कॉलर को तीनों कार्य विधियों से "Task not found" मिलता है। स्वामी का कार्य फिर भी पूरा हो जाता है। |
| `test_unknown_and_expired_task_ids_are_invalid_params` | अज्ञात और समय-सीमा पार कर चुके कार्य ID लौटाते हैं `-32602`, और समय-सीमा पार कर चुका कार्य हटा दिया जाता है। |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | कमिट किए गए ट्रेस ने हर अनुरोध पर 2026-07-28 भेजा। डाउनग्रेड किया गया संस्करण या अनुपस्थित `Mcp-Name` पता चल जाता है। |
| `test_fresh_capture_matches_the_committed_trace` | नई कैप्चर कमिट किए गए ट्रेस से मेल खाती है। |
| `test_documented_client_resumes_in_new_processes` | `client.py` वास्तविक सबप्रोसेस में चलता है, पहले दिखाई गई रिपोर्ट प्रिंट करता है और अपनी स्थिति डायरेक्टरी हटा देता है। |

## समस्या निवारण

| लक्षण | कारण और समाधान |
| --- | --- |
| `-32021` "Client did not declare required extension" | अनुरोध में यह घोषित नहीं किया गया था `io.modelcontextprotocol/tasks`। पास करें `extensions=[TasksClientExtension()]` को `Client`। घोषणा प्रति अनुरोध होती है, इसलिए हर कार्य अनुरोध में इसे शामिल करना आवश्यक है। |
| `-32602` "Failed to retrieve task: Task not found" | ID गलत है, कार्य किसी अन्य कॉलर का है, या सर्वर किसी दूसरी `--db` फ़ाइल के साथ शुरू किया गया था। |
| `-32602` "Failed to retrieve task: Task has expired" | कार्य की 15-मिनट की TTL बीत चुकी है। नया कार्य शुरू करें। |
| HTTP 400, जब `-32020` | `Mcp-Name` मेल नहीं खाता `params.taskId`। कार्य अनुरोध मॉडल यहाँ से भेजें `client.py`, जो आपके लिए हेडर सेट करते हैं। |
| `UnexpectedClaimedResult` | आपने कॉल किया `session.call_tool` कार्य परिणाम पर, बिना `allow_claimed=True`के। उपयोग करें `Client.call_tool`, या पास करें `allow_claimed=True` और हैंडल को स्वयं संभालें। |
| `test_fresh_capture_matches_the_committed_trace` SDK अपग्रेड के बाद विफल होता है | ट्रेस में SDK का क्लाइंट नाम और संस्करण दर्ज होता है। इसे फिर से जनरेट करें `python -W error wire_trace.py` और diff की समीक्षा करें। |

## इसकी जगह क्या आया

2025-11-25 के विनिर्देश में एक प्रायोगिक
[Tasks यूटिलिटी](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
कोर प्रोटोकॉल में थी। इसमें एक `task` पैरामीटर
`tasks/result` मेथड, और `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ने
Tasks को इस एक्सटेंशन में ले जाकर डिज़ाइन बदल दिया:

- सर्वर हर अनुरोध के लिए तय करता है कि टास्क लौटाना है या नहीं। क्लाइंट केवल
  यह बताता है कि वह टास्क संभाल सकता है।
- `tasks/get` अंतिम परिणाम सीधे लौटाता है, इसलिए कोई `tasks/result`.
- कोई `tasks/list`, इसलिए एक कॉलर दूसरे कॉलर के
  Tasks का पता नहीं लगा सकता।
- प्रक्रिया के बीच में दिया गया इनपुट `inputRequests` और `tasks/update`के वही आकार इस्तेमाल करता है
  जो कई राउंड-ट्रिप वाले अनुरोधों में होते हैं।

यह एक्सटेंशन वायर-स्तर पर प्रायोगिक संस्करण के साथ संगत नहीं है। पुराने
उदाहरणों को `tasks/result` या `tasks/list` वर्तमान कार्यान्वयन में कॉपी न करें। इस लैब का सर्वर दोनों मेथड के लिए
कार्यान्वयन में यह उत्तर देता है: `-32601` Method
not found.

यह लैब
[उन्नत प्रोटोकॉल सुविधाओं](../mcp-protocol-features/README.md#logging-and-extensions),
में Tasks वाले अनुच्छेद का व्यावहारिक अनुवर्ती भाग है; उस अनुच्छेद में जान-बूझकर Tasks का उल्लेख नहीं है। अन्य Beta एक्सटेंशन के लिए देखें
[Beta एक्सटेंशन](../mcp-beta-extensions/README.md).

## सीमाएँ

इन हिस्सों का परीक्षण नहीं किया गया। इन्हें **UNVERIFIED**.

- अन्य भाषाएँ। यहाँ केवल Python समाधान का दस्तावेज़ दिया गया है।
- वास्तविक OAuth, TLS और नेटवर्क लिस्नर। HTTP परीक्षण इन-मेमरी
  ASGI ट्रांसपोर्ट और तय डेमो टोकन का उपयोग करते हैं।
- `notifications/tasks` के माध्यम से `subscriptions/listen`। सर्वर **MAY** भेज सकता है
  इस तरह टास्क की स्थिति, लेकिन यह लैब केवल पोल करती है।
- उन क्लाइंटों पर सर्वर-साइड दर-सीमा लागू करना जो इससे तेज़ी से पोल करते हैं
  `pollIntervalMs`.
- कई सर्वर इंस्टेंस के बीच `Mcp-Name` के आधार पर।
- इन `-32601` के जवाब `tasks/result` और `tasks/list` की जाँच
  टेस्ट से नहीं, बल्कि मैन्युअल अनुरोध से की गई।

## स्रोत का उद्गम

- [Tasks एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/tasks/overview)
  और [एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/overview),
  जिसमें Beta चरण दिया गया है। चरणों की परिभाषा यहाँ है:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks विनिर्देश और स्कीमा, जो इस `modelcontextprotocol/ext-tasks`
  कमिट `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  पर स्थिर किए गए हैं
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks एक्सटेंशन](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  और [SEP-2133: एक्सटेंशन](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 के पृष्ठ:
  [एक्सटेंशन बातचीत](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [त्रुटि कोड](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  और [Streamable HTTP सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (इंस्टॉल किया गया wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` संभालना),
  `mcp/server/request_state.py` (`authenticated_principal`)और
  `mcp_types/_types.py` (केवल 2025-11-25 वाले टास्क प्रकार).

वापस जाएँ [मॉड्यूल की सीखने की राह पर](../README.md#lessons-and-sample-projects).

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
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->