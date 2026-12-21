# 直接呼叫模型

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 以及
`azure-identity` **1.27.1**, 中固定的版本 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
以及雲端佈建。請完成 [第 09 單元](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型供應商提供產生模型回應的服務。
此處使用 Responses API 作為供應商介面，以請求生成內容。

## 學習目標

- 為擷取、解說及腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲及成本。
- 直接整合供應商，而非使用已棄用的 MCP Sampling。
- 區分可重現性的目標與模型服務無法提供的保證。
- 將人工審批及供應商憑證置於不受信任的模型輸入之外。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 會公開一個 `generate`
透過官方 MCP SDK 提供的工具。它會透過兼容 OpenAI 的 Responses API 呼叫已設定的 Microsoft Foundry
模型部署。MCP 會傳送工具請求及結果，並不會選擇或執行模型。
MCP 會傳送工具請求及結果，並不會選擇或執行模型。

| 工作 | 推理程度 | 輸出 Token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，並非 MCP 欄位，也不是所有模型都支援的
參數。此範例透過 Responses API 使用 GPT-5 推理程度；請選擇同時支援兩者的部署。較高的推理程度可能會增加延遲及
推理 Token 用量。
此 `max_output_tokens` 限制包括推理內容及
可見輸出，因此若預算太低，回應可能不完整。
不支援的參數必須明確報錯；不要悄悄改用另一個
模型重試，或移除控制項。

推理程度控制模型進行推理的程度；它不是隨機性控制項，亦
而且 <strong>不能保證輸出具有確定性</strong>. 供應商版本
變更、基礎設施及非確定性操作都可能改變回應。
如支援，請固定部署版本，記錄評估輸入及供應商識別資料，並比較品質指標，而不要承諾
逐字節重現
結果。

## 使用你的部署執行

呼叫已設定的模型可能會產生費用；請使用獲授權的部署
並設定預算。

在 `05-AdvancedTopics`中安裝固定版本的套件，使用
`az login`登入，並設定端點及 <strong>你的實際部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，並以 `/openai/v1/`. `DefaultAzureCredential`
取得 Foundry 服務的 Token；工具引數中不會放入 API 金鑰或使用者存取 Token。
只授予所需的模型呼叫角色。
請從 MCP 主機執行此 stdio 程序，或設定主機啟動此程序。
不要傳送包含憑證或個人資料的自由格式提示。

伺服器會驗證輸入長度及工作列舉值，傳送明確指定的
部署及有限制的預設值，並拒絕不完整或空白的供應商
回應。供應商故障會轉為 MCP 工具失敗，而非捏造
答案。為收費操作新增自動重試前，請先檢視錯誤及重試政策。
收費操作。

## 在沒有雲端存取的情況下測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬供應商，並核對實際的 SDK 請求參數、
不完整回應的處理方式及錯誤傳遞。測試不會執行即時
Foundry 生成，因為這需要已設定的部署及憑證。
模擬測試無法證明區域可用性、模型支援情況或即時
授權狀態。

## 人工控制

生成設定不代表已取得同意，而模型呼叫亦非免費。請分開處理以下三項
事項：

| 關注事項 | 教學位置 |
| --- | --- |
| <strong>成本</strong>: 限制 Token、延遲、並行數及供應商支出 | [擴展：供應商成本限制](../mcp-scaling/README.md) 及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料前先行批准 | [安全實務：評估工具請求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供非敏感值 | [3.18 多輪往返請求](../../03-GettingStarted/18-multi-round-trip/README.md) |

只在收集缺少的輸入時使用 3.18。伺服器會傳回
`resultType: "input_required"` 連同一項引導請求，而用戶端
會以使用者的答案重試原本的呼叫。該答案是輸入資料，並非
花費金錢的批准；它亦不是 MCP Sampling：本課程會直接呼叫模型
供應商。
請使用 stderr 或 OpenTelemetry 記錄作業日誌；如需維護協定
日誌，請遵從呼叫方對每個請求設定的
`io.modelcontextprotocol/logLevel` 設定，沒有該設定就不要輸出任何協定日誌。

## 練習

新增一個經測試的摘要預設值，並採用較小的輸出預算。使用相同輸入進行評估，
如同 `explain`，並測量延遲及答案品質，亦
記錄部署版本。解釋為何改變推理程度並不能保證正確性或確定性。
。

## 舊版注意事項

MCP Sampling 已於 `2026-07-28`中棄用；新實作應直接呼叫
供應商 API。在維護相容性期間，Sampling 請求
應使用 MRTR，而非未經請求的 `sampling/createMessage` 呼叫。不要在此範例中加入
Sampling 功能。

## 檢查及回顧

將推理程度設為 `none` 能否保證每次都得到相同答案？
不能。部署及供應商仍可能產生不同結果。MCP 負責傳送
工具請求；已設定的供應商負責生成，並必須執行
自身的存取及成本控制。

## 參考資料

- [已棄用功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI 兼容端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 下一步

**上一頁:** [路由](../mcp-routing/README.md) ·
**下一頁:** [擴展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->