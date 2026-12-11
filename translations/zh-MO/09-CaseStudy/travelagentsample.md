# 案例研究：Azure AI Travel Agents

## 概覽

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理參考應用程式。其協調器會解讀旅遊
請求，並透過 MCP 用戶端呼叫專用工具。MCP 將這些
工具互動標準化；但本身不會協調代理或儲存對話。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定、下載及
雲端資源佈建。請先完成 [文件案例](./docs-mcp/README.md)
。此調查需要瀏覽器及連結的原始碼；是否執行
應用程式則屬可選。

「 <em>協調器</em> 」是負責協調各步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連接至伺服器，而伺服器會提供稱為工具的操作。

此說明根據上游的
[README，修訂版本為 c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，並於 2026 年 12 月 3 日審閱。此處尚未驗證外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不能證明
其支援此協定或已適合投入正式環境。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤使用者請求如何經過專用服務並返回介面。
- 比較不同協調框架，同時維持一致的工具邊界。
- 識別部署、身分識別、模型推理及可觀測性各自所屬的位置。

## 架構

![旅遊應用程式介面、協調器及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件列出三種獨立的協調方案：
**LangChain.js**, **LlamaIndex.TS**, 及 **Microsoft Agent Framework**. 各個
協調器都會協調代理及 MCP 用戶端。MCP 伺服器則
分別以 Python、Node.js、Java 及 .NET 獨立實作。

文件所述的代理職責如下：

| 元件 | 職責 |
|---|---|
| 理解客戶查詢 | 從使用者請求中提取旅遊偏好。 |
| 目的地推薦 | 根據這些偏好建議目的地。 |
| 行程規劃 | 編排行程及旅遊計劃。 |
| Echo Ping | 提供簡單的 MCP 伺服器範例，以檢查連線。 |

容器支援部署至 Azure Container Apps。上游 README
亦介紹 OpenTelemetry 插樁及 Aspire Dashboard。
協調器、模型提供者及 MCP 伺服器是不同的範疇：更改
模型端點未必需要更改工具的輸入結構描述。

請勿假設每個部署都包含 Azure AI Search、MCP
伺服器會管理對話，或僅因應用程式在 Azure 執行，
便認為已啟用身分識別控制。請檢查所選的上游版本
及部署設定，以確認這些功能。

## 追蹤旅遊請求

考慮以下請求：「規劃一次為期三天的巴黎之旅，參觀博物館並乘搭公共
交通工具。」

1. 介面會將請求傳送至所選的應用程式協調器。
2. 查詢理解元件會提取目的地、行程日數及
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫合適的目的地及
   行程工具。每個伺服器都會獨立驗證其工具引數。
4. 協調器會將工具結果與模型輸出結合，然後把計劃傳回
   介面。
5. 可觀測性會記錄個別呼叫，以便區分故障
   與不完整或不受支援的推薦。

這是根據文件所述元件構想的追蹤流程，並非實際擷取的
執行記錄。旅遊推薦並不代表已確認預訂。任何預訂或付款
功能的擴充都需要明確批准及伺服器端授權；
工具註解只是提示，並非權限控制機制。

## 實作調查

請按照上游所提供的
[設定及架構指引](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
操作所選修訂版本，而非複製舊版部署指令碼。

1. 在連結的 README 中找出架構圖，並選擇一個
   協調器。在圖中識別介面、協調器及工具伺服器。
2. 記錄巴黎請求從使用者傳至行程服務
   再返回的路徑，並與 [上文的概念追蹤流程](#follow-a-travel-request).
3. 作比較。可選：檢查所選實作，追蹤某個工具的結構描述及
   實作。記錄其輸入、輸出、資料來源及故障情況。
4. 如果在自己的環境中執行，請檢查實際使用的協定修訂版本。
   對於 MCP 2026-07-28，請傳送包含 `2026-07-28` 版本的請求，並在
   `_meta` (例如 `server/discover`中檢查，然後 `supportedVersions`),
   列出並呼叫唯讀工具。成功完成 `initialize` 交握只證明
   與舊版互通，並不代表支援目前的協定。
5. 比較另一種協調方案中相同的工具邊界。將框架特定的狀態與協定訊息及業務邏輯區分開來。
   將框架特定的狀態與協定訊息及業務邏輯區分開來。

上游的本機預覽使用 Docker Model Runner 及大型模型；它
並非本模組離線 Python 測試套件的一部分。部署至 Azure 可能會建立
須付費的資源。執行前請檢閱先決條件、費用估算、身分識別設定
及清理指引。

如果原始碼路徑已變更，請使用上文指定版本的 README，而不要假設
最新分支完全相同。如果本機模型或容器無法啟動，
請檢查上游的先決條件及記錄；完成架構圖練習
毋須部署。

## 檢查理解程度

由哪個元件協調代理？是協調器；MCP 負責傳送
用戶端與伺服器之間的工具請求。推薦並非已確認的預訂。
對於預訂工具，必須取得明確批准，並在伺服器上
執行授權，而非只在提示中要求。

## 可沿用的模式

將協調工作保留在應用程式中，提供精簡的工具介面，並
在伺服器邊界驗證資料。對受保護的 HTTP 工具，應按每個請求執行身分識別及授權，
而非依賴先前的連線或
工作階段識別碼。對受保護的遠端伺服器，請優先使用
[目前的 MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；stdio 認證資料則從環境中取得。

這些是針對你所實作方案的設計建議，並非表示
每個上游版本都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 下一步

- 上一個： [文件檢索](./docs-mcp/README.md)
- 可選的下一個案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->