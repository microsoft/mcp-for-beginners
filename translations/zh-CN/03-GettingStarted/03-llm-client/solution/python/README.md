# 将模型连接到 MCP 工具

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

通过 Python 客户端，将模型连接到本地 MCP 计算器。

## 你将学到什么

让模型选择工具并返回其结果，以便生成最终答案。

## 先决条件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **openai==3.44.0**.
你需要一个兼容 OpenAI 的提供商和一个已配置的模型。
查看 [Python 客户端示例](../../../02-client/solution/python/README.md)
以了解发现和 stdio (标准输入和输出).

## 设置并运行

在此目录中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。复制步骤会保留现有的
`.env` 文件。
填写 `OPENAI_BASE_URL`, `OPENAI_API_KEY`，以及 `OPENAI_MODEL` 中的 `.env`.
使用兼容 OpenAI 的端点，例如 Azure OpenAI 资源的
`https://<resource>.openai.azure.com/openai/v1/`，以及已部署的模型名称。
切勿提交 `.env` 或将提供商凭据发送给 MCP 服务器。
请妥善保管该文件；向提供商发送请求可能会产生费用。
提供商会收到提示、工具描述和工具结果。请使用
非敏感示例，并查看提供商的数据处理政策。

```powershell
python client.py
```

检查建议的工具名称和参数，然后输入 `y` 以批准此次
调用。拒绝或在非交互式输入下都会安全失败，不会调用
工具。客户端会将模型的最终答案打印到 `Add 2 to 20`。正确的
算术结果是 `22`，但模型的措辞和行为可能有所不同。

客户端通过 stdio 启动 `server.py` ，显式发现现代的
服务器，向模型提供其工具架构，在执行选定的 MCP
工具之前先征求确认，并将工具结果返回给提供商以生成最终答案。
遇到未知工具名称和格式错误的 JSON 参数时会明确报错。

## 故障排除

如果缺少必需的 `OPENAI_` 变量，请检查此目录中的 `.env` 是否存在，并且是否包含端点、API 密钥和已部署的模型名称。如果
提供商拒绝了请求，请检查这些值以及部署是否
可用，但不要泄露你的密钥。
可用性，但不要泄露你的密钥。

## 你将学到并验证的内容

由模型选择工具；由 MCP 客户端执行工具。工具架构描述
其输入参数。在提供商
`tool_call_id` (（用于将结果与调用关联起来的标识符）) 对话中保留原始助手工具调用及其
后，模型就能使用结果，而不是靠猜测。

运行 [共享的 Python 测试](../../../tests/python/README.md) ，从
仓库根目录运行。离线提供商模拟会通过 `add(2, 20)` 一个
真实的 SDK 客户端发送请求，并验证 `22` 结果会返回给提供商。
实时云端执行需要提供商凭据和已部署的模型。

源代码模式： [官方 SDK 客户端](https://py.sdk.modelcontextprotocol.io/client/).

## 检查你是否理解

谁来执行模型选择的工具？MCP 客户端会调用 MCP 服务器，
然后将结果返回给模型。

## 总结

客户端执行模型选择的工具，并将其结果返回给模型。

## 接下来

继续学习 [在 VS Code 中使用服务器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->