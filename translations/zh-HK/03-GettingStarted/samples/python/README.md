# Python 計算機 MCP 範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 **mcp==2.3.0**.

這個可選的範例配合 [你的第一個伺服器](../../01-first-server/README.md).
它會透過本機 stdio 連線提供四種算術工具；不
需要 AI 服務或 API 金鑰。

## 你將學到的內容

執行本機計算機，並了解它如何回報無效的除法。

## 先決條件

先閱讀上文的第一個伺服器課程，並使用 CPython 3.13.17 及 MCP
Python SDK。

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待從 stdin 接收 JSON-RPC。請使用此環境的 Python 執行檔及指令碼的絕對路徑，設定新式 MCP 主機。
此環境的 Python 執行檔及指令碼的絕對路徑。
程序等待用戶端連線，而不是顯示網頁，這是正常的。
按 Ctrl+C 停止它。

## 你會學到並驗證的內容

SDK 會為 `add`, `subtract`, `multiply`及 `divide`.
每個結構描述都會說明工具預期的輸入。Stdio 表示用戶端與
伺服器會透過標準輸入和輸出通訊。
除數為零時會產生 `isError: true`；它不是看似成功的字串。
此範例使用 SDK 原生的探索及中繼資料，而非自訂的串流
包裝程式來注入版本或改寫錯誤回應。

在儲存庫根目錄中執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

請參閱 [共用測試矩陣](../../tests/python/README.md) 以了解通訊協定涵蓋範圍
及限制。 `test_calculator.py` 亦可獨立使用 pytest 執行。

## 疑難排解

如果 Python 無法匯入 `mcp`，請啟用虛擬環境，並在此範例目錄安裝
`requirements.txt` 。如果找不到 `pytest` ，請安裝上文所示的測試需求套件。主機應以 stdio
子程序方式啟動伺服器，而不是連接至 HTTP 埠。
來源模式：

來源模式： [官方 SDK 工具](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 檢查你是否理解

除數為零時會怎樣？工具會傳回錯誤結果。

## 摘要

本機伺服器會提供四種算術工具，並拒絕除數為零的運算。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->