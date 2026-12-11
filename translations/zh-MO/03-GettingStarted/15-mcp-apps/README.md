# MCP Apps

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；可選修。 **預計時間:** 60–120 分鐘，不包括
設定時間。 **先修要求:** 在
[核心學習路徑](../README.md#your-learning-path).

**可選路徑:** 探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) 或
返回 [學習路徑](../README.md#your-learning-path).

MCP Apps 讓伺服器可在工具
結果旁提供互動介面。相容的主機可以顯示該介面，讓學習者
無須建立獨立的前端，也能使用結果。

## 概覽

本課程將介紹 MCP Apps 擴充功能，並示範如何在相容的主機中建立及
試用簡單的應用程式。

## 學習目標

如要查看 `code/typescript/my-app`，請執行
`npm ci` ，然後在該目錄中執行 `npm test` 。測試會建置 UI，
並透過 stdio 使用官方 SDK 用戶端呼叫每個工具及讀取每項
資源。範例使用模組化 SDK 2.4.0、MCP Apps 擴充功能 2.0.4，
以及協定 `2026-07-28`.

完成本課程後，你將能夠：

- 解釋 MCP Apps 是甚麼。
- 何時使用 MCP Apps。
- 建立並整合自己的 MCP Apps。

## MCP Apps——如何運作

MCP Apps 的概念是提供一個本質上可供呈現的元件作為回應。這類元件可以包含視覺內容和互動功能，例如按鈕點擊、使用者輸入等。先從伺服器端和 MCP 伺服器開始。要建立 MCP App 元件，你需要建立一個工具，並建立應用程式資源。這兩部分透過 resourceUri 連接。 
以下片段展示各個部分；請參閱
[完整範例](./code/typescript/README.md) ，以查看所有匯入、資源
註冊及啟動指示。

以下是一個例子。讓我們看看其中涉及甚麼，以及各部分的作用：

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

這張圖展示建立元件及其邏輯的架構。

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

接下來，讓我們說明後端和前端各自的職責。

### 後端

我們需要完成兩件事：

- 註冊我們想要互動的工具。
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

上述程式碼描述了其行為，當中公開了一個名為 `get-time`的工具。它不接受任何輸入，最終會產生目前時間。我們也可以為需要接受使用者輸入的工具定義 `inputSchema` 。 

<strong>註冊元件</strong>

我們還需要在同一個檔案中註冊元件：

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

請留意，我們使用 `resourceUri` 將元件連接到其工具。另一個值得注意的地方是回呼，它會載入 UI 檔案並傳回元件。

### 元件前端

與後端一樣，這裡也有兩個部分：

- 以純 HTML 編寫的前端。
- 處理事件及其後續動作的程式碼，例如呼叫工具或向父視窗傳送訊息。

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

最後一部分是事件連接。這表示我們要識別 UI 中哪些部分需要事件處理常式，以及觸發事件時要採取甚麼動作：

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

如上所示，這是將 DOM 元素連接到事件的普通程式碼。值得一提的是對 `callServerTool` 的呼叫，最終會呼叫後端的工具。

## 支援及不支援 MCP Apps 的主機

MCP Apps 是一項可選且穩定的擴充功能，名為 `io.modelcontextprotocol/ui`.
支援此功能的主機會在每個請求的
`io.modelcontextprotocol/clientCapabilities` 中宣告該擴充功能。
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
指出，若未列出擴充功能，應視為不支援；而提供
具備 UI 增強功能的工具的伺服器，仍應為不
支援 UI 擴充功能的用戶端傳回有意義的文字內容。

| 步驟 | 有宣告擴充功能的主機 `io.modelcontextprotocol/ui` | 沒有該擴充功能的主機 |
| --- | --- | --- |
| 列出工具 | 讀取 `_meta.ui.resourceUri` ，並可能預先載入 `ui://` 資源。 | 看到一般工具，不會使用 UI 中繼資料。 |
| 呼叫工具 | 呈現 UI 資源，通常會在套用 `_meta.ui.csp`的沙盒 iframe 中呈現，並將結果傳給該介面。 | 只顯示工具的 `content`，例如來自 `get-time`. |
| 的時間字串。 | 後續操作 `callServerTool()` 應用程式會透過主機呼叫 | 。模型或使用者會直接呼叫工具。 |
| 伺服器可以假設的內容 | 僅限於主機已宣告該擴充功能。主機仍可決定不呈現介面。 | 無法假設任何呈現行為。文字結果必須能獨立表達完整意思。 |

本課程範例中的每個工具都會傳回文字結果，因此即使在
無法呈現介面的主機中仍可運作。範例中的
[伺服器測試](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 使用一般 SDK 用戶端
，該用戶端不會宣告 UI 擴充功能；它會呼叫每個工具，並檢查每個結果中的文字。
作為實踐原則，不要只在介面中放置資訊，也
不要將支援協定 `2026-07-28` 視為支援 MCP Apps；應改為檢查
已宣告的擴充功能。

## 處理使用者輸入

目前為止，我們看到的元件有一個按鈕，點擊後會呼叫工具。看看能否加入更多 UI 元素，例如輸入欄位，並將引數傳給工具。讓我們實作 FAQ 功能。運作方式如下：

- 介面應有一個按鈕和一個輸入元素，讓使用者輸入關鍵字搜尋，例如「Shipping」。這會呼叫後端工具，在 FAQ 資料中搜尋。
- 一個支援上述 FAQ 搜尋的工具。

先在後端加入所需的支援：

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

這裡展示的是如何填入 `inputSchema` ，並為它提供 `zod` 結構描述，如下所示：

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

在上述結構描述中，我們宣告有一個名為 `query` 的輸入參數，而且它是可選的，預設值為「shipping」。 

好，接下來看看 *mcp-app.html* ，了解需要建立甚麼 UI：

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

可見標籤會識別輸入欄位。接下來，在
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

中連接事件。

- 在上述程式碼中，我們：
- 為互動式 UI 元素建立參照。 `app.callServerTool()` 處理按鈕點擊事件，擷取輸入元素的值，並呼叫 `name` ，傳入 `arguments` 和 `query` ，後者會將 

作為值傳入。 `callServerTool` 實際上，呼叫

### 時會發生甚麼事？它會向父視窗傳送訊息，而該視窗最終會呼叫 MCP 伺服器。

試用看看
試用時，現在應該會看到以下內容：

![載入回應中的 FAQ 查詢欄位及 Get FAQ Response 按鈕](../../../../translated_images/zh-MO/faq.f78abe6b2cc68c83.webp)

這裡是使用「warranty」等輸入內容進行測試的畫面

![保養查詢顯示一年保養回應及伺服器時間](../../../../translated_images/zh-MO/faq-input.3e276f1c3d7e061e.webp)

如要執行此程式碼，請前往 [程式碼部分](./code/README.md)

## 在 Visual Studio Code 中測試

範例伺服器執行後，選擇 **Copilot** 作為 VS Code 工作階段
目標。執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，然後選擇 **Global** >
**Copilot Global**. 接受任何信任提示前，請先仔細檢查。其他設定目的地請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

請主機使用 `get-faq` ，並檢查工具呼叫的詳細資料。模型的
選擇和主機介面可能會有所不同：

![VS Code 會要求授權執行 Search FAQ 工具。](../../../../translated_images/zh-MO/vscode-run.16cbab9436499f32.webp)

例如，主機可能會呈現 FAQ 介面：

![VS Code 中顯示保養回應的 FAQ 介面。](../../../../translated_images/zh-MO/vscode-ui.f2771dcfce25ca0f.webp)

## 作業

建立一個石頭、剪刀、布遊戲。遊戲應包含以下內容：

UI：

- 一個包含選項的下拉式清單
- 一個用來提交選擇的按鈕
- 一個顯示各方選擇及勝方的標籤

伺服器：

- 應有一個名為 rock paper scissor 的工具，以「choice」作為輸入。該工具亦應產生電腦的選擇並判定勝方

## 解答

[解答](./assignment/README.md)

## 摘要

MCP Apps 讓伺服器能連同資料提供介面。主機可以
在 iframe 中顯示介面，並將介面訊息轉送至伺服器。
JavaScript 和 React 程式庫有助管理這些通訊。

## 重點摘要

本課程介紹了以下內容：

- 當你想同時提供資料和 UI 功能時，MCP Apps 這項新標準便能派上用場。
- 主機可以在 iframe 中隔離應用程式介面。單靠隔離並不能
  取代對應用程式、其權限及主機安全控制措施的檢查。

## 檢查你是否理解

只將應用程式放在 iframe 中，是否就代表可以放心信任？不是。還要檢查
應用程式、權限、訊息處理方式及主機安全控制措施。

## 下一步

返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->