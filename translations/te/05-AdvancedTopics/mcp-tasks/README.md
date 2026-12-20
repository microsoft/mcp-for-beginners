# Tasks ఎక్స్‌టెన్షన్: ప్రామిస్‌ను కాకుండా టాస్క్‌ను తిరిగి ఇవ్వండి

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

కొన్ని టూల్ కాల్స్‌కు క్లయింట్ వేచి ఉండాల్సిన దానికంటే ఎక్కువ సమయం పడుతుంది. Tasks
ఎక్స్‌టెన్షన్‌తో, సర్వర్ ఒక `tools/call` ఫలితానికి బదులుగా టాస్క్ హ్యాండిల్‌తో
సమాధానం ఇవ్వగలదు. మీ క్లయింట్ ఆ హ్యాండిల్‌ను సేవ్ చేసి, కనెక్షన్‌ను నిలిపివేసి, తర్వాత మళ్లీ అడుగుతుంది.
క్లయింట్ పునఃప్రారంభమైన తర్వాత కూడా అడగవచ్చు.

టాస్క్‌ను కోటు క్లెయిమ్ టికెట్‌లా ఊహించండి. మీరు కోటును అప్పగించి, కౌంటర్ దగ్గర వేచి ఉండటానికి బదులుగా
టికెట్ తీసుకుంటారు. మీరు వెళ్లి, టికెట్‌తో మాత్రమే తిరిగి వచ్చి, మీ కోటు సిద్ధమైందా అని అడగవచ్చు. ఆ టికెట్
కోటు మీదేనని నిరూపించదు, కాబట్టి సిబ్బంది మీరు ఎవరో ఇంకా తనిఖీ చేస్తారు.
అయితే, సిబ్బంది మీరు ఎవరో ఇంకా తనిఖీ చేస్తారు.

> [!IMPORTANT]
> Tasks అనేది అధికారిక MCP **ఎక్స్‌టెన్షన్**, కోర్ ప్రోటోకాల్‌లో భాగం కాదు. ఈ
> [ఎక్స్‌టెన్షన్ల అవలోకనం](https://modelcontextprotocol.io/extensions/overview)
> దీనిని ఇలా పేర్కొంటుంది: **బీటా**, కోర్‌లో చేర్చే దిశగా (2026-12-04న పరిశీలించబడింది; ఆ పేజీ
> ఈ దశకు తేదీని ఇవ్వదు). క్లయింట్లు, సర్వర్లు చర్చల ద్వారా అంగీకరించిన తర్వాత మాత్రమే దీన్ని ఉపయోగిస్తాయి.
> Python SDK 2.3.0లో అంతర్నిర్మిత Tasks అమలు లేదు.
> దీనిలో ఉన్న టాస్క్ రకాలు పాత 2025-11-25 ప్రయోగాత్మక రకాలు మాత్రమే. ఈ ల్యాబ్
> SDK ఎక్స్‌టెన్షన్
> హుక్స్‌ను ఉపయోగించి, ఎక్స్‌టెన్షన్‌ వైర్ కాంట్రాక్ట్‌ను స్వయంగా అమలు చేస్తుంది: `Extension` మరియు `MethodBinding` సర్వర్‌లో, అలాగే `ClientExtension`
> మరియు `ResultClaim` క్లయింట్‌లో.

## నేర్చుకునే లక్ష్యాలు

- ప్రతి అభ్యర్థనకు `io.modelcontextprotocol/tasks` కు సమ్మతించి, అలా సమ్మతించని క్లయింట్ కోసం సర్వర్ ఎప్పుడూ
  Tasks‌ను ఉపయోగించదని చూపించండి.
- ఒకే టూల్ నుంచి వచ్చే రెండు ఫలిత రూపాలను నిర్వహించండి: తక్షణ `CallToolResult` ఫలితం
  మరియు `CreateTaskResult` తో కూడిన ఫలితం `resultType: "task"`.
- టాస్క్ హ్యాండిల్‌ను సేవ్ చేసి, క్లయింట్ మరియు సర్వర్‌ను పునఃప్రారంభించి, అదే
  హ్యాండిల్‌ను ఉపయోగించి పూర్తి అయ్యే వరకు `tasks/get`.
- సర్వర్ సూచించిన `pollIntervalMs`ను పాటించండి; సర్వర్ సూచించకపోతే జిట్టర్‌తో కూడిన బ్యాక్‌ఆఫ్‌కు
  తిరిగి వెళ్లండి.
- టాస్క్ నడుస్తున్నప్పుడు వచ్చే ఇన్‌పుట్ అభ్యర్థనకు `tasks/update`.
- సమాధానం ఇవ్వండి. టెర్మినల్ ఫలితాలు, లోపాలను చదివి, `tasks/cancel` ను హామీగా కాకుండా అభ్యర్థనగా
  పరిగణించండి.
- వేరొక కాలర్‌కు టాస్క్ హ్యాండిల్‌ను నిరాకరించండి.
- SEP-2133లోని సాధారణ ఎక్స్‌టెన్షన్ చర్చల నియమాలను Tasks‌కే కాకుండా ఏ
  ఎక్స్‌టెన్షన్‌కైనా వర్తింపజేయండి.

## ముందస్తు అవసరాలు

పూర్తి చేయండి [స్టేట్‌లెస్ అభ్యర్థనలు](../../03-GettingStarted/17-stateless-core/README.md),
[బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు](../../03-GettingStarted/18-multi-round-trip/README.md),
మరియు [అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md).
బహుళ రౌండ్-ట్రిప్ పాఠం `inputRequests` మరియు `inputResponses`లను వివరిస్తుంది; వాటినే
Tasks తిరిగి ఉపయోగిస్తుంది.

| భాష | రన్‌టైమ్ | స్థిరపరచిన SDK | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |

క్లౌడ్ వనరులు లేదా మోడల్ ఆధారపత్రాలు అవసరం లేదు. డెమో
stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తుంది. పరీక్షలు కూడా రెండు డెమో కాలర్లతో, మెమరీలో, Streamable HTTP ద్వారా సర్వర్‌ను నడుపుతాయి.
సుమారు 60 నుంచి 75 నిమిషాలు కేటాయించండి.

## టాస్క్‌ను ఎప్పుడు ఉపయోగించాలో తెలుసుకోండి

“దీనికి కొంత సమయం పడుతుంది” అనే సమస్యను అనేక MCP ఫీచర్లు పరిష్కరిస్తాయి. అవి వేర్వేరు
ప్రశ్నలకు సమాధానమిస్తాయి.

| యంత్రాంగం | ఇది సమాధానమిచ్చే ప్రశ్న | ఇది ఎంతకాలం ఉంటుంది |
| --- | --- | --- |
| ప్రోగ్రెస్ నోటిఫికేషన్లు | “ఈ అభ్యర్థన ఎలా సాగుతోంది?” | అభ్యర్థన ప్రతిస్పందన స్ట్రీమ్ తెరిచి ఉన్నంతసేపే. చూడండి [అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md#progress-and-cancellation). |
| సబ్‌స్క్రిప్షన్లు | “కేటలాగ్ మారినప్పుడు నాకు తెలియజేయండి.” | ఒక `subscriptions/listen` స్ట్రీమ్ తెరిచి ఉన్నంతసేపే. చూడండి [సబ్‌స్క్రిప్షన్లు](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “నేను తర్వాత మళ్లీ అడుగుతాను.” | సర్వర్ టాస్క్ స్థితిని TTL ముగిసే వరకు ఉంచుతుంది; అందువల్ల కనెక్షన్ తెగినా అది అలాగే ఉంటుంది. |
| ఐడెంపోటెన్సీ కీ లేదా ఆపరేషన్ కీ | “మీరు దీన్ని ఇప్పటికే చేశారా?” | మీ అప్లికేషన్ దాన్ని నిల్వచేసినంతకాలం. ఇది అప్లికేషన్ రూపకల్పన నిర్ణయం, MCP ఫీచర్ కాదు. |

ఐడెంపోటెన్సీ కీ మళ్లీ ప్రయత్నించిన కాల్ వల్ల సైడ్ ఎఫెక్ట్ పునరావృతం కాకుండా నిరోధిస్తుంది. టూల్
టెక్స్ట్‌గా తిరిగి ఇచ్చే జాబ్ ID అనేది సాధారణ ఫలితంలోని కంటెంట్ మాత్రమే. ఈ రెండు
సందర్భాల్లోనూ, సాధారణ MCP క్లయింట్ ఫలితం కోసం పోల్ చేయలేదు; సర్వర్ కూడా
తిరిగి ఇవ్వదు `resultType: "task"`. Tasks‌తో, ప్రోటోకాల్‌లోనే
హ్యాండిల్, పోల్ చేసే విధానం, ఇన్‌పుట్ మార్పిడి, టెర్మినల్ స్థితులు నిర్వచించబడ్డాయి; అందువల్ల
ఈ ఎక్స్‌టెన్షన్‌కు మద్దతిచ్చే ఏ క్లయింట్ అయినా టాస్క్‌ను అనుసరించగలదు.

## ఎక్స్‌టెన్షన్‌తో చర్చించి అంగీకరించండి

మీరు ఏ ఎక్స్‌టెన్షన్‌ను ఉపయోగించినా, అన్నింటికీ ఒకే నియమాలు వర్తిస్తాయి. ఈ
[వర్షనింగ్ పేజీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ఇలా చెబుతుంది:

- ఎక్స్‌టెన్షన్ ఐడెంటిఫయర్లు **తప్పనిసరిగా** ఈ `_meta` కీ నామకరణ నియమాలను, తప్పనిసరి
  ప్రిఫిక్స్‌తో పాటించాలి. ఇలా ఉన్న ఐడెంటిఫయర్ `tasks` ఒంటరిగా చెల్లదు.
- ఒక పక్షం ఎక్స్‌టెన్షన్‌కు మద్దతిచ్చి, మరొక పక్షం ఇవ్వకపోతే, మద్దతిచ్చే
  పక్షం **తప్పనిసరిగా** కోర్ ప్రోటోకాల్ ప్రవర్తనకు తిరిగి వెళ్లాలి లేదా అభ్యర్థనను తగిన లోపంతో
  తిరస్కరించాలి.
- ఎక్స్‌టెన్షన్లు **తప్పనిసరిగా** వాటి ఆశించిన ప్రత్యామ్నాయ ప్రవర్తనను నమోదు చేయాలి.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ఇంకా ఇలా చెబుతుంది:
వెండర్ ప్రిఫిక్స్ **తప్పనిసరిగా** ఉదాహరణకు
`io.modelcontextprotocol` లేదా `com.example`వంటి రివర్స్‌డ్ డొమైన్ పేరుగా ఉండాలి. అధికారిక ఎక్స్‌టెన్షన్లు
`io.modelcontextprotocol` ప్రిఫిక్స్‌ను ఉపయోగిస్తాయి.

2026-07-28లో హ్యాండ్‌షేక్ లేదు, కాబట్టి ప్రతి అభ్యర్థనలోనూ చర్చించి అంగీకరించాలి.
క్లయింట్ అభ్యర్థనలో ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

సర్వర్ అదే ఐడెంటిఫయర్‌ను `capabilities.extensions` కింద
దాని `server/discover` ఫలితంలో ప్రకటిస్తుంది. ఆ విలువ `{}` అంటే “మద్దతు ఉంది, సెట్టింగ్‌లు లేవు.”

ఈ ల్యాబ్ తన ప్రత్యామ్నాయ ప్రవర్తనను ఇలా నమోదు చేస్తుంది:

| క్లయింట్ Tasks‌ను ప్రకటించకుండా ఈ టూల్‌ను కాల్ చేస్తుంది... | సర్వర్... | కారణం |
| --- | --- | --- |
| `generate_report` | రిపోర్ట్‌ను సమకాలికంగా నడిపి, సాధారణంగా పూర్తి అయిన ఫలితాన్ని ఇస్తుంది. | కోర్ ప్రవర్తనకు తిరిగివెళ్లడం పనిచేస్తుంది, కాబట్టి సర్వర్ సున్నితంగా ప్రత్యామ్నాయానికి మారుతుంది. |
| `generate_report` తో `require_approval: true` | లోపాన్ని తిరిగి ఇస్తుంది `-32021` తో `data.requiredCapabilities.extensions`. | నడుస్తున్నప్పుడు ఆమోదం అవసరం కాబట్టి, సర్వర్ అభ్యర్థనను తిరస్కరించాలి. |
| `tasks/get`, `tasks/update`, లేదా `tasks/cancel` | లోపాన్ని తిరిగి ఇస్తుంది `-32021`. | ఎక్స్‌టెన్షన్‌ను ప్రకటించని క్లయింట్లకు ఇది తప్పనిసరి అని Tasks స్పెసిఫికేషన్ చెబుతుంది. |

SDK కూడా ప్రిఫిక్స్ నియమాన్ని అమలు చేస్తుంది. ఇలా నిర్వచించిన `Extension` సబ్‌క్లాస్
ప్రిఫిక్స్ లేని ఐడెంటిఫయర్‌తో ఉంటే, `TypeError` ను Python చదివిన వెంటనే
ఒక లోపం వస్తుంది.

## టాస్క్ ఎలా పనిచేస్తుంది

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

టాస్క్ ఎప్పుడూ ఐదు స్థితుల్లో ఒకదానిలో ఉంటుంది.

| స్థితి | టెర్మినల్ | ఏమి `tasks/get` కలిగి ఉంటుంది |
| --- | --- | --- |
| `working` | కాదు | `pollIntervalMs` సర్వర్ సూచించినప్పుడు |
| `input_required` | కాదు | `inputRequests`, పెండింగ్‌లో ఉన్న ప్రతి అభ్యర్థనను కలిగి ఉంటుంది |
| `completed` | అవును | `result`, దానికి `isError: true` |
| `failed` | అవును | `error`, టాస్క్‌ను ముగించిన JSON-RPC లోపం |
| `cancelled` | అవును | అదనంగా ఏమీ లేదు |

## ల్యాబ్‌ను నడపండి

సెటప్ చేయండి [Python పరిష్కారం](solution/python/README.md)తర్వాత, దీన్ని
`solution/python`:

```powershell
python -W error client.py
```

నుంచి నడపండి. క్లయింట్ stdio ద్వారా మూడు వేర్వేరు సర్వర్ ప్రాసెస్‌లను ప్రారంభిస్తుంది. ఈ మూడూ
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
| `protocolVersion` | క్లయింట్, సర్వర్ 2026-07-28ను ఉపయోగించాయి. |
| `withoutExtension` | సమ్మతించకుండా చేసినప్పుడు, అదే టూల్ సాధారణ ఫలితాన్ని ఇచ్చింది. టాస్క్ సృష్టించబడలేదు. |
| `approvalWithoutExtension` | టాస్క్ లేకుండా పూర్తి చేయలేని కాల్‌ను `-32021`. |
| `handle` | తో తిరస్కరించారు. సమ్మతించిన తర్వాత, సర్వర్ టాస్క్ హ్యాండిల్‌ను ఇచ్చింది. క్లయింట్ దాన్ని సేవ్ చేసి కనెక్షన్‌ను నిలిపివేసింది. |
| `input requested` | కొత్త సర్వర్ ప్రాసెస్‌తో మాట్లాడిన కొత్త క్లయింట్, సేవ్ చేసిన హ్యాండిల్‌ను పోల్ చేసి, టాస్క్‌కు ఆమోదం అవసరమని గుర్తించింది. |
| `resumed` | ఆమోదం తర్వాత, అదే రిపోర్ట్ టెక్స్ట్‌తో టాస్క్ పూర్తయింది. |

### వైర్ ట్రేస్‌ను చదవండి

Streamable HTTP ద్వారా నడిపిన రన్ ఇక్కడ సేవ్ చేయబడింది:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ఇందులో ఎనిమిది మార్పిడులు కనిపిస్తాయి: `server/discover`, ఒక `tools/call` ను తిరిగి ఇచ్చే
టాస్క్, నాలుగు `tasks/get` పోల్స్, ఒక `tasks/update`, మరియు చివరి `tasks/get`.
ప్రతి అభ్యర్థనలో `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ఉంటుంది `_meta`. టాస్క్ IDలను `<taskId>`తో భర్తీ చేశారు. ఇక్కడ
ఇన్‌పుట్ కోసం వేచి ఉన్న టాస్క్‌ను గుర్తించే పోల్ ఉంది:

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

ఈ భాగంలో కొన్ని ఫీల్డ్‌లు చూపలేదు; ఉదాహరణకు `createdAt`, `ttlMs`,
ఎలిసిటేషన్‌ `requestedSchema`, అలాగే సర్వర్‌ `_meta`. గమనించండి,
`tasks/get` ఫలితం `resultType: "complete"`ను ఉపయోగిస్తుంది. కేవలం `CreateTaskResult`
నుంచి వచ్చే `tools/call` మాత్రమే `"task"`.

కమిట్ చేసిన ట్రేస్‌ను తనిఖీ చేయడానికి, నడపండి `python -W error wire_trace.py --check`
నుంచి `solution/python`.

## నియమాలను తెలుసుకోండి

ఈ నియమాలు కింది వాటి నుంచి వచ్చాయి:
[Tasks స్పెసిఫికేషన్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
పట్టిక వేరేలా చెప్పిన చోట మినహా. కీలక పదాలు స్పెసిఫికేషన్‌లో ఉన్నట్లుగానే ఉన్నాయి.

| నియమం | కీలక పదం | ల్యాబ్‌లో కనిపించే చోటు | మూలం |
| --- | --- | --- | --- |
| సర్వర్ `CreateTaskResult` ఆ అభ్యర్థనలో ఎక్స్‌టెన్షన్‌ను చేర్చని క్లయింట్‌కు తిరిగి ఇస్తుంది | **తప్పనిసరిగా చేయకూడదు** | `intercept_tool_call` ముందుగా అభ్యర్థనలో ప్రకటించిన ఎక్స్‌టెన్షన్‌లను తనిఖీ చేస్తుంది. | [సామర్థ్య చర్చలు][spec-negotiation] |
| సర్వర్ `CreateTaskResult` తన అభీష్టం మేరకు, ప్రతి అభ్యర్థనకు విడిగా తిరిగి ఇస్తుంది | **చేయవచ్చు** | `word_count` ఎల్లప్పుడూ వెంటనే సమాధానమిస్తుంది. `generate_report` టాస్క్‌ను తిరిగి ఇస్తుంది. | [సామర్థ్య చర్చలు][spec-negotiation] |
| ప్రకటించిన క్లయింట్ ఈ రెండింటిలో ఏదైనా నిర్వహించడానికి సిద్ధంగా ఉంటుంది: `CallToolResult` లేదా `CreateTaskResult` | **తప్పనిసరి** | `TasksClientExtension` అని ప్రకటిస్తుంది `resultType: "task"`. | [సామర్థ్య చర్చలు][spec-negotiation] |
| టాస్క్ లేకుండా, ఎక్స్‌టెన్షన్‌ను ప్రకటించని క్లయింట్‌కు సేవలందించలేని సర్వర్ `-32021` ను తిరిగి ఇచ్చి, ఎక్స్‌టెన్షన్ పేరును పేర్కొంటుంది | **తప్పనిసరి** | `require_approval` సమ్మతి లేకుండా | [సామర్థ్య చర్చలు][spec-negotiation] |
| `resultType` లో `"task"` ఉంటుంది `CreateTaskResult` మరియు ఇతర ఫలితాల్లో ఎప్పుడూ ఉండదు | **తప్పనిసరి**, **తప్పనిసరిగా ఉండకూడదు** | హ్యాండిళ్లు `"task"`. `tasks/*` ఫలితాలు `"complete"`. | [బహురూప ఫలితాలు][spec-polymorphic] |
| సర్వర్ `CreateTaskResult` టాస్క్ శాశ్వతంగా సృష్టించిన తర్వాత మాత్రమే తిరిగి ఇస్తుంది | **తప్పనిసరిగా చేయకూడదు** | హ్యాండిల్ తిరిగి ఇచ్చే ముందు SQLite ఇన్‌సర్ట్ కమిట్ అవుతుంది. | [టాస్క్ సృష్టి][spec-creation] |
| క్లయింట్లు `pollIntervalMs`ను పాటిస్తాయి; టాస్క్ నడుస్తున్నప్పుడు అది మారవచ్చు | **చేయాలి**, **చేయవచ్చు** | `TaskClient.wait` ఇది తాజా విరామాన్ని ఉపయోగిస్తుంది: పని చేస్తున్నప్పుడు 250 ms, ఇన్‌పుట్ కోసం వేచి ఉన్నప్పుడు 1000 ms. | [టాస్క్ పోలింగ్][spec-polling] |
| పునఃప్రారంభించిన తర్వాత పోలింగ్ కొనసాగించేందుకు క్లయింట్లు టాస్క్ IDలను నిల్వచేస్తాయి | **చేయాలి** | `save_handle` మరియు `load_handle` | [టాస్క్ పోలింగ్][spec-polling] |
| కోసం `input_required`, `inputRequests` పెండింగ్‌లో ఉన్న ప్రతి అభ్యర్థనను కలిగి ఉంటుంది | **తప్పనిసరి** | `tasks/get` తిరిగి ఇస్తుంది `approval-1` దానికి సమాధానం ఇచ్చే వరకు. | [టాస్క్ పోలింగ్][spec-polling] |
| క్లయింట్లు ప్రతి `inputRequests` ఎంట్రీని, దానికి సమానమైన స్వతంత్ర అభ్యర్థనలాగే పరిగణిస్తాయి | **తప్పనిసరి** | డిఫాల్ట్ సమాధాన విధానం, `decline_all`వ్యక్తి సమీక్షించని దేనినైనా తిరస్కరిస్తుంది. | [టాస్క్ అప్‌డేట్ అభ్యర్థనలు][spec-update] |
| ప్రతి `inputRequests` కీ టాస్క్ మొత్తం వ్యవధిలో ప్రత్యేకంగా ఉంటుంది | **తప్పనిసరి** | `approval-1` ఒక్కసారి మాత్రమే జారీ అవుతుంది. క్లయింట్ ప్రతి కీకి ఒక్కసారే సమాధానం ఇస్తుంది. | [టాస్క్ అప్‌డేట్ అభ్యర్థనలు][spec-update] |
| సర్వర్ అంగీకరిస్తుంది `tasks/update` ఖాళీ ఫలితంతో, పెండింగ్‌లో లేని కీలను పట్టించుకోదు | **తప్పనిసరి**, **చేయాలి** | తెలియని, మళ్లీ వచ్చిన కీలను అంగీకరిస్తారు, కానీ అవి ఎలాంటి ప్రభావం చూపవు. | [టాస్క్ నవీకరణ అభ్యర్థనలు][spec-update] |
| రద్దు కోసం ఉపయోగించేది `tasks/cancel`, ఎప్పుడూ కాదు `notifications/cancelled` | **చేయకూడదు** | `TaskClient.cancel` | [టాస్క్ రద్దు][spec-cancel] |
| రద్దు అంగీకారం తర్వాత, స్థితి అలాగే ఉండవచ్చు `working` మరియు దీనికి భిన్నమైన స్థితిలో ముగియవచ్చు `cancelled` | **చేయవచ్చు** | పని చేస్తున్న టాస్క్ తదుపరి దశలో ఆగుతుంది. పూర్తయిన టాస్క్ అలాగే ఉంటుంది `completed`. | [టాస్క్ రద్దు][spec-cancel] |
| `failed` తో ఉన్న టూల్ ఫలితానికి ఎప్పుడూ ఉపయోగించబడదు `isError: true`. విఫలమైన టాస్క్‌లో `error`, మరియు ఇందులో ఉండాలి `statusMessage` | **చేయకూడదు**, **తప్పనిసరిగా చేయాలి**, **చేయాలి** | తిరస్కరించిన ఆమోదం `completed` తో ఉంటుంది `isError`. రెండరర్ లోపం `failed` తో ఉంటుంది `-32603`. | [టాస్క్ అమలు లోపాలు][spec-exec-errors] |
| Streamable HTTPలో, క్లయింట్ సెట్ చేస్తుంది `Mcp-Name` కు `params.taskId` కోసం `tasks/get`, `tasks/update`, మరియు `tasks/cancel` | **తప్పనిసరిగా** | అభ్యర్థన మోడళ్లు సెట్ చేస్తాయి `name_param = "taskId"`, కాబట్టి SDK హెడర్‌ను నింపుతుంది. | [రూటింగ్ హెడర్లు][spec-routing] |
| చెల్లని లేదా తెలియని `taskId` తిరిగి ఇస్తుంది `-32602` | **తప్పనిసరిగా** కోసం `tasks/get`, **చేయాలి** నవీకరణ, రద్దు కోసం | మూడు పద్ధతులూ తిరిగి ఇస్తాయి `-32602` "Failed to retrieve task: Task not found". | [ప్రోటోకాల్ లోపాలు][spec-protocol-errors] |
| ప్రకటించని క్లయింట్ పంపితే `tasks/get`, `tasks/update`, లేదా `tasks/cancel` పొందుతుంది `-32021` | **తప్పనిసరి** | `_load` SDK యొక్క `require_client_extension`. | [ప్రోటోకాల్ లోపాలు][spec-protocol-errors] |
| టాస్క్ IDలకు తగినంత ఎంట్రోపీ ఉంటుంది; అందువల్ల మూడో పక్షం వాటిని ఊహించలేదు | **తప్పనిసరి** | `secrets.token_urlsafe(32)` | [భద్రతా అంశాలు][spec-security] |
| సర్వర్ ప్రతి టాస్క్ అభ్యర్థననూ ప్రామాణీకరించి, అనుమతిని నిర్ధారిస్తుంది | **తప్పనిసరి** | ప్రతి టాస్క్ దాని యజమానితో పాటు నిల్వ చేయబడుతుంది; ఆ యజమాని కోసమే లోడ్ చేయబడుతుంది. | [భద్రతా అంశాలు][spec-security] |
| TTL ముగిసిన తర్వాత, సర్వర్ టాస్క్‌ను ఇలా గుర్తించవచ్చు `failed` మరియు దాన్ని తొలగించవచ్చు | **చేయవచ్చు** | ల్యాబ్ గడువు ముగిసిన టాస్క్‌ను తొలగించి, ఇలా తిరిగి ఇస్తుంది `-32602` "Task has expired". | [టాస్క్ పోలింగ్][spec-polling] |
| HTTPలో, సర్వర్ తిరస్కరిస్తుంది `Mcp-Name` బాడీతో సరిపోని హెడర్‌ను HTTP 400తో, అలాగే `-32020` | **తప్పనిసరి** (కోర్) | `check_routing_header` | [Streamable HTTP సర్వర్ ధ్రువీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ఈ ల్యాబ్‌లోని అభ్యాసం

ఈ ఎంపికలు స్పెక్‌లోని తప్పనిసరి నిబంధనలు కావు. ఇవి ఇంజినీరింగ్ అభ్యాసాలు; ఇవి
ల్యాబ్‌ను మరింత సురక్షితంగా లేదా అనుసరించడానికి సులభంగా చేస్తాయి.

- **మరొక కాలర్‌కు చెందిన టాస్క్‌కూ అదే లోపం.** స్పెక్ ప్రకారం
  ప్రతి టాస్క్ అభ్యర్థనలోనూ అనుమతి తనిఖీ చేయాలి; అయితే
  తప్పు కాలర్‌కు ఏ లోపం చూపాలో స్పెక్ నిర్దేశించదు. ల్యాబ్, లేని టాస్క్‌కు ఇచ్చే `-32602` అదే "Task not found" లోపాన్ని ఇస్తుంది
  , అందువల్ల వేరొకరి టాస్క్ ఉందో లేదో కాలర్ తెలుసుకోలేడు
  ఉందని.
- **జిట్టర్‌తో బ్యాక్‌ఆఫ్.** సర్వర్ ఒక విరామాన్ని సూచించినప్పుడు, క్లయింట్
  ఆ సమయం పాటు వేచి ఉండి, దానికి గరిష్ఠంగా 10% వరకు యాదృచ్ఛిక జిట్టర్‌ను జోడిస్తుంది; దీనివల్ల అనేక
  క్లయింట్ల అభ్యర్థనలు వేర్వేరు సమయాల్లో జరుగుతాయి. సూచన లేకపోతే, అది 1 సెకను నుంచి గరిష్ఠంగా 30
  సెకన్ల వరకు బ్యాక్‌ఆఫ్‌ను పెంచుతుంది.
- **`Mcp-Name` ధ్రువీకరణ `tasks/*`.** కోర్ హెడర్ పట్టికలో
  `Mcp-Name` మాత్రమే జాబితా చేయబడింది `tools/call`, `resources/read`, మరియు `prompts/get`, అలాగే
  SDK ఆ పద్ధతులనే తనిఖీ చేస్తుంది. Tasks స్పెక్ క్లయింట్లు
  పంపాలని నిర్దేశిస్తున్నందున `Mcp-Name` రూటింగ్ కోసం, ల్యాబ్ కోర్ సర్వర్ ధ్రువీకరణ
  నియమాన్ని `tasks/*` కూడా వర్తింపజేస్తుంది; దీనివల్ల రూటర్, సర్వర్‌లకు
  అభ్యర్థన ఏ టాస్క్‌కు సంబంధించినదనే విషయంలో ఎప్పుడూ భిన్నాభిప్రాయం ఉండదు.
- **ఆలస్యంగా పనిచేసే వర్కర్.** అనుకరణ నివేదికను లోడ్ చేసిన ప్రతిసారీ, గడియారం ఆధారంగా ఒక్కో దశ ముందుకు తీసుకెళ్తుంది.
  దీంతో పరీక్షల ఫలితాలు నిర్ణీతంగా ఉంటాయి.
  నిజమైన సర్వర్ పనిని బ్యాక్‌గ్రౌండ్‌లో లేదా క్యూలో నడుపుతుంది.
- **SQLite నిల్వ.** టాస్క్ రీస్టార్ట్‌ తర్వాత కూడా ఉంటుందని నిరూపించడానికి SQLite సరిపోతుంది.
  అనేక సర్వర్ ఇన్‌స్టెన్స్‌లతో కూడిన డిప్లాయ్‌మెంట్‌కు భాగస్వామ్య నిల్వ అవసరం
  లేదా `Mcp-Name` టాస్క్‌ను ఉంచుకున్న ఇన్‌స్టెన్స్‌కు రూట్ చేయడం అవసరం.
- **stdioలో స్థానిక ప్రిన్సిపల్.** stdioలో ప్రామాణీకరణ ఉండదు, కాబట్టి ప్రతి
  stdio టాస్క్ స్థానిక వినియోగదారుకు చెందుతుంది. HTTPలో, టాస్క్‌లు
  ప్రామాణీకరించబడిన కాలర్‌కు చెందుతాయి.
- **స్థిర డెమో టోకెన్‌లు.** HTTP పరీక్షలు అంగీకరిస్తాయి `alice-token` మరియు
  `bob-token`. నిజమైన సర్వర్, ఆథరైజేషన్ సర్వర్
  జారీ చేసిన టోకెన్‌లను ధ్రువీకరిస్తుంది.

> [!WARNING]
> టాస్క్ ID ఉండటం వల్ల కాలర్‌కు ఆ టాస్క్‌ను చూసే అనుమతి ఉందని నిరూపితం కాదు. స్పెక్
> సర్వర్ తన నిల్వ చేసిన స్థితికి టాస్క్ IDలను బేరర్ టోకెన్‌లుగా పరిగణించడానికి అనుమతిస్తుంది; అయితే
> ప్రతి టాస్క్ అభ్యర్థనలోనూ ప్రామాణీకరణ, అనుమతి తనిఖీ చేయాలని అది ఇప్పటికీ కోరుతుంది
> ప్రతి టాస్క్‌ను దాన్ని సృష్టించిన కాలర్‌తో అనుసంధానించండి.

## సర్వర్‌ను అర్థం చేసుకోండి

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ఒక ఎక్స్‌టెన్షన్ తరగతిని నిర్వచిస్తుంది.
`intercept_tool_call` SDK యొక్క సాధారణ టూల్ హ్యాండ్లింగ్‌కు ముందు నడుస్తుంది; కాబట్టి అది
ఫలిత ఆకారాన్ని ఎంచుకోగలదు:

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
`MethodBinding` SDK, ప్రోటోకాల్ వెర్షన్
2026-07-28లో మాత్రమే అందించే ఆబ్జెక్ట్‌లు. ప్రతి టాస్క్ పద్ధతీ టాస్క్‌ను ఒకే విధంగా, ఈ క్రమంలో లోడ్ చేస్తుంది:

1. తనిఖీ చేయండి `Mcp-Name` సరిపోతుందో లేదో `params.taskId` HTTPలో.
2. ఈ అభ్యర్థన ఎక్స్‌టెన్షన్‌ను ప్రకటించిందో లేదో తనిఖీ చేయండి.
3. ఆ టాస్క్ యజమాని అయిన కాలర్‌కు మాత్రమే టాస్క్‌ను లోడ్ చేయండి.
4. TTL గడువు ముగిసినట్లయితే, టాస్క్‌ను తొలగించి లోపాన్ని తిరిగి ఇవ్వండి.
5. అనుకరణ పనిని ప్రస్తుత సమయానికి ముందుకు తీసుకెళ్లండి.

`tasks/cancel` ఉద్దేశాన్ని మాత్రమే నమోదు చేస్తుంది. పని చేస్తున్న టాస్క్ తదుపరి
దశ సరిహద్దు వద్ద ఆగుతుంది. ఇన్‌పుట్ కోసం వేచి ఉన్న టాస్క్‌లో ప్రస్తుతం పని జరగడం లేదు, కాబట్టి దాన్ని
వెంటనే రద్దు చేస్తారు. ఇప్పటికే ముగిసిన టాస్క్ తన తుది స్థితిలోనే ఉంటుంది.

ల్యాబ్ అమలు చేయదు `tasks/result` లేదా `tasks/list`. అవి
పాత ప్రయోగాత్మక tasks APIకి చెందినవి; ఈ ఎక్స్‌టెన్షన్‌లో లేవు.

## క్లయింట్‌ను అర్థం చేసుకోండి

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) టాస్క్‌ను ఉపయోగించడానికి మీకు రెండు మార్గాలను అందిస్తుంది.

- **పారదర్శక.** `TasksClientExtension` ఎక్స్‌టెన్షన్‌ను ప్రకటించి,
  ఫలితాలను `resultType: "task"`. `Client.call_tool` తర్వాత టాస్క్‌ను పోలింగ్ చేస్తుంది
  మరియు తుది `CallToolResult`ని తిరిగి ఇస్తుంది; కాబట్టి మీ కోడ్
  టాస్క్ ఉపయోగించని కాల్‌లాగే కనిపిస్తుంది.
- **స్పష్టమైన.** `session.call_tool(..., allow_claimed=True)` ముడి
  హ్యాండిల్‌ను తిరిగి ఇస్తుంది. దాన్ని భద్రపరచి, తర్వాత దానికి పంపండి `TaskClient.wait`, ఇది పోలింగ్ చేసి,
  ప్రతి ఇన్‌పుట్ అభ్యర్థనకూ ఒక్కసారి సమాధానం ఇచ్చి, తుది స్థితిని తిరిగి ఇస్తుంది.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` తుది స్థితి చేరిన టాస్క్‌ను దానిలోకి మార్చుతుంది `tools/call` తిరిగి
ఇచ్చేది. ఇది `MCPError` కోసం `failed` మరియు `TaskCancelledError` కోసం
`cancelled`.

> [!NOTE]
> డెమో ఇన్‌పుట్ అభ్యర్థనను ఆటోమేటిక్‌గా ఆమోదిస్తుంది, తద్వారా అది మీ
> జోక్యం లేకుండా నడుస్తుంది. నిజమైన హోస్ట్‌లో, నేరుగా
> అభ్యర్థన చేసినట్లే, ఎలిసిటేషన్‌ను ఒక వ్యక్తికి చూపించండి. `elicitation/create` టాస్క్ అనేది అధిక-విశ్వాస ఛానెల్ కాదు.

## ప్రవర్తనను ధ్రువీకరించండి

నుండి [`solution/python`](solution/python/README.md), 21 పరీక్షలను నడపండి
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

చాలా పరీక్షలు ప్రతికూల సందర్భాన్నీ తనిఖీ చేస్తాయి; కాబట్టి ప్రవర్తనలో లోపం వస్తే సరైన కారణంతో అవి విఫలమవుతాయి.
ప్రవర్తన విఫలమైతే.

| పరీక్ష | అది నిరూపించేది |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ఆప్టిన్ లేకుండా, కాల్ పూర్తి ఫలితాన్ని ఇస్తుంది; టాస్క్ స్టోర్ ఖాళీగానే ఉంటుంది. అదే కాల్‌కు ఆప్టిన్ ఇస్తే ఒక టాస్క్ సృష్టించబడుతుంది. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, మరియు `tasks/cancel` ప్రకటించని క్లయింట్ నుంచి వచ్చినవి `-32021` ను తిరిగి ఇస్తాయి; ఎక్స్‌టెన్షన్ పేరును సూచిస్తాయి. తిరస్కరించిన రద్దు ఎలాంటి ప్రభావమూ చూపదు. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | టాస్క్ లేకుండా నడవలేని కాల్ తిరస్కరించబడుతుంది; టాస్క్ ఏదీ సృష్టించబడదు. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28లో ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది. ప్రిఫిక్స్ లేని ఐడెంటిఫయర్ తిరస్కరించబడుతుంది. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ఆప్టిన్ చేసిన క్లయింట్‌కు తక్షణ ఫలితం అందుతుంది `word_count` నుంచి, అలాగే టాస్క్ అందుతుంది `generate_report`నుంచి. చెల్లని ఆర్గ్యుమెంట్‌లు టాస్క్‌గా కాకుండా టూల్ లోపాన్ని ఇస్తాయి. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` టాస్క్ యొక్క తుది ఫలితాన్ని తిరిగి ఇస్తుంది. |
| `test_task_survives_client_and_server_restart` | అదే SQLite ఫైల్‌ను ఉపయోగించే కొత్త సర్వర్, కొత్త క్లయింట్ భద్రపరిచిన హ్యాండిల్‌ను పునఃప్రారంభించి పని పూర్తి చేస్తాయి. భద్రపరిచిన హ్యాండిల్‌లో యజమాని వివరాలు ఉండవు. ఖాళీ స్టోర్ "Task not found"ను ఇస్తుంది. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | జిట్టర్‌ను ఆపి, నకిలీ గడియారాన్ని ఉపయోగించినప్పుడు, క్లయింట్ సూచించిన విరామాల పాటు ఖచ్చితంగా వేచి ఉంటుంది (ఇన్‌పుట్ కోసం వేచి ఉన్నప్పుడు మొదట 250 ms, తర్వాత 1000 ms). ప్రతి `tasks/*` అభ్యర్థనలో దాని టాస్క్ ID ఉంటుంది `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | అభ్యాసం: జిట్టర్ సమయాన్ని మాత్రమే పెంచుతుంది; అది 10%లోపే ఉంటుంది. సూచన లేకపోతే, ఆలస్యం 30 సెకన్ల వరకు రెట్టింపు అవుతుంది. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | తప్పు లేదా లేని `Mcp-Name` HTTP 400ను ఇస్తుంది; అలాగే `-32020`. సరైనది టాస్క్‌ను తిరిగి ఇస్తుంది. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` సమాధానమిస్తుంది `approval-1`, ఆపై టాస్క్ మళ్లీ ప్రారంభమై పూర్తవుతుంది. తెలియని, మళ్లీ వచ్చిన కీలను పట్టించుకోరు. |
| `test_declined_input_completes_with_tool_error_not_failed` | తిరస్కరించిన ఆమోదం ముగుస్తుంది `completed` గా `isError: true`, ఇలా కాదు `failed`. |
| `test_completed_task_carries_the_tool_result` | పూర్తయిన టాస్క్‌లో టూల్ ఫలితం ఉంటుంది. పని చేస్తున్న టాస్క్‌లో ఇంకా ఫలితం ఉండదు. |
| `test_failed_task_carries_the_json_rpc_error` | విఫలమైన టాస్క్‌లో `-32603` మరియు స్థితి సందేశం ఉంటాయి. `final_result` దాన్ని విసురుతుంది. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | రద్దు అంగీకారం తర్వాత కూడా, టాస్క్ `working`గానే ఉంటుంది. అది `cancelled` తదుపరి దశ తర్వాత మాత్రమే. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | పూర్తయిన టాస్క్‌ను రద్దు చేసినా, దాని స్థితి `completed`గానే ఉంటుంది. ఇన్‌పుట్ కోసం వేచి ఉన్న టాస్క్ వెంటనే రద్దవుతుంది. |
| `test_different_principal_is_denied_the_handle` | సరైన టాస్క్ ID ఉన్న వేరొక కాలర్‌కు, మూడు టాస్క్ పద్ధతుల నుంచీ "Task not found" వస్తుంది. యజమాని టాస్క్ మాత్రం పూర్తవుతుంది. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | తెలియని, గడువు ముగిసిన టాస్క్ IDలు తిరిగి ఇస్తాయి `-32602`, గడువు ముగిసిన టాస్క్ తొలగించబడుతుంది. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | కమిట్ చేసిన ట్రేస్ ప్రతి అభ్యర్థనలోనూ 2026-07-28ను పంపింది. తగ్గించిన వెర్షన్ లేదా లేని `Mcp-Name` గుర్తించబడుతుంది. |
| `test_fresh_capture_matches_the_committed_trace` | కొత్త క్యాప్చర్ కమిట్ చేసిన ట్రేస్‌తో సరిపోతుంది. |
| `test_documented_client_resumes_in_new_processes` | `client.py` నిజమైన సబ్‌ప్రాసెస్‌లలో నడుస్తుంది, ముందుగా చూపిన నివేదికను ముద్రిస్తుంది, దాని స్థితి డైరెక్టరీని తొలగిస్తుంది. |

## సమస్య పరిష్కారం

| లక్షణం | కారణం, పరిష్కారం |
| --- | --- |
| `-32021` "Client did not declare required extension" | అభ్యర్థన ప్రకటించలేదు `io.modelcontextprotocol/tasks`. పంపండి `extensions=[TasksClientExtension()]` కు `Client`. ప్రకటన ప్రతి అభ్యర్థనకూ విడిగా ఉంటుంది; కాబట్టి ప్రతి టాస్క్ అభ్యర్థనలోనూ అది ఉండాలి. |
| `-32602` "Failed to retrieve task: Task not found" | ID తప్పు, టాస్క్ వేరొక కాలర్‌కు చెందింది, లేదా సర్వర్ వేరే `--db` ఫైల్‌తో ప్రారంభించబడింది. |
| `-32602` "Failed to retrieve task: Task has expired" | టాస్క్ యొక్క 15 నిమిషాల TTL ముగిసింది. కొత్త టాస్క్ ప్రారంభించండి. |
| HTTP 400తో `-32020` | `Mcp-Name` సరిపోలడం లేదు `params.taskId`. హెడర్‌ను మీ కోసం సెట్ చేసే `client.py`నుంచి టాస్క్ అభ్యర్థన మోడళ్లను పంపండి. |
| `UnexpectedClaimedResult` | మీరు కాల్ చేశారు `session.call_tool` లేని టాస్క్ ఫలితంపై `allow_claimed=True`. ఉపయోగించండి `Client.call_tool`, లేదా పంపండి `allow_claimed=True` మరియు హ్యాండిల్‌ను మీరే నిర్వహించండి. |
| `test_fresh_capture_matches_the_committed_trace` SDK అప్‌గ్రేడ్ తర్వాత విఫలమవుతుంది | ట్రేస్‌లో SDK క్లయింట్ పేరు, వెర్షన్ నమోదు అవుతాయి. దీన్ని దీనితో మళ్లీ రూపొందించి `python -W error wire_trace.py` తేడాలను సమీక్షించండి. |

## ఇది దేనికి బదులుగా వస్తుంది

2025-11-25 స్పెసిఫికేషన్‌లో ప్రయోగాత్మకమైన
[టాస్క్‌ల యుటిలిటీ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
కోర్ ప్రోటోకాల్‌లో ఉండేది. అది అభ్యర్థనలో `task` పారామీటర్‌ను, బ్లాకింగ్
`tasks/result` మెథడ్‌ను ఉపయోగించింది; అలాగే `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) తరలించింది
టాస్క్‌లను ఈ ఎక్స్‌టెన్షన్‌లోకి తీసుకొచ్చి, డిజైన్‌ను మార్చింది:

- ప్రతి అభ్యర్థనకు టాస్క్‌ను తిరిగి ఇవ్వాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. క్లయింట్ కేవలం
  టాస్క్‌ను నిర్వహించగలదని ప్రకటిస్తుంది.
- `tasks/get` చివరి ఫలితాన్ని నేరుగా తిరిగి ఇస్తుంది, కాబట్టి `tasks/result`.
- ఏదీ లేదు `tasks/list`, అందువల్ల ఒక కాలర్ మరొక కాలర్‌కు చెందిన
  టాస్క్‌లను కనుగొనలేదు.
- మధ్యలో ఇచ్చే ఇన్‌పుట్‌ కోసం `inputRequests` మరియు `tasks/update`లను ఉపయోగిస్తారు; ఇవే ఆకృతులు
  బహుళ రౌండ్-ట్రిప్ అభ్యర్థనల్లో ఉంటాయి.

ఈ ఎక్స్‌టెన్షన్ ప్రయోగాత్మక సంస్కరణతో వైర్-అనుకూలంగా లేదు. పాత
ఉదాహరణలను `tasks/result` లేదా `tasks/list` ప్రస్తుత ఇంప్లిమెంటేషన్‌లోకి కాపీ చేయవద్దు. ఈ ల్యాబ్ సర్వర్ రెండు మెథడ్‌లకూ
మెథడ్ `-32601` నాట్
ఫౌండ్ అని సమాధానమిస్తుంది.

ఈ ల్యాబ్,
[అధునాతన ప్రోటోకాల్ ఫీచర్లు](../mcp-protocol-features/README.md#logging-and-extensions),
లోని Tasks పేరాగ్రాఫ్‌కు అనుసరణగా చేసే ప్రయోగాత్మక పని; ఆ పేరాగ్రాఫ్‌లో ఉద్దేశపూర్వకంగా Tasks గురించి ప్రస్తావించలేదు. ఇతర Beta ఎక్స్‌టెన్షన్‌ల కోసం, చూడండి
[Beta ఎక్స్‌టెన్షన్‌లు](../mcp-beta-extensions/README.md).

## పరిమితులు

ఈ అంశాలను పరీక్షించలేదు. వీటిని **ధృవీకరించనివి**.

- ఇతర భాషలు. ఇక్కడ Python పరిష్కారానికి మాత్రమే డాక్యుమెంటేషన్ ఉంది.
- నిజమైన OAuth, TLS, నెట్‌వర్క్ లిజనర్‌లు. HTTP పరీక్షల్లో ఇన్-మెమరీ
  ASGI ట్రాన్స్‌పోర్ట్, స్థిరమైన డెమో టోకెన్‌లు ఉపయోగిస్తారు.
- `notifications/tasks` ద్వారా `subscriptions/listen`సర్వర్ **చేయవచ్చు** పంపవచ్చు
  ఈ విధంగా టాస్క్ స్థితిని, కానీ ఈ ల్యాబ్‌లో పోలింగ్ మాత్రమే జరుగుతుంది.
- పోలింగ్ చేసే క్లయింట్లు,
  `pollIntervalMs`.
- ద్వారా రూటింగ్ `Mcp-Name` అనేక సర్వర్ ఇన్‌స్టాన్స్‌లలో.
- ది `-32601` కోసం ప్రతిస్పందనలను `tasks/result` మరియు `tasks/list` పరిశీలించారు
  పరీక్షతో కాకుండా, మాన్యువల్ అభ్యర్థనతో.

## మూలాల వివరాలు

- [Tasks ఎక్స్‌టెన్షన్ అవలోకనం](https://modelcontextprotocol.io/extensions/tasks/overview)
  మరియు [ఎక్స్‌టెన్షన్‌ల అవలోకనం](https://modelcontextprotocol.io/extensions/overview),
  ఇవి Beta దశను తెలియజేస్తాయి. దశలను నిర్వచించేది
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks స్పెసిఫికేషన్, స్కీమా; వీటిని ఈ `modelcontextprotocol/ext-tasks`
  కమిట్‌కు `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  మరియు
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks ఎక్స్‌టెన్షన్](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  మరియు [SEP-2133: ఎక్స్‌టెన్షన్‌లు](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 పేజీలు:
  [ఎక్స్‌టెన్షన్ చర్చలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [ఎర్రర్ కోడ్‌లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  మరియు [Streamable HTTP సర్వర్ ధ్రువీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ఇన్‌స్టాల్ చేసిన వీల్): `mcp/server/extension.py` (`MethodBinding`,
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