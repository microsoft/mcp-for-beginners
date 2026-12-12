# 使用 MCP 實作 Azure 內容安全

本課程以 [MCP 規格 2026-07-28][mcp-spec].
為目標，並遵循現行的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [官方安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
本文描述一種整合模式，並非可執行的 Azure SDK 實作。
隨附的本機授權範例不會部署任何 Azure 資源。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級設計參考。 **預計時間:** 20 分鐘，
不包括設定時間。

**先決條件:** 請先閱讀 [Azure 內容安全概念](./azure-content-safety.md)
並完成 [安全課程](./README.md). <strong>中介軟件</strong> 是指
在請求處理期間執行的程式碼；而 <strong>分類器</strong> 會分析內容中是否存在
潛在風險。分類器的結果不會授予授權。請參閱
[進階術語](./README.md#terms-for-the-advanced-references) ，了解 OAuth
請求術語。本文說明檢查應放在哪個位置；這並非可執行的
Azure SDK 實作。請使用連結中的 Azure 快速入門來設定服務。

## 學習目標

閱讀本設計參考後，你將能夠：

- 在請求流程中安排內容檢查和授權。
- 說明必要的檢查逾時時應如何處理。

> **所應對的 OWASP MCP 風險**: [MCP06 - 意圖流程遭篡改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

為加強 MCP 安全性，防範提示注入、工具投毒及其他 AI 特有漏洞，強烈建議整合 Azure 內容安全。此實作指南符合 [MCP 安全峰會工作坊 (嚮導)](https://azure-samples.github.io/sherpa/) 第 3 營：I/O 安全。

## 與 MCP 伺服器整合

若要將 Azure 內容安全整合至 MCP 伺服器，請在請求處理管道中新增內容安全篩選器作為中介軟件：

1. 在伺服器啟動期間初始化篩選器。
2. 驗證每個請求、驗證範圍和引數，並檢查其
   `Host`, `Origin`、保留的 `_meta`，以及鏡像 HTTP 標頭。
3. 在執行工具前檢查不受信任的內容。請將操作權限
   與內容分類器的判斷分開處理。
4. 在傳回內容前檢查輸出內容，包括從下游工具
   取得的內容。保留協定的 `resultType` 封套。
5. 記錄經遮蓋的安全事件，並在違反政策時發出警示，但不要
   記錄權杖、個人資料或未經處理的敏感內容。
6. 檢查失敗時，停止受保護的操作並傳回明確的
   錯誤。絕不可假裝安全檢查已通過而繼續操作。

MCP `2026-07-28` 沒有初始化交握或協定工作階段。請使用
`server/discover` 及明確引數，或與主體繫結的控制代碼。對於
MRTR，請在每次重試時重新授權並檢查內容；使用受保護的
`requestState` 內容前先行驗證。請參閱
[請求模型檢查清單](./README.md#secure-the-current-request-model).

內容檢查有助識別不安全或具對抗性的文字，但無法
保證偵測出工具投毒、資料外洩或有害內容。
請將工具完整性檢查、存取控制及輸出處理作為獨立的
防禦措施。

## 檢查失敗時的處理方式

假設檢查服務在工具執行政策要求必須檢查的操作前逾時，
請停止該操作並傳回明確錯誤，切勿將逾時視作檢查通過。只有在
新請求獲得授權且檢查成功後，才可重試。
」

## 整合 Azure 內容安全的最佳做法

1. <strong>自訂封鎖清單</strong>: 建立專門用於 MCP 注入模式的自訂封鎖清單
2. <strong>嚴重程度調整</strong>: 根據你的特定使用案例和風險承受能力調整嚴重程度門檻
3. <strong>全面覆蓋</strong>: 對所有輸入和輸出套用內容安全檢查
4. <strong>快取</strong>: 根據內容、政策/模型版本，以及
   租戶邊界設定檢查結果的索引鍵。遵守 `ttlMs`/`cacheScope` MCP 結果的相關設定；不要重用
   其他主體的快取內容或授權判斷。
5. <strong>失敗處理方式</strong>: 對要求必須經過檢查的操作採取失敗即封鎖
   的做法；服務逾時或無法使用時，傳回明確錯誤
6. <strong>使用者意見</strong>: 因安全疑慮而封鎖內容時，向使用者提供清晰的說明
7. <strong>持續改進</strong>: 根據新出現的威脅定期更新封鎖清單和模式

分類器無法可靠地防止所有提示注入。即使內容獲接受，仍應視之為
不受信任；實施最低權限原則，在解析符號連結後限制檔案系統存取，
並對敏感操作保留人工核准程序。

## 其他資源

### OWASP MCP 安全指引
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋 OWASP MCP 十大風險及 Azure 實作的完整指南
- [MCP06 - 提示注入](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 詳細的提示注入緩解模式
- [MCP 安全峰會工作坊](https://azure-samples.github.io/sherpa/) - 實作環節第 3 營：I/O 安全涵蓋內容安全

### Azure 文件
- [Azure 內容安全概覽](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI 內容安全快速入門](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 重點摘要

將內容檢查作為獨立層；必要的
檢查失敗時，停止受保護的操作。繼續授權請求並限制工具存取。

## 下一步

- 上一頁： [Azure 內容安全概念](./azure-content-safety.md)
- 返回： [安全課程](./README.md)
- 繼續核心學習路徑： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->