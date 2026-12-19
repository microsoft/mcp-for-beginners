# កិច្ចការ​ក្នុង C# (.NET)

មេរៀននេះកំណត់គោលដៅលើ [ការបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

វ៉ារ្យ៉ង់នេះប្រើ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ជំនួសឱ្យការសរសេរផ្នែកបន្ថែមដោយដៃ។ សូមអាន
[ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md) ជាមុនសិន។ [ដំណោះស្រាយ Python](../python/README.md)
គឺជាមន្ទីរពិសោធន៍ពេញលេញ។ ឧទាហរណ៍នេះមានទំហំតូចជាង។ វាបង្ហាញពីការបើកប្រើដោយជ្រើសរើស ចំណុចទាញកិច្ចការ ការពិនិត្យស្ថានភាព ការលុបចោល និងរបៀបភ្ជាប់កិច្ចការនីមួយៗទៅអ្នកហៅដែល
បានបង្កើតវា។
វា

## តម្រូវការជាមុន

| ឧបករណ៍ ឬកញ្ចប់ | កំណែ |
| --- | --- |
| SDK .NET | 10.0.404 (គោលដៅ `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks គឺជាផ្នែកបន្ថែម ដូច្នេះវាត្រូវបានចែកចាយក្នុងកញ្ចប់ផ្ទាល់ខ្លួន។ កញ្ចប់ស្នូល
`ModelContextProtocol` មិនរួមបញ្ចូលវាទេ។

## ឯកសារ

| ឯកសារ | មុខងារ |
| --- | --- |
| `TasksReport.csproj` | គម្រោង និងកំណែដែលបានកំណត់ជាក់លាក់សម្រាប់កញ្ចប់របស់វា។ |
| `ReportTools.cs` | ឧបករណ៍ `generate_report` ដែលដំណើរការយឺត។ វាមិនដឹងអំពី Tasks ទេ។ |
| `OwnedTaskStore.cs` | កម្មវិធី `IMcpTaskStore` រុំដែលភ្ជាប់កិច្ចការនីមួយៗទៅអ្នកហៅដែលបានបង្កើតវា។ |
| `Program.cs` | ម៉ាស៊ីនបម្រើ stdio។ `AddReportServer` ចុះឈ្មោះឧបករណ៍ និងហៅ `WithTasks(store)`. |
| `SelfTest.cs` | ការត្រួតពិនិត្យទទួលយកចំនួនប្រាំប្រឆាំងនឹង SDK ពិត ដែលដំណើរការដោយប្រើ `--self-test`. |

## ដំណើរការការធ្វើតេស្តដោយខ្លួនឯង

នៅក្នុងថតនេះ៖

```powershell
dotnet run -- --self-test
```

កូដចេញគឺ `0` លុះត្រាតែការត្រួតពិនិត្យទាំងអស់ឆ្លងកាត់។ រំពឹងថានឹងឃើញលទ្ធផលនេះ។ លេខសម្គាល់កិច្ចការ
ខុសគ្នារាល់ពេលដំណើរការ។

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ការត្រួតពិនិត្យបួនដំបូងភ្ជាប់អ្នកហៅពីរនាក់ គឺ Alice និង Bob តាមរយៈស្ទ្រីមក្នុងអង្គចងចាំ។
អ្នកហៅនីមួយៗទទួលបានអាំងស្តង់ម៉ាស៊ីនបម្រើផ្ទាល់ខ្លួន ប៉ុន្តែពួកគេចែករំលែកឃ្លាំងកិច្ចការតែមួយ ដូចអ្នកប្រើពីរនាក់ដែលបានចូលគណនីក្នុងការដាក់ពង្រាយតែមួយ។ ការត្រួតពិនិត្យចុងក្រោយចាប់ផ្តើមកម្មវិធីនេះ
ជា​ម៉ាស៊ីនបម្រើ stdio ក្នុងដំណើរការកូន។
កម្មវិធីនេះ

អតិថិជនគ្រប់រូបកំណត់ជាក់លាក់ `McpClientOptions.ProtocolVersion` ទៅ `2026-07-28`ដូច្នេះ
ម៉ាស៊ីនបម្រើដែលគាំទ្រតែការកែសម្រួលចាស់ជាងនេះ នឹងធ្វើឱ្យការដំណើរការបរាជ័យ។ វាមិនត្រឡប់
ទៅប្រើកំណែចាស់ជាងនេះទេ។

## ដំណើរការម៉ាស៊ីនបម្រើ

បើគ្មាន `--self-test`ទេ កម្មវិធីនេះគឺជាម៉ាស៊ីនបម្រើ MCP stdio។ ចង្អុល MCP host
ទៅកាន់វា៖

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

កំណត់ហេតុត្រូវបានសរសេរទៅ stderr ពីព្រោះ stdout ផ្ទុកសាររបស់ JSON-RPC។

## របៀបដំណើរការ

ម៉ាស៊ីនបម្រើបើកប្រើវាតែម្តង៖

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ប្រកាសអំពី `io.modelcontextprotocol/tasks` ផ្នែកបន្ថែម និង
ផ្តល់សេវា `tasks/get`, `tasks/update`និង `tasks/cancel`។ តាមលំនាំដើម ឧបករណ៍គ្រប់មុខ
អាចដំណើរការជាកិច្ចការបាន។ ការហៅមួយក្លាយជាកិច្ចការ លុះត្រាតែសំណើបើកប្រើវា៖

- `CallToolAsync` មិនបើកប្រើវាទេ ដូច្នេះលទ្ធផលត្រឡប់មកភ្លាមៗជាមួយ
  `resultType: "complete"`.
- `CallToolAsTaskAsync` បន្ថែមផ្នែកបន្ថែមទៅក្នុងសំណើ។ ម៉ាស៊ីនបម្រើត្រឡប់
  ជា `CreateTaskResult` ដែលមាន `resultType: "task"`លេខសម្គាល់កិច្ចការ និងចន្លោះពេលសម្រាប់ពិនិត្យស្ថានភាព បន្ទាប់មកដំណើរការឧបករណ៍នៅផ្ទៃខាងក្រោយ។
  ចន្លោះពេលសម្រាប់ពិនិត្យស្ថានភាព បន្ទាប់មកដំណើរការឧបករណ៍នៅផ្ទៃខាងក្រោយ។
- `GetTaskAsync(taskId)` ត្រឡប់ `working` រហូតដល់កិច្ចការឈានដល់
  `completed`, `failed`ឬ `cancelled`។ រង់ចាំ `PollIntervalMs` រវាងការហៅនីមួយៗ។
- `CancelTaskAsync(taskId)` គ្រាន់តែបញ្ជាក់ថាអ្នកចង់ឱ្យបញ្ឈប់កិច្ចការប៉ុណ្ណោះ។ បន្ត
  ពិនិត្យស្ថានភាពដើម្បីមើលស្ថានភាពចុងក្រោយ។ កិច្ចការដែលបានបញ្ចប់រួចហើយ នឹងរក្សា
  ស្ថានភាពរបស់វា។

## ភ្ជាប់កិច្ចការទៅអ្នកហៅ

`InMemoryMcpTaskStore` មិនតាមដានថាអ្នកណាបានបង្កើតកិច្ចការទេ។ ដោយខ្លួនវាផ្ទាល់ អតិថិជនណាមួយ
ដែលដឹងលេខសម្គាល់កិច្ចការ អាចអាន ឬលុបចោលកិច្ចការនោះបាន។ `OwnedTaskStore`
រុំឃ្លាំងដែលបានចែករំលែកតែម្តងសម្រាប់អ្នកហៅម្នាក់ៗ៖

- `CreateTaskAsync` កត់ត្រាអ្នកហៅថាជាម្ចាស់។
- `GetTaskAsync` ត្រឡប់ `null` សម្រាប់កិច្ចការរបស់អ្នកហៅផ្សេង។ បន្ទាប់មក SDK
  ឆ្លើយតប `-32602 Unknown task`ដែលជាកំហុសដូចគ្នានឹងលេខសម្គាល់ដែលរកមិនឃើញ ដូច្នេះ
  គ្មាននរណាអាចស្ទាបស្ទង់រកលេខសម្គាល់កិច្ចការរបស់អ្នកហៅផ្សេងបានទេ។
- `SetCancelledAsync` និង `ResolveInputRequestsAsync` បោះកំហុសដដែលនោះ
  សម្រាប់កិច្ចការរបស់អ្នកហៅផ្សេង។

ការបដិសេធការលុបចោលត្រូវតែ **បោះកំហុស**. នៅក្នុង SDK 2.4.1 កម្មវិធីដោះស្រាយ `tasks/cancel` មិនអើពើនឹង
ដែល `bool` វា `SetCancelledAsync` ត្រឡប់មកវិញ។ បន្ទាប់មកវាលុបចោលការងារ
ដែលកំពុងដំណើរការ ប្រសិនបើការងារនោះស្ថិតនៅលើអាំងស្តង់ម៉ាស៊ីនបម្រើដូចគ្នា ហើយតែងតែ
ទទួលស្គាល់។ ការត្រួតពិនិត្យ `different caller denied` បរាជ័យ ប្រសិនបើឃ្លាំងមិនអើពើនឹង
អ្នកហៅ ឬត្រឡប់ `false` ជំនួសឱ្យការបោះកំហុស។

## ដែនកំណត់

- **ឃ្លាំងក្នុងអង្គចងចាំ.** Tasks មិននៅសល់ក្រោយពេលចាប់ផ្តើមឡើងវិញទេ។
  [ដំណោះស្រាយ Python](../python/README.md) បង្ហាញឃ្លាំង SQLite ដែលរក្សាទុកទិន្នន័យបានយូរ និង
  បន្តកិច្ចការពីដំណើរការថ្មីមួយ។
- **អត្តសញ្ញាណអ្នកហៅជាខ្សែអក្សរថេរ.** stdio មានអ្នកប្រើក្នុងតំបន់តែម្នាក់ ដូច្នេះ
  ម៉ាស៊ីនបម្រើប្រើ `local:stdio`។ លើ HTTP សូមកំណត់អ្នកហៅតាមរយៈអត្តសញ្ញាណដែលបានផ្ទៀងផ្ទាត់។ ការភ្ជាប់ HTTP នោះគឺ
  ។ **មិនទាន់បានផ្ទៀងផ្ទាត់**: គំរូនេះ
  មិនអនុវត្ត ឬសាកល្បងវាទេ។
- **ធ្វើបច្ចុប្បន្នភាពកញ្ចប់ទាំងពីរក្នុងពេលតែមួយ.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ពឹងផ្អែកយ៉ាងជាក់លាក់ទៅលើ `ModelContextProtocol` 2.4.1 (`[2.4.1]`)ដូច្នេះកំណត់ជាក់លាក់
  កញ្ចប់ទាំងពីរឱ្យប្រើកំណែដូចគ្នា។ សូមអាន
  [កំណត់ចំណាំចេញផ្សាយ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  មុនពេលធ្វើបច្ចុប្បន្នភាព។
- **ធ្វើបច្ចុប្បន្នភាពអតិថិជនជាមុន.** ចាប់ពី 2.4.1 តទៅ លទ្ធផល Tasks តែងតែរួមបញ្ចូល
  `ttlMs`ហើយអាយុកាលគ្មានកំណត់ត្រូវបានផ្ញើជា `"ttlMs": null`។ អតិថិជន Tasks
  លើ 2.4.0 មិនអាចអានវាបានទេ។ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ម៉ាស៊ីនបម្រើនេះកំណត់ `DefaultTimeToLive` ឱ្យមានរយៈពេល 15 នាទី ដូច្នេះវាផ្ញើជាលេខ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->