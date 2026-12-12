# Tasks విస్తరణ: promise కాకుండా task‌ను తిరిగి ఇవ్వండి

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

కొన్ని టూల్ కాల్‌లకు క్లయింట్ వేచి ఉండాల్సిన సమయం కంటే ఎక్కువ సమయం పడుతుంది. Tasks
విస్తరణతో, సర్వర్ `tools/call` ఫలితానికి బదులుగా task handle‌తో సమాధానం ఇవ్వగలదు
మీ క్లయింట్ ఆ handle‌ను సేవ్ చేసి, కనెక్షన్‌ను నిలిపివేసి, తర్వాత మళ్లీ అడుగుతుంది.
అది పునఃప్రారంభమైన తర్వాత కూడా అడగవచ్చు.

ఒక task‌ను కోటు జమ చేసే కౌంటర్ టికెట్‌లా భావించండి. మీరు మీ కోటును ఇచ్చి, కౌంటర్ దగ్గర వేచి ఉండటానికి బదులుగా
టికెట్ తీసుకుంటారు. మీరు వెళ్లి, టికెట్‌తో మాత్రమే తిరిగి వచ్చి, మీ కోటు సిద్ధమైందా అని అడగవచ్చు.
అయితే ఆ టికెట్ మీ కోటు మీదేనని నిరూపించదు, కాబట్టి అటెండెంట్ ఇంకా మీరు ఎవరో తనిఖీ చేస్తారు.
అయితే అటెండెంట్ ఇంకా మీరు ఎవరో తనిఖీ చేస్తారు.

> [!IMPORTANT]
> Tasks అనేది అధికారిక MCP **విస్తరణ**, కోర్ ప్రోటోకాల్‌లో భాగం కాదు. ఈ
> [విస్తరణల అవలోకనం](https://modelcontextprotocol.io/extensions/overview)
> దీనిని ఇలా పేర్కొంటుంది: **Beta**, Core దిశగా సాగుతోంది (2026-12-04న తనిఖీ చేసినప్పుడు, ఆ పేజీ
> ఈ దశకు తేదీని ఇవ్వలేదు). క్లయింట్లు, సర్వర్లు దీన్ని చర్చించి అంగీకరించిన తర్వాత మాత్రమే ఉపయోగిస్తాయి.
> Python SDK 2.3.0లో Tasks కోసం అంతర్నిర్మిత అమలు లేదు.
> దానిలో పాత 2025-11-25 ప్రయోగాత్మక task రకాలే ఉన్నాయి. ఈ ల్యాబ్
> SDK extension
> hooks‌ను ఉపయోగించి, విస్తరణ wire contract‌ను స్వయంగా అమలు చేస్తుంది: `Extension` మరియు `MethodBinding` సర్వర్‌లో, అలాగే `ClientExtension`
> మరియు `ResultClaim` క్లయింట్‌లో.

## అభ్యాస లక్ష్యాలు

- ప్రతి అభ్యర్థనకు `io.modelcontextprotocol/tasks` ఎంచుకొని, అలా ఎంచుకోని క్లయింట్ కోసం సర్వర్ ఎప్పుడూ
  Tasks‌ను ఉపయోగించదని చూపించండి.
- ఒకే టూల్ నుంచి వచ్చే రెండు ఫలిత రూపాలనూ నిర్వహించండి: తక్షణ `CallToolResult` ఫలితం
  మరియు `CreateTaskResult` తో కూడిన ఫలితం `resultType: "task"`.
- ఒక task handle‌ను సేవ్ చేసి, క్లయింట్ మరియు సర్వర్‌ను పునఃప్రారంభించి, అదే
  handle‌ను ఉపయోగించి `tasks/get`.
- పూర్తయ్యే వరకు సర్వర్ సూచించిన `pollIntervalMs`విరామాన్ని పాటించండి; సర్వర్ విరామాన్ని సూచించకపోతే jitter‌తో కూడిన backoff‌కు
  తిరిగి వెళ్లండి.
- task నడుస్తున్నప్పుడు వచ్చే ఇన్‌పుట్ అభ్యర్థనకు `tasks/update`.
- సమాధానం ఇవ్వండి. ముగింపు ఫలితాలు, లోపాలను చదివి, `tasks/cancel` అనేది హామీగా కాకుండా అభ్యర్థనగా
  పరిగణించండి.
- వేరొక కాలర్‌కు చెందిన task handle‌ను తిరస్కరించండి.
- SEP-2133లోని సాధారణ extension చర్చల నియమాలను Tasks‌కే కాకుండా ఏ
  extension‌కైనా వర్తింపజేయండి.

## పూర్వావసరాలు

పూర్తి చేయండి: [స్థితిలేని అభ్యర్థనలు](../../03-GettingStarted/17-stateless-core/README.md),
[బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు](../../03-GettingStarted/18-multi-round-trip/README.md),
మరియు [అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md).
బహుళ రౌండ్-ట్రిప్ పాఠం `inputRequests` మరియు `inputResponses`లను వివరిస్తుంది; వీటినే
Tasks మళ్లీ ఉపయోగిస్తుంది.

| భాష | రన్‌టైమ్ | నిర్దిష్ట SDK వెర్షన్ | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |

క్లౌడ్ వనరులు లేదా మోడల్ ఆధారాలు అవసరం లేదు. ఈ డెమో
stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తుంది. పరీక్షలు కూడా రెండు డెమో కాలర్‌లతో, మెమరీలో Streamable HTTP ద్వారా సర్వర్‌ను
నడుపుతాయి. సుమారు 60 నుంచి 75 నిమిషాలు కేటాయించండి.

## task‌ను ఎప్పుడు ఉపయోగించాలో తెలుసుకోండి

“దీనికి కొంత సమయం పడుతుంది” అనే సందర్భాన్ని అనేక MCP ఫీచర్లు నిర్వహిస్తాయి. అవి వేర్వేరు
ప్రశ్నలకు సమాధానమిస్తాయి.

| యంత్రాంగం | ఇది సమాధానమిచ్చే ప్రశ్న | ఇది ఎంతకాలం కొనసాగుతుంది |
| --- | --- | --- |
| ప్రగతి నోటిఫికేషన్‌లు | “ఈ అభ్యర్థన ఎలా సాగుతోంది?” | అభ్యర్థన ప్రతిస్పందన స్ట్రీమ్ తెరిచి ఉన్నంతసేపే. చూడండి: [అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md#progress-and-cancellation). |
| సబ్‌స్క్రిప్షన్‌లు | “క్యాటలాగ్ మారినప్పుడు నాకు తెలియజేయండి.” | ఒక `subscriptions/listen` స్ట్రీమ్ తెరిచి ఉన్నంతసేపే. చూడండి: [సబ్‌స్క్రిప్షన్‌లు](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “నేను తర్వాత మళ్లీ అడుగుతాను.” | సర్వర్ task స్థితిని దాని TTL ముగిసే వరకు ఉంచుతుంది; కాబట్టి కనెక్షన్ తెగిపోయినా అది అలాగే ఉంటుంది. |
| Idempotency key లేదా operation key | “మీరు ఇది ఇప్పటికే చేశారా?” | మీ అప్లికేషన్ దాన్ని నిల్వ చేసినంతకాలం. ఇది అప్లికేషన్ రూపకల్పన ఎంపిక, MCP ఫీచర్ కాదు. |

Idempotency key, మళ్లీ ప్రయత్నించిన కాల్ వల్ల side effect పునరావృతం కాకుండా నిరోధిస్తుంది. టూల్
టెక్స్ట్‌గా ఇచ్చే job ID సాధారణ ఫలితంలోని కంటెంట్ మాత్రమే. ఈ రెండు
సందర్భాల్లోనూ, సాధారణ MCP క్లయింట్ ఫలితాన్ని పోలింగ్ చేయలేదు; సర్వర్ కూడా ఎప్పుడూ
తిరిగి ఇవ్వదు `resultType: "task"`. Tasks‌తో, ప్రోటోకాల్‌లోనే
handle, పోలింగ్ పద్ధతి, ఇన్‌పుట్ మార్పిడి, ముగింపు స్థితులు నిర్వచించబడతాయి; కాబట్టి
ఈ విస్తరణకు మద్దతిచ్చే ఏ క్లయింట్ అయినా task‌ను అనుసరించగలదు.

## ఒక extension‌ను చర్చించి అంగీకరించండి

మీరు ఏ extension‌ను ఉపయోగించినా, వాటికి ఒకే నియమాలు వర్తిస్తాయి. ఈ
[వెర్షనింగ్ పేజీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ఇలా చెబుతుంది:

- Extension గుర్తింపులు **తప్పనిసరిగా** కీ పేరు పెట్టే నియమాలను పాటించాలి; వాటిలో `_meta` తప్పనిసరి prefix కూడా ఉంటుంది. వంటి గుర్తింపు
  తప్పనిసరి prefix‌తో ప్రారంభం కావాలి. కేవలం `tasks` అనే గుర్తింపు చెల్లదు.
- ఒక పక్షం extension‌కు మద్దతిచ్చి, మరొక పక్షం మద్దతివ్వకపోతే, మద్దతిచ్చే
  పక్షం **తప్పనిసరిగా** కోర్ ప్రోటోకాల్ ప్రవర్తనకు తిరిగి వెళ్లాలి లేదా
  తగిన లోపంతో అభ్యర్థనను తిరస్కరించాలి.
- Extensions **తగినది** తిరిగి వెళ్లే ప్రవర్తనను వివరించాలి.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ఇంకా ఇలా చెబుతుంది:
విక్రేత prefix **తగినది** వంటి, తిరగబడిన domain name అయి ఉండాలి
`io.modelcontextprotocol` లేదా `com.example`. అధికారిక extensions
`io.modelcontextprotocol` prefix‌ను ఉపయోగిస్తాయి.

2026-07-28లో handshake లేదు, కాబట్టి ప్రతి అభ్యర్థనలోనూ చర్చ జరుగుతుంది.
క్లయింట్ అభ్యర్థనలోని `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

సర్వర్ అదే గుర్తింపును `capabilities.extensions` లో
తన `server/discover` ఫలితంలో ప్రకటిస్తుంది. విలువ `{}` అంటే “మద్దతు ఉంది, సెట్టింగ్‌లు లేవు.”

ఈ ల్యాబ్ తన fallback‌ను ఇలా వివరిస్తుంది:

| క్లయింట్ Tasks‌ను ప్రకటించకుండా ఇలా కాల్ చేస్తుంది... | సర్వర్... | కారణం |
| --- | --- | --- |
| `generate_report` | రిపోర్ట్‌ను సమకాలికంగా నడిపి, సాధారణంగా పూర్తయిన ఫలితాన్ని తిరిగి ఇస్తుంది. | కోర్ ప్రవర్తనకు తిరిగి వెళ్లడం సాధ్యమే, కాబట్టి సర్వర్ సజావుగా దిగువ సామర్థ్యానికి మారుతుంది. |
| `generate_report` తో `require_approval: true` | లోపాన్ని తిరిగి ఇస్తుంది `-32021` తో `data.requiredCapabilities.extensions`. | నడుస్తున్నప్పుడు ఆమోదం పొందడానికి task అవసరం; కాబట్టి సర్వర్ అభ్యర్థనను తిరస్కరించాలి. |
| `tasks/get`, `tasks/update`, లేదా `tasks/cancel` | లోపాన్ని తిరిగి ఇస్తుంది `-32021`. | విస్తరణను ప్రకటించని క్లయింట్ల విషయంలో Tasks స్పెసిఫికేషన్ దీన్ని తప్పనిసరి చేస్తుంది. |

SDK కూడా prefix నియమాన్ని అమలు చేస్తుంది. ఒక `Extension` సబ్‌క్లాస్‌ను
prefix లేని గుర్తింపుతో నిర్వచిస్తే, `TypeError` Python ఆ
క్లాస్‌ను చదివిన వెంటనే ఒక లోపం వస్తుంది.

## task ఎలా పనిచేస్తుంది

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

ఒక task ఎల్లప్పుడూ ఐదు స్థితుల్లో ఒకదానిలో ఉంటుంది.

| స్థితి | ముగింపు స్థితి | దీనిలో `tasks/get` ఉన్నవి |
| --- | --- | --- |
| `working` | లేదు | `pollIntervalMs` సర్వర్ సూచించినప్పుడు |
| `input_required` | లేదు | `inputRequests`పూర్తి కాని ప్రతి అభ్యర్థనను కలిగి ఉంటుంది |
| `completed` | అవును | `result`అసలు అభ్యర్థన ఫలితం, అందులో `isError: true` |
| `failed` | అవును | `error`task‌ను ముగించిన JSON-RPC లోపం |
| `cancelled` | అవును | అదనంగా ఏమీ లేదు |

## ల్యాబ్‌ను నడపండి

సెటప్ చేయండి: [Python పరిష్కారం](solution/python/README.md), ఆపై దీన్ని ఇక్కడి నుంచి నడపండి:
`solution/python`:

```powershell
python -W error client.py
```

క్లయింట్ stdio ద్వారా మూడు వేర్వేరు సర్వర్ ప్రాసెస్‌లను ప్రారంభిస్తుంది. ఈ మూడూ
ఒకే SQLite ఫైల్‌ను ఉపయోగిస్తాయి. ఇలాంటి అవుట్‌పుట్ కనిపిస్తుంది:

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

| అవుట్‌పుట్ | ఇది చూపించేది |
| --- | --- |
| `protocolVersion` | క్లయింట్, సర్వర్ 2026-07-28ని ఉపయోగించాయి. |
| `withoutExtension` | ఎంచుకోకుండా చేసినప్పుడు, అదే టూల్ సాధారణ ఫలితాన్ని ఇచ్చింది. task ఏదీ సృష్టించబడలేదు. |
| `approvalWithoutExtension` | task లేకుండా పూర్తి చేయలేని కాల్‌ను `-32021`. |
| `handle` | ఎంచుకున్న తర్వాత, సర్వర్ task handle‌ను ఇచ్చింది. క్లయింట్ దాన్ని సేవ్ చేసి కనెక్షన్‌ను నిలిపివేసింది. |
| `input requested` | కొత్త సర్వర్ ప్రాసెస్‌తో మాట్లాడిన కొత్త క్లయింట్, సేవ్ చేసిన handle‌ను పోలింగ్ చేసి, task‌కు ఆమోదం అవసరమని గుర్తించింది. |
| `resumed` | ఆమోదం తర్వాత, task అదే రిపోర్ట్ టెక్స్ట్‌తో పూర్తయింది. |

### వైర్ ట్రేస్‌ను చదవండి

Streamable HTTP ద్వారా నడిపిన రన్ ఇక్కడ సేవ్ చేయబడింది:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
అందులో ఎనిమిది మార్పిడులు కనిపిస్తాయి: `server/discover`, ఒక `tools/call` ను తిరిగి ఇచ్చే
task, నాలుగు `tasks/get` పోలింగ్‌లు, ఒక `tasks/update`, మరియు చివరి `tasks/get`.
ప్రతి అభ్యర్థనలో `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ఉంటుంది `_meta`. Task IDలు `<taskId>`తో భర్తీ చేయబడ్డాయి. ఇన్‌పుట్ కోసం వేచి ఉన్న
task‌ను కనుగొనే పోలింగ్ ఉదాహరణ ఇదిగో:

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

ఈ భాగంలో కొన్ని ఫీల్డ్‌లు చూపించలేదు; ఉదాహరణకు `createdAt`, `ttlMs`,
elicitation యొక్క `requestedSchema`, మరియు సర్వర్‌ది `_meta`.
`tasks/get` ఫలితం `resultType: "complete"`ను ఉపయోగిస్తుందని గమనించండి. కేవలం `CreateTaskResult`
నుంచి వచ్చే `tools/call` మాత్రమే `"task"`.

కమిట్ చేసిన ట్రేస్‌ను తనిఖీ చేయడానికి, దీన్ని నడపండి: `python -W error wire_trace.py --check`
నుంచి `solution/python`.

## నియమాలను తెలుసుకోండి

ఈ నియమాలు
[Tasks స్పెసిఫికేషన్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
నుంచి వచ్చాయి; పట్టిక వేరేలా చెప్పిన చోట మినహా. కీలక పదాలు స్పెసిఫికేషన్‌లో ఉన్నట్లుగానే ఉన్నాయి.

| నియమం | కీలక పదం | ల్యాబ్‌లో కనిపించే చోటు | మూలం |
| --- | --- | --- | --- |
| సర్వర్ `CreateTaskResult` ఆ అభ్యర్థనలో extension‌ను చేర్చని క్లయింట్‌కు తిరిగి ఇస్తుంది | **తప్పనిసరిగా ఇవ్వకూడదు** | `intercept_tool_call` ముందుగా అభ్యర్థనలో ప్రకటించిన extensions‌ను తనిఖీ చేస్తుంది. | [సామర్థ్య చర్చలు][spec-negotiation] |
| సర్వర్ `CreateTaskResult` ప్రతి అభ్యర్థనలో తన విచక్షణ మేరకు తిరిగి ఇస్తుంది | **ఇవ్వవచ్చు** | `word_count` ఎల్లప్పుడూ వెంటనే సమాధానమిస్తుంది. `generate_report` task‌ను తిరిగి ఇస్తుంది. | [సామర్థ్య చర్చలు][spec-negotiation] |
| ప్రకటించే క్లయింట్, ఈ రెండింటిలో ఏదైనా ఒకదాన్ని నిర్వహించడానికి సిద్ధంగా ఉంటుంది: `CallToolResult` లేదా `CreateTaskResult` | **తప్పనిసరిగా** | `TasksClientExtension` అని పేర్కొంటుంది `resultType: "task"`. | [సామర్థ్య చర్చలు][spec-negotiation] |
| task లేకుండా, ప్రకటించని క్లయింట్‌కు సేవలందించలేని సర్వర్ `-32021` ను తిరిగి ఇచ్చి, extension పేరును పేర్కొంటుంది | **తప్పనిసరిగా** | `require_approval` ఎంచుకోకుండా ఉన్నప్పుడు | [సామర్థ్య చర్చలు][spec-negotiation] |
| `resultType` అనేది `"task"` పై ఉంటుంది `CreateTaskResult` మరే ఇతర ఫలితంలోనూ ఉండదు | **తప్పనిసరిగా**, **తప్పనిసరిగా ఉండకూడదు** | Handle‌లు `"task"`. `tasks/*` ఫలితాలు `"complete"`. | [బహురూప ఫలితాలు][spec-polymorphic] |
| సర్వర్ `CreateTaskResult` task శాశ్వతంగా సృష్టించిన తర్వాత మాత్రమే తిరిగి ఇస్తుంది | **తప్పనిసరిగా తిరిగి ఇవ్వకూడదు** | handle తిరిగి ఇవ్వడానికి ముందే SQLite insert commit అవుతుంది. | [Task సృష్టి][spec-creation] |
| క్లయింట్లు `pollIntervalMs`ను పాటిస్తాయి; అది task నడుస్తున్నప్పుడు మారవచ్చు | **తప్పక పాటించాలి**, **పాటించవచ్చు** | `TaskClient.wait` తాజా విరామాన్ని ఉపయోగిస్తుంది: పని జరుగుతున్నప్పుడు 250 ms, ఇన్‌పుట్ కోసం వేచి ఉన్నప్పుడు 1000 ms. | [Task పోలింగ్][spec-polling] |
| పునఃప్రారంభం తర్వాత పోలింగ్ కొనసాగించేందుకు క్లయింట్లు task IDలను నిల్వ చేస్తాయి | **చేయాలి** | `save_handle` మరియు `load_handle` | [Task పోలింగ్][spec-polling] |
| కోసం `input_required`, `inputRequests` ప్రతి పూర్తి కాని అభ్యర్థనను కలిగి ఉంటుంది | **తప్పనిసరిగా** | `tasks/get` తిరిగి ఇస్తుంది `approval-1` దానికి సమాధానం ఇచ్చేవరకు. | [Task పోలింగ్][spec-polling] |
| క్లయింట్లు ప్రతి `inputRequests` ఎంట్రీని దానికి సమానమైన స్వతంత్ర అభ్యర్థనలాగే పరిగణిస్తాయి | **తప్పనిసరిగా** | డిఫాల్ట్ సమాధాన విధానం, `decline_all`ను ఉపయోగించి, ఒక వ్యక్తి సమీక్షించని దేనినైనా తిరస్కరిస్తుంది. | [Task నవీకరణ అభ్యర్థనలు][spec-update] |
| ప్రతి `inputRequests` కీ task మొత్తం జీవితకాలంలో ప్రత్యేకంగా ఉంటుంది | **తప్పనిసరిగా** | `approval-1` ఒకసారి జారీ చేయబడుతుంది. క్లయింట్ ప్రతి కీకి ఒక్కసారి మాత్రమే సమాధానం ఇస్తుంది. | [Task నవీకరణ అభ్యర్థనలు][spec-update] |
| సర్వర్ ఖాళీ ఫలితంతో స్పందిస్తుంది `tasks/update` మరియు పెండింగ్‌లో లేని కీలను పట్టించుకోదు | **తప్పనిసరిగా**, **చేయాలి** | తెలియని, పునరావృతమైన కీలకు స్పందించినా ఎలాంటి ప్రభావం ఉండదు. | [టాస్క్ నవీకరణ అభ్యర్థనలు][spec-update] |
| రద్దు కోసం `tasks/cancel`ను ఎప్పుడూ ఉపయోగించదు `notifications/cancelled` | **తప్పనిసరిగా చేయకూడదు** | `TaskClient.cancel` | [టాస్క్ రద్దు][spec-cancel] |
| రద్దు అంగీకారం తర్వాత, స్థితి అలాగే ఉండవచ్చు `working` మరియు దానికి భిన్నమైన స్థితితో ముగియవచ్చు `cancelled` | **చేయవచ్చు** | పనిలో ఉన్న టాస్క్ తదుపరి దశలో ఆగిపోతుంది. పూర్తయిన టాస్క్ అలాగే ఉంటుంది `completed`. | [టాస్క్ రద్దు][spec-cancel] |
| `failed` టూల్ ఫలితం కోసం ఎప్పుడూ ఉపయోగించదు `isError: true`ను కలిగి ఉంటుంది `error`ను కలిగి ఉండాలి `statusMessage` | **తప్పనిసరిగా చేయకూడదు**, **తప్పనిసరిగా**, **చేయాలి** | ఇలా ఉంటుంది `completed` తో `isError`గా ఉంటుంది `failed` తో `-32603`. | [టాస్క్ అమలు లోపాలు][spec-exec-errors] |
| Streamable HTTPలో, క్లయింట్ సెట్ చేస్తుంది `Mcp-Name` కు `params.taskId` కోసం `tasks/get`, `tasks/update`కోసం, మరియు `tasks/cancel` | **తప్పనిసరిగా** | అభ్యర్థన నమూనాలు సెట్ చేస్తాయి `name_param = "taskId"`ను, కాబట్టి SDK హెడర్‌ను నింపుతుంది. | [రూటింగ్ హెడర్‌లు][spec-routing] |
| చెల్లని లేదా తెలియని `taskId` ను అందిస్తుంది `-32602` | **తప్పనిసరిగా** కోసం `tasks/get`, **చేయాలి** నవీకరణ మరియు రద్దు కోసం | మూడు పద్ధతులూ అందిస్తాయి `-32602` "టాస్క్‌ను తిరిగి పొందడంలో విఫలమైంది: టాస్క్ కనుగొనబడలేదు". | [ప్రోటోకాల్ లోపాలు][spec-protocol-errors] |
| ప్రకటించని క్లయింట్ పంపితే `tasks/get`, `tasks/update`లేదా `tasks/cancel` పొందుతుంది `-32021` | **తప్పనిసరిగా** | `_load` SDK యొక్క `require_client_extension`. | [ప్రోటోకాల్ లోపాలు][spec-protocol-errors] |
| టాస్క్ IDలకు తగినంత ఎంట్రపీ ఉంటుంది, కాబట్టి మూడవ పక్షం వాటిని ఊహించలేరు | **తప్పనిసరిగా** | `secrets.token_urlsafe(32)` | [భద్రతా పరిగణనలు][spec-security] |
| సర్వర్ ప్రతి టాస్క్ అభ్యర్థననూ ప్రామాణీకరించి, అనుమతులను తనిఖీ చేస్తుంది | **తప్పనిసరిగా** | ప్రతి టాస్క్ దాని యజమానితో నిల్వ చేయబడుతుంది, అలాగే ఆ యజమాని కోసం మాత్రమే లోడ్ చేయబడుతుంది. | [భద్రతా పరిగణనలు][spec-security] |
| TTL ముగిసిన తర్వాత, సర్వర్ టాస్క్‌ను ఇలా గుర్తించవచ్చు `failed` మరియు దాన్ని తొలగించవచ్చు | **చేయవచ్చు** | ల్యాబ్ గడువు ముగిసిన టాస్క్‌ను తొలగించి, ఇలా అందిస్తుంది `-32602` "టాస్క్ గడువు ముగిసింది". | [టాస్క్ పోలింగ్][spec-polling] |
| HTTPలో, సర్వర్ సరిపోలని `Mcp-Name` హెడర్‌ను HTTP 400తో తిరస్కరిస్తుంది మరియు `-32020` | **తప్పనిసరిగా** (కోర్) | `check_routing_header` | [Streamable HTTP సర్వర్ ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ఈ ల్యాబ్‌లోని ఆచరణాత్మక పద్ధతులు

ఈ ఎంపికలు స్పెక్‌లోని తప్పనిసరి అవసరాలు కావు. ఇవి ఇంజినీరింగ్ పద్ధతులు; ఇవి
ల్యాబ్‌ను మరింత సురక్షితంగా లేదా అనుసరించడానికి సులభంగా చేస్తాయి.

- **మరొక కాలర్‌కు చెందిన టాస్క్‌కూ అదే లోపం.** స్పెక్ ప్రకారం
  ప్రతి టాస్క్ అభ్యర్థనలోనూ అనుమతి తనిఖీ అవసరం, కానీ
  తప్పుడు కాలర్‌కు ఏ లోపం ఇవ్వాలో అది నిర్వచించదు. ల్యాబ్, టాస్క్ లేనప్పుడు ఇచ్చే `-32602` అదే "టాస్క్ కనుగొనబడలేదు" లోపాన్ని అందిస్తుంది
  దీనివల్ల కాలర్‌కు మరొకరి టాస్క్
  ఉందో లేదో తెలియదు.
- **జిట్టర్‌తో బ్యాక్‌ఆఫ్.** సర్వర్ ఒక విరామాన్ని సూచించినప్పుడు, క్లయింట్
  ఆ సమయం పాటు వేచి ఉండి, దానికి గరిష్ఠంగా 10% యాదృచ్ఛిక జిట్టర్‌ను జోడిస్తుంది. ఇది అనేక
  క్లయింట్ల అభ్యర్థనలను విస్తరిస్తుంది. సూచన లేకపోతే, వేచి ఉండే సమయాన్ని 1 సెకను నుంచి గరిష్ఠంగా 30
  సెకన్ల వరకు పెంచుతుంది.
- **`Mcp-Name` కోసం ధృవీకరణ `tasks/*`.** కోర్ హెడర్ పట్టికలో
  `Mcp-Name` మాత్రమే జాబితా చేయబడింది `tools/call`, `resources/read`కోసం, మరియు `prompts/get`కోసం, మరియు
  SDK ఆ పద్ధతులనే తనిఖీ చేస్తుంది. Tasks స్పెక్ ప్రకారం క్లయింట్లు
  పంపాలి `Mcp-Name` రూటింగ్ కోసం, కాబట్టి ల్యాబ్ కోర్ Server Validation
  నియమాన్ని `tasks/*` కూడా వర్తింపజేస్తుంది. అప్పుడు రూటర్, సర్వర్‌లకు
  అభ్యర్థన ఏ టాస్క్‌ది అనేదానిపై ఎప్పుడూ విభేదం ఉండదు.
- **ఆలస్యంగా పనిచేసే వర్కర్.** సిమ్యులేటెడ్ నివేదిక లోడ్ అయిన ప్రతిసారీ ఒక దశ ముందుకు వెళ్తుంది; ఇది
  గడియారంపై ఆధారపడి ఉంటుంది. దీనివల్ల పరీక్షలు నిర్ణీతంగా ఉంటాయి.
  నిజమైన సర్వర్ పనిని బ్యాక్‌గ్రౌండ్‌లో లేదా క్యూ ద్వారా నిర్వహిస్తుంది.
- **SQLite నిల్వ.** టాస్క్ పునఃప్రారంభమైన తర్వాత కూడా నిలిచి ఉంటుందని నిరూపించడానికి SQLite సరిపోతుంది. అనేక సర్వర్ ఇన్‌స్టాన్స్‌లతో కూడిన
  డిప్లాయ్‌మెంట్‌కు భాగస్వామ్య నిల్వ అవసరం
  లేదా `Mcp-Name` టాస్క్ ఉన్న ఇన్‌స్టాన్స్‌కు రూట్ చేయడం అవసరం.
- **stdioలో స్థానిక ప్రిన్సిపల్.** stdioలో ప్రామాణీకరణ ఉండదు, కాబట్టి ప్రతి
  stdio టాస్క్ స్థానిక వినియోగదారుదే. HTTPలో, టాస్క్‌లు
  ప్రామాణీకరించబడిన కాలర్‌కు చెందుతాయి.
- **స్థిరమైన డెమో టోకెన్‌లు.** HTTP పరీక్షలు అంగీకరిస్తాయి `alice-token` మరియు
  `bob-token`లను. నిజమైన సర్వర్, ఆథరైజేషన్ సర్వర్ జారీ చేసిన టోకెన్‌లను
  ధృవీకరిస్తుంది.

> [!WARNING]
> టాస్క్ ID ఉంటేనే కాలర్‌కు ఆ టాస్క్‌ను చూసే అనుమతి ఉందని అర్థం కాదు. స్పెక్
> సర్వర్ తన నిల్వ చేసిన స్థితికి టాస్క్ IDలను బేరర్ టోకెన్‌లుగా పరిగణించడానికి అనుమతిస్తుంది, కానీ
> ప్రతి టాస్క్ అభ్యర్థనలోనూ ప్రామాణీకరణ, అనుమతి తనిఖీ చేయాల్సిందే
> టాస్క్‌ను సృష్టించిన కాలర్‌తో దాన్ని అనుసంధానించండి.

## సర్వర్‌ను అర్థం చేసుకోండి

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ఒక ఎక్స్‌టెన్షన్ క్లాస్‌ను నిర్వచిస్తుంది.
`intercept_tool_call` SDK యొక్క సాధారణ టూల్ నిర్వహణకు ముందు నడుస్తుంది, కాబట్టి అది
ఫలిత రూపాన్ని ఎంచుకోగలదు:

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

`methods()` నమోదు చేస్తుంది `tasks/get`, `tasks/update`, మరియు `tasks/cancel` గా
`MethodBinding` SDK ప్రోటోకాల్ వెర్షన్‌లో మాత్రమే అందించే ఆబ్జెక్టులు
2026-07-28. ప్రతి టాస్క్ పద్ధతీ టాస్క్‌ను ఒకే విధంగా, ఈ క్రమంలో లోడ్ చేస్తుంది:

1. తనిఖీ చేయండి `Mcp-Name` దీనికి సరిపోతుందో లేదో `params.taskId` HTTPలో.
2. ఈ అభ్యర్థన ఎక్స్‌టెన్షన్‌ను ప్రకటించిందో లేదో తనిఖీ చేయండి.
3. టాస్క్ యజమానైన కాలర్‌ది మాత్రమే లోడ్ చేయండి.
4. TTL ముగిసిపోయి ఉంటే టాస్క్‌ను తొలగించి, లోపాన్ని అందించండి.
5. సిమ్యులేటెడ్ పనిని ప్రస్తుత సమయానికి ముందుకు తీసుకెళ్లండి.

`tasks/cancel` ఉద్దేశాన్ని మాత్రమే నమోదు చేస్తుంది. పని చేస్తున్న టాస్క్ తదుపరి
దశ సరిహద్దులో ఆగుతుంది. ఇన్‌పుట్ కోసం వేచి ఉన్న టాస్క్‌లో ప్రస్తుతం పని ఏదీ జరగడం లేదు, కాబట్టి దాన్ని
వెంటనే రద్దు చేస్తారు. ఇప్పటికే ముగిసిన టాస్క్ తన తుది స్థితిలోనే ఉంటుంది.

ల్యాబ్ అమలు చేయదు `tasks/result` లేదా `tasks/list`అవి
పాత ప్రయోగాత్మక Tasks APIకి చెందినవి; ఈ ఎక్స్‌టెన్షన్‌లో లేవు.

## క్లయింట్‌ను అర్థం చేసుకోండి

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) టాస్క్‌ను ఉపయోగించడానికి రెండు మార్గాలను అందిస్తుంది.

- **పారదర్శక.** `TasksClientExtension` ఎక్స్‌టెన్షన్‌ను ప్రకటించి, క్లెయిమ్ చేస్తుంది
  ఫలితాలను `resultType: "task"`. `Client.call_tool` ఆపై మీ కోసం టాస్క్‌ను పోలింగ్ చేస్తుంది
  చివరి `CallToolResult`ఫలితాన్ని అందిస్తుంది; అందువల్ల మీ కోడ్
  టాస్క్‌ను ఉపయోగించని కాల్‌లాగే కనిపిస్తుంది.
- **స్పష్టమైన.** `session.call_tool(..., allow_claimed=True)` ముడి
  హ్యాండిల్‌ను అందిస్తుంది. దాన్ని భద్రపరచి, తర్వాత దాన్ని `TaskClient.wait`కు పంపండి. అది పోలింగ్ చేస్తుంది, సమాధానాలు ఇస్తుంది
  ప్రతి ఇన్‌పుట్ అభ్యర్థనకూ ఒక్కసారి, ఆపై తుది స్థితిని అందిస్తుంది.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` టెర్మినల్ టాస్క్‌ను `tools/call` ఏమి
అందించేదో దానిగా మారుస్తుంది. ఇది `MCPError` కోసం `failed` మరియు `TaskCancelledError` కోసం ఎరర్‌ను విసురుతుంది
`cancelled`.

> [!NOTE]
> డెమోలో ఇన్‌పుట్ అభ్యర్థనను స్వయంచాలకంగా ఆమోదిస్తారు, కాబట్టి అది
> మీరు లేకుండానే నడుస్తుంది. నిజమైన హోస్ట్‌లో, మీరు నేరుగా
> అభ్యర్థనను చూపించినట్లే `elicitation/create` ఎలిసిటేషన్‌ను ఒక వ్యక్తికి చూపించండి. టాస్క్ అనేది అధిక-విశ్వాస ఛానెల్ కాదు.

## ప్రవర్తనను ధృవీకరించండి

నుండి [`solution/python`](solution/python/README.md)ను అమలు చేసి, 21 పరీక్షలను నడపండి
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

చాలా పరీక్షలు ప్రతికూల పరిస్థితినీ తనిఖీ చేస్తాయి; కాబట్టి ప్రవర్తనలో లోపం వస్తే అవి సరైన కారణంతో విఫలమవుతాయి.
ప్రవర్తనలో లోపం వస్తే అవి సరైన కారణంతో విఫలమవుతాయి.

| పరీక్ష | అది నిరూపించేది |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ఆప్టిన్ లేకుండా, కాల్ పూర్తి ఫలితాన్ని అందిస్తుంది; టాస్క్ స్టోర్ ఖాళీగానే ఉంటుంది. అదే కాల్‌కు ఆప్టిన్ ఇస్తే ఒక టాస్క్ సృష్టించబడుతుంది. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, మరియు `tasks/cancel` ప్రకటించని క్లయింట్ నుంచి వచ్చినవి `-32021` అందించి, ఎక్స్‌టెన్షన్ పేరును తెలియజేస్తాయి. తిరస్కరించిన రద్దుకు ఎలాంటి ప్రభావం ఉండదు. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | టాస్క్ లేకుండా అమలు చేయలేని కాల్ తిరస్కరించబడుతుంది; టాస్క్ ఏదీ సృష్టించబడదు. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28న ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది. ప్రిఫిక్స్ లేని ఐడెంటిఫయర్ తిరస్కరించబడుతుంది. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ఆప్టిన్ ఇచ్చిన క్లయింట్‌కు తక్షణ ఫలితాన్ని అందిస్తుంది `word_count` మరియు టాస్క్‌ను అందిస్తుంది `generate_report`. చెల్లని ఆర్గ్యుమెంట్‌లు టూల్ ఎరర్‌ను అందిస్తాయి, టాస్క్‌ను కాదు. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` టాస్క్ యొక్క తుది ఫలితాన్ని అందిస్తుంది. |
| `test_task_survives_client_and_server_restart` | ఒకే SQLite ఫైల్‌ను ఉపయోగించే కొత్త సర్వర్, కొత్త క్లయింట్‌లు భద్రపరిచిన హ్యాండిల్‌ను తిరిగి ప్రారంభించి, పని పూర్తిచేస్తాయి. భద్రపరిచిన హ్యాండిల్‌లో యజమాని సమాచారం ఉండదు. ఖాళీ స్టోర్ "టాస్క్ కనుగొనబడలేదు" అని అందిస్తుంది. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | జిట్టర్‌ను ఆపి, నకిలీ గడియారాన్ని ఉపయోగించినప్పుడు, క్లయింట్ సూచించిన విరామాల మేరకే వేచి ఉంటుంది (250 ms, ఆపై ఇన్‌పుట్ కోసం వేచి ఉన్నప్పుడు 1000 ms). ప్రతి `tasks/*` అభ్యర్థనలో దాని టాస్క్ ID ఉంటుంది `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ఆచరణ: జిట్టర్ సమయాన్ని మాత్రమే పెంచుతుంది; అది 10% కంటే తక్కువగానే ఉంటుంది. సూచన లేకపోతే, ఆలస్యం 30 సెకన్ల వరకు రెట్టింపవుతుంది. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | తప్పు లేదా లేని `Mcp-Name` HTTP 400ను అందించి `-32020`ను ఇస్తుంది. సరైనది టాస్క్‌ను అందిస్తుంది. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` సమాధానాలు ఇస్తుంది `approval-1`, ఆపై టాస్క్ తిరిగి ప్రారంభమై పూర్తవుతుంది. తెలియని, పునరావృతమైన కీలను పట్టించుకోదు. |
| `test_declined_input_completes_with_tool_error_not_failed` | తిరస్కరించిన ఆమోదం ఇలా ముగుస్తుంది `completed` తో `isError: true`, ఇలా కాదు `failed`. |
| `test_completed_task_carries_the_tool_result` | పూర్తయిన టాస్క్‌లో టూల్ ఫలితం ఉంటుంది. పని చేస్తున్న టాస్క్‌లో ఇంకా ఫలితం ఉండదు. |
| `test_failed_task_carries_the_json_rpc_error` | విఫలమైన టాస్క్‌లో `-32603` మరియు స్థితి సందేశం ఉంటాయి. `final_result` దాన్ని విసురుతుంది. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | రద్దు అంగీకారం తర్వాత కూడా టాస్క్ `working`గానే ఉంటుంది. అది `cancelled` తదుపరి దశ పూర్తయిన తర్వాత మాత్రమే |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | పూర్తయిన టాస్క్‌ను రద్దు చేసినా అది అలాగే `completed`ఉంటుంది. ఇన్‌పుట్ కోసం వేచి ఉన్న టాస్క్ వెంటనే రద్దవుతుంది. |
| `test_different_principal_is_denied_the_handle` | సరైన టాస్క్ ID ఉన్న మరో కాలర్‌కు మూడు టాస్క్ పద్ధతుల నుంచీ "టాస్క్ కనుగొనబడలేదు" అని వస్తుంది. యజమాని టాస్క్ మాత్రం పూర్తవుతుంది. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | తెలియని, గడువు ముగిసిన టాస్క్ IDలు `-32602`ను అందిస్తాయి; గడువు ముగిసిన టాస్క్ తొలగించబడుతుంది. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | నమోదు చేసిన ట్రేస్ ప్రతి అభ్యర్థనలోనూ 2026-07-28ను పంపింది. తగ్గించిన వెర్షన్ లేదా లేని `Mcp-Name` గుర్తించబడుతుంది. |
| `test_fresh_capture_matches_the_committed_trace` | కొత్తగా తీసిన క్యాప్చర్, నమోదు చేసిన ట్రేస్‌తో సరిపోతుంది. |
| `test_documented_client_resumes_in_new_processes` | `client.py` నిజమైన సబ్‌ప్రాసెస్‌లలో నడుస్తుంది, ముందుగా చూపిన నివేదికను ముద్రిస్తుంది, అలాగే దాని స్థితి డైరెక్టరీని తొలగిస్తుంది. |

## సమస్య పరిష్కారం

| లక్షణం | కారణం మరియు పరిష్కారం |
| --- | --- |
| `-32021` "క్లయింట్ అవసరమైన ఎక్స్‌టెన్షన్‌ను ప్రకటించలేదు" | అభ్యర్థన ప్రకటించలేదు `io.modelcontextprotocol/tasks`. `extensions=[TasksClientExtension()]` కు `Client`ను పంపండి. ప్రకటన ప్రతి అభ్యర్థనకూ విడిగా ఉంటుంది కాబట్టి, ప్రతి టాస్క్ అభ్యర్థనలోనూ అది ఉండాలి. |
| `-32602` "టాస్క్‌ను తిరిగి పొందడంలో విఫలమైంది: టాస్క్ కనుగొనబడలేదు" | ID తప్పు, టాస్క్ మరొక కాలర్‌కు చెందింది, లేదా సర్వర్ వేరే `--db` ఫైల్‌తో ప్రారంభించబడింది. |
| `-32602` "టాస్క్‌ను తిరిగి పొందడంలో విఫలమైంది: టాస్క్ గడువు ముగిసింది" | టాస్క్‌కు 15 నిమిషాల TTL ముగిసింది. కొత్త టాస్క్‌ను ప్రారంభించండి. |
| తో HTTP 400 `-32020` | `Mcp-Name` సరిపోలడం లేదు `params.taskId`. `client.py`హెడర్‌ను మీ కోసం సెట్ చేసే |
| `UnexpectedClaimedResult` | నుంచి టాస్క్ ఫలితంపై `session.call_tool` లేకుండా కాల్ చేశారు `allow_claimed=True`. `Client.call_tool`ను ఉపయోగించండి `allow_claimed=True` మరియు హ్యాండిల్‌ను మీరే నిర్వహించండి. |
| `test_fresh_capture_matches_the_committed_trace` SDK అప్‌గ్రేడ్ తర్వాత విఫలమవుతుంది | ట్రేస్‌లో SDK క్లయింట్ పేరు, వెర్షన్ నమోదవుతాయి. దీన్ని మళ్లీ రూపొందించడానికి `python -W error wire_trace.py` మరియు మార్పులను సమీక్షించండి. |

## ఇది దేనికి బదులుగా వచ్చింది

2025-11-25 స్పెసిఫికేషన్‌లో ప్రయోగాత్మకమైన
[టాస్క్‌ల యుటిలిటీ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
కోర్ ప్రోటోకాల్‌లో ఉండేది. ఇది అభ్యర్థనలో `task` పారామీటర్‌ను, బ్లాకింగ్
`tasks/result` మెథడ్‌ను ఉపయోగించేది, అలాగే `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) తరలించింది
టాస్క్‌లను ఈ ఎక్స్‌టెన్షన్‌లోకి తరలించి, రూపకల్పనను మార్చింది:

- ప్రతి అభ్యర్థనకు టాస్క్‌ను తిరిగి ఇవ్వాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. క్లయింట్ కేవలం
  టాస్క్‌ను నిర్వహించగలదని తెలియజేస్తుంది.
- `tasks/get` చివరి ఫలితాన్ని నేరుగా ఇస్తుంది, కాబట్టి `tasks/result`.
- ఇక్కడ `tasks/list`లేదు; అందువల్ల ఒక కాలర్ మరొక కాలర్‌కి చెందిన
  టాస్క్‌లను కనుగొనలేదు.
- పనిలో ఉండగా ఇచ్చే ఇన్‌పుట్ `inputRequests` మరియు `tasks/update`అదే ఆకృతులను ఉపయోగిస్తాయి
  బహుళ రౌండ్-ట్రిప్ అభ్యర్థనల్లో ఉన్నట్లుగానే.

ఈ ఎక్స్‌టెన్షన్ ప్రయోగాత్మక సంస్కరణతో వైర్-అనుకూలంగా లేదు. పాత
ఉదాహరణలను `tasks/result` లేదా `tasks/list` ప్రస్తుత అమలులోకి కాపీ చేయకండి. ఈ ల్యాబ్ సర్వర్ రెండు మెథడ్‌లకూ
మెథడ్ `-32601` పద్ధతి
కనుగొనబడలేదు అని సమాధానమిస్తుంది.

ఈ ల్యాబ్,
[అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md#logging-and-extensions),
లోని Tasks పేరాగ్రాఫ్‌కు ఆచరణాత్మక కొనసాగింపు; ఆ పేరాగ్రాఫ్ ఉద్దేశపూర్వకంగా Tasks గురించి ప్రకటించదు. ఇతర బీటా ఎక్స్‌టెన్షన్‌ల కోసం, చూడండి
[బీటా ఎక్స్‌టెన్షన్‌లు](../mcp-beta-extensions/README.md).

## పరిమితులు

ఈ అంశాలను పరీక్షించలేదు. వీటిని **ధృవీకరించబడలేదు**.

- ఇతర భాషలు. ఇక్కడ Python పరిష్కారం మాత్రమే డాక్యుమెంట్ చేయబడింది.
- నిజమైన OAuth, TLS, మరియు నెట్‌వర్క్ లిజనర్‌లు. HTTP పరీక్షలు ఇన్-మెమరీ
  ASGI ట్రాన్స్‌పోర్ట్‌, స్థిరమైన డెమో టోకెన్‌లను ఉపయోగిస్తాయి.
- `notifications/tasks` ద్వారా `subscriptions/listen`. సర్వర్ **తప్పనిసరిగా** పంపవచ్చు
  ఈ విధంగా టాస్క్ స్థితిని, కానీ ఈ ల్యాబ్‌లో పోలింగ్ మాత్రమే జరుగుతుంది.
- కంటే వేగంగా పోలింగ్ చేసే క్లయింట్‌లకు సర్వర్ వైపు రేట్ లిమిటింగ్
  `pollIntervalMs`.
- ద్వారా రూటింగ్ `Mcp-Name` అనేక సర్వర్ ఇన్‌స్టాన్స్‌లలో.
- ఈ `-32601` కోసం ప్రతిస్పందనలను `tasks/result` మరియు `tasks/list` తనిఖీ చేశారు
  పరీక్షతో కాకుండా, మాన్యువల్ అభ్యర్థనతో.

## మూలాల వివరాలు

- [Tasks ఎక్స్‌టెన్షన్ అవలోకనం](https://modelcontextprotocol.io/extensions/tasks/overview)
  మరియు [ఎక్స్‌టెన్షన్‌ల అవలోకనం](https://modelcontextprotocol.io/extensions/overview),
  బీటా దశను తెలియజేస్తుంది. దశలను నిర్వచించింది
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- నిర్దిష్ట కమిట్‌కు పిన్ చేసిన Tasks స్పెసిఫికేషన్‌, స్కీమా `modelcontextprotocol/ext-tasks`
  కమిట్ `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  మరియు
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks ఎక్స్‌టెన్షన్](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  మరియు [SEP-2133: ఎక్స్‌టెన్షన్‌లు](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 పేజీలు:
  [ఎక్స్‌టెన్షన్ చర్చలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [లోపం కోడ్‌లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  మరియు [Streamable HTTP సర్వర్ ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ఇన్‌స్టాల్ చేసిన wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` నిర్వహణ),
  `mcp/server/request_state.py` (`authenticated_principal`), మరియు
  `mcp_types/_types.py` (2025-11-25 సంస్కరణలో మాత్రమే ఉన్న టాస్క్ రకాలు).

తిరిగి వెళ్లండి [మాడ్యూల్ అభ్యాస మార్గానికి](../README.md#lessons-and-sample-projects).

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
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->