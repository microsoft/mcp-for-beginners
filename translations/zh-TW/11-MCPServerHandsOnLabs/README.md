# MCP 資料庫與檢索實驗

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這條選修進階路徑接續模組 10，並將先前的 MCP 概念應用
於零售情境。使用 PostgreSQL 建置唯讀零售分析伺服器，
資料列層級安全性 (RLS)，並使用 Azure OpenAI in Microsoft
Foundry 進行產品檢索。使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及（選用）
**MCP Inspector 2.18.0**.
此課程的 [固定版本相依項目](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) 與
[可執行的解決方案](./solution/README.md) 都屬於本課程的一部分。
檢索增強生成 (RAG) 會使用檢索到的資料，為模型的
回應奠定依據。多輪往返請求 (MRTR) 可讓伺服器向用戶端要求
缺少的輸入，再完成作業。

## 選擇下一個實驗

這 13 個實驗共用一個應用程式，並非各自獨立的伺服器。每個實驗預計
45–90 分鐘，不含設定、下載與雲端資源佈建時間。
前面的實驗會說明設計；後續實驗則會以設定和資料庫
作業為基礎。雲端與主機練習為選修，且需要額外服務。
此教學範例不代表已通過正式環境認證。

| 課程 | 重點 | 來源或練習 |
| --- | --- | --- |
| [00 簡介](./00-Introduction/README.md) | MCP 優勢、零售需求、架構、企業模式、技術 | 商業案例與信任邊界 |
| [01 架構](./01-Architecture/README.md) | 分層、多租戶、連線池、資源生命週期、錯誤與取捨 | `server.py`, `retail.py`, `schema.sql` |
| [02 安全性](./02-Security/README.md) | RLS、Azure 身分識別、授權、稽核、測試與威脅回應 | 主體檢查、交易區域內容、目前的 HTTP 授權設計 |
| [03 設定](./03-Setup/README.md) | 工具、Azure 佈建、容器、連線、疑難排解、工作流程 | 先從離線設定開始；服務由操作人員選擇啟用 |
| [04 資料庫](./04-Database/README.md) | 零售結構描述、pgvector、RLS、合成資料、效能、備份與復原 | `schema.sql`, `seed.sql`、實際資料庫驗證 |
| [05 伺服器](./05-MCP-Server/README.md) | SDK 伺服器、連線池、內省、查詢執行、內容、健康狀態、在地測試 | 官方 `MCPServer`、探索、stdio 組合 |
| [06 工具](./06-Tools/README.md) | 驗證、安全查詢、內省、分析、錯誤、最佳化 | 五個路由工具與 MRTR 商店選擇 |
| [07 搜尋](./07-Semantic-Search/README.md) | 嵌入、pgvector、語意/混合式搜尋、最佳化、推薦 | 提供者介面卡、資料匯入、排名與推薦工具 |
| [08 測試](./08-Testing/README.md) | 單元/整合測試、偵錯、逼真負載、監控、CI | 離線 SDK/通訊協定測試，以及選擇性執行的即時 RLS 測試 |
| [09 VS Code](./09-VS-Code/README.md) | 主機設定、聊天、偵錯、提示、工作區與多個伺服器 | 目前的 stdio 設定與明確的請求引數 |
| [10 部署](./10-Deployment/README.md) | 多階段容器、Container Apps、網路、PostgreSQL HA、CI/CD、擴縮、監控 | stdio 容器與設有條件的遠端部署練習；選修 [雙複本實驗](./10-Deployment/two-replicas/README.md) |
| [11 監控](./11-Monitoring/README.md) | Application Insights、記錄、指標、警示、儀表板、操作手冊 | 本機遙測與選用的雲端可觀測性練習 |
| [12 最佳實務](./12-Best-Practices/README.md) | 效能、強化安全性、擴充、營運、成本、社群 | 可量測的總結專題與正式環境驗收門檻 |

## 從這裡開始

**先前的學習路徑:** [模組 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
如果你已具備執行 MCP 伺服器與用戶端的同等經驗，
可以接著進行這個選修階段。熟悉 Python、終端機、基本
SQL 與環境變數會很有幫助。
請閱讀 [簡介](./00-Introduction/README.md)，接著依序完成各個實驗
。請先從 [離線測試](./solution/README.md#run-without-external-services)
開始，再佈建任何資源。必須下載 Python 和相依項目；
離線測試不需要 Azure、PostgreSQL、Docker 或 VS Code。

此應用程式提供具名且帶參數的唯讀操作，而非不受限制的
由模型撰寫的 SQL。安全查詢課程仍會介紹內省與
分析，但不會將 SQL 關鍵字篩選器說成安全邊界。
每次呼叫都必須明確選擇商店；若未選擇，則會使用
多輪往返請求 (MRTR)，而非連線狀態。

## 選擇適當的檢查方式

離線測試會測試 **實際使用的官方 SDK**, 探索、JSON-RPC stdio、
必要 `resultType`、版本拒絕、全部五個工具、MRTR、引數
驗證、寫入 stderr 的操作人員記錄，以及注入的資料庫/提供者邊界。
這些測試 <strong>無法</strong> 證明 PostgreSQL RLS、pgvector 排名品質、Azure 身分識別、
Foundry 部署可用性、VS Code 互通性、容器建置，
或 Azure 基礎架構。

即時資料庫測試只會在 `TEST_DATABASE_URL` 指出一個已
佈建、植入資料且可丟棄的實驗資料庫時執行。若未設定該值，pytest
會略過即時測試；請使用真正的資料庫檢查 RLS。預設測試指令
不會部署雲端資源、啟動 Docker 或產生雲端費用。

## 官方參考資料

- [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [安全性最佳實務](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP 社群](https://modelcontextprotocol.io/community/communication)

完成總結專題後，請接著學習 [模組 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->