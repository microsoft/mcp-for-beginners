# Cಯಲ್ಲಿನ Tasks# (.NET)

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ರೂಪಾಂತರವು ಅಧಿಕೃತ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ವಿಸ್ತರಣೆಯನ್ನು ಕೈಯಾರೆ ಬರೆಯುವ ಬದಲು ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ಮೊದಲು
[ಪಾಠದ ಅವಲೋಕನವನ್ನು](../../README.md) ಓದಿ. [Python ಪರಿಹಾರವು](../python/README.md)
ಸಂಪೂರ್ಣ ಪ್ರಯೋಗಾಲಯವಾಗಿದೆ. ಇದು ಅದರ ಚಿಕ್ಕ ಉದಾಹರಣೆ. ಇದರಲ್ಲಿ opt-in, task
handle, polling, cancellation ಮತ್ತು ಪ್ರತಿಯೊಂದು task ಅನ್ನು ಅದನ್ನು
ರಚಿಸಿದ caller ಗೆ ಹೇಗೆ bind ಮಾಡುವುದು ಎಂಬುದನ್ನು ತೋರಿಸಲಾಗಿದೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಉಪಕರಣ ಅಥವಾ ಪ್ಯಾಕೇಜ್ | ಆವೃತ್ತಿ |
| --- | --- |
| .NET SDK | 10.0.404 (ಗುರಿ `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ಒಂದು ವಿಸ್ತರಣೆಯಾಗಿರುವುದರಿಂದ, ಅದನ್ನು ತನ್ನದೇ ಆದ ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ವಿತರಿಸಲಾಗುತ್ತದೆ. ಮುಖ್ಯ
`ModelContextProtocol` ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಇದು ಸೇರಿಲ್ಲ.

## ಫೈಲ್‌ಗಳು

| ಫೈಲ್ | ಅದರ ಕಾರ್ಯ |
| --- | --- |
| `TasksReport.csproj` | ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ಅದರ ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿ ನಿಗದಿಗಳು. |
| `ReportTools.cs` | ನಿಧಾನವಾದ `generate_report` ಉಪಕರಣ. ಇದಕ್ಕೆ Tasks ಬಗ್ಗೆ ತಿಳಿದಿಲ್ಲ. |
| `OwnedTaskStore.cs` | ಒಂದು `IMcpTaskStore` ಪ್ರತಿ task ಅನ್ನು ಅದನ್ನು ರಚಿಸಿದ caller ಗೆ bind ಮಾಡುವ wrapper. |
| `Program.cs` | stdio ಸರ್ವರ್. `AddReportServer` ಉಪಕರಣವನ್ನು ನೋಂದಾಯಿಸಿ ಕರೆ ಮಾಡುತ್ತದೆ `WithTasks(store)`. |
| `SelfTest.cs` | ನಿಜವಾದ SDK ವಿರುದ್ಧದ ಐದು ಸ್ವೀಕೃತಿ ಪರಿಶೀಲನೆಗಳು; ಇವುಗಳನ್ನು ಹೀಗೆ ಚಲಾಯಿಸಿ `--self-test`. |

## ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ

ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
dotnet run -- --self-test
```

ನಿರ್ಗಮನ ಕೋಡ್ `0` ಎಲ್ಲಾ ಪರಿಶೀಲನೆಗಳು ಯಶಸ್ವಿಯಾದಾಗ ಮಾತ್ರ. ಈ ಔಟ್‌ಪುಟ್ ನಿರೀಕ್ಷಿಸಿ. Task IDಗಳು
ಪ್ರತಿ ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ಬದಲಾಗುತ್ತವೆ.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ಮೊದಲ ನಾಲ್ಕು ಪರಿಶೀಲನೆಗಳು Alice ಮತ್ತು Bob ಎಂಬ ಇಬ್ಬರು caller ಗಳನ್ನು ಇನ್-ಮೆಮೊರಿ
ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಸಂಪರ್ಕಿಸುತ್ತವೆ. ಪ್ರತಿಯೊಬ್ಬ caller ಗೆ ತನ್ನದೇ ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್ ಸಿಗುತ್ತದೆ; ಆದರೆ ಇಬ್ಬರೂ ಒಂದೇ task
ಸ್ಟೋರ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ—ಒಂದೇ ನಿಯೋಜನೆಯ ಇಬ್ಬರು ಸೈನ್-ಇನ್ ಮಾಡಿದ ಬಳಕೆದಾರರಂತೆ. ಕೊನೆಯ ಪರಿಶೀಲನೆಯು ಈ
ಪ್ರೋಗ್ರಾಂ ಅನ್ನು child process ನಲ್ಲಿ stdio ಸರ್ವರ್ ಆಗಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

ಪ್ರತಿ client ಆವೃತ್ತಿಯನ್ನು `McpClientOptions.ProtocolVersion` ಗೆ ನಿಗದಿಪಡಿಸುತ್ತದೆ `2026-07-28`, ಆದ್ದರಿಂದ ಹಳೆಯ ಪರಿಷ್ಕರಣೆಯನ್ನಷ್ಟೇ ಮಾತನಾಡುವ
ಸರ್ವರ್ ಇದ್ದರೆ ಚಾಲನೆ ವಿಫಲವಾಗುತ್ತದೆ. ಅದು ಹಳೆಯ ಆವೃತ್ತಿಗೆ
ಹಿಂತಿರುಗುವುದಿಲ್ಲ.

## ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಿ

ಇಲ್ಲದೆ `--self-test`, ಪ್ರೋಗ್ರಾಂ stdio MCP ಸರ್ವರ್ ಆಗಿರುತ್ತದೆ. MCP host ಅನ್ನು
ಇದಕ್ಕೆ ಸಂಪರ್ಕಿಸಿ:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

ಲಾಗ್‌ಗಳು stderr ಗೆ ಹೋಗುತ್ತವೆ, ಏಕೆಂದರೆ stdout ನಲ್ಲಿ JSON-RPC ಸಂದೇಶಗಳು ಸಾಗುತ್ತವೆ.

## ಇದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

ಸರ್ವರ್ ಒಂದೇ ಬಾರಿ opt-in ಮಾಡುತ್ತದೆ:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ವಿಸ್ತರಣೆಯನ್ನು `io.modelcontextprotocol/tasks` ಪ್ರಕಟಿಸುತ್ತದೆ ಮತ್ತು
ಒದಗಿಸುತ್ತದೆ `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`. ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಪ್ರತಿಯೊಂದು ಉಪಕರಣವೂ
task ಆಗಿ ಚಲಿಸಬಹುದು. ವಿನಂತಿಯು opt-in ಮಾಡಿದಾಗ ಮಾತ್ರ ಕರೆ task ಆಗುತ್ತದೆ:

- `CallToolAsync` opt-in ಮಾಡುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಫಲಿತಾಂಶವು
  `resultType: "complete"`.
- `CallToolAsTaskAsync` ವಿನಂತಿಗೆ ವಿಸ್ತರಣೆಯನ್ನು ಸೇರಿಸುತ್ತದೆ. ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು
  ಒಂದು `CreateTaskResult` ಜೊತೆಗೆ `resultType: "task"`, task ID ಮತ್ತು polling
  ಮಧ್ಯಂತರ; ನಂತರ ಉಪಕರಣವನ್ನು ಹಿನ್ನಲೆಯಲ್ಲಿ ಚಲಾಯಿಸುತ್ತದೆ.
- `GetTaskAsync(taskId)` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `working` task ತಲುಪುವವರೆಗೆ
  `completed`, `failed`, ಅಥವಾ `cancelled`. ಕರೆಗಳ ನಡುವೆ `PollIntervalMs` ಕಾಯಿರಿ.
- `CancelTaskAsync(taskId)` ನೀವು task ಅನ್ನು ನಿಲ್ಲಿಸಬೇಕೆಂದು ಮಾತ್ರ ಸೂಚಿಸುತ್ತದೆ. ಅಂತಿಮ ಸ್ಥಿತಿಯನ್ನು ನೋಡಲು
  polling ಮುಂದುವರಿಸಿ. ಈಗಾಗಲೇ ಮುಗಿದ task ತನ್ನ
  ಸ್ಥಿತಿಯನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ.

## Tasks ಅನ್ನು caller ಗೆ bind ಮಾಡಿ

`InMemoryMcpTaskStore` task ಅನ್ನು ಯಾರು ರಚಿಸಿದ್ದಾರೆ ಎಂಬುದನ್ನು ದಾಖಲಿಸುವುದಿಲ್ಲ. ಸ್ವತಃ, task ID ತಿಳಿದಿರುವ ಯಾವುದೇ
client ಆ task ಅನ್ನು ಓದಬಹುದು ಅಥವಾ ರದ್ದುಗೊಳಿಸಬಹುದು. `OwnedTaskStore`
ಪ್ರತಿ caller ಗಾಗಿ ಹಂಚಿಕೆಯ store ಅನ್ನು ಒಮ್ಮೆ wrapper ನಲ್ಲಿ ಸುತ್ತುತ್ತದೆ:

- `CreateTaskAsync` caller ಅನ್ನು ಮಾಲೀಕರಾಗಿ ದಾಖಲಿಸುತ್ತದೆ.
- `GetTaskAsync` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `null` ಬೇರೆ caller ನ task ಗಾಗಿ. ನಂತರ SDK
  ಉತ್ತರಿಸುತ್ತದೆ `-32602 Unknown task`, ಕಾಣದ ID ಗಾಗಿ ನೀಡುವ ಅದೇ ದೋಷ; ಹೀಗಾಗಿ
  ಇತರ caller ಗಳ task IDಗಳನ್ನು ಯಾರೂ ಪತ್ತೆಹಚ್ಚಲು ಸಾಧ್ಯವಿಲ್ಲ.
- `SetCancelledAsync` ಮತ್ತು `ResolveInputRequestsAsync` ಅದೇ ದೋಷವನ್ನು ಎಸೆಯುತ್ತವೆ
  ಬೇರೆ caller ನ task ಗಾಗಿ.

ರದ್ದುಗೊಳಿಸುವಿಕೆಯ ನಿರಾಕರಣೆಯು **ದೋಷವನ್ನು ಎಸೆಯಬೇಕು**. SDK 2.4.1 ನಲ್ಲಿ, `tasks/cancel` handler
ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ `bool` ಹಿಂತಿರುಗಿಸುವ `SetCancelledAsync` ಅದನ್ನು. ನಂತರ ಆ ಕೆಲಸವು ಅದೇ ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತಿದ್ದರೆ ಅದನ್ನು ರದ್ದುಗೊಳಿಸುತ್ತದೆ; ಹಾಗೆಯೇ ಯಾವಾಗಲೂ
ಚಾಲನೆಯಲ್ಲಿರುವ ಕೆಲಸವನ್ನು ರದ್ದುಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಯಾವಾಗಲೂ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುತ್ತದೆ.
ಸ್ವೀಕೃತಿ ನೀಡುತ್ತದೆ. store `different caller denied` caller ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸಿದರೆ ಅಥವಾ
ಎಸೆಯುವ ಬದಲು `false` ಹಿಂತಿರುಗಿಸಿದರೆ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗುತ್ತದೆ.

## ಮಿತಿಗಳು

- **ಇನ್-ಮೆಮೊರಿ store.** ಮರುಪ್ರಾರಂಭಿಸಿದಾಗ Tasks ಉಳಿಯುವುದಿಲ್ಲ.
  [Python ಪರಿಹಾರವು](../python/README.md) ಹೊಸ ಪ್ರಕ್ರಿಯೆಯಿಂದ task ಅನ್ನು
  ಮುಂದುವರಿಸುವ ಶಾಶ್ವತ SQLite store ಅನ್ನು ತೋರಿಸುತ್ತದೆ.
- **caller ಗುರುತು ಒಂದು ಸ್ಥಿರ string ಆಗಿದೆ.** stdio ಗೆ ಒಬ್ಬ ಸ್ಥಳೀಯ ಬಳಕೆದಾರರಿರುವುದರಿಂದ,
  ಸರ್ವರ್ ಬಳಸುವುದು `local:stdio`. HTTP ಯಲ್ಲಿ, caller ಅನ್ನು
  ದೃಢೀಕರಿಸಿದ principal ನಿಂದ ಪಡೆಯಿರಿ. ಆ HTTP binding ಅನ್ನು **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**: ಈ ಮಾದರಿ
  ಅದನ್ನು ಜಾರಿಗೊಳಿಸುವುದೂ ಇಲ್ಲ, ಪರೀಕ್ಷಿಸುವುದೂ ಇಲ್ಲ.
- **ಎರಡೂ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ನವೀಕರಿಸಿ.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ನಿಖರವಾಗಿ ಇದನ್ನೇ ಅವಲಂಬಿಸಿದೆ `ModelContextProtocol` 2.4.1 (`[2.4.1]`), ಆದ್ದರಿಂದ ನಿಗದಿಪಡಿಸಿ
  ಎರಡನ್ನೂ ಒಂದೇ ಆವೃತ್ತಿಗೆ. ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವ ಮೊದಲು
  [ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳನ್ನು](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ಓದಿ.
- **ಮೊದಲು clients ಅನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ.** 2.4.1 ರಿಂದ, Tasks ಫಲಿತಾಂಶಗಳಲ್ಲಿ ಯಾವಾಗಲೂ
  `ttlMs`ಸೇರಿರುತ್ತದೆ; ಮತ್ತು ಅನಿಯಮಿತ ಜೀವಿತಾವಧಿಯನ್ನು `"ttlMs": null`ಎಂದು ಕಳುಹಿಸಲಾಗುತ್ತದೆ. Tasks clients
  2.4.0 ರಲ್ಲಿ ಇದನ್ನು ಓದಲು ಸಾಧ್ಯವಿಲ್ಲ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ಈ ಸರ್ವರ್ ಇದನ್ನು ಹೊಂದಿಸುತ್ತದೆ `DefaultTimeToLive` 15 ನಿಮಿಷಗಳಿಗೆ, ಆದ್ದರಿಂದ ಸಂಖ್ಯೆಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->