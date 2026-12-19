# MCP stdio 服务器 - .NET 解决方案

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 以及官方 C# SDK 2.4.1。

## 概述

此解决方案通过标准输入和输出进行通信，而不是打开 HTTP 监听器。SDK 实现了服务发现、每个请求的版本和功能元数据，以及 `resultType` 字段。

## 学习内容

启动 stdio 服务器并检查它的四个工具。

## 先决条件

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) 用于 Inspector 2.18.0
- 了解 .NET 依赖注入的基本知识
- 请查看 [stdio 课程](../../README.md).

## 设置说明

在此目录中运行这些命令。

### 步骤 1：还原依赖项

```bash
dotnet restore
```

### 步骤 2：生成项目

```bash
dotnet build
```

## 运行服务器

stdio 服务器的运行方式与旧版基于 HTTP 的服务器不同。它不会启动 Web 服务器，而是通过 stdin/和 stdout 通信：

```bash
dotnet run
```

<strong>重要提示</strong>: 服务器看起来会卡住——这是正常现象! 它正在等待来自 stdin 的 JSON-RPC 消息。
服务器会将提供的名称和数字记录到 stderr。请使用非敏感的
示例，并在分享日志前进行检查。

## 测试服务器

进行自动化检查时，请按照 [.NET 测试说明](../../../tests/dotnet/README.md) 在完整克隆的仓库中操作。这些说明会固定协议版本， `2026-07-28` 并测试服务发现和全部四个工具。

### 方法 1：使用 MCP Inspector (推荐)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

这将：
1. 以子进程方式启动服务器
2. 打开用于测试的 Web 界面
3. 让你以交互方式测试所有服务器工具

### 方法 2：直接使用命令行测试

无需打开交互式界面即可列出工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

如果你的 npm 注册表中没有固定版本的 Inspector，
[.NET 测试说明](../../../tests/dotnet/README.md) 会介绍如何
从源代码构建。请使用 `--protocol-era modern` 以避免使用 CLI 的旧版
默认值。

### 可用工具

服务器提供以下工具：

- **add_numbers(a, b)**: 将两个数字相加
- **multiply_numbers(a, b)**: 将两个数字相乘
- **get_greeting(name)**: 生成个性化问候语
- **get_server_info()**: 获取服务器信息

C# 方法名为 `AddNumbers`, `MultiplyNumbers`等等；MCP C# SDK 会以 snake_case snake_case形式发布这些方法，因此调用工具时请使用这些名称。

### 使用 Claude Desktop 进行测试

要在 Claude Desktop 中使用此服务器，请将此配置添加到你的 `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

请先进行构建，并使用编译后 DLL 的绝对路径，因为 Claude
Desktop 不会从此文件夹启动服务器。这样还可以确保构建输出
不会进入 stdio 协议流。

## 项目结构

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## 传输方式选择

此控制台应用使用 `Host.CreateApplicationBuilder()` 和 `WithStdioServerTransport()`。对于网络服务，请使用单独的 [Streamable HTTP 示例](../../../06-http-streaming/solution/dotnet/README.md)，它使用 ASP.NET Core 和 `app.MapMcp()`.

**旧版说明:** HTTP+SSE 已弃用。Streamable HTTP 仍受支持；它与已弃用的 HTTP+SSE 方式不是同一种传输方式。

## 开发功能

- <strong>依赖注入</strong>: 全面支持服务和日志记录的 DI
- <strong>结构化日志</strong>: 使用 `ILogger<T>`
- <strong>工具特性</strong>: 使用 `[McpServerTool]` 特性清晰地定义工具
- <strong>异步支持</strong>: 所有工具都支持异步操作
- <strong>错误处理</strong>: 稳健的错误处理和日志记录

## 开发提示

- 使用 `ILogger` 进行日志记录 (切勿直接写入 stdout)
- 测试前使用 `dotnet build` 进行构建
- 使用 Inspector 进行可视化调试
- 所有日志都会写入 stderr： `Program.cs` 会将 `LogToStandardErrorThreshold = LogLevel.Trace` 设置为控制台日志记录器的目标；其默认目标是 stdout
- 服务器会妥善处理关闭信号

此解决方案使用 .NET 和当前 MCP 规范演示 stdio 传输
规范。

## 故障排除

如果 Inspector 无法启动服务器，请检查 `dotnet build` 是否已完成，以及
编译后的 DLL 是否存在于上方所示的路径。

## 检查你是否理解

为什么服务器日志应该写入 stderr？stdout 用于向客户端传递 MCP 消息。

## 总结

服务器通过 stdio 处理工具调用，无需打开 HTTP 端口。

## 后续内容

继续学习 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->