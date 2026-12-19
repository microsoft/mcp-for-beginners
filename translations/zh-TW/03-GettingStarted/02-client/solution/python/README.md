# Python MCP 用戶端

本課程的目標版本為 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行會啟動本機 MCP 伺服器並與其通訊的用戶端。

## 你將學到什麼

探索伺服器功能、讀取資源，並呼叫工具。

## 先備條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
用戶端會透過 `server.py` stdio，並使用 `sys.executable`啟動伺服器、探索
伺服器、列出工具和資源、讀取 `greeting://World`，並呼叫
`add(1, 7)`。工具結果為 `{"result": 8}`.
Stdio 是指程序透過標準輸入和標準輸出交換訊息；
`sys.executable` 會識別執行用戶端的 Python 直譯器。

## 你會學到什麼

`Client(..., mode="2026-07-28")` 可避免自動退回使用舊版
交握 (初始的通訊協定協商交換)。固定版本模式會快取一個
合成的探索結果：一個產生於
本機而非從伺服器接收的值。因此，
`session.discover()` 可以不聯絡伺服器便傳回結果。用戶端
明確使用 `send_discover("2026-07-28")`，驗證 `DiscoverResult`，並
採用傳回的結果供後續請求使用。
具型別的結果物件會公開 `.tools`, `.resources`，而且 `.resource_templates`;
它們不是單純的清單。

在儲存庫根目錄中，執行
[共用的 Python 測試](../../../tests/python/README.md).
這些測試也會從不同的工作目錄執行用戶端。

如需選用的本機程式碼查詢練習，請參閱
[透過 stdio 查詢程式碼](./code-lookup/README.md)。這項練習探討以下項目的差異：
選取資料夾、程序權限，以及模型資料的暴露程度。

來源模式： [官方 SDK 用戶端傳輸方式](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
需求項目的環境。如果探索失敗，請檢查錯誤輸出，並確認
用戶端和伺服器檔案都位於此解決方案目錄中。

## 檢查你是否理解

為什麼這個用戶端會傳送明確的探索請求？單靠固定版本模式，可能會
傳回快取的合成結果，而不聯絡伺服器。

## 摘要

用戶端會啟動伺服器、探索其功能，並呼叫工具。

## 接下來

接著閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->