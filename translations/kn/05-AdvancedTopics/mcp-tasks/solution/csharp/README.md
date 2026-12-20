# C#ನಲ್ಲಿನ ಕಾರ್ಯಗಳು# (.NET)

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ರೂಪಾಂತರವು ಅಧಿಕೃತ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; extension ಅನ್ನು ಕೈಯಾರೆ ಬರೆಯುವುದಿಲ್ಲ. ಮೊದಲು
[ಪಾಠದ ಅವಲೋಕನವನ್ನು](../../README.md) ಓದಿ. ಈ [Python ಪರಿಹಾರ](../python/README.md)
ಸಂಪೂರ್ಣ ಪ್ರಯೋಗಾಲಯವಾಗಿದೆ. ಇದು ಚಿಕ್ಕ ಉದಾಹರಣೆ. ಇದು opt-in, ಕಾರ್ಯದ
ಹ್ಯಾಂಡಲ್, polling, cancellation ಮತ್ತು ಪ್ರತಿ ಕಾರ್ಯವನ್ನು ಅದನ್ನು
ರಚಿಸಿದ ಕರೆಗಾರರಿಗೆ ಹೇಗೆ ಬಂಧಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಟೂಲ್ ಅಥವಾ ಪ್ಯಾಕೇಜ್ | ಆವೃತ್ತಿ |
| --- | --- |
| .NET SDK | 10.0.404 (ಗುರಿ `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ಒಂದು extension ಆಗಿದ್ದು, ತನ್ನದೇ ಆದ ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಲಭ್ಯವಿದೆ. ಮೂಲ
`ModelContextProtocol` ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಇದು ಸೇರಿಲ್ಲ.

## ಫೈಲ್‌ಗಳು

| ಫೈಲ್ | ಅದರ ಕಾರ್ಯ |
| --- | --- |
| `TasksReport.csproj` | ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ಅದರ ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿ-ನಿರ್ಬಂಧಗಳು. |
| `ReportTools.cs` | ನಿಧಾನವಾದ `generate_report` ಟೂಲ್. ಇದಕ್ಕೆ tasks ಬಗ್ಗೆ ತಿಳಿದಿಲ್ಲ. |
| `OwnedTaskStore.cs` | ಒಂದು `IMcpTaskStore` ಪ್ರತಿ ಕಾರ್ಯವನ್ನು ಅದನ್ನು ರಚಿಸಿದ ಕರೆಗಾರರಿಗೆ ಬಂಧಿಸುವ wrapper. |
| `Program.cs` | stdio ಸರ್ವರ್. `AddReportServer` ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸಿ, ಕರೆ ಮಾಡುತ್ತದೆ `WithTasks(store)`. |
| `SelfTest.cs` | ನಿಜವಾದ SDK ವಿರುದ್ಧದ ಐದು ಸ್ವೀಕಾರಾರ್ಹತಾ ಪರಿಶೀಲನೆಗಳು; ಇವುಗಳನ್ನು ಚಲಾಯಿಸುವುದು `--self-test`. |

## ಸ್ವಯಂ-ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ

ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
dotnet run -- --self-test
```

ನಿರ್ಗಮನ ಕೋಡ್ `0` ಪ್ರತಿ ಪರಿಶೀಲನೆಯೂ ಯಶಸ್ವಿಯಾದಾಗ ಮಾತ್ರ. ಈ ಔಟ್‌ಪುಟ್ ನಿರೀಕ್ಷಿಸಿ. ಕಾರ್ಯ IDಗಳು
ಪ್ರತಿ ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ಬದಲಾಗುತ್ತವೆ.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ಮೊದಲ ನಾಲ್ಕು ಪರಿಶೀಲನೆಗಳು Alice ಮತ್ತು Bob ಎಂಬ ಇಬ್ಬರು ಕರೆಗಾರರನ್ನು ಇನ್-ಮೆಮೊರಿ
ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಸಂಪರ್ಕಿಸುತ್ತವೆ. ಪ್ರತಿಯೊಬ್ಬ ಕರೆಗಾರನಿಗೂ ತನ್ನದೇ ಆದ ಸರ್ವರ್
ಇನ್‌ಸ್ಟನ್ಸ್ ಸಿಗುತ್ತದೆ; ಆದರೆ ಇಬ್ಬರೂ ಒಂದೇ ಕಾರ್ಯ ಸಂಗ್ರಹವನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ. ಇದು ಒಂದೇ ನಿಯೋಜನೆಯ ಇಬ್ಬರು
ಸೈನ್-ಇನ್ ಮಾಡಿದ ಬಳಕೆದಾರರಂತಿದೆ. ಕೊನೆಯ ಪರಿಶೀಲನೆಯು ಈ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ಮಕ್ಕಳ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ stdio ಸರ್ವರ್ ಆಗಿ ಚಲಾಯಿಸುತ್ತದೆ.

ಪ್ರತಿ ಕ್ಲೈಂಟ್ ತನ್ನ ಆವೃತ್ತಿಯನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸುತ್ತದೆ `McpClientOptions.ProtocolVersion` ಗೆ `2026-07-28`, ಆದ್ದರಿಂದ ಒಂದು
ಹಳೆಯ ಪರಿಷ್ಕರಣೆಯನ್ನು ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಸರ್ವರ್‌ನಲ್ಲಿ ಚಲಾವಣೆ ವಿಫಲವಾಗುತ್ತದೆ. ಅದು
ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ.

## ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಿ

ಇಲ್ಲದೆ `--self-test`, ಈ ಪ್ರೋಗ್ರಾಂ stdio MCP ಸರ್ವರ್ ಆಗಿರುತ್ತದೆ. MCP ಹೋಸ್ಟ್ ಒಂದನ್ನು
ಇದಕ್ಕೆ ಸಂಪರ್ಕಿಸಿ:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

ಲಾಗ್‌ಗಳು stderr ಗೆ ಹೋಗುತ್ತವೆ, ಏಕೆಂದರೆ stdout ನಲ್ಲಿ JSON-RPC ಸಂದೇಶಗಳಿರುತ್ತವೆ.

## ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

ಸರ್ವರ್ opt-in ಅನ್ನು ಒಮ್ಮೆ ಮಾತ್ರ ಮಾಡುತ್ತದೆ:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` extension ಅನ್ನು `io.modelcontextprotocol/tasks` ಪ್ರಕಟಿಸುತ್ತದೆ ಮತ್ತು
ಸೇವೆ ಒದಗಿಸುತ್ತದೆ `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`. ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಪ್ರತಿಯೊಂದು ಟೂಲ್
ಕಾರ್ಯವಾಗಿ ಚಲಾಯಿಸಬಹುದು. ವಿನಂತಿಯು opt-in ಮಾಡಿದಾಗ ಮಾತ್ರ ಕರೆ ಕಾರ್ಯವಾಗುತ್ತದೆ:

- `CallToolAsync` opt-in ಮಾಡುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಫಲಿತಾಂಶವು
  `resultType: "complete"`.
- `CallToolAsTaskAsync` ವಿನಂತಿಗೆ extension ಅನ್ನು ಸೇರಿಸುತ್ತದೆ. ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು
  ಒಂದು `CreateTaskResult` ಜೊತೆಗೆ `resultType: "task"`, ಕಾರ್ಯ ID ಮತ್ತು polling
  ಮಧ್ಯಂತರ; ನಂತರ ಟೂಲ್ ಅನ್ನು ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಲಾಯಿಸುತ್ತದೆ.
- `GetTaskAsync(taskId)` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `working` ಕಾರ್ಯವು ತಲುಪುವವರೆಗೆ
  `completed`, `failed`, ಅಥವಾ `cancelled`. ಕರೆಗಳ ನಡುವೆ `PollIntervalMs` ವಿರಾಮ ನೀಡಿ.
- `CancelTaskAsync(taskId)` ಕಾರ್ಯವನ್ನು ನಿಲ್ಲಿಸಬೇಕೆಂಬ ನಿಮ್ಮ ಬಯಕೆಯನ್ನು ಮಾತ್ರ ತಿಳಿಸುತ್ತದೆ. ಅಂತಿಮ ಸ್ಥಿತಿಯನ್ನು ನೋಡಲು
  polling ಮುಂದುವರಿಸಿ. ಈಗಾಗಲೇ ಮುಗಿದ ಕಾರ್ಯವು ತನ್ನ
  ಸ್ಥಿತಿಯನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ.

## ಕಾರ್ಯಗಳನ್ನು ಕರೆಗಾರರಿಗೆ ಬಂಧಿಸಿ

`InMemoryMcpTaskStore` ಕಾರ್ಯವನ್ನು ಯಾರು ರಚಿಸಿದ್ದಾರೆ ಎಂಬುದನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡುವುದಿಲ್ಲ. ಸ್ವತಃ ಇದೊಂದೇ ಇದ್ದರೆ, ಕಾರ್ಯ ID ತಿಳಿದುಕೊಳ್ಳುವ ಯಾವುದೇ
ಕ್ಲೈಂಟ್ ಆ ಕಾರ್ಯವನ್ನು ಓದಬಹುದು ಅಥವಾ ರದ್ದುಗೊಳಿಸಬಹುದು. `OwnedTaskStore`
ಪ್ರತಿ ಕರೆಗಾರನಿಗಾಗಿ ಹಂಚಿಕೊಂಡ ಸಂಗ್ರಹವನ್ನು ಒಮ್ಮೆ wrapper ಮಾಡುತ್ತದೆ:

- `CreateTaskAsync` ಕರೆಗಾರನನ್ನು ಮಾಲೀಕರೆಂದು ದಾಖಲಿಸುತ್ತದೆ.
- `GetTaskAsync` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `null` ಮತ್ತೊಬ್ಬ ಕರೆಗಾರನ ಕಾರ್ಯಕ್ಕಾಗಿ. ನಂತರ SDK
  ಉತ್ತರಿಸುತ್ತದೆ `-32602 Unknown task`, ಇಲ್ಲದ ID ಗಾಗಿ ನೀಡುವ ಅದೇ ದೋಷ; ಹೀಗಾಗಿ
  ಇತರ ಕರೆಗಾರರ ಕಾರ್ಯ IDಗಳನ್ನು ಯಾರಿಗೂ ಪತ್ತೆಹಚ್ಚಲು ಸಾಧ್ಯವಿಲ್ಲ.
- `SetCancelledAsync` ಮತ್ತು `ResolveInputRequestsAsync` ಅದೇ ದೋಷವನ್ನು ಎಸೆಯುತ್ತವೆ
  ಮತ್ತೊಬ್ಬ ಕರೆಗಾರನ ಕಾರ್ಯಕ್ಕಾಗಿ.

ರದ್ದುಗೊಳಿಸುವ ನಿರಾಕರಣೆಯು **ದೋಷವನ್ನು ಎಸೆಯಬೇಕು**. SDK 2.4.1 ನಲ್ಲಿ, `tasks/cancel` ಹ್ಯಾಂಡ್ಲರ್
ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ `bool` ಅದು `SetCancelledAsync` ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ನಂತರ ಅದು
ಅದೇ ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್‌ನಲ್ಲಿ ಆ ಕೆಲಸ ನಡೆಯುತ್ತಿದ್ದರೆ ಅದನ್ನು ರದ್ದುಗೊಳಿಸುತ್ತದೆ; ಮತ್ತು ಯಾವಾಗಲೂ
ಸ್ವೀಕೃತಿಯನ್ನು ನೀಡುತ್ತದೆ. ಸಂಗ್ರಹವು `different caller denied` ಕರೆಗಾರರನ್ನು ನಿರ್ಲಕ್ಷಿಸಿದರೆ ಅಥವಾ
ಎಸೆಯುವ ಬದಲು ಹಿಂತಿರುಗಿಸಿದರೆ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗುತ್ತದೆ. `false` ಎಸೆಯುವ ಬದಲು ಹಿಂತಿರುಗಿಸಿದರೆ.

## ಮಿತಿಗಳು

- **ಇನ್-ಮೆಮೊರಿ ಸಂಗ್ರಹ.** ಮರುಪ್ರಾರಂಭಿಸಿದರೂ Tasks ಉಳಿಯುವುದಿಲ್ಲ. ದಿ
  [Python ಪರಿಹಾರ](../python/README.md) ಹೊಸ ಪ್ರಕ್ರಿಯೆಯಿಂದ ಕಾರ್ಯವನ್ನು
  ಮತ್ತೆ ಮುಂದುವರಿಸುವ ಶಾಶ್ವತ SQLite ಸಂಗ್ರಹವನ್ನು ತೋರಿಸುತ್ತದೆ.
- **ಕರೆಗಾರನ ಗುರುತು ಒಂದು ಸ್ಥಿರ ಸ್ಟ್ರಿಂಗ್.** stdio ಗೆ ಒಬ್ಬ ಸ್ಥಳೀಯ ಬಳಕೆದಾರರೇ ಇರುವುದರಿಂದ,
  ಸರ್ವರ್ ಬಳಸುತ್ತದೆ `local:stdio`. HTTP ಮೂಲಕ, ದೃಢೀಕರಿಸಿದ
  ಪ್ರಿನ್ಸಿಪಲ್‌ನಿಂದ ಕರೆಗಾರನನ್ನು ಪಡೆಯಿರಿ. ಆ HTTP ಬಂಧಿಸುವಿಕೆ **ಪರಿಶೀಲಿಸದದ್ದು**: ಈ ಮಾದರಿಯು
  ಅದನ್ನು ಜಾರಿಗೊಳಿಸುವುದೂ ಇಲ್ಲ, ಪರೀಕ್ಷಿಸುವುದೂ ಇಲ್ಲ.
- **ಎರಡೂ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ನವೀಕರಿಸಿ.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ನಿಖರವಾಗಿ ಇದನ್ನೇ ಅವಲಂಬಿಸಿದೆ `ModelContextProtocol` 2.4.1 (`[2.4.1]`), ಆದ್ದರಿಂದ ಆವೃತ್ತಿಯನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಿ
  ಎರಡನ್ನೂ ಒಂದೇ ಆವೃತ್ತಿಗೆ. ನವೀಕರಿಸುವ ಮೊದಲು
  [ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳನ್ನು](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ಓದಿ.
- **ಮೊದಲು ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ.** 2.4.1 ರಿಂದ, Tasks ಫಲಿತಾಂಶಗಳಲ್ಲಿ ಯಾವಾಗಲೂ
  `ttlMs`ಸೇರಿರುತ್ತದೆ; ಮತ್ತು ಅನಿಯಮಿತ ಜೀವಿತಾವಧಿಯನ್ನು `"ttlMs": null`ಎಂದು ಕಳುಹಿಸಲಾಗುತ್ತದೆ. Tasks ಕ್ಲೈಂಟ್‌ಗಳು
  2.4.0 ರಲ್ಲಿ ಇದನ್ನು ಓದಲು ಸಾಧ್ಯವಿಲ್ಲ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ಈ ಸರ್ವರ್ ಹೊಂದಿಸುವುದು `DefaultTimeToLive` 15 ನಿಮಿಷಗಳಿಗೆ; ಆದ್ದರಿಂದ ಇದು ಒಂದು ಸಂಖ್ಯೆಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->