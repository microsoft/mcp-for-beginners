# 在 GitHub Copilot Agent 模式中使用伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先備條件:** [建立用戶端](../02-client/README.md)、本機 MCP
伺服器、Visual Studio Code，以及 GitHub Copilot 擴充功能。
本練習使用 Node.js 26.14.0 LTS 和完整的儲存庫複本。

**學習路線:** [上一課：使用 LLM 的用戶端](../03-llm-client/README.md) |
[下一課：stdio 傳輸](../05-stdio-server/README.md).

Visual Studio Code 搭配 GitHub Copilot 是一個 MCP 主機。主機會為每個伺服器建立一個
MCP 用戶端，讓該伺服器的工具可在你的
編輯器中使用。例如，GitHub MCP 伺服器可讓你透過提示詞操作 GitHub，
而無需在終端機中逐一輸入每個命令。

## 概覽

本課程介紹如何將 MCP 伺服器連接至 Visual Studio Code 中的 Copilot
工作階段。

## 學習目標

完成本課程後，你將能夠：

- 透過 Visual Studio Code 使用 MCP 伺服器。
- 透過 GitHub Copilot 執行工具等功能。
- 設定 Visual Studio Code，以尋找及管理你的 MCP 伺服器。

## 使用方法

使用 VS Code 介面將伺服器新增至 Copilot 工作階段。啟動伺服器前，請先檢視其
命令和權限。

### 較早期的介面示例

這些螢幕截圖展示的是較早期的介面。使用 Copilot 工作階段時，請依照
以下目前的步驟操作。

![較早期的聊天模式選單，已選取 Agent。](../../../../translated_images/zh-MO/chat-mode-agent.729a22473f822216.webp)
![較早期的工具選擇器，列出 fetch 和 memory 伺服器工具。](../../../../translated_images/zh-MO/agent-mode-select-tools.522c7ba5df0848f8.webp)
![較早期的伺服器清單，顯示已停止的 fetch 和 memory 伺服器。](../../../../translated_images/zh-MO/mcp-list-servers.fce89eefe3f30032.webp)

以下各節會進一步介紹如何使用圖形介面。

## 方法

以下是我們需要採用的大致方法：

- 設定檔案以尋找 MCP 伺服器。
- 啟動/連接至該伺服器，讓它列出其功能。
- 透過 GitHub Copilot Chat 介面使用這些功能。

很好，現在我們已了解整個流程，接下來透過練習嘗試在 Visual Studio Code 中使用 MCP 伺服器。

## 練習：使用伺服器

在本練習中，我們會設定 Visual Studio Code，讓它尋找你的 MCP 伺服器，以便透過 GitHub Copilot Chat 介面使用該伺服器。

### -1- 建置伺服器

本示例假設你已在 VS Code 中開啟此儲存庫，並從
[TypeScript 第一個伺服器](../01-first-server/solution/typescript/README.md).
先在該伺服器自己的專案資料夾中建置它：

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- 將伺服器新增至 Copilot

1. 在 VS Code 聊天工作階段中，選取 **Copilot** 作為工作階段目標。
1. 開啟命令選擇區，執行 **MCP: Add Server**, 並選擇 **Command
   (stdio)**.
1. 輸入 `node` ，然後輸入已建置檔案在你的工作目錄中的絕對路徑。
   `01-first-server/solution/typescript/build/index.js` 檔案路徑。
   如果路徑包含空格，請以引號括住。
1. 為伺服器命名 `hello-mcp`，然後選擇 **Global** > **Copilot Global**.
   接受前，請先檢視伺服器信任提示。

引導式設定使用 Copilot 的原生設定。較舊的
`.vscode/mcp.json` `servers` 格式由編輯器管理，屬於已
棄用的 Local harness；符合資格的現有項目可以轉送，但
不應作為全新 Copilot 設定的預設選項。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以了解工作區共用和相容性。

### -3- 執行工具

1. 要求 Copilot 使用 `hello-mcp` addition 工具，將 22 和 1 相加。
1. 如有提示，請檢視並核准工具呼叫。檢查工具呼叫的詳細資料，
   確認它使用了 `add` 工具並傳回 23。

如果伺服器無法啟動，請檢查絕對路徑，確認 `node` 位於
你的 PATH 中，並透過 **MCP: List Servers**. 檢視伺服器輸出。如需
更多協助，請參閱 [MCP 疑難排解](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## 作業

將伺服器新增至 Copilot，呼叫其 `add` 工具，並檢視結果。
不再需要伺服器時，請將它停用。

## 解答

[解答](./solution/README.md)

## 重點摘要

本章的重點如下：

- 搭配 GitHub Copilot 的 Visual Studio Code 是一個主機，會為其連接的每個
  MCP 伺服器建立一個用戶端。
- 你可以透過 GitHub Copilot Chat 介面與伺服器互動。
- Copilot 原生設定與較舊的編輯器管理格式有所不同。
  不要將 API 金鑰放入共用設定檔。

## 檢查你的理解

為甚麼除了聊天回應之外，還要檢查工具呼叫？工具呼叫的詳細資料
會顯示呼叫了哪個 MCP 工具，以及該工具傳回的內容。

## 範例

- [Java 計算器](../samples/java/calculator/README.md)
- [.NET 計算器](../samples/csharp/README.md)
- [JavaScript 計算器](../samples/javascript/README.md)
- [TypeScript 計算器](../samples/typescript/README.md)
- [Python 計算器](../samples/python/README.md)

## 其他資源

- [Visual Studio 文件](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 下一步

- 下一課： [建立 stdio 伺服器](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->