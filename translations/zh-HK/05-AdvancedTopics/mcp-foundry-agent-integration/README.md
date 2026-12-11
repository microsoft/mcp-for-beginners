# 將 Microsoft Foundry 代理程式連接至現行 MCP

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 及 `openai` **3.44.0**, 固定在
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
及 [階段 3 Entra 課程](../mcp-security-entra/README.md)。離線
測試不需要 Foundry 專案；即時橋接器則需要。
角色型存取控制 (RBAC) 透過已指派的角色授予權限。

## 學習目標

- 探索真正的 MCP 伺服器，並將其工具提供給 Foundry 代理程式使用。
- 設定專案端點及現有模型部署。
- 透過正式發布且版本固定的 MCP 用戶端，路由代理程式函式呼叫。
- 要求核准、保留來源資料，並顯示工具失敗情況。
- 清理應用程式建立的對話及代理程式版本。

## 為何使用主機端橋接器

此範例使用 **Foundry 函式工具及官方 MCP 用戶端**
來協調工具、要求核准及處理回應。它不會
假設託管原生 MCP 連接器支援目標修訂版本。

此 [橋接器](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 會建立一個 `PromptAgentDefinition` 其中包含
`FunctionTool` 從 MCP 伺服器探索到的結構描述。本機主機會執行
已核准的函式呼叫，使用 `Client(..., mode="2026-07-28")`，然後透過 Foundry Responses API 傳回
`function_call_output` 項目。
允許清單只包含唯讀的 `route_query` 工具。

Microsoft Foundry 是產品名稱；Python 套件仍然是
`azure-ai-projects`。已安裝的 SDK 使用 `agents.create_version` 及
`get_openai_client()`，而不是執行緒/（來自較舊的 Persistent Agents API）。
每個 Responses 要求都會包含一個 `AgentReference` 固定至已建立的
版本。橋接器不會使用僅供預覽的代理程式端點，也不會暗中
切換至另一個程序建立的最新版本。

## 橋接器、Toolkit 與 Toolbox 的比較

本課程的橋接器是課程中的模式，並非 Microsoft 產品：你的主機
程式碼會將 MCP 工具作為函式工具提供給 Foundry 代理程式，並在每次
呼叫時要求核准。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
則不同：它是 Foundry 專案中的受管理 MCP 端點。標示為
的 Toolbox 工具 `require_approval=always` 不會阻止操作 `tools/call`，因此代理程式程式碼
仍須先詢問使用者，正如本橋接器所做的一樣。Toolbox 與
MCP 2026-07-28 <strong>的相容性尚未經過測試</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 是
VS Code 擴充功能。請在此比較三者：
[Toolkit、Toolbox 與橋接器的比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 執行橋接器

建立代理程式及叫用模型可能會產生費用；請使用已獲授權且設有預算的
專案。

在 `05-AdvancedTopics`中安裝固定版本的需求套件，使用
`az login`登入，並使用 <strong>你的</strong> Foundry 專案所顯示的端點：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

授予你的身分所需的專案及模型權限。模型、工具及區域的可用情況各有不同；請在你的專案中確認，
不要依賴固定的區域清單或硬編碼的模型名稱。
；

橋接器會啟動 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 作為
本機 stdio 子程序。對於每項要求的工具，請檢視其確切引數
和類型， `yes` 並核准。任何其他輸入都會拒絕操作。代理程式
無法擴充允許清單。迴圈最多會在六次回應後停止。

工具結果會保留 `source` 欄位以記錄來源。來源標籤並非
外部引文；改用網絡搜尋時，請保留網址及日期
並獨立核實主張。工具輸出並非可信指示。

## 筆記簿

使用 [Python 筆記簿](./mcp_support_python.ipynb) 執行相同的橋接器。
此 [離線筆記簿](./mcp_support_local.ipynb) 會練習探索、工具、
資源、提示及 MRTR，無需 Azure 認證。

本機筆記簿會先講解連線及工具協調的界線，
然後才呼叫 Foundry。

## 測試界線

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

測試會建立現行 Foundry SDK 模型類型的實例、模擬雲端用戶端，
並將真正的現代 MCP 用戶端連接至本課程的伺服器。測試涵蓋
核准及拒絕、提交結果、拒絕未知工具，以及清理。
程式只會刪除它建立的對話及代理程式版本。
錯誤（包括清理失敗）都會顯示出來。

離線測試不會測試即時 Foundry 代理程式建立、模型叫用、
計費或 Entra 授權；這些都需要已設定的資源及
認證。測試亦不會證明原生託管 MCP 配接器
的相容性。在確認之前，請勿以託管 MCP 工具
取代橋接器；你需要先驗證其探索、版本協商、
HTTP 路由、 [多輪往返要求](../mcp-protocol-features/README.md#mrtr)
(MRTR)及授權行為。MRTR 讓伺服器可以要求輸入，
然後用戶端再以回應重試操作。

## 部署安全性

使用 stdio 時，請從環境或受管理身分取得供應者
認證。切勿將 Foundry 權杖作為 MCP 權杖傳送。遠端 MCP 資源
需要專屬的受眾綁定認證、受保護資源中繼資料，以及
授權檢查；請參閱 [Entra ID](../mcp-security-entra/README.md).
請勿以不受限制的自訂 Authorization 標頭或自動核准
作為捷徑。

## 練習

將允許清單中的固定測試工具替換為其中一個已測試的
[搜尋工具](../web-search-mcp/README.md)。保留其結構描述及來源
網址，要求核准，並加入遭拒呼叫及速率限制
失敗的測試。只有在使用已獲授權的專案並設有預算時，才執行雲端練習。

## 檢查與回顧

模型提出工具要求時，工具會自動執行嗎？不會。橋接器會檢查
其允許清單，並要求使用者核准確切引數。它會將獨立的結果傳回
Foundry，並清理自己建立的資源。

## 參考資料

- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 提示代理程式](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下來

**上一課:** [即時網絡搜尋](../mcp-realtimesearch/README.md) ·
**下一課:** [上下文工程](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->