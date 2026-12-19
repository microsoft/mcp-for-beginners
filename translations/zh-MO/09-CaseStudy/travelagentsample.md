# 案例研究：Azure AI Travel Agents

## 概覽

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理參考應用程式。其協調器會解讀旅行
請求，並透過 MCP 用戶端呼叫專用工具。MCP 將這些
工具互動標準化；它本身不會協調代理或儲存對話。

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定、下載
和雲端佈建。請先完成 [文件案例](./docs-mcp/README.md)
。本次探究需要使用瀏覽器和連結的原始碼；執行
應用程式則屬可選。

所謂 <em>協調器</em> 是負責協調各步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連接至提供稱為工具的操作的伺服器。

本說明依據上游版本的
[README（修訂版本 c80ca461）](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，並於 2026 年 12 月 3 日檢視。此處尚未驗證外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不代表協定支援或
已達可供正式環境使用的狀態。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤使用者請求如何經由專用服務再返回使用者介面。
- 比較協調框架，同時保持工具邊界一致。
- 識別部署、身分識別、模型推論和可觀測性所屬的位置。

## 架構

![旅行應用程式使用者介面、協調器，以及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件說明了三種獨立的協調方案：
**LangChain.js**, **LlamaIndex.TS**, 以及 **Microsoft Agent Framework**. 每個
協調器都會協調代理和 MCP 用戶端。MCP 伺服器則分別以
Python、Node.js、Java 和 .NET 實作。

文件中說明的代理職責如下：

| 元件 | 職責 |
|---|---|
| 理解客戶查詢 | 從使用者的請求中擷取旅行偏好。 |
| 目的地推薦 | 根據這些偏好建議目的地。 |
| 行程規劃 | 編排行程和旅行計劃。 |
| Echo Ping | 提供一個用於連線檢查的小型 MCP 伺服器範例。 |

容器支援部署至 Azure Container Apps。上游 README
亦說明了 OpenTelemetry 檢測及 Aspire Dashboard。
協調器、模型供應商和 MCP 伺服器各自負責不同範疇：更改
模型端點不一定要更改工具的輸入結構描述。

不要假設每個部署都包含 Azure AI Search，或假設 MCP
伺服器會管理對話，亦不要僅因應用程式在 Azure 上執行，
就假設已啟用身分識別控制。請檢查所選的上游版本
和部署設定，確認這些屬性。

## 追蹤旅行請求

以以下請求為例：「規劃一趟為期三天的巴黎之旅，行程包括博物館和公共
交通。」

1. 使用者介面會將請求傳送至所選的應用程式協調器。
2. 查詢理解元件會擷取目的地、行程日數和
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫相應的目的地和
   行程工具。每個伺服器都會獨立驗證其工具引數。
4. 協調器會將工具結果與模型輸出整合，並將計劃傳回
   使用者介面。
5. 可觀測性會記錄各個呼叫，讓人能夠區分故障
   和不完整或不受支援的推薦。

這是根據文件所述元件繪製的概念性追蹤，並非實際擷取的
執行記錄。旅行推薦並非已確認的預訂。任何可進行預訂
或付款的擴充功能，都需要明確核准及伺服器端授權；
工具註解只是提示，並非權限控制機制。

## 實作探究

請參閱所選修訂版本的上游
[設定和架構指示](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
，不要直接複製舊的部署指令碼。

1. 在連結的 README 中找出架構圖，並選擇一個
   協調器。在圖中識別使用者介面、協調器和工具伺服器。
2. 記錄巴黎請求從使用者傳送至行程服務，
   再返回的路徑。並與 [上述概念性追蹤](#follow-a-travel-request).
3. 作比較。可選：檢查所選實作，追蹤某項工具的結構描述和
   實作。記錄其輸入、輸出、資料來源和故障。
4. 若在自己的環境中執行，請檢查實際的協定修訂版本。
   對於 MCP 2026-07-28，請傳送請求，並在 `2026-07-28` 其中指定版本
   `_meta` (（例如） `server/discover`，然後檢查 `supportedVersions`),
   接着列出並呼叫唯讀工具。成功的 `initialize` 交握只能證明
   與舊版互通，不能證明支援現行協定。
5. 在另一個協調方案中比較相同的工具邊界。將
   框架專屬狀態與協定訊息及業務邏輯分開。

上游本機預覽使用 Docker Model Runner 和大型模型；它
不屬於本模組的離線 Python 測試套件。部署至 Azure 可能會建立
需付費的資源。執行前請檢視先決條件、成本估算、身分識別設定
和清理指示。

如果原始碼路徑已變更，請使用上述固定版本的 README，而不要假設
最新分支完全相同。如果本機模型或容器無法啟動，
請檢查上游先決條件和記錄；架構圖練習
不需要部署。

## 檢查你的理解

哪個元件負責協調代理？是協調器；MCP 則承載
用戶端與伺服器之間的工具請求。推薦並非已確認的預訂。
對於預訂工具，必須要求明確核准，並在伺服器端執行
授權，而不只是依賴提示。

## 可沿用的模式

將協調工作保留在應用程式中，提供範圍明確的工具介面，並
在伺服器邊界驗證資料。對受保護的 HTTP 工具，應使用每個請求各自的身分識別和授權，
而不要依賴先前的連線或
工作階段識別碼。對受保護的遠端伺服器，應優先使用
[現行 MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；從環境中讀取 stdio 憑證。

這些是針對你自己的實作所提出的設計建議，並非聲稱
每個上游版本都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 接下來

- 上一項： [文件擷取](./docs-mcp/README.md)
- 可選的下一個案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->