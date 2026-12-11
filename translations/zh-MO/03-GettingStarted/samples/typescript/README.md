# TypeScript 計算器範例

本課程針對 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

執行並測試一個透過 stdio 提供算術工具的本機計算器。

## 先決條件

此計算器使用模組化 SDK 2.4.0，以及現代的逐請求 stdio。啟動
訊息會傳送至 stderr；stdout 則保留給 MCP JSON-RPC 訊息。請使用
Node.js 26.14.0 LTS。

此可選範例配合 [你的第一個伺服器](../../01-first-server/README.md).
它會向本機 MCP 用戶端提供算術工具，無需 AI 服務或 API 金鑰。
Stdio 是標準輸入和輸出的簡稱；伺服器會透過這些串流，從
本機用戶端接收請求。

以下是以 [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

伺服器會在標準輸入上等待 MCP 訊息；它不是網絡伺服器。
按 Ctrl+C 停止伺服器。相容的 MCP 主機必須以子程序方式啟動它。

## 建置及測試

在不啟動長時間執行的伺服器的情況下進行建置：

```bash
npm run build
```

執行本機 stdio 冒煙測試；此測試會建置範例、列出並呼叫每項
計算器工具，並檢查除以零的情況：

```bash
npm test
```

此測試會檢查工具探索、四種算術運算，以及除以零時的
錯誤。如果缺少相依項目，請在此目錄中執行安裝步驟；
如果建置失敗，請確認已選用 Node.js 26.14.0。

## 檢查你是否理解

為甚麼 `npm start` 不會開啟網頁？此伺服器會透過 stdio 等待用戶端傳送 MCP 訊息。
透過 stdio 傳送。

## 摘要

此可選計算器會向本機 stdio 用戶端提供算術工具。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->