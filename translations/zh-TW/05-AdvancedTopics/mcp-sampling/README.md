# 直接呼叫模型

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 和
`azure-identity` **1.27.1**, 固定在 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含設定、下載、
以及雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型提供者提供產生模型回應的服務。
此處使用 Responses API 作為提供者介面來要求生成內容。

## 學習目標

- 為擷取、解說和腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲和成本。
- 直接整合提供者，而非使用已棄用的 MCP Sampling。
- 區分可重現性的目標與模型服務無法保證的事項。
- 將人工核准和提供者憑證置於不受信任的模型輸入之外。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 會公開一項 `generate`
工具，並透過官方 MCP SDK 呼叫已設定的 Microsoft Foundry
模型部署，使用與 OpenAI 相容的 Responses API。MCP 傳輸
工具要求和結果；它不會選擇或執行模型。

| 任務 | 推理力度 | 輸出 Token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，不是 MCP 欄位或所有模型都支援的
參數。此範例透過 Responses API 使用 GPT-5 推理力度；
請選擇同時支援兩者的部署。較高的力度可能增加延遲和
推理 Token 用量。此 `max_output_tokens` 上限包含推理和
可見輸出，因此預算過低時，回應可能不完整。
不支援的參數必須明確報錯；不要悄悄改用其他
模型或移除控制項。

推理力度控制模型進行推理的程度；它不是隨機性
控制項，也 <strong>不保證輸出具決定性</strong>. 提供者版本
變更、基礎架構和非決定性作業都可能改變回應。
如有支援，請固定部署版本，記錄評估輸入和提供者
識別資訊，並比較品質指標，而不要承諾逐位元組
重現。

## 使用你的部署執行

呼叫已設定的模型可能會產生費用；請使用經授權的部署
並設定預算。

從 `05-AdvancedTopics`開始，安裝固定版本的需求套件，使用
`az login`登入，並設定端點和 <strong>實際的部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，且結尾為 `/openai/v1/`. `DefaultAzureCredential`
會取得 Foundry 服務的權杖；工具引數中不會
放入 API 金鑰或使用者存取權杖。僅授予必要的模型呼叫角色。
請從 MCP 主機執行此 stdio 程序，或設定主機來啟動它。
不要傳送包含憑證或個人資料的自由格式提示。

伺服器會驗證輸入長度和任務列舉值，轉送明確指定的
部署和有界限的預設值，並拒絕不完整或空白的提供者
回應。提供者失敗會成為 MCP 工具失敗，而不是被捏造的
答案。在為
付費作業加入自動重試前，請先檢視錯誤和重試政策。

## 無需雲端存取即可測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬提供者，並驗證實際的 SDK 要求參數、
不完整回應處理方式和錯誤傳遞。它們不會測試即時的
Foundry 生成；這需要已設定的部署和憑證。
模擬測試無法證明區域可用性、模型支援或即時
授權情況。

## 人工控制

生成設定不代表已取得同意，呼叫模型也不是免費的。請將以下三項
考量分開處理：

| 考量 | 教學位置 |
| --- | --- |
| <strong>成本</strong>: 限制 Token 數、延遲、並行數和提供者支出 | [擴充：提供者成本限制](../mcp-scaling/README.md) 以及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料前先行核准 | [安全實務：評估工具要求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供非敏感值 | [3.18 多輪往返要求](../../03-GettingStarted/18-multi-round-trip/README.md) |

僅在收集缺少的輸入時使用 3.18。伺服器會傳回
`resultType: "input_required"` 附有 elicitation 要求，而用戶端會
使用使用者的回答重試原始呼叫。該回答是輸入，不是
花費金錢的核准，也不是 MCP Sampling：本課程會直接呼叫模型
提供者。
請使用 stderr 或 OpenTelemetry 記錄操作日誌；若要維護通訊協定
記錄，請遵守呼叫端每次要求所指定的
`io.modelcontextprotocol/logLevel` 設定，且未收到該設定時不要輸出通訊協定記錄。

## 練習

為摘要新增一個經過測試的預設值，並採用較小的輸出預算。在與
相同的輸入上評估它， `explain`測量延遲和回答品質，並
記錄部署版本。說明為何變更推理力度並不能保證
正確性或決定性。

## 舊版注意事項

MCP Sampling 已在 `2026-07-28`中棄用；新的實作應直接呼叫
提供者 API。在維護相容性期間，Sampling 要求
應使用 MRTR，而非未經要求的 `sampling/createMessage` 呼叫。不要在範例中加入
Sampling 能力。

## 檢查與回顧

將推理力度設為 `none` 能保證每次都得到相同的答案嗎？
不能。部署和提供者仍可能產生不同結果。MCP 負責傳遞
工具要求；已設定的提供者負責生成，並必須自行執行
存取和成本控制。

## 參考資料

- [已棄用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry 與 OpenAI 相容的端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 接下來

**上一個:** [路由](../mcp-routing/README.md) ·
**下一個:** [擴充](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->