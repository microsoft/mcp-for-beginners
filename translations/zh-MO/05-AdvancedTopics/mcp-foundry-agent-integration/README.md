# 將 Microsoft Foundry 代理程式連接至現行 MCP

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 及 `openai` **3.44.0**, requirements.txt 中固定的版本
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端佈建。請完成 [Module 09](../../09-CaseStudy/README.md)
以及 [Stage 3 Entra lesson](../mcp-security-entra/README.md)。離線
測試無需 Foundry 專案；即時橋接則需要。
基於角色的存取控制 (RBAC) 透過已指派的角色授予權限。

## 學習目標

- 探索真正的 MCP 伺服器，並將其工具提供給 Foundry 代理程式使用。
- 設定專案端點及現有的模型部署。
- 透過官方且固定版本的 MCP 用戶端路由代理程式函式呼叫。
- 要求核准、保留來源資料，並顯示工具錯誤。
- 清理應用程式建立的對話及代理程式版本。

## 為何使用主機端橋接

此範例使用 **Foundry 函式工具及官方 MCP 用戶端**
來協調工具、要求核准及處理回應。它不會
假設託管原生 MCP 連接器支援目標修訂版本。

此 [橋接](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 會建立一個 `PromptAgentDefinition` 並採用
`FunctionTool` 從 MCP 伺服器探索到的結構描述。本機主機會執行
已核准的函式呼叫，使用 `Client(..., mode="2026-07-28")`，然後透過 Foundry Responses API 傳送
`function_call_output` 項目。
允許清單只包含唯讀的 `route_query` 工具。

Microsoft Foundry 是產品名稱；Python 套件仍然是
`azure-ai-projects`。 `agents.create_version` 已安裝的 SDK 使用
`get_openai_client()`，而非 threads/runs，這與舊版 Persistent Agents API 不同。
每個 Responses 要求都會包含一個 `AgentReference` 固定至所建立的
版本。橋接不會使用僅限預覽版的代理程式端點，也不會在未提示的情況下
切換至另一個程序所建立的最新版本。

## Bridge、Toolkit 與 Toolbox 的比較

本課程的橋接是一種課程模式，並非 Microsoft 產品：主機
程式碼會以函式工具形式，向 Foundry 代理程式提供 MCP 工具，並核准每次
呼叫。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
則不同：它是 Foundry 專案中的受管理 MCP 端點。標記為
的 Toolbox 工具 `require_approval=always` 不會阻止操作 `tools/call`，因此代理程式程式碼
仍須先詢問使用者，與此橋接的做法相同。Toolbox 與
MCP 2026-07-28 <strong>的相容性尚未經過測試</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 是
VS Code 擴充功能。請在此比較三者：
[Toolkit、Toolbox 與橋接的比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 執行橋接

建立代理程式及呼叫模型可能會產生費用；請使用已獲授權且設有預算的
專案。

在 `05-AdvancedTopics`中安裝固定版本的需求套件、登入
`az login`，並使用 <strong>你的</strong> Foundry 專案所顯示的端點：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

授予你的身分所需的專案及模型權限。模型、
工具及區域的可用性各有不同；請在你的專案中確認，而不要
依賴固定的區域清單或寫死的模型名稱。

橋接會啟動 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 作為
本機 stdio 子程序。對每項要求執行的工具，請檢查其確切引數
及類型 `yes` 以作出核准。任何其他輸入都會拒絕操作。代理程式
無法擴大允許清單。循環最多會在六次回應後停止。

工具結果會保留一個 `source` 欄位，以記錄來源。來源標籤並非
外部引文；如改用網絡搜尋，請保留網址及日期，並獨立核實聲稱。工具輸出並非可信指示。
工具輸出並非可信指示。

## 筆記本

使用 [Python 筆記本](./mcp_support_python.ipynb) 執行相同的橋接。
此 [離線筆記本](./mcp_support_local.ipynb) 會在沒有 Azure 認證資料的情況下，練習探索、工具、
資源、提示及 MRTR。

本機筆記本會先講解連線及工具協調的界線，
然後才呼叫 Foundry。

## 測試界線

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

測試會建立現行 Foundry SDK 模型類型、模擬雲端用戶端，
並將真正的現代 MCP 用戶端連接至本課程伺服器。測試涵蓋
核准與拒絕、結果提交、拒絕未知工具，以及清理。
程式只會刪除它所建立的對話及代理程式版本。
錯誤會清楚顯示，包括清理失敗。

離線測試不會涵蓋即時 Foundry 代理程式建立、模型呼叫、
計費或 Entra 授權；這些操作需要已設定的資源及
認證資料。測試亦無法證明原生託管 MCP 配接器
的相容性。請勿以託管 MCP 工具
取代橋接，除非你已確認其探索、版本協商、
HTTP 路由、 [多輪往返要求](../mcp-protocol-features/README.md#mrtr)
(MRTR)及授權行為。MRTR 讓伺服器可在用戶端收到回應後重試操作之前，先要求輸入。
（MRTR）

## 部署安全性

使用 stdio 時，請從環境或受管理身分取得提供者認證資料。
切勿將 Foundry 權杖當作 MCP 權杖傳送。遠端 MCP 資源
需要其專屬的受眾綁定認證資料、受保護資源中繼資料，以及
授權檢查；請參閱 [Entra ID](../mcp-security-entra/README.md).
切勿以不受限制的自訂 Authorization 標頭或自動核准作為
捷徑。

## 練習

將允許清單中的測試工具替換為其中一項已測試的
[搜尋工具](../web-search-mcp/README.md)。保留其結構描述及來源
網址，要求核准，並加入測試以涵蓋遭拒的呼叫及速率限制
失敗。只有在使用已獲授權的專案並設有預算時，才執行雲端練習。

## 檢查與回顧

模型提出工具要求會否自動執行工具？不會。橋接會檢查
其允許清單，並要求使用者核准確切的引數。橋接會將
獨立的結果傳回 Foundry，並清理其建立的資源。

## 參考資料

- [Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 提示代理程式](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一課:** [即時網絡搜尋](../mcp-realtimesearch/README.md) ·
**下一課:** [情境工程](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->