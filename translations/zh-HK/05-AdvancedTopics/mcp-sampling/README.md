# 直接呼叫模型

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 及
`azure-identity` **1.27.1**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
以及雲端佈建。請完成 [Module 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型供應商提供用來生成模型回應的服務。
此處使用 Responses API 作為供應商介面，以要求生成回應。

## 學習目標

- 為抽取、解釋及腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲及成本。
- 直接整合供應商，而非使用已棄用的 MCP Sampling。
- 分清可重現性的目標與模型服務無法作出的保證。
- 將人工審批及供應商憑證留在不受信任的模型輸入之外。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 透過官方 MCP SDK 提供一個 `generate`
工具。它會透過與 OpenAI 相容的 Responses API，呼叫已設定的 Microsoft Foundry
模型部署。MCP 負責傳送工具要求及結果；它不會選擇或執行模型。
MCP 負責傳送工具要求及結果；它不會選擇或執行模型。

| 工作 | 推理力度 | 輸出 token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，並非 MCP 欄位或普遍支援的模型
參數。此範例透過 Responses API 使用 GPT-5 推理力度；
請選擇同時支援兩者的部署。較高的力度可能會增加延遲及
推理 token 用量。 `max_output_tokens` 上限包括推理及
可見輸出，因此預算太少時，回應可能不完整。
不支援的參數必須明確失敗；不要靜默地改用其他
模型或移除控制項。

推理力度控制模型進行推理的程度；它不是隨機性
控制，而且 <strong>不保證輸出具決定性</strong>. 供應商版本
變更、基礎架構及非決定性操作都可能改變回應。
如支援，請固定部署版本、記錄評估輸入及供應商
識別碼，並比較質素指標，而不要承諾逐位元組
重現。

## 使用你的部署執行

呼叫已設定的模型可能會產生費用；請使用獲授權的部署
並設定預算。

在 `05-AdvancedTopics`中安裝已固定版本的需求套件，登入
`az login`，並設定端點及 <strong>你實際使用的部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，並以 `/openai/v1/`. `DefaultAzureCredential`
會取得 Foundry 服務的 token；工具引數中不會放入 API key 或使用者存取 token。
只授予呼叫模型所需的角色。
請從 MCP 主機執行此 stdio 程序，或設定主機啟動它。
不要傳送包含憑證或個人資料的自由格式提示。

伺服器會驗證輸入長度及工作列舉值，轉發明確指定的
部署及有界限的預設值，並拒絕不完整或空白的供應商
回應。供應商故障會轉化為 MCP 工具故障，而非捏造的
答案。向付費操作加入自動重試前，請先檢視錯誤及重試政策。
付費操作。

## 在沒有雲端存取的情況下測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬供應商，並斷言實際 SDK 要求參數、
不完整回應的處理方式及錯誤傳遞。它們不會測試即時
Foundry 生成；這需要已設定的部署及憑證。
模擬測試無法證明區域可用性、模型支援情況或即時
授權狀態。

## 人工控制

生成設定並不代表同意，而呼叫模型亦非免費。請分開處理以下三項
考量：

| 考量 | 相關教學內容 |
| --- | --- |
| <strong>成本</strong>: 限制 token、延遲、並行數及供應商開支 | [擴展：供應商成本限制](../mcp-scaling/README.md) 及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料之前先行批准 | [安全實務：評估工具要求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供非敏感值 | [3.18 多輪往返要求](../../03-GettingStarted/18-multi-round-trip/README.md) |

只應使用 3.18 收集缺少的輸入。伺服器會透過
`resultType: "input_required"` 傳回並附上 elicitation 要求，而用戶端
會使用使用者的答案重試原本的呼叫。該答案是輸入，而非
花費金錢的批准，也不是 MCP Sampling：本課程會直接呼叫模型
供應商本身。
使用 stderr 或 OpenTelemetry 記錄操作日誌；如要維護協定
日誌，請遵守呼叫方按每個要求指定的
`io.modelcontextprotocol/logLevel` 設定，並且在沒有該設定時不輸出任何協定日誌。

## 練習

為摘要功能新增一個經測試、輸出預算較小的預設值。在相同輸入上評估
它與 `explain`的表現，量度延遲及答案質素，並
記錄部署版本。解釋為何改變推理力度並不能保證
正確性或決定性。

## 舊版說明

MCP Sampling 已在 `2026-07-28`中棄用；新實作應直接呼叫
供應商 API。在維護相容性期間，sampling 要求
應使用 MRTR，而非未經要求的 `sampling/createMessage` 呼叫。不要在範例中加入
sampling 功能。

## 檢查及總結

將推理力度設為 `none` 能否保證每次都得到相同答案？
不能。部署及供應商仍可能產生不同結果。MCP 傳送
工具要求；已設定的供應商負責生成，並必須執行
自身的存取及成本控制。

## 參考資料

- [已棄用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry 與 OpenAI 相容的端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 下一步

**上一頁:** [路由](../mcp-routing/README.md) ·
**下一頁:** [擴展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->