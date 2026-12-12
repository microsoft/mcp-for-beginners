# 實驗 2：將瀏覽器代理連線至新式 MCP 工具

建置瀏覽器自動化代理，讓它探索工具、使用
Playwright 導覽頁面，並可選擇將工具結果傳送至 Microsoft Foundry 模型。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不含設定、下載
和雲端佈建。

## 學習目標

- 區分代理主機、MCP 用戶端、伺服器和模型提供者 API。
- 探索伺服器功能，不使用舊版初始化交握。
- 使用真正的無頭瀏覽器瀏覽頁面並擷取可見內容。
- 將具型別的 MCP 工具結構描述和結果轉換為模型提供者訊息。
- 限制權限、成本和工具呼叫迴圈。

## 先備條件

完成 [實驗 1](../lab1/README.md)，然後安裝 CPython **3.13.17**.
範例固定使用 MCP SDK **2.3.0**, 、Playwright **1.65.2**, 、OpenAI SDK **3.59.0**,
和選用的 debugpy **1.8.22**. 安裝指令、兩種傳輸方式和測試
都在 [可執行範例](code/README.md).

## 瀏覽器工具的運作方式

此 [瀏覽器伺服器](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) 使用 Python SDK，並包裝
Playwright 的 Chromium API。Playwright 可從 Python 控制瀏覽器。
伺服器唯一的工具 `inspect_lesson_page`會透過 Playwright 請求攔截載入隨附頁面
；其他所有瀏覽器請求都會
中止。不需要帳戶、網站爬取、檔案上傳或修改真實網站。
這是一個刻意限制範圍的瀏覽器介接器，並非
外部 Playwright MCP 專案中所有工具的替代品。

## 執行並檢視代理

1. 依照 [範例設定](code/README.md#install-and-run) 操作，並執行 `agent.py`
   （不含 `--model`.
2. 在輸出中找到 `MCP 2026-07-28` 和 `"resultType": "complete"` 。
   結構化結果的標題為 `MCP browser lesson` ，並有三個
   標題： `Browser automation with MCP`, `Discover`、以及 `Inspect`.
3. 將傳回的文字與 [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)比較。修改
   本機副本中的文字，重新執行代理，並觀察輸出的變化。
   之後還原原始文字。

開啟 [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py)。連線會固定使用
`mode="2026-07-28"` 並明確傳送 `client.session.send_discover("2026-07-28")`
，接著驗證並採用回應。快取或合成的探索結果，
不足以證明伺服器有回應。
SDK 會為每個請求標記通訊協定版本和用戶端功能；
不會進行初始化交握，也沒有隱含的通訊協定工作階段。

模型整合會列出工具，將每個工具 `input_schema` 傳給提供者，
記錄助理工具呼叫 ID、呼叫所選工具，然後在相符的工具訊息中傳回
完整的結構化結果。未知工具和格式錯誤的引數會明確報錯。
最多進行八輪模型互動，以限制迴圈。

## 連線至模型或視覺化主機

此 [選用的模型路徑](code/README.md#optional-microsoft-foundry-inference)
使用 Microsoft Foundry Models 中的 Azure OpenAI `/openai/v1/` API。請提供
你自己的部署名稱，透過 `AZURE_OPENAI_DEPLOYMENT`執行。使用 `--model`
會產生推論費用；預設執行不會。

若要使用桌面視覺化主機，請啟動 `browser_server.py http` 並新增自訂的
Streamable HTTP 伺服器，網址為 `http://127.0.0.1:3001/mcp`。請使用
[Inspector 2.18.0](../inspector/README.md) 或支援
目前通訊協定的 Toolkit 版本。不要為了建立連線，就選取外部目錄中的所有工具。
請確認探索結果，並只啟用本練習所需的工具。
。

如果主機仍傳送 `initialize`，就不能證明本實驗使用的是目前的
通訊協定路徑。請使用固定版本的 Python 用戶端，不要默默降級。
由 Foundry 託管的遠端代理無法存取此迴路端點。

## 測試與反思

在模組目錄中，使用 [完整的測試指令](../README.md#install-and-test-the-complete-module).
瀏覽器測試會在隨附的測試頁面上執行真正的 Chromium；提供者測試
會使用具型別 HTTP 回應的實際 OpenAI SDK，以及真正的 MCP 工具路由。
不會使用雲端認證。

說明哪個界線可防止頁面內容變成指令、
為什麼這個工具沒有任意 URL 參數，以及
`resultType`/`structuredContent` 欄位與提供者聊天訊息有何不同。

**檢查:** 模型會將頁面文字視為不受信任的工具資料，而
伺服器則將導覽範圍限制在隨附頁面。MCP 結果描述
工具呼叫；提供者訊息則承載對話和工具回應。
僅靠模型指令無法構成強制執行的界線。

如果找不到 Chromium，請在範例環境中重新執行瀏覽器安裝指令。
如果發生連線或提供者錯誤，請參閱
[範例疑難排解](code/README.md#troubleshooting).

你已探索伺服器並檢視受限範圍的頁面。返回
至 [上一課：實驗 1](../lab1/README.md)，或繼續前往
[實驗 3：建置並除錯天氣伺服器](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->