# Python 計算機 MCP 範例

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 **mcp==2.3.0**.

此可選範例配合 [您的第一個伺服器](../../01-first-server/README.md).
此範例透過本機 stdio 連線提供四個算術工具；它不
需要 AI 服務或 API 金鑰。

## 您將學到什麼

在本機執行計算機，並了解它如何回報無效的除法。

## 先決條件

重溫上文的第一個伺服器課程，並使用 CPython 3.13.17 與 MCP
Python SDK。

## 設定及執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
伺服器會等候從 stdin 接收 JSON-RPC。請使用此環境的 Python 執行檔及絕對指令碼路徑，設定現代 MCP 主機。
使用此環境的 Python 執行檔及絕對指令碼路徑。
程序等候用戶端連線，而不是顯示網頁，這是正常情況。
按 Ctrl+C 停止。

## 學習及驗證內容

SDK 會為以下項目產生結構描述： `add`, `subtract`, `multiply`，以及 `divide`.
每個結構描述都會說明工具預期的輸入內容。Stdio 表示用戶端與
伺服器透過標準輸入及輸出進行通訊。
除以零會產生 `isError: true`；它並不是看似成功的字串。
此範例使用 SDK 原生的探索及中繼資料功能，而非會注入版本資訊或改寫錯誤回應的自訂串流
包裝程式。

在儲存庫根目錄中：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

請參閱 [共用測試矩陣](../../tests/python/README.md) 以了解線路層面的測試覆蓋範圍
及限制。 `test_calculator.py` 亦可獨立使用 pytest 執行。

## 疑難排解

如果 Python 無法匯入 `mcp`，請啟用虛擬環境，並從此範例目錄安裝
`requirements.txt` 。如果 `pytest` 不存在，請安裝上文所示的測試需求套件。主機應以 stdio 子程序的方式啟動伺服器，
而不是連接至 HTTP 連接埠。
而不是連接至 HTTP 連接埠。

原始碼模式： [官方 SDK 工具](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 檢查您是否理解

除數為零時會怎樣？工具會傳回錯誤結果。

## 摘要

本機伺服器提供四個算術工具，並會拒絕除以零。

## 下一步

繼續學習 [您的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->