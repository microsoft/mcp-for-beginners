# 透過 HTTP 串流傳送 MCP 進度

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 HTTP 伺服器和用戶端，在工具呼叫期間回報進度。

## 你將學到甚麼

透過 Streamable HTTP 接收以請求為範圍的進度通知。
這些通知屬於觸發它們的工具請求。

## 先決條件

使用 CPython **3.13.17** 及 **mcp==2.3.0**.

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
在使用相同環境的第二個終端機中，執行 `python client.py`.
端點為 `http://127.0.0.1:8000/mcp`.
預期會收到逐步增加的進度報告 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`，接着是
已處理的檔案名稱及訊息 `hello`.

## 學習內容

`process_files` 會模擬工作；不會從磁碟讀取檔案。
`ctx.report_progress` 會以伺服器傳送事件 (SSE) 格式傳送通知，並將通知放在
HTTP POST 回應中。一般的 FastAPI `/stream` 路由並非 MCP
實作，這裡不會使用。舊版 `welcome.html` 不會由
此範例提供。

伺服器為無狀態：每個請求都會攜帶自己的通訊協定內容。它
只會綁定至迴路位址 (本機電腦) 並驗證 Host 和 Origin
標頭，以限制其接受的位址及瀏覽器來源。
用戶端使用現代化探索和每個請求的中繼資料。它不會傳送
`initialize`，使用工作階段標頭，或開啟獨立的 GET 串流。
如需串流進度，請勿啟用 `json_response=True` 。
這個未經驗證的本機課程並非供部署至互聯網；在向其他用戶公開端點前，請先繼續閱讀
授權課程。

請執行 [共用 Python 測試](../../../tests/python/README.md) ，並從
儲存庫根目錄執行。測試會驗證實際的 HTTP 進度、路由標頭、版本錯誤，以及遭拒的 Host
和/Origin 值。

來源模式： [SDK 進度](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
及 [可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 疑難排解

如果用戶端無法連線，請檢查第一個終端機中的伺服器是否仍在執行
，以及 8000 連接埠是否已被佔用。如果匯入失敗，請
啟用已安裝所需套件的環境。

## 檢查你是否理解

是否 `process_files` 會從磁碟讀取檔案？不會。它會模擬工作，並回報
所提供名稱的進度。

## 摘要

本機 HTTP 伺服器執行期間，用戶端會收到與請求關聯的進度。

## 下一步

繼續閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->