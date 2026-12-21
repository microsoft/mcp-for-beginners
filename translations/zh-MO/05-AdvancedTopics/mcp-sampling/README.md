# 直接呼叫模型

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 及
`azure-identity` **1.27.1**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
和雲端資源配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
模型服務供應商提供生成模型回應的服務。
此處使用 Responses API 作為供應商介面，以請求生成內容。

## 學習目標

- 為擷取、解釋和腦力激盪選擇生成參數。
- 限制輸入大小、輸出大小、延遲和成本。
- 直接整合供應商，而不是使用已棄用的 MCP Sampling。
- 區分可重現性的目標與模型服務無法作出的保證。
- 將人工審批和供應商憑證置於不可信的模型輸入之外。

## 架構

此 [生成伺服器](../../../../05-AdvancedTopics/samples/generation_server.py) 透過官方 MCP SDK 提供一項 `generate`
工具。它會透過與 OpenAI 相容的 Responses API，呼叫已設定的 Microsoft Foundry
模型部署。MCP 負責傳送工具請求和結果；它不會選擇或執行模型。
MCP 傳送工具請求和結果；它不會選擇或執行模型。

| 任務 | 推理力度 | 輸出 Token 上限 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

這些是應用程式預設值，並非 MCP 欄位或所有模型都支援的
參數。此範例透過 Responses API 使用 GPT-5 推理力度；
請選擇同時支援兩者的部署。較高的力度可能會增加延遲和
推理 Token 用量。此 `max_output_tokens` 上限包括推理和
可見輸出，因此預算太小可能會令回應不完整。
不支援的參數必須明確報錯；不可靜默改用其他
模型或移除限制。

推理力度控制模型進行推理的程度；它不是隨機性
控制項，而且 <strong>不能保證輸出結果確定</strong>. 供應商版本
變更、基礎設施和非確定性操作都可能改變回應。
在支援的情況下固定部署版本，記錄評估輸入和供應商
識別資料，並比較品質指標，而不是承諾逐位元組完全
重現。

## 使用你的部署執行

呼叫已設定的模型可能會產生費用；請使用獲授權的部署
並設定預算。

在 `05-AdvancedTopics`中安裝固定版本的需求套件，登入
`az login`，並設定端點和 <strong>你實際使用的部署名稱</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

端點必須使用 HTTPS，並以 `/openai/v1/`. `DefaultAzureCredential`
取得 Foundry 服務的 Token；工具引數中不會放入 API 金鑰或使用者存取 Token。
只授予所需的模型呼叫角色。
從 MCP 主機執行此 stdio 程序，或設定主機啟動它。
不要傳送包含憑證或個人資料的自由格式提示詞。

伺服器會驗證輸入長度和任務列舉值，轉送明確的
部署和有上限的預設值，並拒絕不完整或空白的供應商
回應。供應商故障會成為 MCP 工具故障，而非捏造的
答案。為付費操作加入自動重試前，請先檢視錯誤和重試
政策。

## 在無法連線雲端的情況下測試

```powershell
python -m pytest tests\test_providers.py -q
```

測試會注入模擬供應商，並核實實際的 SDK 請求參數、
不完整回應的處理方式，以及錯誤傳遞。它們不會測試即時
Foundry 生成，因為這需要已設定的部署和憑證。
模擬測試無法證明區域可用性、模型支援情況或即時
授權。

## 人工控制

生成設定不等於同意，而模型呼叫亦非免費。請分開處理以下三項
考量：

| 考量 | 相關教學 |
| --- | --- |
| <strong>成本</strong>: 限制 Token 數量、延遲、並行數和供應商支出 | [擴展：供應商成本限制](../mcp-scaling/README.md) 及上述預設值 |
| <strong>同意</strong>: 在工具傳送訊息、花費金錢或修改資料之前先行批准 | [安全實務：評估工具請求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少輸入</strong>: 伺服器需要使用者提供非敏感資料 | [3.18 多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md) |

只有在收集缺少的輸入時才使用 3.18。伺服器會傳回
`resultType: "input_required"` 並附上徵詢請求，而用戶端會
以使用者的答案重試原始呼叫。該答案是輸入，而非
花費金錢的批准；它也不是 MCP Sampling：本課程會直接呼叫模型
供應商。
使用 stderr 或 OpenTelemetry 記錄操作日誌；如需維護協定
日誌，請遵從呼叫方逐次請求提供的
`io.modelcontextprotocol/logLevel` 設定，沒有該設定便不要發出任何協定日誌。

## 練習

新增一個已測試的摘要預設值，並使用較小的輸出預算。在與
相同的輸入上評估它， `explain`測量延遲和答案品質，並
記錄部署版本。說明為何改變推理力度並不能保證
正確性或確定性。

## 舊版說明

MCP Sampling 已在 `2026-07-28`中棄用；新實作應直接呼叫
供應商 API。在維護相容性的期間，Sampling 請求
應使用 MRTR，而非未經請求的 `sampling/createMessage` 呼叫。不要為此範例加入
Sampling 功能。

## 檢查與回顧

將推理力度設為 `none` 能否保證每次都得到相同答案？
不能。部署和供應商仍可能產生不同結果。MCP 傳送
工具請求；已設定的供應商負責生成，並必須執行
自身的存取權限和成本控制。

## 參考資料

- [已棄用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI 相容端點](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 下一步

**上一頁:** [路由](../mcp-routing/README.md) ·
**下一頁:** [擴展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->