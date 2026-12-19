# 运行此示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此客户端使用大型语言模型 (LLM) 提供商：它会列出
MCP 服务器的工具，将它们传递给模型，并调用模型选择的工具。

## 学习内容

将 MCP 工具定义传递给模型，并执行模型选定的工具。

## 先决条件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，以及一个部署在
Microsoft Foundry (Azure OpenAI)。请使用受支持的 Node.js LTS 版本。
请在此目录中运行以下命令。向提供商发送请求可能会产生费用。

## -1- 安装依赖项

```bash
npm ci
```

## -2- 配置 Microsoft Foundry

如需离线检查，请运行 `npm test`。它会构建示例、模拟模型
在 localhost 上的端点，并测试审批和非交互式拒绝。此操作
不会验证实时 Microsoft Foundry 部署。

在 Microsoft Foundry 中部署一个处于活动状态的模型，例如 `gpt-5.1` ，然后设置：

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

在 PowerShell 中，使用以下命令设置相同的值：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

将占位符替换为你自己的值。 `AZURE_OPENAI_DEPLOYMENT` 是
部署名称，该名称可能与模型名称不同。请勿提交密钥。
提供商会收到提示和工具描述。请使用非敏感
示例，并查看提供商的数据处理政策。

## -3- 构建示例

```bash
npm run build
```

## -4- 运行客户端

```sh
npm run client
```

客户端会通过标准输入启动服务器 (`build/index.js`) 和
输出 (stdio) ，并在完成后退出。你应该会看到类似以下的结果：
如果模型选择了一个工具，请检查其名称和参数，然后输入 `y` 以
批准它。拒绝操作或非交互式输入都会安全失败。模型也可能
在未选择工具的情况下作出响应。

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

此示例会打印工具结果；它不会将该结果发送回
模型以生成最终答案。日志包含工具参数和结果，因此请使用
非敏感输入，并在分享日志前进行检查。

## 故障排除

如果客户端报告 `AZURE_OPENAI_ENDPOINT` 和
`AZURE_OPENAI_API_KEY` 为必填项，请在运行
客户端的终端中设置这两个值。如果找不到部署，请检查端点和
`AZURE_OPENAI_DEPLOYMENT` 是否与 Foundry 部署相符。

## 检查你是否理解

离线测试能证明你的 Foundry 部署正常工作吗？不能。它会模拟
模型端点，不会检查云授权。

## 总结

模型选择工具，MCP 客户端执行该工具。

## 后续步骤

继续学习 [在 VS Code 中使用服务器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->