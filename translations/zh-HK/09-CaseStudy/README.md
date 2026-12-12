# MCP 實戰：真實案例研究

[![MCP 實戰：真實案例研究](../../../translated_images/zh-HK/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(點擊上方圖片觀看本課程影片)_

模型上下文協定 (MCP) 正在改變 AI 應用程式與資料、工具及服務互動的方式。本節會介紹真實案例研究，展示 MCP 在各種企業情境中的實際應用。

## 概覽

本節展示 MCP 實作的具體例子，說明不同機構如何運用此協定解決複雜的業務挑戰。透過研究這些案例，你將了解 MCP 在真實情境中的靈活性、可擴展性及實際效益。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
外部伺服器可能支援不同的修訂版本；連線前請檢查其相容性
。本地文件範例支援目標修訂版本。

## 如何選擇案例

完成 [第 8 模組](../08-BestPractices/README.md)後，先從
[文件檢索案例](./docs-mcp/README.md)開始：其離線練習需要 Python
，但毋須雲端帳戶。之後選擇你感興趣的案例。其他案例
主要是設計探討；其可選的即時工作流程需要使用外部服務，
並可能產生費用。

| 案例 | 你將練習的內容 | 程度及時間 |
|---|---|---|
| [文件檢索](./docs-mcp/README.md) | 執行本地用戶端，並比較離線結果與即時文件搜尋結果。 | 中級，45–90 分鐘 |
| [旅遊代理程式](./travelagentsample.md) | 追蹤請求在應用程式與 MCP 工具之間的流轉。 | 中級，20–40 分鐘 |
| [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md) | 設計經批准並經修訂版本檢查的更新。 | 中級，20–40 分鐘 |
| [API Management](./apimsample.md) | 將 REST 操作公開為工具，並考慮存取控制。 | 中級，20–40 分鐘 |
| [社交平台發布](./publora-social-publishing.md) | 為會更改外部資料的工具設計安全措施。 | 中級，20–40 分鐘 |
| [GitHub MCP 目錄](#7-github-mcp-registry--accelerating-agentic-integration) | 在信任某項整合前先作評估。 | 中級，20–40 分鐘 |

時間估算不包括安裝、下載、帳戶設定及雲端
資源佈建。索引僅供導覽，並非額外的計時課程。
開始前，請完成
[第 3 模組](../03-GettingStarted/README.md) 中的核心伺服器及用戶端練習，並重溫
[安全性](../02-Security/README.md)。MCP <em>主機</em> 是指
使用 MCP 用戶端與伺服器通訊的應用程式； <em>工具</em> 則是伺服器公開的
操作。重溫 [核心概念](../01-CoreConcepts/README.md) 以加深了解。

## 主要學習目標

透過探索這些案例研究，你將能夠：

- 了解如何運用 MCP 解決特定業務問題
- 認識不同的整合模式及架構方法
- 掌握在企業環境中實作 MCP 的最佳做法
- 深入了解真實實作中遇到的挑戰及解決方案
- 找出可在自己的項目中應用類似模式的機會

## 精選案例研究

### 1. [Azure AI 旅遊代理程式——參考實作](./travelagentsample.md)

追蹤旅遊請求如何經過應用程式協調器及獨立
託管的 MCP 工具。協調器負責協調代理程式；MCP 則提供
用戶端與伺服器之間的工具界線。

### 2. [根據 YouTube 資料更新 Azure DevOps 項目](./UpdateADOItemsFromYT.md)

規劃根據 YouTube 觀看次數更新 Azure DevOps 工作項目，
並在執行任何寫入操作前檢查來源、次數、時間戳記及項目修訂版本。

### 3. [使用 MCP 即時檢索文件](./docs-mcp/README.md)

使用 Python 用戶端連接本地、經篩選的文件伺服器。你也可以
使用明確的舊版相容模式，將結果與即時 Microsoft Learn 搜尋
結果作比較。

### 4. [使用 MCP 的互動式學習計劃產生器](./docs-mcp/README.md)

在同一個文件案例中，輸入主題及所需時間，根據搜尋結果建立每週
章節。輸出並非由 LLM 產生的答案，也不是經核實的認證課程大綱。
」

### 5. [在 VS Code 編輯器中使用 MCP 伺服器查閱文件](./docs-mcp/README.md)

同一個文件案例亦提供可選的 VS Code 操作示範。設定
遠端伺服器，提出唯讀搜尋要求，並檢查其來源。

### 6. [建立 APIM MCP 伺服器](./apimsample.md)

選擇要公開為工具的 API 操作，並考慮存取控制。
可選的操作示範會使用 Azure API Management (APIM)，而這可能會產生費用。

### 7. [GitHub MCP Registry——加速代理式整合](https://github.com/mcp)

GitHub MCP 目錄可協助你尋找伺服器整合。

#### 概覽
伺服器會將應用程式連接至外部工具及資料。目錄可協助
你尋找合適的選項，但不能證明其安全或相容。

#### 問題陳述
不同伺服器的發佈者、權限、質素及支援的協定版本各有不同。
連線至不熟悉的整合前，必須先作檢查。

#### 解決方案架構
檢查項目資料、發佈者的來源及設定指示。連線前，請確認
所要求的權限，以及與你的用戶端是否相容。

#### 潛在效益
項目資料可讓你更容易找到設定詳情。它們是評估的
起點，並非認可。

#### 策略價值
記錄你檢查過的版本及權限，以便其他人
重複進行評估。

#### 試試看：評估一個項目

開啟 [GitHub MCP 目錄](https://github.com/mcp)，選擇一個項目，
並記錄其發佈者、來源儲存庫、所要求的權限，以及
文件列明的協定版本。本練習毋須安裝項目。如有任何
資料缺漏，請標記為未知，並在連線前檢查發佈者的
文件。目錄項目只協助你尋找整合，並不能
證明伺服器安全，或支援特定協定修訂版本。

### 8. [透過代理程式向社交網絡發布內容](./publora-social-publishing.md)

此案例研究會以社交平台發布作為實例，探討具備 **寫入能力的遠端 MCP 伺服器** ——即其工具
可以執行外部操作——並介紹草稿、人手批准及排程，毋須真正發布帖文。
」

考慮授權、人手批准、安全重試及隔離測試。
工具註釋只是提示，並不會強制執行權限。

## 總結

這些案例展示 MCP 的不同用途：閱讀文件、連接
現有 API，以及協調可能會更改外部資料的工作。請將這些
模式視為起點，而非已符合正式環境要求的認證。
請在打算執行各項整合的環境中，核實所選的協定修訂版本、SDK、服務供應商行為及授權方式。
」

## 其他資源

- [Azure AI Travel Agents GitHub 儲存庫](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP 工具](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP 工具](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry——加速代理式整合](https://github.com/mcp)
- [MCP 社群範例](https://github.com/microsoft/mcp)

## 檢查你的理解

選擇一個案例，並說明哪個應用程式負責協調工作、哪項
操作屬於 MCP 工具，以及該工具需要甚麼權限。例如，在
文件案例中，Python 用戶端會呼叫唯讀搜尋工具；伺服器
不會負責協調學習計劃。

## 下一步

- 上一頁： [第 8 模組：最佳做法](../08-BestPractices/README.md)
- 開始： [文件檢索](./docs-mcp/README.md)
- 完成案例後： [第 5 模組：進階主題](../05-AdvancedTopics/README.md)
- 之後可選的實驗： [第 10 模組：AI 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->