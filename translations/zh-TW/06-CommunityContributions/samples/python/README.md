# 本機 CSV 貢獻範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**難度:** 中級。 **預估時間:** 45–90 分鐘，不含設定和
相依套件下載。

本課程編寫的伺服器使用官方 Python SDK，示範一項實用的貢獻，無須資料庫、模型、API 金鑰或網路服務。
本課程編寫的伺服器使用官方 Python SDK，示範一項實用的貢獻，無須資料庫、模型、API 金鑰或網路服務。
它使用 `mcp==2.3.0` 以及 CPython `3.13.17`。SDK 最低支援的 Python 版本
為 3.10；此範例尚未在其他執行環境中完整驗證。

## 你將完成的內容

執行一個用戶端，啟動本機伺服器、探索其工具，並請它
摘要、篩選及轉換 CSV (逗號分隔值) 文字。接著修改
用戶端的篩選條件，並預測結果。你需要具備基本的 Python、JSON、
終端機及 MCP 工具呼叫知識，可參考
[社群課程](../../README.md).

你需要此儲存庫的本機副本、CPython `3.13.17`、終端機，
以及可安裝指定版本套件的網路連線。無須帳號或 API 金鑰。
請使用合成資料：不要將個人或機密 CSV 資料放入
範例程式碼、公開議題或記錄中。

## 設定並執行

在儲存庫根目錄中，進入範例目錄並建立隔離的
Python 環境。安裝套件需要網路連線；執行範例則不需要。
On Windows PowerShell, with the selected CPython on

在 Windows PowerShell 中，選定的 CPython 位於 `PATH`:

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

繼續之前，請先確認版本輸出。測試和用戶端曾在
Linux 搭配 CPython `3.13.17`上執行。macOS 和 Windows 上全新虛擬環境的確切步驟，以及
CPython `3.13.17` 的使用情況 <strong>尚未驗證</strong> ，因為尚未
執行。在 Windows 搭配 CPython `3.13.14`時，曾偶爾發生探索和
關閉逾時；這不一定表示設定有誤。
若僅供執行時使用，請改為安裝 `requirements.txt` ；測試命令
則需要 `requirements-test.txt`.

用戶端會以相同的直譯器啟動 `csv_server.py` ，傳送實際的
`server/discover`、檢查並採用其結果、列出工具，並呼叫全部
三項操作。它指定使用新版修訂版；不會退回使用
舊版初始化交握。錯誤會向上傳遞，而不會被印出為成功結果。伺服器只會將通訊協定訊息寫入 stdout；
SDK 診斷訊息則寫入 stderr。
SDK 診斷訊息則寫入 stderr。

JSON 輸出包含 `protocol: "2026-07-28"`、名為
`csv_processor`的工具、包含 `rowCount: 2`的摘要、在
New York 篩選後傳回的 Grace，以及兩筆轉換後的記錄。 `supported_versions` 是
伺服器實際公布的清單，而非硬編碼假設它只支援
一個修訂版。

## 嘗試不同的篩選條件

1. 在文字編輯器中開啟 `client.py` 。找到 `filter_value="York"` 並將
   `York` 改為 `London`。儲存檔案。
2. 在範例目錄中，使用相同的直譯器重新執行用戶端：
   `.\.venv\Scripts\python.exe client.py` 在 PowerShell 中使用
   `.venv/bin/python client.py` ，在 macOS/和 Linux 上使用
3. 在 `results.filter`中，預期 `filteredRowCount` 會是 `1` 而 `data` 會是
   ，內容為 Ada（倫敦），而非 Grace（紐約）。摘要和
   轉換結果仍會包含兩筆記錄。
4. 將 `London` 改回 `York` 並儲存。重新執行用戶端和測試，以
   還原並驗證原始範例。

為什麼篩選結果符合倫敦？這會檢查篩選值是否以區分大小寫的字面子字串方式出現在
欄位中。 `city` 欄位中。

## 疑難排解

- **Python 版本不符或找不到命令:** 安裝 CPython
  `3.13.17` 並確認終端機的路徑中包含指定版本的直譯器。
  使用該直譯器重新建立虛擬環境。
- **套件安裝失敗:** 請檢查網路連線，然後從此目錄重新執行安裝
  命令。測試需求也會安裝 SDK。
- **`No module named mcp` 或 `pytest`:** 請使用虛擬環境中的 Python
  （如上所示），並將 `requirements-test.txt` 安裝到該環境中。
- **`server/discover` 逾時:** 請確認虛擬環境使用的是
  文件所述的 Python 版本和相依套件，然後再試一次。用戶端最多等待
  十秒取得回應；伺服器啟動緩慢時可能超過此限制。
- **CSV 標題或列寬錯誤:** 請提供非空白且不重複的標題
  ，並確保每列的欄位數相同。請參閱下方限制。
- **篩選實驗後，用戶端或測試失敗:** 請還原 `York` 在
  `client.py`中的原始內容；文件所述的用戶端測試預期使用原始範例。

## 工具契約

所有呼叫都需要提供 `csv_data` (CSV 文字) 和 `operation`.

| 操作 | 其他引數 | 結構化結果 |
| --- | --- | --- |
| `summary` | 無 | 欄位、計數、前五筆範例資料列 |
| `filter` | `filter_column`, `filter_value` | 計數和符合條件的記錄 |
| `convert` | 無 | `columns`, `rowCount`，在 `data` |

所有資料列 `columns`, `columnCount`, `rowCount`摘要欄位為 `sampleRows`.
，以及 `originalRowCount`, `filteredRowCount`篩選欄位為 `data`.

，以及 <strong>篩選採用區分大小寫的</strong> 字面子字串比對
，而非正規表示式。空的篩選值會符合所有資料列。在
其他操作中提供篩選引數會造成錯誤。轉換會保留字串值，
包括像 `"001"`這樣的識別碼。只有標題列的 CSV 是有效的，並會傳回
沒有資料列。

伺服器最多接受 16,384 個 UTF-8 位元組、100 個資料列及 32 個欄位。
標題不得為空白或重複，且每筆記錄的欄位數必須與標題
欄寬相同。支援以引號括住的逗號和換行。沒有欄位的空白記錄
會因欄寬不符而遭到拒絕。缺少輸入、不支援的操作、
格式錯誤的 CSV 及超出限制，都會產生可見的工具錯誤結果。

伺服器不接受 URL、不會開啟檔案、不會評估公式，也不會推斷
數值資料型別。轉換會傳回 JSON 相容的記錄；不會
匯出試算表。這些是應用程式層級的限制，不是傳輸層的
訊息大小或速率限制。主機仍應限制傳入訊息、
並行數及程序的總資源。本機練習並未
示範遠端 HTTP 部署、驗證、登錄發布，
或主機 UI 整合。

## 測試

`python -m pytest -q` 會使用真正的子程序 stdio 測試已安裝的官方 SDK，
而非模擬傳輸。涵蓋工具探索、產生的輸入
結構描述、三種操作、字面篩選、引號欄位、保留
字串值、空結果、格式錯誤的輸入、精確限制及違反限制的情況，
以及文件所述的用戶端。原始線路測試會驗證新版
中繼資料、完整結果封套，以及對不支援版本的拒絕，
且不會傳送 `initialize`.

這些 Python 原始碼檔案不需要編譯/或建置步驟。安裝、
匯入、測試及端對端用戶端執行，才是相關的可執行
檢查；這不是封裝發行版本的建置。

## 參考資料

CSV 行為是課程程式碼，並非 MCP 內建的標準函式庫。
若要了解此處使用的 SDK API，請參閱：

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、依型別衍生的結構描述，以及官方套件名稱。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  工具註冊和 stdio 服務。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` 用於顯示應用程式錯誤。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  指定版本的用戶端模式和具型別的探索/清單/呼叫結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 以及 `adopt`.

通訊協定參考：
[MCP 版本設定與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 重點摘要

用戶端會探索本機工具，並以 CSV 文字呼叫它。伺服器
會傳回結構化結果、保留字串，並拒絕無效輸入。

## 接下來

返回 [社群課程](../../README.md)，或繼續前往
[早期採用的經驗](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->