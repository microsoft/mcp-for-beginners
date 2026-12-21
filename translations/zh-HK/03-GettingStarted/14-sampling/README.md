# 第 3.14 課的內容變更：向使用者或模型提問

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

獨立的網誌摘要及產品描述範例已
移除。根據 SEP-2577，即使 Sampling 的內容透過多輪往返請求傳送，Sampling 亦已棄用
透過多輪往返請求 (MRTR)。新實作應使用
直接呼叫模型供應商的 API。請參閱 [已棄用功能登記表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
以及 [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 有哪些替代方案

選擇符合你目標的項目：

| 你想要…… | 前往 | 原因 |
| --- | --- | --- |
| <strong>向使用者提問</strong> 以取得缺少且不敏感的值 | [3.18 多輪往返請求](../18-multi-round-trip/README.md) | 伺服器會傳回一個 `input_required` 結果，當中包含一項引出資訊的請求，而用戶端會在取得使用者的回答後重試。Python、TypeScript 和 C# 範例可直接執行。 |
| <strong>向模型提問</strong> 以便由伺服器產生文字 | [5.6 直接呼叫模型](../../05-AdvancedTopics/mcp-sampling/README.md) | 伺服器負責管理供應商設定、成本限制和憑證。這亦取代了已刪除的直接比較大型語言模型範例。 |
| <strong>向模型提問</strong> 以便由用戶端或主機呼叫 | [3.3 大型語言模型用戶端](../03-llm-client/README.md) | 用戶端會保留供應商憑證、模型選擇和工具核准。範例涵蓋 Python、TypeScript、C#、Java 和 Rust。 |
| <strong>向伺服器提供脈絡</strong>, 例如要使用哪份文件 | [3.17 無狀態核心](../17-stateless-core/README.md) 及 [5.4 明確脈絡](../../05-AdvancedTopics/mcp-root-contexts/README.md) | 使用列入允許清單的引數、資源 URI 及與呼叫者繫結的控制代碼，而非 Roots 能力。 |

延續狀態應保持不透明，並原封不動地回傳。狀態完整性和
到期機制不能取代呼叫者授權，亦不能防止重複寫入：
每次重試都要進行授權，並在進行變更時使用持久且與呼叫者繫結的冪等性機制。
這些 [共用的 Python 檢查](../tests/python/README.md#protocol-and-security-checks)
會透過只用於引出資訊的測試裝置，保留竄改、到期、請求/與呼叫者繫結，以及重播測試：
該測試裝置只用於引出資訊。

此路徑仍保留作為現有書籤的替代說明。此處已不再提供任何 Sampling
作業或可直接執行的 Sampling 範例。

## 接下來

繼續閱讀 [MCP Apps](../15-mcp-apps/README.md) 或返回
[學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->