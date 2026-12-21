# Python 計算機 MCP 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 與 **mcp==2.3.0**.

這個選用範例搭配 [您的第一個伺服器](../../01-first-server/README.md).
它透過本機 stdio 連線提供四種算術工具；不會
需要 AI 服務或 API 金鑰。

## 您將學到什麼

執行本機計算機，並了解它如何回報無效的除法。

## 先決條件

請先閱讀上方的第一個伺服器課程，並使用 CPython 3.13.17 與 MCP
Python SDK。

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
伺服器會在 stdin 上等待 JSON-RPC。請將現代 MCP 主機設定為使用
此環境的 Python 執行檔和指令碼的絕對路徑。
程序等待用戶端連線而非顯示網頁，這是正常的。
按 Ctrl+C 停止。

## 您將學習並驗證

SDK 會為 `add`, `subtract`, `multiply`，以及 `divide`.
每個結構描述都說明工具預期的輸入。stdio 表示用戶端與
伺服器透過標準輸入和輸出進行通訊。
除以零會產生 `isError: true`；它不是看似成功的字串。
此範例使用 SDK 原生的探索與中繼資料，而非自訂串流
包裝器來注入版本或改寫錯誤回應。

從儲存庫根目錄執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

請參閱 [共用測試矩陣](../../tests/python/README.md) 以了解線路層涵蓋範圍
和限制。 `test_calculator.py` 也可以獨立使用 pytest 執行。

## 疑難排解

如果 Python 無法匯入 `mcp`，請啟用虛擬環境並安裝
`requirements.txt` 如果缺少 `pytest` ，請安裝
上方所示的測試需求套件。主機應以 stdio
子程序方式啟動伺服器，而非連線至 HTTP 連接埠。

原始碼模式： [官方 SDK 工具](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 確認您是否理解

除數為零時會發生什麼事？工具會傳回錯誤結果。

## 摘要

本機伺服器提供四種算術工具，並拒絕除以零。

## 接下來

繼續閱讀 [您的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->