# 使用 Azure Content Safety 強化 MCP 安全性

本課程以 [MCP 規格 2026-07-28][mcp-spec].
請先套用目前的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
再加入內容檢查。內容過濾只是其中一層防禦，
不能證明某項操作已獲授權，也不能證明工具輸出是安全的。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 初階至中階概念。 **預估時間:** 20 分鐘，
不含設定時間。

**先備條件:** 請先完成 [安全性課程](./README.md) 。
<strong>越獄嘗試</strong> 是指試圖讓 AI 系統忽略其安全防護的行為。
內容檢查會檢查文字是否有風險；它不會判斷呼叫端
是否具有權限。此概念不需要 Azure 帳戶或部署。

## 學習目標

閱讀此概念後，您將能夠：

- 說明內容檢查如何協助識別有風險的文字。
- 解釋為何檢查結果通過並不能取代授權。

JWT 和 MRTR 的相關資訊，請參閱 [進階術語](./README.md#terms-for-the-advanced-references).

> **所因應的 OWASP MCP 風險**: [MCP06 - 意圖流程顛覆](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety 提供多種強大的工具，可提升 MCP 實作的安全性。如需實際操作的實作經驗，請參閱 [MCP 安全高峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O Security。

## Prompt Shields

Microsoft 的 AI Prompt Shields 可協助偵測直接與間接的提示注入
嘗試，方法包括：

1. <strong>進階偵測</strong>: 使用機器學習識別嵌入內容中的惡意指令。
2. **Spotlighting**: 轉換輸入文字，協助 AI 系統區分有效指令與外部輸入。
3. <strong>分隔符號與資料標記</strong>: 標示受信任與不受信任資料之間的界線。
4. **整合 Content Safety**: 搭配 Azure AI Content Safety 偵測越獄嘗試與有害內容。
5. <strong>持續更新</strong>: Microsoft 定期更新防護機制，以因應新興威脅。

## 在 MCP 中實作 Azure Content Safety

應用程式可以結合多種控制措施：
- 處理前掃描輸入
- 傳回前驗證輸出
- 使用封鎖清單比對已知的有害模式
- 運用 Azure 持續更新的內容安全模型

## 維護要求與信任邊界

個別授權每項要求。驗證必要的 `_meta` 欄位
與 HTTP `MCP-Protocol-Version`, `Mcp-Method`，以及適用的 `Mcp-Name`
標頭，再進行派送。這裡沒有 MCP 交握或通訊協定工作階段。
使用 `server/discover`、明確的工具引數，以及與主體綁定的狀態
控制代碼，如 [模組檢查清單](./README.md#secure-the-current-request-model).

所述。即使分類器判定擷取的文件與工具輸出可接受，仍應將它們
視為不受信任的資料。限制工具權限，隔離檔案系統的存取，
並要求敏感操作須經核准。偵測器可能會漏掉注入攻擊；
絕不可因此授予新權限，也不可取代 JWT/範圍驗證。
MRTR 重試時必須重新進行授權與內容檢查。

## 確認您是否理解

已授權的呼叫端要求摘要整理擷取的文件。內容
檢查服務未將該文件標記為有風險，但文件中包含一項指令，要求
將其他檔案傳送到別處。助理應該傳送這些檔案嗎？

**答案:** 不應該。偵測器可能會漏掉攻擊，檢查結果通過也不會
授予傳送檔案的權限。請將該文件視為不受信任的資料，並另行
授權；適當時，也應就提議的操作徵求核准。

## Azure Content Safety 資源

若要進一步了解如何在 MCP 伺服器中實作 Azure Content Safety，請參閱以下官方資源：

1. [Azure AI Content Safety 說明文件](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety 的官方說明文件。
2. [Prompt Shield 說明文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 了解如何防止提示注入攻擊。
3. [Content Safety API 參考](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - 實作 Content Safety 的詳細 API 參考。
4. [快速入門：使用 C 的 Azure Content Safety#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - 使用 C 的快速實作指南#.
5. [Content Safety 用戶端程式庫](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 適用於多種程式設計語言的用戶端程式庫。
6. [偵測越獄嘗試](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 偵測並防止越獄嘗試的具體指引。
7. [Azure AI 安全性最佳實務](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 深度防禦指引，包含內容過濾與 Prompt Shields。

如需更深入的實作資訊，請參閱我們的 [Azure Content Safety 實作指南](./azure-content-safety-implementation.md).

## 重點摘要

內容檢查有助於識別有風險的文字，但不會將不受信任的內容
轉變為已獲授權的指令。

## 下一步

- 上一個： [安全性課程](./README.md)
- 選讀下一步： [Azure Content Safety 實作模式](./azure-content-safety-implementation.md)
- 返回： [安全性模組總覽](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->