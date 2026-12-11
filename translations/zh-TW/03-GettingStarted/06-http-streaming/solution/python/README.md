# 透過 HTTP 串流傳送 MCP 進度

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 HTTP 伺服器和用戶端，在工具呼叫期間回報進度。

## 您將學到

透過 Streamable HTTP 接收限定於個別請求的進度通知。
這些通知屬於觸發通知的工具請求。

## 先備條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
在使用相同環境的第二個終端機中，執行 `python client.py`.
端點位於 `http://127.0.0.1:8000/mcp`.
預期會收到逐漸增加的進度回報 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`，接著
會列出已處理的檔案名稱和訊息 `hello`.

## 您學到的內容

`process_files` 會模擬工作；不會從磁碟讀取檔案。
`ctx.report_progress` 會以伺服器傳送事件 (SSE) 格式傳送通知，並包含在
HTTP POST 回應中。一般的 FastAPI `/stream` 路由並非 MCP
實作，因此此處不會使用。舊的 `welcome.html` 不會由
此範例提供服務。

伺服器採無狀態設計：每個請求都會攜帶自己的通訊協定內容。它
僅繫結至迴路介面 (（本機）) 並驗證 Host 和 Origin
標頭，以限制它接受的位址和瀏覽器來源。
用戶端使用現代探索方式和每個請求的中繼資料。它不會傳送
`initialize`、使用工作階段標頭，或開啟獨立的 GET 串流。
需要串流進度時，請勿啟用 `json_response=True` 。
本課程未經驗證且僅供本機使用，並非供網際網路部署；若要向其他使用者公開端點，請先繼續學習
授權課程。

從 [共用 Python 測試](../../../tests/python/README.md) 開始執行，位置在
儲存庫根目錄。測試會驗證實際的 HTTP 進度、路由標頭、版本
錯誤，以及遭拒的 Host/和 Origin 值。

原始碼範例： [SDK 進度](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
和 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 疑難排解

如果用戶端無法連線，請確認伺服器仍在
第一個終端機中執行，而且連接埠 8000 尚未被使用。如果匯入失敗，
請啟用安裝需求套件的環境。

## 檢查您是否理解

會 `process_files` 從磁碟讀取檔案嗎？不會。它會模擬工作，並回報所提供名稱的
進度。

## 摘要

本機 HTTP 伺服器執行期間，用戶端會收到限定於個別請求的進度。

## 接下來

繼續學習 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->