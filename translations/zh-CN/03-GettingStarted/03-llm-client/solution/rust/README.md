# 运行此示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此示例使用官方 Rust SDK `rmcp` 3.12.1.

运行一个客户端，将模型连接到本地计算器服务器。

## 你将学到什么

让模型选择一个工具，并返回工具结果以生成最终答案。

## 先决条件

使用 Rust 1.100.1 (2024 版)；请参阅 [官方安装指南](https://www.rust-lang.org/tools/install).
使用完整的仓库克隆，其中包含同级目录下的 Rust 服务器和 Microsoft
Foundry 模型部署。从此目录运行命令。提供商请求
可能会产生费用。
固定的算术提示和工具定义会发送给提供商；当模型选择工具时，工具结果
也会发送给提供商。如果你修改提示，请使用非敏感示例
。

客户端通过 Azure OpenAI
v1 端点调用已部署的 Microsoft Foundry 模型。

> [!NOTE]
> 传入的值 `model` 是你的 Foundry 部署名称，不一定是
> 底层模型名称。

## -0- 配置 Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- 构建示例

```bash
cargo build --locked
```

## -2- 运行示例

```bash
cargo run --locked
```

客户端从 `01-first-server/solution/rust`
自身 (使用 `cargo run`)启动计算器 MCP 服务器，获取其工具列表，并要求已部署的模型
将两个数字相加。如果模型选择 `add`，客户端会显示待审批的
工具名称和参数。输入 `y` 即可运行
它；任何其他回答，或在没有交互式终端的情况下运行，都会拒绝此次
调用。获得批准并不意味着工具就是安全的。如果获得批准，客户端会
将结果发回模型并打印最终答案。措辞和模型
行为可能有所不同。输出可能如下所示：

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP 连接使用 `server/discover` ，且不执行初始化握手。
SDK 会在每个请求中附带版本信息和客户端功能信息。

## -3- 不使用云凭据进行测试

```bash
cargo test --locked
```

此测试使用模型端点的本地模拟，以及真实的 Rust MCP 服务器。
它会检查在输入不可交互时，是否会拒绝模型选择的工具。
测试还会覆盖批准、拒绝和空回答等情况下的审批辅助函数。
它不会调用 Azure，也不需要密钥。要运行实时的 Foundry
实例，你需要自己的部署和凭据。

## 你学到了什么

将 MCP 工具架构转换为模型函数定义，并将工具结果返回给模型。

## 故障排除

如果服务器无法启动，请检查完整克隆中是否包含同级目录下的 Rust
服务器。对于提供商错误，请在同一个终端中检查端点、部署和密钥，
但不要分享密钥。

## 检查你的理解

是否会 `cargo test` 联系云模型？不会。它使用本地模型模拟。

## 总结

客户端运行模型选择的工具，并将结果返回给模型。

## 下一步

继续学习 [在 VS Code 中使用服务器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->