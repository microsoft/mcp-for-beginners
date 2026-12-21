# 在本地测试 .NET 示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
它使用官方 C# SDK 2.4.1。

## 你将学到什么

将这篇可选的中级参考与
[测试和调试](../../08-testing/README.md).
一起使用。它属于该课程预计 45–90 分钟的一部分，不包括设置时间。
你将构建示例，在五个服务器上运行一次本地检查，并区分
工具结果与对实时模型的测试结果。

## 前置条件

完成 [.NET 首个服务器](../../01-first-server/solution/dotnet/README.md).
如需复习客户端、工具和传输，请参阅
[核心概念](../../../01-CoreConcepts/README.md).
使用完整的仓库克隆、PowerShell 7 和
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(运行时 10.0.15)。仅有运行时无法构建示例。

如果 SDK 不在 `PATH`中，请将 `DOTNET_HOST_PATH` 设置为其 `dotnet`
并将 `DOTNET_ROOT` 设置为其安装目录。

## 检查的工作原理

一个 <em>冒烟测试</em> 会端到端检查几个基本操作。本测试会启动
已编译的 Debug 程序集 (DLL 文件)，发现每个服务器的功能，并
调用其工具。本地替身会响应模型请求；无需云端
凭据。

## 构建并运行

### 第 1 步：构建示例

在仓库根目录运行以下 PowerShell 代码块：

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### 第 2 步：运行冒烟测试

在同一终端中运行：

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

成功运行时最后两行是：

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

如果 PowerShell 找不到 SDK，请运行 `& $dotnet --list-sdks` 并查找
`10.0.404`。如果缺少 DLL，请从仓库根目录重新执行第 1 步：
运行程序会查找 `bin/Debug/net10.0`，而不是 Release 构建。

## 测试覆盖范围

客户端请求 `2026-07-28` ，且不会回退到较旧版本。
它使用 `server/discover` 来了解每个服务器支持的内容， `tools/list`
列出其工具，并 `tools/call` 调用每个工具。测试还会检查
结果类型、缓存信息、可重复的排序以及不受支持的
版本错误 (`-32022`)。HTTP 请求携带自己的路由信息；
它们不需要旧式初始化握手或会话标头。

算术单元测试会直接检查计算器，包括质数
和除以零。基础客户端必须打印 `Result: Sum 4`。对于
模型客户端，替身会请求调用 `add`；如果没有交互式批准，
客户端会在向 MCP 服务器发送调用之前拒绝该调用。

运行程序还会在临时项目中编译实际的 `02-client/client_example_csharp.cs`
，并针对真实的 stdio 服务器执行它。

三项契约检查固定了可能因版本升级而改变的 SDK 行为。
每项都会运行进程内服务器和客户端，并读取线路上的 JSON：

- **协议版本固定.** 客户端将 `McpClientOptions.ProtocolVersion` 设为
  `2026-07-28` 后，会在每个请求的 `_meta`中发送该版本。面对仅支持
  的服务器， `2025-11-25`它会失败，而不会回退到
  `initialize`.
- **可空结构化输出.** 工具输出中有一个 `null` 成员，其输出
  架构要求该成员为必需；该成员会写为 `null`，而标量 `null` 结果会被
  接受。若架构不允许 `null` 则会拒绝它。
- **带注释的内容.** 内容 `annotations` (受众和优先级) 以及
  资源链接 `icons` 会完成往返转换。未知的受众角色会被拒绝。

可空性和注释检查在 C# SDK 2.4.0 中会失败，该版本移除了
必需的 `null` 成员，并为带注释的内容返回了 `-32603` 。版本
2.4.1 修复了这两个问题。

这些服务器公布工具，而非资源或提示。测试套件不会
检查实时云调用、Docker、部署、交互式编辑器或原生
提前编译发布 (（构建独立可执行文件）).
不需要凭据或收费服务。

## Inspector CLI 检查

若要自行检查单个结果，请使用 Node.js 26.14.0 LTS 和
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
此可选步骤独立于 SDK 测试。

传入 `--protocol-era modern` 以测试本课程的协议。启动
已编译的 DLL，而不是 `dotnet run` ，这样构建输出就不会出现在
连接中。如果你的注册表没有固定版本的 Inspector，
请使用匹配版本的源代码发行版，而不是较旧版本。

按照 [Inspector 源代码构建指南](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
完成版本检查。在该 PowerShell 会话中， `$inspector` 保存
构建后的 CLI 文件的绝对路径。返回此仓库的根目录，
然后列出第一个服务器的工具并调用 `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

列表中包含 `add`；调用会返回文本 `Sum 6`。对于 HTTP，先启动
HTTP 示例，并将可执行文件和 DLL 参数替换为
`http://127.0.0.1:3001/mcp --transport http`。使用工具名称 `add_numbers`;
其结果文本为 `6`。CLI 的 JSON 输出会将工具数据包装在 `result`.
这些命令不会检查交互式 Inspector UI。

## 原生依赖项扫描

若要检查项目及其依赖的包，请使用与第 1 步相同的
PowerShell 会话：

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

请同时查看扫描器输出和退出代码。命令成功也可能
仍然报告存在漏洞的包；无法访问公告源并不意味着扫描结果
干净。

## 检查理解情况

为什么模拟的模型调用不会运行工具？测试在没有
交互式批准的情况下运行，因此客户端会拒绝提议的调用。

## 总结和下一步

本地检查会将真实客户端连接到示例，而不会调用实时
模型。返回 [测试和调试](../../08-testing/README.md) 以
为你自己的服务器选择一项检查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->