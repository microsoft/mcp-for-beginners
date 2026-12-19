# C# កាតធ្វើចំណាកស្រុក

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើកាតនេះដើម្បីផ្លាស់ប្តូរ# ដៃគូ MCP ពីកំណែ 2025-11-25 ទៅ
2026-07-28 ដោយប្រើ C# SDK 2.4.1 ផ្លូវការ។ វាគ្របដណ្តប់លើការអាប់ដេតបំណះពី 2.4.0 ទៅ 2.4.1
HTTP គ្មានស្ថានភាព អតិថិជនដែលស្វែងរកមុន API ដែលលែងប្រើ និងកន្លែងដែល
ផ្នែកបន្ថែម Tasks ស្ថិតនៅ។

## ជ្រើសរើសបណ្ណាល័យ

- **SDK ផ្លូវការ.** ប្រើ C# SDK 2.4.1 លើ .NET SDK 10.0.404 (runtime 10.0.15),
  ដោយកំណត់គោលដៅទៅ `net10.0`។ C# ស្ថិតក្នុង Tier 1 នៅលើបញ្ជី
  [SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1៖ ការបង្ហោះ ការចាក់បញ្ចូលភាពអាស្រ័យ និង stdio។
  - `ModelContextProtocol.AspNetCore` 2.4.1៖ ម៉ាស៊ីនមេ Streamable HTTP
    (`WithHttpTransport` និង `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ត្រូវបានរួមបញ្ចូលតាមរយៈកញ្ចប់ទាំងពីរ។
- **កញ្ចប់តែមួយ គាំទ្រកំណែទាំងពីរ.** ខុសពី Java មិនមានកញ្ចប់ «ទំនើប» ដាច់ដោយឡែកទេ។
  អ្នកជ្រើសរើសកំណែដោយប្រើ `ProtocolVersion` នៅលើម៉ាស៊ីនមេ និង
  ជម្រើសម៉ាស៊ីនភ្ញៀវ។

## ពី 2.4.0 ទៅ 2.4.1

[កំណែ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
ត្រូវបានចេញផ្សាយនៅថ្ងៃទី 2026-12-04។ វាជាបំណះសម្រាប់ការសៀរៀល មិនមែនជាការផ្លាស់ប្តូរពិធីការទេ។ ទិដ្ឋភាព
[ប្រៀបធៀប](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
មិនប៉ះពាល់ដល់កូដស្វែងរក ឬចរចារបស់ម៉ាស៊ីនភ្ញៀវទេ។ ការផ្លាស់ប្តូរទាំងបីមាន៖

- **មាតិកាដែលមានចំណារពន្យល់
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  នៅក្នុង 2.4.0 មាតិកាដែលមាន `annotations` និងតំណធនធានដែលមាន `icons`
  បានបរាជ័យក្នុងការសៀរៀល។ ម៉ាស៊ីនភ្ញៀវទទួលបាន `-32603` «កំហុសមួយបានកើតឡើង។» នៅក្នុង 2.4.1
  បញ្ហានេះត្រូវបានកែតម្រូវ។
- **លក្ខណសម្បត្តិ Null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ឥឡូវនេះ ជម្រើសកម្មវិធីសៀរៀលលំនាំដើមសរសេរ `null` លក្ខណសម្បត្តិដែលកំណត់ដោយអ្នកប្រើ
  ក្នុង `structuredContent` និងក្នុងអាគុយម៉ង់ឧបករណ៍ដែលម៉ាស៊ីនភ្ញៀវផ្ញើ។ ប្រភេទ
  ពិធីការនៅតែលុបសមាជិក null ចេញ។ ឥឡូវនេះ ម៉ាស៊ីនមេ Tasks សរសេរ `ttlMs`
  (`null` មានន័យថាគ្មានដែនកំណត់)ជានិច្ច ហើយម៉ាស៊ីនភ្ញៀវ Tasks 2.4.0 មិនអាចអាន
  `"ttlMs": null`បានទេ។ អាប់ដេតម៉ាស៊ីនភ្ញៀវ Tasks ជាមុន ឬកំណត់ដែនកំណត់មានកំណត់ឱ្យ store។
  `DefaultTimeToLive`.
- **មេឌៀ Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  ទិន្នន័យរូបភាព និងសំឡេងសម្រាប់ Sampling លែងត្រូវបានអ៊ិនកូដជា base64 ពីរដងទៀតហើយ។

ការផ្លាស់ប្តូរទាំងនេះមិនប៉ះពាល់ដល់ការហៅដែលគំរូមេរៀនប្រើទេ។ គ្រប់គំរូ C# ទាំងអស់
ត្រូវបានបង្កើតដោយ `0 Warning(s)` និង `0 Error(s)` ហើយបានឆ្លងកាត់សំណុំតេស្តរបស់វានៅលើកំណែទាំងពីរ។ ការត្រួតពិនិត្យកិច្ចសន្យានៅក្នុង
បញ្ជាក់
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ការកែតម្រូវទាំងពីរ។ នៅលើ 2.4.0 វាបរាជ័យដោយមូលហេតុត្រឹមត្រូវ៖
នៅលើ 2.4.0 វាបរាជ័យដោយមូលហេតុត្រឹមត្រូវ៖

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## ម៉ាស៊ីនមេ៖ HTTP គ្មានស្ថានភាពជាលំនាំដើម

`HttpServerTransportOptions.SessionMode` តាមលំនាំដើមគឺ
`HttpServerSessionMode.Stateless` ចាប់ពី 2026-07-28 (SEP-2567). `Stateless` គឺជា
លក្ខណសម្បត្តិងាយស្រួលប្រើលើ `SessionMode`: `Stateless = true` ជ្រើសរើស
`HttpServerSessionMode.Stateless`។ គំរូមេរៀនកំណត់វាដោយច្បាស់ ដើម្បីឱ្យ
គោលបំណងបង្ហាញឱ្យឃើញ៖

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | សំណើ 2026-07-28 | `initialize` ម៉ាស៊ីនភ្ញៀវ |
| --- | --- | --- |
| `Stateless` (លំនាំដើម) | បម្រើតាមសំណើ។ គ្មាន `Mcp-Session-Id`; GET, DELETE និង `/sse` ត្រូវបានបិទ។ | គ្មានសម័យទេ; សំណើនីមួយៗដំណើរការដាច់ដោយឡែក។ |
| `Stateful` | ត្រូវបានបដិសេធដោយ `-32022`, ដូច្នេះម៉ាស៊ីនភ្ញៀវគាំទ្រផ្លូវពីរនឹងបន្ថយកំណែ។ | ទទួលបានសម័យមួយ។ |
| `StatefulForInitializeClients` | បម្រើតាមសំណើនៅចំណុចបញ្ចប់ដដែល។ | ទទួលបានសម័យមួយ។ ប្រើវាដើម្បីផ្ទេរម៉ាស៊ីនភ្ញៀវបន្តិចម្តងៗ។ |

របៀបគ្មានស្ថានភាពមិនអាចផ្ញើសំណើពីម៉ាស៊ីនមេទៅម៉ាស៊ីនភ្ញៀវបានទេ។ ប្រើសំណើ
ច្រើនជំហាន (`input_required`) ជំនួសវិញ; សូមមើល
[មេរៀន 18](../../18-multi-round-trip/README.md)។ ជម្រើសដែលមាន
ន័យតែនៅពេលមានសម័យ ដូចជា `IdleTimeout`, `MaxIdleSessionCount`និង
`EventStreamStore`លែងប្រើក្រោម `MCP9006`.

`McpServerOptions.ProtocolVersion` កំណត់ថាម៉ាស៊ីនមេទទួលយកអ្វី៖

- `null`៖ កំណែទាំងប្រាំ។ `initialize` ម៉ាស៊ីនភ្ញៀវទទួលបានកំណែដែលពួកគេស្នើសុំ
  ឬ `2025-11-25`។ ម៉ាស៊ីនភ្ញៀវស្វែងរកទទួលបាន `2026-07-28`.
- `"2026-07-28"`៖ ម៉ាស៊ីនមេបដិសេធ `initialize`.
- តម្លៃពីមុន៖ ម៉ាស៊ីនមេបដិសេធទិន្នន័យមេតាតាមសំណើ 2026-07-28។

## ម៉ាស៊ីនភ្ញៀវ៖ ស្វែងរកជាមុន រួចប្រើជម្រើសបម្រុង

`McpClientOptions.ProtocolVersion` គ្រប់គ្រងការចរចា៖

- **`null` (លំនាំដើម).** ម៉ាស៊ីនភ្ញៀវចូលចិត្ត 2026-07-28 ហើយសាកល្បងជាមួយ
  `server/discover`។ ប្រសិនបើការសាកល្បងមានកំហុស ឬអស់ពេល វាប្តូរទៅប្រើ
  `initialize` ការចាប់ដៃ ហើយបន្ថយទៅកំណែដែលម៉ាស៊ីនមេផ្តល់ជូន។
- **`"2026-07-28"`.** នេះជាកំណែដែលបានស្នើសុំ និងកំណែអប្បបរមា។
  ម៉ាស៊ីនភ្ញៀវមិនដែលប្តូរទៅប្រើកំណែបម្រុងទេ; វាបោះ `McpException` ជំនួសវិញ។ រាល់
  សំណើមាន `io.modelcontextprotocol/protocolVersion` ក្នុង `_meta`.
- **កំណែមុន ដូចជា `"2025-11-25"`.** ម៉ាស៊ីនភ្ញៀវរំលងការសាកល្បង
  ហើយប្រើ `initialize`.

ការសាកល្បងរង់ចាំ `DiscoverProbeTimeout`, លំនាំដើម 5 វិនាទី។ ដំណើរការកូន stdio ដែលចាប់ផ្តើមយឺត
ដូចជា `dotnet` ការផ្ទុក DLL នៅលើ build agent ដែលមមាញឹក អាចមិនទាន់ពេល
។ បន្ទាប់មក ម៉ាស៊ីនភ្ញៀវដែលកំណត់ជាក់លាក់នឹងបោះ «ម៉ាស៊ីនមេមិនគាំទ្រកំណែ
ពិធីការដែលបានស្នើសុំ '2026-07-28' ទេ» ហើយម៉ាស៊ីនភ្ញៀវដែលមិនបានកំណត់ជាក់លាក់នឹងប្តូរទៅប្រើ
`initialize`ដោយស្ងាត់ៗ។ បង្កើនពេលអស់កំណត់សម្រាប់ដៃគូដែលចាប់ផ្តើមយឺត៖

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

បញ្ហានេះបានកើតឡើងពេលផ្ទៀងផ្ទាត់ 2.4.1។ ពេលដំណើរការសំណុំតេស្តជាច្រើនក្នុងពេលតែមួយ
តេស្តម៉ាស៊ីនភ្ញៀវ stdio SDK នៅក្នុងមេរៀន 17 និង 18 បានបរាជ័យជាមួយកំហុសនោះ។ ដំណើរការ
ដោយឡែក សំណុំតេស្តទាំងពីរបានជោគជ័យពីរដង។

## API ដែលលែងប្រើនឹងបង្ហាញការព្រមានពេលចងក្រង

Roots, sampling និង logging ប្រើ `MCP9005`រោគវិនិច្ឆ័យរួមគ្នា។ សារនីមួយៗសរសេរថា
«មុខងារ *នេះ* លែងប្រើចាប់ពីកំណែលក្ខណៈបច្ចេកទេស 2026-07-28
ហើយអាចត្រូវបានដកចេញនៅកំណែអនាគត។ សូមមើល SEP-2577 សម្រាប់ព័ត៌មានបន្ថែម។»
សមាជិកដែលរងផលប៉ះពាល់៖

- Roots៖ `McpClientHandlers.RootsHandler` និង `McpServer.RequestRootsAsync`.
- Sampling៖ `McpClientHandlers.SamplingHandler`, ទាំងពីរ `McpServer.SampleAsync`
  បន្ទុកលើស `McpServer.AsSamplingChatClient`, និង
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging៖ `McpServer.AsClientLoggerProvider`.

ចាត់ទុកការព្រមាននីមួយៗជាកិច្ចការផ្ទេរប្រព័ន្ធ។ ប្តូរសំណើពីម៉ាស៊ីនមេទៅម៉ាស៊ីនភ្ញៀវទៅជា
សំណើច្រើនជំហាន ជំនួសឱ្យការបិទការព្រមាន។ ប្រសិនបើចាំបាច់ត្រូវ
រក្សាការហៅសម្រាប់ដៃគូចាស់ៗ សូមបិទការព្រមាន `MCP9005` តែនៅជុំវិញការហៅនោះប៉ុណ្ណោះ។ API ផ្សេងទៀតដែល
លែងប្រើគួរស្វែងរកមាន៖ `MCP9004` (SSE ចាស់), `MCP9006` (សម្រាប់តែសម័យ
ជម្រើស HTTP), និង `MCP9007` (`AuthorizationRedirectDelegate`; ប្រើ
`AuthorizationCallbackHandler`)។ សូមមើល
[បញ្ជីរោគវិនិច្ឆ័យ](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
គំរូ C# នៅក្នុងឃ្លាំងកូដនេះបង្កើតដោយគ្មានការព្រមាន ដូច្នេះគ្មានគំរូណាមួយ
ហៅ API ទាំងនេះទេ។

## Tasks ជាកញ្ចប់ដាច់ដោយឡែក

ផ្នែកបន្ថែម Tasks ត្រូវបានដាក់ចេញជា
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
កញ្ចប់របស់វាពឹងផ្អែកតែលើ `ModelContextProtocol [2.4.1]`ប៉ុណ្ណោះ ដូច្នេះត្រូវអាប់ដេតទាំងពីរ
ជាមួយគ្នា។ វាមិនត្រូវបានសម្គាល់ថាជាការពិសោធន៍ទេ។

- ម៉ាស៊ីនមេ៖ `WithTasks(store)` ប្រកាស `io.modelcontextprotocol/tasks` និង
  ផ្តល់សេវា `tasks/get`, `tasks/update`, និង `tasks/cancel`.
- ម៉ាស៊ីនភ្ញៀវ៖ `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, និង
  `CallToolWithPollingAsync`.

ចំណុចខ្វះខាតពីរដែលអ្នកត្រូវដោះស្រាយដោយខ្លួនឯង៖

- `InMemoryMcpTaskStore` មិនភ្ជាប់ task ទៅនឹងអ្នកហៅទេ។
- កម្មវិធីដោះស្រាយ `tasks/cancel` ទទួលស្គាល់សំណើ ទោះបី store
  បដិសេធក៏ដោយ។ ដើម្បីបដិសេធការលុបចោល store ត្រូវបោះកំហុស។

គំរូ [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
បង្ហាញការបើកប្រើដោយជ្រើសរើស ការស្ទង់មើល ការលុបចោល និង store ដែលភ្ជាប់ task នីមួយៗទៅនឹងអ្នកហៅ។

## ដំណើរការវា

ប្រើ .NET SDK 10.0.404 និង Python 3.13.17។ តេស្ត Python ប្រើតែ
បណ្ណាល័យស្តង់ដារប៉ុណ្ណោះ។ ប្លុកនីមួយៗចាប់ផ្តើមពីថត root របស់ឃ្លាំងកូដ។

ស្នូលគ្មានស្ថានភាព
([មេរៀន 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

ច្រើនជំហាន
([មេរៀន 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

តេស្ត smoke របស់ Module 03 និងការត្រួតពិនិត្យកិច្ចសន្យា SDK៖ បង្កើតគម្រោងទាំងប្រាំពីរដែលរាយក្នុង
ឯកសារណែនាំតេស្ត .NET [.NET test guide](../../tests/dotnet/README.md)រួចដំណើរការ៖

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks៖

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

រំពឹងថានឹងទទួលបានលទ្ធផលទាំងនេះនៅលើ 2.4.1៖

- **បង្កើតបាន:** `0 Warning(s)` និង `0 Error(s)` សម្រាប់គម្រោងនីមួយៗ។
- **តេស្តពិធីការមេរៀន 17:** `Ran 5 tests` និង `OK`.
- **តេស្ត transcript មេរៀន 17:** `Ran 1 test` និង `OK`។ តេស្តនេះចាក់ឡើងវិញនូវ
  ជំហានទាំងប្រាំបួននៃ transcript wire ដែលបានចែករំលែក ចាប់ពី
  `first-request-without-discovery` ដល់ `missing-envelope`.
- **តេស្តពិធីការមេរៀន 18:** `Ran 5 tests` និង `OK`.
- **តេស្ត smoke:** បន្ទាត់ចំនួនបី `PASS contract` បន្ទាត់ (ការកំណត់កំណែពិធីការ nullable
  លទ្ធផលមានរចនាសម្ព័ន្ធ និងមាតិកាដែលមានចំណារពន្យល់), បន្ទាប់មក
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ការត្រួតពិនិត្យចំនួនប្រាំ `PASS` បន្ទាប់មក
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ការត្រួតពិនិត្យទាំងនេះគ្របដណ្តប់លើការស្វែងរក ស្រោមតាមសំណើ និងកំហុសកំណែ
ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់ ចំណុចទាញដែលភ្ជាប់នឹងអ្នកហៅ សំណើច្រើនជំហាន និងផ្នែកបន្ថែម Tasks។
វាមិនគ្របដណ្តប់លើ `subscriptions/listen` ឬការអនុញ្ញាតទេ។

## ដំណើរការលំហាត់ជាមួយដៃគូចាស់

ការធ្វើតេស្តដោយខ្លួនឯងនៃការផ្ទេរប្រព័ន្ធ [C# ការធ្វើតេស្តដោយខ្លួនឯងសម្រាប់ការផ្ទេរប្រព័ន្ធ](../solution/csharp/README.md) ដំណើរការ
ដៃគូ Python ដែលបានបង្កកនៅក្នុង [`solution/python`](../solution/python/README.md) ជាមួយ SDK
2.4.1។ វាកត់ត្រា wire និងបញ្ជាក់ថាកំណែណាមួយត្រូវបានដំណើរការ។ អ្នកត្រូវការ Python
3.10 ឬថ្មីជាងនេះនៅលើម៉ាស៊ីនរបស់អ្នក `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

រំពឹងការត្រួតពិនិត្យចំនួនប្រាំពីរ `PASS` បន្ទាប់មក
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ការដំណើរការនេះបញ្ជាក់ឥរិយាបថម៉ាស៊ីនភ្ញៀវដែលបានពិពណ៌នាខាងលើ ហើយបង្ហាញព័ត៌មានលម្អិតដែល
កាតនេះមិនបានគ្របដណ្តប់នៅកន្លែងផ្សេងទេ៖

- **រាល់កំហុស JSON-RPC លើការសាកល្បងនឹងប្តូរទៅប្រើកំណែបម្រុង,** រួមទាំង `-32601`,
  `-32602`, `-32000`, និងកំហុសសិទ្ធិ `-32010`។ តាមរយៈ stdio ម៉ាស៊ីនភ្ញៀវដែលមិនបានកំណត់ជាក់លាក់
  ផ្ញើ `initialize` បន្ទាប់ពី `-32010`។ កម្មវិធី
  `ConnectAsync` របស់មន្ទីរពិសោធន៍បញ្ឈប់វា `initialize` មុនពេលវាទៅដល់ wire។
- **HTTP 401 និង 403 មិនប្តូរទៅប្រើកំណែបម្រុងទេ.** កំហុសទាំងនេះបង្ហាញចេញជា
  `HttpRequestException`, ហើយមានតែ `server/discover` ប៉ុណ្ណោះដែលត្រូវបានផ្ញើ។ ចម្លើយ
  HTTP 400 ទទេនឹងប្តូរទៅប្រើកំណែបម្រុង។
- **ពេលអស់កំណត់នៃការសាកល្បងផ្ញើ `notifications/cancelled`,** បន្ទាប់មក `initialize`.
- **ម៉ាស៊ីនភ្ញៀវដែលបានកំណត់ជាក់លាក់នៅតែសាកល្បង,** បន្ទាប់មកបោះកំហុស `McpException` មុនពេល
  `initialize`។ បន្ទាប់ពី `-32010`, សារនៅតែសរសេរថា ម៉ាស៊ីនមេ «ហាក់ដូចជា
  ទាមទារការចាប់ដៃ initialize» ដូច្នេះសូមអាន trace ដើម្បីរកមូលហេតុពិត។
- **លទ្ធផល discover ទទេ `{}` បោះកំហុស `JsonException`** ជំនួសឱ្យការប្តូរទៅប្រើ
  កំណែបម្រុង។
- **ម៉ាស៊ីនភ្ញៀវមិនផ្ទៀងផ្ទាត់ `structuredContent` ជាមួយ `outputSchema`.**
  ទេ។ សូមផ្ទៀងផ្ទាត់វាដោយខ្លួនឯង។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->