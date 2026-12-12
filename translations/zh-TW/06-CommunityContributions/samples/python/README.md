# 本機 CSV 貢獻範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–90 分鐘，不含設定及
相依套件下載時間。

這個由課程編寫的伺服器使用官方 Python SDK，示範一個實用的貢獻範例，不需要資料庫、模型、API 金鑰或網路服務。
它使用
它使用 `mcp==2.3.0` 和 CPython `3.13.17`。SDK 要求的最低 Python 版本
為 3.10；此範例尚未在其他執行環境中完整驗證。

## 你將進行的操作

執行一個用戶端，啟動本機伺服器、探索其工具，並要求它
摘要、篩選及轉換 CSV (逗號分隔值) 文字。接著變更
用戶端的篩選條件並預測結果。你需要具備基本的 Python、JSON、
終端機及 MCP 工具呼叫知識，可參考
[社群課程](../../README.md).

你需要此儲存庫的本機副本、CPython `3.13.17`、終端機
以及網路存取權，以便安裝固定版本的套件。不需要帳戶或 API 金鑰。
請使用合成資料：不要將個人或機密 CSV 資料放入
範例程式碼、公開議題或記錄中。

## 設定並執行

在儲存庫根目錄中，進入範例目錄並建立隔離的
Python 環境。安裝套件需要網路存取權；執行範例則不需要。
在 Windows PowerShell 中，使用已選取的 CPython，執行

在 Windows PowerShell 中，使用已選取的 CPython，執行 `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

在 macOS 或 Linux 上：

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

繼續之前請先確認版本輸出。測試和用戶端已在
Linux 上搭配 CPython `3.13.17`執行。macOS 和 Windows 上全新建立虛擬環境的確切步驟，以及
CPython `3.13.17` 的使用情況 <strong>未經驗證</strong> ，因為尚未
實際執行。在 Windows 上搭配 CPython `3.13.14`時，曾間歇性發生探索和
關閉逾時；這不一定表示設定有誤。
若只要執行程式，請改為安裝 `requirements.txt` ；測試指令
則需要 `requirements-test.txt`.

用戶端會啟動 `csv_server.py` 並使用相同的直譯器，傳送實際的
`server/discover`、檢查並採用其結果、列出工具，並呼叫全部
三項操作。它固定使用新版修訂版；不會回退到舊版初始化交握流程。
失敗會向上傳遞，而不會被當成成功結果列印。伺服器只會將協定訊息寫入標準輸出；
SDK 診斷訊息則寫入標準錯誤。
SDK 診斷訊息則寫入標準錯誤。

JSON 輸出包含 `protocol: "2026-07-28"`、名為
`csv_processor`的工具、包含 `rowCount: 2`的摘要、篩選出
紐約的 Grace，以及兩筆轉換後的記錄。 `supported_versions` 是伺服器實際
公布的清單，而不是硬編碼預期它只支援一個修訂版。
公布的清單，而不是硬編碼預期它只支援一個修訂版。

## 嘗試不同的篩選條件

1. 在文字編輯器中開啟 `client.py` 。找到 `filter_value="York"` 並將
   `York` 改為 `London`。儲存檔案。
2. 在範例目錄中，使用相同的直譯器重新執行用戶端：
   `.\.venv\Scripts\python.exe client.py` 在 PowerShell 中執行
   `.venv/bin/python client.py` 在 macOS/Linux 上執行。
3. 在 `results.filter`中，預期 `filteredRowCount` 會是 `1` ，而且 `data` 會
   包含位於倫敦的 Ada，而不是位於紐約的 Grace。摘要和
   轉換結果仍會包含兩筆記錄。
4. 將 `London` 改回 `York` 並儲存。重新執行用戶端和測試，以
   還原並驗證原始範例。

為什麼篩選結果符合倫敦？它會檢查篩選值是否以區分大小寫的字面子字串形式出現在
欄位中。 `city` 欄位中。

## 疑難排解

- **Python 版本不符或找不到指令:** 請安裝 CPython
  `3.13.17` 並確認終端機的路徑中包含具版本號的直譯器。
  使用該直譯器重新建立虛擬環境。
- **套件安裝失敗:** 請檢查網路存取權，並從此目錄重新執行安裝
  指令。測試需求也會安裝 SDK。
- **`No module named mcp` 或 `pytest`:** 請使用上方顯示的虛擬環境 Python
  並將 `requirements-test.txt` 安裝到該環境中。
- **`server/discover` 逾時:** 請確認虛擬環境使用的是
  文件所述的 Python 版本和相依套件，然後重試。用戶端等待
  回應的時間為十秒；伺服器啟動較慢時可能會超過此限制。
- **CSV 標頭或列寬相關錯誤:** 請提供不重複且非空白的標頭
  並確保每列的欄位數相同。請參閱下方的限制。
- **篩選實驗後用戶端或測試失敗:** 請還原 `York` 至
  `client.py`；文件所述的用戶端測試預期使用原始範例。

## 工具合約

所有呼叫都需要 `csv_data` (CSV 文字) 以及 `operation`.

| 操作 | 其他引數 | 結構化結果 |
| --- | --- | --- |
| `summary` | 無 | 欄位、計數、前五筆範例資料列 |
| `filter` | `filter_column`, `filter_value` | 計數和符合條件的記錄 |
| `convert` | 無 | `columns`, `rowCount`，在 `data` |

列出所有資料列。摘要欄位為 `columns`, `columnCount`, `rowCount`，以及 `sampleRows`.
篩選欄位為 `originalRowCount`, `filteredRowCount`，以及 `data`.

篩選採用區分大小寫的 <strong>字面子字串</strong> 比對，而非正規表示式
。空白的篩選值會符合所有資料列。在其他操作中使用篩選引數會造成錯誤。轉換會將值保留為字串，
包括例如
這類識別碼。只有標頭的 CSV 也是有效輸入，並會傳回 `"001"`零筆資料列。
零筆資料列。

伺服器最多接受 16,384 個 UTF-8 位元組、100 筆資料列及 32 個欄。
標頭不得空白或重複，且每筆記錄的欄位數必須與標頭
相同。支援含引號的逗號和換行字元。沒有欄位的空白記錄
會因欄位數不符而遭拒。缺少輸入、未支援的操作、
格式錯誤的 CSV 及超出限制，都會產生可見的工具錯誤結果。

伺服器不接受 URL、不會開啟檔案、不會計算公式，也不會推斷
數值資料型別。轉換會傳回 JSON 相容的記錄；不會
匯出試算表。這些是應用程式層級的限制，不是傳輸層級的
訊息大小或速率限制。主機仍應限制傳入訊息、
並行作業及程序的總資源。本機練習並未示範
遠端 HTTP 部署、驗證、登錄庫發布，
或主機 UI 整合。

## 測試

`python -m pytest -q` 會使用真實的子程序標準輸入／輸出，測試已安裝的官方 SDK，
而非模擬傳輸。測試涵蓋探索、產生的輸入
結構描述、全部三項操作、字面篩選、含引號的欄位、保留的
字串值、空結果、格式錯誤的輸入、精確限制與限制
違規情況，以及文件所述的用戶端。原始線路測試會驗證新版
中繼資料、完整結果封裝及不支援版本的拒絕行為，
且不會傳送 `initialize`.

這些 Python 原始碼檔案不需要編譯/或建置步驟。安裝、
匯入、測試及端對端用戶端執行，是適用的可執行
檢查；這並非套件發行版建置。

## 參考資料

CSV 行為是課程程式碼，並非 MCP 標準內建函式庫。
若要探索此處使用的 SDK API，請參閱：

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、依型別衍生的結構描述，以及官方套件名稱。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  工具註冊和標準輸入／輸出伺服器。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` 呈現可見的應用程式錯誤。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  固定版本的用戶端模式與具型別的探索/清單/呼叫結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 以及 `adopt`.

協定參考：
[MCP 版本控制與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 重點摘要

用戶端會探索本機工具，並以 CSV 文字呼叫該工具。伺服器
會傳回結構化結果、保留字串，並拒絕無效輸入。

## 接下來

返回 [社群課程](../../README.md)，或繼續閱讀
[早期採用的經驗](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->