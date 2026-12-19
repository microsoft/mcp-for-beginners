# JavaScript 计算器示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此计算器使用模块化 SDK 2.4.0 和现代的按请求 stdio。启动
消息会输出到 stderr；stdout 专用于 MCP JSON-RPC 消息。请使用
Node.js 26.14.0 LTS。

此可选示例配合 [你的第一个服务器](../../01-first-server/README.md).
它会向本地 MCP 客户端提供算术工具，无需 AI 服务或 API 密钥。

## 你将学到

运行并测试一个通过 stdio 提供算术工具的本地计算器。

## 先决条件

请先阅读上面的“第一个服务器”课程，并使用 Node.js 26.14.0 LTS。
Stdio 指标准输入和标准输出；服务器通过这些流接收来自
本地客户端的请求。

以下是用 [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## 安装

在 `03-GettingStarted/samples/javascript`中，运行：

```bash
npm install
```

## 运行

```bash
npm start
```

服务器会等待标准输入中的 MCP 消息；它不是 Web 服务器。
按 Ctrl+C 停止服务器。兼容的 MCP 主机必须将其作为子进程启动。

## 测试

运行本地 stdio 冒烟测试，该测试会启动服务器，列出并调用每个
计算器工具，并检查除以零的情况：

```bash
npm test
```

测试会检查工具发现、四种算术运算以及除以零时的错误。如果缺少依赖项，请在此目录中
运行安装步骤；如果服务器无法启动，请检查是否选择了 Node.js 26.14.0。
如果服务器无法启动，请检查是否选择了 Node.js 26.14.0。

## 检查你的理解

为什么 `npm start` 不会打开网页？此服务器会等待客户端通过 stdio 发送 MCP 消息。
通过 stdio 接收来自客户端的消息。

## 总结

此计算器向本地 stdio 客户端提供算术工具。

## 后续步骤

继续学习 [你的第一个客户端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->