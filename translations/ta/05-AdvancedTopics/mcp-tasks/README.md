# Tasks நீட்டிப்பு: promise அல்ல, ஒரு task-ஐத் திருப்பி வழங்குதல்

இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

சில கருவி அழைப்புகள், வாடிக்கையாளர் காத்திருக்க வேண்டிய நேரத்தைவிட அதிக நேரம் எடுத்துக்கொள்ளும். Tasks
நீட்டிப்பைப் பயன்படுத்தி, ஒரு சேவையகம் பதிலாக `tools/call` ஒரு task கைப்பிடியை வழங்கலாம்;
முடிவை அல்ல. உங்கள் வாடிக்கையாளர் அந்தக் கைப்பிடியைச் சேமித்து, இணைப்பைத் துண்டித்து, பின்னர் மீண்டும் கேட்கும்.
மறுதொடக்கம் செய்த பிறகும் அது கேட்கலாம்.

ஒரு task-ஐ கோட் டெபாசிட் ரசீதைப் போல நினைத்துப் பாருங்கள். உங்கள் மேலங்கியைக் கொடுத்துவிட்டு, கவுண்டரில் காத்திருப்பதற்குப் பதிலாக ஒரு
ரசீதைப் பெறுகிறீர்கள். நீங்கள் அங்கிருந்து சென்று, அந்த ரசீதை மட்டும் எடுத்துக்கொண்டு திரும்பி வந்து, உங்கள் மேலங்கி தயாராகிவிட்டதா என்று
கேட்கலாம். ஆனால் அந்த ரசீது மேலங்கி உங்களுடையது என்பதை நிரூபிக்காது; ஆகவே பணியாளர் நீங்கள் யார் என்பதைச் சரிபார்க்கிறார்.
அதனால் பணியாளர் இன்னும் நீங்கள் யார் என்பதைச் சரிபார்க்கிறார்.

> [!IMPORTANT]
> Tasks என்பது அதிகாரப்பூர்வமான MCP **நீட்டிப்பு**, மைய நெறிமுறையின் பகுதி அல்ல. இதில்
> [நீட்டிப்புகள் பற்றிய கண்ணோட்டம்](https://modelcontextprotocol.io/extensions/overview)
> இதை **பீட்டா**, நிலையிலிருந்து Core நிலையை நோக்கிச் செல்வதாகப் (குறிப்பிடுகிறது; 2026-12-04 அன்று சரிபார்க்கப்பட்டது; அந்தப் பக்கம்
> இந்த நிலை எப்போது வரும் என்று குறிப்பிடவில்லை). வாடிக்கையாளர்களும் சேவையகங்களும் இதை
> ஒப்புக்கொண்ட பிறகே பயன்படுத்துகின்றன. Python SDK 2.3.0-இல் Tasks-க்கான உள்ளமைக்கப்பட்ட செயலாக்கம் இல்லை.
> அதில் இருப்பவை பழைய 2025-11-25 சோதனைக்குரிய task வகைகள் மட்டுமே. இந்த ஆய்வகம்
> SDK-யின் நீட்டிப்பு ஹூக்குகளைப் பயன்படுத்தி, நீட்டிப்பின் wire ஒப்பந்தத்தைத் தானே
> செயல்படுத்துகிறது: `Extension` மற்றும் `MethodBinding` சேவையகத்தில், மேலும் `ClientExtension`
> மற்றும் `ResultClaim` வாடிக்கையாளரில்.

## கற்றல் நோக்கங்கள்

- இதற்குத் தன்னார்வமாக ஒப்புதல் அளித்து `io.modelcontextprotocol/tasks` ஒவ்வொரு கோரிக்கையிலும் பயன்படுத்துதல்; ஒப்புதல் அளிக்காத வாடிக்கையாளருக்கு
  சேவையகம் ஒருபோதும் Tasks-ஐப் பயன்படுத்தாது என்பதை உறுதிப்படுத்துதல்.
- ஒரே கருவியிலிருந்து வரும் இரண்டு வகையான முடிவுகளையும் கையாளுதல்: உடனடியாக வரும் `CallToolResult` முடிவையும்
  ஒரு `CreateTaskResult` கொண்ட `resultType: "task"`.
- task கைப்பிடியைச் சேமித்து, வாடிக்கையாளரையும் சேவையகத்தையும் மறுதொடக்கம் செய்து, அதே
  கைப்பிடியைப் பயன்படுத்தி முடியும் வரை வினவுதல் `tasks/get`.
- சேவையகம் பரிந்துரைக்கும் `pollIntervalMs`நேரத்தைப் பின்பற்றுதல்; பரிந்துரை எதுவும் இல்லையெனில், சீரற்ற மாறுபாட்டுடன் கூடிய பின்னடைவைப்
  பயன்படுத்துதல்.
- செயல்பாட்டின் நடுவில் வரும் task-இன் உள்ளீட்டுக் கோரிக்கைக்குப் பதிலளித்தல் `tasks/update`.
- இறுதி முடிவுகளையும் பிழைகளையும் வாசித்தல்; மேலும் `tasks/cancel` ஒரு கோரிக்கையாகக்
  கருதுதல்; உத்தரவாதமாக அல்ல.
- வேறொரு அழைப்பாளருக்கு task கைப்பிடியை மறுத்தல்.
- SEP-2133-இல் உள்ள பொதுவான நீட்டிப்பு ஒப்புதல் விதிகளை Tasks-க்கு மட்டும் அல்லாமல் எந்த
  நீட்டிப்புக்கும் பயன்படுத்துதல்.

## முன்தேவைகள்

முடிக்கவும் [நிலையற்ற கோரிக்கைகள்](../../03-GettingStarted/17-stateless-core/README.md),
[பல சுற்று கோரிக்கைகள்](../../03-GettingStarted/18-multi-round-trip/README.md),
மற்றும் [மேம்பட்ட நெறிமுறை அம்சங்கள்](../mcp-protocol-features/README.md).
பல சுற்றுப் பாடம் `inputRequests` மற்றும் `inputResponses`ஆகியவற்றை விளக்குகிறது; இவற்றை
Tasks மீண்டும் பயன்படுத்துகிறது.

| மொழி | இயக்கநேரச் சூழல் | நிலைப்படுத்தப்பட்ட SDK | வழிமுறைகள் |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python தீர்வு](solution/python/README.md) |

மேக வளங்களோ மாதிரி சான்றுகளோ தேவையில்லை. இந்தச் செயல்விளக்கம்
stdio போக்குவரத்தைப் பயன்படுத்துகிறது. சோதனைகள் இரண்டு செயல்விளக்க அழைப்பாளர்களுடன், நினைவகத்தில், Streamable HTTP வழியாகவும்
சேவையகத்தை இயக்குகின்றன. சுமார் 60 முதல் 75 நிமிடங்கள் ஒதுக்குங்கள்.

## ஒரு task-ஐ எப்போது பயன்படுத்துவது என்பதை அறிதல்

பல MCP அம்சங்கள், “இதற்கு நேரம் ஆகிறது” என்ற நிலையைச் சமாளிக்கின்றன. ஆனால் அவை வெவ்வேறு
கேள்விகளுக்குப் பதிலளிக்கின்றன.

| செயல்முறை | அது பதிலளிக்கும் கேள்வி | அது நீடிக்கும் காலம் |
| --- | --- | --- |
| முன்னேற்ற அறிவிப்புகள் | “இந்தக் கோரிக்கையின் நிலை என்ன?” | கோரிக்கையின் பதில் ஸ்ட்ரீம் திறந்திருக்கும் வரை மட்டுமே. காண்க: [மேம்பட்ட நெறிமுறை அம்சங்கள்](../mcp-protocol-features/README.md#progress-and-cancellation). |
| சந்தாக்கள் | “அட்டவணை மாறும்போது எனக்குத் தெரிவியுங்கள்.” | ஒரு `subscriptions/listen` ஸ்ட்ரீம் திறந்திருக்கும் வரை மட்டுமே. காண்க: [சந்தாக்கள்](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “பிறகு மீண்டும் கேட்கிறேன்.” | சேவையகம் task-இன் நிலையை TTL முடியும் வரை வைத்திருப்பதால், இணைப்பு துண்டிக்கப்பட்டாலும் அது நிலைத்திருக்கும். |
| இடமாற்றமின்மைக் குறியீடு அல்லது செயல்பாட்டுக் குறியீடு | “இதை நீங்கள் ஏற்கெனவே செய்துவிட்டீர்களா?” | உங்கள் பயன்பாடு அதைச் சேமித்து வைத்திருக்கும் வரை. இது பயன்பாட்டு வடிவமைப்புத் தேர்வு; MCP அம்சம் அல்ல. |

இடமாற்றமின்மைக் குறியீடு, மீண்டும் முயற்சிக்கப்படும் அழைப்பு ஒரு பக்க விளைவை மீண்டும் ஏற்படுத்துவதைத் தடுக்கிறது. ஒரு கருவி உரையாக வழங்கும் வேலை
ID என்பது சாதாரண முடிவில் உள்ள உள்ளடக்கம் மட்டுமே. இரு
நிலைகளிலும், பொதுவான MCP வாடிக்கையாளரால் முடிவை வினவ முடியாது; மேலும் சேவையகம்
திருப்பி வழங்குவதில்லை `resultType: "task"`. Tasks-இல், நெறிமுறையே
கைப்பிடி, வினவு முறை, உள்ளீட்டுப் பரிமாற்றம், இறுதி நிலைகள் ஆகியவற்றை வரையறுக்கிறது; எனவே
இந்த நீட்டிப்பை ஆதரிக்கும் எந்த வாடிக்கையாளரும் task-ஐத் தொடர்ந்து கையாளலாம்.

## ஒரு நீட்டிப்புக்கு ஒப்புதல் பெறுதல்

நீங்கள் எதைப் பயன்படுத்தினாலும், நீட்டிப்புகள் ஒரே விதிகளைப் பின்பற்றுகின்றன. இதில்
[பதிப்பாக்கப் பக்கம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
இவ்வாறு கூறுகிறது:

- நீட்டிப்பு அடையாளங்காட்டிகள் **கண்டிப்பாக** பின்வரும் `_meta` விசை பெயரிடல் விதிகளைப் பின்பற்ற வேண்டும்; இதில்
  கட்டாயமான முன்னொட்டு இருக்க வேண்டும். தனியாக உள்ள `tasks` போன்ற அடையாளங்காட்டி செல்லாது.
- ஒரு தரப்பு நீட்டிப்பை ஆதரித்தும் மற்றொன்று ஆதரிக்காவிட்டால், ஆதரிக்கும்
  தரப்பு **கண்டிப்பாக** மைய நெறிமுறை நடத்தைக்குத் திரும்ப வேண்டும் அல்லது கோரிக்கையைப் பொருத்தமான பிழையுடன்
  நிராகரிக்க வேண்டும்.
- நீட்டிப்புகள் **வேண்டும்** தாங்கள் எதிர்பார்க்கும் மாற்று நடத்தையை ஆவணப்படுத்த வேண்டும்.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) மேலும் கூறுவது:
விற்பனையாளர் முன்னொட்டு **வேண்டும்** இது போன்ற தலைகீழ் டொமைன் பெயராக இருக்க வேண்டும்:
`io.modelcontextprotocol` அல்லது `com.example`. அதிகாரப்பூர்வ நீட்டிப்புகள்
`io.modelcontextprotocol` முன்னொட்டைப் பயன்படுத்துகின்றன.

2026-07-28 நிலவரப்படி கைகுலுக்கல் செயல்முறை இல்லை; ஆகவே ஒவ்வொரு கோரிக்கையிலும் ஒப்புதல் பெறப்படுகிறது.
வாடிக்கையாளர் கோரிக்கையின் `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

சேவையகம் அதே அடையாளங்காட்டியை `capabilities.extensions` என்பதன் கீழ்
தனது `server/discover` முடிவில் விளம்பரப்படுத்துகிறது. அந்த மதிப்பு `{}` “ஆதரிக்கப்படுகிறது; அமைப்புகள் எதுவும் இல்லை” என்பதைக் குறிக்கிறது.

இந்த ஆய்வகம் மாற்று நடத்தையை இவ்வாறு ஆவணப்படுத்துகிறது:

| வாடிக்கையாளர் Tasks-ஐக் குறிப்பிடாமல் அழைக்கிறது... | சேவையகம்... | காரணம் |
| --- | --- | --- |
| `generate_report` | அறிக்கையை ஒத்திசைவாக இயக்கி, முழுமையான சாதாரண முடிவைத் திருப்பி வழங்குகிறது. | மைய நெறிமுறை நடத்தைக்குத் திரும்புவது சாத்தியமானது; எனவே சேவையகம் சீராக மாற்றியமைக்கிறது. |
| `generate_report` உடன் `require_approval: true` | பிழையைத் திருப்பி வழங்குகிறது `-32021` உடன் `data.requiredCapabilities.extensions`. | செயல்பாட்டின் நடுவிலான ஒப்புதலுக்கு task தேவை; எனவே சேவையகம் கோரிக்கையை நிராகரிக்க வேண்டும். |
| `tasks/get`, `tasks/update`, அல்லது `tasks/cancel` | பிழையைத் திருப்புகிறது `-32021`. | விரிவாக்கத்தை அறிவிக்காத கிளையன்ட்களுக்கு இது தேவை என Tasks விவரக்குறிப்பு கூறுகிறது. |

SDK முன்னொட்டு விதியையும் அமல்படுத்துகிறது. ஒரு `Extension` துணைவகுப்பை
முன்னொட்டு இல்லாத அடையாளங்காட்டியுடன் வரையறுத்தால், `TypeError` Python அந்த
வகுப்பைப் படிக்கும் உடனேயே எழுகிறது.

## ஒரு பணி எவ்வாறு செயல்படுகிறது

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

ஒரு பணி எப்போதும் ஐந்து நிலைகளில் ஒன்றில் இருக்கும்.

| நிலை | முடிவுநிலையா | என்ன `tasks/get` உள்ளடக்கியது |
| --- | --- | --- |
| `working` | இல்லை | `pollIntervalMs` சேவையகம் ஒன்றைப் பரிந்துரைக்கும்போது |
| `input_required` | இல்லை | `inputRequests`நிலுவையில் உள்ள ஒவ்வொரு கோரிக்கையையும் வைத்திருக்கும் |
| `completed` | ஆம் | `result`அசல் கோரிக்கையின் முடிவு; அதற்கு `isError: true` |
| `failed` | ஆம் | `error`பணியை முடித்த JSON-RPC பிழை |
| `cancelled` | ஆம் | கூடுதலாக எதுவுமில்லை |

## செய்முறையை இயக்கிப் பாருங்கள்

அமைத்து [Python தீர்வை](solution/python/README.md)பின்னர் இதை இயக்கவும்
`solution/python`:

```powershell
python -W error client.py
```

கிளையன்ட் stdio வழியாக மூன்று தனித்தனி சேவையகச் செயல்முறைகளைத் தொடங்குகிறது. மூன்றும் பயன்படுத்துவது
அதே SQLite கோப்பைத்தான். இதுபோன்ற வெளியீட்டைக் காண்பீர்கள்:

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

| வெளியீடு | அது காட்டுவது |
| --- | --- |
| `protocolVersion` | கிளையன்டும் சேவையகமும் 2026-07-28-ஐப் பயன்படுத்தின. |
| `withoutExtension` | விருப்பத்தைச் செயல்படுத்தாமல், அதே கருவி சாதாரண முடிவைத் திருப்பியது. பணி எதுவும் உருவாக்கப்படவில்லை. |
| `approvalWithoutExtension` | பணி இல்லாமல் முடிக்க முடியாத அழைப்பு நிராகரிக்கப்பட்டது: `-32021`. |
| `handle` | விருப்பத்தைச் செயல்படுத்திய பிறகு, சேவையகம் ஒரு பணி கைப்பிடியைத் திருப்பியது. கிளையன்ட் அதைச் சேமித்துவிட்டு துண்டிக்கப்பட்டது. |
| `input requested` | புதிய சேவையகச் செயல்முறையுடன் தொடர்புகொண்ட புதிய கிளையன்ட், சேமித்த கைப்பிடியை வினவிப் பார்த்ததில், பணிக்கு ஒப்புதல் தேவைப்பட்டது. |
| `resumed` | ஒப்புதல் கிடைத்த பிறகு, அதே அறிக்கை உரையுடன் பணி முடிந்தது. |

### wire trace-ஐப் படியுங்கள்

Streamable HTTP வழியாக இயக்கப்பட்ட ஓட்டம் இதில் சேமிக்கப்பட்டுள்ளது
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
அதில் எட்டு பரிமாற்றங்கள் உள்ளன: `server/discover`பணியைத் திருப்பும் `tools/call` ஒரு
நான்கு `tasks/get` வினவல்கள், ஒரு `tasks/update`மற்றும் இறுதி `tasks/get`.
ஒவ்வொரு கோரிக்கையிலும் `io.modelcontextprotocol/protocolVersion: 2026-07-28`
உள்ளது `_meta`இல். பணி அடையாளங்கள் மாற்றப்பட்டுள்ளன `<taskId>`ஆக. உள்ளீட்டுக்காகக் காத்திருக்கும்
பணியைக் கண்டறியும் வினவல் இதோ:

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

இந்தச் சுருக்கத்தில் சில புலங்கள் விடப்பட்டுள்ளன; எடுத்துக்காட்டாக `createdAt`, `ttlMs`,
எலிசிட்டேஷனின் `requestedSchema`மற்றும் சேவையகத்தின் `_meta`. கவனிக்கவும்:
`tasks/get` முடிவு பயன்படுத்துவது `resultType: "complete"`ஐ. இதில் `CreateTaskResult`
இலிருந்து வரும் `tools/call` பயன்படுத்துகிறது `"task"`.

உறுதிசெய்யப்பட்ட trace-ஐச் சரிபார்க்க, இயக்கவும் `python -W error wire_trace.py --check`
இலிருந்து `solution/python`.

## விதிகளை அறிந்துகொள்ளுங்கள்

இந்த விதிகள் வருவது
[Tasks விவரக்குறிப்பிலிருந்து](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
அட்டவணை வேறுவிதமாகக் கூறாவிட்டால். முக்கியச் சொற்கள் விவரக்குறிப்பில் உள்ளபடியே உள்ளன.

| விதி | முக்கியச்சொல் | செய்முறையில் காணும் இடம் | மூலம் |
| --- | --- | --- | --- |
| சேவையகம் திருப்புவது `CreateTaskResult` அந்தக் கோரிக்கையில் விரிவாக்கத்தைச் சேர்க்காத கிளையன்டுக்கு | **கூடாது** | `intercept_tool_call` முதலில் கோரிக்கையில் அறிவிக்கப்பட்ட விரிவாக்கங்களைச் சரிபார்க்கிறது. | [திறன் பேச்சுவார்த்தை][spec-negotiation] |
| சேவையகம் திருப்புவது `CreateTaskResult` ஒவ்வொரு கோரிக்கைக்கும், அதன் விருப்பப்படி | **செய்யலாம்** | `word_count` எப்போதும் உடனடியாகப் பதிலளிக்கிறது. `generate_report` ஒரு பணியைத் திருப்புகிறது. | [திறன் பேச்சுவார்த்தை][spec-negotiation] |
| விரிவாக்கத்தை அறிவிக்கும் கிளையன்ட், இவற்றில் எதையும் கையாளத் தயாராக இருக்கும்: `CallToolResult` அல்லது `CreateTaskResult` | **கண்டிப்பாக** | `TasksClientExtension` என்று கூறுகிறது `resultType: "task"`. | [திறன் பேச்சுவார்த்தை][spec-negotiation] |
| பணி இல்லாமல் விரிவாக்கத்தை அறிவிக்காத கிளையன்டுக்குச் சேவை செய்ய முடியாத சேவையகம் திருப்புவது `-32021` மற்றும் அந்த விரிவாக்கத்தின் பெயரைக் குறிப்பிடுகிறது | **கண்டிப்பாக** | `require_approval` விருப்பத்தைச் செயல்படுத்தாமல் | [திறன் பேச்சுவார்த்தை][spec-negotiation] |
| `resultType` ஆக இருக்க வேண்டும் `"task"` செயல்பாட்டில் `CreateTaskResult` வேறு எந்த முடிவிலும் ஒருபோதும் இல்லை | **கண்டிப்பாக**, **கண்டிப்பாகக் கூடாது** | கைப்பிடிகள் பயன்படுத்துவது `"task"`. `tasks/*` முடிவுகள் பயன்படுத்துவது `"complete"`. | [பலவடிவ முடிவுகள்][spec-polymorphic] |
| சேவையகம் திருப்புவது `CreateTaskResult` பணி நிலையாக உருவாக்கப்பட்ட பிறகே | **கண்டிப்பாகக் கூடாது** | கைப்பிடி திருப்பப்படுவதற்கு முன்பே SQLite செருகல் உறுதிசெய்யப்படுகிறது. | [பணி உருவாக்கம்][spec-creation] |
| கிளையன்ட்கள் மதிப்பது `pollIntervalMs`, இது ஒரு பணியின் போது மாறக்கூடும் | **வேண்டும்**, **செய்யலாம்** | `TaskClient.wait` சமீபத்திய இடைவெளியைப் பயன்படுத்துகிறது: செயல்பாட்டின்போது 250 ms, உள்ளீட்டுக்காகக் காத்திருக்கும்போது 1000 ms. | [பணி வினவல்][spec-polling] |
| மறுதொடக்கத்திற்குப் பிறகு வினவலைத் தொடர, கிளையன்ட்கள் பணி அடையாளங்களைச் சேமிக்கின்றன | **வேண்டும்** | `save_handle` மற்றும் `load_handle` | [பணி வினவல்][spec-polling] |
| ஒவ்வொரு `input_required`, `inputRequests` நிலுவையில் உள்ள ஒவ்வொரு கோரிக்கையையும் கொண்டுள்ளது | **கண்டிப்பாக** | `tasks/get` திருப்புகிறது `approval-1` அதற்குப் பதிலளிக்கப்படும் வரை. | [பணி வினவல்][spec-polling] |
| கிளையன்ட்கள் ஒவ்வொரு `inputRequests` உள்ளீட்டையும் அதற்குச் சமமான தனித்த கோரிக்கையைப் போலக் கையாளுகின்றன | **கண்டிப்பாக** | இயல்புநிலை பதில் கொள்கை, `decline_all`ஒருவர் மதிப்பாய்வு செய்யாத எதையும் நிராகரிக்கிறது. | [பணி புதுப்பிப்பு கோரிக்கைகள்][spec-update] |
| ஒவ்வொரு `inputRequests` விசையும் பணி முழுவதும் தனித்துவமானது | **கண்டிப்பாக** | `approval-1` ஒருமுறை வழங்கப்படுகிறது. கிளையன்ட் ஒவ்வொரு விசைக்கும் ஒருமுறை பதிலளிக்கிறது. | [பணி புதுப்பிப்பு கோரிக்கைகள்][spec-update] |
| ஒரு சேவையகம் ஒப்புதல் அளிக்கிறது `tasks/update` காலியான முடிவுடன்; நிலுவையில் இல்லாத விசைகளைப் புறக்கணிக்கிறது | **கட்டாயம்**, **பரிந்துரைக்கப்படுகிறது** | அறியப்படாத மற்றும் மீண்டும் வரும் விசைகள் ஒப்புக்கொள்ளப்படும்; ஆனால் எந்த விளைவையும் ஏற்படுத்தாது. | [பணி புதுப்பிப்பு கோரிக்கைகள்][spec-update] |
| ரத்துசெய்தலுக்கு `tasks/cancel`பயன்படுத்தப்படுகிறது; ஒருபோதும் `notifications/cancelled` | **கூடாது** | `TaskClient.cancel` | [பணி ரத்துசெய்தல்][spec-cancel] |
| ரத்துசெய்தல் ஒப்புக்கொள்ளப்பட்ட பிறகு, நிலை `working` ஆகவே இருக்கலாம்; மேலும் `cancelled` | **இருக்கலாம்** | செயல்பாட்டிலுள்ள பணி அதன் அடுத்த படியில் நிற்கும். முடிக்கப்பட்ட பணி `completed`. | [பணி ரத்துசெய்தல்][spec-cancel] |
| `failed` கருவி முடிவுக்கு ஒருபோதும் பயன்படுத்தப்படாது; அதில் `isError: true`தோல்வியடைந்த பணியில் `error`இருக்க வேண்டும்; மேலும் அதில் `statusMessage` | **கூடாது**, **கட்டாயம்**, **பரிந்துரைக்கப்படுகிறது** | நிராகரிக்கப்பட்ட ஒப்புதல் `completed` உடன் `isError`இருக்கும். ரெண்டரர் பிழை `failed` உடன் இருக்கும் `-32603`. | [பணி செயலாக்கப் பிழைகள்][spec-exec-errors] |
| Streamable HTTP-இல், கிளையன்ட் `Mcp-Name` என அமைக்கிறது `params.taskId` க்கு `tasks/get`, `tasks/update`; மேலும் `tasks/cancel` | **கட்டாயம்** | கோரிக்கை மாதிரிகள் அமைப்பது `name_param = "taskId"`எனவே SDK தலைப்பை நிரப்புகிறது. | [வழிமாற்றுத் தலைப்புகள்][spec-routing] |
| செல்லாத அல்லது அறியப்படாத `taskId` திருப்பித் தருகிறது `-32602` | **கட்டாயம்** க்கு `tasks/get`, **பரிந்துரைக்கப்படுகிறது** புதுப்பிப்பு மற்றும் ரத்துசெய்தலுக்கு | மூன்று முறைகளும் திருப்பித் தருவது `-32602` "Failed to retrieve task: Task not found". | [நெறிமுறைப் பிழைகள்][spec-protocol-errors] |
| அறிவிக்காத கிளையன்ட் அனுப்பும் `tasks/get`, `tasks/update`அல்லது `tasks/cancel` பெறும் `-32021` | **கட்டாயம்** | `_load` SDK-இன் `require_client_extension`. | [நெறிமுறைப் பிழைகள்][spec-protocol-errors] |
| மூன்றாம் தரப்பினர் அவற்றை ஊகிக்க முடியாத அளவுக்குப் பணி ID-களில் போதிய என்ட்ரோபி உள்ளது | **கட்டாயம்** | `secrets.token_urlsafe(32)` | [பாதுகாப்புக் கருத்துகள்][spec-security] |
| சேவையகம் ஒவ்வொரு பணி கோரிக்கைக்கும் அங்கீகரித்து அனுமதி வழங்குகிறது | **கட்டாயம்** | ஒவ்வொரு பணியும் அதன் உரிமையாளருடன் சேமிக்கப்படுகிறது; அந்த உரிமையாளருக்காக மட்டுமே ஏற்றப்படுகிறது. | [பாதுகாப்புக் கருத்துகள்][spec-security] |
| TTL முடிந்த பிறகு, சேவையகம் ஒரு பணியை `failed` எனக் குறித்துவிட்டு அதை நீக்கலாம் | **இருக்கலாம்** | ஆய்வகம் காலாவதியான பணியை நீக்கி, இதைத் திருப்பித் தருகிறது: `-32602` "Task has expired". | [பணி வாக்கெடுப்பு][spec-polling] |
| HTTP-இல், சேவையகம் பொருந்தாத `Mcp-Name` உடைய கோரிக்கையை HTTP 400 பிழையுடன் நிராகரிக்கிறது; மேலும் `-32020` | **கட்டாயம்** (மைய) | `check_routing_header` | [Streamable HTTP சேவையகச் சரிபார்ப்பு](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### இந்த ஆய்வகத்தின் நடைமுறை

இந்தத் தேர்வுகள் விவரக்குறிப்பின் தேவைகள் அல்ல. இவை பொறியியல் நடைமுறைகள்; அவை
ஆய்வகத்தைப் பாதுகாப்பானதாகவோ பின்பற்ற எளிதானதாகவோ ஆக்குகின்றன.

- **வேறொருவரின் பணிக்கான அதே பிழை.** விவரக்குறிப்பு கோருவது
  ஒவ்வொரு பணி கோரிக்கையிலும் அங்கீகாரச் சரிபார்ப்பு; ஆனால்
  தவறான அழைப்பாளருக்கான பிழையை அது வரையறுக்கவில்லை. ஆய்வகம், இல்லாத பணிக்கான `-32602` அதே "Task not found" பிழையைத் திருப்புகிறது; இதனால்
  வேறொருவரின் பணி உள்ளதா என்பதை அழைப்பாளர் அறிய முடியாது.
  உள்ளது.
- **சீரற்ற மாறுபாட்டுடன் கூடிய பின்னடைவு.** சேவையகம் இடைவெளியைப் பரிந்துரைக்கும்போது, கிளையன்ட்
  அந்த நேரம் காத்திருந்து, கூடுதலாக 10% வரையிலான சீரற்ற மாறுபாட்டையும் சேர்க்கிறது; இது பல
  கிளையன்ட்களின் கோரிக்கைகளைப் பரவச் செய்கிறது. பரிந்துரை இல்லையெனில், காத்திருப்பு 1 வினாடியிலிருந்து அதிகபட்சம் 30
  வினாடிகள் வரை அதிகரிக்கும்.
- **`Mcp-Name` க்கான சரிபார்ப்பு `tasks/*`.** மையத் தலைப்பு அட்டவணை பட்டியலிடுவது
  `Mcp-Name` க்கு மட்டுமே `tools/call`, `resources/read`க்கும் `prompts/get`க்கும்
  Tasks விவரக்குறிப்பு கிளையன்ட்களை
  அனுப்பச் செய்வதால் `Mcp-Name` வழிமாற்றுக்கான
  க்கும் `tasks/*` பொருந்துமாறு ஆய்வகம் மைய சேவையகச் சரிபார்ப்பு விதியைப் பயன்படுத்துகிறது; இதனால் வழிமாற்றியும் சேவையகமும்
  கோரிக்கை எந்தப் பணிக்கானது என்பதில் ஒருபோதும் முரண்படுவதில்லை.
- **தேவைப்படும்போது இயங்கும் பணியாளர்.** உருவகப்படுத்தப்பட்ட அறிக்கை ஏற்றப்படும் ஒவ்வொரு முறையும், கடிகாரத்தைப் பொறுத்து ஒரு படி முன்னேறுகிறது.
  இதனால் சோதனைகள் ஒரே மாதிரியான முடிவுகளைத் தருகின்றன.
  உண்மையான சேவையகம் வேலையைப் பின்னணியில் அல்லது வரிசையில் இயக்கும்.
- **SQLite சேமிப்பகம்.** ஒரு பணி மறுதொடக்கத்திற்குப் பிறகும் நீடிக்கிறது என்பதை நிரூபிக்க SQLite போதுமானது.
  பல சேவையக நிகழ்வுகளைக் கொண்ட பயன்பாட்டுக்கு பகிரப்பட்ட சேமிப்பகம் தேவை; அல்லது
  பணியை வைத்திருக்கும் நிகழ்வுக்கு `Mcp-Name` வழிமாற்ற வேண்டும்.
- **stdio-இல் உள்ளூர் முதன்மை அடையாளம்.** stdio-வில் அங்கீகாரம் இல்லை; எனவே ஒவ்வொரு
  stdio பணியும் உள்ளூர் பயனருக்குச் சொந்தமானது. HTTP-இல், பணிகள்
  அங்கீகரிக்கப்பட்ட அழைப்பாளருக்குச் சொந்தமானவை.
- **நிலையான டெமோ டோக்கன்கள்.** HTTP சோதனைகள் ஏற்றுக்கொள்வது `alice-token` மற்றும்
  `bob-token`ஆகும். உண்மையான சேவையகம், அங்கீகாரச் சேவையகம்
  வழங்கும் டோக்கன்களைச் சரிபார்க்கும்.

> [!WARNING]
> பணி ID இருப்பது மட்டும், அந்தப் பணியைப் பார்க்க அழைப்பாளருக்கு அனுமதி உண்டு என்பதற்கான சான்றல்ல. சேவையகம் தனது சேமித்த நிலைக்கான தாங்கி-டோக்கன்களாகப் பணி ID-களைப் பயன்படுத்தலாம் என விவரக்குறிப்பு அனுமதிக்கிறது; ஆனால்
> ஒவ்வொரு பணி கோரிக்கையிலும் அங்கீகாரமும் அனுமதிச் சரிபார்ப்பும் இன்னும் அவசியம் என அது கோருகிறது.
> ஒவ்வொரு பணி கோரிக்கையிலும் அங்கீகாரமும் அனுமதிச் சரிபார்ப்பும் இன்னும் அவசியம் என அது கோருகிறது.
> ஒவ்வொரு பணியையும் அதை உருவாக்கிய அழைப்பாளருடன் இணைக்கவும்.

## சேவையகத்தைப் புரிந்துகொள்ளுதல்

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ஒரு நீட்டிப்பு வகுப்பை வரையறுக்கிறது.
`intercept_tool_call` SDK-இன் வழக்கமான கருவி கையாளுதலுக்கு முன் இயங்கி, அது
முடிவின் வடிவத்தைத் தேர்ந்தெடுக்க அனுமதிக்கிறது:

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

`methods()` பதிவுசெய்கிறது `tasks/get`, `tasks/update`மற்றும் `tasks/cancel` ஆகியவற்றை
`MethodBinding` நெறிமுறைப் பதிப்பில் மட்டுமே SDK வழங்கும் பொருள்களாக
2026-07-28. ஒவ்வொரு பணி முறையும் அதே வரிசையில் பணியை ஏற்றுகிறது:

1. என்பதைச் சரிபார்க்கவும் `Mcp-Name` உடன் பொருந்துகிறதா `params.taskId` HTTP-இல்.
2. இந்தக் கோரிக்கை நீட்டிப்பை அறிவித்துள்ளதா எனச் சரிபார்க்கவும்.
3. பணியின் உரிமையாளரான அழைப்பாளருக்காக மட்டுமே பணியை ஏற்றவும்.
4. TTL முடிந்திருந்தால், பணியை நீக்கி பிழையைத் திருப்பவும்.
5. உருவகப்படுத்தப்பட்ட வேலையை தற்போதைய நேரத்திற்கேற்ப முன்னேற்றவும்.

`tasks/cancel` நோக்கத்தை மட்டும் பதிவு செய்கிறது. செயல்பாட்டிலுள்ள பணி அதன் அடுத்த
படி எல்லையில் நிற்கும். உள்ளீட்டுக்காகக் காத்திருக்கும் பணிக்கு நிலுவையிலுள்ள வேலையில்லை; எனவே அது
உடனடியாக ரத்துசெய்யப்படும். ஏற்கெனவே முடிவடைந்த பணி அதன் இறுதி நிலையிலேயே இருக்கும்.

ஆய்வகம் செயல்படுத்தாதவை `tasks/result` அல்லது `tasks/list`ஆகும். அவை
பழைய சோதனைப் பணிகள் API-ஐச் சேர்ந்தவை; இந்த நீட்டிப்பில் இல்லை.

## கிளையன்டைப் புரிந்துகொள்ளுதல்

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ஒரு பணியைப் பயன்படுத்த இரண்டு வழிகளை வழங்குகிறது.

- **வெளிப்படையற்ற முறை.** `TasksClientExtension` நீட்டிப்பை அறிவித்து,
  முடிவுகளைப் பெறுகிறது; பின்னர் `resultType: "task"`. `Client.call_tool` பணியை உங்களுக்காக வாக்கெடுப்பு செய்து
  இறுதி `CallToolResult`ஐத் திருப்புகிறது; எனவே உங்கள் குறியீடு
  ஒருபோதும் பணியைப் பயன்படுத்தாத அழைப்பைப் போலவே இருக்கும்.
- **வெளிப்படையான முறை.** `session.call_tool(..., allow_claimed=True)` மூல
  கைப்பிடியைத் திருப்புகிறது. அதைச் சேமித்து, பின்னர் `TaskClient.wait`க்கு வழங்கவும்; அது வாக்கெடுப்பு செய்து, பதிலளித்து
  ஒவ்வொரு உள்ளீட்டுக் கோரிக்கைக்கும் ஒருமுறை பதிலளித்து, இறுதி நிலையைத் திருப்பும்.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ஒரு இறுதிநிலைப் பணியை, `tools/call` எதை
திருப்பியிருக்குமோ அதனாக மாற்றுகிறது. இது `MCPError` க்காக `failed` மற்றும் `TaskCancelledError` க்காக
`cancelled`.

> [!NOTE]
> உள்ளீட்டுக் கோரிக்கையை டெமோ தானாகவே ஏற்றுக்கொள்கிறது; இதனால் அது உங்கள் தலையீடின்றி இயங்கும்.
> உண்மையான ஹோஸ்டில், நேரடியாகச் செய்யும்
> கோரிக்கையைப் போலவே, உள்ளீட்டுக் கோரிக்கையையும் ஒருவருக்குக் காட்டுங்கள். `elicitation/create` பணி என்பது அதிக நம்பிக்கையுள்ள வழி அல்ல.

## நடத்தைச் சரிபார்த்தல்

இருந்து [`solution/python`](solution/python/README.md)இயக்கவும்; 21 சோதனைகள்
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

பெரும்பாலான சோதனைகள் எதிர்மறை நிலையும் சரிபார்க்கின்றன; எனவே நடத்தை முறிந்தால், சரியான காரணத்திற்காக அவை தோல்வியடையும்.
நடத்தை முறிந்தால், சரியான காரணத்திற்காக அவை தோல்வியடையும்.

| சோதனை | அது நிரூபிப்பது |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | விருப்பம் தெரிவிக்காமல் செய்தால், அழைப்பு முழுமையான முடிவைத் திருப்பும்; பணி சேமிப்பகம் காலியாகவே இருக்கும். அதே அழைப்பில் விருப்பம் தெரிவித்தால் ஒரு பணி உருவாகும். |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`மற்றும் `tasks/cancel` அறிவிக்காத கிளையன்டிடமிருந்து வரும் `-32021` ஆகத் திரும்பி, நீட்டிப்பின் பெயரைக் குறிப்பிடும். நிராகரிக்கப்பட்ட ரத்துசெய்தல் எந்த விளைவையும் ஏற்படுத்தாது. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | பணி இல்லாமல் இயங்க முடியாத அழைப்பு நிராகரிக்கப்படும்; பணி எதுவும் உருவாக்கப்படாது. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` நீட்டிப்பை 2026-07-28 என விளம்பரப்படுத்துகிறது. முன்னொட்டு இல்லாத அடையாளம் நிராகரிக்கப்படும். |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | விருப்பம் தெரிவித்த கிளையன்ட், இதிலிருந்து உடனடி முடிவைப் பெறுகிறது `word_count` மற்றும் இதிலிருந்து ஒரு பணியைப் பெறுகிறது `generate_report`. தவறான வாதங்கள், பணியாக அல்லாமல் கருவிப் பிழையாகத் திரும்பும். |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ஒரு பணியின் இறுதி முடிவைத் திருப்புகிறது. |
| `test_task_survives_client_and_server_restart` | அதே SQLite கோப்பைப் பயன்படுத்தும் புதிய சேவையகமும் புதிய கிளையன்டும் சேமித்த கைப்பிடியை மீண்டும் தொடங்கி முடிக்கின்றன. சேமித்த கைப்பிடியில் உரிமையாளர் விவரம் இல்லை. காலியான சேமிப்பகம் "Task not found" எனத் திருப்பும். |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | சீரற்ற மாறுபாட்டை முடக்கி, போலிக் கடிகாரத்தைப் பயன்படுத்தும்போது, கிளையன்ட் பரிந்துரைக்கப்பட்ட இடைவெளிகளுக்குச் சரியாகக் காத்திருக்கிறது (உள்ளீட்டுக்காகக் காத்திருக்கும்போது முதலில் 250 ms, பின்னர் 1000 ms). ஒவ்வொரு `tasks/*` கோரிக்கையும் அதன் பணி ID-ஐ இதில் கொண்டுசெல்லும் `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | நடைமுறை: சீரற்ற மாறுபாடு நேரத்தை மட்டுமே கூட்டும்; அது 10%-க்குள் இருக்கும். பரிந்துரை இல்லையெனில், தாமதம் 30 வினாடிகள் வரை இரட்டிப்பாகும். |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | தவறான அல்லது விடுபட்ட `Mcp-Name` HTTP 400-ஐத் திருப்பி `-32020`எனக் குறிப்பிடும். சரியானது பணியைத் திருப்பும். |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` பதிலளிக்கிறது `approval-1`; பணி மீண்டும் தொடங்கி முடிவடைகிறது. அறியப்படாத மற்றும் மீண்டும் வரும் விசைகள் புறக்கணிக்கப்படுகின்றன. |
| `test_declined_input_completes_with_tool_error_not_failed` | நிராகரிக்கப்பட்ட ஒப்புதல், `completed` என முடிவடைகிறது; அதில் `isError: true`உள்ளது; `failed`. |
| `test_completed_task_carries_the_tool_result` | முடிக்கப்பட்ட பணி கருவி முடிவைக் கொண்டிருக்கும். செயல்பாட்டிலுள்ள பணிக்கு இன்னும் முடிவு இருக்காது. |
| `test_failed_task_carries_the_json_rpc_error` | தோல்வியடைந்த பணி, `-32603` மற்றும் நிலைச் செய்தியைக் கொண்டிருக்கும். `final_result` அதை எழுப்புகிறது. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ரத்துசெய்தல் ஒப்புக்கொள்ளப்பட்ட பிறகும், பணி இன்னும் `working`ஆகவே இருக்கும். அது `cancelled` அதன் அடுத்த படிக்குப் பிறகே ஆகும். |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | முடிந்த பணியை ரத்துசெய்தாலும், அது `completed`ஆகவே இருக்கும். உள்ளீட்டுக்காகக் காத்திருக்கும் பணி உடனடியாக ரத்துசெய்யப்படும். |
| `test_different_principal_is_denied_the_handle` | சரியான பணி ID கொண்ட வேறொரு அழைப்பாளர், மூன்று பணி முறைகளிலிருந்தும் "Task not found" பெறுகிறார். உரிமையாளரின் பணி இன்னும் முடிவடைகிறது. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | அறியப்படாத மற்றும் காலாவதியான பணி ID-கள் `-32602`எனத் திருப்பும்; காலாவதியான பணி நீக்கப்படும். |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | பதிவுசெய்யப்பட்ட தடத்தில் ஒவ்வொரு கோரிக்கையிலும் 2026-07-28 அனுப்பப்பட்டது. தரமிறக்கப்பட்ட பதிப்பு அல்லது விடுபட்ட `Mcp-Name` கண்டறியப்படும். |
| `test_fresh_capture_matches_the_committed_trace` | புதிய பதிவு, பதிவுசெய்யப்பட்ட தடத்துடன் பொருந்துகிறது. |
| `test_documented_client_resumes_in_new_processes` | `client.py` உண்மையான துணைச் செயல்முறைகளில் இயங்கி, முன்பு காட்டிய அறிக்கையை அச்சிட்டு, அதன் நிலைக் கோப்பகத்தை அகற்றுகிறது. |

## சிக்கல் தீர்த்தல்

| அறிகுறி | காரணமும் தீர்வும் |
| --- | --- |
| `-32021` "Client did not declare required extension" | கோரிக்கை அறிவிக்கவில்லை `io.modelcontextprotocol/tasks`. வழங்கவும் `extensions=[TasksClientExtension()]` க்கு `Client`. அறிவிப்பு ஒவ்வொரு கோரிக்கைக்கும் தனித்தனியானது; எனவே ஒவ்வொரு பணி கோரிக்கையிலும் அது இடம்பெற வேண்டும். |
| `-32602` "Failed to retrieve task: Task not found" | ID தவறானது, பணி வேறொரு அழைப்பாளருக்குச் சொந்தமானது, அல்லது சேவையகம் வேறு `--db` கோப்புடன் தொடங்கப்பட்டது. |
| `-32602` "Failed to retrieve task: Task has expired" | பணியின் 15 நிமிட TTL முடிந்துவிட்டது. புதிய பணியைத் தொடங்கவும். |
| இதனுடன் HTTP 400 `-32020` | `Mcp-Name` பொருந்தவில்லை `params.taskId`. தலைப்பைத் தானாக அமைக்கும் கோரிக்கை மாதிரிகளை `client.py`இலிருந்து அனுப்பவும். |
| `UnexpectedClaimedResult` | நீங்கள் அழைத்துள்ளீர்கள் `session.call_tool` இல்லாத பணி முடிவில் `allow_claimed=True`. பயன்படுத்தவும் `Client.call_tool`, அல்லது வழங்கி `allow_claimed=True` கைப்பிடியை நீங்களே கையாளவும். |
| `test_fresh_capture_matches_the_committed_trace` SDK மேம்படுத்தலுக்குப் பிறகு தோல்வியடைகிறது | தடமறிதல் SDK-இன் client பெயரையும் பதிப்பையும் பதிவு செய்கிறது. இதைப் பயன்படுத்தி மீண்டும் உருவாக்கி `python -W error wire_trace.py` மாற்றங்களை மதிப்பாய்வு செய்யவும். |

## இதனால் மாற்றப்படுவது

2025-11-25 விவரக்குறிப்பில் சோதனைநிலையிலிருந்த
[Tasks பயன்பாடு](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
மைய நெறிமுறையில் இருந்தது. அது `task` கோரிக்கையில் ஒரு அளவுருவையும், தடுக்கும்
`tasks/result` முறையையும், `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) மாற்றியது
Tasks-ஐ இந்த நீட்டிப்புக்குள் கொண்டு வந்து வடிவமைப்பையும் மாற்றியது:

- ஒவ்வொரு கோரிக்கைக்கும் ஒரு பணியைத் திருப்பி அனுப்பலாமா என்பதை சேவையகம் தீர்மானிக்கிறது. அதைக் கையாள முடியும் என்று மட்டுமே
  கிளையன்ட் அறிவிக்கிறது.
- `tasks/get` இறுதி முடிவை நேரடியாகத் திருப்பி அனுப்புகிறது; எனவே `tasks/result`.
- இல்லை `tasks/list`; ஆகவே, ஒரு அழைப்பாளர் மற்றொரு அழைப்பாளரின்
  பணிகளைக் கண்டறிய முடியாது.
- செயல்நடுவிலான உள்ளீடு `inputRequests` மற்றும் `tasks/update`ஆகியவற்றைப் பயன்படுத்துகிறது; இவை
  பல சுற்றுப் பயணக் கோரிக்கைகளில் பயன்படுத்தப்படும் அதே வடிவங்கள்.

இந்த நீட்டிப்பு, சோதனைநிலைப் பதிப்புடன் கம்பிவழி இணக்கமானதல்ல. பழைய
எடுத்துக்காட்டுகளை `tasks/result` அல்லது `tasks/list` தற்போதைய செயலாக்கத்தில்
நகலெடுக்க வேண்டாம். இந்த ஆய்வகத்தின் சேவையகம், இரண்டு முறைகளுக்கும் `-32601` முறை
கண்டறியப்படவில்லை

என்று பதிலளிக்கிறது.
[மேம்பட்ட நெறிமுறை அம்சங்கள்](../mcp-protocol-features/README.md#logging-and-extensions),
என்ற பகுதியில் உள்ள Tasks பத்தியைத் தொடர்ந்து இந்த ஆய்வகத்தில் செய்முறைப் பயிற்சி அளிக்கப்படுகிறது; அந்தப் பகுதி Tasks-ஐ வேண்டுமென்றே விளம்பரப்படுத்தவில்லை. மற்ற Beta நீட்டிப்புகளுக்கு, பார்க்கவும்
[Beta நீட்டிப்புகள்](../mcp-beta-extensions/README.md).

## வரம்புகள்

இந்தப் பகுதிகள் சோதிக்கப்படவில்லை. இவற்றை **சரிபார்க்கப்படாதவை**.

- பிற நிரலாக்க மொழிகள். Python தீர்வு மட்டுமே இங்கு ஆவணப்படுத்தப்பட்டுள்ளது.
- உண்மையான OAuth, TLS, மற்றும் பிணையக் கேட்பிகள். HTTP சோதனைகள் நினைவகத்திலுள்ள
  ASGI போக்குவரத்தையும் நிலையான டெமோ டோக்கன்களையும் பயன்படுத்துகின்றன.
- `notifications/tasks` வழியாக `subscriptions/listen`. ஒரு சேவையகம் **செய்யலாம்** தள்ளி அனுப்பலாம்
  பணி நிலையை இவ்வாறு; ஆனால் இந்த ஆய்வகம் அவற்றை மட்டும் வினவுகிறது.
- இதைக் காட்டிலும் விரைவாக வினவும் கிளையன்ட்களுக்கு சேவையகப் பக்க விகிதக் கட்டுப்பாடு
  `pollIntervalMs`.
- வழிமாற்றம் `Mcp-Name` பல சேவையக நிகழ்வுகளுக்கிடையே.
- இதற்கான `-32601` பதில்களும் `tasks/result` மற்றும் `tasks/list` சரிபார்க்கப்பட்டன
  சோதனையால் அல்ல, கைமுறை கோரிக்கையால்.

## மூலத் தகவல்களின் ஆதாரம்

- [Tasks நீட்டிப்பின் மேலோட்டம்](https://modelcontextprotocol.io/extensions/tasks/overview)
  மற்றும் [நீட்டிப்புகளின் மேலோட்டம்](https://modelcontextprotocol.io/extensions/overview),
  Beta நிலையை வழங்குகிறது. நிலைகள் வரையறுக்கப்படுவது
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- க்கு இணைக்கப்பட்டுள்ள Tasks விவரக்குறிப்பும் schema-வும் `modelcontextprotocol/ext-tasks`
  கமிட் `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  மற்றும்
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks நீட்டிப்பு](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  மற்றும் [SEP-2133: நீட்டிப்புகள்](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 பக்கங்கள்:
  [நீட்டிப்பு ஒப்பந்தப் பேச்சுவார்த்தை](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [பிழைக் குறியீடுகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  மற்றும் [Streamable HTTP சேவையகச் சரிபார்ப்பு](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (நிறுவப்பட்ட wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` கையாளுதல்),
  `mcp/server/request_state.py` (`authenticated_principal`)மற்றும்
  `mcp_types/_types.py` (2025-11-25 பதிப்பில் மட்டுமே உள்ள பணி வகைகள்).

மீண்டும் செல்லவும் [தொகுதி கற்றல் பாதைக்கு](../README.md#lessons-and-sample-projects).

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
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->