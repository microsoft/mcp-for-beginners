# 运行此示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个客户端，该客户端会启动本地 MCP 服务器并与之通信。

## 你将学到什么

获取提示、读取资源并调用工具。

## 先决条件

你需要安装 [Node.js](https://nodejs.org/) 26.14.0 LTS。请使用受支持的 LTS 版本。
此示例配套于 [客户端课程](../../README.md).
在此目录中运行以下命令。

## -1- 安装依赖项

```bash
npm ci
```

## -2- 构建示例

```bash
npm run build
```

这会将服务器 (`src/index.ts`) 和客户端 (`src/client.ts`)
编译到 `build/`.

## -3- 运行客户端

```sh
npm run client
```

客户端通过标准输入和输出启动服务器 (stdio)，因此你
无需单独打开服务器终端。它会获取一个提示 (一条可复用的消息),
列出资源模板 (（资源地址的模式）)，读取
`greeting://hello` ，调用 `add` ，然后退出。

你应该会看到类似以下结果：

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

工具结果可能包含其他元数据。

## 故障排除

如果客户端找不到服务器，请先运行 `npm ci` 以及 `npm run build` ，并确保在此目录中运行。
客户端会启动 `build/index.js` 自身。

## 检查你是否理解

需要单独打开服务器终端吗？不需要。客户端会启动 stdio 服务器。

## 总结

客户端会启动服务器，使用其提示、资源和工具，然后关闭服务器。

## 接下来

继续学习 [LLM 客户端课程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->