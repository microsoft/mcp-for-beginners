# 回傳多模態 MCP 內容

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和 `mcp` **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含設定、下載，
以及雲端佈建。請先完成 [模組 09](../../09-CaseStudy/README.md),
接著準備 [本機測試環境](../README.md#run-and-validate).
多模態內容會結合文字、圖片和音訊等格式。
MIME 類型會識別內容格式，例如 `image/png`.
伺服器端請求偽造 (SSRF) 會導致伺服器擷取非預期的
網路目的地。
脈衝碼調變 (PCM) 會將聲音表示為一連串數位取樣。

## 學習目標

- 區分影像/與音訊傳輸，以及模型分析或生成。
- 從單一工具回傳多個具型別的內容區塊。
- 保留 MIME 類型，並驗證承載資料的大小與來源。
- 為非文字輸出設計易於存取的文字替代內容。

## 執行範例

這個 `media_preview` 工具位於 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
會回傳實際的 `CallToolResult` 其中包含文字、以 base64 編碼的 PNG，以及
一段簡短的 PCM WAV。SDK 會序列化 `mimeType` 以及必要的
`resultType: "complete"` 欄位。

媒體明確是 <strong>合成的</strong>: 一張一像素圖片和 0.1 秒的
靜音。這並非聲稱具備影像理解、語音辨識或即時
供應商生成。隨附文字會準確描述回傳的內容。

從 `05-AdvancedTopics`執行：

```powershell
python -m pytest tests\test_advanced.py -q
```

官方 SDK 用戶端會呼叫該工具；測試會解碼回傳的圖片
和 WAV、檢查 PNG 簽章，並讀取音訊影格數。若要互動探索
伺服器，請設定 MCP 主機，使用
`samples\advanced_server.py` 相同的 Python 環境。
預期 pytest 會顯示通過/／失敗摘要；測試通過只確認此測試資料的
承載內容，而非模型能理解這些內容。如果 `mcp` 無法匯入，
請在 [模組設定](../README.md#run-and-validate).

## 分析與生成的界線

MCP 內容區塊負責傳輸具型別的資料。供應商仍必須執行影像
分析、轉錄或合成。請使用支援該模態及其文件所述 API 的已設定部署。不要假設任何聊天或
Responses 模型都支援音訊或圖片生成。
The

直接供應商 [課程示範了憑證](../mcp-sampling/README.md) 隔離，以及透過經過測試的文字生成工具注入供應商。新增媒體供應商時，也應套用
這些界線：測試確切的請求格式、
模型
部署能力、回應轉換和錯誤處理路徑。本機/範例不會測試即時圖片或音訊的分析與生成；這些功能
需要已設定的供應商。
安全性與易用性

## 將支援的 MIME 類型列入允許清單，並在解碼

處理前驗證承載資料。/設定編碼大小、解碼後尺寸、音訊長度及供應商
成本的限制。未經授權且未實施 SSRF 控制時，不要載入任意路徑或追蹤模型提供的媒體 URL。按部署需求
掃描或隔離不受信任的編解碼器。
將嵌入文字與轉錄語音視為不受信任的輸入。它們可能包含
指令，但這些指令不能凌駕應用程式政策。

敏感媒體不要寫入記錄，且在傳送至外部供應商前取得同意。回傳有意義的文字替代內容，並保留來源
歸屬資訊與時間戳記
（適用時）。
練習
將合成圖片替換為列入允許清單的本機測試資料。新增大小

## 限制，以及無效承載資料和 MIME 類型的測試。接著設計一個

以供應商為基礎的轉錄工具，明確規定資料保留和核准
要求；在實際測試即時 API 前，不要標示為已驗證。
檢查與回顧
接收到 PNG 內容區塊，是否代表模型解讀了圖片？不是。

## MCP 負責傳輸具型別的內容；分析則由另一個模型或供應商執行。測試資料包含一個合成像素、靜音，以及一段文字

替代內容，描述了這些內容。
接下來
上一頁
整合

## 下一頁

**明確脈絡:** [若要複習授權內容，請重新閱讀](../mcp-integration/README.md) ·
**階段 3 OAuth 課程:** [上一頁](../mcp-root-contexts/README.md).
下一頁 [階段 3 OAuth 課程](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->