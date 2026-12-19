# 將 Microsoft Foundry 代理程式連線至目前版本的 MCP

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 和 `openai` **3.44.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含設定、下載，
和雲端佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
和 [Entra 階段 3 課程](../mcp-security-entra/README.md)。離線
測試不需要 Foundry 專案；即時橋接則需要。
角色型存取控制 (RBAC) 會透過指派的角色授予權限。

## 學習目標

- 探索實際的 MCP 伺服器，並讓其工具可供 Foundry 代理程式使用。
- 設定專案端點和現有的模型部署。
- 透過官方且版本固定的 MCP 用戶端轉送代理程式函式呼叫。
- 要求核准、保留來源資料，並呈現工具失敗情況。
- 清除應用程式建立的對話和代理程式版本。

## 為何使用主機端橋接

此範例使用 **Foundry 函式工具以及官方 MCP 用戶端**
來協調工具、要求核准及處理回應。它並未
假設託管的原生 MCP 連接器支援目標修訂版本。

此 [橋接](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 會建立一個 `PromptAgentDefinition` 其中包含
`FunctionTool` 從 MCP 伺服器探索到的結構描述。本機主機會使用
已核准的函式呼叫， `Client(..., mode="2026-07-28")`，然後透過 Foundry Responses API 將
`function_call_output` 項目傳回。
允許清單僅包含唯讀的 `route_query` 工具。

Microsoft Foundry 是產品名稱；Python 套件仍然是
`azure-ai-projects`。已安裝的 SDK 使用 `agents.create_version` 和
`get_openai_client()`，而不是舊版 Persistent Agents API 的 threads/runs。
每個 Responses 要求都包含一個 `AgentReference` 固定至所建立的
版本。橋接不會使用僅供預覽的代理程式端點，也不會悄悄
切換至其他程序建立的最新版本。

## 橋接與 Toolkit、Toolbox 的比較

本課程的橋接是一種課程模式，並非 Microsoft 產品：您的主機
程式碼會將 MCP 工具做為函式工具提供給 Foundry 代理程式，並核准每個
呼叫。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
則不同：它是 Foundry 專案中的託管 MCP 端點。標記為
的 Toolbox 工具 `require_approval=always` 不會封鎖 `tools/call`，因此代理程式程式碼
仍必須先詢問使用者，就像此橋接所做的一樣。Toolbox 與
MCP 2026-07-28 <strong>的相容性尚未經過測試</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 是
VS Code 擴充功能。請在
[Toolkit、Toolbox 與橋接的比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 執行橋接

建立代理程式並呼叫模型可能會產生費用；請使用已獲授權且
設有預算的專案。

在 `05-AdvancedTopics`中，安裝固定版本的需求套件、登入
`az login`，並使用 <strong>您的</strong> Foundry 專案所顯示的端點：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

授予您的身分必要的專案和模型權限。模型、
工具及區域的可用性各有不同；請在您的專案中確認，而不是
依賴固定的區域清單或硬編碼的模型名稱。

橋接會啟動 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 做為
本機 stdio 子程序。對於每個要求的工具，請檢查其確切引數
和類型 `yes` 以核准操作。任何其他輸入都會拒絕操作。代理程式
無法擴增允許清單。此迴圈最多會在六次回應後停止。

工具結果會保留 `source` 欄位以標示來源。來源標籤並不是
外部引文；改用網頁搜尋時，請保留 URL 和日期
並獨立查證主張。工具輸出不是可信任的指示。

## 筆記本

使用 [Python 筆記本](./mcp_support_python.ipynb) 執行相同的橋接。
這個 [離線筆記本](./mcp_support_local.ipynb) 會練習探索、工具、
資源、提示和 MRTR，且不需要 Azure 認證。

本機筆記本會先教您連線和工具協調的界線，
再呼叫 Foundry。

## 測試界線

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

測試會建立目前 Foundry SDK 模型類型的實例、模擬雲端用戶端，
並將實際的現代 MCP 用戶端連線至本課程的伺服器。測試涵蓋
核准與拒絕、結果提交、未知工具拒絕，以及清除作業。
程式只會刪除自己建立的對話和代理程式版本。
錯誤會維持可見，包括清除失敗。

離線測試不會涵蓋即時 Foundry 代理程式建立、模型呼叫、
計費或 Entra 授權；這些都需要已設定的資源和
認證。測試也無法證明原生託管 MCP 配接器的
相容性。請勿以託管 MCP 工具取代橋接，
除非您已確認其探索、版本協商、
HTTP 路由、 [多輪往返要求](../mcp-protocol-features/README.md#mrtr)
(MRTR)，以及授權行為。MRTR 可讓伺服器在用戶端使用回應重試操作之前，要求輸入
資料。

## 部署安全性

對於 stdio，請從環境或受控身分取得提供者認證。
切勿將 Foundry 權杖做為 MCP 權杖傳送。遠端 MCP 資源
需要自己的受眾綁定認證、受保護資源中繼資料，以及
授權檢查；請參閱 [Entra ID](../mcp-security-entra/README.md).
請勿將不受限制的自訂 Authorization 標頭或自動核准
當作捷徑。

## 練習

將允許清單中的範例工具換成其中一個經測試的
[搜尋工具](../web-search-mcp/README.md)。保留其結構描述和來源
URL，要求核准，並新增拒絕呼叫和速率限制
失敗情況的測試。只有在使用已獲授權的專案且有預算時，才執行雲端練習。

## 檢查與回顧

模型的工具要求會自動執行工具嗎？不會。橋接會檢查
其允許清單，並要求使用者核准確切的引數。它會將
個別結果傳回 Foundry，並清除自己建立的資源。

## 參考資料

- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 提示代理程式](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下來

**上一頁:** [即時網頁搜尋](../mcp-realtimesearch/README.md) ·
**下一頁:** [脈絡工程](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->