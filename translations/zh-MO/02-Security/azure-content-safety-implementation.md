# 使用 MCP 實作 Azure Content Safety

本課程以 [MCP 規範 2026-07-28][mcp-spec].
套用現行的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [官方安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
本文介紹一種整合模式，並非可執行的 Azure SDK 實作。
隨附的本機授權範例不會部署任何 Azure 資源。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級設計參考。 **預計時間:** 20 分鐘，
不包括設定時間。

**先決條件:** 閱讀 [Azure Content Safety 概念](./azure-content-safety.md)
並完成 [安全課程](./README.md). <strong>中介軟件</strong> 是會
在請求處理期間執行的程式碼；而 <strong>分類器</strong> 會分析內容，找出
潛在風險。分類器的結果並不授予授權。請參閱
[進階術語](./README.md#terms-for-the-advanced-references) 了解 OAuth
請求術語。本頁說明檢查應放在哪個位置；這並非可執行的
Azure SDK 實作。請使用連結中的 Azure 快速入門來設定服務。

## 學習目標

閱讀本設計參考後，您將能夠：

- 在請求流程中安排內容檢查和授權。
- 說明必要的檢查逾時時應如何處理。

> **所應對的 OWASP MCP 風險**: [MCP06 - 意圖流程篡改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

為加強 MCP 安全性，抵禦提示注入、工具投毒及其他 AI 特有的漏洞，強烈建議整合 Azure Content Safety。本實作指南符合 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O Security。

## 與 MCP 伺服器整合

若要將 Azure Content Safety 整合至 MCP 伺服器，請在請求處理管線中新增內容安全篩選器作為中介軟件：

1. 在伺服器啟動時初始化篩選器。
2. 驗證每個請求、確認範圍和引數，並檢查其
   `Host`, `Origin`、保留的 `_meta`及鏡像 HTTP 標頭。
3. 在執行工具前檢查不受信任的內容。請將操作權限
   與內容分類器的判斷分開處理。
4. 在傳回內容前先檢查輸出內容，包括從下游工具取得的內容。
   保留協定的 `resultType` 封套。
5. 記錄已刪減資料的安全事件，並在違反政策時發出警示，但不要
   記錄權杖、個人資料或敏感內容原文。
6. 若檢查失敗，請停止受保護的操作並傳回明確的
   錯誤。切勿假設安全檢查已通過而繼續執行。

MCP `2026-07-28` 沒有初始化交握或協定工作階段。請使用
`server/discover` 以及明確引數或與主體繫結的控制代碼。對於
MRTR，請在每次重試時重新授權並檢查內容；使用受保護的
`requestState` 內容前先加以驗證。請參閱
[請求模型檢查清單](./README.md#secure-the-current-request-model).

內容檢查有助識別不安全或帶有敵意的文字，但無法
保證偵測到工具投毒、資料外洩或有害內容。
請另行採用工具完整性檢查、存取控制及輸出處理作為
防禦措施。

## 檢查失敗路徑

假設檢查服務在工具執行某項政策要求必須檢查的操作前逾時
。請停止該操作並傳回明確錯誤，切勿將逾時視為檢查通過。只有在
新的請求獲得授權且檢查成功後，才可重試。
。

## Azure Content Safety 整合的最佳做法

1. <strong>自訂封鎖清單</strong>: 建立專門針對 MCP 注入模式的自訂封鎖清單
2. <strong>嚴重程度調整</strong>: 根據您的特定用途和風險承受能力調整嚴重程度閾值
3. <strong>全面覆蓋</strong>: 對所有輸入和輸出套用內容安全檢查
4. <strong>快取</strong>: 按內容、政策/模型版本及
   租戶界限為檢查結果建立索引。請遵守 `ttlMs`/`cacheScope` MCP 結果的相關要求；切勿重用
   其他主體的快取內容或授權決定。
5. <strong>失敗處理方式</strong>: 對要求檢查的操作採取關閉式失敗處理
   ，在服務逾時或無法使用時傳回明確錯誤
6. <strong>使用者意見</strong>: 因安全疑慮而封鎖內容時，向使用者提供清晰的說明
7. <strong>持續改進</strong>: 根據新興威脅定期更新封鎖清單和模式

分類器無法可靠地防止所有提示注入。請將通過檢查的
內容仍視為不受信任，執行最低權限原則，在解析符號連結後限制
檔案系統存取，並對敏感操作保留人工核准。

## 其他資源

### OWASP MCP 安全指引
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP Top 10 及 Azure 實作
- [MCP06 - 提示注入](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 詳細的提示注入緩解模式
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - 實作型 Camp 3：I/O Security 涵蓋內容安全

### Azure 文件
- [Azure Content Safety 概覽](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety 快速入門](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 重點

將內容檢查作為獨立層，並在必要的檢查
失敗時停止受保護的操作。繼續授權請求並限制工具存取。

## 下一步

- 上一頁： [Azure Content Safety 概念](./azure-content-safety.md)
- 返回： [安全課程](./README.md)
- 繼續核心學習旅程： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->