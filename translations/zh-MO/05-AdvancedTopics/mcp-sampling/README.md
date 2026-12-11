# 直接呼叫模型

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 及
`azure-identity` **1.27.1**, 已固定版本於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
及雲端佈建。請先完成 [Module 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型服務提供者提供產生模型回應的服務。
此處使用 Responses API 作為服務提供者介面，以請求生成內容。

## 學習目標

- 為擷取、解說及腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲及成本。
- 直接整合服務提供者，而非使用已棄用的 MCP Sampling。
- 區分可重現性的目標與模型服務無法作出的保證。
- 確保人手審批及服務提供者憑證不會進入不受信任的模型輸入。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 透過官方 MCP SDK 公開一項 `generate`
工具。它會透過與 OpenAI 相容的 Responses API，呼叫已設定的 Microsoft Foundry
模型部署。MCP 負責傳遞工具請求及結果；它不會選擇或執行模型。
MCP 負責傳遞工具請求及結果；它不會選擇或執行模型。

| 任務 | 推理力度 | 輸出 Token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，並非 MCP 欄位或所有模型都支援的
參數。本範例透過 Responses API 使用 GPT-5 推理力度；請選擇同時支援兩者的部署。較高的力度可能會增加延遲及
推理 Token 用量。
此 `max_output_tokens` 上限包括推理內容及
可見輸出，因此預算過少時，回應可能不完整。
不支援的參數必須明確報錯；不要靜默改用另一個
模型或移除控制項後重試。

推理力度控制模型進行推理的程度；它不是隨機性
控制項，亦 <strong>不能保證輸出結果確定不變</strong>. 服務提供者版本
變更、基礎設施及非確定性操作均可能改變回應。
如支援，請固定部署版本，記錄評估輸入及服務提供者
識別碼，並比較品質指標，而不要承諾逐位元組
重現結果。

## 使用你的部署執行

呼叫已設定的模型可能會產生費用；請使用獲授權的部署
並設定預算。

在 `05-AdvancedTopics`中，安裝已固定版本的需求套件，使用
`az login`登入，並設定端點及 <strong>你實際使用的部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，並以 `/openai/v1/`. `DefaultAzureCredential`
取得 Foundry 服務的 Token；任何 API 金鑰或使用者存取 Token 均不會
放入工具引數。只授予所需的模型呼叫角色。
請從 MCP 主機執行此 stdio 程序，或設定主機以啟動它。
不要傳送含有憑證或個人資料的自由格式提示。

伺服器會驗證輸入長度及任務列舉值，傳送明確指定的
部署及有界限的預設值，並拒絕不完整或空白的服務提供者
回應。服務提供者故障會成為 MCP 工具故障，而非捏造的
答案。為付費操作加入自動重試前，請先檢視錯誤及重試政策。
為付費操作加入自動重試前，請先檢視錯誤及重試政策。

## 在無法存取雲端的情況下測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬服務提供者，並斷言實際 SDK 請求參數、
不完整回應的處理方式及錯誤傳遞。測試不會執行即時
Foundry 生成；這需要已設定的部署及憑證。
模擬測試無法證明區域可用性、模型支援或即時
授權狀態。

## 人手控制

生成設定並非同意，而模型呼叫亦非免費。請將以下三項
關注事項分開處理：

| 關注事項 | 相關教學內容 |
| --- | --- |
| <strong>成本</strong>: 限制 Token、延遲、並行數及服務提供者開支 | [擴展：服務提供者成本限制](../mcp-scaling/README.md) 及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料前先行批准 | [安全實務：評估工具請求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供一項非敏感值 | [3.18 多輪往返請求](../../03-GettingStarted/18-multi-round-trip/README.md) |

只在收集缺少的輸入時使用 3.18。伺服器會透過
`resultType: "input_required"` 連同引導請求傳回，而用戶端
會使用使用者的答案重試原始呼叫。該答案是輸入資料，而非
花費金錢的批准，也不屬於 MCP Sampling：本課程會直接呼叫模型
服務提供者。
使用 stderr 或 OpenTelemetry 記錄操作日誌；如需維護協定
日誌，請遵守呼叫者逐請求設定的
`io.modelcontextprotocol/logLevel` 並且在未收到該設定時，不要發出協定日誌。

## 練習

為摘要功能新增一個經測試、輸出預算較低的預設值。使用相同輸入對它進行評估，與
相同輸入進行評估， `explain`測量延遲及答案品質，並
記錄部署版本。解釋為何變更推理力度並不能保證正確性或結果確定不變。
記錄部署版本。解釋為何變更推理力度並不能保證正確性或結果確定不變。

## 舊版備註

MCP Sampling 已於 `2026-07-28`棄用；新的實作應直接呼叫
服務提供者 API。維護相容性期間，Sampling 請求
應使用 MRTR，而非主動發起的 `sampling/createMessage` 呼叫。不要在範例中加入
Sampling 功能。

## 檢查及回顧

將推理力度設為 `none` 是否可保證每次都得到相同答案？
不可以。部署及服務提供者仍可能產生不同結果。MCP 傳遞
工具請求；已設定的服務提供者負責生成內容，並必須自行執行
存取權及成本控制。

## 參考資料

- [已棄用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI 相容端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 下一步

**上一章:** [路由](../mcp-routing/README.md) ·
**下一章:** [擴展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->