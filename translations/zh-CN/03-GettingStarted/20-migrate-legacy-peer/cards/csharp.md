# C# 迁移指南卡

> 本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本卡将 C# MCP 对等端从 2025-11-25 修订版迁移到
2026-07-28，并使用官方 C# SDK 2.4.1。内容涵盖从 2.4.0 到 2.4.1 的
补丁、无状态 HTTP、发现优先客户端、已弃用的 API，以及
Tasks 扩展所在的位置。

## 选择库

- **官方 SDK.** 使用 C# SDK 2.4.1，搭配 .NET SDK 10.0.404 (运行时 10.0.15),
  作为目标 `net10.0`。C# 在
  [SDK 列表](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：托管、依赖注入和 stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTP 服务器
    (`WithHttpTransport` 和 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 同时包含在这两个包中。
- **一个包，支持两个修订版.** 与 Java 不同，这里没有单独的“现代版”
  包。你可以通过服务器上的 `ProtocolVersion` 和
  客户端选项来选择修订版。

## 从 2.4.0 到 2.4.1

[2.4.1 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
于 2026-12-04 发布。这是序列化补丁，而不是协议变更。
[对比视图](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
没有涉及客户端的发现或协商代码。共有三项变更：

- **带注释的内容
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  在 2.4.0 中，包含 `annotations` 以及资源链接（带有 `icons`
  ）的内容无法序列化。客户端收到 `-32603` “发生错误。”2.4.1
  修复了此问题。
- **Null 属性
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  默认序列化器选项现在会写入 `null` 用户定义的属性，
  包括 `structuredContent` 以及客户端发送的工具参数中的属性。协议
  类型仍会省略 null 成员。Tasks 服务器现在总是会写入 `ttlMs`
  (`null` 表示无限制)，而 2.4.0 Tasks 客户端无法读取
  `"ttlMs": null`。请先升级 Tasks 客户端，或为存储设置有限的
  `DefaultTimeToLive`.
- **Sampling 媒体
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling 中的图像和音频数据不再进行两次 base64 编码。

这些变更都不会影响本课程示例所调用的内容。每个 C# 示例
使用 `0 Warning(s)` 和 `0 Error(s)` 构建，并且在这两个
版本上都通过了测试套件。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 中的契约检查
证明了这两项修复。在 2.4.0 上，它们会因预期原因失败：

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 服务器：无状态 HTTP 为默认模式

`HttpServerTransportOptions.SessionMode` 默认采用
`HttpServerSessionMode.Stateless` （自 2026-07-28 起） (SEP-2567). `Stateless` 是
的便捷属性。 `SessionMode`: `Stateless = true` 会选择
`HttpServerSessionMode.Stateless`。本课程示例会显式设置它，以便
清楚表明意图：

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 请求 | `initialize` 客户端 |
| --- | --- | --- |
| `Stateless` (默认) | 每个请求都会单独处理。没有 `Mcp-Session-Id`；GET、DELETE 和 `/sse` 均处于关闭状态。 | 没有会话；每个请求都独立处理。 |
| `Stateful` | 收到后会拒绝 `-32022`，因此支持双路径的客户端会降级。 | 获取会话。 |
| `StatefulForInitializeClients` | 在同一端点上逐个处理请求。 | 获取会话。使用此方式逐步迁移客户端。 |

无状态模式无法发送服务器到客户端的请求。请改用多轮往返
请求 (`input_required`) ；请参阅
[课程 18](../../18-multi-round-trip/README.md)。只有在会话模式下才有意义的选项，例如
，以及 `IdleTimeout`, `MaxIdleSessionCount`，在
`EventStreamStore`下都已过时。 `MCP9006`.

`McpServerOptions.ProtocolVersion` 决定服务器接受什么：

- `null`：全部五个修订版。 `initialize` 客户端会获得其请求的版本
  ，或者 `2025-11-25`。发现客户端会收到 `2026-07-28`.
- `"2026-07-28"`：服务器会拒绝 `initialize`.
- 更早的值：服务器会拒绝 2026-07-28 的逐请求元数据。

## 客户端：先发现，再回退

`McpClientOptions.ProtocolVersion` 控制协商：

- **`null` (默认).** 客户端优先选择 2026-07-28，并通过
  `server/discover`进行探测。如果探测出错或超时，它会回退到
  `initialize` 握手，并降级到服务器提供的版本。
- **`"2026-07-28"`.** 这是请求的版本，也是最低版本。
  客户端不会回退；它会改为抛出 `McpException` 。每个
  请求都携带 `io.modelcontextprotocol/protocolVersion` ，其中包含 `_meta`.
- **较早的版本，例如 `"2025-11-25"`.** 客户端会跳过探测
  并使用 `initialize`.

探测会等待 `DiscoverProbeTimeout`，默认 5 秒。冷启动的
stdio 子进程（例如 `dotnet` 在繁忙的构建代理上加载 DLL）可能会错过
它。此时，固定版本的客户端会抛出“服务器不支持所请求的
协议版本 '2026-07-28'”，而未固定版本的客户端会悄然回退到
`initialize`。对于冷启动的对等端，请调高超时时间：

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

验证 2.4.1 时就遇到了这种情况。多个测试套件同时运行时，
课程 17 和 18 中的 stdio SDK 客户端测试都因该错误而失败。单独
运行时，两个测试套件都连续通过了两次。

## 已弃用的 API 会在编译时发出警告

Roots、sampling 和 logging 共用诊断 `MCP9005`。每条消息都显示
“此 <em>功能</em> 自规范版本 2026-07-28 起已弃用
，并可能在未来版本中移除。有关详细信息，请参阅 SEP-2577。”
受影响的成员：

- Roots： `McpClientHandlers.RootsHandler` 和 `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`，两个 `McpServer.SampleAsync`
  重载， `McpServer.AsSamplingChatClient`以及
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

将每条警告都视为一项迁移任务。请改用
多轮往返请求来处理服务器到客户端的请求，而不是抑制警告。如果必须
为较旧的对等端保留调用，只需在该调用周围 `MCP9005` 进行抑制。其他
需要留意的过时 API： `MCP9004` (旧版 SSE), `MCP9006` (仅限会话的
HTTP 选项)，以及 `MCP9007` (`AuthorizationRedirectDelegate`；请改用
`AuthorizationCallbackHandler`)。请参阅
[诊断列表](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
本仓库中的 C# 示例构建时没有任何警告，因此它们都没有
调用这些 API。

## Tasks 是一个独立的包

Tasks 扩展通过
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
发布。它的包依赖项恰好是 `ModelContextProtocol [2.4.1]`，因此请同时升级
。它未标记为实验性。

- 服务器： `WithTasks(store)` 公布 `io.modelcontextprotocol/tasks` 并且
  提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`.
- 客户端： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`、以及
  `CallToolWithPollingAsync`.

有两个问题需要你自行解决：

- `InMemoryMcpTaskStore` 不会将任务绑定到调用方。
- 该 `tasks/cancel` 处理程序即使在存储
  拒绝请求时，也会确认该请求。若要拒绝取消请求，存储必须抛出异常。

此 [C# Tasks 示例](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
演示了选择启用、轮询、取消，以及将每个任务绑定到其调用方的存储。

## 运行示例

使用 .NET SDK 10.0.404 和 Python 3.13.17。Python 测试只使用
标准库。每个代码块都从仓库根目录开始运行。

无状态核心
([课程 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

多轮往返
([课程 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

模块 03 冒烟测试和 SDK 契约检查：构建
中列出的七个项目 [.NET 测试指南](../../tests/dotnet/README.md)，然后运行：

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

在 2.4.1 上应得到以下结果：

- **每个项目均能成功构建:** `0 Warning(s)` 并且 `0 Error(s)` 。
- **课程 17 协议测试:** `Ran 5 tests` 以及 `OK`.
- **课程 17 转录测试:** `Ran 1 test` 和 `OK`。该测试会重放共享线路转录的全部
  九个步骤，从
  `first-request-without-discovery` 到 `missing-envelope`.
- **课程 18 协议测试:** `Ran 5 tests` 和 `OK`.
- **冒烟测试:** 三个 `PASS contract` 行 (协议固定版本、可空
  结构化输出和带注释的内容)，然后
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 五项 `PASS` 检查，然后
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

这些检查覆盖发现、逐请求封装和版本错误、
缓存提示、绑定到调用方的句柄、多轮往返请求以及 Tasks
扩展。它们不覆盖 `subscriptions/listen` 或授权。

## 运行旧版对等端测试

该 [C# 迁移自测](../solution/csharp/README.md) 会驱动冻结的
Python 对等端（位于 [`solution/python`](../solution/python/README.md) ），并使用 SDK
2.4.1。它会记录线路数据并证明实际运行的是哪个修订版。你的
环境中需要安装 Python 3.10 或更高版本 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

应有七项 `PASS` 检查，然后
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

这次运行验证了上文所述的客户端行为，并展示了本卡其他部分
未涉及的细节：

- **探测过程中的所有 JSON-RPC 错误都会触发回退,** 包括 `-32601`,
  `-32602`, `-32000`，以及权限错误 `-32010`。使用 stdio 时，
  未固定版本的客户端会在 `initialize` 之后发送 `-32010`。测试实验室的
  `ConnectAsync` 包装器会阻止该请求 `initialize` 到达线路。
- **HTTP 401 和 403 不会触发回退.** 它们会作为
  `HttpRequestException`呈现，并且只有 `server/discover` 会发出。空的
  HTTP 400 会触发回退。
- **探测超时会发送 `notifications/cancelled`,** 然后 `initialize`.
- **固定版本的客户端仍会进行探测,** 然后抛出异常 `McpException` ，在
  `initialize`之前。发生 `-32010`后，消息仍会显示服务器“似乎要求 initialize 握手”，因此请查看跟踪记录以了解实际原因。
  并确认实际原因。
- **空的 `{}` 发现结果会抛出异常 `JsonException`** 而不是回退
  。
- **客户端不会验证 `structuredContent` 是否符合 `outputSchema`.**
  。请自行验证。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->