# 第 3.14 課移到了哪裏：詢問使用者或模型

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

獨立的網誌摘要及產品描述範例已
移除。根據 SEP-2577，即使其負載是透過
多輪往返請求 (MRTR)。新的實作應使用
直接的模型供應商 API。請參閱 [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
以及 [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 有甚麼取代了這些內容？

選擇符合你目標的列：

| 你的目標是…… | 前往 | 原因 |
| --- | --- | --- |
| <strong>詢問使用者</strong> 以取得缺少且不敏感的值 | [3.18 多輪往返請求](../18-multi-round-trip/README.md) | 伺服器會傳回一個 `input_required` 結果，其中包含 elicitation 請求，然後客戶端會以使用者的答案重試。Python、TypeScript 和 C# 範例均可執行。 |
| <strong>詢問模型</strong> 以便從伺服器生成文字 | [5.6 直接呼叫模型](../../05-AdvancedTopics/mcp-sampling/README.md) | 伺服器負責供應商設定、成本限制及憑證。這亦取代了已刪除的直接 LLM 比較內容。 |
| <strong>詢問模型</strong> 從你的客戶端或主機 | [3.3 LLM 客戶端](../03-llm-client/README.md) | 客戶端會保留供應商憑證、模型選擇及工具核准。範例涵蓋 Python、TypeScript、C#、Java 及 Rust。 |
| <strong>向伺服器提供上下文</strong>, 例如要使用哪份文件 | [3.17 無狀態核心](../17-stateless-core/README.md) 及 [5.4 明確上下文](../../05-AdvancedTopics/mcp-root-contexts/README.md) | 使用允許清單中的引數、資源 URI 及與呼叫方綁定的控制代碼，而非 Roots 能力。 |

保持延續狀態不透明，並原樣回傳。狀態完整性及
到期並不能取代呼叫方授權，也不能防止重複寫入：
每次重試均須授權，並在執行變更時使用持久且與呼叫方綁定的冪等性機制。
這些 [共用的 Python 檢查](../tests/python/README.md#protocol-and-security-checks)
仍涵蓋篡改、到期、請求/呼叫方綁定及重播情況，並使用一個
僅供 elicitation 使用的測試 fixture。

此處仍保留此內容，作為現有書籤的替代說明。這裏不再有任何 Sampling
指派或可執行的 Sampling 範例。

## 接下來

繼續了解 [MCP Apps](../15-mcp-apps/README.md) 或返回
[學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->