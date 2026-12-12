# 第 3.14 課的內容移到了哪裏：詢問使用者或模型

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

獨立的網誌摘要和產品描述範例已
移除。根據 SEP-2577，Sampling 已棄用，即使其載荷經由
多輪往返請求 (MRTR)。新實作應使用
直接使用模型供應商 API。請參閱 [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
及 [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 有哪些替代方案

選擇符合你目標的列：

| 你的目標是…… | 前往 | 原因 |
| --- | --- | --- |
| <strong>詢問使用者</strong> 以取得缺少的非敏感值 | [3.18 多輪往返請求](../18-multi-round-trip/README.md) | 伺服器會傳回一個 `input_required` 結果，其中包含徵詢請求；用戶端會以使用者的答案重試。Python、TypeScript 和 C# 範例可直接執行。 |
| <strong>詢問模型</strong> 從伺服器產生文字 | [5.6 直接呼叫模型](../../05-AdvancedTopics/mcp-sampling/README.md) | 伺服器負責管理供應商設定、成本上限和憑證。這亦取代了已刪除的直接 LLM 比較內容。 |
| <strong>詢問模型</strong> 透過你的用戶端或主機 | [3.3 LLM 用戶端](../03-llm-client/README.md) | 用戶端會保留供應商憑證、模型選擇及工具核准。範例涵蓋 Python、TypeScript、C#、Java 和 Rust。 |
| <strong>向伺服器提供上下文</strong>, 例如要使用哪份文件 | [3.17 無狀態核心](../17-stateless-core/README.md) 及 [5.4 明確上下文](../../05-AdvancedTopics/mcp-root-contexts/README.md) | 使用列入允許清單的引數、資源 URI 和與呼叫者綁定的控制代碼，而非 Roots 能力。 |

將延續狀態保持為不透明資料，並原樣回傳。狀態完整性和
到期機制不會取代呼叫者授權，也不能防止重複寫入：
每次重試都要進行授權，並在變更資料時使用持久且與呼叫者綁定的冪等機制。
這些 [共用的 Python 檢查](../tests/python/README.md#protocol-and-security-checks)
會保留竄改、到期、請求/呼叫者綁定和重播方面的測試覆蓋，並使用
僅供徵詢使用的測試裝置。

此路徑仍保留作為現有書籤的替代說明。此處不再提供 Sampling
配置或可直接執行的 Sampling 範例。

## 接下來

繼續前往 [MCP Apps](../15-mcp-apps/README.md) 或返回
[學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->