# Python MCP 用戶端

本課針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個會啟動本機 MCP 伺服器並與之通訊的用戶端。

## 你將學到的內容

探索伺服器功能、讀取資源並呼叫工具。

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

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
用戶端會啟動 `server.py` 並透過 stdio 使用 `sys.executable`，探索
伺服器、列出工具及資源、讀取 `greeting://World`，並呼叫
`add(1, 7)`。工具結果為 `{"result": 8}`.
Stdio 即各程序透過標準輸入及輸出交換訊息；
`sys.executable` 識別執行用戶端的 Python 解譯器。

## 你將學到的內容

`Client(..., mode="2026-07-28")` 可防止自動回退至舊版
握手 (（初始的協定協商交換）)。固定模式會快取一個
合成的探索結果：一個產生於
本機而非從伺服器接收的值。因此，
`session.discover()` 可在不聯絡伺服器的情況下返回。用戶端
會明確使用 `send_discover("2026-07-28")`、驗證 `DiscoverResult`，並
採用返回的結果供後續請求使用。
具型別的結果物件會提供 `.tools`, `.resources`，而 `.resource_templates`;
它們並非單純的清單。

從儲存庫根目錄執行
[共用的 Python 測試](../../../tests/python/README.md).
這些測試亦會從不同的工作目錄執行用戶端。

如要進行可選的本機程式碼查找練習，請參閱
[透過 stdio 查找程式碼](./code-lookup/README.md)。它探討以下差異
：選取資料夾、程序權限與模型資料暴露。

來源模式： [官方 SDK 用戶端傳輸方式](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
所需套件的環境。如果探索失敗，請檢查錯誤輸出，並確認
用戶端及伺服器檔案存在於此解決方案目錄中。

## 檢查你是否理解

為何此用戶端會傳送明確的探索請求？單靠固定模式可能會
返回快取的合成結果，而不會聯絡伺服器。

## 摘要

用戶端會啟動伺服器、探索其功能並呼叫工具。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->