# 低階 Python stdio 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索一個透過標準輸入和輸出處理 MCP 工具要求的伺服器。
主機會以子程序方式啟動伺服器，並交換 JSON-RPC 訊息
(結構化要求和回應) 透過這些資料流傳送。

## 你將學到的內容

使用低階處理常式列出工具並驗證呼叫。

## 先決條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待 stdin 輸入。使用此環境的
Python 可執行檔及 `server.py`.
絕對路徑連線至現代 MCP 主機。診斷輸出請保留在 stderr：stdout 只會傳送 JSON-RPC。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例值，並在分享記錄前先行檢查。

## 你會學到的內容

低階 `Server` 會接收 `on_list_tools` 及 `on_call_tool` 處理常式，
而非舊版裝飾器。它會公開 `add`, `multiply`, `get_greeting`，以及
`get_server_info`。有別於 `MCPServer`，低階處理常式必須驗證
引數；此範例會根據已公布的 JSON Schema 驗證每項呼叫。
綱要會描述預期的引數名稱和類型。
無效引數和未知工具會產生明確的錯誤結果。
例如，呼叫 `add` 並傳入 `{"a": 5, "b": 3}` 會傳回文字 `8`.

從 [共用 Python 測試](../../../tests/python/README.md) 執行。請在
存放庫根目錄執行。測試會探索實際的子程序、呼叫每項工具，並
檢查現代結果中繼資料及不支援版本錯誤。

原始碼模式： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 試用伺服器

安裝共用測試需求套件後，請在存放庫
根目錄中，於相同的 Python 環境執行以下指令：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

所選測試應會通過。測試會自行啟動伺服器子程序，因此
完成後，請在第一個終端機停止伺服器。

## 疑難排解

如果匯入失敗，請啟用包含範例和共用
測試需求套件的環境。如果在 Windows 上探索逾時，請嘗試在重新執行指令前設定
`PYTHONUNBUFFERED=1` 在測試終端機中。
在 PowerShell 中，使用以下指令設定： `$env:PYTHONUNBUFFERED = "1"`.

## 檢查你是否理解

這個低階處理常式必須如何處理工具引數？執行工具前，先根據
已公布的綱要驗證引數。

## 摘要

伺服器會驗證工具輸入，並透過 stdio 交換 MCP 訊息。

## 下一步

繼續了解 [可串流 HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->