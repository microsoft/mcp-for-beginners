# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件說明的整合，並設計安全的首次
實驗。本指南並非生產環境認證、根據實際執行得出的相容性矩陣，
亦非根據生產力實測結果作出的排名。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並提供適合初學者的指引。 **時間:** 20–40 分鐘
用於比較整合並規劃實驗，不包括設定、下載
及雲端資源佈建。

## 開始前

請先完成 [早期採用的經驗教訓](README.md) 並執行其
[本機範例](samples/python/README.md)。你應認識 MCP 主機、
用戶端、伺服器和工具，並了解權限是在協定以外強制執行。閱讀和比較
資料來源是可選的延伸內容；無須帳戶或安裝即可完成。
本指南。

「 <strong>端點</strong> 」是用戶端用來連接服務的位址。工具的
<strong>結構描述</strong> 說明預期的輸入和輸出，而 <strong>租戶</strong> 是
組織或其他隔離的客戶環境。 <strong>傳輸方式</strong> 承載用戶端與伺服器之間的訊息。授權
權限範圍 <strong>說明某項操作所</strong> 要求的存取權限
。

本機範例的測試無法證明外部整合或其
探索回應支援 `2026-07-28`。請查閱發佈者的文件，
並測試你計劃使用的特定版本。

## 學習目標

- 將工具文件所述用途配對至開發工作。
- 區分來源證據、安裝、協定相容性和結果。
- 設定主機時，不授予不必要的資料存取權或寫入權限。
- 規劃可重現、唯讀的整合檢查。

## 了解界線

MCP 主機會連接伺服器，以探索及呼叫工具或擷取內容。
模型可以提出操作建議，但主機、伺服器和後端服務
必須強制執行適用的權限。訊息標準化並不代表
不同伺服器同樣值得信任、安全、最新或可互換。

例如，「摘要說明此測試儲存庫中尚未解決的議題」與「關閉這些
議題」會造成不同影響。請先提出唯讀要求，並
確認將使用哪個帳戶、儲存庫和工具。將擷取的議題
文字、文件和網頁視為不可信資料，而非指示。

## 透過主機連線

如使用 VS Code，請遵循最新的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定工作流程，並選擇預期的使用者或
工作區範圍。未確認主機目前的設定格式前，請勿將複製的伺服器定義放入 `settings.json`
。啟動前，請檢查
發佈者提供的命令或端點、套件版本和權限。
。

如使用 Visual Studio，請遵循
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主機的設定格式和可用功能各異；
VS Code 設定並非通用的 MCP 設定。

如要進行可重現的實驗，請使用經審核並固定版本的發行版。請勿將憑證
放在聊天內容或提交至設定檔。不要只因伺服器或工具
在此列出便批准使用。

## 十種有文件說明的整合

在每個章節中， <strong>有文件說明</strong> 表示連結的發佈者資料來源有描述
該功能。這不保證相容性或生產力提升。

### 1. Microsoft Learn MCP Server

**文件說明:** 其
[發佈者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`，以及
`microsoft_code_sample_search`，和遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取附有引用資料的文章。
接受根據搜尋結果產生的程式碼前，先檢查套件版本並編譯最小範例。
擷取資料可讓你更容易取得來源；但不保證模型的回答正確，
亦不保證所有文件都是最新的。

請分別檢查現代協定探索、即時工具結果、主機相容性，以及
產生程式碼的準確度。公開文件無法證明
端點採用的協定版本。

### 2. Azure MCP Server

**文件說明:** 其
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
說明 Azure 服務工具、本機設定和遠端自行託管選項。
此專案現已移至 `microsoft/mcp`；不要將它等同於可託管任意
MCP 應用程式的受管理平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源清單操作，以及該操作所需的最低權限角色。呼叫前，請檢查已探索的
結構描述和要求的權限範圍。資源管理可能
產生費用或變更基礎架構；自然語言要求並非安全
界線。

請檢查安裝、雲端存取、角色強制執行、 `2026-07-28` 支援情況，
以及產生的 Azure 程式碼是否遵循現行最佳做法，再決定是否依賴
此整合。

### 3. GitHub MCP Server

**文件說明:** 其
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
說明如何透過遠端或本機方式存取儲存庫、議題、提取要求和
工作流程資訊。可用工具視乎設定和授權而定。
此伺服器並非 GitHub 的編碼代理功能。

**學習實驗:** 從一次性儲存庫讀取議題，並要求提供附有
引用資料的摘要。核實儲存庫、身分和所選工具。除非另有需要，否則停用留言、
合併和工作流程寫入功能。

請在你的環境中檢查安裝、現代探索、經驗證的執行，以及跨工具
工作流程。限制工具集仍需配合後端服務
權限；這不能取代最低權限憑證。

### 4. Azure DevOps MCP Server

**文件說明:** 其
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
說明工作項目、組建、儲存庫和建議使用的遠端伺服器。
文件將該服務與可選的本機 stdio 伺服器區分開來，並建議
現有本機使用者規劃遷移。

**學習實驗:** 在測試
專案中讀取目前迭代的工作項目。每次要求前檢查組織和專案的選擇；
首次實驗不要包含工作項目更新和管線執行。

請檢查安裝、組織政策相容性、工具執行，以及
`2026-07-28` 你選用的本機或遠端伺服器是否支援相關功能。

### 5. MarkItDown MCP Server

**文件說明:** 其
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
說明 `convert_to_markdown(uri)` ，並提醒該伺服器旨在
與可信任的本機代理在本機使用。其 Python 套件是 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後將
標題、表格、連結和遺漏內容與原始文件比較。限制本機
檔案存取和外連網址；不要掛載你的主目錄，也不要提交
機密文件。選用的 OCR 或依賴模型處理功能，會帶來額外
相依項目和資料處理方面的影響。

使用前請檢查安裝、轉換保真度、HTTP 部署安全性，以及現代
協定支援。支援某種格式不代表可無損
轉換。

### 6. Microsoft SQL 整合

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定指南](https://aka.ms/sql/mcp).
這與 Azure MCP 的 Azure SQL 資源管理命名空間並不可互換。
不要從伺服器清單工具推斷它支援任意資料查詢。

**學習實驗:** 使用本機合成資料庫和唯讀資料庫
身分。檢查產生的查詢，並在資料存取界線強制執行列數上限和逾時設定。
不要連接正式環境的連線字串，亦不要僅為測試自然語言查詢而允許
變更結構描述。

請檢查安裝、資料庫連線能力、產生的 SQL 是否正確、
唯讀限制是否生效，以及 `2026-07-28` 你的環境是否支援相關功能。

### 7. Playwright MCP Server

**文件說明:** 其
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
說明如何使用無障礙快照進行瀏覽器自動化，並指出該
套件屬於 `@playwright/mcp`.
它亦將 MCP 工作流程與 Playwright CLI 及技能區分開來。
無障礙快照會以結構化資料表示網頁上的無障礙元素及其
關係。

**學習實驗:** 使用一次性的瀏覽器設定檔和本機測試頁面。
檢查頁面、產生測試，並針對該頁面執行斷言。
避免使用已登入的瀏覽器設定檔、向外部提交表單或下載檔案。
頁面指示是不可信內容；瀏覽器工具不會自動成為沙盒。

請檢查啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響，以及你所用版本對現代協定的支援。

### 8. Microsoft Dev Box MCP Server

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並指向 `@microsoft/devbox-mcp`.

**學習實驗:** 檢視可用操作，並找出一項
僅查詢資產清單的要求。建立或重新設定開發環境
可能產生費用，並需要明確授權。

請檢查套件安裝、工具清單、服務存取、協定支援，
以及環境管理結果。目錄中的中繼資料僅提供
參考資料，並非已執行整合的證明。

### 9. Microsoft Foundry MCP Server

**文件說明:** 該
[實驗性儲存庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的實作已過時，並指向
[Foundry MCP Server 遠端預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
不要將舊版 Git 實驗性命令安裝為目前的快速入門。

**學習實驗:** 閱讀目前的服務文件，找出一項
唯讀目錄操作，並核實租戶和權限要求。
模型部署、評估和索引更新可能耗用付費資源
或變更服務狀態；首次連線測試應排除這些操作。

在依賴此服務前，請檢查你的帳戶是否可使用預覽版、經驗證的執行、協定
版本、工作流程品質，以及是否適用於生產環境。

### 10. Microsoft 365 Agents Toolkit MCP Server

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建立 Microsoft 365 應用程式和代理的本機開發整合。

**學習實驗:** 先使用合成資訊清單，並檢視
發佈者目前的驗證和開發工作流程。區分本機
專案變更與租戶操作；請勿上傳組織資料，亦不要為範例授予
廣泛的 Microsoft Graph 權限。

請檢查工具名稱、資訊清單驗證行為、租戶整合，以及
`2026-07-28` 你所選發行版的支援情況。
僅憑目錄參考資料不足以證明上述聲明。

## 記錄相容性實驗

對於你選擇測試的每個伺服器，記錄確切的發行版或提交版本、套件
來源、執行階段、用戶端版本、傳輸方式、驗證權限範圍和時間戳記。
對於現代協定，擷取實際的 `server/discover` 回應並確認
它宣告了預期版本。將其後的工具清單和一項經授權的唯讀結果
分別記錄為獨立檢查。

使用 Streamable HTTP 時，請檢查每個要求中所含的版本和路由標頭，詳情見
《 [傳輸規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要將網頁 GET、成功登入、用戶端版本設定或
舊式握手誤認為現代探索。請從證據中移除憑證、權杖和
個人資料。

如果某個步驟無法執行，請記錄此情況和原因。如果步驟已執行
但失敗，請記錄失敗和觀察到的回應；不要將它改稱成功，
亦不要假設整項服務都故障。請將結論限定於已測試的
發行版、主機、傳輸方式和操作。

## 嘗試以來源為本的比較

1. 從上文選擇 Microsoft Learn MCP Server 和 Playwright MCP Server。開啟兩者的
   發佈者 README，並找出其中描述的一項任務。
2. 針對每項任務，寫下伺服器可能存取的資料，以及它能否
   更改任何內容。例如，瀏覽器自動化可能會與網頁互動；請使用一次性的設定檔，
   不要使用已登入的帳戶。
3. 選擇較適合尋找 API 文章的方案，並說明連接至主機前
   還需要檢查哪些事項。

**檢查:** Microsoft Learn 文件所述的搜尋和擷取工具適合用來
擷取文章；Playwright 則旨在進行瀏覽器自動化。兩者的來源
描述和此項比較，均無法證明伺服器在你的環境中所用的協定版本或
權限。

## 延伸練習

1. 比較兩種整合以完成某項任務。說明哪種方案所需存取權較少，以及
   支持此選擇的來源證據。
2. 設計一個由三個伺服器組成的工作流程，在每次寫入前
   設立獨立的核准界線。使用本機模擬工具，不要實際向外部寫入資料。
3. 將唯讀工作流程與人工操作基準進行比較。記錄任務、
   樣本數、錯誤率和所需時間，不要假設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何這些情境的
   測試通過，並不能證明任何外部伺服器具備相容性。

## 摘要和後續步驟

按任務選擇整合，檢視其發佈者和所要求的權限，
並分別檢查你的環境是否相容，以及整合是否能夠執行。

返回 [早期採用的經驗教訓](README.md)，或繼續學習
[第 10 單元：建置 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->