# 使用 MCP 實作 Azure Content Safety

本課程以 [MCP 規格 2026-07-28][mcp-spec].
套用目前的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [官方安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
本文說明的是整合模式，而非可執行的 Azure SDK 實作。
隨附的本機授權範例不會部署任何 Azure 資源。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中階設計參考。 **預估時間:** 20 分鐘，
不含設定時間。

**先備知識:** 請閱讀 [Azure Content Safety 概念](./azure-content-safety.md)
並完成 [安全性課程](./README.md). <strong>中介軟體</strong> 是
在請求處理過程中執行的程式碼；而 <strong>分類器</strong> 會分析內容是否存在
潛在風險。分類器的結果不會授予授權。請參閱
[進階術語](./README.md#terms-for-the-advanced-references) 以了解 OAuth
請求術語。本頁說明檢查應放置的位置；這不是可執行的
Azure SDK 實作。請使用連結的 Azure 快速入門指南來設定服務。

## 學習目標

閱讀本設計參考後，您將能夠：

- 在請求流程中安排內容檢查與授權。
- 說明必要的檢查逾時時應採取的措施。

> **所因應的 OWASP MCP 風險**: [MCP06 - 意圖流程遭竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

為了強化 MCP 對提示注入、工具中毒及其他 AI 特有漏洞的防護，強烈建議整合 Azure Content Safety。此實作指南符合 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O Security。

## 與 MCP 伺服器整合

若要將 Azure Content Safety 整合至 MCP 伺服器，請在請求處理管線中將內容安全篩選器加入為中介軟體：

1. 在伺服器啟動期間初始化篩選器。
2. 驗證每個請求、驗證範圍與引數，並檢查其
   `Host`, `Origin`、保留的 `_meta`，以及鏡像的 HTTP 標頭。
3. 在執行工具前檢查不受信任的內容。讓作業權限
   與內容分類器的判定彼此獨立。
4. 在傳回內容前檢查輸出，包括從下游工具
   取得的內容。保留通訊協定的 `resultType` 封套。
5. 記錄經編修的安全性事件，並針對違反政策的情況發出警示，但不要
   記錄權杖、個人資料或未經處理的敏感內容。
6. 檢查失敗時，停止受保護的動作並傳回明確的
   錯誤。絕不可假裝安全檢查已通過而繼續執行。

MCP `2026-07-28` 沒有初始化交握或通訊協定工作階段。請使用
`server/discover` 以及明確的引數或與主體繫結的控制代碼。對於
MRTR，請在每次重試時重新授權並檢查內容；在使用受保護的內容前
`requestState` 先驗證。請參閱
[請求模型檢查清單](./README.md#secure-the-current-request-model).

內容檢查有助於識別不安全或帶有對抗性的文字，但無法
保證偵測出工具中毒、資料外洩或有害內容。
請將工具完整性檢查、存取控制和輸出處理作為獨立的
防禦措施。

## 檢查失敗路徑

假設檢查服務在工具執行某項政策要求先行檢查的動作前逾時，
請停止該動作並傳回明確的錯誤，切勿將逾時視為檢查通過。只有在
新請求獲得授權且檢查成功後，才重試。
。

## Azure Content Safety 整合最佳實務

1. <strong>自訂封鎖清單</strong>: 建立專用於 MCP 注入模式的自訂封鎖清單
2. <strong>嚴重性調整</strong>: 根據您的特定使用案例和風險承受度調整嚴重性閾值
3. <strong>全面涵蓋</strong>: 對所有輸入和輸出套用內容安全檢查
4. <strong>快取</strong>: 依內容、政策/模型版本和
   租用戶界線為快取鍵。遵守 `ttlMs`/`cacheScope` MCP 結果的要求；不要重複使用
   其他主體的快取內容或授權判定。
5. <strong>失敗處理</strong>: 對要求檢查的作業採取失敗時拒絕的策略，
   在服務逾時或無法使用時傳回明確錯誤
6. <strong>使用者回饋</strong>: 因安全疑慮封鎖內容時，向使用者提供清楚的回饋
7. <strong>持續改進</strong>: 根據新興威脅定期更新封鎖清單和模式

分類器無法可靠地防止所有提示注入。請將通過檢查的
內容仍視為不受信任；落實最低權限原則，解析符號連結後再限制
檔案系統存取，並讓敏感動作保留人工核准流程。

## 其他資源

### OWASP MCP 安全性指南
- [OWASP MCP Azure 安全性指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP Top 10，並提供 Azure 實作方式
- [MCP06 - 提示注入](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 詳細的提示注入緩解模式
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - 實作型 Camp 3：I/O Security 涵蓋內容安全

### Azure 文件
- [Azure Content Safety 概觀](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety 快速入門](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 重點摘要

將內容檢查作為獨立層；必要的檢查
失敗時，停止受保護的動作。持續授權請求並限制工具存取。

## 接下來

- 上一頁： [Azure Content Safety 概念](./azure-content-safety.md)
- 返回： [安全性課程](./README.md)
- 繼續核心學習旅程： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->