# 進階 MCP 安全性與 Azure Content Safety

本課程以 [MCP 規格 2026-07-28][mcp-spec].
請先應用現行的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
然後才加入內容檢查。內容過濾只是其中一層防禦，
並不能證明某項操作已獲授權，亦不能證明工具輸出是安全的。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 初級至中級概念。 **預計時間:** 20 分鐘，
不包括設定時間。

**先備條件:** 請先完成 [安全性課程](./README.md) 。
<strong>越獄嘗試</strong> 是試圖令 AI 系統忽略其防護措施。
內容檢查會檢查文字中的風險，但不會判斷呼叫者
是否有權限。本概念無需 Azure 帳戶或部署。

## 學習目標

閱讀本概念後，你將能夠：

- 描述內容檢查如何協助識別有風險的文字。
- 解釋為何檢查結果合格並不能取代授權。

有關 JWT 和 MRTR，請參閱 [進階術語](./README.md#terms-for-the-advanced-references).

> **涉及的 OWASP MCP 風險**: [MCP06 - 意圖流程顛覆](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety 提供多種強大工具，可提升 MCP 實作的安全性。如欲親身體驗實作，請參閱 [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O Security。

## Prompt Shields

Microsoft 的 AI Prompt Shields 有助偵測直接及間接的提示注入
嘗試：

1. <strong>進階偵測</strong>: 使用機器學習識別內容中嵌入的惡意指令。
2. **Spotlighting**: 轉換輸入文字，協助 AI 系統區分有效指令與外部輸入。
3. <strong>分隔符號和資料標記</strong>: 標示可信與不可信資料之間的界線。
4. **Content Safety 整合**: 與 Azure AI Content Safety 配合，偵測越獄嘗試和有害內容。
5. <strong>持續更新</strong>: Microsoft 定期更新防護機制，以應對新出現的威脅。

## 使用 MCP 實作 Azure Content Safety

應用程式可結合多種控制措施：
- 處理輸入前先進行掃描
- 返回輸出前先進行驗證
- 使用封鎖清單處理已知的有害模式
- 善用 Azure 持續更新的內容安全模型

## 維持請求和信任邊界

獨立授權每項請求。驗證所需的 `_meta` 欄位
及 HTTP `MCP-Protocol-Version`, `Mcp-Method`，以及適用的 `Mcp-Name`
標頭，然後才分派請求。MCP 沒有握手或通訊協定工作階段。
使用 `server/discover`、明確的工具引數，以及與主體綁定的狀態
控制代碼，如 [模組檢查清單](./README.md#secure-the-current-request-model).

所述。即使分類器接受了擷取的文件及工具輸出，
仍須將它們視為不可信資料。限制工具權限，將檔案系統存取限制在隔離環境，
並要求敏感操作須經批准。偵測器可能會漏掉注入內容；
它絕不可授予新權限，亦不可取代 JWT/範圍驗證。
MRTR 重試時，必須重新授權並進行內容檢查。

## 檢查你是否理解

已獲授權的呼叫者要求摘要一份擷取的文件。內容
檢查服務沒有標示該文件，但文件中包含一項指令，要求將其他檔案
傳送到別處。助理應否傳送這些檔案？

**答案:** 不應。偵測器可能會漏掉攻擊，而檢查結果合格並不會
授予傳送檔案的權限。應將該文件視為不可信資料，並另行
授權，以及在適當情況下，就建議的操作徵求批准。

## Azure Content Safety 資源

如欲進一步了解如何在 MCP 伺服器中實作 Azure Content Safety，請參閱以下官方資源：

1. [Azure AI Content Safety 文件](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety 官方文件。
2. [Prompt Shield 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 了解如何防止提示注入攻擊。
3. [Content Safety API 參考](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - 實作 Content Safety 的詳細 API 參考。
4. [快速入門：使用 C 的 Azure Content Safety#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - 使用 C 的快速實作指南#.
5. [Content Safety 用戶端程式庫](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 適用於多種程式語言的用戶端程式庫。
6. [偵測越獄嘗試](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 有關偵測及防止越獄嘗試的具體指引。
7. [Azure AI 安全性最佳實務](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 深度防禦指引，包括內容過濾和 Prompt Shields。

如欲了解更深入的實作，請參閱我們的 [Azure Content Safety 實作指南](./azure-content-safety-implementation.md).

## 重點

內容檢查有助識別有風險的文字，但不會令不可信內容
變成已獲授權的指令。

## 下一步

- 上一頁： [安全性課程](./README.md)
- 可選的下一步： [Azure Content Safety 實作模式](./azure-content-safety-implementation.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路徑： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->