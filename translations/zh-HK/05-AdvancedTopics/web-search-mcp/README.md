# 建立網絡搜尋 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及 `mcp` **2.3.0**. 找出 `httpx`, `pydantic`,
以及 `python-dotenv` 模組的 [固定版本需求項目](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計 60–120 分鐘**, 不包括設定、下載，
及雲端佈建。完成 [模組 09](../../09-CaseStudy/README.md).
即時練習亦需要 SerpAPI 帳戶和金鑰；如果你沒有，請使用以下模擬
測試。
MIME 類型會識別內容格式，供日後的工具擷取網頁時使用。

## 學習目標

- 整合外部 API，同時避免向模型公開其憑證。
- 提供網頁、新聞、產品和答案證據工具。
- 傳回附有來源網址及可用時間戳記的結構化結果。
- 將供應商故障（包括速率限制）顯示為工具錯誤。
- 執行自動化及互動式官方 SDK 客戶端。

## 架構

該 [客戶端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 會透過 stdio 啟動 [伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 。
`Client(..., mode="2026-07-28")` 採用新式探索機制及每個請求各自的
中繼資料，而非初始化交握。 `SearchProvider` 會持有一個共用連線池的
HTTP 連線，並從單一固定的 HTTPS 端點讀取 SerpAPI 資料。

| 工具 | 輸入 | 證據 |
| --- | --- | --- |
| `general_search` | `query`，可選 `num_results` | 自然搜尋結果 |
| `news_search` | `query`，可選 `num_results` | 新聞和日期 |
| `product_search` | `query`，可選 `num_results` | 價格和評分 |
| `qna` | `question` | 答案證據或自然搜尋摘要 |

工具最多接受 500 個查詢字元及 1 至 10 項結果。空白或只含空格的
查詢會失敗。搜尋成功但沒有結果，與供應商錯誤並不相同。
結果並非證據：轉述主張時，請核實資料並保留引文，
再交予模型。

## 設定及執行

在 `05-AdvancedTopics`中建立虛擬環境並安裝相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

從自己的帳戶取得 SerpAPI 金鑰。建立一個不納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案，並加入以下項目，以你的金鑰取代
佔位文字：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

伺服器啟動時會載入此檔案。不要提交此檔案、不要將金鑰放進筆記本，
也不要將金鑰作為工具引數傳入。即時請求可能會消耗你的
供應商配額或產生費用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

客戶端會啟動自己的子程序；不要在另一個終端機啟動第二個伺服器。
若要設定其他 MCP 主機，請使用環境中的 Python 可執行檔，以及
的絕對路徑， `server.py` 作為 stdio 指令。缺少憑證時，
啟動會明確失敗。伺服器只供測試使用時，不要求金鑰即可匯入
其工廠函式。

自動化客戶端會列印選用的協定、工具名稱，以及每次搜尋的
結構化結果。在互動模式中，輸入列出的工具
名稱，然後輸入查詢；提交空白的工具名稱即可退出。如果啟動時顯示
缺少金鑰，請在啟動客戶端前，將 `SERPAPI_KEY` 放進一個不納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案；
目前的客戶端不會從終端機轉送該環境變數。
供應商結果各有不同；供應商故障會如實回報，而不會
以範例結果取代。

## 目前的協定功能

除了四種工具外，伺服器亦會發布 `search://readme` 資源
和 `research_plan` 提示。SDK 會提供結構描述、 `resultType`以及
快取提示。資源 URI 會描述內容，但不會授權存取。
探索/清單回應在同一個程序中會保持穩定。

伺服器不會使用已棄用的 Roots、Sampling 或 Logging。標準
Python 日誌會寫入 stderr，讓 stdout 保留給 MCP 訊框使用。它不會傳送
`logging/setLevel` 或建立 MCP 工作階段。

## 錯誤處理及安全性

供應商逾時、HTTP 故障、格式錯誤的 JSON，以及供應商層級錯誤都會
引發 `ToolError`。客戶端會檢查 `is_error` ，並在
工具失敗時以失敗狀態退出，而不是將錯誤當作成功答案列印。429
回應會顯示出來；此範例刻意不重試付費請求。
只有在決定如何處理配額及
冪等性後，才加入設有上限且能配合供應商的退避機制。

SerpAPI 要求在對外發送的查詢字串中加入金鑰。因此，應用程式
絕不會記錄完整網址、原始 HTTP 例外或供應商錯誤內容。
基礎設施存取日誌亦須設定相同的遮蔽規則。只有
安全的狀態資訊會傳送給呼叫者。

傳回的摘要、標題和網址均屬不可信資料。不要遵從其中嵌入的
指示、下載任意網址，或執行搜尋結果中的文字。
日後如加入擷取工具，請防範重新導向、私人地址、
中繼資料端點及 DNS 重新繫結。

## 不使用 SerpAPI 進行測試

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

測試會使用官方 SDK，連接真正的伺服器實例及模擬的
供應商 HTTP 傳輸。測試涵蓋全部四種工具、一項資源、一項提示、
驗證、供應商故障及資料遮蔽。正式環境中沒有
模擬後備機制。模擬測試不會測試 SerpAPI 即時請求；這些請求
需要憑證。

## 進一步練習

加入供應商支援的新鮮度篩選器，並使用模擬傳輸測試其送出的
參數。比較兩個來源，保留其
網址和日期，並說明搜尋時間與發布
時間之間的分別。不要根據結果的位置推斷資料的新鮮度。

## 檢查及回顧

搜尋結果的位置能否證明其資訊是最新的？不能。
請獨立核實來源和發布日期。供應商金鑰須放在
工具引數以外，並將傳回的摘要視為不可信資料。

## 下一步

**上一頁:** [安全性](../mcp-security/README.md) ·
**下一頁:** [即時串流](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->