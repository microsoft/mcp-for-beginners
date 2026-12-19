# 使用 Azure Content Safety 加強 MCP 安全性

本課程以 [MCP specification 2026-07-28][mcp-spec].
請先套用現行的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
再加入內容檢查。內容篩選只是其中一層防禦，
並不能證明某項操作已獲授權，亦不能證明工具輸出是安全的。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 初階至中階概念。 **預計時間:** 20 分鐘，
不包括設定時間。

**先修條件:** 請先完成 [安全課程](./README.md) 。
<strong>越獄嘗試</strong> 是指試圖令 AI 系統忽略其安全防護措施。
內容檢查會檢查文字是否存在風險；但它不會判斷呼叫者
是否有權限。本概念毋須 Azure 帳戶或部署。

## 學習目標

閱讀本概念後，你將能夠：

- 描述內容檢查如何協助識別有風險的文字。
- 解釋為何檢查結果合格並不能取代授權。

有關 JWT 和 MRTR，請參閱 [進階術語](./README.md#terms-for-the-advanced-references).

> **所應對的 OWASP MCP 風險**: [MCP06 - 意圖流程顛覆](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety 提供多種強大的工具，可加強 MCP 實作的安全性。如要親身體驗實作方式，請參閱 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O Security。

## Prompt Shields

Microsoft 的 AI Prompt Shields 有助偵測直接及間接的提示注入
嘗試，方式包括：

1. <strong>進階偵測</strong>: 運用機器學習識別嵌入內容中的惡意指令。
2. **Spotlighting**: 轉換輸入文字，協助 AI 系統區分有效指令與外部輸入。
3. <strong>分隔符和資料標記</strong>: 標示受信任資料與不受信任資料之間的界線。
4. **整合 Content Safety**: 與 Azure AI Content Safety 協作，偵測越獄嘗試和有害內容。
5. <strong>持續更新</strong>: Microsoft 定期更新防護機制，以應對新興威脅。

## 在 MCP 中實作 Azure Content Safety

應用程式可結合多項控制措施：
- 處理前掃描輸入
- 傳回前驗證輸出
- 使用封鎖清單識別已知有害模式
- 運用 Azure 持續更新的內容安全模型

## 保留要求與信任邊界

分別授權每項要求。驗證所需的 `_meta` 欄位
及 HTTP `MCP-Protocol-Version`, `Mcp-Method`，以及適用的 `Mcp-Name`
標頭，然後才進行派送。MCP 並沒有交握或協定工作階段。
使用 `server/discover`、明確的工具引數，以及與主體繫結的狀態
控制代碼，詳情請參閱 [模組檢查清單](./README.md#secure-the-current-request-model).

即使分類器判定檢索到的文件及工具輸出沒有問題，仍須將其
視為不受信任的資料。限制工具權限，限制檔案系統存取，
並要求敏感操作須經批准。偵測器可能會漏掉注入；
絕不能因此授予新權限，亦不能取代 JWT/範圍驗證。
MRTR 重試時，必須重新進行授權及內容檢查。

## 檢查理解程度

某位已獲授權的呼叫者要求摘要一份檢索到的文件。內容
檢查服務未有標示該文件，但文件內含有一項指令，要求將其他檔案
傳送到別處。助理應否傳送這些檔案？

**答案:** 不應。偵測器可能會漏掉攻擊，而檢查結果合格並不會
授予傳送檔案的權限。應將該文件視為不受信任，並另外
確認所提議操作已獲授權，並在適當情況下要求批准。

## Azure Content Safety 資源

如欲進一步了解如何在 MCP 伺服器中實作 Azure Content Safety，請參閱以下官方資源：

1. [Azure AI Content Safety 文件](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety 的官方文件。
2. [Prompt Shield 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 了解如何防止提示注入攻擊。
3. [Content Safety API 參考](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - 實作 Content Safety 的詳細 API 參考。
4. [快速入門：使用 C 的 Azure Content Safety#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - 使用 C 的快速實作指南#.
5. [Content Safety 用戶端程式庫](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 適用於多種程式語言的用戶端程式庫。
6. [偵測越獄嘗試](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 有關偵測及防止越獄嘗試的具體指引。
7. [Azure AI 安全性最佳實務](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 深度防禦指引，包括內容篩選和 Prompt Shields。

如欲了解更深入的實作方式，請參閱我們的 [Azure Content Safety 實作指南](./azure-content-safety-implementation.md).

## 重點

內容檢查有助識別有風險的文字，但不會令不受信任的內容
變成已獲授權的指令。

## 下一步

- 上一頁： [安全課程](./README.md)
- 可選的下一步： [Azure Content Safety 實作模式](./azure-content-safety-implementation.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->