# Tasks in C# (.NET)

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This variant uses the official
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
package instead of hand-writing the extension. Read the
[lesson overview](../../README.md) first. The [Python solution](../python/README.md)
is the full lab. This one is a smaller example. It shows opt-in, the task
handle, polling, cancellation, and how to bind each task to the caller that
created it.

## Prerequisites

| Tool or package | Version |
| --- | --- |
| .NET SDK | 10.0.404 (target `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks is an extension, so it ships in its own package. The core
`ModelContextProtocol` package doesn't include it.

## Files

| File | What it does |
| --- | --- |
| `TasksReport.csproj` | The project and its package pins. |
| `ReportTools.cs` | The slow `generate_report` tool. It doesn't know about tasks. |
| `OwnedTaskStore.cs` | An `IMcpTaskStore` wrapper that binds each task to the caller that created it. |
| `Program.cs` | The stdio server. `AddReportServer` registers the tool and calls `WithTasks(store)`. |
| `SelfTest.cs` | Five acceptance checks against the real SDK, run with `--self-test`. |

## Run the self-test

In this directory:

```powershell
dotnet run -- --self-test
```

The exit code is `0` only when every check passes. Expect this output. Task IDs
differ on each run.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

The first four checks connect two callers, Alice and Bob, over in-memory
streams. Each caller gets its own server instance, but both share one task
store, like two signed-in users of one deployment. The last check starts this
program as a stdio server in a child process.

Every client pins `McpClientOptions.ProtocolVersion` to `2026-07-28`, so a
server that only speaks an older revision fails the run. It doesn't fall
back to an older version.

## Run the server

Without `--self-test`, the program is a stdio MCP server. Point an MCP host
at it:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logs go to stderr, because stdout carries the JSON-RPC messages.

## How it works

The server opts in once:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` advertises the `io.modelcontextprotocol/tasks` extension and
serves `tasks/get`, `tasks/update`, and `tasks/cancel`. By default every tool
can run as a task. A call becomes a task only when the request opts in:

- `CallToolAsync` doesn't opt in, so the result comes back inline with
  `resultType: "complete"`.
- `CallToolAsTaskAsync` adds the extension to the request. The server returns
  a `CreateTaskResult` with `resultType: "task"`, a task ID, and a poll
  interval, then runs the tool in the background.
- `GetTaskAsync(taskId)` returns `working` until the task reaches
  `completed`, `failed`, or `cancelled`. Wait `PollIntervalMs` between calls.
- `CancelTaskAsync(taskId)` only states that you want the task stopped. Keep
  polling to see the final status. A task that already finished keeps its
  status.

## Bind tasks to the caller

`InMemoryMcpTaskStore` doesn't track who created a task. On its own, any
client that learns a task ID can read or cancel that task. `OwnedTaskStore`
wraps the shared store once per caller:

- `CreateTaskAsync` records the caller as the owner.
- `GetTaskAsync` returns `null` for another caller's task. The SDK then
  answers `-32602 Unknown task`, the same error as for a missing ID, so
  nobody can probe for other callers' task IDs.
- `SetCancelledAsync` and `ResolveInputRequestsAsync` throw that same error
  for another caller's task.

The cancel denial must **throw**. In SDK 2.4.1, the `tasks/cancel` handler
ignores the `bool` that `SetCancelledAsync` returns. It then cancels the
running work if that work is on the same server instance, and always
acknowledges. The `different caller denied` check fails if the store ignores
the caller or returns `false` instead of throwing.

## Limitations

- **In-memory store.** Tasks don't survive a restart. The
  [Python solution](../python/README.md) shows a durable SQLite store that
  resumes a task from a new process.
- **The caller identity is a fixed string.** stdio has one local user, so the
  server uses `local:stdio`. Over HTTP, derive the caller from the
  authenticated principal. That HTTP binding is **UNVERIFIED**: this sample
  neither implements nor tests it.
- **Upgrade both packages together.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 depends on exactly `ModelContextProtocol` 2.4.1 (`[2.4.1]`), so pin
  both to the same version. Read the
  [release notes](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  before you upgrade.
- **Upgrade clients first.** Starting with 2.4.1, Tasks results always include
  `ttlMs`, and an unlimited lifetime is sent as `"ttlMs": null`. Tasks clients
  on 2.4.0 can't read that `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  This server sets `DefaultTimeToLive` to 15 minutes, so it sends a number.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->