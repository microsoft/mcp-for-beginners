# Python MCP 用戶端

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個會啟動本機 MCP 伺服器並與之通訊的用戶端。

## 你將學到的內容

探索伺服器功能、讀取資源，以及呼叫工具。

## 先決條件

使用 CPython **3.13.17** 及 **mcp==2.3.0**.

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用以下指令啟動 `source .venv/bin/activate`.
用戶端會透過 `server.py` 以 stdio 通訊，並 `sys.executable`，探索
伺服器、列出工具和資源、讀取 `greeting://World`，以及呼叫
`add(1, 7)`。工具結果為 `{"result": 8}`.
Stdio 表示程序透過標準輸入和輸出交換訊息；
`sys.executable` 會識別執行用戶端的 Python 解譯器。

## 你會學到的內容

`Client(..., mode="2026-07-28")` 可避免自動退回使用舊版
握手 (初始的協定協商交換)。固定模式會快取一個
模擬探索結果：一個產生於
本機而非從伺服器接收的值。因此，
`session.discover()` 可在不聯絡伺服器的情況下傳回結果。用戶端
會明確使用 `send_discover("2026-07-28")`，驗證 `DiscoverResult`，並
採用傳回的結果，以供之後的請求使用。
具型別的結果物件會提供 `.tools`, `.resources`，以及 `.resource_templates`;
；它們並非單純的清單。

在存放庫根目錄中，執行
[共用的 Python 測試](../../../tests/python/README.md).
這些測試亦會從不同的工作目錄執行用戶端。

如要進行可選的本機程式碼查詢練習，請參閱
[透過 stdio 查詢程式碼](./code-lookup/README.md)。這會探討以下差異：
選擇資料夾、程序權限，以及模型資料的暴露程度。

來源模式： [官方 SDK 用戶端傳輸方式](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟動安裝了
所需套件的環境。如果探索失敗，請檢查錯誤輸出，並確認
此解決方案目錄中存在用戶端和伺服器檔案。

## 檢查你是否理解

為甚麼此用戶端會傳送明確的探索請求？單靠固定模式可能會
傳回快取的模擬結果，而不會聯絡伺服器。

## 摘要

用戶端會啟動伺服器、探索其功能，並呼叫工具。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->