# 案例研究：Azure AI Travel Agents

## 概覽

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理參考應用程式。其協調器會解讀旅遊
要求，並透過 MCP 用戶端呼叫專門工具。MCP 標準化這些
工具互動；但本身不會協調代理或儲存對話。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20–40 分鐘，不包括設定、下載，
及雲端佈建。請先完成 [文件案例研究](./docs-mcp/README.md)
。這項調查需要使用瀏覽器及連結的原始碼；是否執行
應用程式則屬自選。

「 <em>協調器</em> 」是負責協調步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連接至提供稱為工具之操作的伺服器。

本說明根據上游
[README（修訂版本 c80ca461）](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，並於 2026 年 12 月 3 日審閱。此處未有驗證外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不能證明
其支援協定或已適合投入生產環境。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤使用者要求如何經過專門服務，再返回使用者介面。
- 比較不同協調框架，同時維持一致的工具界線。
- 識別部署、身分識別、模型推論及可觀測性應由哪個部分負責。

## 架構

![旅遊應用程式使用者介面、協調器及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件記載了三種可獨立使用的協調選項：
**LangChain.js**, **LlamaIndex.TS**, 以及 **Microsoft Agent Framework**. 每個
協調器都會協調代理及 MCP 用戶端。MCP 伺服器則以
Python、Node.js、Java 及 .NET 獨立實作。

文件記載的代理職責如下：

| 元件 | 職責 |
|---|---|
| 客戶查詢理解 | 從使用者要求中擷取旅遊偏好。 |
| 目的地推薦 | 根據這些偏好建議目的地。 |
| 行程規劃 | 編排行程及旅遊計劃。 |
| Echo Ping | 提供用於連線檢查的小型 MCP 伺服器範例。 |

容器支援部署至 Azure Container Apps。上游 README
亦介紹 OpenTelemetry 檢測及 Aspire Dashboard。
協調器、模型供應商及 MCP 伺服器各自負責不同範疇：更改
模型端點不一定需要更改工具的輸入結構描述。

不要假設每個部署都包含 Azure AI Search、MCP
伺服器會管理對話，或應用程式只因在 Azure 上執行便已啟用身分識別控制。
請檢查所選的上游版本
及部署設定，確認這些屬性。

## 追蹤旅遊要求

考慮以下要求：「安排巴黎三日遊，行程包括博物館及公共
交通。」

1. 使用者介面會將要求傳送至所選的應用程式協調器。
2. 查詢理解元件會擷取目的地、行程日數及
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫相應的目的地及
   行程工具。每部伺服器都會獨立驗證其工具引數。
4. 協調器會結合工具結果與模型輸出，並將計劃
   傳回使用者介面。
5. 可觀測性會記錄個別呼叫，讓人能夠
   分辨故障與不完整或不受支援的建議。

這是根據文件所述元件作出的概念性追蹤，並非實際執行記錄。
旅遊建議並不代表已確認預訂。任何可進行預訂
或付款的擴充功能都需要明確批准及伺服器端授權；
工具註解只是提示，並不會強制執行權限。

## 動手調查

請按照上游
[設定及架構指示](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
使用所選修訂版本，而不要照抄舊的部署指令碼。

1. 在連結的 README 中找出架構圖，並選擇一個
   協調器。在圖中識別使用者介面、協調器及工具伺服器。
2. 記錄巴黎要求從使用者傳送至行程服務
   再返回的路徑，並與 [上述概念性追蹤作比較](#follow-a-travel-request).
3. 自選：檢查所選實作，追蹤某個工具的結構描述及
   實作。記錄其輸入、輸出、資料來源及失敗情況。
4. 如要在自己的環境中執行，請檢查實際使用的協定修訂版本。
   對於 MCP 2026-07-28，請傳送包含 `2026-07-28` 版本的要求
   `_meta` (例如 `server/discover`，然後檢查 `supportedVersions`),
   再列出並呼叫唯讀工具。正常運作的 `initialize` 握手只證明
   與舊版互通，並不能證明支援目前的協定。
5. 在另一個協調變體中比較相同的工具界線。將
   框架專屬狀態與協定訊息及業務邏輯分開。

上游本機預覽使用 Docker Model Runner 及大型模型；它
不屬於本模組的離線 Python 測試套件。Azure 部署可能會建立
需付費的資源。執行前請檢查先決條件、費用估算、身分識別設定
及清理指示。

如原始碼路徑已變更，請使用上述固定版本的 README，不要假設
最新分支與之相同。如本機模型或容器無法啟動，
請檢查上游先決條件及記錄；完成圖表練習
並不需要部署。

## 檢查理解程度

哪個元件負責協調代理？由協調器負責；MCP 負責傳送
用戶端與伺服器之間的工具要求。建議並不代表已確認預訂。
對於預訂工具，必須取得明確批准，並在
伺服器端執行授權，而不能只依賴提示。

## 可沿用的模式

由應用程式負責協調，提供範圍精簡的工具介面，並在伺服器界線驗證資料。
對受保護的 HTTP 工具，應使用每個要求各自的身分識別及授權，
而非依賴先前的連線或
工作階段識別碼。受保護的遠端伺服器應優先使用
[目前的 MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；stdio 認證資料則應從環境中取得。

這些是適用於你實作的設計建議，並非表示
每個上游變體都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 接下來

- 上一個： [擷取文件](./docs-mcp/README.md)
- 可選的下一個案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->