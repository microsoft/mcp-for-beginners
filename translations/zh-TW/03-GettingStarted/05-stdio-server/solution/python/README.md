# 低階 Python 標準輸入／輸出伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索透過標準輸入和輸出處理 MCP 工具請求的伺服器。
主機會以子程序的方式啟動伺服器，並交換 JSON-RPC 訊息
(結構化的請求與回應) 透過這些串流傳送。

## 你將學到什麼

使用低階處理常式列出工具並驗證呼叫。

## 先備條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定並執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待 stdin 輸入。使用此環境的下列項目連線至新版 MCP 主機：
Python 執行檔，以及 `server.py`.
絕對路徑。診斷輸出請保留在 stderr：stdout 僅承載 JSON-RPC。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例值，並在分享前檢查記錄。

## 你將學到什麼

低階的 `Server` 會接收 `on_list_tools` 和 `on_call_tool` 處理常式，
而非舊版裝飾器。它會公開 `add`, `multiply`, `get_greeting`，以及
`get_server_info`。不同於 `MCPServer`，低階處理常式必須驗證
引數；此範例會根據其宣告的 JSON Schema 驗證每次呼叫。
綱要會描述預期的引數名稱和型別。
無效的引數和未知工具會產生明確的錯誤結果。
例如，呼叫 `add` 並提供 `{"a": 5, "b": 3}` 會傳回文字 `8`.

執行 [共用的 Python 測試](../../../tests/python/README.md) ，並從
儲存庫根目錄執行。這些測試會探索實際的子程序、呼叫每個工具，並
檢查新版結果中繼資料和不支援的版本錯誤。

原始碼範例： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 試用伺服器

安裝共用測試需求套件後，請在相同的 Python 環境中，從儲存庫
根目錄執行以下指令：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

選取的測試應會通過。測試會自行啟動伺服器子程序，因此
完成後，請在第一個終端機中停止伺服器。

## 疑難排解

如果匯入失敗，請啟用包含範例和共用測試需求套件的環境。如果在 Windows 上探索逾時，請嘗試在
設定
`PYTHONUNBUFFERED=1` ，然後重新執行指令。
在 PowerShell 中，使用以下指令設定： `$env:PYTHONUNBUFFERED = "1"`.

## 確認你是否理解

這個低階處理常式必須如何處理工具引數？在執行工具前，先根據
宣告的綱要驗證引數。

## 摘要

伺服器會驗證工具輸入，並透過 stdio 交換 MCP 訊息。

## 接下來

繼續閱讀 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->