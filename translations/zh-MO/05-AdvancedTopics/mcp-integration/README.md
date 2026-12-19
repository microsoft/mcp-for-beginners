# 將 MCP 與企業 AI 服務整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 及
`azure-ai-ml` **1.35.2**, 已固定版本於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括環境設定、下載及
雲端資源配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
再返回本課程。如要設定本機測試環境，請按照
[模組設定](../README.md#run-and-validate).
基於角色的存取控制 (RBAC) 透過指派的角色授予權限。
Microsoft Foundry 提供建立 AI 應用程式的服務。Azure
Machine Learning (Azure ML) 則提供管理 ML 作業和模型的服務。

## 學習目標

- 從 MCP 工具呼叫已設定的 Azure OpenAI/Foundry 模型。
- 透過官方 MCP 用戶端，將 Microsoft Foundry 代理程式連接至工具。
- 提交由操作人員設定的 Azure ML 管線，並公開模型中繼資料。
- 將雲端認證和資源選擇排除在模型控制的輸入之外。

## 選擇範例

這些原始程式檔使用目前版本的 SDK。其測試使用模擬提供者及
官方 MCP 用戶端：

| 整合 | 來源 | 界線 |
| --- | --- | --- |
| 直接模型生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP 工具會呼叫已設定的 Responses API 部署 |
| Foundry 代理程式協調 | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 主機會將核准的函數呼叫對應至現代 MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 本機伺服器會公開經審查的作業及指定的已註冊模型版本 |

MCP 負責傳送請求、結構描述及結果。模型推論、代理程式
對話狀態及 ML 運算仍由協定以外的服務負責。
探索功能和工具註解均不會授予使用權限。

## 直接模型與代理程式設定

請按照 [直接使用提供者生成](../mcp-sampling/README.md) 來設定
OpenAI 相容端點及 [Foundry 整合](../mcp-foundry-agent-integration/README.md)
專案端點。請使用資源中的實際部署名稱，
不要使用從教學內容複製的模型名稱。不同類型的端點不可互換。

`DefaultAzureCredential` 會使用您獲授權的開發身分或
部署的受控身分。只授予各服務所需的角色。
模型服務的持有人權杖並非 MCP 存取權杖；不要將它
轉交給其他資源。

## Azure ML 設定

此 ML 範例不會在工具引數中接受任意訂閱、模型、檔案系統路徑，
或可執行的作業。操作人員需設定：

| 變數 | 值 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | 包含工作區的訂閱 |
| `AZURE_RESOURCE_GROUP` | 工作區資源群組 |
| `AZURE_ML_WORKSPACE` | 現有工作區 |
| `AZURE_ML_JOB_FILE` | 經審查作業的絕對路徑/管線 YAML |
| `AZURE_ML_MODEL_NAME` | 現有的已註冊模型名稱 |
| `AZURE_ML_MODEL_VERSION` | 指定的已註冊模型版本 |

從 `05-AdvancedTopics`開始，並安裝已固定版本的需求套件，且使用
已獲授權的身分：

```powershell
python samples\ml_server.py
```

設定 MCP 主機以啟動該 stdio 命令。 `model_metadata` 會讀取
已設定模型的身分及版本。 `submit_pipeline` 會使用
`MLClient.jobs.create_or_update` 載入的作業呼叫 `load_job`；此工具
會傳回提交的名稱、ID 及狀態，而不會聲稱作業已完成。
經審查的 YAML 必須指定獲授權的運算資源、環境及輸入。

**提交管線會產生副作用，並可能產生費用.** 執行前須取得主機
核准及 Azure RBAC 權限。破壞性且/不可冪等的
註解僅供提示，並非強制執行機制。不要將此本機
程序公開為未經驗證的遠端服務，也不要自動重試
結果不確定的提交。部署新的線上模型端點是操作人員的工作，
而非隱藏在模型探索功能中的副作用。

## 驗證與練習

```powershell
python -m pytest tests\test_providers.py -q
```

測試使用目前版本的 SDK 模型類型，並以模擬方式處理涉及付費的/雲端作業。
測試不會實際執行 Foundry 生成、建立代理程式、提交 Azure ML
作業、存取模型或部署。請使用認證和已配置的資源進行測試；模擬行為
並不能證明實際權限或模型
可用。

選擇一項整合，並釐清其身分、同意、資料保留及
成本界線。執行實際練習前，先測試提供者故障及操作遭拒的情況。保留傳回的作業 ID，讓操作人員可以檢查或
取消作業，而毋須再次提交。
取消作業，而毋須再次提交。

## 檢查與回顧

如果 `submit_pipeline` 傳回作業 ID，是否代表訓練已完成？不是。該 ID
只確認已提交，並不代表已完成；請另行檢查作業狀態。
主機必須核准該副作用，而雲端認證須與
MCP 授權分開。

## 參考資料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry 函數呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK 支援](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 下一步

**上一個:** [模組 09 個案研究](../../09-CaseStudy/README.md) ·
**下一個:** [多模態內容](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->