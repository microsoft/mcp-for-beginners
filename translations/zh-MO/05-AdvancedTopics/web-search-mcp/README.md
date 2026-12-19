# 建立網絡搜尋 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及 `mcp` **2.3.0**. 查找 `httpx`, `pydantic`,
及 `python-dotenv` 模組中的 [已鎖定的 requirements](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計 60–120 分鐘**, 不包括設定、下載及
雲端資源配置。完成 [模組 09](../../09-CaseStudy/README.md).
現場練習亦需要 SerpAPI 帳戶及金鑰；如沒有，可使用以下模擬
測試。
MIME 類型會在未來的工具擷取頁面時識別內容格式。

## 學習目標

- 整合外部 API，而不向模型暴露其憑證。
- 提供網絡、新聞、產品及答案證據工具。
- 傳回包含來源 URL 及可用時間戳記的結構化結果。
- 將供應商故障（包括速率限制）顯示為工具錯誤。
- 執行自動及互動式官方 SDK 用戶端。

## 架構

此 [用戶端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 啟動 [伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 透過 stdio。
`Client(..., mode="2026-07-28")` 使用現代化探索及每個請求的
中繼資料，而非初始化交握。 `SearchProvider` 擁有一個已集區化的
HTTP 連線，並從單一固定的 HTTPS 端點讀取 SerpAPI 資料。

| 工具 | 輸入 | 證據 |
| --- | --- | --- |
| `general_search` | `query`，可選 `num_results` | 自然搜尋結果 |
| `news_search` | `query`，可選 `num_results` | 新聞及日期 |
| `product_search` | `query`，可選 `num_results` | 價格及評分 |
| `qna` | `question` | 答案證據或自然搜尋摘要 |

工具最多接受 500 個查詢字元及 1 至 10 個結果。空白或只含空格的
查詢會失敗。成功但結果為空的搜尋，與供應商錯誤並不相同。
搜尋結果並非證據：請核實主張，並在傳遞給模型時保留
引用。

## 設定及執行

從 `05-AdvancedTopics`開始，建立虛擬環境並安裝相依項目：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

從自己的帳戶取得 SerpAPI 金鑰。建立一個不受版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案，加入以下項目，並以你的金鑰取代
佔位符：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

伺服器啟動時會載入此檔案。不要提交此檔案、將金鑰放入筆記本，
或將金鑰作為工具引數傳入。即時請求可能會消耗你的
供應商配額或產生費用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

用戶端會啟動自己的子程序；不要在另一個終端機啟動第二個伺服器。
如要設定其他 MCP 主機，請使用環境中的 Python 可執行檔，以及
的絕對路徑 `server.py` 作為 stdio 指令。缺少憑證時
會明確地在啟動時失敗。伺服器只為測試匯入其 factory 時，
並不需要金鑰。

自動化用戶端會列印所選協定、工具名稱，以及每次搜尋的
結構化結果。在互動模式下，輸入列出的工具
名稱，然後輸入查詢；提交空白工具名稱即可退出。如啟動時顯示
缺少金鑰，請在啟動用戶端前 `SERPAPI_KEY` 放入不受版本控制的
`05-AdvancedTopics/web-search-mcp/.env` 檔案；
目前的用戶端不會從終端機轉送該變數。
供應商結果各有不同，供應商故障會如實報告，而不會
以示例結果取代。

## 目前的協定功能

除四項工具外，伺服器亦會發布 `search://readme` 資源
及 `research_plan` 提示。SDK 會提供結構描述、 `resultType`快取提示，以及
資源 URI 描述內容；不會授權存取。
探索/清單回應在同一程序中保持穩定。

伺服器不使用已棄用的 Roots、Sampling 或 Logging。標準
Python 日誌會輸出至 stderr，stdout 則保留給 MCP 框架。伺服器不會傳送
`logging/setLevel` 或建立 MCP 工作階段。

## 錯誤處理及安全性

供應商逾時、HTTP 故障、格式錯誤的 JSON 及供應商層級錯誤都會
引發 `ToolError`。用戶端會檢查 `is_error` ，並在工具失敗時以失敗狀態退出，而非將錯誤當作成功答案列印。429
回應會顯示；此示例刻意不重試付費請求。
只有在確定配額及
冪等性適用方式後，才加入有界且因應供應商的退避機制。
。

SerpAPI 要求在其輸出的查詢字串中包含金鑰。因此，應用程式
絕不會記錄完整 URL、原始 HTTP 例外或供應商錯誤內容。
基礎架構存取日誌亦須設定相同的遮蔽規則。只有
安全的狀態資訊會傳回呼叫方。

傳回的摘要、標題及 URL 均是不可信資料。不要遵從其中嵌入的
指示、下載任意 URL，或執行搜尋結果中的文字。
任何未來的擷取工具都應防範重新導向、私人地址、
中繼資料端點及 DNS 重新綁定。

## 不使用 SerpAPI 進行測試

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

測試會使用官方 SDK，連接真實伺服器實例及模擬的
供應商 HTTP 傳輸。測試涵蓋全部四項工具、一項資源、一個提示、
驗證、供應商故障及遮蔽。正式環境沒有
模擬後備方案。模擬測試不會測試即時 SerpAPI 請求，這些請求
需要憑證。

## 動手練習

加入供應商支援的新鮮度篩選器，並使用模擬傳輸測試其傳出的
參數。比較兩個來源，保留其
URL 及日期，並解釋搜尋時間與發布
時間的分別。不要根據結果排序位置推斷新鮮度。

## 檢查及回顧

搜尋結果的位置能證明其資訊是最新的嗎？不能。
請獨立核實來源及發布日期。將供應商金鑰
保留在工具引數之外，並將傳回的摘要視為不可信資料。

## 下一步

**上一課:** [安全性](../mcp-security/README.md) ·
**下一課:** [即時串流](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->