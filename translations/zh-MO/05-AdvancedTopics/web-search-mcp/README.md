# 建立網頁搜尋 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及 `mcp` **2.3.0**. 找出 `httpx`, `pydantic`,
及 `python-dotenv` 版本，這些版本列於模組的 [固定版本需求](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端資源配置。請完成 [模組 09](../../09-CaseStudy/README.md).
即時練習亦需要 SerpAPI 帳戶及金鑰；如沒有帳戶，請使用以下模擬
測試。
MIME 類型用於識別未來工具擷取網頁時所採用的內容格式。

## 學習目標

- 整合外部 API，同時避免向模型洩露其憑證。
- 提供網頁、新聞、產品及答案證據工具。
- 傳回包含來源網址及可用時間戳記的結構化結果。
- 將提供者故障（包括速率限制）顯示為工具錯誤。
- 執行自動化及互動式官方 SDK 用戶端。

## 架構

用戶端 [用戶端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 啟動 [伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 並透過 stdio 通訊。
`Client(..., mode="2026-07-28")` 採用現代探索機制及逐個請求的
中繼資料，而非初始化交握。 `SearchProvider` 會管理一個已連線池的
HTTP 連線，並從單一固定的 HTTPS 端點讀取 SerpAPI 資料。

| 工具 | 輸入 | 證據 |
| --- | --- | --- |
| `general_search` | `query`（可選） `num_results` | 自然搜尋結果 |
| `news_search` | `query`（可選） `num_results` | 新聞及日期 |
| `product_search` | `query`（可選） `num_results` | 價格及評分 |
| `qna` | `question` | 答案證據或自然搜尋摘要 |

工具最多接受 500 個查詢字元及 1 至 10 項結果。空白或只包含空格的
查詢會失敗。成功搜尋但沒有結果，與提供者發生錯誤並不相同。
搜尋結果並非證據：請核實聲稱，並在傳送給模型時保留引文
來源。

## 設定及執行

在 `05-AdvancedTopics`中建立虛擬環境並安裝相依項目：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

使用你自己的帳戶取得 SerpAPI 金鑰。建立一個不納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案，加入以下項目，並以你的金鑰取代
佔位文字：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

伺服器啟動時會載入此檔案。請勿提交此檔案、將金鑰放入筆記本，
或將金鑰作為工具引數傳入。即時請求可能會耗用你的提供者配額或
產生費用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

用戶端會啟動自己的子程序；請勿在另一個終端機中啟動第二個伺服器。
如要設定其他 MCP 主機，請使用環境中的 Python 執行檔，以及
的絕對路徑作為 stdio 指令。缺少憑證時， `server.py` 啟動程序會明確失敗。伺服器只為測試匯入其工廠函式時，
並不需要金鑰。
。

自動化用戶端會列印所選協定、工具名稱，以及每次搜尋的
結構化結果。在互動模式下，輸入清單中的工具名稱，然後輸入查詢；提交空白工具名稱即可退出。如果啟動時顯示
缺少金鑰，請在啟動用戶端前，將
放入不納入版本控制的 `SERPAPI_KEY` 檔案中；
`05-AdvancedTopics/web-search-mcp/.env` 目前的用戶端不會將該環境變數從終端機轉送過去。
。
提供者結果各有不同；提供者發生故障時會回報錯誤，而不會
以範例結果取代。

## 目前的協定功能

除四個工具外，伺服器亦會發布 `search://readme` 資源
及 `research_plan` 提示。SDK 會提供結構描述、 `resultType`及
快取提示。資源 URI 用於描述內容，並不授權存取。
探索/清單回應在同一程序中會保持穩定。

伺服器不使用已棄用的 Roots、Sampling 或 Logging。標準
Python 記錄會寫入 stderr，讓 stdout 留作 MCP 框架使用。伺服器不會傳送
`logging/setLevel` 或建立 MCP 工作階段。

## 錯誤處理及安全性

提供者逾時、HTTP 失敗、JSON 格式錯誤及提供者層級錯誤均會
引發 `ToolError`。用戶端會檢查 `is_error` ，並在工具失敗時以非成功狀態結束，而不會將錯誤當作成功答案列印。
429 回應會顯示出來；此範例刻意不重試付費請求。
只有在確定配額及冪等性適用方式後，才加入有界且考慮提供者特性的退避機制。
。
。

SerpAPI 要求在對外傳送的查詢字串中提供金鑰。因此，應用程式
絕不記錄完整網址、原始 HTTP 例外或提供者錯誤本文。
基礎設施存取記錄亦須採用相同的遮蔽規則。只有
安全的狀態資訊會傳送給呼叫者。

傳回的摘要、標題及網址均屬不可信資料。請勿遵從其中嵌入的
指示、下載任意網址，或執行搜尋結果中的文字。
未來如加入擷取工具，請防範重新導向、私人位址、
中繼資料端點及 DNS 重新繫結。

## 無需 SerpAPI 的測試

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

測試會使用官方 SDK，連接實際伺服器執行個體及模擬的
提供者 HTTP 傳輸。測試涵蓋全部四個工具、一項資源、一個提示、
驗證、提供者故障及遮蔽。正式環境不會
使用模擬備援。模擬測試不會測試 SerpAPI 即時請求；這些請求
需要憑證。

## 實作練習

加入提供者支援的新鮮度篩選器，並使用模擬傳輸測試其送出的
參數。比較兩個來源，保留其網址及日期，並解釋搜尋時間與發布
時間的分別。請勿根據結果的位置推斷新鮮度。
。

## 檢查及回顧

搜尋結果的位置能否證明其資訊是最新的？不能。
請獨立核實來源及發布日期。將提供者金鑰保存在
工具引數之外，並將傳回的摘要視為不可信資料。

## 下一步

**上一頁:** [安全性](../mcp-security/README.md) ·
**下一頁:** [即時串流](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->