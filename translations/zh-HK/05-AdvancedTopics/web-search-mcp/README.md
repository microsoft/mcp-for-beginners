# 建立網頁搜尋 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及 `mcp` **2.3.0**. 請在模組的 `httpx`, `pydantic`,
和 `python-dotenv` 中查閱版本 [鎖定的 requirements](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
及雲端配置。請完成 [模組 09](../../09-CaseStudy/README.md).
實作練習亦需要 SerpAPI 帳戶及金鑰；如沒有，請使用下方的模擬
測試。
MIME 類型會在日後工具擷取頁面時識別內容格式。

## 學習目標

- 整合外部 API，但不向模型公開其憑證。
- 提供網頁、新聞、產品及答案佐證工具。
- 傳回附有來源網址及可用時間戳記的結構化結果。
- 將供應商故障（包括速率限制）顯示為工具錯誤。
- 執行自動化及互動式官方 SDK 用戶端。

## 架構

用戶端 [用戶端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 會透過 stdio 啟動 [伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 。
`Client(..., mode="2026-07-28")` 會使用現代探索機制及每個請求的
中繼資料，而非初始化握手。 `SearchProvider` 會管理一個共用的
HTTP 連線，並從單一固定的 HTTPS 端點讀取 SerpAPI 資料。

| 工具 | 輸入 | 佐證 |
| --- | --- | --- |
| `general_search` | `query`，可選 `num_results` | 自然搜尋結果 |
| `news_search` | `query`，可選 `num_results` | 新聞及日期 |
| `product_search` | `query`，可選 `num_results` | 價格及評分 |
| `qna` | `question` | 答案佐證或自然搜尋摘要 |

工具最多接受 500 個查詢字元及 1 至 10 項結果。查詢為空或只含空白字元時，
會失敗。成功搜尋但沒有結果，與供應商錯誤並不相同。
搜尋結果並非證據：請核實各項說法，並在傳送給模型時保留
引文。

## 設定及執行

在 `05-AdvancedTopics`中建立虛擬環境並安裝相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

請從自己的帳戶取得 SerpAPI 金鑰。建立一個不納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案，加入以下項目，並以你的金鑰取代
佔位文字：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

伺服器啟動時會載入此檔案。不要提交此檔案、將金鑰放進筆記本，
或將金鑰作為工具引數傳入。即時請求可能會消耗供應商配額或產生
費用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

用戶端會啟動自己的子程序；不要在另一個終端機啟動第二個伺服器。
如要設定其他 MCP 主機，請使用環境中的 Python 執行檔，以及
的絕對路徑作為 stdio 命令。若缺少憑證， `server.py` 啟動時會明確失敗。伺服器只為測試匯入其 factory 時，
並不需要金鑰。
（此句承接上文）

自動化用戶端會列印所選協定、工具名稱，以及每次搜尋的
結構化結果。互動模式中，輸入所列工具名稱，然後輸入查詢；提交空白工具名稱即可退出。如果啟動時顯示
缺少金鑰，請在啟動用戶端前，將
放進 `SERPAPI_KEY` 不納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案；
目前的用戶端不會將此變數從終端機傳入。
供應商結果各有不同；如供應商發生故障，系統會回報故障，而不會
以範例結果取代。

## 目前的協定功能

除了四個工具外，伺服器亦會發佈 `search://readme` 資源
及 `research_plan` 提示。SDK 會提供結構描述、 `resultType`及
快取提示。資源 URI 會描述內容，但不會授權存取。
探索/清單回應在同一個程序中會保持穩定。

伺服器不會使用已棄用的 Roots、Sampling 或 Logging。標準
Python 日誌會寫入 stderr，讓 stdout 保留給 MCP 框架。伺服器不會傳送
`logging/setLevel` 或建立 MCP 工作階段。

## 錯誤處理及安全性

供應商逾時、HTTP 故障、JSON 格式錯誤及供應商層級錯誤均會
引發 `ToolError`。用戶端會檢查 `is_error` ，如工具執行失敗便會以失敗狀態結束，而非將錯誤列印成成功答案。
429 回應會如實顯示；此範例刻意不會重試可能收費的請求。
只有在確定配額及冪等性的處理方式後，才加入有上限且考慮供應商特性的退避重試。
（承接上文）
（承接上文）

SerpAPI 要求在對外傳送的查詢字串中附上金鑰。因此，應用程式
絕不記錄完整網址、原始 HTTP 例外或供應商錯誤回應本文。
請在基礎架構存取日誌中設定相同的遮蓋規則。只有
安全的狀態資訊會傳送給呼叫者。

傳回的摘要、標題及網址均屬不可信資料。不要遵循其中的指示、下載任意
網址，或執行搜尋結果中的文字。
日後如加入擷取工具，請防範重新導向、私人位址、
中繼資料端點及 DNS 重新繫結。

## 無需 SerpAPI 的測試

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

測試會使用官方 SDK，連接實際伺服器執行個體及模擬的
供應商 HTTP 傳輸層。測試涵蓋全部四個工具、資源、提示、
驗證、供應商故障及遮蓋。正式環境中
不會提供模擬後備機制。模擬測試不會測試 SerpAPI 即時請求；即時請求
需要憑證。

## 實作練習

加入供應商支援的新鮮度篩選條件，並使用模擬傳輸層測試其外發
參數。比較兩個來源，保留其網址及日期，並解釋搜尋
時間與發佈時間的分別。不要單憑結果的排序推斷新鮮度。
（承接上文）

## 檢查及回顧

搜尋結果的排序能否證明資訊是最新的？不能。
請獨立核查來源及發佈日期。將供應商金鑰保留在工具引數之外，
並將傳回的摘要視為不可信資料。

## 下一步

**上一頁:** [安全性](../mcp-security/README.md) ·
**下一頁:** [即時串流](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->