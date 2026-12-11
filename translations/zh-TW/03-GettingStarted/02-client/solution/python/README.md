# Python MCP 用戶端

本課程的目標版本為 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行會啟動並與本機 MCP 伺服器通訊的用戶端。

## 您將學到什麼

探索伺服器功能、讀取資源並呼叫工具。

## 先備條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定並執行

從此目錄執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
用戶端會啟動 `server.py` 並透過 stdio 使用 `sys.executable`，探索
伺服器、列出工具和資源、讀取 `greeting://World`，並呼叫
`add(1, 7)`。工具結果為 `{"result": 8}`.
Stdio 表示各程序會透過標準輸入和標準輸出交換訊息；
`sys.executable` 可識別用戶端執行時使用的 Python 解譯器。

## 你學到的內容

`Client(..., mode="2026-07-28")` 可避免自動退回使用舊版
交握 (初始的通訊協定協商交換)。固定模式會快取一個
合成的探索結果：一個在本機產生的值
而非從伺服器接收。因此，
`session.discover()` 可以不聯絡伺服器就直接傳回。用戶端
會明確使用 `send_discover("2026-07-28")`、驗證 `DiscoverResult`，並
將傳回的結果用於後續請求。
具型別的結果物件會提供 `.tools`, `.resources`和 `.resource_templates`;
；它們並非單純的清單。

從存放庫根目錄執行
[共用的 Python 測試](../../../tests/python/README.md).
這些測試也會從不同的工作目錄執行用戶端。

如需選做的本機程式碼查詢練習，請參閱
[透過 stdio 進行程式碼查詢](./code-lookup/README.md)。其中會探討
選取資料夾、程序權限和模型資料曝露之間的差異。

來源模式： [官方 SDK 用戶端傳輸](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用您安裝
相依套件的環境。若探索失敗，請檢查錯誤輸出，並確認
此解決方案目錄中有用戶端和伺服器檔案。

## 檢查您是否理解

為什麼此用戶端會傳送明確的探索請求？僅使用固定模式可能會
傳回快取的合成結果，而不聯絡伺服器。

## 摘要

用戶端會啟動伺服器、探索其功能並呼叫工具。

## 接下來

請繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->