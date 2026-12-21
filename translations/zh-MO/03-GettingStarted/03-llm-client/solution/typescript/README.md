# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此用戶端使用大型語言模型 (LLM) （由供應商提供）：它會列出
MCP 伺服器的工具，將它們傳遞給模型，並呼叫模型選取的工具。

## 您將學到的內容

將 MCP 工具定義傳遞給模型，並執行模型選取的工具。

## 先決條件

您需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，以及在
Microsoft Foundry (Azure OpenAI)。請使用受支援的 Node.js LTS 版本。
請在此目錄中執行以下命令。供應商請求可能會產生費用。

## -1- 安裝相依套件

```bash
npm ci
```

## -2- 設定 Microsoft Foundry

如要進行離線檢查，請執行 `npm test`。此命令會建置範例、模擬模型
端點（在 localhost 上），並測試核准及非互動式拒絕。這
不會驗證實際的 Microsoft Foundry 部署。

在 Microsoft Foundry 中部署現用模型，例如 `gpt-5.1` ，然後設定：

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

在 PowerShell 中，使用以下命令設定相同值：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

請將佔位符替換為您自己的值。 `AZURE_OPENAI_DEPLOYMENT` 是
部署名稱，可能與模型名稱不同。請勿提交金鑰。
供應商會接收提示和工具描述。請使用非敏感
範例，並查閱供應商的資料處理政策。

## -3- 建置範例

```bash
npm run build
```

## -4- 執行用戶端

```sh
npm run client
```

用戶端會啟動伺服器 (`build/index.js`) 透過標準輸入和
輸出 (stdio) ，並在完成後退出。您應該會看到類似以下的結果：
如果模型選取了工具，請檢查其名稱和引數，然後輸入 `y` 以
核准。拒絕操作或非互動式輸入會導致安全拒絕。模型也可能
不選取工具便直接回應。

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

此範例會列印工具結果；它不會將結果傳回
模型以產生最終答案。記錄中包含工具引數和結果，因此請使用
非敏感輸入，並在分享記錄前先行檢查。

## 疑難排解

如果用戶端提示 `AZURE_OPENAI_ENDPOINT` 和
`AZURE_OPENAI_API_KEY` 均為必填，請在執行用戶端的終端機中設定兩者。若找不到部署，請檢查端點及
是否與您的 Foundry 部署相符。
`AZURE_OPENAI_DEPLOYMENT` 與您的 Foundry 部署進行核對。

## 檢查您是否理解

離線測試能否證明您的 Foundry 部署正常運作？不能。它會模擬
模型端點，而且不會檢查雲端授權。

## 摘要

模型會選取工具，MCP 用戶端則會執行該工具。

## 下一步

接着閱讀 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->