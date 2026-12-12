# MCP 資料庫與檢索實驗

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個進階選修學習路徑接續第 10 個模組，並將先前的 MCP 概念應用
於零售情境。使用 PostgreSQL 建立唯讀零售分析伺服器，
行級安全性 (RLS)，並使用 Microsoft
Foundry 中的 Azure OpenAI 進行產品檢索。使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及（選用）
**MCP Inspector 2.18.0**.
此課程的 [固定版本相依項目](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) 和
[可執行的解決方案](./solution/README.md) 均屬於本課程內容。
檢索增強生成 (RAG) 會使用檢索到的資料，為模型的
回應提供依據。多輪往返請求 (MRTR) 讓伺服器在完成操作前向用戶端索取
所缺的輸入。

## 選擇下一個實驗

這 13 個實驗共用一個應用程式，並非各自使用不同的伺服器。每個實驗預計
需時 45–90 分鐘，不包括設定、下載及雲端資源佈建。
前面的實驗會說明設計；後續實驗則以設定及資料庫
工作為基礎。雲端與主機練習均為選修，並需要額外服務。
此教學範例並非生產環境認證。

| 課程 | 重點 | 資料來源或練習 |
| --- | --- | --- |
| [00 簡介](./00-Introduction/README.md) | MCP 的優點、零售需求、架構、企業模式、技術 | 商業案例與信任邊界 |
| [01 架構](./01-Architecture/README.md) | 分層、多租戶、連線池、資源生命週期、錯誤與取捨 | `server.py`, `retail.py`, `schema.sql` |
| [02 安全性](./02-Security/README.md) | RLS、Azure 身分識別、授權、稽核、測試與威脅應對 | 主體檢查、交易本機內容、目前的 HTTP 授權設計 |
| [03 設定](./03-Setup/README.md) | 工具、Azure 佈建、容器、連線、疑難排解、工作流程 | 先進行離線設定；服務由操作人員自行控制，屬選修項目 |
| [04 資料庫](./04-Database/README.md) | 零售結構描述、pgvector、RLS、合成資料、效能、備份與復原 | `schema.sql`, `seed.sql`，並驗證實際資料庫 |
| [05 伺服器](./05-MCP-Server/README.md) | SDK 伺服器、連線池、內省、查詢執行、內容、健康狀態、本機測試 | 官方 `MCPServer`、探索、stdio 組合 |
| [06 工具](./06-Tools/README.md) | 驗證、安全查詢、內省、分析、錯誤、最佳化 | 五種路由工具與 MRTR 門市選擇 |
| [07 搜尋](./07-Semantic-Search/README.md) | 嵌入向量、pgvector、語意/混合搜尋、最佳化、推薦 | 提供者介接器、資料匯入、排名與推薦工具 |
| [08 測試](./08-Testing/README.md) | 單元/整合測試、偵錯、模擬實際情況的負載、監察、CI | 離線 SDK/通訊協定測試，以及選擇性執行的即時 RLS 測試 |
| [09 VS Code](./09-VS-Code/README.md) | 主機設定、聊天、偵錯、提示、工作區與多個伺服器 | 目前的 stdio 設定及明確的請求引數 |
| [10 部署](./10-Deployment/README.md) | 多階段容器、Container Apps、網絡、PostgreSQL HA、CI/CD、擴展、監察 | Stdio 容器及設有條件的遠端部署練習；選修 [雙複本實驗](./10-Deployment/two-replicas/README.md) |
| [11 監察](./11-Monitoring/README.md) | Application Insights、記錄、指標、警示、儀表板、操作手冊 | 本機遙測及選修的雲端可觀測性練習 |
| [12 最佳實踐](./12-Best-Practices/README.md) | 效能、強化、擴展、營運、成本、社群 | 可量度的總結專題及生產環境驗收門檻 |

## 從這裡開始

**先前的學習路徑:** [第 10 個模組](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
如果你已具備使用 MCP 伺服器及用戶端的同等經驗，
可繼續這個選修階段。熟悉 Python、終端機、基本
SQL 及環境變數會有所幫助。
請閱讀 [簡介](./00-Introduction/README.md)，然後按順序完成各個實驗
。請從 [離線測試](./solution/README.md#run-without-external-services)
開始，再佈建任何資源。離線測試需要 Python 及相依項目下載；
但不需要 Azure、PostgreSQL、Docker 或 VS Code。

此應用程式提供具名且帶參數的唯讀操作，而非不受限制的
由模型編寫的 SQL。安全查詢課程仍會涵蓋內省及
分析，但不會暗示 SQL 關鍵字篩選器可作為安全邊界。
每次呼叫都會明確選擇門市；若未選擇，則會使用
多輪往返請求 (MRTR)，而非連線狀態。

## 選擇合適的驗證

離線測試會使用 **實際的官方 SDK**, 探索、JSON-RPC stdio、
必要項目 `resultType`、版本拒絕、全部五種工具、MRTR、引數
驗證、操作人員的 stderr 記錄，以及注入的資料庫/提供者邊界。
這些測試 <strong>不會</strong> 證明 PostgreSQL RLS、pgvector 排名品質、Azure 身分識別、
Foundry 部署可用性、VS Code 互通性、容器建置，
或 Azure 基礎架構。

只有在 `TEST_DATABASE_URL` 指出一個已
佈建、填入種子資料且可丟棄的實驗室資料庫時，才會執行即時資料庫測試。若未設定該項目，pytest
會略過即時測試；請使用真實資料庫檢查 RLS。預設測試指令
不會部署雲端資源、啟動 Docker，亦不會產生雲端費用。

## 官方參考資料

- [版本修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [安全最佳實踐](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP 社群](https://modelcontextprotocol.io/community/communication)

完成總結專題後，請繼續學習 [第 12 個模組](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->