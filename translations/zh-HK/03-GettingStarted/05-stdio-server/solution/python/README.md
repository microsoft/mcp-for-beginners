# 低階 Python stdio 伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索一個透過標準輸入和輸出處理 MCP 工具請求的伺服器。
主機會以子程序啟動伺服器，並交換 JSON-RPC 訊息
(結構化的請求和回應) 透過這些串流。

## 你會學到甚麼

使用低階處理常式列出工具並驗證呼叫。

## 前置條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定及執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待 stdin。請使用此環境的
Python 執行檔和伺服器檔案的絕對路徑連接至 `server.py`.
診斷輸出請保留在 stderr：stdout 只會承載 JSON-RPC。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例值，並在分享記錄前先檢查。

## 你會學到甚麼

低階 `Server` 會接收 `on_list_tools` 及 `on_call_tool` 處理常式，
而非舊式裝飾器。它會公開 `add`, `multiply`, `get_greeting`，以及
`get_server_info`。有別於 `MCPServer`，低階處理常式必須驗證
引數；此範例會根據其所宣告的 JSON Schema，驗證每次呼叫。
結構描述會說明預期的引數名稱和類型。
無效的引數和未知工具都會產生明確的錯誤結果。
例如，呼叫 `add` 並傳入 `{"a": 5, "b": 3}` 會傳回文字 `8`.

執行 [共用 Python 測試](../../../tests/python/README.md) （位於
儲存庫根目錄）。測試會找到實際的子程序、呼叫每個工具，並
檢查現代結果中繼資料及不支援版本時的錯誤。

原始碼模式： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 試用伺服器

安裝共用測試相依項目後，請在儲存庫的
根目錄中，於相同的 Python 環境執行：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

所選測試應該會通過。測試會啟動自己的伺服器子程序，所以
完成後，請在第一個終端機中停止伺服器。

## 疑難排解

如果匯入失敗，請啟用包含範例及共用測試相依項目的環境。如果在 Windows 上探索逾時，請嘗試設定
並在重新執行指令前，在測試終端機中設定它。
`PYTHONUNBUFFERED=1` 在 PowerShell 中，使用以下指令設定
檢查你是否理解 `$env:PYTHONUNBUFFERED = "1"`.

## 這個低階處理常式必須如何處理工具引數？在執行工具前，須根據

所宣告的結構描述驗證引數。
摘要

## 伺服器會驗證工具輸入，並透過 stdio 交換 MCP 訊息。

下一步

## 繼續了解

可串流 HTTP [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->