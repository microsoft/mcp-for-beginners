# 將 MCP 整合至企業 AI 服務

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 以及
`azure-ai-ml` **1.35.2**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端資源佈建。請先完成 [Module 09](../../09-CaseStudy/README.md)
再返回本課程。若要設定本機測試環境，請依照
[模組設定](../README.md#run-and-validate).
角色型存取控制 (RBAC) 會透過指派的角色授予權限。
Microsoft Foundry 提供建置 AI 應用程式的服務。Azure
Machine Learning (Azure ML) 則提供管理 ML 作業和模型的服務。

## 學習目標

- 呼叫已設定的 Azure OpenAI/Foundry 模型，並透過 MCP 工具呼叫。
- 透過官方 MCP 用戶端，將 Microsoft Foundry 代理程式連接至工具。
- 提交由操作人員設定的 Azure ML 管線，並公開模型中繼資料。
- 讓雲端認證和資源選取不受模型控制的輸入影響。

## 選擇範例

這些原始程式檔使用目前的 SDK。其測試使用模擬的提供者和
官方 MCP 用戶端：

| 整合項目 | 來源 | 界線 |
| --- | --- | --- |
| 直接模型生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP 工具會呼叫已設定的 Responses API 部署 |
| Foundry 代理程式協調 | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 主機會將核准的函式呼叫對應至新版 MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 本機伺服器會公開經審查的作業和確切的已註冊模型版本 |

MCP 會傳輸請求、結構描述和結果。模型推論、代理程式
對話狀態和 ML 運算資源仍是協定以外的服務。
探索功能或工具註解都不代表獲准使用這些服務。

## 直接模型與代理程式設定

請參閱 [直接提供者生成](../mcp-sampling/README.md) ，了解
與 OpenAI 相容的端點，以及 [Foundry 整合](../mcp-foundry-agent-integration/README.md)
專案端點的設定。請使用資源中的實際部署名稱，
不要照抄教學中的模型名稱。不同類型的端點不可互換。

`DefaultAzureCredential` 會使用您已獲授權的開發身分識別，或
部署的受控識別。只授予各服務所需的角色。
模型服務的持有人權杖不是 MCP 存取權杖；請勿將其
轉交給其他資源。

## Azure ML 設定

ML 範例不接受任意的訂用帳戶、模型、檔案系統路徑，
或可執行的作業作為工具引數。操作人員需設定：

| 變數 | 值 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | 包含工作區的訂用帳戶 |
| `AZURE_RESOURCE_GROUP` | 工作區資源群組 |
| `AZURE_ML_WORKSPACE` | 現有工作區 |
| `AZURE_ML_JOB_FILE` | 經審查作業的絕對路徑/pipeline YAML |
| `AZURE_ML_MODEL_NAME` | 現有的已註冊模型名稱 |
| `AZURE_ML_MODEL_VERSION` | 確切的已註冊模型版本 |

使用 `05-AdvancedTopics`，並安裝固定版本的 requirements，且具備已授權的身分識別：
請將 MCP 主機設定為啟動該 stdio 命令。

```powershell
python samples\ml_server.py
```

設定您的 MCP 主機，以啟動該 stdio 命令。 `model_metadata` 會讀取
已設定模型的識別資訊和版本。 `submit_pipeline` 會使用
`MLClient.jobs.create_or_update` 載入的作業呼叫 `load_job`；該工具
會傳回提交作業的名稱、ID 和狀態，而不會宣稱作業已完成。
經審查的 YAML 必須指定已獲授權的運算資源、環境和輸入。

**提交管線會產生副作用，也可能產生費用.** 執行前必須取得主機
核准並具備 Azure RBAC 權限。具破壞性且/非冪等的
註解僅供參考，並非強制執行機制。請勿將此本機
程序公開為未經驗證的遠端服務，也不要自動重試
結果不確定的提交作業。刻意將部署新的線上模型端點
保留為操作人員的工作，而非隱藏在模型探索中的副作用。

## 驗證與實作

```powershell
python -m pytest tests\test_providers.py -q
```

測試使用目前的 SDK 模型型別，並為付費/雲端作業使用模擬物件。
測試不會執行即時 Foundry 生成、代理程式建立、Azure ML
提交、模型存取或部署。請使用認證和已佈建的資源進行測試；
模擬行為不代表即時權限或模型
可用性已獲證明。

選擇一項整合，並釐清其身分識別、同意、資料保留和
成本界線。執行即時實作前，請先測試提供者故障和遭拒的操作。
保留傳回的作業 ID，讓操作人員能檢查或
取消作業，而無須再次提交。

## 檢查與回顧

若 `submit_pipeline` 傳回作業 ID，是否代表訓練已完成？並非如此。該 ID
僅確認已提交作業，不代表作業已完成；請另外檢查作業狀態。
主機必須核准此副作用，且雲端認證必須與
MCP 授權分開管理。

## 參考資料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK 支援](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 接下來

**上一頁:** [Module 09 案例研究](../../09-CaseStudy/README.md) ·
**下一頁:** [多模態內容](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->