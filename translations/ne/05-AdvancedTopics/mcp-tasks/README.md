# Tasks एक्स्टेन्सन: promise होइन, task फर्काउनुहोस्

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

केही tool call हरू पूरा हुन client ले कुर्नुपर्नेभन्दा बढी समय लाग्छ। Tasks
एक्स्टेन्सनमार्फत, server ले `tools/call` को सट्टा task handle सहित जवाफ दिन सक्छ
नतिजा। तपाईंको client ले त्यो handle सुरक्षित गर्छ, विच्छेद गर्छ र पछि फेरि सोध्छ।
यो पुनः सुरु भएपछि पनि सोध्न सक्छ।

Task लाई सामान राख्ने ठाउँको टिकटजस्तै सम्झनुहोस्। तपाईंले आफ्नो कोट दिनुहुन्छ र
काउन्टरमा पर्खनुको सट्टा टिकट पाउनुहुन्छ। तपाईं जान सक्नुहुन्छ, पछि केवल
टिकट लिएर फर्कन सक्नुहुन्छ र आफ्नो कोट तयार छ कि छैन भनेर सोध्न सक्नुहुन्छ। तर टिकटले
त्यो कोट तपाईंको हो भन्ने प्रमाणित गर्दैन, त्यसैले कर्मचारीले अझै तपाईं को हुनुहुन्छ भनेर जाँच गर्छ।

> [!IMPORTANT]
> Tasks आधिकारिक MCP **एक्स्टेन्सन**, हो, मूल प्रोटोकलको भाग होइन।
> [एक्स्टेन्सनहरूको अवलोकन](https://modelcontextprotocol.io/extensions/overview)
> यसलाई **Beta**, Core तर्फ अघि बढिरहेको रूपमा (सूचीबद्ध गर्छ; 2026-12-04 मा जाँच गर्दा, पृष्ठले
> त्यस चरणको मिति दिएको)थिएन। Client र server ले यसलाई वार्ता गरेर सहमति भएपछि मात्र प्रयोग गर्छन्।
> Python SDK 2.3.0 मा Tasks को अन्तर्निर्मित कार्यान्वयन छैन।
> यसमा पुराना 2025-11-25 का प्रयोगात्मक task प्रकारहरू मात्र छन्। यो प्रयोगशालाले
> SDK का एक्स्टेन्सन
> हुकहरू प्रयोग गरेर एक्स्टेन्सनको wire contract आफैँ `Extension` र `MethodBinding` server मा, तथा `ClientExtension`
> र `ResultClaim` client मा कार्यान्वयन गर्छ।

## सिकाइका उद्देश्यहरू

- प्रत्येक request का लागि `io.modelcontextprotocol/tasks` मा सहभागी हुनुहोस् र देखाउनुहोस् कि
  server ले सहभागी नभएको client का लागि कहिल्यै Tasks प्रयोग गर्दैन।
- एउटै tool बाट आउने दुवै नतिजा स्वरूपहरू सम्हाल्नुहोस्: तत्काल `CallToolResult` नतिजा
  र `CreateTaskResult` सहितको `resultType: "task"`.
- task handle सुरक्षित गर्नुहोस्, client र server पुनः सुरु गर्नुहोस्, अनि उही
  handle लाई `tasks/get`.
- Server ले सुझाएको `pollIntervalMs`को सम्मान गर्नुहोस्, र server ले सुझाव नदिएमा jitter सहितको backoff
  प्रयोग गर्नुहोस्।
- Task बीचमै हुँदा आएको input अनुरोधको जवाफ `tasks/update`.
- दिनुहोस्। अन्तिम नतिजा र त्रुटिहरू पढ्नुहोस्, र `tasks/cancel` लाई अनुरोध
  को रूपमा लिनुहोस्, ग्यारेन्टीको रूपमा होइन।
- अर्को caller लाई task handle अस्वीकार गर्नुहोस्।
- Tasks मा मात्र नभई कुनै पनि
  एक्स्टेन्सनमा SEP-2133 का सामान्य एक्स्टेन्सन वार्ताका नियमहरू लागू गर्नुहोस्।

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [stateless requests](../../03-GettingStarted/17-stateless-core/README.md),
[multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md),
र [advanced protocol features](../mcp-protocol-features/README.md)।
multi round-trip पाठले `inputRequests` र `inputResponses`बारे बताउँछ, जुन
Tasks ले पुनः प्रयोग गर्छ।

| भाषा | Runtime | निश्चित गरिएको SDK | निर्देशनहरू |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |

क्लाउड स्रोत वा model प्रमाणपत्र आवश्यक छैन। डेमोले
stdio transport प्रयोग गर्छ। परीक्षणहरूले दुई डेमो caller सहित, memory मा, Streamable HTTP मार्फत पनि server चलाउँछन्।
करिब ६० देखि ७५ मिनेट छुट्याउनुहोस्।

## Task कहिले प्रयोग गर्ने जान्नुहोस्

MCP का धेरै सुविधाले “यसमा केही समय लाग्छ” भन्ने अवस्थासँग काम गर्छन्। तिनले फरक
प्रश्नहरूको जवाफ दिन्छन्।

| प्रणाली | यसले दिने जवाफ | यो कति समय रहन्छ |
| --- | --- | --- |
| Progress notifications | “यो request कस्तो हुँदैछ?” | Request को response stream खुला रहँदासम्म मात्र। हेर्नुहोस् [advanced protocol features](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subscriptions | “Catalog परिवर्तन हुँदा मलाई खबर गर्नुहोस्।” | एउटा `subscriptions/listen` stream खुला रहँदासम्म मात्र। हेर्नुहोस् [subscriptions](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “म पछि फेरि सोध्नेछु।” | Server ले task को अवस्था राख्छ, त्यसैले यसको TTL समाप्त नहुँदासम्म विच्छेद भए पनि यो कायम रहन्छ। |
| Idempotency key वा operation key | “के तपाईंले यो काम पहिल्यै गर्नुभयो?” | तपाईंको application ले यसलाई भण्डारण गरेसम्म। यो application design को निर्णय हो, MCP सुविधा होइन। |

Idempotency key ले दोहोर्‍याइएको call बाट side effect पुनः हुन दिँदैन। Tool ले text का रूपमा फर्काएको job
ID भनेको सामान्य नतिजाभित्रको सामग्री मात्र हो। दुवै
अवस्थामा, सामान्य MCP client ले नतिजा poll गर्न सक्दैन र server ले कहिल्यै
फर्काउँदैन `resultType: "task"`। Tasks मा भने प्रोटोकलले नै
handle, polling विधि, input आदानप्रदान र अन्तिम अवस्थाहरू परिभाषित गर्छ, त्यसैले
एक्स्टेन्सन समर्थन गर्ने कुनै पनि client ले task पछ्याउन सक्छ।

## एक्स्टेन्सनमा सहमति गर्नुहोस्

तपाईंले जुनसुकै एक्स्टेन्सन प्रयोग गरे पनि त्यसमा उही नियम लागू हुन्छ।
[Versioning पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
मा भनिएको छ:

- एक्स्टेन्सनका पहिचानकर्ताहरू **अनिवार्य रूपमा** यी `_meta` key नामकरण नियम पालना गर्नुपर्छ, जसमा
  अनिवार्य prefix हुन्छ। जस्तै, `tasks` एक्लै भएको पहिचानकर्ता मान्य हुँदैन।
- एउटा पक्षले एक्स्टेन्सन समर्थन गर्छ तर अर्कोले गर्दैन भने, समर्थन गर्ने
  पक्ष **अनिवार्य रूपमा** मूल प्रोटोकलको व्यवहारमा फर्कनुपर्छ वा
  उपयुक्त त्रुटिसहित request अस्वीकार गर्नुपर्छ।
- एक्स्टेन्सनहरूले **गर्नु उचित हुन्छ** आफूले अपेक्षा गरेको fallback व्यवहार दस्तावेजीकरण।

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ले थप भन्छ कि
vendor prefix **हुनु उचित हुन्छ** उल्टो domain name, जस्तै
`io.modelcontextprotocol` वा `com.example`। आधिकारिक एक्स्टेन्सनहरूले
`io.modelcontextprotocol` prefix प्रयोग गर्छन्।

2026-07-28 मा handshake हुँदैन, त्यसैले प्रत्येक request मा वार्ता हुन्छ।
Client ले request को `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

मा एक्स्टेन्सन घोषणा गर्छ। Server ले उही पहिचानकर्ता `capabilities.extensions` अन्तर्गत
आफ्नो `server/discover` नतिजामा घोषणा गर्छ। मान `{}` को अर्थ “समर्थित, कुनै सेटिङ छैन” हो।

यो प्रयोगशालाले fallback यसरी दस्तावेजीकरण गर्छ:

| Client ले Tasks घोषणा नगरी call गर्छ... | Server... | कारण |
| --- | --- | --- |
| `generate_report` | रिपोर्ट synchronous रूपमा चलाउँछ र सामान्य पूर्ण नतिजा फर्काउँछ। | मूल व्यवहारमा फर्कन सकिने भएकाले server सहज रूपमा वैकल्पिक व्यवहार गर्छ। |
| `generate_report` सहित `require_approval: true` | त्रुटि फर्काउँछ `-32021` सहित `data.requiredCapabilities.extensions`. | बीचमै स्वीकृति आवश्यक पर्न task चाहिने भएकाले server ले request अस्वीकार गर्नुपर्छ। |
| `tasks/get`, `tasks/update`वा `tasks/cancel` | त्रुटि फर्काउँछ `-32021`. | Tasks specification ले एक्स्टेन्सन घोषणा नगरेका client का लागि यही आवश्यक ठहर गर्छ। |

SDK ले prefix नियम पनि लागू गर्छ। `Extension` को subclass परिभाषित गर्दा
prefix नभएको पहिचानकर्ताले `TypeError` Python ले
class पढ्नेबित्तिकै त्रुटि दिन्छ।

## Task कसरी काम गर्छ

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

Task सधैँ पाँच अवस्थामध्ये एउटामा हुन्छ।

| अवस्था | अन्तिम | यसमा `tasks/get` समावेश हुन्छ |
| --- | --- | --- |
| `working` | होइन | `pollIntervalMs` server ले एउटा सुझाएको खण्डमा |
| `input_required` | होइन | `inputRequests`, सबै बाँकी अनुरोधहरू राखेर |
| `completed` | हो | `result`, task सुरु गर्ने मूल request को नतिजा, चाहे त्यसमा `isError: true` |
| `failed` | हो | `error`, task अन्त्य गर्ने JSON-RPC त्रुटि |
| `cancelled` | हो | थप केही छैन |

## प्रयोगशाला चलाउनुहोस्

सेटअप गर्नुहोस् [Python समाधान](solution/python/README.md), त्यसपछि यहाँबाट यो चलाउनुहोस्
`solution/python`:

```powershell
python -W error client.py
```

Client ले stdio मार्फत तीनवटा छुट्टाछुट्टै server प्रक्रिया सुरु गर्छ। तीनैवटाले
एउटै SQLite फाइल प्रयोग गर्छन्। तपाईंले यस्तो नतिजा देख्नुहुन्छ:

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

| नतिजा | यसले के देखाउँछ |
| --- | --- |
| `protocolVersion` | Client र server ले 2026-07-28 प्रयोग गरे। |
| `withoutExtension` | सहभागी नभई गरिएको उही tool call ले सामान्य नतिजा फर्कायो। कुनै task सिर्जना भएन। |
| `approvalWithoutExtension` | Task बिना पूरा हुन नसक्ने call अस्वीकार गरियो; `-32021`. |
| `handle` | सहभागी भएपछि server ले task handle फर्कायो। Client ले त्यो सुरक्षित गरेर विच्छेद गर्‍यो। |
| `input requested` | नयाँ client ले नयाँ server प्रक्रियासँग कुरा गर्दा सुरक्षित गरिएको handle poll गर्‍यो र task लाई स्वीकृति चाहिएको थाहा पायो। |
| `resumed` | स्वीकृतिपछि task उही रिपोर्ट पाठसहित पूरा भयो। |

### Wire trace पढ्नुहोस्

Streamable HTTP मार्फत चलाइएको run यहाँ सुरक्षित छ
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
यसमा आठवटा आदानप्रदान देखिन्छन्: `server/discover`, एउटा `tools/call` जसले
task फर्काउँछ, चारवटा `tasks/get` poll, एउटा `tasks/update`र अन्तिम `tasks/get`.
हरेक request मा `io.modelcontextprotocol/protocolVersion: 2026-07-28`
भित्र `_meta`हुन्छ। Task ID हरूलाई `<taskId>`ले प्रतिस्थापन गरिएको छ। यहाँ input पर्खिरहेको task भेट्ने poll छ:
input पर्खिरहेको task:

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

यस अंशमा केही field हरू समावेश छैनन्, जस्तै `createdAt`, `ttlMs`,
elicitation को `requestedSchema`र server को `_meta`। ध्यान दिनुहोस्,
`tasks/get` नतिजाले `resultType: "complete"`प्रयोग गर्छ। केवल `CreateTaskResult`
बाट आएको `tools/call` ले `"task"`.

पुष्टि गरिएको trace जाँच्न, यो चलाउनुहोस् `python -W error wire_trace.py --check`
बाट `solution/python`.

## नियमहरू जान्नुहोस्

यी नियमहरू
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
बाट आएका हुन्, तालिकाले अन्यथा भनेको बाहेक। मुख्य शब्दहरू specification सँग ठ्याक्कै मेल खान्छन्।

| नियम | मुख्य शब्द | प्रयोगशालामा देखिने ठाउँ | स्रोत |
| --- | --- | --- | --- |
| Server ले `CreateTaskResult` त्यो request मा एक्स्टेन्सन समावेश नगरेको client लाई फर्काउँछ | **गर्नु हुँदैन** | `intercept_tool_call` पहिले request मा घोषणा गरिएका एक्स्टेन्सन जाँच्छ। | [क्षमता वार्ता][spec-negotiation] |
| Server ले `CreateTaskResult` आफ्नो विवेकअनुसार, प्रत्येक request का लागि फर्काउँछ | **सक्छ** | `word_count` सधैँ तुरुन्त जवाफ दिन्छ। `generate_report` task फर्काउँछ। | [क्षमता वार्ता][spec-negotiation] |
| घोषणा गर्ने client दुवैमध्ये कुनै पनि सम्हाल्न तयार हुन्छ `CallToolResult` वा `CreateTaskResult` | **अनिवार्य रूपमा** | `TasksClientExtension` दाबी गर्छ `resultType: "task"`. | [क्षमता वार्ता][spec-negotiation] |
| घोषणा नगर्ने client लाई task बिना सेवा दिन नसक्ने server ले `-32021` फर्काउँछ र एक्स्टेन्सनको नाम दिन्छ | **अनिवार्य रूपमा** | `require_approval` सहभागिता नगरी | [क्षमता वार्ता][spec-negotiation] |
| `resultType` हुन्छ `"task"` मा `CreateTaskResult` र अरू कुनै नतिजामा कहिल्यै हुँदैन | **अनिवार्य रूपमा**, **गर्नु हुँदैन** | Handle ले `"task"`. `tasks/*` नतिजाले `"complete"`. | [बहुरूपी नतिजाहरू][spec-polymorphic] |
| Server ले `CreateTaskResult` task स्थायी रूपमा सिर्जना भएपछि मात्र | **गर्नु हुँदैन** | Handle फर्काउनुअघि SQLite insert commit हुन्छ। | [Task सिर्जना][spec-creation] |
| Client ले सम्मान गर्छन् `pollIntervalMs`लाई, जुन task चलिरहँदा परिवर्तन हुन सक्छ | **गर्नु उचित हुन्छ**, **सक्छ** | `TaskClient.wait` नवीनतम अन्तराल प्रयोग गर्छ: काम भइरहेको बेला 250 ms, input पर्खँदा 1000 ms। | [Task polling][spec-polling] |
| पुनः सुरु भएपछि polling जारी राख्न client ले task ID सुरक्षित गर्छन् | **गर्नु उचित हुन्छ** | `save_handle` र `load_handle` | [Task polling][spec-polling] |
| का लागि `input_required`, `inputRequests` मा सबै बाँकी अनुरोधहरू समावेश हुन्छन् | **अनिवार्य रूपमा** | `tasks/get` फर्काउँछ `approval-1` जवाफ नदिइएसम्म। | [Task polling][spec-polling] |
| Client ले प्रत्येक `inputRequests` प्रविष्टिलाई सोही अनुरूपको छुट्टै request सरह लिन्छन् | **अनिवार्य रूपमा** | पूर्वनिर्धारित जवाफ नीति, `decline_all`ले व्यक्तिले समीक्षा नगरेको कुनै पनि कुरा अस्वीकार गर्छ। | [Task अद्यावधिक अनुरोधहरू][spec-update] |
| प्रत्येक `inputRequests` key task को अवधिभर अद्वितीय हुन्छ | **अनिवार्य रूपमा** | `approval-1` एकपटक जारी गरिन्छ। Client ले प्रत्येक key को जवाफ एकपटक दिन्छ। | [Task अद्यावधिक अनुरोधहरू][spec-update] |
| सर्भरले स्वीकार गर्छ `tasks/update` खाली नतिजासहित, र बाँकी नरहेका कुञ्जीहरूलाई बेवास्ता गर्छ | **अनिवार्य रूपमा**, **गर्नुपर्छ** | अज्ञात र दोहोरिएका कुञ्जीहरू स्वीकार गरिन्छन्, तर तिनले कुनै प्रभाव पार्दैनन्। | [कार्य अद्यावधिक अनुरोधहरू][spec-update] |
| रद्द गर्दा `tasks/cancel`कहिल्यै होइन `notifications/cancelled` | **गर्नु हुँदैन** | `TaskClient.cancel` | [कार्य रद्द][spec-cancel] |
| रद्द स्वीकृत भएपछि, स्थिति `working` मैदानमा रहन सक्छ र `cancelled` | **हुन सक्छ** | चलिरहेको कार्य अर्को चरणमा रोकिन्छ। पूरा भएको कार्य `completed`. | [कार्य रद्द][spec-cancel] |
| `failed` लाई उपकरण नतिजाका लागि कहिल्यै प्रयोग गरिँदैन, जसमा `isError: true`समावेश हुन्छ। असफल कार्यमा `error`समावेश हुन्छ, र यसमा `statusMessage` | **गर्नु हुँदैन**, **अनिवार्य रूपमा**, **गर्नुपर्छ** | अस्वीकृत स्वीकृति अनुरोध `completed` सहित `isError`रेन्डरर त्रुटि भनेको `failed` सहित `-32603`. | [कार्य कार्यान्वयन त्रुटिहरू][spec-exec-errors] |
| Streamable HTTP मा, क्लाइन्टले `Mcp-Name` मा सेट गर्छ `params.taskId` का लागि `tasks/get`, `tasks/update`र `tasks/cancel` | **अनिवार्य रूपमा** | अनुरोध मोडेलहरूले `name_param = "taskId"`सेट गर्छन्, त्यसैले SDK ले हेडर भर्छ। | [रुटिङ हेडरहरू][spec-routing] |
| अमान्य वा अज्ञात `taskId` फिर्ता गर्छ `-32602` | **अनिवार्य रूपमा** का लागि `tasks/get`, **गर्नुपर्छ** अद्यावधिक र रद्दका लागि | तीनै विधिले `-32602` "कार्य पुनःप्राप्त गर्न असफल: कार्य फेला परेन"। | [प्रोटोकल त्रुटिहरू][spec-protocol-errors] |
| घोषणा नगर्ने क्लाइन्टले `tasks/get`, `tasks/update`वा `tasks/cancel` पठाउँदा `-32021` | **अनिवार्य रूपमा** | `_load` SDK को `require_client_extension`. | [प्रोटोकल त्रुटिहरू][spec-protocol-errors] |
| कार्य ID मा तेस्रो पक्षले अनुमान गर्न नसक्ने पर्याप्त एन्ट्रोपी हुन्छ | **अनिवार्य रूपमा** | `secrets.token_urlsafe(32)` | [सुरक्षा विचारहरू][spec-security] |
| सर्भरले हरेक कार्य अनुरोधको प्रमाणीकरण र प्राधिकरण गर्छ | **अनिवार्य रूपमा** | हरेक कार्य यसको मालिकसहित भण्डारण गरिन्छ र त्यही मालिकका लागि मात्र लोड गरिन्छ। | [सुरक्षा विचारहरू][spec-security] |
| TTL पछि, सर्भरले कार्यलाई `failed` चिन्ह लगाएर मेटाउन सक्छ | **हुन सक्छ** | ल्याबले म्याद गुज्रिएको कार्य मेटाउँछ र `-32602` "कार्यको म्याद सकिएको छ" फिर्ता गर्छ। | [कार्य पोलिङ][spec-polling] |
| HTTP मा, सर्भरले यस्तो `Mcp-Name` हेडर अस्वीकार गर्छ जुन अनुरोधको मुख्य भागसँग मेल खाँदैन; HTTP 400 र `-32020` | **अनिवार्य रूपमा** (कोर) | `check_routing_header` | [Streamable HTTP सर्भर प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### यस ल्याबको अभ्यास

यी छनोटहरू स्पेसिफिकेसनका आवश्यकताहरू होइनन्। यी इन्जिनियरिङ अभ्यास हुन्, जसले
ल्याबलाई सुरक्षित वा अनुसरण गर्न सजिलो बनाउँछन्।

- **अर्को प्रयोगकर्ताको कार्यका लागि उही त्रुटि.** स्पेसिफिकेसनले हरेक कार्य अनुरोधमा
  प्राधिकरण जाँच आवश्यक गर्छ, तर गलत प्रयोगकर्ताका लागि त्रुटि परिभाषित गर्दैन। ल्याबले
  एउटै `-32602` त्रुटि फिर्ता गर्छ, जुन
  हराएको कार्यका लागि प्रयोग गरिन्छ, त्यसैले अनुरोधकर्ताले अरू कसैको कार्य
  अस्तित्वमा छ कि छैन भन्ने थाहा पाउन सक्दैन।
- **जिटर सहितको ब्याकअफ.** सर्भरले अन्तराल सुझाउँदा, क्लाइन्टले
  त्यति समय र थप बढीमा १०% अनियमित जिटर पर्खन्छ, जसले धेरै
  क्लाइन्टका अनुरोधहरू फैलाउँछ। सुझाव नदिइएमा, ब्याकअफ १ सेकेन्डबाट सुरु भएर बढीमा ३०
  सेकेन्डसम्म पुग्छ।
- **`Mcp-Name` का लागि प्रमाणीकरण `tasks/*`.** कोर हेडर तालिकाले
  `Mcp-Name` का लागि मात्र सूचीबद्ध गर्छ `tools/call`, `resources/read`, र `prompts/get`, र
  SDK ले ती विधिहरू मात्र जाँच्छ। Tasks स्पेसिफिकेसनले क्लाइन्टहरूलाई
  पठाउन `Mcp-Name` रुटिङका लागि आवश्यक गर्ने भएकाले, ल्याबले कोर सर्भर प्रमाणीकरणको
  नियम `tasks/*` मा पनि लागू गर्छ, ताकि राउटर र सर्भरले
  अनुरोध कुन कार्यका लागि हो भन्नेबारे कहिल्यै असहमति नहोस्।
- **ढिलो काम गर्ने वर्कर.** अनुकरण गरिएको प्रतिवेदनमा, घडीका आधारमा, हरेक पटक
  कार्य लोड हुँदा एक चरण अघि बढ्छ। यसले परीक्षणहरूलाई नियतात्मक बनाउँछ।
  वास्तविक सर्भरले काम पृष्ठभूमिमा वा कतारमा चलाउँछ।
- **SQLite भण्डारण.** कार्य पुनःसुरु भएपछि पनि कायम रहन्छ भन्ने प्रमाणित गर्न SQLite पर्याप्त छ।
  धेरै सर्भर इन्स्ट्यान्स भएको परिनियोजनलाई साझा भण्डारण
  वा कार्य भएको इन्स्ट्यान्समा `Mcp-Name` रुटिङ आवश्यक हुन्छ।
- **stdio मा स्थानीय प्रिन्सिपल.** stdio मा प्रमाणीकरण हुँदैन, त्यसैले हरेक
  stdio कार्य स्थानीय प्रयोगकर्ताकै हुन्छ। HTTP मा, कार्यहरू
  प्रमाणीकृत अनुरोधकर्ताकै हुन्छन्।
- **स्थिर डेमो टोकनहरू.** HTTP परीक्षणहरूले `alice-token` र
  `bob-token`स्वीकार गर्छन्। वास्तविक सर्भरले प्राधिकरण सर्भरले
  जारी गरेका टोकनहरू प्रमाणीकरण गर्छ।

> [!WARNING]
> कार्य ID हुनु भनेको अनुरोधकर्तालाई कार्य हेर्ने अनुमति छ भन्ने प्रमाण होइन। स्पेसिफिकेसनले
> सर्भरलाई आफ्नै भण्डारित अवस्थाका लागि कार्य ID लाई bearer token मान्न दिन्छ, तर
> तैपनि हरेक कार्य
> अनुरोधमा प्रमाणीकरण र प्राधिकरण जाँच आवश्यक गर्छ। हरेक कार्यलाई त्यो सिर्जना गर्ने अनुरोधकर्तासँग बाँध्नुहोस्।

## सर्भर बुझ्नुहोस्

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ले एउटा extension वर्ग परिभाषित गर्छ।
`intercept_tool_call` SDK को सामान्य उपकरण ह्यान्डलिङअघि चल्छ, त्यसैले यसले
नतिजाको स्वरूप छान्न सक्छ:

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

`methods()` दर्ता गर्छ `tasks/get`, `tasks/update`, र `tasks/cancel` को रूपमा
`MethodBinding` SDK ले प्रोटोकल संस्करण
2026-07-28 मा मात्र उपलब्ध गराउने वस्तुहरू। हरेक कार्य विधिले कार्यलाई एउटै क्रममा लोड गर्छ:

1. जाँच गर्नुहोस् कि `Mcp-Name` सँग मेल खान्छ `params.taskId` HTTP मा।
2. यो अनुरोधले extension घोषणा गरेको छ कि छैन जाँच गर्नुहोस्।
3. कार्यको मालिक अनुरोधकर्ताका लागि मात्र कार्य लोड गर्नुहोस्।
4. कार्यको TTL सकिएको भए मेटाएर त्रुटि फर्काउनुहोस्।
5. अनुकरण गरिएको कामलाई हालको समयसम्म अघि बढाउनुहोस्।

`tasks/cancel` ले अभिप्राय मात्र अभिलेख गर्छ। चलिरहेको कार्य अर्को
चरणको सीमामा रोकिन्छ। इनपुटको प्रतीक्षामा रहेको कार्यमा चलिरहेको काम हुँदैन, त्यसैले यसलाई
तुरुन्तै रद्द गरिन्छ। पहिले नै समाप्त भएको कार्यको अन्तिम स्थिति यथावत् रहन्छ।

ल्याबले `tasks/result` वा `tasks/list`लागू गर्दैन। ती
पुरानो प्रयोगात्मक Tasks API का हुन् र extension मा उपलब्ध छैनन्।

## क्लाइन्ट बुझ्नुहोस्

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ले कार्य प्रयोग गर्ने दुई तरिका दिन्छ।

- **पारदर्शी.** `TasksClientExtension` extension घोषणा गर्छ र
  नतिजाहरूलाई `resultType: "task"`. `Client.call_tool` पछि कार्य पोल गर्छ
  र अन्तिम `CallToolResult`फिर्ता गर्छ, त्यसैले तपाईंको कोड उस्तै देखिन्छ
  कार्य प्रयोग नगरेको कल जस्तै।
- **स्पष्ट.** `session.call_tool(..., allow_claimed=True)` कच्चा
  ह्यान्डल फिर्ता गर्छ। यसलाई सुरक्षित राख्नुहोस्, र पछि यसलाई `TaskClient.wait`मा दिनुहोस्; यसले पोल गर्छ, जवाफ दिन्छ
  हरेक इनपुट अनुरोधलाई एक पटक, र अन्तिम स्थिति फिर्ता गर्छ।

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ले अन्तिम स्थितिमा पुगेको कार्यलाई त्यसमा `tools/call` हुने
फिर्ता गर्थ्यो। यसले `MCPError` का लागि `failed` र `TaskCancelledError` का लागि त्रुटि उठाउँछ
`cancelled`.

> [!NOTE]
> डेमोले इनपुट अनुरोधलाई स्वचालित रूपमा स्वीकृत गर्छ, ताकि तपाईंको सहभागिताबिना
> चल्न सकोस्। वास्तविक होस्टमा, प्रत्यक्ष
> अनुरोध गरेझैँ, अनुरोधलाई व्यक्तिलाई देखाउनुहोस्। कार्य कुनै उच्च-विश्वासको माध्यम होइन। `elicitation/create` अनुरोध। कार्य कुनै उच्च-विश्वासको माध्यम होइन।

## व्यवहार प्रमाणित गर्नुहोस्

बाट [`solution/python`](solution/python/README.md)चलाएर, २१ वटा परीक्षण चलाउनुहोस्
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

धेरैजसो परीक्षणले नकारात्मक अवस्था पनि जाँच्छन्, त्यसैले
व्यवहार बिग्रिएमा सही कारणले असफल हुन्छन्।

| परीक्षण | यसले के प्रमाणित गर्छ |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | अनुमति नदिई कल गर्दा पूर्ण नतिजा आउँछ र कार्य भण्डार खाली रहन्छ। उही कलमा अनुमति दिँदा एउटा कार्य सिर्जना हुन्छ। |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, र `tasks/cancel` घोषणा नगर्ने क्लाइन्टबाट आएका अनुरोधहरूले `-32021` फिर्ता गर्छन् र extension को नाम उल्लेख गर्छन्। अस्वीकृत रद्दले कुनै प्रभाव पार्दैन। |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | कार्यबिना चल्न नसक्ने कल अस्वीकृत हुन्छ, र कुनै कार्य सिर्जना हुँदैन। |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` ले 2026-07-28 मा extension उपलब्ध गराउँछ। उपसर्ग नभएको पहिचानकर्ता अस्वीकार गरिन्छ। |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | अनुमति दिएको क्लाइन्टले `word_count` बाट तत्काल नतिजा र `generate_report`बाट कार्य पाउँछ। अमान्य तर्कहरूले उपकरण त्रुटि फर्काउँछन्, कार्य होइन। |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ले कार्यको अन्तिम नतिजा फिर्ता गर्छ। |
| `test_task_survives_client_and_server_restart` | एउटै SQLite फाइलमा नयाँ सर्भर र नयाँ क्लाइन्टले सुरक्षित गरिएको ह्यान्डलबाट पुनःसुरु गरी काम पूरा गर्छन्। सुरक्षित ह्यान्डलमा मालिकको जानकारी हुँदैन। खाली भण्डारले "कार्य फेला परेन" फर्काउँछ। |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | जिटर बन्द गरेर र नक्कली घडी प्रयोग गर्दा, क्लाइन्टले सुझाइएका अन्तरालहरू ठ्याक्कै पर्खन्छ (इनपुटको प्रतीक्षामा हुँदा पहिले 250 ms, त्यसपछि 1000 ms). हरेक `tasks/*` अनुरोधले आफ्नो कार्य ID `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | मा पठाउँछ। अभ्यास: जिटरले समय मात्र थप्छ र 10% भन्दा कम रहन्छ। सुझाव नदिइएमा, ढिलाइ दोब्बर हुँदै 30 सेकेन्डसम्म पुग्छ। |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | गलत वा नभएको `Mcp-Name` ले HTTP 400 फर्काउँछ र `-32020`. सही हेडरले कार्य फर्काउँछ। |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` जवाफ दिन्छ `approval-1`, र कार्य पुनःसुरु भएर पूरा हुन्छ। अज्ञात र दोहोरिएका कुञ्जीहरू बेवास्ता गरिन्छन्। |
| `test_declined_input_completes_with_tool_error_not_failed` | अस्वीकृत स्वीकृति अनुरोधको अन्त्य `completed` का रूपमा हुन्छ, जसमा `isError: true`हुन्छ, `failed`. |
| `test_completed_task_carries_the_tool_result` | होइन। पूरा भएको कार्यमा उपकरणको नतिजा हुन्छ। चलिरहेको कार्यमा नतिजा हुँदैन। |
| `test_failed_task_carries_the_json_rpc_error` | असफल कार्यमा `-32603` र स्थिति सन्देश हुन्छ। `final_result` ले त्यसलाई त्रुटिका रूपमा उठाउँछ। |
| `test_cancel_is_intent_and_task_stops_at_next_step` | रद्द स्वीकृत भएपछि पनि कार्य `working`नै रहन्छ। यसलाई अर्को चरणमा पुगेपछि `cancelled` मात्र रद्द गरिन्छ। |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | समाप्त भइसकेको कार्य रद्द गर्दा त्यसको स्थिति `completed`नै रहन्छ। इनपुटको प्रतीक्षामा रहेको कार्य तुरुन्तै रद्द हुन्छ। |
| `test_different_principal_is_denied_the_handle` | सही कार्य ID भएको अर्को अनुरोधकर्ताले तीनै कार्य विधिबाट "कार्य फेला परेन" पाउँछ। मालिकको कार्य भने पूरा हुन्छ। |
| `test_unknown_and_expired_task_ids_are_invalid_params` | अज्ञात र म्याद सकिएका कार्य ID ले `-32602`फर्काउँछन्, र म्याद सकिएको कार्य मेटाइन्छ। |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | प्रतिबद्ध ट्रेसले हरेक अनुरोधमा 2026-07-28 पठायो। पुरानो संस्करण वा `Mcp-Name` नभएको अवस्था पत्ता लाग्छ। |
| `test_fresh_capture_matches_the_committed_trace` | नयाँ क्याप्चर प्रतिबद्ध ट्रेससँग मेल खान्छ। |
| `test_documented_client_resumes_in_new_processes` | `client.py` वास्तविक उपप्रक्रियाहरूमा चल्छ, पहिले देखाइएको प्रतिवेदन छाप्छ, र यसको अवस्था डाइरेक्टरी हटाउँछ। |

## समस्या निवारण

| लक्षण | कारण र समाधान |
| --- | --- |
| `-32021` "क्लाइन्टले आवश्यक extension घोषणा गरेन" | अनुरोधले `io.modelcontextprotocol/tasks`घोषणा गरेन। `extensions=[TasksClientExtension()]` लाई `Client`मा दिनुहोस्। घोषणा प्रत्येक अनुरोधका लागि छुट्टै हुन्छ, त्यसैले हरेक कार्य अनुरोधमा यो समावेश हुनुपर्छ। |
| `-32602` "कार्य पुनःप्राप्त गर्न असफल: कार्य फेला परेन" | ID गलत छ, कार्य अर्को अनुरोधकर्ताको हो, वा सर्भर फरक `--db` फाइलसहित सुरु गरिएको थियो। |
| `-32602` "कार्य पुनःप्राप्त गर्न असफल: कार्यको म्याद सकिएको छ" | कार्यको १५ मिनेटको TTL सकियो। नयाँ कार्य सुरु गर्नुहोस्। |
| HTTP 400, जसमा `-32020` | `Mcp-Name` मेल खाँदैन `params.taskId`। यहाँबाट कार्य अनुरोध मोडेलहरू पठाउनुहोस् `client.py`, जसले तपाईंका लागि हेडर सेट गर्छन्। |
| `UnexpectedClaimedResult` | तपाईंले `session.call_tool` मा `allow_claimed=True`बिनाको कार्य नतिजाका लागि कल गर्नुभयो। `Client.call_tool`प्रयोग गर्नुहोस् `allow_claimed=True` , वा यसलाई पास गरेर ह्यान्डल आफैँ सम्हाल्नुहोस्। |
| `test_fresh_capture_matches_the_committed_trace` SDK अद्यावधिक गरेपछि असफल हुन्छ | ट्रेसमा SDK को क्लाइन्टको नाम र संस्करण अभिलेख हुन्छ। यसलाई प्रयोग गरेर पुनः उत्पन्न गर्नुहोस् `python -W error wire_trace.py` र फरक समीक्षा गर्नुहोस्। |

## यसले केलाई प्रतिस्थापन गर्छ

2025-11-25 को विनिर्देशमा प्रयोगात्मक
[कार्य उपयोगिता](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
कोर प्रोटोकलमा थियो। यसले अनुरोधमा एउटा `task` प्यारामिटर, अवरोध गर्ने
`tasks/result` विधि, र `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) सार्‍यो
कार्यहरूलाई यो एक्सटेन्सनमा ल्यायो र डिजाइन परिवर्तन गर्‍यो:

- सर्भरले प्रत्येक अनुरोधका लागि कार्य फर्काउने कि नफर्काउने भन्ने निर्णय गर्छ। क्लाइन्टले केवल
  एउटा कार्य सम्हाल्न सक्ने घोषणा गर्छ।
- `tasks/get` अन्तिम नतिजा सीधै फर्काउँछ, त्यसैले `tasks/result`.
- हुँदैन `tasks/list`, त्यसैले एउटा कलरले अर्को कलरका
  कार्यहरू पत्ता लगाउन सक्दैन।
- काम चलिरहँदा दिइने इनपुटले `inputRequests` र `tasks/update`प्रयोग गर्छ, जुन उही संरचनाहरू हुन्
  धेरै चरणमा हुने अनुरोधहरूमा जस्तै।

यो एक्सटेन्सन प्रयोगात्मक संस्करणसँग वायर-कम्प्याटिबल छैन। पुराना
प्रतिलिपि नगर्नुहोस् `tasks/result` वा `tasks/list` उदाहरणहरू हालको कार्यान्वयनमा। यस ल्याबको सर्भरले दुवै विधिका लागि जवाफ दिन्छ:
विधि `-32601` फेला परेन।
।

यो ल्याब
[उन्नत प्रोटोकल सुविधाहरू](../mcp-protocol-features/README.md#logging-and-extensions),
को Tasks बारेको अनुच्छेदको व्यावहारिक अनुगमन हो, जसले जानाजानी Tasks को विज्ञापन गर्दैन। अन्य Beta एक्सटेन्सनहरूका लागि, हेर्नुहोस्
[Beta एक्सटेन्सनहरू](../mcp-beta-extensions/README.md).

## सीमितताहरू

यी पक्षहरूको परीक्षण गरिएको थिएन। तिनलाई **अप्रमाणित**.

- अन्य भाषाहरू। यहाँ Python समाधानको मात्र दस्तावेजीकरण गरिएको छ।
- वास्तविक OAuth, TLS, र नेटवर्क लिसनरहरू। HTTP परीक्षणहरूले मेमोरीभित्रको
  ASGI ट्रान्सपोर्ट र स्थिर डेमो टोकनहरू प्रयोग गर्छन्।
- `notifications/tasks` माथि `subscriptions/listen`मा। सर्भरले **सक्छ** पठाउन
  यसरी कार्यको स्थिति, तर यो ल्याबमा मतदान मात्र गरिन्छ।
- यसभन्दा छिटो मतदान गर्ने क्लाइन्टहरूलाई सर्भर-पक्षबाट दर सीमित गर्ने
  `pollIntervalMs`.
- यसका आधारमा रुटिङ `Mcp-Name` धेरै सर्भर इन्स्ट्यान्सहरूमा।
- का `-32601` का प्रतिक्रियाहरू `tasks/result` र `tasks/list` जाँचिएका थिए
  परीक्षणबाट होइन, म्यानुअल अनुरोधमार्फत।

## स्रोतको उत्पत्ति

- [Tasks एक्सटेन्सनको अवलोकन](https://modelcontextprotocol.io/extensions/tasks/overview)
  र [एक्सटेन्सनहरूको अवलोकन](https://modelcontextprotocol.io/extensions/overview),
  जसले Beta चरण बताउँछ। चरणहरू यीद्वारा परिभाषित छन्:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks विनिर्देशन र स्किमा, यस कमिटमा निश्चित गरिएको `modelcontextprotocol/ext-tasks`
  कमिट `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  र
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks एक्सटेन्सन](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  र [SEP-2133: एक्सटेन्सनहरू](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 का पृष्ठहरू:
  [एक्सटेन्सन वार्ता](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [त्रुटि कोडहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  र [Streamable HTTP सर्भर प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (स्थापित wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ह्यान्डलिङ),
  `mcp/server/request_state.py` (`authenticated_principal`), र
  `mcp_types/_types.py` (2025-11-25 का लागि मात्र भएका कार्य प्रकारहरू).

फर्कनुहोस् [मोड्युल सिकाइ मार्गमा](../README.md#lessons-and-sample-projects).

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
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->