# MCP 實戰：真實案例研究

[![MCP 實戰：真實案例研究](../../../translated_images/zh-TW/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(點擊上方圖片觀看本課程影片)_

模型脈絡協定 (MCP) 正在改變 AI 應用程式與資料、工具及服務互動的方式。本節介紹真實案例研究，展示 MCP 在各種企業情境中的實際應用。

## 概覽

本節展示 MCP 實作的具體範例，說明各組織如何運用此協定解決複雜的業務挑戰。透過檢視這些案例研究，您將了解 MCP 在真實情境中的多樣性、可擴充性與實際效益。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
外部伺服器可能支援不同的修訂版本；連線前請確認相容性。
本機文件範例支援目標修訂版本。

## 案例探索路線

完成 [模組 8](../08-BestPractices/README.md)後，請先從
[文件檢索案例](./docs-mcp/README.md)開始：其離線練習需要 Python
但不需要雲端帳戶。接著選擇您感興趣的案例。其他案例主要是設計探討；其選擇性即時工作流程需要
外部服務，且可能產生費用。
外部服務，且可能產生費用。

| 案例 | 您將練習的內容 | 程度與時間 |
|---|---|---|
| [文件檢索](./docs-mcp/README.md) | 執行本機用戶端，並比較離線結果與即時文件。 | 中級，45–90 分鐘 |
| [旅遊代理程式](./travelagentsample.md) | 追蹤請求如何在應用程式與 MCP 工具之間傳遞。 | 中級，20–40 分鐘 |
| [Azure DevOps 與 YouTube](./UpdateADOItemsFromYT.md) | 設計經核准且已檢查修訂版本的更新。 | 中級，20–40 分鐘 |
| [API Management](./apimsample.md) | 將 REST 作業公開為工具，並考量存取控制。 | 中級，20–40 分鐘 |
| [社群媒體發布](./publora-social-publishing.md) | 為會變更外部資料的工具設計防護措施。 | 中級，20–40 分鐘 |
| [GitHub MCP 目錄](#7-github-mcp-registry--accelerating-agentic-integration) | 在信任整合之前先進行評估。 | 中級，20–40 分鐘 |

估算時間不包括安裝、下載、帳戶設定與雲端
資源佈建。此索引僅供導覽，不代表額外的計時課程。
開始前，請先完成
[模組 3](../03-GettingStarted/README.md) 中的核心伺服器與用戶端練習，並複習
[安全性](../02-Security/README.md)。MCP <em>主機</em> 是與伺服器通訊的
應用程式，它會使用 MCP 用戶端；而 <em>工具</em> 則是伺服器公開的
作業。請參閱 [核心概念](../01-CoreConcepts/README.md) 以複習相關內容。

## 重要學習目標

透過探索這些案例研究，您將能夠：

- 了解如何運用 MCP 解決特定業務問題
- 了解不同的整合模式與架構方法
- 辨識在企業環境中實作 MCP 的最佳實務
- 深入了解真實實作中遇到的挑戰與解決方案
- 找出可在自己專案中套用類似模式的機會

## 精選案例研究

### 1. [Azure AI 旅遊代理程式－參考實作](./travelagentsample.md)

追蹤旅遊請求如何經由應用程式協調器，呼叫獨立
託管的 MCP 工具。協調器負責協調代理程式；MCP 則提供
用戶端與伺服器之間的工具界線。

### 2. [使用 YouTube 資料更新 Azure DevOps 工作項目](./UpdateADOItemsFromYT.md)

規劃使用 YouTube 觀看次數更新 Azure DevOps 工作項目，並取得核准
。寫入前，請檢查來源、計數、時間戳記與項目修訂版本。

### 3. [使用 MCP 即時檢索文件](./docs-mcp/README.md)

使用 Python 用戶端連線至本機精選文件伺服器。您也可以選擇
使用明確的舊版相容性設定，將結果與即時 Microsoft Learn 搜尋
進行比較。

### 4. [使用 MCP 的互動式讀書計畫產生器](./docs-mcp/README.md)

在相同的文件案例中，輸入主題與時長，根據搜尋結果建立每週
單元。產出的內容並非由 LLM 產生的答案，也不是
經驗證的認證考試大綱。

### 5. [在 VS Code 中使用 MCP 伺服器取得編輯器內文件](./docs-mcp/README.md)

相同的文件案例也提供選擇性的 VS Code 操作示範。設定
遠端伺服器、提出唯讀搜尋請求，並檢查其來源。

### 6. [建立 APIM MCP 伺服器](./apimsample.md)

選擇要公開為工具的 API 作業，並考量存取控制。
選擇性的操作示範會使用 Azure API Management (APIM)，且可能產生費用。

### 7. [GitHub MCP 登錄檔 — 加速代理式整合](https://github.com/mcp)

GitHub MCP 目錄可協助您尋找伺服器整合。

#### 概覽
伺服器會將應用程式連接至外部工具與資料。目錄可協助
您尋找候選項目，但無法確認其安全性或相容性。

#### 問題說明
伺服器在發布者、權限、品質及支援的協定版本方面各不相同。
連線至不熟悉的整合之前，必須先進行審查。

#### 解決方案架構
檢視清單、發布者的來源與設定指示。連線前，請確認
其要求的權限，以及與您用戶端的相容性。

#### 潛在效益
清單可讓設定詳細資料更容易查找，但它們只是評估的
起點，並非背書。

#### 策略價值
記錄您檢查過的版本與權限，讓其他人也能
重複此評估。

#### 試試看：評估清單項目

開啟 [GitHub MCP 目錄](https://github.com/mcp)，選擇一個清單項目，
並記錄其發布者、來源存放庫、要求的權限，以及
文件中記載的協定版本。本練習請勿安裝。如果其中任何
資訊缺漏，請標記為未知，並在連線前檢查發布者的
文件。目錄清單是協助探索的工具，並不能
證明伺服器安全或支援特定協定修訂版本。

### 8. [透過代理程式發布至社群網路](./publora-social-publishing.md)

本案例研究探討 **具備寫入能力的遠端 MCP 伺服器** ——其工具可執行外部動作——並以社群媒體發布作為實例。案例
將探討草稿、人工核准與排程，不需要真的發布貼文。
考量授權、人工核准、安全重試與隔離測試。

工具註釋僅供參考，並非權限控管機制。
工具註釋僅供參考，並非權限控管機制。

## 結論

這些案例展示了 MCP 的不同用途：閱讀文件、連接
既有 API，以及協調可能變更外部資料的工作。請將這些
模式視為起點，而非已具備正式環境部署條件的認證。
請在預計執行各項整合的環境中，確認所選協定修訂版本、SDK、提供者行為及授權方式。
請在預計執行各項整合的環境中，確認所選協定修訂版本、SDK、提供者行為及授權方式。

## 其他資源

- [Azure AI 旅遊代理程式 GitHub 存放庫](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP 工具](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP 工具](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP 登錄檔 — 加速代理式整合](https://github.com/mcp)
- [MCP 社群範例](https://github.com/microsoft/mcp)

## 檢查您的理解

選擇一個案例，說明哪個應用程式負責協調工作、哪個
作業是 MCP 工具，以及該工具需要哪些權限。例如，在
文件案例中，Python 用戶端會呼叫唯讀搜尋工具；伺服器
不會協調讀書計畫。

## 接下來

- 上一頁： [模組 8：最佳實務](../08-BestPractices/README.md)
- 開始： [文件檢索](./docs-mcp/README.md)
- 案例之後： [模組 5：進階主題](../05-AdvancedTopics/README.md)
- 之後可選的實作： [模組 10：AI 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->