# 低階 Python 標準輸入輸出伺服器

本課程對應至 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索一個透過標準輸入和輸出處理 MCP 工具請求的伺服器。
主機會以子程序方式啟動伺服器，並交換 JSON-RPC 訊息
(結構化請求和回應) 經由這些資料流。

## 您將學到的內容

使用低階處理常式列出工具並驗證呼叫。

## 先決條件

使用 CPython **3.13.17** 及 **mcp==2.3.0**.

## 設定及執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
伺服器會等待 stdin。使用現代 MCP 主機連線，並使用此環境的
Python 可執行檔及以下項目的絕對路徑 `server.py`.
將診斷輸出保留在 stderr：stdout 僅承載 JSON-RPC。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例值，並在分享前檢查記錄。

## 您將學到的內容

低階的 `Server` 會接收 `on_list_tools` 以及 `on_call_tool` 處理常式，
而非舊式裝飾器。它會公開 `add`, `multiply`, `get_greeting`及
`get_server_info`。與 `MCPServer`不同，低階處理常式必須驗證
參數；此範例會根據所公告的 JSON Schema 驗證每次呼叫。
此結構描述會說明預期的參數名稱和類型。
無效參數及未知工具會產生明確的錯誤結果。
例如，呼叫 `add` 並傳入 `{"a": 5, "b": 3}` 會傳回文字 `8`.

執行 [共用 Python 測試](../../../tests/python/README.md) 從
存放庫根目錄。測試會尋找實際的子程序、呼叫每項工具，並
檢查現代結果中繼資料及不支援的版本錯誤。

來源範例： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 試用伺服器

安裝共用測試需求套件後，請從存放庫
根目錄在相同的 Python 環境中執行此命令：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

所選測試應會通過。測試會啟動自己的伺服器子程序，因此
完成後，請在第一個終端機中停止伺服器。

## 疑難排解

如果匯入失敗，請啟用包含範例和共用
測試需求套件的環境。如果在 Windows 上探索逾時，請嘗試在
`PYTHONUNBUFFERED=1` 重新執行命令前，在測試終端機中設定
在 PowerShell 中，使用以下指令設定 `$env:PYTHONUNBUFFERED = "1"`.

## 檢查您是否理解

此低階處理常式必須如何處理工具參數？執行工具前，先根據
所公告的結構描述驗證參數。

## 摘要

伺服器會驗證工具輸入，並透過 stdio 交換 MCP 訊息。

## 下一步

繼續學習 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->