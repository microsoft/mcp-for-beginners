# 在 GitHub Copilot Agent 模式中使用伺服器

本課程採用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 45–90 分鐘，不含設定時間。
**先備條件:** [建立用戶端](../02-client/README.md)、本機 MCP
伺服器、Visual Studio Code，以及 GitHub Copilot 擴充功能。
本練習使用 Node.js 26.14.0 LTS 和完整的儲存庫複本。

**學習路徑:** [上一課：搭配 LLM 的用戶端](../03-llm-client/README.md) |
[下一課：stdio 傳輸](../05-stdio-server/README.md).

搭配 GitHub Copilot 使用的 Visual Studio Code 是 MCP 主機。主機會為每個伺服器建立一個
MCP 用戶端，讓該伺服器的工具可在編輯器中使用。例如，GitHub MCP 伺服器可以讓您透過提示
與 GitHub 互動，
而不必在終端機中逐一輸入每個命令。

## 概觀

本課程將介紹如何將 MCP 伺服器連線至 Visual Studio Code 中的 Copilot
工作階段。

## 學習目標

完成本課程後，您將能夠：

- 透過 Visual Studio Code 使用 MCP 伺服器。
- 透過 GitHub Copilot 執行工具等功能。
- 設定 Visual Studio Code，以尋找及管理您的 MCP 伺服器。

## 使用方式

使用 VS Code 介面將伺服器新增至 Copilot 工作階段。啟動伺服器前，請先檢視其
命令和權限。

### 較早期的介面範例

這些螢幕擷取畫面展示的是較早期的介面。請依照下方目前適用於 Copilot 工作階段的
步驟操作。

![較早期的聊天模式選單，已選取 Agent。](../../../../translated_images/zh-TW/chat-mode-agent.729a22473f822216.webp)
![較早期的工具選擇器，列出 fetch 和 memory 伺服器工具。](../../../../translated_images/zh-TW/agent-mode-select-tools.522c7ba5df0848f8.webp)
![較早期的伺服器清單，顯示已停止的 fetch 和 memory 伺服器。](../../../../translated_images/zh-TW/mcp-list-servers.fce89eefe3f30032.webp)

接下來的章節會進一步說明如何使用視覺化介面。

## 方法

以下是我們需要採用的整體方法：

- 設定檔案，以尋找 MCP 伺服器。
- 啟動/並連線至該伺服器，讓它列出可用功能。
- 透過 GitHub Copilot Chat 介面使用這些功能。

很好，了解整個流程後，讓我們透過練習嘗試在 Visual Studio Code 中使用 MCP 伺服器。

## 練習：使用伺服器

在本練習中，我們會設定 Visual Studio Code，讓它找到您的 MCP 伺服器，以便在 GitHub Copilot Chat 介面中使用。

### -1- 建置伺服器

此範例假設您已在 VS Code 中開啟此儲存庫，並從
[第一個 TypeScript 伺服器](../01-first-server/solution/typescript/README.md).
開始。請先在該伺服器自己的專案資料夾中建置它：

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- 將伺服器新增至 Copilot

1. 在 VS Code 聊天工作階段中，選取 **Copilot** 作為工作階段目標。
1. 開啟命令選擇區，執行 **MCP: Add Server**, 並選擇 **Command
   (stdio)**.
1. 輸入 `node` ，接著輸入已建置的
   `01-first-server/solution/typescript/build/index.js` 檔案在您簽出之儲存庫中的絕對路徑。
   如果路徑中包含空格，請用引號括住。
1. 為伺服器命名 `hello-mcp`，然後選擇 **Global** > **Copilot Global**.
   接受前，請先檢視伺服器信任提示。

引導式設定會使用 Copilot 原生設定。較舊的
`.vscode/mcp.json` `servers` 格式由編輯器管理，屬於
已棄用的 Local harness；符合條件的既有項目可以轉送，但
不應做為新 Copilot 設定的預設選項。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以了解工作區共用和相容性。

### -3- 執行工具

1. 請 Copilot 使用 `hello-mcp` 加法工具，將 22 和 1 相加。
1. 如果系統提示，請檢視並核准工具呼叫。請檢查工具呼叫詳細資料，
   確認它使用了 `add` 工具並傳回 23。

如果伺服器未啟動，請檢查絕對路徑，並確認 `node` 已位於
您的 PATH 中，並透過 **MCP: List Servers**. 如需
更多協助，請參閱 [MCP 疑難排解](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## 作業

將伺服器新增至 Copilot，呼叫其 `add` 工具，並檢視結果。
不再需要時，請停用伺服器。

## 解答

[解答](./solution/README.md)

## 重點整理

本章重點如下：

- 搭配 GitHub Copilot 使用的 Visual Studio Code 是主機，會為每個連線的 MCP 伺服器
  建立一個用戶端。
- 您可以透過 GitHub Copilot Chat 介面與伺服器互動。
- Copilot 原生設定與較舊的編輯器管理格式不同。
  請勿將 API 金鑰放入共用設定檔。

## 檢查您的理解

為什麼除了聊天回應之外，也要檢查工具呼叫？工具呼叫詳細資料會
顯示呼叫了哪個 MCP 工具，以及它傳回的內容。

## 範例

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../samples/csharp/README.md)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../samples/python/README.md)

## 其他資源

- [Visual Studio 文件](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 接下來

- 下一課： [建立 stdio 伺服器](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->