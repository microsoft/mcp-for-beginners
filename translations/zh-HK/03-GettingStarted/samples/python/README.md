# Python 計算器 MCP 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 **mcp==2.3.0**.

這個選用範例配合 [你的第一個伺服器](../../01-first-server/README.md).
示範透過本機 stdio 連線提供四種算術工具；它不
需要 AI 服務或 API 金鑰。

## 你將學到的內容

執行本機計算器，並了解它如何回報無效的除法。

## 先決條件

閱讀上方的第一個伺服器課程，並使用 CPython 3.13.17 和 MCP
Python SDK。

## 設定及執行

在這個目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待從 stdin 傳入 JSON-RPC。請使用此環境的 Python 執行檔和絕對指令碼路徑，設定現代 MCP 主機。
這是正常情況：程序會等待用戶端連線，而不是顯示網頁。
按 Ctrl+C 停止程序。
按 Ctrl+C 停止程序。

## 你將學到並驗證的內容

SDK 會為 `add`, `subtract`, `multiply`、以及 `divide`.
每個結構描述都會說明工具預期的輸入。stdio 表示用戶端和
伺服器透過標準輸入和輸出通訊。
除以零會產生 `isError: true`；它並不是看似成功的字串。
此範例使用 SDK 原生的探索和中繼資料，而非會注入版本或改寫錯誤回應的自訂串流
包裝程式。

在程式碼庫根目錄中執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

查看 [共用測試矩陣](../../tests/python/README.md) ，了解線路層面的測試覆蓋範圍
和限制。 `test_calculator.py` 亦可透過 pytest 獨立執行。

## 疑難排解

如果 Python 無法匯入 `mcp`，請啟用虛擬環境，並在此範例目錄中安裝
`requirements.txt` 。如果缺少 `pytest` ，請安裝上文列出的
測試需求套件。主機應以 stdio 子程序方式啟動伺服器，而非連線至 HTTP 埠。
主機應以 stdio 子程序方式啟動伺服器，而非連線至 HTTP 埠。

程式碼模式： [官方 SDK 工具](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 檢查你是否理解

除數為零時會發生甚麼事？工具會傳回錯誤結果。

## 摘要

本機伺服器提供四種算術工具，並會拒絕除以零。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->