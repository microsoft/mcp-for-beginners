# 本機 CSV 貢獻範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定及
下載相依套件所需時間。

這個由課程編寫的伺服器使用官方 Python SDK，示範如何作出
實用的貢獻，而且不需要資料庫、模型、API 金鑰或網絡服務。
此範例使用 `mcp==2.3.0` 及 CPython `3.13.17`。SDK 要求的最低 Python 版本
是 3.10；此範例尚未在其他執行環境中全面驗證。

## 你將會進行的操作

執行一個用戶端，啟動本機伺服器、探索其工具，並要求工具
摘要、篩選及轉換 CSV (逗號分隔值) 文字。然後修改
用戶端的篩選條件，並預測結果。你需要具備基本的 Python、JSON、
終端機及 MCP 工具呼叫知識，可參考
[社群課程](../../README.md).

你需要本機版本的此存放庫、CPython `3.13.17`、終端機，
以及可安裝指定版本套件的網絡連線。不需要帳戶或 API 金鑰。
請使用合成資料：不要在範例程式碼、公開問題或記錄中放入個人或機密 CSV 資料。
範例程式碼、公開問題或記錄中。

## 設定及執行

在存放庫的根目錄中，進入範例目錄並建立隔離的
Python 環境。安裝套件需要網絡連線；執行此
範例則不需要。

在 Windows PowerShell 中，使用已選取的 CPython，並在 `PATH`:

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

繼續前，請檢查版本輸出。測試及用戶端已在
Linux 上使用 CPython `3.13.17`執行。macOS 和 Windows 上全新虛擬環境的具體步驟，以及
CPython `3.13.17` 的相關步驟，均 <strong>未經驗證</strong> ，因為尚未
實際執行。在 Windows 上使用 CPython `3.13.14`時，曾間歇性出現探索及
關閉逾時；這不一定代表設定有誤。
若只需執行環境，請改為安裝 `requirements.txt` ；測試指令
則需要 `requirements-test.txt`.

用戶端會使用相同的直譯器啟動 `csv_server.py` ，傳送實際的
`server/discover`、檢查並採用其結果、列出工具，並呼叫全部
三項操作。此範例指定使用較新的版本；不會回退至
舊版初始化交握。錯誤會向上傳遞，而不會被當作成功結果列印。伺服器只會將通訊協定訊息寫入標準輸出；
SDK 診斷訊息則寫入標準錯誤。
SDK 診斷訊息則寫入標準錯誤。

JSON 輸出包括 `protocol: "2026-07-28"`、名為
`csv_processor`的工具、包含 `rowCount: 2`的摘要、在
紐約篩選出 Grace 的結果，以及兩筆轉換後的記錄。 `supported_versions` 是伺服器實際
公布的清單，並非硬編碼地假設伺服器只支援
一個版本。

## 嘗試使用不同的篩選條件

1. 在文字編輯器中開啟 `client.py` 。找到 `filter_value="York"` 並將
   `York` 改為 `London`。儲存檔案。
2. 在範例目錄中，使用相同的直譯器重新執行用戶端：
   `.\.venv\Scripts\python.exe client.py` 在 PowerShell 中執行，或
   `.venv/bin/python client.py` 在 macOS/及 Linux 上執行。
3. 在 `results.filter`中，預期 `filteredRowCount` 會是 `1` 而 `data` 會是
   ，結果應包含身在倫敦的 Ada，而非身在紐約的 Grace。摘要及
   轉換結果仍會包含兩筆記錄。
4. 將 `London` 改回 `York` 並儲存。重新執行用戶端及測試，以
   還原並驗證原始範例。

為甚麼篩選結果會匹配倫敦？它會檢查篩選值是否以區分大小寫的方式，作為字面子字串出現在
欄位中。 `city` 欄位中。

## 疑難排解

- **Python 版本不符或找不到指令:** 請安裝 CPython
  `3.13.17` ，並確保終端機的路徑中包含指定版本的直譯器。
  使用該直譯器重新建立虛擬環境。
- **套件安裝失敗:** 請檢查網絡連線，然後在此目錄重新執行安裝
  指令。測試所需的套件亦會安裝 SDK。
- **`No module named mcp` 或 `pytest`:** 請使用虛擬環境中的 Python
  （如上所示），並將 `requirements-test.txt` 安裝到該環境中。
- **`server/discover` 發生逾時:** 請確認虛擬環境使用的是
  文件所述的 Python 版本及相依套件，然後重試。用戶端會等待
  十秒以取得回應；伺服器啟動緩慢時可能會超過此時限。
- **CSV 標題或資料列寬度錯誤:** 請提供不重複且非空白的標題
  ，而且每列的欄位數必須相同。請參閱下方的限制。
- **篩選實驗後用戶端或測試失敗:** 請還原 `York` 在
  `client.py`中的設定；文件所述的用戶端測試預期使用原始範例。

## 工具合約

所有呼叫都需要提供 `csv_data` (CSV 文字) 及 `operation`.

| 操作 | 其他引數 | 結構化結果 |
| --- | --- | --- |
| `summary` | 無 | 欄、計數及首五筆範例資料列 |
| `filter` | `filter_column`, `filter_value` | 計數及匹配的記錄 |
| `convert` | 無 | `columns`, `rowCount`；包含 `data` |

摘要欄位為 `columns`, `columnCount`, `rowCount`及 `sampleRows`.
篩選欄位為 `originalRowCount`, `filteredRowCount`及 `data`.

篩選採用區分大小寫的 <strong>字面子字串</strong> 匹配，而非正規表示式。
空白篩選值會匹配所有資料列。在其他操作中提供篩選引數會導致錯誤。轉換時會保留值為字串，
包括識別碼，例如
。只有標題的 CSV 亦屬有效，並會傳回 `"001"`零筆資料列。
零筆資料列。

伺服器最多接受 16,384 個 UTF-8 位元組、100 筆資料列及 32 欄。
標題必須非空白且互不重複，每筆記錄的欄位數必須與標題
寬度一致。支援帶引號的逗號及換行符。沒有欄位的空白記錄
會因寬度不符而被拒絕。缺少輸入、不支援的操作、
格式錯誤的 CSV 及超出限制，都會產生可見的錯誤工具結果。

伺服器不接受 URL、不會開啟檔案、不會評估公式，也不會推斷
數值資料類型。轉換會傳回與 JSON 相容的記錄；不會
匯出試算表。這些是應用程式層級的限制，而非傳輸層級的
訊息大小或速率限制。主機仍應限制傳入訊息、
並行工作及程序的總資源用量。此本機練習不會
示範遠端 HTTP 部署、身份驗證、登錄發布，
或主機 UI 整合。

## 測試

`python -m pytest -q` 會透過真實的子程序標準輸入／輸出，測試已安裝的官方 SDK，
而非使用模擬傳輸。測試涵蓋探索、產生的輸入
結構描述、全部三項操作、字面篩選、帶引號的欄位、保留
字串值、空結果、格式錯誤的輸入、確切限制及違反限制的情況，
以及文件所述的用戶端。原始線路測試會驗證新版本
中繼資料、完整結果封套，以及對不支援版本的拒絕，
而不會傳送 `initialize`.

這些 Python 原始碼檔案不需要/編譯或
建置步驟。安裝、
匯入、測試及端對端用戶端執行，才是相關的可執行檢查；這並非封裝發佈版本的建置。

## 參考資料

CSV 行為是課程程式碼，並非 MCP 標準程式庫內置功能。
如要了解此處使用的 SDK API，請參閱：

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、由型別衍生的結構描述，以及官方套件名稱。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  工具註冊及標準輸入／輸出服務。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` 以顯示應用程式錯誤。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  指定版本的用戶端模式及型別化探索/清單/呼叫結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 及 `adopt`.

通訊協定參考資料：
[MCP 版本控制及相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 重點摘要

用戶端會探索本機工具，並以 CSV 文字呼叫它。伺服器會
傳回結構化結果、保留字串，並拒絕無效輸入。

## 下一步

返回 [社群課程](../../README.md)，或繼續前往
[早期採用的經驗教訓](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->