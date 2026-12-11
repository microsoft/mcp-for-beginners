# 本地 CSV 貢獻示例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定及
依賴項目下載時間。

這個由課程編寫的伺服器使用官方 Python SDK，示範如何作出
一項實用的貢獻，而且無需資料庫、模型、API 金鑰或網絡服務。
它使用 `mcp==2.3.0` 以及 CPython `3.13.17`。SDK 的最低 Python 版本
為 3.10；其他執行環境尚未在此示例中全面驗證。

## 你將會做甚麼

執行一個會啟動本地伺服器的用戶端，探索其工具，並要求它
摘要、篩選及轉換 CSV (逗號分隔值) 文字。然後修改
用戶端的篩選條件並預測結果。你需要具備基本的 Python、JSON、
終端機及 MCP 工具呼叫知識，可參考
[社群課程](../../README.md).

你需要本儲存庫的本地副本、CPython `3.13.17`、終端機，
以及可安裝已固定版本套件的網絡連線。無需帳戶或 API 金鑰。
請使用合成資料：不要將個人或機密 CSV 資料放進
示例程式碼、公開問題或日誌。

## 設定及執行

在儲存庫根目錄中，進入示例目錄並建立隔離的
Python 環境。安裝套件需要網絡連線；執行
此示例則不需要。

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

繼續之前，請先檢查版本輸出。測試及用戶端已在
使用 CPython 的 Linux 上執行 `3.13.17`。在 macOS 和 Windows 上，建立全新虛擬環境的確切步驟及
CPython `3.13.17` 尚未在 macOS 和 Windows 上 <strong>驗證</strong> ，因為尚未
執行。在使用 CPython 的 Windows 上， `3.13.14`曾間歇性出現探索及
關閉逾時；這些情況不一定表示設定有誤。
如只需執行環境，請改為安裝 `requirements.txt` ；測試指令
則需要 `requirements-test.txt`.

用戶端會以相同的直譯器啟動 `csv_server.py` ，傳送實際
`server/discover`、檢查並採用其結果、列出工具，並呼叫全部
三項操作。它會固定使用較新的版本，不會退回
舊版初始化握手。失敗會向上傳遞，而不會被當作成功結果輸出。伺服器只會將協定訊息寫入 stdout；
SDK 診斷資訊會寫入 stderr。
SDK 診斷資訊會寫入 stderr。

JSON 輸出包括 `protocol: "2026-07-28"`、名為
`csv_processor`的工具、包含 `rowCount: 2`的摘要、篩選出位於
紐約的 Grace，以及兩筆已轉換記錄。 `supported_versions` 是
伺服器實際宣告支援的清單，而不是預設它只支援一個版本。
伺服器實際宣告支援的清單，而不是預設它只支援一個版本。

## 試試其他篩選條件

1. 在文字編輯器中開啟 `client.py` 。找到 `filter_value="York"` 並將
   `York` 改為 `London`。儲存檔案。
2. 在示例目錄中，使用相同的直譯器重新執行用戶端：
   `.\.venv\Scripts\python.exe client.py` 在 PowerShell 中使用
   `.venv/bin/python client.py` ，在 macOS 或/Linux 上使用
3. 在 `results.filter`中，預期 `filteredRowCount` 會是 `1` 而 `data` 會是
   包含位於倫敦的 Ada，而非位於紐約的 Grace。摘要及
   轉換結果仍會包含兩筆記錄。
4. 將 `London` 改回 `York` 並儲存。重新執行用戶端及測試，以
   還原並驗證原始示例。

為甚麼篩選結果會符合倫敦？因為它會檢查篩選值是否以
區分大小寫的字面子字串形式出現在 `city` 欄位中。

## 疑難排解

- **Python 版本不同，或找不到指令:** 請安裝 CPython
  `3.13.17` 並確保終端機的路徑中包含該版本的直譯器。
  使用該直譯器重新建立虛擬環境。
- **套件安裝失敗:** 請檢查網絡連線，然後在此目錄中重新執行安裝
  指令。測試所需的套件也會安裝 SDK。
- **`No module named mcp` 或 `pytest`:** 使用上述虛擬環境的 Python
  ，並將 `requirements-test.txt` 安裝到該環境中。
- **`server/discover` 逾時:** 請確認虛擬環境使用
  文件所述的 Python 版本及依賴項目，然後重試。用戶端會等待
  十秒以取得回應；伺服器啟動緩慢時可能會超出此時限。
- **出現 CSV 標題或列寬錯誤:** 請提供不重複且非空白的標題
  ，並確保每列的欄位數目相同。請參閱下方的限制。
- **篩選實驗後，用戶端或測試失敗:** 請還原 `York` 到
  `client.py`；文件所述的用戶端測試預期使用原始示例。

## 工具合約

所有呼叫均需要 `csv_data` (CSV 文字) 及 `operation`.

| 操作 | 其他參數 | 結構化結果 |
| --- | --- | --- |
| `summary` | 無 | 欄、計數及首五筆示例資料列 |
| `filter` | `filter_column`, `filter_value` | 計數及符合條件的記錄 |
| `convert` | 無 | `columns`, `rowCount`，即 `data` |

摘要欄位為 `columns`, `columnCount`, `rowCount`，以及 `sampleRows`.
篩選欄位為 `originalRowCount`, `filteredRowCount`，以及 `data`.

篩選採用區分大小寫的 <strong>字面子字串</strong> 比對，而非正則
表示式。空白篩選值會符合所有資料列。在其他操作中使用篩選參數會導致錯誤。轉換會將值保留為字串，
包括識別碼，例如
包括識別碼，例如 `"001"`。只有標題列的 CSV 亦屬有效，並會傳回
沒有資料列的結果。

伺服器最多接受 16,384 個 UTF-8 位元組、100 個資料列及 32 欄。
標題不得為空白或重複，每筆記錄的欄位數目亦必須與標題
欄數相同。支援引號括住的逗號及換行。沒有欄位的空白記錄
會因列寬不符而被拒絕。缺少輸入、不支援的操作、
格式錯誤的 CSV 及超出限制均會產生可見的工具錯誤結果。

伺服器不接受網址、不會開啟檔案、不會評估公式，也不會推斷
數值資料類型。轉換會傳回 JSON 相容記錄，並不會
匯出試算表。這些是應用程式層級的限制，而非傳輸層級的
訊息大小或速率限制。主機仍應限制傳入訊息、
並行工作及程序的總資源。本地練習不會
示範遠端 HTTP 部署、驗證、登錄庫發佈，
或主機使用者介面整合。

## 測試

`python -m pytest -q` 會透過真實的子程序
stdio 測試已安裝的官方 SDK，而非使用模擬傳輸。測試涵蓋工具探索、產生的輸入
結構描述、全部三項操作、字面篩選、引號括住的欄位、保留
字串值、空結果、格式錯誤的輸入、確切限制及超出限制的情況，
以及文件所述的用戶端。原始線路測試會驗證新版
中繼資料、完整結果封套及拒絕不支援的版本，
而不傳送 `initialize`.

這些 Python 原始碼檔案無需編譯/建置步驟
。相關的可執行檢查包括安裝、匯入、測試及端對端用戶端執行；這並非已封裝的發行版本建置。
；這並非已封裝的發行版本建置。

## 參考資料

CSV 行為由課程程式碼實作，並非 MCP 標準函式庫內建功能。
如要了解此處使用的 SDK API，請參閱：

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、由類型推導的結構描述，以及官方套件名稱。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  工具註冊及 stdio 服務。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` 用於顯示應用程式錯誤。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  已固定版本的用戶端模式及具型別的探索/清單/呼叫結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 及 `adopt`.

協定參考：
[MCP 版本控制及相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 重點摘要

用戶端會探索本地工具，並以 CSV 文字呼叫它。伺服器
會傳回結構化結果、保留字串，並拒絕無效輸入。

## 下一步

返回 [社群課程](../../README.md)，或繼續前往
[早期採用的經驗](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->