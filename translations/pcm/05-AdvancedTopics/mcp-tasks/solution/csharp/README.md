# Tasks for C# (.NET)

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis version dey use di official
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
package instead of writing di extension by hand. Read di
[lesson overview](../../README.md) first. Di [Python solution](../python/README.md)
na di full lab. Dis one na smaller example. E show opt-in, di task
handle, polling, cancellation, and how to link each task to di caller wey
create am.

## Wetin you need

| Tool or package | Version |
| --- | --- |
| .NET SDK | 10.0.404 (target `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks na extension, so dem dey ship am as im own package. Di core
`ModelContextProtocol` package no include am.

## Files

| File | Wetin e dey do |
| --- | --- |
| `TasksReport.csproj` | Di project and di package versions e lock. |
| `ReportTools.cs` | Di slow `generate_report` tool. E no sabi tasks. |
| `OwnedTaskStore.cs` | An `IMcpTaskStore` wrapper wey link each task to di caller wey create am. |
| `Program.cs` | Di stdio server `AddReportServer` dey register di tool and call `WithTasks(store)`. |
| `SelfTest.cs` | Five acceptance checks against di real SDK, wey dem run wit `--self-test`. |

## Run di self-test

For dis directory:

```powershell
dotnet run -- --self-test
```

Di exit code na `0` only if every check pass. Expect dis output. Task IDs
dey change every time you run am.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Di first four checks connect two callers, Alice and Bob, through in-memory
streams. Each caller get im own server instance, but dem both share one task
store, like two users wey don sign in to one deployment. Di last check start dis
program as stdio server inside one child process.

Every client lock `McpClientOptions.ProtocolVersion` to `2026-07-28`, so one
server wey only speak older revision go fail di run. E no go fall
back to one older version.

## Run di server

Without `--self-test`, di program na one stdio MCP server. Point one MCP host
go am:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logs go to stderr, because stdout carry di JSON-RPC messages.

## How e dey work

Di server opt in once:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` e advertise di `io.modelcontextprotocol/tasks` extension and
e serve `tasks/get`, `tasks/update`, and `tasks/cancel`. By default, every tool
fit run as one task. One call go turn to task only when di request opt in:

- `CallToolAsync` no opt in, so di result come back inline wit
  `resultType: "complete"`.
- `CallToolAsTaskAsync` add di extension to di request. Di server return
  one `CreateTaskResult` wit `resultType: "task"`, one task ID, and one poll
  interval, then e run di tool for background.
- `GetTaskAsync(taskId)` return `working` until di task reach
  `completed`, `failed`, or `cancelled`Wait `PollIntervalMs` between calls.
- `CancelTaskAsync(taskId)` only talk say you want make dem stop di task. Continue
  polling to see di final status. Task wey don finish already go keep im
  status.

## Link tasks to di caller

`InMemoryMcpTaskStore` no dey track who create task. By itself, any
client wey learn task ID fit read or cancel dat task. `OwnedTaskStore`
wrap di shared store once for each caller:

- `CreateTaskAsync` e record di caller as di owner.
- `GetTaskAsync` return `null` for another caller task. Di SDK then
  answer `-32602 Unknown task`, di same error wey e give for missing ID, so
  nobody fit check for other callers task IDs.
- `SetCancelledAsync` and `ResolveInputRequestsAsync` throw di same error
  for another caller task.

Di cancel denial must **throw**. For SDK 2.4.1, di `tasks/cancel` handler
ignore di `bool` wey `SetCancelledAsync` return. E then cancel di
work wey still dey run if dat work dey for di same server instance, and e always
acknowledge. Di `different caller denied` check go fail if di store ignore
di caller or return `false` instead of throwing.

## Limitations

- **In-memory store.** Tasks no dey survive restart. Di
  [Python solution](../python/README.md) show one durable SQLite store wey
  fit continue one task from one new process.
- **Di caller identity na one fixed string.** stdio get one local user, so di
  server dey use `local:stdio`. For HTTP, get di caller from di
  authenticated principal. Dis HTTP binding dey **UNVERIFIED**: dis sample
  no implement am or test am.
- **Upgrade both packages together.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 depend on exactly `ModelContextProtocol` 2.4.1 (`[2.4.1]`), so lock
  both to di same version. Read di
  [release notes](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  before you upgrade.
- **Upgrade clients first.** From 2.4.1, Tasks results always include
  `ttlMs`, and dem send unlimited lifetime as `"ttlMs": null`. Tasks clients
  wey dey use 2.4.0 no fit read dat `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Dis server set `DefaultTimeToLive` to 15 minutes, so e send one number.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->