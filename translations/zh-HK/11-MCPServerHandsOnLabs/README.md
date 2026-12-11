# MCP 資料庫及檢索實驗課程

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個進階選修課程接續第 10 模組，並將之前學過的 MCP 概念應用於
零售場景。使用 PostgreSQL 建立唯讀零售分析伺服器，
行級安全性 (RLS)，並使用 Microsoft
Foundry 進行產品檢索。使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及（可選的）
**MCP Inspector 2.18.0**.
本課程採用 [固定版本的相依套件](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) 及
[可執行的解決方案](./solution/README.md) 。
檢索增強生成 (RAG) 會使用檢索到的資料，為模型的
回應提供依據。多輪往返請求 (MRTR) 讓伺服器可以向用戶端要求
缺少的輸入資料，然後才完成操作。

## 選擇下一個實驗課程

這 13 個實驗課程共用同一個應用程式，並非各自獨立的伺服器。每個實驗課程預計需時
45–90 分鐘，不包括設定、下載及雲端佈建時間。
前期實驗課程會講解設計；後期課程則會沿用設定及資料庫
操作。雲端及主機練習均屬選修，並需要額外服務。
這個教學範例並非正式環境認證。

| 課程 | 重點 | 來源或練習 |
| --- | --- | --- |
| [00 簡介](./00-Introduction/README.md) | MCP 的優點、零售業要求、架構、企業模式、技術 | 商業案例及信任邊界 |
| [01 架構](./01-Architecture/README.md) | 層級、多租戶、連線集區、資源生命週期、錯誤及取捨 | `server.py`, `retail.py`, `schema.sql` |
| [02 安全性](./02-Security/README.md) | RLS、Azure 身份識別、授權、稽核、測試及威脅應對 | 主體檢查、交易本機內容、現行 HTTP 授權設計 |
| [03 設定](./03-Setup/README.md) | 工具、Azure 佈建、容器、連線、疑難排解、工作流程 | 先進行離線設定；服務由操作人員控制，並可選擇使用 |
| [04 資料庫](./04-Database/README.md) | 零售業結構描述、pgvector、RLS、合成資料、效能、備份及復原 | `schema.sql`, `seed.sql`，以及真實資料庫驗證 |
| [05 伺服器](./05-MCP-Server/README.md) | SDK 伺服器、連線集區、內省、查詢執行、內容、健康狀態、本機測試 | 官方 `MCPServer`、探索、stdio 組合 |
| [06 工具](./06-Tools/README.md) | 驗證、安全查詢、內省、分析、錯誤、最佳化 | 五個路由工具及 MRTR 門市選擇 |
| [07 搜尋](./07-Semantic-Search/README.md) | 嵌入向量、pgvector、語意/混合式搜尋、最佳化、推薦 | 提供者介面卡、資料匯入、排名及推薦工具 |
| [08 測試](./08-Testing/README.md) | 單元/整合測試、偵錯、真實負載、監察、CI | 離線 SDK/線路測試及選擇性即時 RLS 測試 |
| [09 VS Code](./09-VS-Code/README.md) | 主機設定、聊天、偵錯、提示、工作區及多個伺服器 | 現行 stdio 設定及明確的請求引數 |
| [10 部署](./10-Deployment/README.md) | 多階段容器、Container Apps、網絡、PostgreSQL 高可用性、CI/CD、擴展、監察 | stdio 容器及設有條件的遠端部署練習；選修 [兩個複本的實驗課程](./10-Deployment/two-replicas/README.md) |
| [11 監察](./11-Monitoring/README.md) | Application Insights、記錄、指標、警示、儀表板、操作手冊 | 本機遙測及可選的雲端可觀測性練習 |
| [12 最佳做法](./12-Best-Practices/README.md) | 效能、加固、擴展、營運、成本、社群 | 可量度的總結專題及正式環境驗收閘門 |

## 由此開始

**上一段學習路徑:** [第 10 模組](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
如果你已具備操作 MCP 伺服器及用戶端的同等經驗，
便可繼續這個選修階段。熟悉 Python、終端機、基本
SQL 及環境變數會有幫助。
請閱讀 [簡介](./00-Introduction/README.md)，然後依次完成各個實驗課程
。先從 [離線測試](./solution/README.md#run-without-external-services)
開始，再佈建任何服務。離線測試需要 Python 及下載相依套件；
但不需要 Azure、PostgreSQL、Docker 或 VS Code。

應用程式提供具名且已參數化的唯讀操作，而非不受限制、由模型撰寫的
SQL。安全查詢課程仍會介紹內省及
分析，但不會暗示 SQL 關鍵字篩選器可以作為安全邊界。
每次呼叫都必須明確選擇門市；若未選擇，便會使用
多輪往返請求 (MRTR)，而非連線狀態。

## 選擇合適的檢查方式

離線測試會檢驗 **實際使用的官方 SDK**, 探索、JSON-RPC stdio、
必須的 `resultType`、版本拒絕、全部五個工具、MRTR、引數
驗證、stderr 操作人員記錄，以及注入的資料庫/提供者邊界。
這些測試 <strong>並不能</strong> 證明 PostgreSQL RLS、pgvector 排名品質、Azure 身份識別、
Foundry 部署可用性、VS Code 互通性、容器建置，
或 Azure 基礎結構。

即時資料庫測試只會在 `TEST_DATABASE_URL` 指明一個已
佈建、已載入種子資料且可棄置的實驗資料庫時執行。若沒有設定該項目，pytest
便會略過即時測試；請使用真實資料庫檢查 RLS。預設測試指令
不會部署雲端資源、啟動 Docker 或產生雲端費用。

## 官方參考資料

- [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP 社群](https://modelcontextprotocol.io/community/communication)

完成總結專題後，請繼續學習 [第 12 模組](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->