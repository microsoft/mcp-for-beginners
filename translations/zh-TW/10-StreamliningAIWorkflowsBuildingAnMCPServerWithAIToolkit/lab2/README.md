# 實驗 2：將瀏覽器代理程式連接至新式 MCP 工具

建立瀏覽器自動化代理程式，讓它探索工具，並使用
Playwright 瀏覽頁面；也可以選擇將工具結果傳送至 Microsoft Foundry 模型。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不含設定、下載
和雲端佈建。

## 學習目標

- 區分代理程式主機、MCP 用戶端、伺服器和模型提供者 API。
- 在不使用舊版初始化交握的情況下探索伺服器功能。
- 使用真正的無頭瀏覽器瀏覽頁面並擷取可見內容。
- 將具型別的 MCP 工具結構描述和結果轉換為模型提供者訊息。
- 限制權限、成本和工具呼叫迴圈。

## 先備條件

完成 [實驗 1](../lab1/README.md)，然後安裝 CPython **3.13.17**.
範例固定使用 MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
以及選用的 debugpy **1.8.22**. 安裝命令、兩種傳輸方式和測試
都在 [可執行的範例](code/README.md).

## 瀏覽器工具的運作方式

這個 [瀏覽器伺服器](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) 使用 Python SDK，並包裝
Playwright 的 Chromium API。Playwright 可從 Python 控制瀏覽器。伺服器的
唯一工具 `inspect_lesson_page`會透過 Playwright 請求攔截載入隨附頁面
；所有其他瀏覽器請求都會
中止。不需要帳戶、網站爬取、檔案上傳或修改真實網站。這是刻意限制範圍的
瀏覽器介面卡，並非外部 Playwright MCP 專案中所有工具的
替代品。

## 執行並檢視代理程式

1. 依照 [範例設定](code/README.md#install-and-run) 操作，並執行 `agent.py`
   而不使用 `--model`.
2. 在輸出中找出 `MCP 2026-07-28` 和 `"resultType": "complete"` 。
   結構化結果包含標題 `MCP browser lesson` 和三個
   標題： `Browser automation with MCP`, `Discover`，以及 `Inspect`.
3. 比較傳回的文字與 [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)。修改
   本機副本中的文字，重新執行代理程式，並觀察輸出如何改變。
   之後還原原始文字。

開啟 [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py)。連線會固定使用
`mode="2026-07-28"` 並傳送 `client.session.send_discover("2026-07-28")`
明確指定的值，接著驗證並採用回應。快取或合成的探索結果，不能做為伺服器確實有回應的充分證據。
SDK 會在每個請求中附上通訊協定版本和用戶端功能；
不需要初始化交握，也沒有隱含的通訊協定工作階段。
模型整合會列出工具，將每個工具

傳給提供者， `input_schema` 記錄助理工具呼叫 ID、呼叫所選工具，接著在相符的工具訊息中傳回
完整的結構化結果。未知工具和
格式錯誤的引數會明確報錯。模型迴圈最多執行八輪。
連接模型或視覺化主機

## 這條

選用的模型路徑 [會使用 Microsoft Foundry Models 的 Azure OpenAI](code/README.md#optional-microsoft-foundry-inference)
API。請提供你 `/openai/v1/` 自己的部署名稱，透過
執行。若要執行 `AZURE_OPENAI_DEPLOYMENT`，就會產生推論費用；預設執行不會。 `--model`
若要使用桌面視覺化主機，請啟動

，並在 `browser_server.py http` 新增自訂的
Streamable HTTP 伺服器。請使用 `http://127.0.0.1:3001/mcp`Inspector 2.18.0
[或支援目前通訊協定的 Toolkit 版本。不要只為了讓連線成功，就選取外部目錄中的所有工具。請確認探索結果，並只啟用這項練習需要的工具。](../inspector/README.md) 如果主機仍傳送
，就無法證明本實驗使用的是目前的
通訊協定路徑。請使用固定版本的 Python 用戶端，不要在未明說的情況下將版本降級。
由 Foundry 裝載的遠端代理程式無法存取此迴圈位址端點。

測試與思考 `initialize`在模組目錄中，使用
完整的測試命令
瀏覽器測試會在隨附的測試頁面上執行真正的 Chromium；提供者測試則會使用真正的 OpenAI SDK、具型別的 HTTP 回應，以及實際的 MCP 工具路由。

## 不會使用任何雲端認證。

說明哪個邊界能防止頁面內容變成指令、 [為何這項工具沒有任意 URL 參數，以及](../README.md#install-and-test-the-complete-module).
欄位與提供者聊天訊息有何不同。
檢查
模型會將頁面文字視為不受信任的工具資料，而

伺服器則將瀏覽限制在隨附頁面。MCP 結果描述
工具呼叫；提供者訊息則承載對話和工具回應。
`resultType`/`structuredContent` 只有模型指令並不能構成強制執行的邊界。

**如果找不到 Chromium，請在範例:** 環境中重新執行瀏覽器安裝命令。如果遇到連線或提供者錯誤，請參閱
範例疑難排解
你已探索伺服器並檢視受限的頁面。請返回
上一個課程：實驗 1

，或繼續前往
實驗 3：建置並偵錯天氣伺服器
[完成](code/README.md#troubleshooting).

安裝命令
位於 [中](../lab1/README.md)執行。
[請查看疑難排解指南。](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->