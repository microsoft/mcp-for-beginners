# TypeScript 計算機範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到什麼

執行並測試一個透過 stdio 提供算術工具的本機計算機。

## 先決條件

此計算機使用模組化 SDK 2.4.0 和現代的每個請求使用 stdio 的方式。啟動
訊息會傳送至 stderr；stdout 則保留給 MCP JSON-RPC 訊息。請使用
Node.js 26.14.0 LTS。

此選用範例搭配 [你的第一個伺服器](../../01-first-server/README.md).
它會向本機 MCP 用戶端提供算術工具，不需要 AI 服務或 API 金鑰。
stdio 是標準輸入和輸出的意思；伺服器會透過這些串流接收來自
本機用戶端的請求。

以下是計算機的實作，位於 [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## 安裝

在 `03-GettingStarted/samples/typescript`中執行：

```bash
npm install
```

## 執行

```bash
npm start
```

伺服器會等待標準輸入中的 MCP 訊息；它不是網頁伺服器。
按下 Ctrl+C 停止。相容的 MCP 主機必須以子程序方式啟動它。

## 建置與測試

建置，但不要啟動長時間執行的伺服器：

```bash
npm run build
```

執行本機 stdio 冒煙測試；測試會建置範例、列出並呼叫每個
計算機工具，並檢查除以零的情況：

```bash
npm test
```

此測試會檢查工具探索、四則運算，以及除以零時的
錯誤。如果缺少相依項目，請在此目錄中執行安裝步驟；
如果建置失敗，請確認選用的是 Node.js 26.14.0。

## 確認你是否理解

為什麼 `npm start` 不會開啟網頁？此伺服器會等待用戶端透過 stdio 傳送的 MCP 訊息。
（此伺服器會等待用戶端透過 stdio 傳送的 MCP 訊息。）

## 摘要

此選用的計算機會向本機 stdio 用戶端提供算術工具。

## 接下來

繼續學習 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->