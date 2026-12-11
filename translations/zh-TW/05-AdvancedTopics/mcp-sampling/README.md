# 直接呼叫模型

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 並
`azure-identity` **1.27.1**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載，
以及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型提供者提供產生模型回應的服務。
此處使用 Responses API 作為提供者介面，以提出生成請求。

## 學習目標

- 為擷取、解說與腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲與成本。
- 直接整合提供者，而非使用已棄用的 MCP Sampling。
- 區分可重現性的目標與模型服務無法保證的事項。
- 將人工核准與提供者憑證置於不受信任的模型輸入之外。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 會公開一個 `generate`
透過官方 MCP SDK 提供的工具。它會透過與 OpenAI 相容的 Responses API，呼叫已設定的 Microsoft Foundry
模型部署。MCP 負責傳遞工具請求與結果；它不會選擇或執行模型。
MCP 不會選擇或執行模型。

| 任務 | 推理程度 | 輸出 token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，並非 MCP 欄位，也不是所有模型都支援的
參數。此範例透過 Responses API 使用 GPT-5 推理程度；請選擇同時支援這兩者的部署。較高的推理程度可能會增加延遲與
推理 token 的使用量。
此 `max_output_tokens` 上限包含推理與
可見輸出，因此預算過低時，回應可能不完整。
不支援的參數必須明確報錯；不要悄悄改用其他
模型重試，也不要移除控制項。

推理程度控制模型進行推理的多寡；它不是隨機性控制項，也
不 <strong>保證輸出具決定性</strong>. 提供者版本
變更、基礎架構與非決定性作業都可能改變回應。
若支援，請固定部署版本，記錄評估輸入與提供者
識別資訊，並比較品質指標，而不要承諾能逐位元組
重現。

## 使用你的部署執行

呼叫已設定的模型可能產生費用；請使用獲授權的部署
並設定預算。

在 `05-AdvancedTopics`中，安裝固定版本的相依套件，使用
`az login`登入，並設定端點與 <strong>實際的部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，並以 `/openai/v1/`. `DefaultAzureCredential`
會取得 Foundry 服務的權杖；工具引數中不會放入 API 金鑰或使用者存取權杖。
只授予必要的模型呼叫角色。
請從 MCP 主機執行此 stdio 程序，或設定主機來啟動它。
不要傳送包含憑證或個人資料的自由格式提示。

伺服器會驗證輸入長度與任務列舉值，傳送明確指定的
部署與有界限的預設值，並拒絕不完整或空白的提供者
回應。提供者錯誤會成為 MCP 工具錯誤，而不是捏造出的
答案。在為付費操作加入自動重試前，請先檢視錯誤與重試政策。
付費操作。

## 不連線至雲端進行測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬提供者，並驗證實際的 SDK 請求參數、
不完整回應的處理方式，以及錯誤傳遞。測試不會執行即時的
Foundry 生成；這需要已設定的部署與憑證。
模擬測試無法證明區域可用性、模型支援情況或即時
授權狀態。

## 人工控制

生成設定不等於同意，而且模型呼叫並非免費。請分開看待以下三
項事項：

| 事項 | 相關教學位置 |
| --- | --- |
| <strong>成本</strong>: 限制 token 數、延遲、並行數與提供者支出 | [擴展：提供者成本限制](../mcp-scaling/README.md) 以及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料前先核准 | [安全實務：評估工具請求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供不含敏感資訊的值 | [3.18 多輪往返請求](../../03-GettingStarted/18-multi-round-trip/README.md) |

只有在收集缺少的輸入時才使用 3.18。伺服器會傳回
`resultType: "input_required"` 以及徵詢請求，接著用戶端
會以使用者的回答重試原始呼叫。該回答是輸入，不是
花費金錢的核准，也不是 MCP Sampling：本課程會直接呼叫模型
提供者。
請使用 stderr 或 OpenTelemetry 記錄營運日誌；若要維護通訊協定
記錄，請遵守呼叫端針對每個請求設定的
`io.modelcontextprotocol/logLevel` 設定，且未提供該設定時，不輸出任何通訊協定記錄。

## 練習

新增一個經過測試的摘要預設值，並採用較小的輸出預算。在相同輸入上評估
它與 `explain`，測量延遲與答案品質，並
記錄部署版本。說明為何變更推理程度不代表能
保證正確性或決定性。

## 舊版說明

MCP Sampling 已在 `2026-07-28`中棄用；新的實作應直接呼叫
提供者 API。在維護相容性期間，sampling 請求
應使用 MRTR，而不是未經請求的 `sampling/createMessage` 呼叫。不要在此範例中加入
sampling 能力。

## 檢查與回顧

將推理程度設為 `none` 能保證每次都得到相同答案嗎？
不能。部署與提供者仍可能產生不同結果。MCP 傳遞
工具請求；已設定的提供者負責生成，並必須自行執行
存取與成本控管。

## 參考資料

- [已棄用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry 與 OpenAI 相容的端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 下一步

**上一頁:** [路由](../mcp-routing/README.md) ·
**下一頁:** [擴展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->