# 本機 CSV 貢獻範例

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定及
依賴項下載。

這個由課程編寫的伺服器使用官方 Python SDK，示範
一個實用的貢獻方式，無需資料庫、模型、API 金鑰或網絡服務。
它使用 `mcp==2.3.0` 及 CPython `3.13.17`。SDK 的最低 Python 版本
為 3.10；此範例尚未在其他執行環境中全面驗證。

## 你將會做甚麼

執行一個用戶端，啟動本機伺服器、探索其工具，並要求它
摘要、篩選及轉換 CSV (逗號分隔值) 文字。然後更改
用戶端的篩選條件，並預測結果。你需要具備基本的 Python、JSON、
終端機及 MCP 工具呼叫知識，相關內容可在
[社群課程](../../README.md).

你需要本儲存庫的本機副本、CPython `3.13.17`、終端機，
以及安裝指定版本套件所需的網絡連線。無需帳戶或 API 金鑰。
請使用合成資料：不要在範例程式碼、公開議題或日誌中放入個人或機密的 CSV 資料。
設定及執行

## 從儲存庫根目錄進入範例目錄，並建立隔離的

Python 環境。安裝套件需要網絡連線；執行
範例則不需要。
在 Windows PowerShell 中，使用已選取的 CPython，執行

在 macOS 或 Linux 上： `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

繼續之前，請先檢查版本輸出。測試及用戶端已在

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

採用 CPython 的 Linux 上執行。
在 macOS 和 Windows 上，使用 CPython `3.13.17`建立全新虛擬環境的確切步驟
尚未 `3.13.17` 經過驗證，因為這些步驟 <strong>尚未驗證</strong> 未曾執行。在使用 CPython 的 Windows 上
，曾間歇性地出現工具探索及 `3.13.14`關閉逾時；這不一定代表設定有誤。
若只需執行程式，請改為安裝
；測試指令 `requirements.txt` 則需要
用戶端會使用相同的直譯器啟動 `requirements-test.txt`.

，傳送實際的 `csv_server.py` ，檢查並採用其結果、列出工具，並呼叫全部
`server/discover`三項操作。它指定使用較新的版本，不會退回使用舊式初始化交握。發生錯誤時會向上傳遞，而不會將錯誤列印為成功結果。伺服器只會將通訊協定訊息寫入 stdout；
SDK 診斷資訊則寫入 stderr。
JSON 輸出包含
、一個名為
的工具、一份包含

的摘要、一項篩選結果（在 `protocol: "2026-07-28"`New York 中傳回 Grace），以及兩筆已轉換的記錄。
`csv_processor`是伺服器實際 `rowCount: 2`公布的清單，而非硬編碼假設它只支援一個版本。
嘗試不同的篩選條件 `supported_versions` 在文字編輯器中開啟
。找到
並將

## 改為。儲存檔案。

1. 在範例目錄中，使用相同的直譯器重新執行用戶端： `client.py` 在 PowerShell 中使用 `filter_value="York"` ，或在 macOS
   `York` 及 `London`Linux 上使用。
2. 在
   `.\.venv\Scripts\python.exe client.py` 中，預期
   `.venv/bin/python client.py` 會是/，而且
3. 會 `results.filter`包含位於倫敦的 Ada，而不是位於 New York 的 Grace。摘要及 `filteredRowCount` 轉換結果仍會包含兩筆記錄。 `1` 將 `data` 改回
   並儲存。重新執行用戶端及測試，以
   還原並驗證原本的範例。
4. 為甚麼篩選結果會符合倫敦？它會檢查篩選值是否以區分大小寫的字面子字串形式出現於 `London` 欄位中。 `York` 疑難排解
   Python 版本不同或找不到指令

請安裝 CPython
，並確保終端機的路徑中包含該版本的直譯器。 `city` 使用該直譯器重新建立虛擬環境。

## 套件安裝失敗

- **請檢查網絡連線，並在此目錄中重新執行安裝:** 指令。測試所需的套件也會安裝 SDK。
  `3.13.17` 或
  請使用上方所示的虛擬環境 Python
- **，並在該環境中安裝:** 。
  發生逾時
- **`No module named mcp` 請確認虛擬環境使用的是 `pytest`:** 文件所述的 Python 版本及依賴項，然後重試。用戶端會等待
  十秒以取得回應；伺服器啟動緩慢時可能會超過此時間限制。 `requirements-test.txt` CSV 標題或資料列寬度出現錯誤
- **`server/discover` 請提供不重複且非空白的標題:** ，並確保每列的欄位數目相同。限制如下。
  篩選實驗後，用戶端或測試失敗
  請在
- **中還原:** ；文件所述的用戶端測試預期使用原本的範例。
  工具合約
- **所有呼叫均須提供:** CSV 文字 `York` 及
  `client.py`。

## 操作

其他引數 `csv_data` (結構化結果) 無 `operation`.

| 欄數、筆數、首五筆樣本記錄 | 筆數及符合條件的記錄 | 無 |
| --- | --- | --- |
| `summary` | ，在 | 中的所有列 |
| `filter` | `filter_column`, `filter_value` | 摘要欄位為 |
| `convert` | ，以及 | `columns`, `rowCount`。 `data` |

篩選欄位為 `columns`, `columnCount`, `rowCount`，以及 `sampleRows`.
。 `originalRowCount`, `filteredRowCount`篩選採用區分大小寫的 `data`.

字面子字串 **比對，而非正規** 表示式。空白的篩選值會符合所有列。在其他操作中使用篩選引數會導致錯誤。轉換會將值保留為字串，
包括
等識別碼。只有標題的 CSV 亦屬有效輸入，並會傳回
沒有資料列。 `"001"`伺服器最多接受 16,384 個 UTF-8 位元組、100 筆資料列及 32 欄。
標題不得為空白或重複，每筆記錄的欄位數目必須與標題

相同。支援含引號的逗號及換行符。沒有欄位的空白記錄會因寬度不符而被拒絕。缺少輸入、不支援的操作、
格式錯誤的 CSV 及超出限制都會產生可見的工具錯誤結果。
伺服器不接受 URL、不會開啟檔案、不會計算公式，也不會推斷
數值資料類型。轉換會傳回與 JSON 相容的記錄，而不會
匯出試算表。這些是應用程式層級的限制，而非傳輸層級的

訊息大小或速率限制。主機仍應限制傳入訊息、並行數目及程序的總資源。這項本機練習不會示範
遠端 HTTP 部署、驗證、註冊庫發布
或主機 UI 整合。
測試
會透過真實的子程序
stdio 測試已安裝的官方 SDK，而非使用模擬的傳輸方式。測試涵蓋工具探索、自動產生的輸入
結構描述、全部三項操作、字面篩選、含引號的欄位、保留

## 字串值、空結果、格式錯誤的輸入、精確限制及超出限制的情況，以及文件所述的用戶端。原始線路測試會驗證較新的

`python -m pytest -q` 中繼資料、完整結果封套，以及對不支援版本的拒絕，
而不會傳送
這些 Python 原始碼檔案不需要編譯
或建置步驟。安裝、
匯入、測試及端對端用戶端執行，才是相關的可執行
檢查；這並非套件發佈版本的建置。
參考資料 `initialize`.

CSV 行為屬於課程程式碼，並非 MCP 內建的標準程式庫。/如要了解此處使用的 SDK API，請參閱：
、由類型衍生的結構描述，以及官方套件名稱。
工具註冊及 stdio 服務。

## 以便呈現應用程式層級的錯誤。

指定版本的用戶端模式及具型別的工具探索
清單

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`及呼叫結果。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  通訊協定參考：
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` MCP 版本控制及相容性
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  重點摘要/用戶端會探索本機工具，並以 CSV 文字呼叫該工具。伺服器/會傳回結構化結果、保留字串，並拒絕無效輸入。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 下一步 `adopt`.

返回
[社群課程](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## ，或繼續前往

早期採用的經驗教訓。
後續內容

## 請返回

社群課程 [，或繼續前往](../../README.md)早期採用的經驗教訓
[早期採用的經驗教訓](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->