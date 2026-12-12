# 第 3.14 課移到哪裡了：詢問使用者或模型

本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

獨立的部落格摘要與產品說明範例已
移除。即使其內容是透過
多輪往返請求 (MRTR)傳送，也不再建議使用 Sampling。新實作應使用
直接的模型提供者 API。請參閱 [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
和 [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 這些內容由什麼取代

選擇符合您需求的列：

| 您想要…… | 前往 | 原因 |
| --- | --- | --- |
| <strong>詢問使用者</strong> 以取得缺少且不敏感的值 | [3.18 多輪往返請求](../18-multi-round-trip/README.md) | 伺服器會傳回一個 `input_required` 結果，其中包含 elicitation request，接著用戶端會以使用者的答案重試。Python、TypeScript 和 C# 範例都可直接執行。 |
| <strong>詢問模型</strong> 讓模型從您的伺服器產生文字 | [5.6 直接呼叫模型](../../05-AdvancedTopics/mcp-sampling/README.md) | 伺服器負責管理提供者設定、成本限制和憑證。這也取代了已刪除的直接 LLM 比較。 |
| <strong>詢問模型</strong> 從您的用戶端或主機 | [3.3 LLM 用戶端](../03-llm-client/README.md) | 用戶端保留提供者憑證、模型選擇和工具核准權限。範例涵蓋 Python、TypeScript、C#、Java 和 Rust。 |
| <strong>提供伺服器脈絡資訊</strong>, 例如要使用哪份文件 | [3.17 無狀態核心](../17-stateless-core/README.md) 和 [5.4 明確脈絡資訊](../../05-AdvancedTopics/mcp-root-contexts/README.md) | 使用允許清單中的引數、資源 URI 和綁定呼叫者的控制代碼，而非 Roots 能力。 |

延續狀態應保持不透明並原樣回傳。狀態完整性和
到期時間不會取代呼叫者授權，也無法防止重複寫入：
每次重試都要進行授權，並對變更操作使用持久且綁定呼叫者的冪等性機制。
這些 [共用的 Python 檢查](../tests/python/README.md#protocol-and-security-checks)
保留竄改、到期、請求/呼叫者綁定與重放測試涵蓋範圍，並搭配一個
僅含 elicitation 的測試 fixture。

此路徑仍保留，作為現有書籤的替代說明。此處不再提供 Sampling
指派或可執行的 Sampling 範例。

## 接下來

繼續前往 [MCP Apps](../15-mcp-apps/README.md) 或返回
[學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->