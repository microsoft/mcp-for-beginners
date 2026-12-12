# 案例研究：Azure AI Travel Agents

## 概觀

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理程式參考應用程式。其協調器會解讀旅遊
需求，並透過 MCP 用戶端呼叫專用工具。MCP 將這些工具
互動標準化；但 MCP 本身不會協調代理程式或儲存對話。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含設定、下載
及雲端佈建時間。請先完成 [文件案例](./docs-mcp/README.md)
。本次探查需要瀏覽器和連結的原始碼；執行
應用程式則非必要。

「 <em>協調器</em> 」是負責協調步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連線至公開稱為工具之操作的伺服器。

此說明依據上游
[README（修訂版 c80ca461）](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，並於 2026 年 12 月 3 日檢閱。此處尚未確認外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不能證明支援
該通訊協定或已達可供正式環境使用的程度。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤使用者需求如何經過專用服務並返回使用者介面。
- 比較協調框架，同時維持一致的工具界線。
- 辨識部署、身分識別、模型推論和可觀測性各自所屬的位置。

## 架構

![旅遊應用程式 UI、協調器，以及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件說明了三種獨立的協調選項：
**LangChain.js**, **LlamaIndex.TS**, 以及 **Microsoft Agent Framework**. 每個
協調器都會協調代理程式和 MCP 用戶端。MCP 伺服器則以
Python、Node.js、Java 和 .NET 獨立實作。

文件中說明的代理程式職責如下：

| 元件 | 職責 |
|---|---|
| 客戶查詢理解 | 從使用者的需求中擷取旅遊偏好。 |
| 目的地推薦 | 根據這些偏好推薦目的地。 |
| 行程規劃 | 安排行程和旅遊計畫。 |
| Echo Ping | 提供用於連線檢查的小型 MCP 伺服器範例。 |

容器支援部署至 Azure Container Apps。上游 README
也說明了 OpenTelemetry 檢測以及 Aspire Dashboard。
協調器、模型提供者和 MCP 伺服器各自屬於不同的關注事項：變更
模型端點不一定需要變更工具的輸入結構描述。

請勿假設每個部署都包含 Azure AI Search、MCP
伺服器會管理對話，或應用程式只要在 Azure 執行就已啟用
身分識別控制。請檢視所選的上游版本
和部署組態，確認這些屬性。

## 追蹤旅遊需求

請考慮以下需求：「規劃巴黎三天行程，包含博物館和大眾
運輸。」

1. UI 會將需求傳送至所選的應用程式協調器。
2. 查詢理解元件會擷取目的地、天數和
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫適當的目的地和
   行程工具。每個伺服器都會獨立驗證其工具引數。
4. 協調器會結合工具結果與模型輸出，並將計畫傳回
   UI。
5. 可觀測性會記錄個別呼叫，讓故障能與不完整或不受支援的推薦
   區分開來。

這是根據文件中所述元件繪製的概念性追蹤，並非實際擷取的
執行過程。旅遊推薦不代表已確認訂位。任何可進行訂位
或付款的擴充功能，都需要明確核准和伺服器端授權；
工具註解只是提示，並非權限強制機制。

## 實作探查

請參考所選修訂版的上游
[設定與架構指示](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
而非複製舊的部署指令碼。

1. 在連結的 README 中找出架構圖，並選擇一個
   協調器。在圖中辨識 UI、協調器和工具伺服器。
2. 記錄巴黎需求從使用者傳至行程服務
   再返回的路徑。將其與 [上方的概念性追蹤](#follow-a-travel-request).
3. 選擇性：檢視所選實作，追蹤工具的結構描述和
   實作。記錄其輸入、輸出、資料來源和失敗情況。
4. 若要在自己的環境中執行，請檢查實際使用的通訊協定修訂版。
   對於 MCP 2026-07-28，請傳送包含 `2026-07-28` 版本的請求
   `_meta` (例如 `server/discover`，然後檢查 `supportedVersions`),
   接著列出並呼叫唯讀工具。成功的 `initialize` 交握只能證明
   與舊版互通，不能證明支援目前的通訊協定。
5. 比較另一種協調變體中的相同工具界線。區分
   框架專屬狀態、通訊協定訊息和商業邏輯。

上游本機預覽使用 Docker Model Runner 和大型模型；它
不屬於本模組的離線 Python 測試套件。Azure 部署可能會建立
需付費的資源。執行前請檢閱先決條件、成本估算、
身分識別設定和清除指示。

如果來源路徑已變更，請使用上方釘選的 README，而不要假設
最新分支完全相同。如果本機模型或容器無法啟動，
請檢查上游先決條件和記錄；架構圖練習
不需要部署。

## 檢查理解情形

哪個元件負責協調代理程式？是協調器；MCP 負責傳遞
用戶端與伺服器之間的工具請求。推薦內容不代表已確認訂位。
對於訂位工具，必須要求明確核准，並在伺服器端強制執行授權，
而非只在提示中要求。

## 可套用的模式

將協調工作保留在應用程式中、公開精簡的工具介面，並
在伺服器邊界驗證資料。受保護的 HTTP 工具應使用每個請求的身分識別與授權，
而非依賴先前的連線或工作階段識別碼。受保護的遠端伺服器應優先使用
目前的
[MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；stdio 認證資訊則應從環境中取得。

這些是提供給您實作的設計建議，並非表示
每個上游版本都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 接下來

- 上一個： [文件擷取](./docs-mcp/README.md)
- 選擇性後續案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->