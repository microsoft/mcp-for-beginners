# 使用 MCP 實作 Azure Content Safety

本課程以 [MCP 規格 2026-07-28][mcp-spec].
套用目前的 [授權需求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [官方安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
本文說明的是整合模式，並非可執行的 Azure SDK 實作。
隨附的本機授權範例不會部署任何 Azure 資源。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中階設計參考。 **預估時間:** 20 分鐘，
不含設定時間。

**先決條件:** 閱讀 [Azure Content Safety 概念](./azure-content-safety.md)
並完成 [安全性課程](./README.md). <strong>中介軟體</strong> 是指
在要求處理期間執行的程式碼；而 <strong>分類器</strong> 會分析內容是否包含
潛在風險。分類器的結果不會授予授權。請參閱
[進階術語](./README.md#terms-for-the-advanced-references) 了解 OAuth
要求術語。本頁說明檢查應放在哪裡；這不是可執行的
Azure SDK 實作。請使用連結中的 Azure 快速入門來設定服務。

## 學習目標

閱讀本設計參考後，您將能夠：

- 在要求流程中安排內容檢查與授權。
- 說明必要的檢查逾時時該如何處理。

> **所因應的 OWASP MCP 風險**: [MCP06 - 意圖流程遭竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

為了強化 MCP 安全性，防範提示注入、工具中毒及其他 AI 特有漏洞，強烈建議整合 Azure Content Safety。本實作指南符合 [MCP Security Summit 工作坊 (領航員)](https://azure-samples.github.io/sherpa/) 訓練營 3：I/O 安全性。

## 與 MCP 伺服器整合

若要將 Azure Content Safety 整合至 MCP 伺服器，請在要求處理管線中將內容安全篩選器加入為中介軟體：

1. 在伺服器啟動期間初始化篩選器。
2. 驗證每個要求、確認範圍與引數，並檢查其
   `Host`, `Origin`、保留的 `_meta`以及鏡像的 HTTP 標頭。
3. 在執行工具前檢查不受信任的內容。將操作權限與內容分類器的判斷
   分開處理。
4. 在傳回內容前檢查輸出內容，包括從下游工具取得的內容。保留通訊協定的
   封套。 `resultType` 。
5. 記錄經過遮蔽的安全事件，並在違反政策時發出警示，但不要
   記錄權杖、個人資料或敏感內容原文。
6. 檢查失敗時，停止受保護的動作並傳回明確的
   錯誤。絕不可假裝安全檢查已通過而繼續執行。

MCP `2026-07-28` 沒有初始化交握程序或通訊協定工作階段。請使用
`server/discover` 以及明確的引數或與主體綁定的控制代碼。若使用
MRTR，請在每次重試時重新授權並檢查內容；使用受保護的
`requestState` 之前先確認它。請參閱
[要求模型檢查清單](./README.md#secure-the-current-request-model).

內容檢查有助於識別不安全或具對抗性的文字，但無法
保證偵測到工具中毒、資料外洩或有害內容。
請將工具完整性檢查、存取控制及輸出處理作為獨立的
防禦措施。

## 檢查失敗路徑

假設檢查服務在工具執行政策要求檢查的動作之前逾時
。請停止該動作並傳回明確錯誤，
而非將逾時視為檢查通過。只有在新要求獲得授權且檢查成功後，才重試。
。

## Azure Content Safety 整合最佳實務

1. <strong>自訂封鎖清單</strong>: 建立專門用於 MCP 注入模式的自訂封鎖清單
2. <strong>嚴重性調整</strong>: 根據您的特定使用案例與風險承受度調整嚴重性閾值
3. <strong>全面涵蓋</strong>: 對所有輸入與輸出套用內容安全檢查
4. <strong>快取</strong>: 依據內容、政策/模型版本，以及
   租用戶邊界來索引檢查結果。對 MCP 結果請遵守 `ttlMs`/`cacheScope` ；不可重複使用
   其他主體的快取內容或授權判斷。
5. <strong>失敗行為</strong>: 對於必須檢查的操作，採取失敗時拒絕的原則
   若服務逾時或無法使用，請傳回明確錯誤
6. <strong>使用者回饋</strong>: 當內容因安全疑慮而遭封鎖時，向使用者提供清楚的回饋
7. <strong>持續改進</strong>: 根據新興威脅定期更新封鎖清單與模式

分類器無法可靠地防止所有提示注入。請將通過檢查的
內容視為不受信任，實施最低權限原則，解析符號連結後再限制檔案系統存取，
並對敏感操作保留人工核准。

## 其他資源

### OWASP MCP 安全性指南
- [OWASP MCP Azure 安全性指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP Top 10，並提供 Azure 實作方式
- [MCP06 - 提示注入](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 詳細的提示注入緩解模式
- [MCP Security Summit 工作坊](https://azure-samples.github.io/sherpa/) - 實作訓練營 3：I/O 安全性涵蓋內容安全

### Azure 文件
- [Azure Content Safety 概觀](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety 快速入門](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 重點摘要

將內容檢查作為獨立層，並在必要的檢查失敗時停止受保護的
動作。仍須授權要求並限制工具存取。

## 接下來

- 上一頁： [Azure Content Safety 概念](./azure-content-safety.md)
- 返回： [安全性課程](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->