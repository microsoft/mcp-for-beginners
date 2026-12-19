# 低级工具处理器

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个本地服务器，其中包含类型化工具注册表和低级请求处理器。

## 你将学到

列出工具，并在调用处理器之前验证其参数。

## 先决条件

使用 Node.js 26.14.0 LTS 和 modular SDK 2.4.0。本示例保留一个类型化的
工具注册表，并为 `tools/list`
和 `tools/call` 至 `McpServer.server`。Zod 会在
回调运行之前验证参数；SDK 会添加现代请求和响应封装。
请先阅读 [高级服务器课程](../../README.md) 。

## 安装、构建和运行

在此目录中执行：

```sh
npm ci
npm run build
npm start
```

服务器会将启动诊断信息写入 stderr，并等待通过
stdin 接收 JSON-RPC。stdout 没有输出并不代表失败。使用 **Ctrl+C**.

## 测试

```sh
npm test
```

测试会构建示例、检查算术回调和 JSON 架构，
并通过固定使用 `2026-07-28`.

的官方 SDK 客户端调用这两个工具。使用 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

列表中包含 `add` 和 `subtract`，它们各自都要求数值型 `a` 和 `b`.
调用会返回一个文本结果，其中包含回调的答案 `3`.
工具结果还包含提供的参数；试用示例时请使用非敏感
值。

使用 `--tool-name add2` 尝试调用未知工具，或使用 `--tool-arg a=1 c=2`
省略必需的 `b`。Inspector 可以在分派之前拒绝未知名称；
直接调用则会到达服务器的 `isError: true` 结果。无效
参数会返回带有 Zod 诊断信息的工具错误，而不是成功的
算术结果。

请参阅 [共享协议测试套件](../../../tests/javascript/README.md) ，了解
原始线路检查，以及当注册表中没有固定版本时使用官方源 Inspector 的备用方案。
。

## 故障排除

如果命令找不到已构建的文件或软件包，请在重试之前运行 `npm ci` 和
`npm run build` 。

## 检查你是否理解

如果调用方省略了必需参数，会发生什么？验证器会报告
工具错误，而不会返回算术结果。

## 总结

注册表会描述工具，并在分派之前验证其参数。

## 接下来

返回 [高级服务器课程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->