# MCP 實戰：真實案例研究

[![MCP 實戰：真實案例研究](../../../translated_images/zh-HK/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(按一下上方圖片觀看本課影片)_

模型上下文協定 (MCP) 正在改變 AI 應用程式與資料、工具及服務互動的方式。本節介紹真實案例研究，展示 MCP 在各種企業情境中的實際應用。

## 概覽

本節展示 MCP 實作的具體例子，說明各機構如何運用此協定解決複雜的業務挑戰。透過研究這些案例，你將了解 MCP 在真實情境中的靈活性、可擴展性及實際效益。

本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
外部伺服器可能支援不同的修訂版本；連線前請檢查相容性
。本地文件範例支援目標修訂版本。

## 案例導覽路線

完成 [第 8 模組](../08-BestPractices/README.md)後，先從
[文件檢索案例](./docs-mcp/README.md)開始：離線練習需要 Python
，但不需要雲端帳戶。然後選擇你感興趣的案例。其他案例
主要是設計研究；其可選的即時工作流程需要使用
外部服務，並可能產生費用。

| 案例 | 你將練習的內容 | 程度及所需時間 |
|---|---|---|
| [文件檢索](./docs-mcp/README.md) | 執行本地用戶端，並比較離線結果與即時文件。 | 中級，45–90 分鐘 |
| [旅遊代理](./travelagentsample.md) | 追蹤要求如何在應用程式與 MCP 工具之間傳遞。 | 中級，20–40 分鐘 |
| [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md) | 設計經核准且經修訂版本檢查的更新。 | 中級，20–40 分鐘 |
| [API Management](./apimsample.md) | 將 REST 操作公開為工具，並考慮存取控制。 | 中級，20–40 分鐘 |
| [社交平台發佈](./publora-social-publishing.md) | 為會更改外部資料的工具設計防護措施。 | 中級，20–40 分鐘 |
| [GitHub MCP 目錄](#7-github-mcp-registry--accelerating-agentic-integration) | 在信任整合之前先作評估。 | 中級，20–40 分鐘 |

時間估算不包括安裝、下載、帳戶設定及雲端
佈建。此索引僅供導覽，並非額外的計時課程。
開始前，請先完成
[第 3 模組](../03-GettingStarted/README.md) 中的核心伺服器及用戶端練習，並重溫
[安全性](../02-Security/README.md)。MCP <em>主機</em> 是指
使用 MCP 用戶端與伺服器通訊的應用程式； <em>工具</em> 則是伺服器公開的
操作。請參閱 [核心概念](../01-CoreConcepts/README.md) 以溫習相關內容。

## 主要學習目標

透過探索這些案例研究，你將能夠：

- 了解如何應用 MCP 解決特定業務問題
- 認識不同的整合模式及架構方法
- 識別在企業環境中實作 MCP 的最佳做法
- 深入了解真實實作中遇到的挑戰及解決方案
- 找出在自己的專案中應用類似模式的機會

## 精選案例研究

### 1. [Azure AI 旅遊代理 — 參考實作](./travelagentsample.md)

追蹤旅遊要求如何經過應用程式協調器及獨立
託管的 MCP 工具。協調器負責協調代理；MCP 提供
用戶端與伺服器之間的工具界線。

### 2. [根據 YouTube 資料更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)

計劃使用 YouTube 觀看次數更新 Azure DevOps 工作項目，並先取得核准
。執行任何寫入操作前，請檢查來源、次數、時間戳記及項目修訂版本。

### 3. [使用 MCP 即時檢索文件](./docs-mcp/README.md)

使用 Python 用戶端連線至本地精選文件伺服器。你亦可選擇
使用明確的舊版
相容性，將結果與即時 Microsoft Learn 搜尋作比較。

### 4. [使用 MCP 的互動式學習計劃產生器](./docs-mcp/README.md)

在同一個文件案例中，輸入主題及時長，從搜尋結果建立每週
部分。輸出並非由 LLM 產生的答案，也不是經核實的認證課程大綱。
。

### 5. [在 VS Code 編輯器中使用 MCP 伺服器查閱文件](./docs-mcp/README.md)

同一個文件案例亦提供可選的 VS Code 操作示範。設定
遠端伺服器、提出唯讀搜尋要求，並檢查其來源。

### 6. [建立 APIM MCP 伺服器](./apimsample.md)

選擇要公開為工具的 API 操作，並考慮存取控制。
可選的操作示範會使用 Azure API Management (APIM)，而這可能會產生費用。

### 7. [GitHub MCP 登錄目錄 — 加速代理式整合](https://github.com/mcp)

GitHub MCP 目錄可助你尋找伺服器整合。

#### 概覽
伺服器會將應用程式連接至外部工具及資料。目錄可助你
尋找候選項目，但不能證明其安全性或相容性。

#### 問題陳述
伺服器在發佈者、權限、品質及支援的協定版本方面各有不同。
連線至不熟悉的整合之前，必須先進行審查。

#### 解決方案架構
檢查清單、發佈者的來源及設定指示。連線前，請檢查
要求的權限，以及與用戶端的相容性。

#### 潛在效益
清單可讓你更容易找到設定詳情。它們是評估的
起點，而非認可。

#### 策略價值
記錄你已審查的版本及權限，讓其他人可以
重複這項評估。

#### 試試看：評估清單項目

開啟 [GitHub MCP 目錄](https://github.com/mcp)，選擇一個清單項目，
並記錄其發佈者、來源儲存庫、要求的權限，以及
文件記載的協定版本。本練習毋須安裝。如果上述任何
資料缺失，請標記為未知，並在連線前查閱發佈者的
文件。目錄清單只是搜尋工具，並不能
證明伺服器安全，或支援特定的協定修訂版本。

### 8. [透過代理發佈至社交網絡](./publora-social-publishing.md)

本案例研究探討一個 **具備寫入能力的遠端 MCP 伺服器** ——即其工具
可以執行外部操作——並以社交平台發佈作為實例。案例
會考慮草稿、人手核准及排程，而毋須真正發佈貼文。

考慮授權、人手核准、安全重試及隔離測試。
工具註釋只是提示，並非權限管控機制。

## 總結

這些案例展示 MCP 的不同用途：閱讀文件、連接
現有 API，以及協調可能會更改外部資料的工作。請將這些
模式視為起點，而非已符合正式環境部署要求的認證。
請在預定執行各項整合的環境中，核實所選的協定修訂版本、SDK、供應商行為及授權
設定。

## 其他資源

- [Azure AI Travel Agents GitHub 儲存庫](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP 工具](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP 工具](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP 登錄目錄 — 加速代理式整合](https://github.com/mcp)
- [MCP 社群範例](https://github.com/microsoft/mcp)

## 檢查你對內容的理解

選擇一個案例，並說明是哪個應用程式協調工作、哪個
操作屬於 MCP 工具，以及該工具需要甚麼權限。例如，在
文件案例中，Python 用戶端會呼叫唯讀搜尋工具；
伺服器不會協調學習計劃。

## 下一步

- 上一頁： [第 8 模組：最佳做法](../08-BestPractices/README.md)
- 開始： [文件檢索](./docs-mcp/README.md)
- 完成案例後： [第 5 模組：進階主題](../05-AdvancedTopics/README.md)
- 稍後可選的實驗： [第 10 模組：AI 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->