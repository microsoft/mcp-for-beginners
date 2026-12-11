# 返回多模態 MCP 內容

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及 `mcp` **2.3.0**, 並固定在
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括環境設定、下載
及雲端資源配置。請先完成 [模組 09](../../09-CaseStudy/README.md),
然後準備 [本機測試環境](../README.md#run-and-validate).
多模態內容結合文字、圖像及音訊等格式。
MIME 類型用來識別內容格式，例如 `image/png`.
伺服器端請求偽造 (SSRF) 會導致伺服器擷取非預期的
網絡目的地。
脈衝編碼調變 (PCM) 會將聲音表示為一系列數碼取樣。

## 學習目標

- 區分圖像/音訊傳輸與模型分析或生成。
- 讓單一工具傳回多個具類型的內容區塊。
- 保留 MIME 類型，並驗證承載資料的大小及來源。
- 為非文字輸出設計無障礙文字替代內容。

## 執行範例

該 `media_preview` 中的工具 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
會傳回實際的 `CallToolResult` 其中包含文字、以 base64 編碼的 PNG，以及
一段簡短的 PCM WAV。SDK 會序列化 `mimeType` 及所需的
`resultType: "complete"` 欄位。

媒體明確地屬於 <strong>合成內容</strong>: 一個像素的圖像及 0.1 秒的
靜音。這並不代表圖像理解、語音識別或即時
供應商生成。隨附文字會準確描述所傳回的內容。

在 `05-AdvancedTopics`中執行：

```powershell
python -m pytest tests\test_advanced.py -q
```

官方 SDK 用戶端會呼叫該工具；測試會解碼傳回的圖像
及 WAV、檢查 PNG 簽署，並讀取音訊影格數。若要互動探索
伺服器，請將 MCP 主機設定為使用
`samples\advanced_server.py` 相同的 Python 環境啟動。
預期會看到 pytest 的通過/／失敗摘要；測試通過只可確認此測試夾具的
承載資料，而非模型能理解這些內容。如果無法匯入 `mcp` ，請
在 [模組設定中](../README.md#run-and-validate).

## 分析與生成的界線

MCP 內容區塊負責傳輸具類型的資料。供應商仍須執行圖像
分析、轉錄或合成。請使用已設定且
支援該模態及其文件所述 API 的部署。不要假設任何聊天或
Responses 模型都支援音訊或圖像生成。

該 [直接供應商課程](../mcp-sampling/README.md) 示範了憑證
隔離及供應商注入，並使用經測試的文字生成工具。新增媒體供應商時，請沿用
這些界線：測試確切的請求格式、
模型/部署能力、回應轉換及錯誤處理流程。本機
範例不會測試即時圖像或音訊分析及生成；這些功能
需要已設定的供應商。

## 安全與易用性

將支援的 MIME 類型加入允許清單，並在處理前/驗證承載資料。
設定編碼大小、解碼後尺寸、音訊時長及供應商
費用的上限。未經授權並採取 SSRF 防護措施前，不要載入任意路徑或追蹤模型提供的媒體 URL。請按部署
需要掃描不受信任的編解碼器，或將其隔離。
。

將嵌入的文字及轉錄語音視為不受信任的輸入。它們可能包含
指令，但這些指令不能凌駕於應用程式政策之上。
不要在日誌中保留敏感媒體；將媒體傳送至外部供應商前，須先取得同意。
提供有意義的文字替代內容，並在適用時保留來源
歸屬及時間戳記。

## 練習

以加入允許清單的本機測試夾具取代合成圖像。加入大小
上限，並測試無效承載資料及 MIME 類型。然後設計一個由供應商支援的
轉錄工具，明確訂定資料保留及審批
要求；在實際測試即時 API 前，不要將其標示為已驗證。

## 檢查與回顧

收到 PNG 內容區塊是否代表模型已解讀圖像？不是。
MCP 只會傳輸具類型的內容；分析工作由另一個模型或供應商
執行。測試夾具包含一個合成像素、靜音，以及一段
描述兩者的文字替代內容。

## 下一步

**上一頁:** [整合](../mcp-integration/README.md) ·
**下一頁:** [明確上下文](../mcp-root-contexts/README.md).
如要重溫授權，請返回 [階段 3 OAuth 課程](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->