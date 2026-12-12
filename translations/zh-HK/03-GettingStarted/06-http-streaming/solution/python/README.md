# 透過 HTTP 串流傳送 MCP 進度

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 HTTP 伺服器和用戶端，並在工具呼叫期間回報進度。

## 你會學到甚麼

透過 Streamable HTTP 接收與要求關聯的進度通知。
這些通知屬於觸發通知的工具要求。

## 先決條件

使用 CPython **3.13.17** 及 **mcp==2.3.0**.

## 設定及執行

在這個目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
在使用相同環境的第二個終端機中執行 `python client.py`.
端點是 `http://127.0.0.1:8000/mcp`.
預期會收到遞增的進度報告 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`，然後
列出已處理的檔案名稱及訊息 `hello`.

## 你會學到甚麼

`process_files` 會模擬工作；不會從磁碟讀取檔案。
`ctx.report_progress` 會以 Server-Sent Events 形式傳送通知 (SSE) 在
HTTP POST 回應中。一般 FastAPI `/stream` 路由並非 MCP
實作，因此此處不會使用。舊有的 `welcome.html` 不會由
此範例提供服務。

伺服器是無狀態的：每個要求都會帶有自己的協定內容。它
只會繫結至 loopback (本機電腦) 並會驗證 Host 和 Origin
標頭，以限制它接受的地址和瀏覽器來源。
用戶端會使用現代探索方式和每個要求的中繼資料。它不會傳送
`initialize`、使用工作階段標頭，或開啟獨立的 GET 串流。
需要串流傳送進度時，不要啟用 `json_response=True` 。
本課程未經驗證，只適用於本機，並非供互聯網部署；在向其他使用者公開端點之前，請先繼續學習
授權課程。

執行 [共用的 Python 測試](../../../tests/python/README.md) 在
儲存庫根目錄。這些測試會驗證實際的 HTTP 進度、路由標頭、版本
錯誤，以及遭拒的 Host/和 Origin 值。

原始碼模式： [SDK 進度](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
及 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 疑難排解

如果用戶端無法連線，請檢查伺服器是否仍在第一個終端機中執行，以及連接埠 8000 是否未被佔用。如果匯入失敗，
請啟用已安裝所需套件的環境。
（空）

## 檢查你是否理解

會否 `process_files` 從磁碟讀取檔案？不會。它會模擬工作，並回報
所提供名稱的進度。

## 摘要

本機 HTTP 伺服器執行期間，用戶端會收到與要求關聯的進度。

## 下一步

繼續學習 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->