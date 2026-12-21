# ផ្នែកបន្ថែម Tasks៖ ត្រឡប់ task មួយ មិនមែន promise ទេ

មេរៀននេះផ្អែកលើ [សេចក្តីបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការហៅឧបករណ៍ខ្លះចំណាយពេលយូរជាងដែល client គួររង់ចាំ។ ជាមួយផ្នែកបន្ថែម Tasks
server អាចឆ្លើយតប `tools/call` ជាមួយចំណុចទាញ task ជំនួសឱ្យ
លទ្ធផល។ client របស់អ្នករក្សាទុកចំណុចទាញនោះ ផ្តាច់ការតភ្ជាប់ ហើយសួរម្តងទៀតនៅពេលក្រោយ។
វានៅតែអាចសួរបាន បន្ទាប់ពីវាចាប់ផ្តើមឡើងវិញ។

សូមគិតថា task ដូចជាសំបុត្រទទួលអាវនៅកន្លែងផ្ញើអាវ។ អ្នកប្រគល់អាវរបស់អ្នក ហើយទទួលបាន
សំបុត្រមួយ ជំនួសឱ្យការរង់ចាំនៅបញ្ជរ។ អ្នកអាចចេញទៅ រួចត្រឡប់មកវិញដោយមានតែ
សំបុត្រនោះ ហើយសួរថាតើអាវរបស់អ្នករួចរាល់ឬនៅ។ ទោះយ៉ាងណា សំបុត្រមិនបញ្ជាក់ថា
អាវនោះជារបស់អ្នកទេ ដូច្នេះអ្នកទទួលអាវនៅតែពិនិត្យថាអ្នកជានរណា។

> [!IMPORTANT]
> Tasks គឺជា **ផ្នែកបន្ថែម**, ផ្លូវការរបស់ MCP មិនមែនជាផ្នែកនៃពិធីការស្នូលទេ។ ទំព័រ
> [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview)
> រាយវាជា **បេតា**, កំពុងឆ្ពោះទៅរក Core (បានពិនិត្យនៅ 2026-12-04; ទំព័រ
> មិនបានបញ្ជាក់កាលបរិច្ឆេទសម្រាប់ដំណាក់កាលនោះទេ)។ Client និង server ប្រើវាតែបន្ទាប់ពី
> បានចរចាប្រើវាប៉ុណ្ណោះ។ Python SDK 2.3.0 មិនមានការអនុវត្ត Tasks ភ្ជាប់មកជាមួយទេ។
> វាមានតែប្រភេទ task ចាស់ៗពីការសាកល្បង 2025-11-25 ប៉ុណ្ណោះ។ Lab នេះ
> អនុវត្តកិច្ចសន្យា wire របស់ផ្នែកបន្ថែមដោយខ្លួនឯង ដោយប្រើ hooks ផ្នែកបន្ថែមរបស់ SDK៖
> និង `Extension` ព្រមទាំង `MethodBinding` នៅខាង server `ClientExtension`
> និង `ResultClaim` នៅខាង client។

## គោលបំណងសិក្សា

- ជ្រើសរើសប្រើ `io.modelcontextprotocol/tasks` សម្រាប់សំណើនីមួយៗ ហើយបង្ហាញថា
  server មិនដែលប្រើ Tasks សម្រាប់ client ដែលមិនបានជ្រើសរើសប្រើវាទេ។
- ដោះស្រាយទម្រង់លទ្ធផលទាំងពីរពីឧបករណ៍តែមួយ៖ `CallToolResult` ភ្លាមៗ
  និង `CreateTaskResult` ដែលមាន `resultType: "task"`.
- រក្សាទុកចំណុចទាញ task ចាប់ផ្តើម client និង server ឡើងវិញ ហើយ polling ចំណុចទាញដដែលរហូតដល់បញ្ចប់ដោយប្រើ
  ។ `tasks/get`.
- គោរពចន្លោះពេលដែល server ណែនាំ `pollIntervalMs`ហើយបើ server មិនណែនាំទេ ត្រូវបន្ថយល្បឿនសាកឡើងវិញ
  ដោយបន្ថែម jitter។
- ឆ្លើយតបសំណើបញ្ចូលព័ត៌មានកណ្ដាលដំណើរការរបស់ task ដោយប្រើ `tasks/update`.
- អានលទ្ធផល និងកំហុសស្ថានភាពចុងក្រោយ ហើយចាត់ទុក `tasks/cancel` ថាជាសំណើ
  មិនមែនជាការធានាទេ។
- បដិសេធចំណុចទាញ task ចំពោះអ្នកហៅផ្សេង។
- អនុវត្តច្បាប់ចរចាផ្នែកបន្ថែមទូទៅពី SEP-2133 ចំពោះ
  ផ្នែកបន្ថែមណាមួយ មិនមែនតែ Tasks ទេ។

## តម្រូវការជាមុន

បញ្ចប់មេរៀន [សំណើគ្មានស្ថានភាព](../../03-GettingStarted/17-stateless-core/README.md),
[សំណើច្រើនជុំ](../../03-GettingStarted/18-multi-round-trip/README.md),
និង [លក្ខណៈពិសេសពិធីការកម្រិតខ្ពស់](../mcp-protocol-features/README.md)។ មេរៀន
សំណើច្រើនជុំ `inputRequests` ពន្យល់អំពី `inputResponses`និង
ដែល Tasks យកមកប្រើឡើងវិញ។

| ភាសា | បរិស្ថានដំណើរការ | SDK ដែលបានកំណត់ជាក់លាក់ | សេចក្តីណែនាំ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [ដំណោះស្រាយ Python](solution/python/README.md) |

មិនត្រូវការធនធាន cloud ឬព័ត៌មានសម្ងាត់របស់ម៉ូដែលទេ។ ការបង្ហាញប្រើ
ការដឹកជញ្ជូន stdio។ ការធ្វើតេស្តក៏ដំណើរការ server តាមរយៈ Streamable HTTP ក្នុង
អង្គចងចាំ ជាមួយអ្នកហៅសាកល្បងពីរនាក់ផងដែរ។ ចំណាយពេលប្រហែល 60 ដល់ 75 នាទី។

## ដឹងថាពេលណាគួរប្រើ task

លក្ខណៈពិសេស MCP មួយចំនួនដោះស្រាយស្ថានភាព «វាចំណាយពេលយូរ»។ វាឆ្លើយតបនឹង
សំណួរផ្សេងៗគ្នា។

| យន្តការ | សំណួរដែលវាឆ្លើយ | រយៈពេលដែលវាមានសុពលភាព |
| --- | --- | --- |
| ការជូនដំណឹងអំពីដំណើរការ | «សំណើនេះដំណើរការដល់ណាហើយ?» | មានតែក្នុងអំឡុងពេលដែលស្ទ្រីមឆ្លើយតបរបស់សំណើនៅបើកប៉ុណ្ណោះ។ សូមមើល [លក្ខណៈពិសេសពិធីការកម្រិតខ្ពស់](../mcp-protocol-features/README.md#progress-and-cancellation). |
| ការជាវ | «ប្រាប់ខ្ញុំពេលកាតាឡុកផ្លាស់ប្តូរ» | មានតែខណៈពេលដែល `subscriptions/listen` ស្ទ្រីមនៅបើកប៉ុណ្ណោះ។ សូមមើល [ការជាវ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «ខ្ញុំនឹងសួរម្តងទៀតនៅពេលក្រោយ» | server រក្សាស្ថានភាពរបស់ task ដូច្នេះវានៅតែមានបន្ទាប់ពីផ្តាច់ការតភ្ជាប់ រហូតដល់ TTL របស់វាផុតកំណត់។ |
| សោ idempotency ឬសោប្រតិបត្តិការ | «តើអ្នកបានធ្វើវារួចហើយឬនៅ?» | ដរាបណាកម្មវិធីរបស់អ្នករក្សាទុកវា។ នេះជាជម្រើសរចនាកម្មវិធី មិនមែនជាលក្ខណៈពិសេស MCP ទេ។ |

សោ idempotency រារាំងការហៅដែលសាកឡើងវិញពីការធ្វើសកម្មភាពប៉ះពាល់ដដែលៗ។ លេខ
សម្គាល់ការងារដែលឧបករណ៍ត្រឡប់ជាអត្ថបទ គ្រាន់តែជាខ្លឹមសារក្នុងលទ្ធផលធម្មតាប៉ុណ្ណោះ។ ក្នុងករណីទាំងពីរ
client MCP ទូទៅមិនអាច polling ដើម្បីមើលលទ្ធផលបានទេ ហើយ server ក៏មិនដែល
ត្រឡប់ `resultType: "task"`ទេ។ ជាមួយ Tasks ពិធីការកំណត់ដោយផ្ទាល់នូវ
ចំណុចទាញ វិធី polling ការផ្លាស់ប្តូរព័ត៌មានបញ្ចូល និងស្ថានភាពចុងក្រោយ ដូច្នេះ
client ណាមួយដែលគាំទ្រផ្នែកបន្ថែមនេះអាចតាមដាន task បាន។

## ចរចាប្រើផ្នែកបន្ថែម

ផ្នែកបន្ថែមទាំងអស់អនុវត្តតាមច្បាប់ដូចគ្នា មិនថាអ្នកប្រើផ្នែកបន្ថែមណាក៏ដោយ។ ទំព័រ
[ការកំណត់កំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ចែងថា៖

- អត្តសញ្ញាណផ្នែកបន្ថែម **ត្រូវតែ** អនុវត្តតាមច្បាប់ដាក់ឈ្មោះ `_meta` key ដោយមាន
  បុព្វបទចាំបាច់។ អត្តសញ្ញាណដូចជា `tasks` តែម្នាក់ឯងមិនត្រឹមត្រូវទេ។
- ប្រសិនបើភាគីម្ខាងគាំទ្រផ្នែកបន្ថែម ហើយភាគីម្ខាងទៀតមិនគាំទ្រទេ ភាគីដែលគាំទ្រ
  នោះ **ត្រូវតែ** ត្រឡប់ទៅឥរិយាបថរបស់ពិធីការស្នូលវិញ ឬបដិសេធ
  សំណើដោយមានកំហុសសមស្រប។
- ផ្នែកបន្ថែម **គួរតែ** ចងក្រងជាឯកសារអំពីឥរិយាបថបម្រុងដែលរំពឹងទុក។

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) បន្ថែមថា
បុព្វបទរបស់អ្នកលក់ **គួរតែ** ជាឈ្មោះដែនបញ្ច្រាស ដូចជា
`io.modelcontextprotocol` ឬ `com.example`។ ផ្នែកបន្ថែមផ្លូវការប្រើ
`io.modelcontextprotocol` បុព្វបទ។

ក្នុង 2026-07-28 មិនមានការចាប់ដៃសម្គាល់ទេ ដូច្នេះការចរចាកើតឡើងនៅរាល់សំណើ។
client ប្រកាសផ្នែកបន្ថែមក្នុងសំណើរបស់ខ្លួន `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

server ផ្សព្វផ្សាយអត្តសញ្ញាណដូចគ្នានៅក្រោម `capabilities.extensions` ក្នុង
លទ្ធផលរបស់វា។ តម្លៃ `server/discover` មានន័យថា `{}` «គាំទ្រ ដោយគ្មានការកំណត់»។

Lab នេះកត់ត្រាឥរិយាបថបម្រុងរបស់វាដូចខាងក្រោម៖

| client មិនប្រកាស Tasks ហើយហៅ... | server... | មូលហេតុ |
| --- | --- | --- |
| `generate_report` | ដំណើរការរបាយការណ៍ភ្លាមៗ ហើយត្រឡប់លទ្ធផលធម្មតាដែលបានបញ្ចប់។ | ការត្រឡប់ទៅឥរិយាបថស្នូលដំណើរការបាន ដូច្នេះ server បន្ថយមុខងារដោយរលូន។ |
| `generate_report` ជាមួយ `require_approval: true` | ត្រឡប់កំហុស `-32021` ជាមួយ `data.requiredCapabilities.extensions`. | ការអនុម័តកណ្ដាលដំណើរការត្រូវការ task ដូច្នេះ server ត្រូវបដិសេធសំណើ។ |
| `tasks/get`, `tasks/update`ឬ `tasks/cancel` | ត្រឡប់កំហុស `-32021`. | សេចក្តីបញ្ជាក់ Tasks តម្រូវឱ្យធ្វើដូចនេះចំពោះ client ដែលមិនបានប្រកាសផ្នែកបន្ថែម។ |

SDK ក៏អនុវត្តច្បាប់បុព្វបទដែរ។ ការកំណត់ `Extension` ថ្នាក់រង
ដែលមានអត្តសញ្ញាណគ្មានបុព្វបទ នឹងបង្កកំហុស `TypeError` ភ្លាមៗនៅពេល Python អាន
ថ្នាក់នោះ។

## របៀបដំណើរការរបស់ task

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

task តែងតែស្ថិតក្នុងស្ថានភាពមួយក្នុងចំណោមស្ថានភាពទាំងប្រាំ។

| ស្ថានភាព | ចុងក្រោយ | អ្វីដែល `tasks/get` រួមបញ្ចូល |
| --- | --- | --- |
| `working` | ទេ | `pollIntervalMs` នៅពេល server ណែនាំមួយ |
| `input_required` | ទេ | `inputRequests`ដោយរក្សាទុកសំណើដែលមិនទាន់ដោះស្រាយទាំងអស់ |
| `completed` | បាទ/ចាស | `result`លទ្ធផលនៃសំណើដើម ទោះបីវាមាន `isError: true` |
| `failed` | បាទ/ចាស | `error`កំហុស JSON-RPC ដែលបញ្ចប់ task |
| `cancelled` | បាទ/ចាស | គ្មានអ្វីបន្ថែមទេ |

## ដំណើរការ lab

រៀបចំ [ដំណោះស្រាយ Python](solution/python/README.md)រួចដំណើរការពាក្យបញ្ជានេះពី
`solution/python`:

```powershell
python -W error client.py
```

client ចាប់ផ្តើមដំណើរការ server ដាច់ដោយឡែកបី តាមរយៈ stdio។ ទាំងបីប្រើ
ឯកសារ SQLite ដូចគ្នា។ អ្នកនឹងឃើញលទ្ធផលប្រហែលដូចនេះ៖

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

| លទ្ធផល | អ្វីដែលវាបង្ហាញ |
| --- | --- |
| `protocolVersion` | client និង server បានប្រើ 2026-07-28។ |
| `withoutExtension` | នៅពេលមិនបានជ្រើសរើសប្រើផ្នែកបន្ថែម ឧបករណ៍ដដែលបានត្រឡប់លទ្ធផលធម្មតា។ គ្មាន task ត្រូវបានបង្កើតទេ។ |
| `approvalWithoutExtension` | ការហៅដែលមិនអាចបញ្ចប់ដោយគ្មាន task ត្រូវបានបដិសេធដោយ `-32021`. |
| `handle` | បន្ទាប់ពីជ្រើសរើសប្រើផ្នែកបន្ថែម server បានត្រឡប់ចំណុចទាញ task។ client បានរក្សាទុកវា ហើយផ្តាច់ការតភ្ជាប់។ |
| `input requested` | client ថ្មី ដែលទាក់ទងជាមួយដំណើរការ server ថ្មី បាន polling ចំណុចទាញដែលបានរក្សាទុក ហើយរកឃើញថា task ត្រូវការការអនុម័ត។ |
| `resumed` | បន្ទាប់ពីការអនុម័ត task បានបញ្ចប់ដោយមានអត្ថបទរបាយការណ៍ដដែល។ |

### អានដាន wire

ការដំណើរការតាម Streamable HTTP ត្រូវបានរក្សាទុកក្នុង
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
វាបង្ហាញការផ្លាស់ប្តូរចំនួនប្រាំបី៖ `server/discover`ការហៅ `tools/call` ដែលត្រឡប់
task មួយ, ការធ្វើ `tasks/get` poll ចំនួនបួន, ការ `tasks/update`ស្នើសុំបញ្ចូលព័ត៌មាន និង `tasks/get`.
រាល់សំណើមាន `io.modelcontextprotocol/protocolVersion: 2026-07-28`
នៅក្នុង `_meta`។ លេខសម្គាល់ task ត្រូវបានជំនួសដោយ `<taskId>`។ នេះជាការធ្វើ poll ដែលរកឃើញ
ថា task កំពុងរង់ចាំការបញ្ចូលព័ត៌មាន៖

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

ផ្នែកដកស្រង់នេះលុបចោលវាលមួយចំនួន ដូចជា `createdAt`, `ttlMs`,
របស់ការស្នើសុំបញ្ចូលព័ត៌មាន `requestedSchema`និង `_meta`របស់ server។ សូមកត់សម្គាល់ថា
`tasks/get` លទ្ធផលប្រើ `resultType: "complete"`។ មានតែ `CreateTaskResult`
ពី `tools/call` ប៉ុណ្ណោះដែលប្រើ `"task"`.

ដើម្បីពិនិត្យដានដែលបាន commit សូមដំណើរការ `python -W error wire_trace.py --check`
ពី `solution/python`.

## ស្គាល់ច្បាប់

ច្បាប់ទាំងនេះយកមកពី
[សេចក្តីបញ្ជាក់ Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
លើកលែងតែតារាងបញ្ជាក់ផ្សេង។ ពាក្យគន្លឹះត្រូវគ្នានឹងសេចក្តីបញ្ជាក់យ៉ាងពិតប្រាកដ។

| ច្បាប់ | ពាក្យគន្លឹះ | កន្លែងដែលអ្នកឃើញវាក្នុង lab | ប្រភព |
| --- | --- | --- | --- |
| server ត្រឡប់ `CreateTaskResult` ទៅ client ដែលមិនបានរួមបញ្ចូលផ្នែកបន្ថែមក្នុងសំណើនោះ | **មិនត្រូវធ្វើ** | `intercept_tool_call` ពិនិត្យផ្នែកបន្ថែមដែលបានប្រកាសក្នុងសំណើជាមុន។ | [ការចរចាសមត្ថភាព][spec-negotiation] |
| server ត្រឡប់ `CreateTaskResult` តាមការសម្រេចចិត្តរបស់ខ្លួន សម្រាប់សំណើនីមួយៗ | **អាចធ្វើ** | `word_count` តែងតែឆ្លើយតបភ្លាមៗ។ `generate_report` ត្រឡប់ task មួយ។ | [ការចរចាសមត្ថភាព][spec-negotiation] |
| client ដែលប្រកាសផ្នែកបន្ថែម ត្រៀមខ្លួនដោះស្រាយបានទាំង `CallToolResult` ឬ `CreateTaskResult` | **ត្រូវតែ** | `TasksClientExtension` អះអាង `resultType: "task"`. | [ការចរចាសមត្ថភាព][spec-negotiation] |
| server ដែលមិនអាចបម្រើ client ដែលមិនបានប្រកាសដោយគ្មាន task ត្រូវត្រឡប់ `-32021` ហើយបញ្ជាក់ឈ្មោះផ្នែកបន្ថែម | **ត្រូវតែ** | `require_approval` ដោយគ្មានការជ្រើសរើសប្រើ | [ការចរចាសមត្ថភាព][spec-negotiation] |
| `resultType` ស្ថិតនៅ `"task"` លើ `CreateTaskResult` ហើយមិនដែលស្ថិតលើលទ្ធផលផ្សេងទៀតទេ | **ត្រូវតែ**, **មិនត្រូវធ្វើ** | ចំណុចទាញប្រើ `"task"`. `tasks/*` លទ្ធផលប្រើ `"complete"`. | [លទ្ធផលពហុទម្រង់][spec-polymorphic] |
| server ត្រឡប់ `CreateTaskResult` តែបន្ទាប់ពី task ត្រូវបានបង្កើតដោយធន់នឹងការបាត់បង់ទិន្នន័យប៉ុណ្ណោះ | **មិនត្រូវធ្វើ** | ការបញ្ចូលក្នុង SQLite ត្រូវបាន commit មុនពេលត្រឡប់ចំណុចទាញ។ | [ការបង្កើត task][spec-creation] |
| Client គោរពតាម `pollIntervalMs`ដែលអាចផ្លាស់ប្តូរនៅពេល task កំពុងដំណើរការ | **គួរតែ**, **អាច** | `TaskClient.wait` ប្រើចន្លោះពេលថ្មីបំផុត៖ 250 ms ខណៈកំពុងដំណើរការ និង 1000 ms ខណៈរង់ចាំការបញ្ចូលព័ត៌មាន។ | [ការធ្វើ poll task][spec-polling] |
| Client រក្សាទុកលេខសម្គាល់ task ដើម្បីអាចបន្ត polling បន្ទាប់ពីចាប់ផ្តើមឡើងវិញ | **គួរតែ** | `save_handle` និង `load_handle` | [ការធ្វើ poll task][spec-polling] |
| សម្រាប់ `input_required`, `inputRequests` មានសំណើដែលមិនទាន់ដោះស្រាយទាំងអស់ | **ត្រូវតែ** | `tasks/get` ត្រឡប់ `approval-1` រហូតដល់មានការឆ្លើយតប។ | [ការធ្វើ poll task][spec-polling] |
| Client ចាត់ទុកធាតុ `inputRequests` នីមួយៗដូចសំណើឯករាជ្យដែលមានតម្លៃស្មើគ្នា | **ត្រូវតែ** | គោលការណ៍ឆ្លើយតបលំនាំដើម `decline_all`បដិសេធអ្វីៗដែលមនុស្សមិនទាន់ពិនិត្យ។ | [សំណើធ្វើបច្ចុប្បន្នភាព task][spec-update] |
| រាល់ `inputRequests` key មានតែមួយគត់ក្នុងរយៈពេលអាយុកាលរបស់ task | **ត្រូវតែ** | `approval-1` ត្រូវបានចេញផ្សាយតែម្តង។ client ឆ្លើយតបនឹង key នីមួយៗតែម្តង។ | [សំណើធ្វើបច្ចុប្បន្នភាព task][spec-update] |
| ម៉ាស៊ីនមេបញ្ជាក់ការទទួល `tasks/update` ដោយលទ្ធផលទទេ ហើយមិនអើពើនឹងសោដែលមិនទាន់មានសំណើរង់ចាំ | **MUST**, **SHOULD** | សោដែលមិនស្គាល់ និងសោដែលបានប្រើម្ដងហើយ ត្រូវបានបញ្ជាក់ការទទួល ប៉ុន្តែមិនមានប្រសិទ្ធភាពអ្វីឡើយ។ | [សំណើធ្វើបច្ចុប្បន្នភាពភារកិច្ច][spec-update] |
| ការលុបចោលប្រើ `tasks/cancel`ប៉ុណ្ណោះ មិនដែលប្រើ `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [ការលុបចោលភារកិច្ច][spec-cancel] |
| បន្ទាប់ពីការបញ្ជាក់ការទទួលសំណើលុបចោល ស្ថានភាពអាចនៅតែ `working` ហើយអាចបញ្ចប់ក្នុងស្ថានភាពផ្សេងពី `cancelled` | **MAY** | ភារកិច្ចដែលកំពុងដំណើរការនឹងឈប់នៅជំហានបន្ទាប់របស់វា។ ភារកិច្ចដែលបានបញ្ចប់នឹងនៅតែ `completed`. | [ការលុបចោលភារកិច្ច][spec-cancel] |
| `failed` មិនត្រូវប្រើ `isError: true`។ ភារកិច្ចដែលបរាជ័យមាន `error`ហើយគួរតែមាន `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | ការយល់ព្រមដែលត្រូវបានបដិសេធ គឺជា `completed` ជាមួយ `isError`។ កំហុសរបស់កម្មវិធីបង្ហាញ គឺជា `failed` ជាមួយ `-32603`. | [កំហុសពេលប្រតិបត្តិភារកិច្ច][spec-exec-errors] |
| នៅលើ Streamable HTTP ម៉ាស៊ីនភ្ញៀវកំណត់ `Mcp-Name` ទៅជា `params.taskId` សម្រាប់ `tasks/get`, `tasks/update`ហើយ `tasks/cancel` | **MUST** | ម៉ូដែលសំណើកំណត់ `name_param = "taskId"`ដូច្នេះ SDK នឹងបំពេញបឋមកថានេះ។ | [បឋមកថាសម្រាប់ការបញ្ជូន][spec-routing] |
| ដែលមិនត្រឹមត្រូវ ឬមិនស្គាល់ `taskId` ត្រឡប់ `-32602` | **MUST** សម្រាប់ `tasks/get`, **SHOULD** សម្រាប់ការធ្វើបច្ចុប្បន្នភាព និងការលុបចោល | វិធីសាស្ត្រទាំងបីត្រឡប់ `-32602` "Failed to retrieve task: Task not found"។ | [កំហុសពិធីការ][spec-protocol-errors] |
| ម៉ាស៊ីនភ្ញៀវដែលមិនបានប្រកាស ហើយផ្ញើ `tasks/get`, `tasks/update`ឬ `tasks/cancel` ទទួលបាន `-32021` | **MUST** | `_load` ហៅ `require_client_extension`. | [កំហុសពិធីការ][spec-protocol-errors] |
| លេខសម្គាល់ភារកិច្ចមានអង់ត្រូពីគ្រប់គ្រាន់ ដើម្បីកុំឱ្យភាគីទីបីអាចទាយបាន | **MUST** | `secrets.token_urlsafe(32)` | [ការពិចារណាអំពីសុវត្ថិភាព][spec-security] |
| ម៉ាស៊ីនមេផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងអនុញ្ញាតរាល់សំណើភារកិច្ច | **MUST** | ភារកិច្ចនីមួយៗត្រូវបានរក្សាទុកជាមួយម្ចាស់របស់វា ហើយផ្ទុកតែសម្រាប់ម្ចាស់នោះប៉ុណ្ណោះ។ | [ការពិចារណាអំពីសុវត្ថិភាព][spec-security] |
| ក្រោយ TTL ម៉ាស៊ីនមេអាចសម្គាល់ភារកិច្ចថា `failed` ហើយលុបវាចោល | **MAY** | មន្ទីរពិសោធន៍លុបភារកិច្ចដែលផុតកំណត់ ហើយត្រឡប់ `-32602` "Task has expired"។ | [ការស្ទង់ស្ថានភាពភារកិច្ច][spec-polling] |
| នៅលើ HTTP ម៉ាស៊ីនមេបដិសេធបឋមកថា `Mcp-Name` ដែលមិនត្រូវគ្នានឹងតួសារដោយត្រឡប់ HTTP 400 ហើយ `-32020` | **MUST** (ស្នូល) | `check_routing_header` | [ការផ្ទៀងផ្ទាត់ម៉ាស៊ីនមេ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ការអនុវត្តក្នុងមន្ទីរពិសោធន៍នេះ

ជម្រើសទាំងនេះមិនមែនជាតម្រូវការរបស់លក្ខណៈបច្ចេកទេសទេ។ វាជាការអនុវត្តផ្នែកវិស្វកម្មដែល
ធ្វើឱ្យមន្ទីរពិសោធន៍នេះមានសុវត្ថិភាពជាង ឬងាយស្រួលអនុវត្តតាមជាង។

- **ប្រើកំហុសដូចគ្នាចំពោះសំណើពីអ្នកហៅផ្សេង.** លក្ខណៈបច្ចេកទេសតម្រូវឱ្យមានការត្រួតពិនិត្យ
  ការអនុញ្ញាតលើរាល់សំណើភារកិច្ច ប៉ុន្តែមិនកំណត់កំហុសសម្រាប់
  អ្នកហៅខុសទេ។ មន្ទីរពិសោធន៍នេះត្រឡប់កំហុស `-32602` "Task not found" ដូចគ្នានឹងករណី
  ភារកិច្ចមិនមាន ដើម្បីកុំឱ្យអ្នកហៅដឹងថាតើភារកិច្ចរបស់អ្នកផ្សេង
  មានឬអត់។
- **ការរង់ចាំបន្តដោយមានភាពចៃដន្យ.** នៅពេលម៉ាស៊ីនមេណែនាំចន្លោះពេល ម៉ាស៊ីនភ្ញៀវ
  រង់ចាំរយៈពេលនោះ បូកនឹងភាពចៃដន្យរហូតដល់ 10% ដែលជួយបំបែកចន្លោះពេលរបស់ម៉ាស៊ីនភ្ញៀវជាច្រើន។ បើគ្មានការណែនាំទេ វាបង្កើនពេលរង់ចាំពី 1 វិនាទី ដល់អតិបរមា 30
  វិនាទី។
  វិនាទី។
- **`Mcp-Name` ការផ្ទៀងផ្ទាត់សម្រាប់ `tasks/*`.** តារាងបឋមកថាស្នូលរាយ
  `Mcp-Name` តែសម្រាប់ `tools/call`, `resources/read`និង `prompts/get`និង
  SDK ពិនិត្យតែវិធីសាស្ត្រទាំងនោះប៉ុណ្ណោះ។ ដោយសារលក្ខណៈបច្ចេកទេស Tasks តម្រូវឱ្យម៉ាស៊ីនភ្ញៀវ
  ផ្ញើ `Mcp-Name` សម្រាប់ការបញ្ជូន មន្ទីរពិសោធន៍នេះអនុវត្តច្បាប់ Server Validation របស់ស្នូល
  ចំពោះ `tasks/*` ផងដែរ ដើម្បីកុំឱ្យរ៉ោតទ័រ និងម៉ាស៊ីនមេមានការយល់ខុសគ្នាអំពី
  ថាសំណើនេះសំដៅលើភារកិច្ចណា។
- **កម្មករដែលដំណើរការតាមតម្រូវការ.** របាយការណ៍សាកល្បងនឹងឈានទៅមុខមួយជំហានរាល់ពេល
  ផ្ទុកភារកិច្ច ដោយផ្អែកលើនាឡិកា។ វាធ្វើឱ្យការធ្វើតេស្តមានលទ្ធផលកំណត់ជាក់លាក់។
  ម៉ាស៊ីនមេពិតប្រាកដដំណើរការការងារនៅផ្ទៃខាងក្រោយ ឬលើជួររង់ចាំ។
- **ការផ្ទុកទិន្នន័យ SQLite.** SQLite គ្រប់គ្រាន់ដើម្បីបង្ហាញថាភារកិច្ចនៅតែមានក្រោយពី
  ការចាប់ផ្ដើមឡើងវិញ។ ការដាក់ឱ្យប្រើប្រាស់ដែលមានម៉ាស៊ីនមេច្រើនត្រូវការការផ្ទុកទិន្នន័យរួម
  ឬការបញ្ជូនដោយ `Mcp-Name` ទៅកាន់ធាតុដែលផ្ទុកភារកិច្ចនោះ។
- **អត្តសញ្ញាណក្នុងតំបន់លើ stdio.** stdio មិនមានការផ្ទៀងផ្ទាត់អត្តសញ្ញាណទេ ដូច្នេះភារកិច្ច stdio ទាំងអស់
  ជារបស់អ្នកប្រើក្នុងតំបន់។ តាម HTTP ភារកិច្ចជារបស់អ្នកហៅដែលបាន
  ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។
- **សញ្ញាសម្គាល់សាកល្បងដែលកំណត់ជាមុន.** ការធ្វើតេស្ត HTTP ទទួលយក `alice-token` និង
  `bob-token`។ ម៉ាស៊ីនមេពិតប្រាកដផ្ទៀងផ្ទាត់សញ្ញាសម្គាល់ដែលម៉ាស៊ីនមេអនុញ្ញាតសិទ្ធិ
  ចេញឱ្យ។

> [!WARNING]
> លេខសម្គាល់ភារកិច្ចមិនមែនជាភស្តុតាងបញ្ជាក់ថាអ្នកហៅមានសិទ្ធិមើលភារកិច្ចនោះទេ។ លក្ខណៈបច្ចេកទេស
> អនុញ្ញាតឱ្យម៉ាស៊ីនមេចាត់ទុកលេខសម្គាល់ភារកិច្ចជាសញ្ញាសម្គាល់អ្នកកាន់ សម្រាប់ស្ថានភាពដែលវារក្សាទុកផ្ទាល់ ប៉ុន្តែ
> នៅតែតម្រូវឱ្យពិនិត្យការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងការអនុញ្ញាតលើរាល់សំណើភារកិច្ច។
> ចងភ្ជាប់ភារកិច្ចនីមួយៗទៅនឹងអ្នកហៅដែលបានបង្កើតវា។

## ស្វែងយល់អំពីម៉ាស៊ីនមេ

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) កំណត់ថ្នាក់ផ្នែកបន្ថែមមួយ។
`intercept_tool_call` ដំណើរការមុនការដោះស្រាយឧបករណ៍ធម្មតារបស់ SDK ដូច្នេះវាអាច
ជ្រើសរើសទម្រង់លទ្ធផល៖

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

`methods()` ចុះឈ្មោះ `tasks/get`, `tasks/update`ហើយ `tasks/cancel` ជា
`MethodBinding` វត្ថុដែល SDK ផ្ដល់សេវាតែសម្រាប់កំណែពិធីការ
2026-07-28 ប៉ុណ្ណោះ។ វិធីសាស្ត្រភារកិច្ចទាំងអស់ផ្ទុកភារកិច្ចតាមលំដាប់ដូចគ្នានេះ៖

1. ពិនិត្យថា `Mcp-Name` ត្រូវគ្នានឹង `params.taskId` នៅលើ HTTP។
2. ពិនិត្យថាសំណើនេះបានប្រកាសផ្នែកបន្ថែមនេះ។
3. ផ្ទុកភារកិច្ចតែសម្រាប់អ្នកហៅដែលជាម្ចាស់វាប៉ុណ្ណោះ។
4. លុបភារកិច្ច ហើយត្រឡប់កំហុស ប្រសិនបើ TTL របស់វាបានផុតកំណត់។
5. ដំណើរការការងារសាកល្បងរហូតដល់ពេលបច្ចុប្បន្ន។

`tasks/cancel` គ្រាន់តែកត់ត្រាបំណងប៉ុណ្ណោះ។ ភារកិច្ចដែលកំពុងដំណើរការនឹងឈប់នៅព្រំដែន
ជំហានបន្ទាប់។ ភារកិច្ចដែលកំពុងរង់ចាំការបញ្ចូលមិនមានការងារកំពុងដំណើរការទេ ដូច្នេះវាត្រូវបាន
លុបចោលភ្លាមៗ។ ភារកិច្ចដែលបានបញ្ចប់រួចហើយ នឹងរក្សាស្ថានភាពចុងក្រោយរបស់វា។

មន្ទីរពិសោធន៍នេះមិនអនុវត្ត `tasks/result` ឬ `tasks/list`ទេ។ វាជាផ្នែកនៃ Tasks API ពិសោធន៍
ចាស់ជាង ហើយមិនមានក្នុងផ្នែកបន្ថែមនេះទេ។

## ស្វែងយល់អំពីម៉ាស៊ីនភ្ញៀវ

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ផ្ដល់វិធីពីរយ៉ាងឱ្យអ្នកប្រើភារកិច្ច។

- **ដោយស្វ័យប្រវត្តិ.** `TasksClientExtension` ប្រកាសផ្នែកបន្ថែម ហើយទាមទារ
  លទ្ធផលដោយប្រើ `resultType: "task"`. `Client.call_tool` បន្ទាប់មកស្ទង់ស្ថានភាពភារកិច្ច
  ជំនួសអ្នក ហើយត្រឡប់ `CallToolResult`ចុងក្រោយ ដូច្នេះកូដរបស់អ្នកមើលទៅដូចគ្នា
  នឹងការហៅដែលមិនបានប្រើភារកិច្ច។
- **ដោយច្បាស់លាស់.** `session.call_tool(..., allow_claimed=True)` ត្រឡប់
  ចំណុចទាញដើម។ រក្សាទុកវា ហើយពេលក្រោយបញ្ជូនវាទៅ `TaskClient.wait`ដែលស្ទង់ស្ថានភាព ឆ្លើយតប
  សំណើបញ្ចូលនីមួយៗម្ដង ហើយត្រឡប់ស្ថានភាពចុងក្រោយ។

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` បម្លែងភារកិច្ចដែលបានបញ្ចប់ទៅជាអ្វីដែល `tools/call` នឹងបាន
ត្រឡប់។ វាបោះ `MCPError` សម្រាប់ `failed` និង `TaskCancelledError` សម្រាប់
`cancelled`.

> [!NOTE]
> ការសាកល្បងអនុម័តសំណើបញ្ចូលដោយស្វ័យប្រវត្តិ ដើម្បីឱ្យវាអាចដំណើរការដោយមិនចាំបាច់មាន
> អ្នក។ នៅក្នុងម៉ាស៊ីនដែលប្រើប្រាស់ពិត សូមបង្ហាញការស្នើសុំព័ត៌មានបន្ថែមទៅមនុស្ស ដូចដែលអ្នកនឹងធ្វើចំពោះសំណើ
> ផ្ទាល់។ `elicitation/create` ភារកិច្ចមិនមែនជាបណ្តាញដែលគួរឱ្យទុកចិត្តជាងនេះទេ។

## ផ្ទៀងផ្ទាត់ឥរិយាបថ

ពី [`solution/python`](solution/python/README.md)ដំណើរការការធ្វើតេស្តទាំង 21 ក្នុង
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

ការធ្វើតេស្តភាគច្រើនក៏ពិនិត្យករណីអវិជ្ជមានផងដែរ ដូច្នេះវានឹងបរាជ័យដោយមូលហេតុត្រឹមត្រូវ ប្រសិនបើ
ឥរិយាបថមានបញ្ហា។

| ការធ្វើតេស្ត | អ្វីដែលវាបញ្ជាក់ |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | បើគ្មានការជ្រើសចូល ការហៅនឹងត្រឡប់លទ្ធផលពេញលេញ ហើយឃ្លាំងផ្ទុកភារកិច្ចនៅទទេ។ ការហៅដូចគ្នាដែលជ្រើសចូល បង្កើតភារកិច្ចមួយ។ |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`និង `tasks/cancel` ពីម៉ាស៊ីនភ្ញៀវដែលមិនបានប្រកាស ត្រឡប់ `-32021` ហើយបញ្ជាក់ឈ្មោះផ្នែកបន្ថែម។ ការលុបចោលដែលត្រូវបានបដិសេធមិនមានប្រសិទ្ធភាពទេ។ |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ការហៅដែលមិនអាចដំណើរការដោយគ្មានភារកិច្ច ត្រូវបានបដិសេធ ហើយមិនបង្កើតភារកិច្ចទេ។ |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` ប្រកាសផ្នែកបន្ថែមនៅ 2026-07-28។ ឧបករណ៍សម្គាល់ដែលគ្មានបុព្វបទត្រូវបានបដិសេធ។ |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ម៉ាស៊ីនភ្ញៀវដែលបានជ្រើសចូលទទួលលទ្ធផលភ្លាមៗពី `word_count` និងទទួលបានភារកិច្ចពី `generate_report`។ អាគុយម៉ង់មិនត្រឹមត្រូវត្រឡប់កំហុសឧបករណ៍ មិនមែនភារកិច្ចទេ។ |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ត្រឡប់លទ្ធផលចុងក្រោយនៃភារកិច្ច។ |
| `test_task_survives_client_and_server_restart` | ម៉ាស៊ីនមេថ្មី និងម៉ាស៊ីនភ្ញៀវថ្មីដែលប្រើឯកសារ SQLite ដូចគ្នា អាចបន្តចំណុចទាញដែលបានរក្សាទុករហូតដល់បញ្ចប់។ ចំណុចទាញដែលបានរក្សាទុកមិនផ្ទុកព័ត៌មានម្ចាស់ទេ។ ឃ្លាំងទទេត្រឡប់ "Task not found"។ |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ដោយបិទភាពចៃដន្យ និងប្រើនាឡិកាក្លែងក្លាយ ម៉ាស៊ីនភ្ញៀវរង់ចាំតាមចន្លោះពេលដែលបានណែនាំយ៉ាងត្រឹមត្រូវ (250 ms បន្ទាប់មក 1000 ms ខណៈរង់ចាំការបញ្ចូល)។ រាល់ `tasks/*` សំណើមានលេខសម្គាល់ភារកិច្ចក្នុង `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ការអនុវត្ត៖ ភាពចៃដន្យបន្ថែមតែពេលវេលាប៉ុណ្ណោះ ហើយមិនលើស 10% ទេ។ បើគ្មានការណែនាំ ចន្លោះពេលនឹងកើនទ្វេដងរហូតដល់ 30 វិនាទី។ |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ដែលខុស ឬបាត់ `Mcp-Name` ត្រឡប់ HTTP 400 និង `-32020`។ បើត្រឹមត្រូវ វានឹងត្រឡប់ភារកិច្ច។ |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` ឆ្លើយតប `approval-1`ហើយភារកិច្ចបន្តដំណើរការ និងបញ្ចប់។ សោដែលមិនស្គាល់ និងសោដែលបានប្រើម្ដងហើយ ត្រូវបានមិនអើពើ។ |
| `test_declined_input_completes_with_tool_error_not_failed` | ការយល់ព្រមដែលត្រូវបានបដិសេធ បញ្ចប់ជា `completed` ជាមួយ `isError: true`មិនមែនជា `failed`. |
| `test_completed_task_carries_the_tool_result` | ភារកិច្ចដែលបានបញ្ចប់មានលទ្ធផលឧបករណ៍។ ភារកិច្ចដែលកំពុងដំណើរការមិនទាន់មានលទ្ធផលនៅឡើយ។ |
| `test_failed_task_carries_the_json_rpc_error` | ភារកិច្ចដែលបរាជ័យមាន `-32603` និងសារស្ថានភាព។ `final_result` បោះវា។ |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ក្រោយការបញ្ជាក់ការទទួលសំណើលុបចោល ភារកិច្ចនៅតែ `working`។ វានឹង `cancelled` តែបន្ទាប់ពីជំហានបន្ទាប់របស់វាប៉ុណ្ណោះ។ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ការលុបចោលភារកិច្ចដែលបានបញ្ចប់រួចហើយ ទុកឱ្យវា `completed`។ ភារកិច្ចដែលកំពុងរង់ចាំការបញ្ចូល ត្រូវបានលុបចោលភ្លាមៗ។ |
| `test_different_principal_is_denied_the_handle` | អ្នកហៅផ្សេងដែលមានលេខសម្គាល់ភារកិច្ចត្រឹមត្រូវ នឹងទទួល "Task not found" ពីវិធីសាស្ត្រភារកិច្ចទាំងបី។ ភារកិច្ចរបស់ម្ចាស់នៅតែបញ្ចប់បាន។ |
| `test_unknown_and_expired_task_ids_are_invalid_params` | លេខសម្គាល់ភារកិច្ចដែលមិនស្គាល់ ឬផុតកំណត់ ត្រឡប់ `-32602`ហើយភារកិច្ចដែលផុតកំណត់ត្រូវបានលុបចោល។ |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | ដានដែលបានកត់ត្រាទុក ផ្ញើ 2026-07-28 នៅគ្រប់សំណើ។ កំណែដែលត្រូវបានបន្ថយ ឬ `Mcp-Name` ដែលបាត់ នឹងត្រូវបានរកឃើញ។ |
| `test_fresh_capture_matches_the_committed_trace` | ការចាប់យកថ្មីត្រូវគ្នានឹងដានដែលបានកត់ត្រាទុក។ |
| `test_documented_client_resumes_in_new_processes` | `client.py` ដំណើរការជា subprocess ពិតប្រាកដ បង្ហាញរបាយការណ៍ដែលបានបង្ហាញពីមុន ហើយលុបថតស្ថានភាពរបស់វាចោល។ |

## ការដោះស្រាយបញ្ហា

| រោគសញ្ញា | មូលហេតុ និងដំណោះស្រាយ |
| --- | --- |
| `-32021` "Client did not declare required extension" | សំណើមិនបានប្រកាស `io.modelcontextprotocol/tasks`ទេ។ បញ្ជូន `extensions=[TasksClientExtension()]` ទៅ `Client`។ ការប្រកាសមានសុពលភាពតាមសំណើនីមួយៗ ដូច្នេះរាល់សំណើភារកិច្ចត្រូវតែបញ្ចូលវា។ |
| `-32602` "Failed to retrieve task: Task not found" | លេខសម្គាល់ខុស ភារកិច្ចជារបស់អ្នកហៅផ្សេង ឬម៉ាស៊ីនមេត្រូវបានចាប់ផ្ដើមដោយប្រើ `--db` ឯកសារផ្សេង។ |
| `-32602` "Failed to retrieve task: Task has expired" | TTL រយៈពេល 15 នាទីរបស់ភារកិច្ចបានផុតកំណត់។ ចាប់ផ្ដើមភារកិច្ចថ្មី។ |
| HTTP 400 ដោយសារ `-32020` | `Mcp-Name` មិនត្រូវគ្នានឹង `params.taskId`។ ផ្ញើម៉ូដែលសំណើភារកិច្ចពី `client.py`ដែលកំណត់បឋមកថាជំនួសអ្នក។ |
| `UnexpectedClaimedResult` | អ្នកបានហៅ `session.call_tool` លើលទ្ធផលភារកិច្ចដោយគ្មាន `allow_claimed=True`។ ប្រើ `Client.call_tool`ឬបញ្ជូន `allow_claimed=True` ហើយដោះស្រាយចំណុចទាញដោយខ្លួនឯង។ |
| `test_fresh_capture_matches_the_committed_trace` បរាជ័យបន្ទាប់ពីធ្វើបច្ចុប្បន្នភាព SDK | trace កត់ត្រាឈ្មោះ និងកំណែរបស់ client ក្នុង SDK។ បង្កើតវាឡើងវិញដោយប្រើ `python -W error wire_trace.py` ហើយពិនិត្យ diff។ |

## អ្វីដែលវាជំនួស

លក្ខណៈបច្ចេកទេសចុះថ្ងៃទី 2025-11-25 មាន
[ឧបករណ៍ tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ពិសោធន៍នៅក្នុងពិធីការស្នូល។ វាប្រើ `task` ប៉ារ៉ាម៉ែត្រមួយនៅលើសំណើ និង
`tasks/result` វិធីសាស្ត្រ `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) បានផ្លាស់ប្តូរ
tasks ទៅក្នុងផ្នែកបន្ថែមនេះ ហើយបានកែប្រែការរចនា៖

- ម៉ាស៊ីនមេសម្រេចចិត្តតាមសំណើនីមួយៗថាតើត្រូវត្រឡប់ task មួយឬអត់។ Client គ្រាន់តែ
  ប្រកាសថាអាចគ្រប់គ្រង task មួយបានប៉ុណ្ណោះ។
- `tasks/get` ត្រឡប់លទ្ធផលចុងក្រោយភ្លាមៗ ដូច្នេះមិនមាន `tasks/result`.
- មិនមាន `tasks/list`ទេ ដូច្នេះអ្នកហៅម្នាក់មិនអាចស្វែងរក
  tasks របស់អ្នកហៅផ្សេងទៀតបានទេ។
- ការបញ្ចូលទិន្នន័យក្នុងពេលដំណើរការប្រើ `inputRequests` និង `tasks/update`ដែលមានទម្រង់ដូចគ្នា
  នឹងសំណើដែលឆ្លងកាត់ច្រើនជុំ។

ផ្នែកបន្ថែមនេះមិនត្រូវគ្នាតាម wire ជាមួយកំណែពិសោធន៍ទេ។ កុំ
ចម្លង `tasks/result` ឬ `tasks/list` ឧទាហរណ៍ចាស់ៗទៅក្នុងការអនុវត្តបច្ចុប្បន្ន។ ម៉ាស៊ីនមេក្នុង lab នេះឆ្លើយតបចំពោះវិធីសាស្ត្រទាំងពីរដោយ
នៅក្នុងការអនុវត្ត។ ម៉ាស៊ីនមេក្នុង lab នេះឆ្លើយតបចំពោះវិធីសាស្ត្រទាំងពីរដោយ `-32601` វិធីសាស្ត្រ
មិនត្រូវបានរកឃើញ។

Lab នេះជាការបន្តអនុវត្តជាក់ស្តែងពីកថាខណ្ឌ Tasks ក្នុង
[លក្ខណៈពិសេសពិធីការកម្រិតខ្ពស់](../mcp-protocol-features/README.md#logging-and-extensions),
ដែលចេតនាមិនផ្សព្វផ្សាយអំពី Tasks។ សម្រាប់ផ្នែកបន្ថែម Beta ផ្សេងទៀត សូមមើល
[ផ្នែកបន្ថែម Beta](../mcp-beta-extensions/README.md).

## ដែនកំណត់

ផ្នែកទាំងនេះមិនត្រូវបានសាកល្បងទេ។ សូមចាត់ទុកថា **មិនទាន់បានផ្ទៀងផ្ទាត់**.

- ភាសាផ្សេងទៀត។ មានតែដំណោះស្រាយ Python ប៉ុណ្ណោះដែលត្រូវបានចងក្រងជាឯកសារនៅទីនេះ។
- OAuth ពិតប្រាកដ, TLS និង listener បណ្តាញ។ ការធ្វើតេស្ត HTTP ប្រើ
  ASGI transport ក្នុងអង្គចងចាំ និង demo token ដែលកំណត់ជាមុន។
- `notifications/tasks` លើ `subscriptions/listen`។ ម៉ាស៊ីនមេ **អាច** ផ្ញើ
  ស្ថានភាព task តាមរបៀបនេះបាន ប៉ុន្តែ lab នេះប្រើតែការស្ទង់មតិប៉ុណ្ណោះ។
- ការកំណត់អត្រាសំណើរបស់ client នៅផ្នែកម៉ាស៊ីនមេ ដែលស្ទង់មតិញឹកញាប់ជាង
  `pollIntervalMs`.
- ការបញ្ជូនតាម `Mcp-Name` នៅទូទាំង instance ម៉ាស៊ីនមេជាច្រើន។
- ចម្លើយតប `-32601` សម្រាប់ `tasks/result` និង `tasks/list` ត្រូវបានផ្ទៀងផ្ទាត់
  ដោយប្រើសំណើដោយដៃ មិនមែនតាមរយៈការធ្វើតេស្តទេ។

## ប្រភពឯកសារ

- [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  និង [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview),
  ដែលបញ្ជាក់ដំណាក់កាល Beta។ ដំណាក់កាលត្រូវបានកំណត់ដោយ
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- លក្ខណៈបច្ចេកទេស និង schema របស់ Tasks ដែលបានកំណត់ជាប់នឹង `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  និង
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663៖ ផ្នែកបន្ថែម Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  និង [SEP-2133៖ ផ្នែកបន្ថែម](https://modelcontextprotocol.io/seps/2133-extensions).
- ទំព័រ Core ចុះថ្ងៃទី 2026-07-28៖
  [ការចរចាអំពីផ្នែកបន្ថែម](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [កូដកំហុស](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  និង [ការផ្ទៀងផ្ទាត់ម៉ាស៊ីនមេ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel ដែលបានដំឡើង): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ការគ្រប់គ្រង),
  `mcp/server/request_state.py` (`authenticated_principal`)និង
  `mcp_types/_types.py` (ប្រភេទ task ដែលមានតែក្នុងកំណែ 2025-11-25 ប៉ុណ្ណោះ).

ត្រឡប់ទៅកាន់ [ផ្លូវសិក្សាម៉ូឌុល](../README.md#lessons-and-sample-projects).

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
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->