# MCP Apps

本課程適用於 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；選修。 **預估時間:** 60–120 分鐘，不包含
設定時間。 **先備條件:** 在
[核心學習路徑](../README.md#your-learning-path).

**選修路徑:** 探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) 或
返回 [學習路徑](../README.md#your-learning-path).

MCP Apps 可讓伺服器在工具
結果旁提供互動介面。相容的主機可以顯示該介面，讓學習者能直接使用結果，
不必另外建置前端。

## 概觀

本課程將介紹 MCP Apps 擴充功能，並示範如何在相容的主機中建置並
試用簡單的應用程式。

## 學習目標

如需完整的 TypeScript 範例，請在 `code/typescript/my-app`中執行
`npm ci` 接著執行 `npm test` （請在該目錄中執行）。此測試會建置 UI
並透過 stdio 使用官方 SDK 用戶端呼叫所有工具並讀取所有
資源。範例使用模組化 SDK 2.4.0、MCP Apps 擴充功能 2.0.4，
以及通訊協定 `2026-07-28`.

完成本課程後，你將能夠：

- 說明 MCP Apps 是什麼。
- 說明何時該使用 MCP Apps。
- 建置並整合自己的 MCP Apps。

## MCP Apps 如何運作

MCP Apps 的概念是提供一個本質上可供呈現的元件作為回應。這種元件可以兼具視覺呈現與互動功能，例如按鈕點擊、使用者輸入等。先從伺服器端和 MCP Server 開始。若要建立 MCP App 元件，你需要建立一個工具，也需要建立應用程式資源。這兩個部分透過 resourceUri 連結。 
以下片段會說明相關組成；完整內容請參閱
[完整範例](./code/typescript/README.md) 以查看所有匯入項目、資源
註冊方式與啟動指示。

以下是一個範例。讓我們試著了解其中涉及哪些部分，以及各部分的作用：

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

這張示意圖說明建立元件及其邏輯的架構。

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

接著來說明後端與前端各自負責的工作。

### 後端

我們需要完成兩件事：

- 註冊要互動的工具。
- 定義元件。 

<strong>註冊工具</strong>

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

前面的程式碼描述了行為，其中公開了一個名為 `get-time`的工具。它不接受任何輸入，但會產生目前時間。我們也可以為需要接受使用者輸入的工具定義一個 `inputSchema` 。 

<strong>註冊元件</strong>

我們也需要在同一個檔案中註冊元件：

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

請注意，我們使用 `resourceUri` 將元件與其工具連結。也值得一提的是，這裡有個回呼會載入 UI 檔案並傳回元件。

### 元件前端

和後端一樣，這裡也有兩個部分：

- 以純 HTML 撰寫的前端。
- 處理事件及其後續動作的程式碼，例如呼叫工具或傳送訊息給父視窗。

<strong>使用者介面</strong>

來看看使用者介面。

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

<strong>事件連接</strong>

最後一個部分是事件連接。也就是找出 UI 中哪些部分需要事件處理常式，以及事件觸發時要執行什麼動作：

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

如上所示，這是將 DOM 元素連接到事件的一般程式碼。值得一提的是，呼叫 `callServerTool` 後會呼叫後端工具。

## 支援與不支援 MCP Apps 的主機

MCP Apps 是一項穩定的選用擴充功能，名稱為 `io.modelcontextprotocol/ui`.
支援此功能的主機會在每個要求的
`io.modelcontextprotocol/clientCapabilities` 中宣告該擴充功能。
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
指出，若未列出某項擴充功能，就應視為不支援；而提供
具備 UI 增強功能的工具的伺服器，仍應為不支援 UI
擴充功能的用戶端傳回有意義的文字內容。

| 步驟 | 有宣告 `io.modelcontextprotocol/ui` | 不含此擴充功能的主機 |
| --- | --- | --- |
| 列出工具 | 讀取 `_meta.ui.resourceUri` ，也可能預先載入 `ui://` 資源。 | 只會看到一般工具，不會使用 UI 中繼資料。 |
| 呼叫工具 | 呈現 UI 資源，通常是在套用 `_meta.ui.csp`的沙箱 iframe 中，並將結果傳給該介面。 | 只會顯示工具的 `content`，例如 `get-time`. |
| 傳回的時間字串 | 後續動作 `callServerTool()` 應用程式會透過主機呼叫 | 。模型或使用者會直接呼叫工具。 |
| 伺服器可以假設的事項 | 只有該擴充功能已宣告。主機仍可選擇不呈現介面。 | 無法假設任何與呈現相關的事項。文字結果必須能獨立傳達完整資訊。 |

本課程範例中的每個工具都會傳回文字結果，因此即使在無法呈現介面的
主機中也能正常運作。範例中的
[伺服器測試](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 使用一般 SDK 用戶端，
不會宣告支援 UI 擴充功能，而是呼叫所有工具並檢查各個結果中的
文字。實務上，不要只在介面中放入資訊，也
不要把支援通訊協定 `2026-07-28` 當成支援 MCP Apps；請改為檢查
已宣告的擴充功能。

## 處理使用者輸入

目前我們看到的元件有一個按鈕，按下後會呼叫工具。接下來看看能否加入更多 UI 元素，例如輸入欄位，並將引數傳給工具。我們來實作 FAQ 功能。預期運作方式如下：

- 應有一個按鈕和一個輸入欄位，讓使用者輸入關鍵字搜尋，例如「Shipping」。這會呼叫後端工具，搜尋 FAQ 資料。
- 一個支援上述 FAQ 搜尋功能的工具。

先在後端加入所需支援：

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

這裡會看到我們如何填入 `inputSchema` 並為它設定 `zod` 結構描述：

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

在上述結構描述中，我們宣告有一個名為 `query` 的輸入參數，而且它是選用的，預設值為「shipping」。 

好，接著來看 *mcp-app.html* 需要建立什麼樣的 UI：

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

可見標籤用來說明輸入欄位。接著在
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

中連接事件。在上述程式碼中，我們：

- 建立互動式 UI 元素的參照。
- 處理按鈕點擊事件，取得輸入元素的值，並呼叫 `app.callServerTool()` ，傳入 `name` 以及 `arguments` ，其中後者會將 `query` 作為值傳入。 

呼叫 `callServerTool` 時實際發生的情況是：它會向父視窗傳送訊息，而父視窗接著會呼叫 MCP Server。

### 試用看看

試用後，應該會看到如下畫面：
以下圖片展示此範例；不同主機的介面可能會有所差異。

![FAQ 查詢欄位顯示載入回應，並有「取得 FAQ 回應」按鈕](../../../../translated_images/zh-TW/faq.f78abe6b2cc68c83.webp)

以下是使用「warranty」等輸入內容進行測試

![Warranty 查詢顯示一年保固回應與伺服器時間](../../../../translated_images/zh-TW/faq-input.3e276f1c3d7e061e.webp)

若要執行此程式碼，請前往 [程式碼區段](./code/README.md)

## 在 Visual Studio Code 中測試

範例伺服器執行後，選取 **Copilot** 作為 VS Code 工作階段
目標。執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，然後選擇 **Global** >
**Copilot Global**. 接受信任提示前，請先檢視內容。其他設定目的地請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

請主機使用 `get-faq` ，並檢視工具呼叫詳細資料。模型的
選擇和主機介面可能有所不同：

![VS Code 會要求授權，以執行 Search FAQ 工具。](../../../../translated_images/zh-TW/vscode-run.16cbab9436499f32.webp)

例如，主機可能會呈現 FAQ 介面：

![VS Code 中的 FAQ 介面，顯示保固回應。](../../../../translated_images/zh-TW/vscode-ui.f2771dcfce25ca0f.webp)

## 作業

建立一個剪刀石頭布遊戲。遊戲應包含以下項目：

UI：

- 包含多個選項的下拉式清單
- 用來提交選擇的按鈕
- 顯示雙方選擇及勝負結果的標籤

伺服器：

- 應有一個 rock paper scissor 工具，接受「choice」作為輸入。它也應產生電腦的選擇並判定勝負

## 解答

[解答](./assignment/README.md)

## 摘要

MCP Apps 可讓伺服器在提供資料的同時也提供介面。主機可以在 iframe 中
顯示介面，並將介面訊息轉送給伺服器。
JavaScript 和 React 的程式庫可協助管理這類通訊。

## 重點摘要

本課程介紹了以下內容：

- 當你想同時提供資料和 UI 功能時，MCP Apps 這項新標準可能會很有用。
- 主機可以在 iframe 中隔離應用程式介面。但僅有隔離並不
  代表不必檢查應用程式、其權限及主機的安全控制措施。

## 檢查你的理解

只要將應用程式放在 iframe 中，就能放心信任它嗎？不能。你也應檢查
應用程式、權限、訊息處理方式及主機的安全控制措施。

## 下一步

返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->