# 运行此示例

本教程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 并使用官方 C# SDK 2.4.1。

运行一个 .NET 客户端，将模型连接到本地计算器服务器。

## 你将学到

将 MCP 工具转换为模型工具定义，并执行选定的工具。

## 先决条件

> [!NOTE]
> 在 Microsoft Foundry 中部署一个活动模型，例如 `gpt-5.1` ，并配置
> 其终结点、API 密钥和部署名称。
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15).
使用完整的仓库克隆，并从此目录运行命令。服务提供商
请求可能会产生费用。固定的算术提示和工具定义
会发送给模型提供商；如果要更改它们，请使用非敏感示例。
工具调用参数会被打印出来，因此分享输出前请先检查。

MCP 客户端固定使用协议版本 `2026-07-28` ，因此工具发现和每个请求的元数据不会悄然回退到旧版握手。OpenAI 客户端直接调用模型；此示例不使用服务器发起的 MCP 采样。

## 构建服务器

客户端会从以下位置启动已编译的 .NET 服务器 `02-client/solution/server`，因此请先构建它：

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## 安装库

```sh
dotnet restore
```

这会安装 OpenAI .NET 客户端和 Model Context Protocol SDK。

## 运行

```sh
dotnet run
```

使用一个会选择 `add` 工具的模型，检查其名称和参数，然后
输入 `y` 以批准。拒绝操作或非交互式输入会默认拒绝。输出
可能类似于以下内容；模型的选择和响应可能有所不同。

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

客户端会列出服务器工具，将其定义提供给模型，
并在模型选择某个工具时打印结果。此示例不会将
工具结果发送回模型以获取另一条响应。

## 无需云凭据即可测试

从完整的仓库克隆开始，按照 [.NET 测试说明](../../../tests/dotnet/README.md)进行操作。测试套件会启动本地模拟模型终结点，检查生成的工具定义，并验证非交互式工具调用会被拒绝。它不会发起任何云调用，也不需要凭据。

实际在 Microsoft Foundry 中运行需要凭据和活动部署。
模拟测试不会验证云授权或模型是否可用。

## 故障排除

如果客户端无法启动服务器，请检查是否已在 `dotnet build` 中完成
服务器目录。对于提供商错误，请在同一终端中检查终结点、部署名称
和 API 密钥；请勿分享密钥。

## 检查你的理解

离线模拟测试会验证你是否能访问云部署吗？不会。它会在不发出云请求的情况下测试
客户端和 MCP 服务器。

## 总结

客户端会向模型提供 MCP 工具定义并调用服务器。

## 后续步骤

继续学习 [，了解如何在 VS Code 中使用服务器。](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->