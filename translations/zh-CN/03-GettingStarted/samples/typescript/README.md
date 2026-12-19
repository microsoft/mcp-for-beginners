# TypeScript 计算器示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你将学到什么

运行并测试一个通过 stdio 提供算术工具的本地计算器。

## 先决条件

此计算器使用模块化 SDK 2.4.0 和现代的逐请求 stdio。启动
消息会发送到 stderr；stdout 专用于 MCP JSON-RPC 消息。请使用
Node.js 26.14.0 LTS。

此可选示例配合 [你的第一个服务器](../../01-first-server/README.md).
它向本地 MCP 客户端提供算术工具，无需 AI 服务或 API 密钥。
Stdio 是标准输入和输出的简称；服务器通过这些流从
本地客户端接收请求。

下面是在 [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

在 `03-GettingStarted/samples/typescript`中运行：

```bash
npm install
```

## 运行

```bash
npm start
```

服务器会在标准输入上等待 MCP 消息；它不是 Web 服务器。
按 Ctrl+C 停止它。兼容的 MCP 主机必须将其作为子进程启动。

## 构建和测试

构建但不启动长时间运行的服务器：

```bash
npm run build
```

运行本地 stdio 冒烟测试；该测试会构建示例、列出并调用每个
计算器工具，并检查除以零的情况：

```bash
npm test
```

此测试会检查工具发现、四种算术运算以及除以零时的
错误。如果缺少依赖项，请在此目录中运行安装步骤；
如果构建失败，请确认已选择 Node.js 26.14.0。

## 检查你是否理解

为什么 `npm start` 不会打开网页？此服务器通过 stdio 等待客户端发送的 MCP 消息。
客户端通过 stdio 发送的 MCP 消息。

## 总结

此可选计算器向本地 stdio 客户端提供算术工具。

## 接下来

继续学习 [你的第一个客户端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->