# 使用 Azure Content Safety 強化 MCP 安全性

本課程以 [MCP 規格 2026-07-28][mcp-spec].
套用目前的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全性最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
再加入內容檢查。內容篩選是其中一層防禦，
並不能證明操作已獲授權，也不能證明工具輸出是安全的。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 初階至中階概念。 **預估時間:** 20 分鐘，
不含設定時間。

**先備條件:** 請先完成 [安全性課程](./README.md) 。
<strong>越獄嘗試</strong> 試圖讓 AI 系統忽略其防護措施。
內容檢查會檢查文字是否有風險；但不會判定呼叫者
是否具有權限。此概念不需要 Azure 帳戶或部署。

## 學習目標

閱讀此概念後，您將能夠：

- 說明內容檢查如何協助識別有風險的文字。
- 說明為何檢查結果通過並不能取代授權。

如需了解 JWT 和 MRTR，請參閱 [進階術語](./README.md#terms-for-the-advanced-references).

> **因應的 OWASP MCP 風險**: [MCP06 - 意圖流程遭竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety 提供多種強大的工具，可提升 MCP 實作的安全性。如需親自動手實作的經驗，請參閱 [MCP 安全高峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3：I/O 安全性。

## Prompt Shields

Microsoft 的 AI Prompt Shields 可協助偵測直接與間接的提示詞注入
嘗試，方法包括：

1. <strong>進階偵測</strong>: 運用機器學習識別嵌入內容中的惡意指示。
2. <strong>聚焦標示</strong>: 轉換輸入文字，協助 AI 系統區分有效指示與外部輸入。
3. <strong>分隔符號與資料標記</strong>: 標示信任與不信任資料之間的界線。
4. **整合 Content Safety**: 搭配 Azure AI Content Safety，偵測越獄嘗試與有害內容。
5. <strong>持續更新</strong>: Microsoft 定期更新防護機制，以因應新興威脅。

## 在 MCP 中實作 Azure Content Safety

應用程式可以結合多種控制措施：
- 在處理前掃描輸入
- 在傳回前驗證輸出
- 使用封鎖清單比對已知的有害模式
- 運用 Azure 持續更新的內容安全性模型

## 維護請求與信任邊界

個別授權每個請求。驗證必要的 `_meta` 欄位
與 HTTP `MCP-Protocol-Version`, `Mcp-Method`，以及適用的 `Mcp-Name`
標頭，再進行派送。這裡沒有 MCP 交握或通訊協定工作階段。
使用 `server/discover`、明確的工具引數，以及與主體綁定的狀態
控制項，如 [模組檢查清單](./README.md#secure-the-current-request-model).

所述。即使分類器判定檢索到的文件與工具輸出
可接受，仍應將它們視為不受信任的資料。限制工具權限、鎖定檔案系統存取，
並要求敏感操作經過核准。偵測器可能漏掉注入內容；
絕不能因此授予新權限，也不能取代 JWT/範圍驗證。
MRTR 重試時需要重新授權並再次進行內容檢查。

## 確認您是否理解

已獲授權的呼叫者要求摘要整理一份檢索到的文件。內容
檢查服務沒有標記該文件，但文件中包含一項指示，要將其他檔案
傳送到別處。助理應該傳送這些檔案嗎？

**答案:** 不應該。偵測器可能漏掉攻擊，而且檢查結果通過並不會
授予傳送檔案的權限。請將該文件視為不受信任的資料，並另外
授權該動作；適當時，應先取得核准。

## Azure Content Safety 資源

如需進一步了解如何在 MCP 伺服器中實作 Azure Content Safety，請參閱以下官方資源：

1. [Azure AI Content Safety 文件](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety 官方文件。
2. [Prompt Shield 文件](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 了解如何防止提示詞注入攻擊。
3. [Content Safety API 參考](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - 實作 Content Safety 的詳細 API 參考。
4. [快速入門：使用 C 的 Azure Content Safety#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - 使用 C 的快速實作指南#.
5. [Content Safety 用戶端程式庫](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 適用於各種程式語言的用戶端程式庫。
6. [偵測越獄嘗試](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 偵測及防止越獄嘗試的專屬指引。
7. [Azure AI 安全性最佳做法](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 深度防禦指引，包含內容篩選與 Prompt Shields。

如需更深入的實作說明，請參閱我們的 [Azure Content Safety 實作指南](./azure-content-safety-implementation.md).

## 重點摘要

內容檢查有助於識別有風險的文字，但不會讓不受信任的內容
變成已獲授權的指示。

## 接下來

- 上一頁： [安全性課程](./README.md)
- 選擇性下一步： [Azure Content Safety 實作模式](./azure-content-safety-implementation.md)
- 返回： [安全性模組總覽](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->