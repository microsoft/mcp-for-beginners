# C ਵਿੱਚ ਟਾਸਕ# (.NET)

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਰੂਪ ਅਧਿਕਾਰਤ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ਪੈਕੇਜ ਵਰਤਦਾ ਹੈ, ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਹੱਥੀਂ ਲਿਖਣ ਦੀ ਬਜਾਏ। ਪਹਿਲਾਂ
[ਪਾਠ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ](../../README.md) ਪੜ੍ਹੋ। [Python ਹੱਲ](../python/README.md)
ਪੂਰੀ ਲੈਬ ਹੈ। ਇਹ ਇੱਕ ਛੋਟੀ ਮਿਸਾਲ ਹੈ। ਇਹ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਕਿਵੇਂ ਚਾਲੂ ਕਰਨਾ ਹੈ, ਟਾਸਕ
ਹੈਂਡਲ, ਪੋਲਿੰਗ, ਰੱਦ ਕਰਨਾ, ਅਤੇ ਹਰ ਟਾਸਕ ਨੂੰ ਉਸ ਕਾਲਰ ਨਾਲ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ ਜਿਸ ਨੇ ਇਸਨੂੰ
ਬਣਾਇਆ ਸੀ।

## ਪੂਰਵ-ਲੋੜਾਂ

| ਟੂਲ ਜਾਂ ਪੈਕੇਜ | ਵਰਜਨ |
| --- | --- |
| .NET SDK | 10.0.404 (ਟਾਰਗੇਟ `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ਇੱਕ ਐਕਸਟੈਂਸ਼ਨ ਹੈ, ਇਸ ਲਈ ਇਹ ਆਪਣੇ ਵੱਖਰੇ ਪੈਕੇਜ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। ਕੋਰ
`ModelContextProtocol` ਪੈਕੇਜ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ।

## ਫ਼ਾਈਲਾਂ

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਕਰਦੀ ਹੈ |
| --- | --- |
| `TasksReport.csproj` | ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਇਸ ਦੀਆਂ ਪੈਕੇਜ ਪਿੰਨਾਂ। |
| `ReportTools.cs` | ਧੀਮਾ `generate_report` ਟੂਲ। ਇਸਨੂੰ ਟਾਸਕਾਂ ਬਾਰੇ ਪਤਾ ਨਹੀਂ। |
| `OwnedTaskStore.cs` | ਇੱਕ `IMcpTaskStore` ਰੈਪਰ, ਜੋ ਹਰ ਟਾਸਕ ਨੂੰ ਉਸ ਕਾਲਰ ਨਾਲ ਜੋੜਦਾ ਹੈ ਜਿਸ ਨੇ ਇਸਨੂੰ ਬਣਾਇਆ ਸੀ। |
| `Program.cs` | stdio ਸਰਵਰ। `AddReportServer` ਟੂਲ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ ਅਤੇ ਕਾਲ ਕਰਦਾ ਹੈ `WithTasks(store)`. |
| `SelfTest.cs` | ਅਸਲੀ SDK ਦੇ ਖ਼ਿਲਾਫ਼ ਪੰਜ ਸਵੀਕ੍ਰਿਤੀ ਜਾਂਚਾਂ, ਜੋ ਇਸ ਨਾਲ ਚਲਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ `--self-test`. |

## ਸਵੈ-ਜਾਂਚ ਚਲਾਓ

ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
dotnet run -- --self-test
```

ਐਗਜ਼ਿਟ ਕੋਡ `0` ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਹਰ ਜਾਂਚ ਪਾਸ ਹੋਵੇ। ਇਹ ਆਉਟਪੁੱਟ ਆਉਣ ਦੀ ਉਮੀਦ ਕਰੋ। ਟਾਸਕ ID
ਹਰ ਵਾਰ ਚਲਾਉਣ ’ਤੇ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ।

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ਪਹਿਲੀਆਂ ਚਾਰ ਜਾਂਚਾਂ ਇਨ-ਮੈਮੋਰੀ
ਸਟ੍ਰੀਮਾਂ ਰਾਹੀਂ ਦੋ ਕਾਲਰਾਂ, ਐਲਿਸ ਅਤੇ ਬੌਬ, ਨੂੰ ਜੋੜਦੀਆਂ ਹਨ। ਹਰ ਕਾਲਰ ਨੂੰ ਆਪਣੀ ਸਰਵਰ
ਇੰਸਟੈਂਸ ਮਿਲਦੀ ਹੈ, ਪਰ ਦੋਵੇਂ ਇੱਕੋ ਟਾਸਕ
ਸਟੋਰ ਵਰਤਦੇ ਹਨ। ਆਖ਼ਰੀ ਜਾਂਚ ਇਸ ਪ੍ਰੋਗਰਾਮ ਨੂੰ ਚਾਈਲਡ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ stdio ਸਰਵਰ ਵਜੋਂ ਚਲਾਉਂਦੀ ਹੈ।

ਹਰ ਕਲਾਇੰਟ ਪਿੰਨ ਕਰਦਾ ਹੈ `McpClientOptions.ProtocolVersion` ਨੂੰ `2026-07-28`’ਤੇ, ਇਸ ਲਈ ਇੱਕ
ਸਰਵਰ ਜੋ ਸਿਰਫ਼ ਪੁਰਾਣੇ ਰੀਵਿਜ਼ਨ ਨਾਲ ਗੱਲ ਕਰਦਾ ਹੈ, ਚਲਾਉਣ ’ਤੇ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ। ਇਹ
ਪੁਰਾਣੇ ਵਰਜਨ ’ਤੇ ਵਾਪਸ ਨਹੀਂ ਜਾਂਦਾ।

## ਸਰਵਰ ਚਲਾਓ

ਇਸ ਤੋਂ ਬਿਨਾਂ `--self-test`ਪ੍ਰੋਗਰਾਮ ਇੱਕ stdio MCP ਸਰਵਰ ਹੈ। ਕਿਸੇ MCP ਹੋਸਟ ਨੂੰ
ਇਸ ਵੱਲ ਭੇਜੋ:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

ਲੌਗ stderr ’ਤੇ ਜਾਂਦੇ ਹਨ, ਕਿਉਂਕਿ stdout ਵਿੱਚ JSON-RPC ਸੁਨੇਹੇ ਹੁੰਦੇ ਹਨ।

## ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

ਸਰਵਰ ਇੱਕ ਵਾਰ ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਚਾਲੂ ਕਰਦਾ ਹੈ:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ਇਹ ਐਲਾਨ ਕਰਦਾ ਹੈ `io.modelcontextprotocol/tasks` ਐਕਸਟੈਂਸ਼ਨ ਅਤੇ
ਸੇਵਾ ਕਰਦਾ ਹੈ `tasks/get`, `tasks/update`, ਅਤੇ `tasks/cancel`। ਮੂਲ ਰੂਪ ਵਿੱਚ ਹਰ ਟੂਲ
ਟਾਸਕ ਵਜੋਂ ਚੱਲ ਸਕਦਾ ਹੈ। ਕਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਟਾਸਕ ਬਣਦੀ ਹੈ ਜਦੋਂ ਬੇਨਤੀ ਇਸਨੂੰ ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਚਾਲੂ ਕਰਦੀ ਹੈ:

- `CallToolAsync` ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਚਾਲੂ ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਨਤੀਜਾ ਇਨਲਾਈਨ ਵਾਪਸ ਆਉਂਦਾ ਹੈ
  `resultType: "complete"`.
- `CallToolAsTaskAsync` ਬੇਨਤੀ ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਜੋੜਦਾ ਹੈ। ਸਰਵਰ ਵਾਪਸ ਕਰਦਾ ਹੈ
  ਇੱਕ `CreateTaskResult` ਦੇ ਨਾਲ `resultType: "task"`, ਇੱਕ ਟਾਸਕ ID ਅਤੇ ਪੋਲ ਕਰਨ ਦਾ
  ਅੰਤਰਾਲ, ਫਿਰ ਟੂਲ ਨੂੰ ਬੈਕਗ੍ਰਾਊਂਡ ਵਿੱਚ ਚਲਾਉਂਦਾ ਹੈ।
- `GetTaskAsync(taskId)` ਵਾਪਸ ਕਰਦਾ ਹੈ `working` ਜਦੋਂ ਤੱਕ ਟਾਸਕ
  `completed`, `failed`ਤੱਕ ਨਾ ਪਹੁੰਚੇ, ਜਾਂ `cancelled`। ਕਾਲਾਂ ਦੇ `PollIntervalMs` ਵਿਚਕਾਰ ਉਡੀਕ ਕਰੋ।
- `CancelTaskAsync(taskId)` ਸਿਰਫ਼ ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਟਾਸਕ ਰੋਕਣਾ ਚਾਹੁੰਦੇ ਹੋ।
  ਆਖ਼ਰੀ ਸਥਿਤੀ ਦੇਖਣ ਲਈ ਪੋਲ ਕਰਦੇ ਰਹੋ। ਜਿਹੜਾ ਟਾਸਕ ਪਹਿਲਾਂ ਹੀ ਪੂਰਾ ਹੋ ਚੁੱਕਾ ਹੋਵੇ, ਉਸਦੀ
  ਸਥਿਤੀ ਬਰਕਰਾਰ ਰਹਿੰਦੀ ਹੈ।

## ਟਾਸਕਾਂ ਨੂੰ ਕਾਲਰ ਨਾਲ ਜੋੜੋ

`InMemoryMcpTaskStore` ਇਹ ਨਹੀਂ ਜਾਣਦਾ ਕਿ ਟਾਸਕ ਕਿਸ ਨੇ ਬਣਾਇਆ। ਆਪਣੇ ਆਪ ਵਿੱਚ, ਕੋਈ ਵੀ
ਕਲਾਇੰਟ ਜਿਸਨੂੰ ਟਾਸਕ ID ਪਤਾ ਲੱਗ ਜਾਵੇ, ਉਹ ਉਸ ਟਾਸਕ ਨੂੰ ਪੜ੍ਹ ਜਾਂ ਰੱਦ ਕਰ ਸਕਦਾ ਹੈ। `OwnedTaskStore`
ਸਾਂਝੇ ਸਟੋਰ ਨੂੰ ਹਰ ਕਾਲਰ ਲਈ ਇੱਕ ਵਾਰ ਰੈਪ ਕਰਦਾ ਹੈ:

- `CreateTaskAsync` ਕਾਲਰ ਨੂੰ ਮਾਲਕ ਵਜੋਂ ਦਰਜ ਕਰਦਾ ਹੈ।
- `GetTaskAsync` ਵਾਪਸ ਕਰਦਾ ਹੈ `null` ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦੇ ਟਾਸਕ ਲਈ। ਫਿਰ SDK
  ਜਵਾਬ ਦਿੰਦਾ ਹੈ `-32602 Unknown task`, ਜੋ ਗੁੰਮ ID ਲਈ ਆਉਣ ਵਾਲੀ ਉਹੀ ਗ਼ਲਤੀ ਹੈ, ਤਾਂ ਜੋ
  ਕੋਈ ਵੀ ਹੋਰ ਕਾਲਰਾਂ ਦੀਆਂ ਟਾਸਕ ID ਦਾ ਪਤਾ ਨਾ ਲਗਾ ਸਕੇ।
- `SetCancelledAsync` ਅਤੇ `ResolveInputRequestsAsync` ਉਹੀ ਗ਼ਲਤੀ ਸੁੱਟਦੇ ਹਨ
  ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦੇ ਟਾਸਕ ਲਈ।

ਰੱਦ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਨ ਲਈ **ਗ਼ਲਤੀ ਸੁੱਟਣੀ ਲਾਜ਼ਮੀ ਹੈ**. SDK 2.4.1 ਵਿੱਚ, `tasks/cancel` ਹੈਂਡਲਰ
ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰਦਾ ਹੈ `bool` ਉਸਨੂੰ `SetCancelledAsync` ਜੋ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਫਿਰ ਇਹ
ਚੱਲ ਰਹੇ ਕੰਮ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਜੇ ਉਹ ਕੰਮ ਉਸੇ ਸਰਵਰ ਇੰਸਟੈਂਸ ’ਤੇ ਚੱਲ ਰਿਹਾ ਹੋਵੇ, ਅਤੇ ਹਮੇਸ਼ਾ
ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ। `different caller denied` ਜਾਂਚ ਫੇਲ੍ਹ ਹੁੰਦੀ ਹੈ ਜੇ ਸਟੋਰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰੇ
ਕਾਲਰ ਨੂੰ ਜਾਂ ਵਾਪਸ ਕਰੇ `false` ਗ਼ਲਤੀ ਸੁੱਟਣ ਦੀ ਬਜਾਏ।

## ਸੀਮਾਵਾਂ

- **ਇਨ-ਮੈਮੋਰੀ ਸਟੋਰ.** ਰੀਸਟਾਰਟ ਤੋਂ ਬਾਅਦ ਟਾਸਕ ਬਰਕਰਾਰ ਨਹੀਂ ਰਹਿੰਦੇ।
  [Python ਹੱਲ](../python/README.md) ਇੱਕ ਟਿਕਾਊ SQLite ਸਟੋਰ ਦਿਖਾਉਂਦਾ ਹੈ ਜੋ
  ਨਵੀਂ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਟਾਸਕ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।
- **ਕਾਲਰ ਦੀ ਪਛਾਣ ਇੱਕ ਨਿਸ਼ਚਿਤ ਸਤਰ ਹੈ.** stdio ਵਿੱਚ ਇੱਕ ਸਥਾਨਕ ਵਰਤੋਂਕਾਰ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ
  ਸਰਵਰ ਵਰਤਦਾ ਹੈ `local:stdio`। HTTP ’ਤੇ, ਕਾਲਰ ਦੀ ਪਛਾਣ
  ਪ੍ਰਮਾਣਿਤ ਪ੍ਰਿੰਸੀਪਲ ਤੋਂ ਲਵੋ। ਇਹ HTTP ਬਾਈਂਡਿੰਗ **ਅਪ੍ਰਮਾਣਿਤ**: ਇਹ ਮਿਸਾਲ
  ਨਾ ਤਾਂ ਇਸਨੂੰ ਲਾਗੂ ਕਰਦੀ ਹੈ ਅਤੇ ਨਾ ਹੀ ਇਸਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ।
- **ਦੋਵੇਂ ਪੈਕੇਜ ਇਕੱਠੇ ਅੱਪਗ੍ਰੇਡ ਕਰੋ.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ਬਿਲਕੁਲ ਇਸ ’ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ `ModelContextProtocol` 2.4.1 (`[2.4.1]`), ਇਸ ਲਈ ਪਿੰਨ ਕਰੋ
  ਦੋਵਾਂ ਨੂੰ ਇੱਕੋ ਵਰਜਨ ’ਤੇ। ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
  [ਰੀਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ਪੜ੍ਹੋ।
- **ਪਹਿਲਾਂ ਕਲਾਇੰਟ ਅੱਪਗ੍ਰੇਡ ਕਰੋ.** 2.4.1 ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋਏ, Tasks ਦੇ ਨਤੀਜਿਆਂ ਵਿੱਚ ਹਮੇਸ਼ਾ
  `ttlMs`ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਅਸੀਮਿਤ ਮਿਆਦ ਨੂੰ `"ttlMs": null`ਵਜੋਂ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। Tasks ਕਲਾਇੰਟ
  2.4.0 ’ਤੇ ਇਹ ਪੜ੍ਹ ਨਹੀਂ ਸਕਦੇ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ਇਹ ਸਰਵਰ ਸੈੱਟ ਕਰਦਾ ਹੈ `DefaultTimeToLive` ਨੂੰ 15 ਮਿੰਟਾਂ ’ਤੇ, ਇਸ ਲਈ ਇਹ ਇੱਕ ਸੰਖਿਆ ਭੇਜਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->