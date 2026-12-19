# 低階 Python stdio 伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索一個透過標準輸入和輸出處理 MCP 工具請求的伺服器。
主機會將伺服器作為子程序啟動，並交換 JSON-RPC 訊息
(結構化請求和回應) 經由這些串流。

## 你將學到的內容

使用低階處理常式列出工具並驗證呼叫。

## 先決條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定及執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下命令啟用 `source .venv/bin/activate`.
伺服器會等待 stdin 輸入。使用此環境的
Python 執行檔和以下絕對路徑，連接現代 MCP 主機 `server.py`.
將診斷輸出保留在 stderr：stdout 只承載 JSON-RPC。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例值，並在分享前檢視記錄。

## 你將學到的內容

低階 `Server` 接收 `on_list_tools` 和 `on_call_tool` 處理常式，
而非舊式裝飾器。它會公開 `add`, `multiply`, `get_greeting`，以及
`get_server_info`。 `MCPServer`，低階處理常式必須驗證
引數；此範例會根據工具所公布的 JSON Schema 驗證每次呼叫。
該結構描述會說明預期的引數名稱和類型。
無效的引數和未知工具會產生明確的錯誤結果。
例如，呼叫 `add` 並提供 `{"a": 5, "b": 3}` 會傳回文字 `8`.

執行 [共用 Python 測試](../../../tests/python/README.md) ，並在
儲存庫根目錄中。測試會尋找實際的子程序、呼叫每個工具，並
檢查現代結果中繼資料和不支援版本的錯誤。

來源模式： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 試用伺服器

安裝共用測試所需項目後，請在儲存庫
根目錄中，使用相同的 Python 環境執行以下命令：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

所選測試應會通過。測試會自行啟動伺服器子程序，因此
完成後，請在第一個終端機停止伺服器。

## 疑難排解

如果匯入失敗，請啟用包含範例和共用
測試所需項目的環境。如果 Windows 上的探索程序逾時，請嘗試在
`PYTHONUNBUFFERED=1` 測試終端機中設定，然後重新執行命令。
在 PowerShell 中，使用以下命令設定： `$env:PYTHONUNBUFFERED = "1"`.

## 檢查你是否理解

此低階處理常式必須如何處理工具引數？在執行工具之前，先根據
公布的結構描述驗證引數。

## 摘要

伺服器會驗證工具輸入，並透過 stdio 交換 MCP 訊息。

## 下一步

繼續了解 [可串流 HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->