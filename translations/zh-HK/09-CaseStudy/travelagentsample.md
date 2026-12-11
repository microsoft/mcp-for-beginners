# 案例研究：Azure AI Travel Agents

## 概覽

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一個多代理參考應用程式。其協調器會解讀旅遊
要求，並透過 MCP 用戶端呼叫專門工具。MCP 將這些工具
互動標準化；它本身不會協調代理或儲存對話。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定、下載，
以及雲端資源佈建。請先完成 [文件案例](./docs-mcp/README.md)
。本次調查需要使用瀏覽器及連結中的原始碼；執行
應用程式則屬可選。

「 <em>協調器</em> 」是負責協調各步驟的應用程式程式碼。MCP 用戶端
會將該應用程式連接至伺服器，而伺服器會提供稱為工具的操作。

此說明依據上游的
[README（修訂版本 c80ca461）](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，於 2026 年 12 月 3 日檢視。此處尚未驗證外部應用程式與
MCP 2026-07-28 的相容性。架構說明並不代表已證明
支援該協定或已準備好投入生產環境。

## 學習目標

- 區分應用程式協調與 MCP 工具存取。
- 追蹤用戶要求如何經過專門服務再返回 UI。
- 比較不同協調框架，同時維持一致的工具邊界。
- 識別部署、身分識別、模型推論及可觀測性所屬的位置。

## 架構

![旅遊應用程式 UI、協調器，以及獨立託管的 MCP 工具伺服器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游應用程式文件列出三種獨立的協調選項：
**LangChain.js**, **LlamaIndex.TS**, 及 **Microsoft Agent Framework**. 各個
協調器會協調代理和 MCP 用戶端。MCP 伺服器則以
Python、Node.js、Java 和 .NET 獨立實作。

文件所述的代理職責如下：

| 組件 | 職責 |
|---|---|
| 了解客戶查詢 | 從用戶要求中提取旅遊偏好。 |
| 目的地推薦 | 根據這些偏好建議目的地。 |
| 行程規劃 | 編排行程及旅遊計劃。 |
| Echo Ping | 提供一個小型 MCP 伺服器範例，用於連線檢查。 |

容器可支援部署至 Azure Container Apps。上游 README
亦介紹 OpenTelemetry 埋點及 Aspire Dashboard。
協調器、模型提供者和 MCP 伺服器各自獨立：更改
模型端點不一定要更改工具的輸入結構描述。

不要假設每個部署都包括 Azure AI Search、MCP
伺服器會管理對話，或僅因應用程式在 Azure 執行，
就假設已啟用身分識別控制。請檢視所選的上游版本
及部署設定，確認這些屬性。

## 追蹤旅遊要求

設想以下要求：「規劃到巴黎遊覽三天，參觀博物館並乘搭公共
交通工具。」

1. UI 會將要求傳送至所選的應用程式協調器。
2. 查詢理解組件會提取目的地、行程日數及
   偏好。主機會保留所需的任何對話狀態。
3. 協調器會使用 MCP 用戶端呼叫相應的目的地及
   行程工具。每個伺服器都會獨立驗證其工具引數。
4. 協調器會將工具結果與模型輸出整合，然後把計劃傳回
   UI。
5. 可觀測性會記錄各項呼叫，讓人能夠區分故障
   與不完整或不受支援的建議。

這是根據文件所述組件繪製的概念性追蹤，並非實際執行記錄。
旅遊建議並不代表已確認預訂。任何可進行預訂
或付款的擴充功能，都需要明確批准及伺服器端授權；
工具註釋只是提示，並不能強制執行權限。

## 動手調查

請按照所選修訂版本的上游
[設定及架構指示](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
操作，不要直接複製舊的部署指令碼。

1. 在連結的 README 中找出架構圖，並選擇一個
   協調器。在圖中識別 UI、協調器及工具伺服器。
2. 記錄巴黎要求由用戶傳送至行程服務，
   再返回的路徑。將其與 [上面的概念性追蹤](#follow-a-travel-request).
3. 作比較。可選：檢視所選實作，以追蹤某個工具的結構描述及
   實作。記錄其輸入、輸出、資料來源及失敗情況。
4. 如要在自己的環境中執行，請檢查實際使用的協定版本。
   如使用 MCP 2026-07-28，請傳送包含該版本 `2026-07-28` 的請求，並在
   `_meta` (例如 `server/discover`中指定，然後檢查 `supportedVersions`),
   再列出及呼叫唯讀工具。成功的 `initialize` 握手只能證明
   與舊版互通，不能證明支援目前的協定。
5. 比較另一個協調版本中的相同工具邊界。區分
   框架專屬狀態、協定訊息及業務邏輯。

上游的本機預覽使用 Docker Model Runner 和大型模型；它
不屬於本模組的離線 Python 測試套件。部署至 Azure 可能會建立
需要付費的資源。執行前請先檢視先決條件、成本估算、
身分識別設定及清理指示。

如果原始碼路徑已變更，請使用上方固定版本的 README，不要假設
最新分支與該版本相同。如果本機模型或容器無法啟動，
請檢查上游先決條件及記錄；完成架構圖練習
並不需要部署。

## 檢查理解程度

哪個組件會協調代理？是協調器；MCP 負責承載
用戶端與伺服器之間的工具要求。建議不等於已確認預訂。
對於預訂工具，必須要求明確批准，並在
伺服器端強制執行授權，而非只在提示中提及。

## 可沿用的模式

將協調工作保留在應用程式中，提供範圍明確的工具介面，並
在伺服器邊界驗證資料。對受保護的 HTTP 工具，應使用每項請求的身分識別及授權，
而不要依賴先前的連線或
工作階段識別碼。受保護的遠端伺服器應優先採用
[目前的 MCP 授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；stdio 憑證則應從環境中讀取。

這些是針對你所實作方案的設計建議，並非聲稱
每個上游版本都已實作這些做法。

## 參考資料

- [Azure AI Travel Agents 原始碼](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本機現代 MCP 文件用戶端](./docs-mcp/solution/python/README.md)

## 下一步

- 上一個： [文件檢索](./docs-mcp/README.md)
- 可選的下一個案例： [從 YouTube 更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)
- 返回： [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->