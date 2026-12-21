# .NET 计算器客户端

本教程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，并使用官方 C# SDK 2.4.1。

运行一个客户端，该客户端会启动本地 .NET 计算器服务器。

## 你将学到

发现服务器，并通过 stdio 调用它的加法工具。

## 先决条件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15).
使用完整的仓库克隆，并从此目录运行命令。
请参阅 [第一个客户端教程](../../README.md).

客户端将 `McpClientOptions.ProtocolVersion` 固定为 `2026-07-28`，以防回退到旧版握手。SDK 会发现服务器，并在每个请求中发送版本和功能元数据。

## -1- 构建服务器

客户端会从同级的
[服务器](../server/README.md) 项目启动已编译的服务器，因此请先构建它：

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- 安装依赖项

```bash
dotnet restore
```

## -3- 运行示例

```bash
dotnet run
```

客户端会列出 `add` 工具并报告 `Result: Sum 4`。服务器日志
消息也可能显示在 stderr 上。

## 自动化测试

从完整的仓库克隆开始，按照 [.NET 测试说明](../../../tests/dotnet/README.md)进行操作。测试套件会运行此客户端，并检查 `Result: Sum 4` 以及服务器的协议响应。

## 故障排除

如果客户端无法启动服务器，请构建同级的 `server` 项目，具体
如上所示，并检查 SDK 版本。然后从此目录运行客户端。

## 检查你是否理解

为什么要先构建服务器？此客户端会启动已编译的服务器程序集。

## 总结

客户端会启动服务器、发现其工具并调用它。

## 接下来

继续学习 [LLM 客户端教程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->