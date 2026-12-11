# 實驗 2：將瀏覽器代理連接至新一代 MCP 工具

建立一個瀏覽器自動化代理，探索工具，並使用
Playwright 操控頁面，亦可選擇將工具結果傳送至 Microsoft Foundry 模型。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載
及雲端資源佈建。

## 學習目標

- 辨別代理主機、MCP 用戶端、伺服器及模型供應商 API。
- 無需使用舊式初始化握手即可探索伺服器功能。
- 使用真正的無頭瀏覽器瀏覽頁面並擷取可見內容。
- 將具型別的 MCP 工具結構描述及結果轉換為模型供應商訊息。
- 限制權限、成本及工具呼叫迴圈。

## 先備條件

完成 [實驗 1](../lab1/README.md)，然後安裝 CPython **3.13.17**.
範例固定使用 MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
及可選的 debugpy **1.8.22**. 安裝指令、兩種傳輸方式及測試
載於 [可執行範例](code/README.md).

## 瀏覽器工具的運作方式

這個 [瀏覽器伺服器](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) 使用 Python SDK，並包裝
Playwright 的 Chromium API。Playwright 可透過 Python 操控瀏覽器。伺服器的
唯一工具 `inspect_lesson_page`會透過 Playwright 的請求攔截載入隨附頁面
；其他所有瀏覽器請求都會
中止。無需帳戶、網站爬取、檔案上載或修改真實網站。
這是一個刻意限制範圍的瀏覽器介接器，並非外部 Playwright MCP 專案中
所有工具的替代品。

## 執行並檢視代理

1. 按照 [範例設定](code/README.md#install-and-run) 並執行 `agent.py`
   而不加上 `--model`.
2. 在輸出中找出 `MCP 2026-07-28` 和 `"resultType": "complete"` 。
   結構化結果的標題是 `MCP browser lesson` ，並有三個
   標題： `Browser automation with MCP`, `Discover`，以及 `Inspect`.
3. 將傳回的文字與 [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)比較。修改
   本機副本中的文字，重新執行代理，並留意輸出如何改變。
   之後還原原本的文字。

開啟 [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py)。連線會固定使用
`mode="2026-07-28"` ，並明確傳送 `client.session.send_discover("2026-07-28")`
，然後驗證並採用回應。快取或合成的探索結果，並不足以證明伺服器確實有回應。
SDK 會為每個請求加上通訊協定版本及用戶端功能；
不會進行初始化握手，亦不會建立隱含的通訊協定工作階段。
模型整合會列出工具，並將每個工具

傳送至供應商， `input_schema` 記錄助理工具呼叫 ID、呼叫選取的工具，然後在相符的工具訊息中
傳回完整的結構化結果。未知工具及
格式錯誤的引數都會明確報錯。最多執行八輪模型呼叫，以限制迴圈。
連接模型或視覺化主機

## 連接模型或視覺化主機

這條 [可選的模型路徑](code/README.md#optional-microsoft-foundry-inference)
會使用 Microsoft Foundry Models 中的 Azure OpenAI `/openai/v1/` API。透過
提供你自己的部署名稱 `AZURE_OPENAI_DEPLOYMENT`執行。使用 `--model`
即表示選擇承擔推論費用；預設執行不會產生費用。

如要使用桌面視覺化主機，請啟動 `browser_server.py http` 並新增自訂的
Streamable HTTP 伺服器，網址為 `http://127.0.0.1:3001/mcp`。使用
[Inspector 2.18.0](../inspector/README.md) 或支援現行通訊協定的 Toolkit 版本。不要為了連線成功，就從外部目錄
中選取所有工具。請確認探索結果，並只啟用本練習所需的工具。
請確認探索結果，並只啟用本練習所需的工具。
請確認探索結果，並只啟用本練習所需的工具。

如果主機仍然傳送 `initialize`，就不能證明此實驗使用了現行
通訊協定路徑。請使用固定版本的 Python 用戶端，而不要在未察覺的情況下退回舊版本。
由 Foundry 託管的遠端代理無法存取這個迴圈介面端點。

## 測試與反思

在模組目錄中，使用 [完整測試指令](../README.md#install-and-test-the-complete-module).
瀏覽器測試會在隨附的測試頁面上執行真正的 Chromium；供應商測試
則會使用真正的 OpenAI SDK、具型別的 HTTP 回應及實際的 MCP 工具路由。
不會使用任何雲端認證資料。

說明哪個邊界可防止頁面內容變成指示、
為何此工具沒有任意 URL 參數，以及
`resultType`/`structuredContent` 欄位與供應商聊天訊息有何不同。

**檢查答案:** 模型會將頁面文字視為不可信的工具資料，而
伺服器則將導覽限制在隨附頁面。MCP 結果描述
工具呼叫；供應商訊息則承載對話及工具回應。
單靠模型指示並不能構成強制執行邊界。

如果缺少 Chromium，請在範例
環境中重新執行瀏覽器安裝指令。如遇連線或供應商錯誤，請參閱
[範例疑難排解](code/README.md#troubleshooting).

你已探索伺服器並檢視受限範圍內的頁面。返回
上一課： [實驗 1](../lab1/README.md)，或繼續前往
[實驗 3：建立及偵錯天氣伺服器](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->