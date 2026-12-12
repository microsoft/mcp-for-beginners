# 將 Microsoft Foundry agents 連線至目前的 MCP

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 和 `openai` **3.44.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
以及 [階段 3 Entra 課程](../mcp-security-entra/README.md)。離線
測試不需要 Foundry 專案；即時橋接則需要。
角色型存取控制 (RBAC) 透過指派的角色授予權限。

## 學習目標

- 探索實際的 MCP 伺服器，並讓 Foundry agent 使用其工具。
- 設定專案端點和現有的模型部署。
- 透過官方且固定版本的 MCP 用戶端轉送 agent 函式呼叫。
- 要求核准、保留來源資料，並顯示工具失敗情況。
- 清除應用程式建立的對話和 agent 版本。

## 為何使用主機端橋接

此範例使用 **Foundry 函式工具和官方 MCP 用戶端**
來協調工具、要求核准並處理回應。它不會
假設代管的原生 MCP 連接器支援目標修訂版本。

此 [橋接](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 會建立 `PromptAgentDefinition` 並使用
`FunctionTool` 從 MCP 伺服器探索到的結構描述。本機主機會執行
已核准的函式呼叫，使用 `Client(..., mode="2026-07-28")`，然後透過 Foundry Responses API 傳送
`function_call_output` 項目。
允許清單只包含唯讀的 `route_query` 工具。

Microsoft Foundry 是產品名稱；Python 套件仍為
`azure-ai-projects`。 `agents.create_version` 和
`get_openai_client()`，而不是舊版 Persistent Agents API 中的 threads/runs。
每個 Responses 要求都會包含一個 `AgentReference` ，並固定於建立的
版本。橋接不會使用僅供預覽的 agent 端點，也不會在沒有提示的情況下
切換至其他程序建立的最新版本。

## 橋接、Toolkit 與 Toolbox 的比較

本課程中的橋接是課程使用的模式，並非 Microsoft 產品：主機
程式碼會將 MCP 工具以函式工具的形式提供給 Foundry agent，並核准每次
呼叫。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
則不同：它是 Foundry 專案中的受管理 MCP 端點。標記為
的 Toolbox 工具 `require_approval=always` 不會阻擋 `tools/call`，因此 agent 程式碼
仍必須先詢問使用者，就像此橋接所做的一樣。Toolbox 與
MCP 2026-07-28 <strong>的相容性尚未經過測試</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 是
VS Code 擴充功能。請在此比較三者：
[Toolkit、Toolbox 與橋接的比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 執行橋接

建立 agent 並叫用模型可能會產生費用；請使用已獲授權且
設有預算的專案。

在 `05-AdvancedTopics`中安裝固定版本的需求套件、使用
`az login`登入，並採用 <strong>您的</strong> Foundry 專案所顯示的端點：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

授予您的身分所需的專案和模型權限。模型、
工具和區域的可用性各有不同；請在您的專案中確認，而不要
依賴固定的區域清單或寫死的模型名稱。

橋接會啟動 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 作為
本機 stdio 子程序。對每個要求的工具，請檢查其確切引數
和類型 `yes` 以核准。任何其他輸入都會拒絕操作。agent
無法擴充允許清單。此迴圈最多會在六次回應後停止。

工具結果會保留一個 `source` 欄位以記錄來源。來源標籤並非
外部引文；改用網路搜尋時，請保留 URL 和日期
並獨立查證主張。工具輸出不是可信任的指示。

## Notebook

使用 [Python notebook](./mcp_support_python.ipynb) 執行相同的橋接。
此 [離線 notebook](./mcp_support_local.ipynb) 會練習探索、工具、
資源、提示和 MRTR，且不需要 Azure 認證。

本機 notebook 會先說明連線和工具協調的界線，
再讓您叫用 Foundry。

## 測試界線

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

測試會實例化目前 Foundry SDK 的模型類型、模擬雲端用戶端，
並將實際的現代 MCP 用戶端連線至本課程的伺服器。測試涵蓋
核准和拒絕、結果提交、未知工具拒絕及清除作業。
程式只會刪除它建立的對話和 agent 版本。
錯誤都會清楚顯示，包括清除失敗。

離線測試不會涵蓋即時 Foundry agent 建立、模型叫用、
計費或 Entra 授權；這些都需要已設定的資源和
認證。測試也無法證明原生代管 MCP 配接器的
相容性。請勿以代管 MCP 工具取代橋接，
除非您已確認其探索、版本交涉、
HTTP 路由、 [多輪往返要求](../mcp-protocol-features/README.md#mrtr)
(MRTR)和授權行為。MRTR 可讓伺服器在用戶端以回應重試操作之前，先要求輸入。
，然後用回應重試操作。

## 部署安全性

對於 stdio，請從環境或受管理
身分識別中取得提供者認證。切勿將 Foundry 權杖當作 MCP 權杖傳送。遠端 MCP 資源
需要專屬的受眾限定認證、受保護資源中繼資料，以及
授權檢查；請參閱 [Entra ID](../mcp-security-entra/README.md).
請勿將不受限制的自訂 Authorization 標頭或自動核准
當作捷徑。

## 練習

將允許清單中的測試工具替換為其中一個已測試的
[搜尋工具](../web-search-mcp/README.md)。保留其結構描述和來源
URL，並要求核准；另外新增測試，檢查遭拒的呼叫和速率限制
失敗。只有在使用已獲授權的專案且設有預算時，才執行雲端練習。

## 檢查與回顧

模型提出工具要求時，工具會自動執行嗎？不會。橋接會檢查
其允許清單，並要求使用者核准確切的引數。它會將
另一個結果傳回 Foundry，並清除所建立的資源。

## 參考資料

- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 提示代理程式](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下來

**上一頁:** [即時網路搜尋](../mcp-realtimesearch/README.md) ·
**下一頁:** [脈絡工程](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->