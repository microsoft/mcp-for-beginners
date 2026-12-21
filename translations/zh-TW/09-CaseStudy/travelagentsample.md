# 案例研究：Azure AI Travel Agents

## 概觀

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理程式參考應用程式。其協調器會解讀旅遊
需求，並透過 MCP 用戶端呼叫專用工具。MCP 可標準化這些
工具互動；但 MCP 本身不會協調代理程式或儲存對話。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含設定、下載
和雲端佈建。請先完成 [文件案例](./docs-mcp/README.md)
。本次探索需要使用瀏覽器和連結的原始碼；是否執行
應用程式則由你自行決定。

「 <em>協調器</em> 」是負責協調步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連接至伺服器，而伺服器會公開稱為工具的作業。

本說明依據上游
[README，修訂版本為 c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，於 2026 年 12 月 3 日審閱。此處尚未驗證外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不能證明其具備
通訊協定支援或已達到正式環境就緒狀態。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤使用者需求如何經過專用服務再回到 UI。
- 比較協調架構，同時維持一致的工具界線。
- 找出部署、身分識別、模型推論和可觀測性應屬於何處。

## 架構

![旅遊應用程式 UI、協調器及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件說明了三種可獨立使用的協調選項：
**LangChain.js**, **LlamaIndex.TS**, 以及 **Microsoft Agent Framework**. 每個
協調器都會協調代理程式和 MCP 用戶端。MCP 伺服器則以
Python、Node.js、Java 和 .NET 獨立實作。

文件說明的代理程式職責如下：

| 元件 | 職責 |
|---|---|
| 了解客戶查詢 | 從使用者的需求中擷取旅遊偏好。 |
| 目的地推薦 | 根據這些偏好推薦目的地。 |
| 行程規劃 | 擬定行程和旅遊計畫。 |
| Echo Ping | 提供簡單的 MCP 伺服器範例，以檢查連線狀態。 |

容器可支援部署至 Azure Container Apps。上游 README
也說明了 OpenTelemetry 檢測和 Aspire Dashboard。
協調器、模型提供者和 MCP 伺服器各自獨立：變更
模型端點不一定需要變更工具的輸入結構描述。

不要假設每個部署都包含 Azure AI Search、MCP
伺服器會管理對話，或只因應用程式在 Azure 上執行就已啟用
身分控制。請檢查所選的上游版本
和部署組態，確認這些特性。

## 追蹤旅遊需求

請考慮以下需求：「安排巴黎三天行程，包含博物館和大眾
運輸。」

1. UI 會將需求傳送至所選的應用程式協調器。
2. 查詢理解元件會擷取目的地、行程天數和
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫適當的目的地和
   行程工具。每部伺服器都會獨立驗證其工具引數。
4. 協調器會結合工具結果與模型輸出，並將計畫傳回
   UI。
5. 可觀測性會記錄個別呼叫，以便區分故障
   與不完整或不受支援的推薦。

這是根據文件所述元件繪製的概念性追蹤，並非實際擷取的
執行紀錄。旅遊推薦不代表已確認預訂。任何可進行預訂
或付款的擴充功能都需要明確核准和伺服器端授權；
工具註解只是提示，不會強制執行權限。

## 實作探索

請參閱所選修訂版本的上游
[設定和架構指示](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
，不要直接複製舊的部署指令碼。

1. 在連結的 README 中，找到架構圖並選擇一個
   協調器。在圖中找出 UI、協調器和工具伺服器。
2. 記錄巴黎需求從使用者傳至行程服務
   再返回的路徑，並與 [上方的概念性追蹤](#follow-a-travel-request).
3. 比較。選擇性操作：檢查所選實作，追蹤某個工具的結構描述和
   實作。記錄其輸入、輸出、資料來源和失敗情況。
4. 若要在自己的環境中執行，請檢查實際的通訊協定修訂版本。
   對於 MCP 2026-07-28，請傳送包含 `2026-07-28` 版本的請求
   `_meta` (，例如 `server/discover`，然後檢查 `supportedVersions`),
   接著列出並呼叫唯讀工具。正常運作的 `initialize` 交握只能證明
   與舊版的互通性，無法證明支援目前的通訊協定。
5. 比較另一種協調版本中相同的工具界線。區分
   架構專屬狀態與通訊協定訊息及商業邏輯。

上游的本機預覽使用 Docker Model Runner 和大型模型；它
不屬於本模組的離線 Python 測試套件。部署至 Azure 可能會建立
會產生費用的資源。執行前請檢查先決條件、費用估算、身分設定
和清除指示。

如果原始碼路徑已變更，請使用上方固定版本的 README，而不要假設
最新分支完全相同。如果本機模型或容器無法啟動，
請檢查上游先決條件和記錄；完成圖表練習
不需要部署。

## 檢查理解程度

哪個元件負責協調代理程式？由協調器負責；MCP 負責承載
用戶端與伺服器之間的工具請求。推薦不代表已確認預訂。
對於預訂工具，必須要求明確核准，並在伺服器端執行授權，
而不能只依賴提示。

## 可移轉的模式

將協調工作留在應用程式中，公開範圍明確的工具介面，並
在伺服器界線驗證資料。對受保護的 HTTP 工具，使用每個要求各自的身分識別和授權，
而不是依賴先前的連線或
工作階段識別碼。對受保護的遠端伺服器，請優先使用
[目前的 MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；從環境中取得 stdio 認證資料。

這些是供你實作時參考的設計建議，並非表示
每個上游版本都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 下一步

- 上一個： [文件擷取](./docs-mcp/README.md)
- 選擇性下一個案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->