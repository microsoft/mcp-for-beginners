# MCP Apps

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；選修。 **預計時間:** 60–120 分鐘，不包括
設定時間。 **先修要求:** 在
[核心學習路徑](../README.md#your-learning-path).

**選修路徑:** 探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) 或
返回 [學習路徑](../README.md#your-learning-path).

MCP Apps 讓伺服器可以在工具
結果旁提供互動介面。相容的主機可以顯示該介面，讓學員無需另行
建立前端，也能使用結果。

## 概覽

本課程會介紹 MCP Apps 擴充功能，並示範如何在相容的主機中建立及
試用簡單的應用程式。

## 學習目標

如要使用 `code/typescript/my-app`中的完整 TypeScript 範例，請執行
`npm ci` 然後 `npm test` 在該目錄中執行。測試會建置 UI
，並透過 stdio 使用官方 SDK 用戶端呼叫每個工具及讀取每項
資源。範例使用 modular SDK 2.4.0、MCP Apps extension 2.0.4，
以及協定 `2026-07-28`.

完成本課程後，你將能夠：

- 解釋 MCP Apps 是甚麼。
- 了解何時使用 MCP Apps。
- 建立並整合自己的 MCP Apps。

## MCP Apps — 如何運作

MCP Apps 的概念是提供一個回應，而這個回應本質上是一個要呈現的元件。這類元件可以同時包含視覺元素和互動功能，例如按鈕點擊、使用者輸入等。先從伺服器端和我們的 MCP Server 開始。要建立 MCP App 元件，你需要建立一個工具，同時亦要建立應用程式資源。這兩部分會透過 resourceUri 連接。 
以下片段展示各個部分；完整內容請參閱
[完整範例](./code/typescript/README.md) ，當中包括所有匯入項目、資源
註冊方式及啟動指示。

以下是一個例子。讓我們看看當中涉及甚麼，以及各部分的作用：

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

接下來看看後端和前端各自負責甚麼。

### 後端

這裏有兩件事需要完成：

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

以上程式碼描述其行為，當中公開了一個名為 `get-time`的工具。它不需要任何輸入，但會產生目前時間。我們亦可以為工具定義一個 `inputSchema` ，以便接收使用者輸入。 

<strong>註冊元件</strong>

在同一個檔案中，我們亦需要註冊元件：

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

留意我們如何使用 `resourceUri` 將元件與其工具連接。另一個值得注意的部分是回呼函式：它會載入 UI 檔案並傳回元件。

### 元件前端

與後端一樣，這裏有兩個部分：

- 以純 HTML 撰寫的前端。
- 處理事件及其應對方式的程式碼，例如呼叫工具或傳訊息給父視窗。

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

<strong>連接事件</strong>

最後一部分是連接事件。也就是找出 UI 中哪些部分需要事件處理常式，以及事件觸發時應如何處理：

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

如上所示，這是用來將 DOM 元素連接至事件的一般程式碼。值得一提的是，這裏呼叫了 `callServerTool` ，最終會呼叫後端的工具。

## 支援及不支援 MCP Apps 的主機

MCP Apps 是一項可選且穩定的擴充功能，名稱為 `io.modelcontextprotocol/ui`.
支援此功能的主機會在
`io.modelcontextprotocol/clientCapabilities` 每個請求中宣告該擴充功能。
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
指出，若未列出某項擴充功能，應視為不支援；此外，提供
具備 UI 的工具的伺服器，仍應向不
支援 UI 擴充功能的用戶端傳回有意義的文字內容。

| 步驟 | 有宣告擴充功能的主機 `io.modelcontextprotocol/ui` | 沒有此擴充功能的主機 |
| --- | --- | --- |
| 列出工具 | 讀取 `_meta.ui.resourceUri` ，並可能預先載入 `ui://` 資源。 | 只會看到一般工具，不會使用 UI 中繼資料。 |
| 呼叫工具 | 呈現 UI 資源，通常會放在套用 `_meta.ui.csp`的沙盒 iframe 中，並將結果傳給它。 | 只會顯示工具的 `content`，例如來自 `get-time`. |
| 的時間字串。 | 後續操作 `callServerTool()` 應用程式會透過主機呼叫 | 。 |
| 模型或使用者會直接呼叫工具。 | 伺服器可以假設擴充功能曾被宣告，但主機仍可選擇不呈現 UI。 | 無法假設任何呈現方式。文字結果必須本身就有用。 |

本課程範例中的每個工具都會傳回文字結果，因此即使在
無法呈現介面的主機中仍可運作。範例的
[伺服器測試](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 會使用不會宣告 UI 擴充功能的純 SDK 用戶端，
呼叫每個工具，並檢查每個結果中的文字。實務上，不要只在介面中提供資訊，亦
不要將支援協定
視為支援 MCP Apps；請改為檢查 `2026-07-28` 所宣告的擴充功能。
。

## 處理使用者輸入

到目前為止，我們看到的元件有一個按鈕，按下後會呼叫工具。現在來看看能否加入更多 UI 元素，例如輸入欄位，並向工具傳送引數。我們來實作 FAQ 功能，運作方式如下：

- 介面應有一個按鈕和一個輸入欄位，讓使用者輸入關鍵字來搜尋，例如「Shipping」。這會呼叫後端工具，在 FAQ 資料中進行搜尋。
- 一個支援上述 FAQ 搜尋的工具。

先為後端加入所需的支援：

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

這裏展示如何填入 `inputSchema` 並為它提供 `zod` 結構描述：

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

在上述結構描述中，我們宣告有一個名為 `query` 的輸入參數，而且它是選用的，預設值為「shipping」。 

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

顯示的標籤會指出輸入欄位的用途。接着在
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

- 在上面的程式碼中，我們會：
- 建立互動式 UI 元素的參照。 `app.callServerTool()` 處理按鈕點擊事件，解析輸入欄位的值，並呼叫 `name` ，傳入 `arguments` 和 `query` 作為值。 

呼叫 `callServerTool` 時，實際上會向父視窗傳送訊息，然後由該視窗呼叫 MCP Server。

### 試用看看

現在試用應該會看到以下畫面：
以下圖片展示此範例；不同主機的介面可能有所不同。

![FAQ 查詢欄位顯示載入回應，並有 Get FAQ Response 按鈕](../../../../translated_images/zh-HK/faq.f78abe6b2cc68c83.webp)

以下是輸入「warranty」後的畫面

![Warranty 查詢顯示一年保養回覆及伺服器時間](../../../../translated_images/zh-HK/faq-input.3e276f1c3d7e061e.webp)

如要執行此程式碼，請前往 [程式碼部分](./code/README.md)

## 在 Visual Studio Code 中測試

在範例伺服器執行期間，選取 **Copilot** 作為 VS Code 工作階段的
目標。執行 **MCP: Add Server**, ，選擇 **HTTP**, ，然後輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，然後選擇 **Global** >
**Copilot Global**. 接受信任提示前，請先檢查內容。其他設定位置請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

請主機使用 `get-faq` ，並檢查工具呼叫的詳細資料。模型的
選擇及主機介面可能有所不同：

![VS Code 會要求你允許執行 Search FAQ 工具。](../../../../translated_images/zh-HK/vscode-run.16cbab9436499f32.webp)

例如，主機可能會呈現 FAQ 介面：

![VS Code 中顯示保養回覆的 FAQ 介面。](../../../../translated_images/zh-HK/vscode-ui.f2771dcfce25ca0f.webp)

## 作業

建立一個剪刀石頭布遊戲，內容應包括：

UI：

- 包含不同選項的下拉式清單
- 提交選擇的按鈕
- 顯示各方選擇及勝方的標籤

伺服器：

- 應有一個 rock paper scissor 工具，以「choice」作為輸入。該工具亦應產生電腦的選擇並判定勝方

## 解答

[解答](./assignment/README.md)

## 總結

MCP Apps 讓伺服器可以連同資料提供介面。主機可以在 iframe 中
顯示介面，並將介面傳送的訊息轉發至伺服器。
JavaScript 和 React 程式庫可協助管理這些通訊。

## 重點摘要

你學到了以下內容：

- 如果想同時提供資料和 UI 功能，MCP Apps 這項新標準可能會很有用。
- 主機可以在 iframe 中隔離應用程式介面。單靠隔離並不能
  取代對應用程式、其權限及主機安全控制的審查。

## 檢查你是否理解

只將應用程式放在 iframe 中，是否足以讓它值得信任？不是。你亦應審查
應用程式、權限、訊息處理方式及主機安全控制。

## 下一步

返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->