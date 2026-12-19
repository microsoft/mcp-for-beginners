# C# 中的任务# (.NET)

本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此变体使用官方
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
包，而不是手动编写扩展。请先阅读
[课程概览](../../README.md) 。该 [Python 解决方案](../python/README.md)
是完整的实验。本示例规模较小，展示了选择启用、任务
句柄、轮询、取消，以及如何将每个任务绑定到创建它的调用方。
创建它。

## 先决条件

| 工具或包 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目标 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是一个扩展，因此它有自己的包。核心
`ModelContextProtocol` 包不包含它。

## 文件

| 文件 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 项目及其固定的包版本。 |
| `ReportTools.cs` | 耗时较长的 `generate_report` 工具。它不了解任务。 |
| `OwnedTaskStore.cs` | 一个 `IMcpTaskStore` 将每个任务绑定到创建它的调用方的包装器。 |
| `Program.cs` | stdio 服务器。 `AddReportServer` 注册工具并调用 `WithTasks(store)`. |
| `SelfTest.cs` | 针对实际 SDK 的五项验收检查，通过以下命令运行 `--self-test`. |

## 运行自测

在此目录中：

```powershell
dotnet run -- --self-test
```

只有在所有检查都通过时，退出代码才为 `0` 。预期输出如下。任务 ID
每次运行都会不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

前四项检查通过内存流连接两个调用方 Alice 和 Bob。
每个调用方都有自己的服务器实例，但两者共享一个任务
存储，就像同一部署中的两个已登录用户。最后一项检查会在子进程中启动此
程序作为 stdio 服务器。

每个客户端都固定使用 `McpClientOptions.ProtocolVersion` 到 `2026-07-28`，因此只支持较旧版本的服务器会导致运行失败。它不会回退
到较旧版本。
到较旧版本。

## 运行服务器

不使用 `--self-test`时，该程序就是一个 stdio MCP 服务器。将 MCP 主机指向它：
：

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

日志会写入 stderr，因为 stdout 承载 JSON-RPC 消息。

## 工作原理

服务器只需选择启用一次：

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 声明该 `io.modelcontextprotocol/tasks` 扩展，并
提供 `tasks/get`, `tasks/update`和 `tasks/cancel`。默认情况下，每个工具
都可以作为任务运行。只有请求选择启用时，调用才会成为任务：

- `CallToolAsync` 未选择启用，因此结果会内联返回，并附带
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 会将扩展添加到请求中。服务器会返回
  一个 `CreateTaskResult` ，其中包含 `resultType: "task"`、任务 ID 和轮询
  间隔，然后在后台运行该工具。
- `GetTaskAsync(taskId)` 会返回 `working` ，直到任务达到
  `completed`, `failed`，或 `cancelled`。两次调用之间请 `PollIntervalMs` 等待。
- `CancelTaskAsync(taskId)` 仅表示你希望停止该任务。继续
  轮询以查看最终状态。已经完成的任务会保留其
  状态。

## 将任务绑定到调用方

`InMemoryMcpTaskStore` 不会跟踪是谁创建了任务。单独使用时，任何
获知任务 ID 的客户端都可以读取或取消该任务。 `OwnedTaskStore`
会为每个调用方包装一次共享存储：

- `CreateTaskAsync` 将调用方记录为所有者。
- `GetTaskAsync` 会针对其他调用方的任务返回 `null` 。随后，SDK 会
  返回 `-32602 Unknown task`，这与 ID 不存在时的错误相同，因此
  无人能探测其他调用方的任务 ID。
- `SetCancelledAsync` 和 `ResolveInputRequestsAsync` 会针对其他调用方的任务抛出相同的错误
  。

拒绝取消时必须 <strong>抛出</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 处理程序
会忽略它返回的 `bool` 。随后，它会取消 `SetCancelledAsync` 如果该工作位于同一服务器实例上，则会取消正在运行的工作，并且始终
进行确认。
。如果存储忽略 `different caller denied` 调用方或返回
而不是抛出错误， `false` 检查就会失败。

## 限制

- **内存存储.** 任务不会在重启后保留。
  [Python 解决方案](../python/README.md) 展示了一个持久化的 SQLite 存储，它可以
  从新进程恢复任务。
- **调用方身份是一个固定字符串.** stdio 只有一个本地用户，因此
  服务器使用 `local:stdio`。通过 HTTP 时，应从已
  认证的主体推导调用方。此 HTTP 绑定 <strong>未经验证</strong>: 此示例
  既未实现，也未测试。
- **同时升级两个包.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 恰好依赖于 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此请固定
  两个包为相同版本。升级前请阅读
  [发行说明](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升级客户端.** 从 2.4.1 开始，Tasks 结果始终包含
  `ttlMs`，无限生命周期会以 `"ttlMs": null`的形式发送。Tasks 客户端
  在 2.4.0 中无法读取该值 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  此服务器将 `DefaultTimeToLive` 设置为 15 分钟，因此会发送一个数字。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->