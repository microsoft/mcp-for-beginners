# 整合 MCP 與企業 AI 服務

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 以及
`azure-ai-ml` **1.35.2**, 已固定版本於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計 60–120 分鐘**, 不包括設定、下載，
以及雲端佈建。請先完成 [Module 09](../../09-CaseStudy/README.md)
然後返回本課程。本地測試環境請按照
[模組設定](../README.md#run-and-validate).
基於角色的存取控制 (RBAC) 透過已指派的角色授予權限。
Microsoft Foundry 提供用於建置 AI 應用程式的服務。Azure
Machine Learning (Azure ML) 提供管理 ML 作業和模型的服務。

## 學習目標

- 調用已設定的 Azure OpenAI/Foundry 模型，並透過 MCP 工具使用。
- 透過官方 MCP 用戶端將 Microsoft Foundry 代理程式連接至工具。
- 提交由操作人員設定的 Azure ML 管線，並公開模型中繼資料。
- 將雲端憑證和資源選擇排除在模型控制的輸入之外。

## 選擇範例

這些來源檔案使用目前的 SDK。其測試使用模擬的提供者和
官方 MCP 用戶端：

| 整合 | 來源 | 界線 |
| --- | --- | --- |
| 直接模型生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP 工具會調用已設定的 Responses API 部署 |
| Foundry 代理程式協調 | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 主機會將已核准的函式呼叫對應至現代 MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 本機伺服器會公開經審核的作業和確切的已註冊模型版本 |

MCP 會傳輸要求、結構描述和結果。模型推論、代理程式
對話狀態和 ML 計算仍是協定以外的服務。
探索和工具註釋都不會授予使用這些服務的權限。

## 直接模型及代理程式設定

按照 [直接提供者生成](../mcp-sampling/README.md) 的
與 OpenAI 相容的端點和 [Foundry 整合](../mcp-foundry-agent-integration/README.md)
以設定專案端點。使用資源中的實際部署名稱，
而非從教學課程抄來的模型名稱。不同類型的端點不可互換。

`DefaultAzureCredential` 會使用你已獲授權的開發身分或
部署的受控身分。只授予各服務所需的角色。
模型服務的 bearer token 並非 MCP 存取權杖；不要將它傳遞
至其他資源。

## Azure ML 設定

ML 範例不會在工具引數中接受任意訂用帳戶、模型、檔案系統路徑，
或可執行作業。操作人員會設定：

| 變數 | 值 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | 包含工作區的訂用帳戶 |
| `AZURE_RESOURCE_GROUP` | 工作區資源群組 |
| `AZURE_ML_WORKSPACE` | 現有工作區 |
| `AZURE_ML_JOB_FILE` | 經審核作業的絕對路徑/管線 YAML |
| `AZURE_ML_MODEL_NAME` | 現有已註冊模型名稱 |
| `AZURE_ML_MODEL_VERSION` | 確切的已註冊模型版本 |

在 `05-AdvancedTopics`中，已安裝固定版本的相依套件，並使用
已授權身分：

```powershell
python samples\ml_server.py
```

設定 MCP 主機以啟動該 stdio 指令。 `model_metadata` 會讀取
已設定模型的身分和版本。 `submit_pipeline` 會呼叫
`MLClient.jobs.create_or_update` 使用由 `load_job`載入的作業；該工具
會傳回提交的名稱、ID 和狀態，而非聲稱已完成。
經審核的 YAML 必須引用已獲授權的計算資源、環境和輸入。

**管線提交屬於副作用，並可能產生費用.** 執行前要求主機
核准及 Azure RBAC。具破壞性且/不具冪等性
的註釋只是提示，並非強制執行機制。不要將這個本機
程序公開為未經驗證的遠端服務，或自動重試
狀態不明的提交。刻意將部署新的線上模型端點設為
操作人員的工作，而非隱藏在模型探索中的副作用。

## 驗證及練習

```powershell
python -m pytest tests\test_providers.py -q
```

測試使用目前的 SDK 模型類型，以及模擬付費/雲端操作的物件。
測試不會執行即時 Foundry 生成、代理程式建立、Azure ML
提交、模型存取或部署。請使用憑證和
已佈建資源進行測試；模擬行為並不能證明即時權限或模型
可用性。

選擇一項整合，並勾劃其身分、同意、資料保留和
成本界線。在執行即時練習前，測試提供者故障和被拒絕的操作。
保留傳回的作業 ID，讓操作人員可以檢查或
取消工作，而不必再次提交。

## 檢查及回顧

如果 `submit_pipeline` 傳回作業 ID，是否代表訓練已完成？不是。該 ID
確認的是已提交，而非已完成；請另行檢查作業狀態。
主機必須核准副作用，而雲端憑證必須與
MCP 授權分開。

## 參考資料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK 支援](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 接下來

**上一頁:** [Module 09 個案研究](../../09-CaseStudy/README.md) ·
**下一頁:** [多模態內容](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->