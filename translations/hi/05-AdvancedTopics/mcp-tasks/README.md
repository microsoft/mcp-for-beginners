# टास्क एक्सटेंशन: प्रॉमिस नहीं, टास्क लौटाएँ

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

कुछ टूल कॉल में क्लाइंट के इंतज़ार करने की उचित अवधि से अधिक समय लगता है। Tasks
एक्सटेंशन के साथ, सर्वर `tools/call` नतीजे के बजाय टास्क हैंडल के साथ जवाब दे सकता है
। आपका क्लाइंट उस हैंडल को सहेजता है, डिस्कनेक्ट हो जाता है और बाद में फिर पूछता है।
रीस्टार्ट होने के बाद भी वह पूछ सकता है।

टास्क को क्लोक-रूम की रसीद जैसा समझें। आप अपना कोट जमा करते हैं और काउंटर पर इंतज़ार करने के बजाय
रसीद लेते हैं। आप जा सकते हैं, केवल
रसीद लेकर लौट सकते हैं और पूछ सकते हैं कि आपका कोट तैयार है या नहीं। हालांकि, रसीद यह साबित नहीं करती कि
कोट आपका ही है, इसलिए परिचारक फिर भी आपकी पहचान जाँचता है।

> [!IMPORTANT]
> Tasks एक आधिकारिक MCP **एक्सटेंशन**, है, जो कोर प्रोटोकॉल का हिस्सा नहीं है।
> [एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/overview)
> इसे **बीटा**, के रूप में सूचीबद्ध करता है, Core में शामिल होने की दिशा में (2026-12-04 को जाँचा गया; पेज
> इस चरण के लिए कोई तारीख नहीं देता). क्लाइंट और सर्वर इसका उपयोग तभी करते हैं जब
> वे इस पर बातचीत करके सहमत हों। Python SDK 2.3.0 में Tasks का बिल्ट-इन कार्यान्वयन नहीं है।
> इसमें केवल पुराने 2025-11-25 के प्रायोगिक टास्क प्रकार हैं। यह लैब
> SDK के एक्सटेंशन
> हुक का उपयोग करके, एक्सटेंशन के वायर कॉन्ट्रैक्ट को स्वयं `Extension` और `MethodBinding` सर्वर पर, तथा `ClientExtension`
> और `ResultClaim` क्लाइंट पर लागू करती है।

## सीखने के उद्देश्य

- प्रति अनुरोध `io.modelcontextprotocol/tasks` के लिए ऑप्ट इन करें, और दिखाएँ कि
  सर्वर ऐसे क्लाइंट के लिए कभी Tasks का उपयोग नहीं करता जिसने ऑप्ट इन नहीं किया।
- एक ही टूल से मिलने वाले नतीजों के दोनों रूपों को संभालें: तुरंत मिलने वाला `CallToolResult` और
  साथ में एक `CreateTaskResult` के साथ `resultType: "task"`.
- टास्क हैंडल सहेजें, क्लाइंट और सर्वर रीस्टार्ट करें, और उसी
  हैंडल को पूरा होने तक पोल करें `tasks/get`.
- सर्वर द्वारा सुझाए गए `pollIntervalMs`का पालन करें, और सर्वर के सुझाव न देने पर जिटर सहित बैकऑफ़
  का उपयोग करें।
- टास्क के बीच में आए इनपुट अनुरोध का जवाब `tasks/update`.
- टर्मिनल नतीजे और त्रुटियाँ पढ़ें, और `tasks/cancel` को अनुरोध
  समझें, गारंटी
- नहीं।
- सामान्य एक्सटेंशन बातचीत के नियम SEP-2133 से किसी भी
  एक्सटेंशन पर लागू करें, केवल Tasks पर नहीं।

## पूर्वापेक्षाएँ

पूरा करें [स्टेटलेस अनुरोध](../../03-GettingStarted/17-stateless-core/README.md),
[मल्टी राउंड-ट्रिप अनुरोध](../../03-GettingStarted/18-multi-round-trip/README.md),
और [उन्नत प्रोटोकॉल सुविधाएँ](../mcp-protocol-features/README.md)।
मल्टी राउंड-ट्रिप पाठ बताता है `inputRequests` और `inputResponses`के बारे में, जिनका
Tasks फिर से उपयोग करता है।

| भाषा | रनटाइम | निश्चित SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |

क्लाउड संसाधनों या मॉडल क्रेडेंशियल की ज़रूरत नहीं है। डेमो
stdio ट्रांसपोर्ट का उपयोग करता है। परीक्षण भी सर्वर को Streamable HTTP पर,
मेमोरी में, दो डेमो कॉलर के साथ चलाते हैं। लगभग 60 से 75 मिनट रखें।

## जानें कि टास्क का उपयोग कब करना है

कई MCP सुविधाएँ इस समस्या से जुड़ी हैं कि "इसमें समय लगेगा।" वे अलग-अलग
सवालों के जवाब देती हैं।

| तंत्र | यह किस सवाल का जवाब देता है | यह कितनी देर तक रहता है |
| --- | --- | --- |
| प्रगति सूचनाएँ | "यह अनुरोध कैसा चल रहा है?" | केवल तब तक, जब अनुरोध की प्रतिक्रिया स्ट्रीम खुली हो। देखें [उन्नत प्रोटोकॉल सुविधाएँ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| सब्सक्रिप्शन | "कैटलॉग में बदलाव होने पर मुझे बताएँ।" | केवल तब तक, जब `subscriptions/listen` स्ट्रीम खुली हो। देखें [सब्सक्रिप्शन](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "मैं बाद में फिर पूछूँगा।" | सर्वर टास्क की स्थिति को उसके TTL समाप्त होने तक संभालकर रखता है, इसलिए यह डिस्कनेक्ट होने के बाद भी बनी रहती है। |
| इडेम्पोटेंसी कुंजी या ऑपरेशन कुंजी | "क्या आपने यह पहले ही कर दिया?" | जब तक आपका ऐप्लिकेशन इसे संग्रहीत रखता है। यह ऐप्लिकेशन डिज़ाइन का विकल्प है, MCP सुविधा नहीं। |

इडेम्पोटेंसी कुंजी दोबारा किए गए कॉल को किसी साइड इफ़ेक्ट को दोहराने से रोकती है। किसी टूल द्वारा टेक्स्ट के रूप में लौटाई गई
जॉब ID, सामान्य नतीजे में बस सामग्री होती है। दोनों
मामलों में, सामान्य MCP क्लाइंट नतीजे के लिए पोल नहीं कर सकता, और सर्वर कभी
नहीं लौटाता `resultType: "task"`. Tasks के साथ, प्रोटोकॉल स्वयं
हैंडल, पोलिंग विधि, इनपुट का आदान-प्रदान और टर्मिनल स्थितियाँ परिभाषित करता है, इसलिए
इस एक्सटेंशन का समर्थन करने वाला कोई भी क्लाइंट टास्क का अनुसरण कर सकता है।

## एक्सटेंशन पर बातचीत करके सहमति बनाएँ

आप चाहे कोई भी एक्सटेंशन उपयोग करें, सभी पर एक जैसे नियम लागू होते हैं।
[वर्ज़निंग पेज](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
कहता है:

- एक्सटेंशन आइडेंटिफ़ायर **को अवश्य** नामकरण के `_meta` नियमों का पालन करना चाहिए, जिनमें
  अनिवार्य प्रीफ़िक्स शामिल है। अकेले ऐसा आइडेंटिफ़ायर `tasks` मान्य नहीं है।
- यदि एक पक्ष एक्सटेंशन का समर्थन करता है और दूसरा नहीं, तो समर्थन करने वाले
  पक्ष को **अवश्य** या तो कोर प्रोटोकॉल व्यवहार पर लौटना चाहिए, या
  उचित त्रुटि के साथ अनुरोध अस्वीकार करना चाहिए।
- एक्सटेंशन को **चाहिए कि वे** अपने अपेक्षित फ़ॉलबैक व्यवहार का दस्तावेज़ बनाएँ।

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) यह भी कहता है कि
वेंडर प्रीफ़िक्स **को** रिवर्स्ड डोमेन नाम होना चाहिए, जैसे
`io.modelcontextprotocol` या `com.example`. आधिकारिक एक्सटेंशन
`io.modelcontextprotocol` प्रीफ़िक्स का उपयोग करते हैं।

2026-07-28 में कोई हैंडशेक नहीं है, इसलिए हर अनुरोध पर बातचीत होती है।
क्लाइंट अनुरोध के `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

अंतर्गत सर्वर उसी आइडेंटिफ़ायर का विज्ञापन करता है `capabilities.extensions` में
अपने `server/discover` नतीजे में। मान `{}` का अर्थ है "समर्थित, कोई सेटिंग नहीं।"

यह लैब अपने फ़ॉलबैक का दस्तावेज़ इस तरह देती है:

| क्लाइंट Tasks घोषित नहीं करता और कॉल करता है... | सर्वर... | कारण |
| --- | --- | --- |
| `generate_report` | रिपोर्ट को सिंक्रोनस रूप से चलाता है और सामान्य पूर्ण नतीजा लौटाता है। | कोर व्यवहार पर लौटना संभव है, इसलिए सर्वर सुचारु रूप से सीमित क्षमता में काम करता है। |
| `generate_report` के साथ `require_approval: true` | त्रुटि लौटाता है `-32021` के साथ `data.requiredCapabilities.extensions`. | बीच में मंज़ूरी के लिए टास्क आवश्यक है, इसलिए सर्वर को अनुरोध अस्वीकार करना होगा। |
| `tasks/get`, `tasks/update`या `tasks/cancel` | त्रुटि लौटाता है `-32021`. | Tasks विनिर्देश के अनुसार, जिन क्लाइंट ने एक्सटेंशन घोषित नहीं किया है उनके लिए ऐसा करना ज़रूरी है। |

SDK प्रीफ़िक्स नियम भी लागू करता है। बिना प्रीफ़िक्स वाला `Extension` आइडेंटिफ़ायर रखने वाली
सबक्लास परिभाषित करने से `TypeError` त्रुटि उठती है, जैसे ही Python
क्लास पढ़ता है।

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

टास्क हमेशा पाँच में से एक स्थिति में होता है।

| स्थिति | टर्मिनल | क्या `tasks/get` इसमें शामिल है |
| --- | --- | --- |
| `working` | नहीं | `pollIntervalMs` जब सर्वर कोई सुझाव देता है |
| `input_required` | नहीं | `inputRequests`, जिसमें हर लंबित अनुरोध होता है |
| `completed` | हाँ | `result`, मूल अनुरोध का नतीजा, भले ही उसमें `isError: true` |
| `failed` | हाँ | `error`, वह JSON-RPC त्रुटि जिसने टास्क समाप्त किया |
| `cancelled` | हाँ | कुछ अतिरिक्त नहीं |

## लैब चलाएँ

सेट अप करें [Python समाधान](solution/python/README.md)फिर इसे यहाँ से चलाएँ
`solution/python`:

```powershell
python -W error client.py
```

क्लाइंट stdio पर तीन अलग-अलग सर्वर प्रक्रियाएँ शुरू करता है। तीनों
एक ही SQLite फ़ाइल का उपयोग करते हैं। आपको ऐसा आउटपुट दिखेगा:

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

| आउटपुट | इससे क्या पता चलता है |
| --- | --- |
| `protocolVersion` | क्लाइंट और सर्वर ने 2026-07-28 का उपयोग किया। |
| `withoutExtension` | ऑप्ट इन किए बिना, उसी टूल ने सामान्य नतीजा लौटाया। कोई टास्क नहीं बनाया गया। |
| `approvalWithoutExtension` | जो कॉल टास्क के बिना पूरा नहीं हो सकता, उसे `-32021`. |
| `handle` | के साथ अस्वीकार कर दिया गया। ऑप्ट इन करने के बाद, सर्वर ने टास्क हैंडल लौटाया। क्लाइंट ने इसे सहेजा और डिस्कनेक्ट हो गया। |
| `input requested` | नए सर्वर प्रक्रिया से बात कर रहे नए क्लाइंट ने सहेजे हुए हैंडल को पोल किया और पाया कि टास्क के लिए मंज़ूरी आवश्यक थी। |
| `resumed` | मंज़ूरी के बाद, टास्क उसी रिपोर्ट टेक्स्ट के साथ पूरा हुआ। |

### वायर ट्रेस पढ़ें

Streamable HTTP पर चलाए गए रन को यहाँ सहेजा गया है
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
यह आठ आदान-प्रदान दिखाता है: `server/discover`, एक `tools/call` जो
टास्क लौटाता है, चार `tasks/get` पोल, एक `tasks/update`और अंतिम `tasks/get`.
हर अनुरोध में `io.modelcontextprotocol/protocolVersion: 2026-07-28`
होता है `_meta`। टास्क ID को इससे बदल दिया गया है `<taskId>`। यहाँ वह पोल है जिसमें
इनपुट की प्रतीक्षा कर रहा टास्क मिलता है:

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

इस अंश में कुछ फ़ील्ड शामिल नहीं हैं, जैसे `createdAt`, `ttlMs`,
एलिसिटेशन का `requestedSchema`और सर्वर का `_meta`। ध्यान दें कि
`tasks/get` नतीजा `resultType: "complete"`का उपयोग करता है। केवल `CreateTaskResult`
इससे `tools/call` का उपयोग करता है `"task"`.

कमिट किया गया ट्रेस जाँचने के लिए, चलाएँ `python -W error wire_trace.py --check`
से `solution/python`.

## नियम जानें

ये नियम
[Tasks विनिर्देश](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
से लिए गए हैं, जब तक तालिका में कुछ और न कहा गया हो। कीवर्ड विनिर्देश से बिल्कुल मेल खाते हैं।

| नियम | कीवर्ड | लैब में यह कहाँ दिखता है | स्रोत |
| --- | --- | --- | --- |
| सर्वर लौटाता है `CreateTaskResult` ऐसे क्लाइंट को जिसने उस अनुरोध में एक्सटेंशन शामिल नहीं किया था | **कदापि नहीं करना चाहिए** | `intercept_tool_call` पहले अनुरोध के घोषित एक्सटेंशन जाँचता है। | [क्षमता पर बातचीत][spec-negotiation] |
| सर्वर लौटाता है `CreateTaskResult` अपने विवेक से, प्रत्येक अनुरोध के लिए | **कर सकता है** | `word_count` हमेशा तुरंत जवाब देता है। `generate_report` टास्क लौटाता है। | [क्षमता पर बातचीत][spec-negotiation] |
| घोषणा करने वाला क्लाइंट दोनों में से किसी भी रूप को संभालने के लिए तैयार है `CallToolResult` या `CreateTaskResult` | **अवश्य** | `TasksClientExtension` का दावा करता है `resultType: "task"`. | [क्षमता पर बातचीत][spec-negotiation] |
| जो सर्वर बिना टास्क के गैर-घोषणा करने वाले क्लाइंट की सेवा नहीं कर सकता, वह लौटाता है `-32021` और एक्सटेंशन का नाम देता है | **अवश्य** | `require_approval` ऑप्ट इन किए बिना | [क्षमता पर बातचीत][spec-negotiation] |
| `resultType` है `"task"` पर `CreateTaskResult` और किसी अन्य नतीजे पर कभी नहीं | **अवश्य**, **कदापि नहीं करना चाहिए** | हैंडल में `"task"`. `tasks/*` नतीजों में `"complete"`. | [बहुरूपी नतीजे][spec-polymorphic] |
| सर्वर लौटाता है `CreateTaskResult` केवल टास्क टिकाऊ रूप से बनाए जाने के बाद | **कदापि नहीं करना चाहिए** | हैंडल लौटाने से पहले SQLite इंसर्ट कमिट हो जाता है। | [टास्क निर्माण][spec-creation] |
| क्लाइंट इसका पालन करते हैं `pollIntervalMs`, जो टास्क के दौरान बदल सकता है | **चाहिए**, **कर सकते हैं** | `TaskClient.wait` नवीनतम अंतराल का उपयोग करता है: काम के दौरान 250 ms, इनपुट की प्रतीक्षा करते समय 1000 ms। | [टास्क पोलिंग][spec-polling] |
| क्लाइंट टास्क ID को सहेजते हैं ताकि रीस्टार्ट के बाद पोलिंग फिर शुरू हो सके | **चाहिए** | `save_handle` और `load_handle` | [टास्क पोलिंग][spec-polling] |
| के लिए `input_required`, `inputRequests` में हर लंबित अनुरोध शामिल है | **अवश्य** | `tasks/get` लौटाता है `approval-1` जब तक उसका जवाब न दिया जाए। | [टास्क पोलिंग][spec-polling] |
| क्लाइंट प्रत्येक `inputRequests` एंट्री को उसके समतुल्य स्वतंत्र अनुरोध की तरह मानते हैं | **अवश्य** | डिफ़ॉल्ट जवाब नीति, `decline_all`उन चीज़ों से इनकार करती है जिनकी किसी व्यक्ति ने समीक्षा नहीं की है। | [टास्क अपडेट अनुरोध][spec-update] |
| हर `inputRequests` कुंजी टास्क के पूरे जीवनकाल में अद्वितीय होती है | **अवश्य** | `approval-1` एक बार जारी किया जाता है। क्लाइंट हर कुंजी का जवाब एक बार देता है। | [टास्क अपडेट अनुरोध][spec-update] |
| एक सर्वर पुष्टि करता है `tasks/update` खाली परिणाम के साथ, और उन कुंजियों को अनदेखा करता है जो लंबित नहीं हैं | **MUST**, **SHOULD** | अज्ञात और दोहराई गई कुंजियों की पुष्टि की जाती है, लेकिन उनका कोई प्रभाव नहीं पड़ता। | [कार्य अपडेट अनुरोध][spec-update] |
| रद्द करने के लिए उपयोग होता है `tasks/cancel`, कभी नहीं `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [कार्य रद्द करना][spec-cancel] |
| रद्दीकरण की पुष्टि के बाद, स्थिति बनी रह सकती है `working` और ऐसी स्थिति में समाप्त हो सकती है जो इससे अलग हो `cancelled` | **MAY** | चल रहा कार्य अपने अगले चरण पर रुक जाता है। पूरा हुआ कार्य उसी स्थिति में रहता है `completed`. | [कार्य रद्द करना][spec-cancel] |
| `failed` किसी टूल परिणाम के लिए कभी उपयोग नहीं किया जाता, जिसमें `isError: true`हो। विफल कार्य में शामिल होता है `error`, और इसमें शामिल होना चाहिए `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | अस्वीकृत अनुमति का परिणाम होता है `completed` के साथ `isError`। रेंडरर की त्रुटि का परिणाम होता है `failed` के साथ `-32603`. | [कार्य निष्पादन त्रुटियाँ][spec-exec-errors] |
| Streamable HTTP पर, क्लाइंट सेट करता है `Mcp-Name` पर `params.taskId` के लिए `tasks/get`, `tasks/update`के लिए, और `tasks/cancel` | **MUST** | अनुरोध मॉडल सेट करते हैं `name_param = "taskId"`, इसलिए SDK हेडर भर देता है। | [रूटिंग हेडर][spec-routing] |
| अमान्य या अज्ञात `taskId` लौटाता है `-32602` | **MUST** के लिए `tasks/get`, **SHOULD** अपडेट और रद्दीकरण के लिए | तीनों विधियाँ लौटाती हैं `-32602` "Failed to retrieve task: Task not found"। | [प्रोटोकॉल त्रुटियाँ][spec-protocol-errors] |
| ऐसा क्लाइंट जो इसकी घोषणा नहीं करता और भेजता है `tasks/get`, `tasks/update`, या `tasks/cancel` पाता है `-32021` | **MUST** | `_load` SDK की कॉल करता है `require_client_extension`. | [प्रोटोकॉल त्रुटियाँ][spec-protocol-errors] |
| कार्य ID में इतनी पर्याप्त एंट्रॉपी होती है कि कोई तीसरा पक्ष उनका अनुमान नहीं लगा सकता | **MUST** | `secrets.token_urlsafe(32)` | [सुरक्षा संबंधी विचार][spec-security] |
| सर्वर हर कार्य अनुरोध को प्रमाणित और अधिकृत करता है | **MUST** | हर कार्य को उसके स्वामी के साथ संग्रहित किया जाता है और केवल उसी स्वामी के लिए लोड किया जाता है। | [सुरक्षा संबंधी विचार][spec-security] |
| TTL के बाद, सर्वर किसी कार्य को चिह्नित कर सकता है `failed` और उसे मिटा सकता है | **MAY** | लैब एक समय-सीमा समाप्त कार्य को मिटाता है और लौटाता है `-32602` "Task has expired"। | [कार्य पोलिंग][spec-polling] |
| HTTP पर, सर्वर ऐसे `Mcp-Name` हेडर को अस्वीकार करता है जो HTTP 400 के साथ बॉडी से मेल नहीं खाता और `-32020` | **MUST** (कोर) | `check_routing_header` | [Streamable HTTP सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### इस लैब में अभ्यास

ये विकल्प स्पेक की आवश्यकताएँ नहीं हैं। ये इंजीनियरिंग के ऐसे तरीके हैं जो
लैब को अधिक सुरक्षित या समझने में आसान बनाते हैं।

- **किसी दूसरे कॉलर के कार्य के लिए वही त्रुटि.** स्पेक में
  हर कार्य अनुरोध पर प्राधिकरण जाँच आवश्यक है, लेकिन यह निर्दिष्ट नहीं है कि
  गलत कॉलर के लिए कौन-सी त्रुटि दी जाए। लैब वही `-32602` "Task not found" त्रुटि लौटाता है जो
  गायब कार्य के लिए देता है, ताकि कॉलर यह पता न लगा सके कि किसी दूसरे व्यक्ति का कार्य
  मौजूद है या नहीं।
- **जिटर के साथ बैकऑफ़.** जब सर्वर कोई अंतराल सुझाता है, तो क्लाइंट
  इतनी देर और फिर अधिकतम 10% तक की यादृच्छिक जिटर अवधि प्रतीक्षा करता है, जिससे बहुत-से
  क्लाइंट के अनुरोधों का समय फैल जाता है। सुझाव न मिलने पर, प्रतीक्षा अवधि 1 सेकंड से बढ़कर अधिकतम 30
  सेकंड तक पहुँचती है।
- **`Mcp-Name` के लिए सत्यापन `tasks/*`.** कोर हेडर तालिका सूचीबद्ध करती है
  `Mcp-Name` केवल `tools/call`, `resources/read`के लिए, और `prompts/get`के लिए, और
  SDK केवल उन्हीं विधियों की जाँच करता है। चूँकि Tasks स्पेक क्लाइंट से
  भेजने की अपेक्षा करता है `Mcp-Name` रूटिंग के लिए, लैब कोर सर्वर सत्यापन
  नियम को `tasks/*` पर भी लागू करता है, ताकि राउटर और सर्वर में इस बात पर कभी असहमति न हो कि
  अनुरोध किस कार्य के लिए है।
- **सुस्त वर्कर.** सिम्युलेट की गई रिपोर्ट, घड़ी के आधार पर, हर बार
  कार्य लोड होने पर एक चरण आगे बढ़ती है। इससे परीक्षण नियतात्मक रहते हैं।
  वास्तविक सर्वर काम को बैकग्राउंड में या किसी क्यू पर चलाता है।
- **SQLite स्टोरेज.** यह साबित करने के लिए SQLite पर्याप्त है कि कार्य
  रीस्टार्ट के बाद भी बना रहता है। कई सर्वर इंस्टेंस वाले डिप्लॉयमेंट को साझा स्टोरेज की आवश्यकता होती है,
  या `Mcp-Name` के ज़रिए उस इंस्टेंस तक रूटिंग की, जिसके पास कार्य है।
- **stdio पर स्थानीय प्रिंसिपल.** stdio में प्रमाणीकरण नहीं होता, इसलिए हर
  stdio कार्य स्थानीय उपयोगकर्ता का होता है। HTTP पर, कार्य
  प्रमाणित कॉलर के होते हैं।
- **निश्चित डेमो टोकन.** HTTP परीक्षण स्वीकार करते हैं `alice-token` और
  `bob-token`। वास्तविक सर्वर, प्राधिकरण सर्वर द्वारा जारी किए गए टोकन
  का सत्यापन करता है।

> [!WARNING]
> कार्य ID इस बात का प्रमाण नहीं है कि कॉलर को कार्य देखने की अनुमति है। स्पेक
> सर्वर को अपने संग्रहित डेटा की स्थिति के लिए कार्य ID को बियरर टोकन मानने देता है, लेकिन
> फिर भी हर कार्य अनुरोध पर प्रमाणीकरण और प्राधिकरण जाँच आवश्यक है। हर कार्य को उस कॉलर से जोड़ें
> जिसने उसे बनाया है।

## सर्वर को समझें

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) एक एक्सटेंशन क्लास परिभाषित करता है।
`intercept_tool_call` SDK के सामान्य टूल हैंडलिंग से पहले चलता है, ताकि यह
परिणाम का रूप चुन सके:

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

`methods()` पंजीकृत करता है `tasks/get`, `tasks/update`, और `tasks/cancel` के रूप में
`MethodBinding` ऐसी ऑब्जेक्ट, जिन्हें SDK केवल प्रोटोकॉल संस्करण
2026-07-28 पर उपलब्ध कराता है। हर कार्य विधि इसी क्रम में कार्य लोड करती है:

1. जाँचें कि `Mcp-Name` से मेल खाता है `params.taskId` HTTP पर।
2. जाँचें कि इस अनुरोध ने एक्सटेंशन की घोषणा की है।
3. कार्य को केवल उसके स्वामी कॉलर के लिए लोड करें।
4. यदि कार्य की TTL अवधि समाप्त हो गई हो, तो उसे मिटाएँ और त्रुटि लौटाएँ।
5. सिम्युलेट किए गए काम को वर्तमान समय तक आगे बढ़ाएँ।

`tasks/cancel` केवल इरादे को दर्ज करता है। चल रहा कार्य अपने अगले
चरण की सीमा पर रुक जाता है। इनपुट की प्रतीक्षा कर रहे कार्य में कोई काम जारी नहीं होता, इसलिए उसे
तुरंत रद्द कर दिया जाता है। जो कार्य पहले ही समाप्त हो चुका है, वह अपनी अंतिम स्थिति बनाए रखता है।

लैब इसे लागू नहीं करता `tasks/result` या `tasks/list`। ये
पुराने प्रायोगिक Tasks API का हिस्सा हैं और इस एक्सटेंशन में मौजूद नहीं हैं।

## क्लाइंट को समझें

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) आपको कार्य इस्तेमाल करने के दो तरीके देता है।

- **पारदर्शी.** `TasksClientExtension` एक्सटेंशन की घोषणा करता है और
  परिणामों का दावा करता है `resultType: "task"`. `Client.call_tool` फिर आपके लिए कार्य को पोल करता है
  और अंतिम `CallToolResult`लौटाता है, इसलिए आपका कोड वैसा ही दिखता है
  जैसा उस कॉल का, जिसमें कार्य का इस्तेमाल नहीं हुआ।
- **स्पष्ट.** `session.call_tool(..., allow_claimed=True)` कच्चा
  हैंडल लौटाता है। इसे सहेजें और बाद में इसे पास करें `TaskClient.wait`को, जो पोल करता है,
  हर इनपुट अनुरोध का एक बार जवाब देता है और अंतिम स्थिति लौटाता है।

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` किसी अंतिम कार्य को उस चीज़ में बदलता है जो `tools/call` होता
लौटाया। यह `MCPError` के लिए `failed` और `TaskCancelledError` के लिए
`cancelled`.

> [!NOTE]
> डेमो इनपुट अनुरोध को अपने-आप स्वीकृत करता है, ताकि यह आपके बिना चल सके।
> वास्तविक होस्ट में, एलिसिटेशन किसी व्यक्ति को दिखाएँ, ठीक वैसे ही जैसे आप
> सीधे `elicitation/create` अनुरोध के साथ करते। कोई कार्य अधिक भरोसेमंद चैनल नहीं है।

## व्यवहार सत्यापित करें

से [`solution/python`](solution/python/README.md), 21 परीक्षण चलाएँ
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

अधिकांश परीक्षण एक नकारात्मक स्थिति भी जाँचते हैं, ताकि व्यवहार बिगड़ने पर वे सही कारण से विफल हों।
।

| परीक्षण | यह क्या साबित करता है |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ऑप्ट-इन के बिना, कॉल पूरा परिणाम लौटाता है और कार्य स्टोर खाली रहता है। ऑप्ट-इन के साथ वही कॉल एक कार्य बनाता है। |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, और `tasks/cancel` ऐसे क्लाइंट से जो इसकी घोषणा नहीं करता, लौटाते हैं `-32021` और एक्सटेंशन का नाम बताते हैं। अस्वीकृत रद्दीकरण का कोई प्रभाव नहीं पड़ता। |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ऐसी कॉल, जो कार्य के बिना नहीं चल सकती, अस्वीकार कर दी जाती है और कोई कार्य नहीं बनाया जाता। |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` एक्सटेंशन को 2026-07-28 पर विज्ञापित करता है। बिना प्रीफ़िक्स वाले पहचानकर्ता को अस्वीकार किया जाता है। |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ऑप्ट-इन करने वाले क्लाइंट को तुरंत परिणाम मिलता है `word_count` से और कार्य मिलता है `generate_report`से। अमान्य तर्क टूल त्रुटि लौटाते हैं, कार्य नहीं। |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` किसी कार्य का अंतिम परिणाम लौटाता है। |
| `test_task_survives_client_and_server_restart` | उसी SQLite फ़ाइल पर नया सर्वर और नया क्लाइंट सहेजे गए हैंडल को फिर से शुरू करके पूरा करते हैं। सहेजे गए हैंडल में कोई स्वामी नहीं होता। खाली स्टोर "Task not found" लौटाता है। |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | जिटर बंद करके और नकली घड़ी का उपयोग करने पर, क्लाइंट सुझाए गए अंतरालों के लिए ठीक उतनी ही प्रतीक्षा करता है (इनपुट की प्रतीक्षा करते समय पहले 250 ms, फिर 1000 ms)। हर `tasks/*` अनुरोध में उसका कार्य ID होता है `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | अभ्यास: जिटर केवल प्रतीक्षा समय बढ़ाता है और 10% से कम रहता है। कोई सुझाव न होने पर, विलंब दोगुना होकर अधिकतम 30 सेकंड तक बढ़ता है। |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | गलत या अनुपस्थित `Mcp-Name` HTTP 400 लौटाता है और `-32020`। सही मान कार्य लौटाता है। |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` जवाब देता है `approval-1`, और कार्य फिर शुरू होकर पूरा हो जाता है। अज्ञात और दोहराई गई कुंजियों को अनदेखा किया जाता है। |
| `test_declined_input_completes_with_tool_error_not_failed` | अस्वीकृत अनुमति का परिणाम होता है `completed` के साथ `isError: true`, न कि `failed`. |
| `test_completed_task_carries_the_tool_result` | पूरा हुआ कार्य टूल परिणाम रखता है। चल रहे कार्य का परिणाम अभी उपलब्ध नहीं है। |
| `test_failed_task_carries_the_json_rpc_error` | विफल कार्य में यह शामिल होता है `-32603` और स्थिति संदेश। `final_result` इसे उठाता है। |
| `test_cancel_is_intent_and_task_stops_at_next_step` | रद्दीकरण की पुष्टि के बाद, कार्य अब भी `working`है। यह `cancelled` अपने अगले चरण के बाद ही होता है। |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | समाप्त कार्य को रद्द करने पर वह `completed`रहता है। इनपुट की प्रतीक्षा कर रहा कार्य तुरंत रद्द कर दिया जाता है। |
| `test_different_principal_is_denied_the_handle` | सही कार्य ID वाला कोई दूसरा कॉलर, तीनों कार्य विधियों से "Task not found" पाता है। स्वामी का कार्य फिर भी पूरा हो जाता है। |
| `test_unknown_and_expired_task_ids_are_invalid_params` | अज्ञात और समय-सीमा समाप्त कार्य ID लौटाते हैं `-32602`, और समय-सीमा समाप्त कार्य मिटा दिया जाता है। |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | कमिट किए गए ट्रेस ने हर अनुरोध पर 2026-07-28 भेजा। डाउनग्रेड किया गया संस्करण या अनुपस्थित `Mcp-Name` पता चल जाता है। |
| `test_fresh_capture_matches_the_committed_trace` | एक नया कैप्चर कमिट किए गए ट्रेस से मेल खाता है। |
| `test_documented_client_resumes_in_new_processes` | `client.py` वास्तविक सबप्रोसेस में चलता है, पहले दिखाई गई रिपोर्ट प्रिंट करता है और अपनी स्थिति डायरेक्टरी हटा देता है। |

## समस्या निवारण

| लक्षण | कारण और समाधान |
| --- | --- |
| `-32021` "Client did not declare required extension" | अनुरोध ने घोषणा नहीं की `io.modelcontextprotocol/tasks`। पास करें `extensions=[TasksClientExtension()]` को `Client`। घोषणा हर अनुरोध के लिए अलग होती है, इसलिए हर कार्य अनुरोध में इसे शामिल करना होगा। |
| `-32602` "Failed to retrieve task: Task not found" | ID गलत है, कार्य किसी दूसरे कॉलर का है, या सर्वर किसी अलग `--db` फ़ाइल के साथ शुरू किया गया था। |
| `-32602` "Failed to retrieve task: Task has expired" | कार्य की 15-मिनट वाली TTL अवधि समाप्त हो गई। नया कार्य शुरू करें। |
| HTTP 400 के साथ `-32020` | `Mcp-Name` मेल नहीं खाता `params.taskId`। कार्य अनुरोध मॉडल `client.py`से भेजें, जो आपके लिए हेडर सेट करते हैं। |
| `UnexpectedClaimedResult` | आपने कॉल किया `session.call_tool` कार्य परिणाम पर, लेकिन उसमें `allow_claimed=True`नहीं है। उपयोग करें `Client.call_tool`, या पास करें `allow_claimed=True` और हैंडल को स्वयं सँभालें। |
| `test_fresh_capture_matches_the_committed_trace` SDK अपग्रेड के बाद विफल होता है | ट्रेस में SDK का क्लाइंट नाम और संस्करण दर्ज होता है। इसे इस कमांड से फिर से जनरेट करें `python -W error wire_trace.py` और diff की समीक्षा करें। |

## यह किन चीज़ों की जगह लेता है

2025-11-25 के विनिर्देश में एक प्रायोगिक
[Tasks यूटिलिटी](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
कोर प्रोटोकॉल में थी। इसमें एक `task` अनुरोध पैरामीटर और एक ब्लॉक करने वाली
`tasks/result` विधि थी, और `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ने
Tasks को इस एक्सटेंशन में स्थानांतरित किया और डिज़ाइन बदल दिया:

- सर्वर हर अनुरोध पर तय करता है कि टास्क लौटाना है या नहीं। क्लाइंट केवल यह
  घोषित करता है कि वह टास्क संभाल सकता है।
- `tasks/get` अंतिम परिणाम inline लौटाता है, इसलिए उपलब्ध नहीं है `tasks/result`.
- नहीं है `tasks/list`, इसलिए एक कॉलर दूसरे कॉलर के
  टास्क का पता नहीं लगा सकता।
- बीच में दिए जाने वाले इनपुट के लिए `inputRequests` और `tasks/update`का उपयोग होता है, जिनके आकार
  कई राउंड-ट्रिप वाले अनुरोधों जैसे ही हैं।

यह एक्सटेंशन वायर-संगत नहीं है। पुराने
उदाहरणों को `tasks/result` या `tasks/list` वर्तमान इम्प्लीमेंटेशन में शामिल न करें। इस लैब का सर्वर दोनों विधियों के लिए
लौटाता है `-32601` Method
not found।

यह लैब,
[उन्नत प्रोटोकॉल सुविधाएँ](../mcp-protocol-features/README.md#logging-and-extensions),
में दिए गए Tasks पैराग्राफ़ का व्यावहारिक अगला चरण है, जिसमें जान-बूझकर Tasks का उल्लेख नहीं किया गया है। अन्य Beta एक्सटेंशन के लिए देखें
[Beta एक्सटेंशन](../mcp-beta-extensions/README.md).

## सीमाएँ

इन हिस्सों को आज़माया नहीं गया। इन्हें **असत्यापित**.

- अन्य भाषाएँ। यहाँ केवल Python समाधान का दस्तावेज़ दिया गया है।
- वास्तविक OAuth, TLS और नेटवर्क लिसनर। HTTP परीक्षणों में इन-मेमोरी
  ASGI ट्रांसपोर्ट और तय डेमो टोकन इस्तेमाल किए गए हैं।
- `notifications/tasks` के माध्यम से `subscriptions/listen`. कोई सर्वर **ऐसा कर सकता है कि** वह पुश करे
  इस तरह टास्क की स्थिति, लेकिन यह लैब केवल polling करती है।
- ऐसे क्लाइंटों पर सर्वर-साइड दर-सीमा लागू करना जो इससे तेज़ polling करते हैं
  `pollIntervalMs`.
- मार्ग-निर्धारण `Mcp-Name` कई सर्वर इंस्टेंस में।
- इन `-32601` के जवाबों `tasks/result` और `tasks/list` को जाँचा गया
  एक मैन्युअल अनुरोध से, किसी परीक्षण से नहीं।

## स्रोत-उत्पत्ति

- [Tasks एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/tasks/overview)
  और [एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/overview),
  जिसमें Beta चरण बताया गया है। चरणों की परिभाषा दी गई है
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks विनिर्देश और स्कीमा, जो इस `modelcontextprotocol/ext-tasks`
  कमिट `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  और
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks एक्सटेंशन](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  और [SEP-2133: एक्सटेंशन](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 के पृष्ठ:
  [एक्सटेंशन नेगोशिएशन](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [त्रुटि कोड](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  और [Streamable HTTP सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (इंस्टॉल किए गए व्हील): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` हैंडलिंग),
  `mcp/server/request_state.py` (`authenticated_principal`), और
  `mcp_types/_types.py` (केवल 2025-11-25 वाले टास्क प्रकार).

पर लौटें [मॉड्यूल की सीखने की राह](../README.md#lessons-and-sample-projects).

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