# TypeScript 标准输入/输出服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个通过标准输入和标准输出进行通信的本地 MCP 服务器。
宿主会将服务器作为子进程启动，并通过这些数据流交换结构化的 JSON-RPC
请求和响应。

## 你将学到

使用 stdio 传输方式发现并调用工具。

## 先决条件

使用 Node.js 26.14.0 LTS 和模块化 SDK 2.4.0。
此示例与 [stdio 教程](../../README.md).

## 设置并运行

在此目录中执行：

```sh
npm ci
npm run build
npm run inspector
```

在 Inspector 中选择现代协议时期。若只进行 CLI 检查：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

工具列表包含 `add`, `multiply`, `get_greeting`，以及 `get_server_info`.
例如， `add` 设为 `a` 的 `2` 并且 `b` 设为 `3` 会返回
`2 + 3 = 5`.

如果你的软件包注册表中找不到 Inspector 2.18.0，请使用
[从源代码构建的说明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作为仅使用 CLI 的替代方案。

调用 `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`，并且 `get_server_info()`.
`serveStdio(createServer)` 负责发现以及现代请求封装
(随每个请求附带的信息)。SDK 还会添加线路 `resultType`
和缓存字段，用于描述响应的完整性和重用情况；调用方无需
初始化 MCP 会话。启动诊断信息会发送到 stderr，而不会发送到 stdout。

`npm start` 会等待 JSON-RPC 输入，不会打开 HTTP 端口。宿主
通常会自行启动此进程。请使用支持 `2026-07-28`
发现功能的宿主，并固定使用该版本，而不要假定 SDK 的默认版本。

## 故障排除

如果 Inspector 无法启动服务器，请检查是否已在此目录中 `npm ci` 以及 `npm run build`
完成，然后重试。

## 检查你的理解

是否会 `npm start` 打开 HTTP 端口？不会。服务器会等待 stdio 消息。

## 总结

MCP 宿主会将服务器作为子进程启动，并通过 stdio 交换消息。

## 下一步

继续学习 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->