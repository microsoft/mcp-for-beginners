# 建置網頁搜尋 MCP 伺服器

本課程使用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和 `mcp` **2.3.0**. 請在模組的 `httpx`, `pydantic`,
和 `python-dotenv` 版本中查看 [固定版本需求](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md).
實作也需要 SerpAPI 帳戶和金鑰；如果沒有，請使用下方的模擬
測試。
MIME 類型會識別未來工具擷取網頁時所用的內容格式。

## 學習目標

- 整合外部 API，但不向模型暴露其憑證。
- 提供網頁、新聞、產品和答案佐證工具。
- 回傳包含來源 URL 和可用時間戳記的結構化結果。
- 將提供者錯誤（包括速率限制）呈現為工具錯誤。
- 執行自動化及互動式官方 SDK 用戶端。

## 架構

此 [用戶端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 會透過 stdio 啟動 [伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 。
`Client(..., mode="2026-07-28")` 使用新版探索機制和每個請求的
中繼資料，而非初始化交握。 `SearchProvider` 負責管理共用的
HTTP 連線，並從單一固定的 HTTPS 端點讀取 SerpAPI 資料。

| 工具 | 輸入 | 佐證 |
| --- | --- | --- |
| `general_search` | `query`，可選 `num_results` | 自然搜尋結果 |
| `news_search` | `query`，可選 `num_results` | 新聞與日期 |
| `product_search` | `query`，可選 `num_results` | 價格與評分 |
| `qna` | `question` | 答案佐證或自然搜尋摘要 |

工具接受最多 500 個查詢字元和 1 到 10 筆結果。空白或只含空格的
查詢會失敗。成功搜尋但沒有結果，與提供者錯誤並不相同。
搜尋結果不能當作證明：請交叉查證主張，並在傳遞給模型時保留
引用來源。

## 設定與執行

在 `05-AdvancedTopics`中建立虛擬環境並安裝相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

請從自己的帳戶取得 SerpAPI 金鑰。建立一個未納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案，加入以下項目，並以你的金鑰取代
預留位置：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

伺服器啟動時會載入此檔案。請勿提交此檔案、將金鑰放入筆記本，
或將金鑰當作工具引數傳入。即時請求可能會消耗提供者配額或產生
費用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

用戶端會啟動自己的子程序；請勿在另一個終端機啟動第二個伺服器。
若要設定其他 MCP 主機，請使用環境中的 Python 執行檔，以及
的絕對路徑，作為 stdio 指令。缺少憑證時， `server.py` 啟動會明確失敗。伺服器不要求金鑰就能匯入
其工廠函式以供測試使用。
。

自動化用戶端會列印所選通訊協定、工具名稱，以及每次搜尋的
結構化結果。在互動模式中，輸入清單中的工具
名稱，接著輸入查詢；若要離開，請提交空白的工具名稱。如果啟動時顯示
缺少金鑰，請在啟動用戶端前，將 `SERPAPI_KEY` 放入未納入版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案；
目前的用戶端不會將該變數從終端機轉送過去。
提供者結果會有所不同；若提供者發生錯誤，系統會回報錯誤，而不會
以範例結果取代。

## 目前的通訊協定功能

除了四種工具外，伺服器也會發布 `search://readme` 資源
和 `research_plan` 提示。SDK 會提供結構描述、 `resultType`以及
快取提示。資源 URI 用來描述內容；它們不會授權存取。
探索/清單回應在同一個程序中會維持穩定。

伺服器不使用已棄用的 Roots、Sampling 或 Logging。標準
Python 記錄會輸出至 stderr，讓 stdout 保留給 MCP 訊框使用。伺服器不會傳送
`logging/setLevel` 或建立 MCP 工作階段。

## 錯誤處理與安全性

提供者逾時、HTTP 失敗、格式錯誤的 JSON，以及提供者層級錯誤都會
引發 `ToolError`。用戶端會檢查 `is_error` ，並在工具失敗時以失敗狀態結束，
而不是將錯誤當成成功答案列印出來。429 回應會顯示出來；此範例刻意不重試付費請求。
只有在確認配額和冪等性如何適用後，才加入有界且依提供者特性調整的
退避機制。
。

SerpAPI 要求在對外送出的查詢字串中附上金鑰。因此，應用程式
絕不記錄完整 URL、原始 HTTP 例外或提供者錯誤本文。
請依照相同的遮蔽規則設定基礎架構存取記錄。只有
安全的狀態資訊會傳回呼叫端。

回傳的摘要、標題和 URL 都是不可信資料。請勿遵循其中嵌入的
指示、下載任意 URL，或執行搜尋結果中的文字。
未來若加入擷取工具，請防範重新導向、私人位址、
中繼資料端點和 DNS 重新綁定。

## 不使用 SerpAPI 進行測試

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

測試會使用官方 SDK，對真正的伺服器執行個體和模擬的
提供者 HTTP 傳輸進行測試。測試涵蓋四種工具、資源、提示、
驗證、提供者錯誤和遮蔽。正式環境中沒有
模擬備援機制。模擬測試不會執行即時 SerpAPI 請求；即時請求
需要憑證。

## 動手練習

新增提供者支援的新鮮度篩選條件，並使用模擬傳輸測試送出的
參數。比較兩個來源、保留其 URL 和日期，並說明搜尋時間與發布
時間之間的差異。不要根據結果的位置推斷新鮮度。
。

## 檢查與回顧

搜尋結果的位置能證明其資訊是最新的嗎？不能。
請分別查核來源和發布日期。將提供者金鑰保留在工具引數之外，
並將回傳的摘要視為不可信資料。

## 接下來

**上一頁:** [安全性](../mcp-security/README.md) ·
**下一頁:** [即時串流](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->