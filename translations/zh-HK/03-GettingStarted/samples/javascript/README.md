# JavaScript 計算機範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個計算機使用模組化 SDK 2.4.0，並採用現代的逐請求 stdio。啟動時
訊息會傳送至 stderr；stdout 則保留作傳送 MCP JSON-RPC 訊息之用。請使用
Node.js 26.14.0 LTS。

這個選修範例配合 [你的第一個伺服器](../../01-first-server/README.md).
它會向本機 MCP 用戶端提供算術工具，無需 AI 服務或 API 金鑰。

## 你會學到甚麼

執行並測試一個透過 stdio 提供算術工具的本機計算機。

## 先決條件

先閱讀上方的第一個伺服器課程，並使用 Node.js 26.14.0 LTS。
Stdio 即標準輸入和輸出；伺服器會透過這些串流接收來自
本機用戶端的請求。

以下是計算機的實作，位於 [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## 安裝

在 `03-GettingStarted/samples/javascript`中執行：

```bash
npm install
```

## 執行

```bash
npm start
```

伺服器會等待從標準輸入傳入的 MCP 訊息；它並非網絡伺服器。
按 Ctrl+C 停止伺服器。相容的 MCP 主機必須以子程序方式啟動它。

## 測試

執行本機 stdio 冒煙測試；測試會啟動伺服器、列出並呼叫每個
計算機工具，並檢查除以零的情況：

```bash
npm test
```

測試會檢查工具探索、四種算術運算，以及除以零時產生的
錯誤。如果缺少相依套件，請在此目錄執行安裝步驟；
如果伺服器無法啟動，請檢查是否已選用 Node.js 26.14.0。

## 檢查你是否理解

為甚麼 `npm start` 不會開啟網頁？這個伺服器會等待用戶端透過 stdio 傳送 MCP 訊息。
透過 stdio 傳送。

## 摘要

這個計算機會向本機 stdio 用戶端提供算術工具。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->