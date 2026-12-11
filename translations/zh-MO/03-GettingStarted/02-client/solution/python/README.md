# Python MCP 用戶端

本課程針對 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個會啟動本機 MCP 伺服器並與其通訊的用戶端。

## 學習內容

探索伺服器功能、讀取資源及呼叫工具。

## 先決條件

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
用戶端會啟動 `server.py` ，透過標準輸入／輸出使用 `sys.executable`，並探索
伺服器、列出工具和資源、讀取 `greeting://World`，並呼叫
`add(1, 7)`。工具結果為 `{"result": 8}`.
標準輸入／輸出表示程序透過標準輸入和輸出交換訊息；
`sys.executable` 用來識別正在執行用戶端的 Python 直譯器。

## 學習內容

`Client(..., mode="2026-07-28")` 可防止自動退回至舊版
握手 (初始協定協商交換)。固定模式會快取一項
合成探索結果：一個產生
於本機、而非從伺服器接收的值。因此，
`session.discover()` 可在不聯絡伺服器的情況下傳回。用戶端
明確使用 `send_discover("2026-07-28")`，驗證 `DiscoverResult`，並
採用傳回的結果供後續請求使用。
有型別的結果物件會公開 `.tools`, `.resources`，並且 `.resource_templates`;
它們並非單純的清單。

在儲存庫根目錄執行
[共用 Python 測試](../../../tests/python/README.md).
它們亦會從不同的工作目錄執行用戶端。

如要進行選擇性的本機程式碼查詢練習，請參閱
[透過標準輸入／輸出進行程式碼查詢](./code-lookup/README.md)。當中探討了差異
在選取資料夾、程序權限及模型資料暴露之間。

來源模式： [官方 SDK 用戶端傳輸](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
所需套件的環境。如果探索失敗，請檢查錯誤輸出，並確認
用戶端和伺服器檔案存在於此解決方案目錄中。

## 檢查你的理解

為甚麼此用戶端會明確傳送探索請求？單靠固定模式可能會
傳回快取的合成結果，而非聯絡伺服器。

## 摘要

用戶端會啟動伺服器、探索其功能，並呼叫工具。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->