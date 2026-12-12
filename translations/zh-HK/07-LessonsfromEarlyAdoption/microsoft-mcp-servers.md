# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件說明的整合，並設計安全的首次
實驗。這不是生產環境認證、根據執行結果得出的相容性矩陣，
亦不是按實測生產力排名。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並提供適合初學者的指引。 **時間:** 20–40 分鐘
用來比較整合及規劃實驗，不包括設定、下載
及雲端資源佈建。

## 開始之前

請先完成 [早期採用的課程](README.md) 並執行其
[本機範例](samples/python/README.md)。你應該認識 MCP 主機、
用戶端、伺服器及工具，並了解權限是在協定以外
強制執行。本指南是可選的延伸內容；閱讀及比較
資料來源不需要帳戶或安裝。

「 <strong>端點</strong> 」是用戶端用來連接服務的位址。工具的
<strong>結構描述</strong> 說明其預期輸入及輸出，而「 <strong>租用戶</strong> 」是
組織或其他隔離的客戶環境。「 <strong>傳輸</strong> 」負責在用戶端與伺服器
之間傳遞訊息。授權 <strong>範圍</strong> 說明某項操作所要求的
存取權。

本機範例的測試並不能證明外部整合或其
探索回應支援 `2026-07-28`。請查閱發佈者的文件，
並測試你打算使用的特定版本。

## 學習目標

- 將工具有文件說明的用途配對至開發工作。
- 區分來源證據、安裝、協定相容性及結果。
- 設定主機時，避免授予不必要的資料存取權或寫入權限。
- 規劃可重現、唯讀的整合檢查。

## 了解界線

MCP 主機會連接伺服器，以探索及呼叫工具，或擷取內容。
模型可以提出操作建議，但主機、伺服器及後端服務
必須強制執行適用的權限。訊息標準化並不代表
不同伺服器同樣值得信任、安全、最新或可以互換。

例如，「總結這個測試存放庫中未解決的問題」和「關閉這些
問題」會造成不同後果。先從唯讀要求開始，並
確認將會使用哪個帳戶、存放庫及工具。應把擷取的問題
文字、文件及網頁視為不可信資料，而非指示。

## 透過主機連線

如使用 VS Code，請依照現行的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定流程，並選擇預期的使用者或
工作區範圍。未確認主機目前的設定格式前，請勿把複製的伺服器定義放進 `settings.json`
。啟動前，請檢查
發佈者提供的命令或端點、套件版本及權限。
然後才啟動伺服器。

如使用 Visual Studio，請依照
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主機的設定格式及可用功能各有不同；VS Code
設定並非通用的 MCP 設定。

使用經審核並固定版本的發行版本，以便重現實驗。憑證
應存放在聊天內容及已提交的設定之外。不要單憑伺服器或工具
出現在此處，就批准它。

## 十個有文件說明的整合

在每個部分中， <strong>有文件說明</strong> 表示連結的發佈者來源有描述該
功能。這並不保證相容性或生產力提升。

### 1. Microsoft Learn MCP Server

**有文件說明:** 該
[發佈者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`，以及
`microsoft_code_sample_search`，並列出遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取引用的文章。
在採納根據搜尋結果產生的程式碼前，請檢查套件版本並編譯最簡例子。
擷取內容可讓你更容易找到來源；但這不
保證模型答案正確，亦不保證所有文件都是最新的。

請分別檢查現代協定探索、即時工具結果、主機相容性及
產生程式碼的準確度。公開文件並不能證明
端點使用的協定版本。

### 2. Azure MCP Server

**有文件說明:** 該
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
介紹 Azure 服務工具、本機設定及遠端自行代管的選項。
此專案現已移至 `microsoft/mcp`；不要把它等同於可代管任意
MCP 應用程式的平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源清單操作，以及該操作所需的最低限度角色。呼叫操作前，請檢查探索到的
結構描述及所要求的範圍。資源管理可能
產生費用或變更基礎結構；自然語言要求並不是安全
界線。

請檢查安裝、雲端存取、角色強制執行、 `2026-07-28` 支援情況，
以及在依賴此整合前，確認產生的 Azure 程式碼是否遵循現行做法。
然後才依賴此整合。

### 3. GitHub MCP Server

**有文件說明:** 該
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
介紹對存放庫、問題、提取要求及
工作流程資訊的遠端及本機存取。可用工具視乎設定及授權而定。
此伺服器並非 GitHub 程式碼代理程式的同一項功能。

**學習實驗:** 從一次性存放庫讀取問題，並要求提供
附有引用資料的摘要。確認存放庫、身分及所選工具。除非另有需要，請停用留言、
合併及工作流程寫入功能。

請在你的環境中檢查安裝、現代探索、經驗證的執行及跨工具
工作流程。限制工具組也需要後端服務
權限；它不能取代最低權限憑證。

### 4. Azure DevOps MCP Server

**有文件說明:** 該
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
介紹工作項目、組建、存放庫及建議使用的遠端伺服器。
它區分該服務與可選的本機 stdio 伺服器，並指示
現有本機使用者規劃遷移。

**學習實驗:** 在測試
專案中讀取目前反覆週期的工作項目。每次要求前，請檢查組織及專案選擇；
首次實驗不要包含工作項目更新及管線執行。

請檢查安裝、組織政策相容性、工具執行，以及
`2026-07-28` 你選擇的本機或遠端伺服器是否支援。

### 5. MarkItDown MCP Server

**有文件說明:** 該
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
介紹 `convert_to_markdown(uri)` ，並警告此伺服器旨在
由可信任的本機代理程式在本機使用。其 Python 套件為 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後比較
標題、表格、連結及遺漏的內容與原始文件是否一致。限制本機
檔案存取及外向 URL；不要掛載你的主目錄，亦不要提交
機密文件。選用的 OCR 或模型支援處理功能會帶來額外
相依性及資料處理方面的影響。

使用前請檢查安裝、轉換保真度、HTTP 部署安全性及現代
協定支援。支援某種格式並不保證可以無損
轉換。

### 6. Microsoft SQL 整合

**有文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定](https://aka.ms/sql/mcp).
這與 Azure MCP 的 Azure SQL 資源管理
命名空間不可互換。不要單憑伺服器清單工具，就推斷它支援任意資料查詢。

**學習實驗:** 使用本機合成資料庫及唯讀資料庫
身分。檢查產生的查詢，並在
資料存取邊界強制執行資料列數上限及逾時設定。不要連接生產環境連接字串，亦不要單為測試自然語言查詢而
允許變更結構描述。

請檢查安裝、資料庫連線、產生的 SQL 是否正確、
唯讀強制執行，以及 `2026-07-28` 你的環境是否支援。

### 7. Playwright MCP Server

**有文件說明:** 該
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
介紹使用無障礙快照進行瀏覽器自動化，並指出
該套件為 `@playwright/mcp`.
它亦區分 MCP 工作流程與 Playwright CLI 及技能。
無障礙快照會把網頁上的無障礙元素及其
關係表示為結構化資料。

**學習實驗:** 使用一次性的瀏覽器設定檔及本機測試頁面。
檢查頁面、產生測試，並在該頁面上執行斷言。
避免使用已登入的瀏覽器設定檔、向外部提交表格及下載檔案。
網頁指示屬不可信內容；瀏覽器工具不會自動成為沙盒。

請檢查所用版本的啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響及現代協定支援。

### 8. Microsoft Dev Box MCP Server

**有文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並指向 `@microsoft/devbox-mcp`.

**學習實驗:** 檢視可用操作，並找出一項
僅查閱資產清單的要求。建立或重新設定開發環境
可能產生費用，並需要明確授權。

請檢查套件安裝、工具清單、服務存取、協定支援，
以及環境管理的結果。目錄中繼資料只能作為
參考，並不能證明整合已經執行。

### 9. Microsoft Foundry MCP Server

**有文件說明:** 該
[實驗性存放庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
表示先前的實作已過時，並指向
[Foundry 遠端 MCP Server 預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
不要把舊的 Git 實驗性命令當作現行快速入門來安裝。

**學習實驗:** 閱讀現行服務文件，找出一項
唯讀目錄操作，並確認租用戶及權限要求。
模型部署、評估及索引更新可能會消耗付費資源，
或變更服務狀態；首次連線測試不應包含這些操作。

在依賴此服務前，請檢查你的帳戶能否使用預覽版、經驗證的執行、協定
版本、工作流程品質及是否適合用於生產環境。

### 10. Microsoft 365 Agents Toolkit MCP Server

**有文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建立 Microsoft 365 應用程式及代理程式的本機開發整合。

**學習實驗:** 先使用合成資訊清單，檢查
發佈者現行的驗證及開發工作流程。區分本機
專案變更與租用戶操作；不要上載組織資料，亦不要為範例
授予廣泛的 Microsoft Graph 權限。

請檢查工具名稱、資訊清單驗證行為、租用戶整合，以及
`2026-07-28` 你選用的版本是否支援。
僅憑目錄參考，並不足以證明這些說法。

## 記錄相容性實驗

對於你選擇測試的每個伺服器，記錄確切的發行版本或提交、套件
來源、執行階段、用戶端版本、傳輸、驗證範圍及時間戳記。
對於現代協定，請擷取實際的 `server/discover` 回應並確認
它宣告了預期版本。分開記錄其後取得的工具清單，及
一項獲授權的唯讀結果，作為兩項獨立檢查。

使用 Streamable HTTP 時，請檢查傳輸規格所述的每項要求版本及路由標頭
，詳情見 [傳輸規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要把網頁 GET、成功登入、用戶端版本設定或
舊式交握誤當成現代探索。請從證據中移除憑證、權杖及
個人資料等敏感資訊。

如果某個步驟無法執行，請記錄此事並說明原因。如果步驟已執行
但失敗，請記錄失敗情況及觀察到的回應；不要把失敗改稱成功，
亦不要假設整個服務都已故障。結論只適用於已測試的
發行版本、主機、傳輸及操作。

## 嘗試以來源為依據的比較

1. 選擇上文的 Microsoft Learn MCP Server 及 Playwright MCP Server。開啟各自的
   發佈者 README，並找出其中描述的一項工作。
2. 對於每項工作，記下伺服器可能存取的資料，以及它
   是否可能作出任何變更。例如，瀏覽器自動化可能會與網頁互動；請使用一次性設定檔，
   而非已登入的帳戶。
3. 選擇較適合搜尋 API 文章的一項，並說明在連接至主機前
   仍需檢查哪些事項。

**檢查:** Microsoft Learn 有文件說明的搜尋及擷取工具適合用來擷取文章；
Playwright 則用於瀏覽器自動化。來源描述及這項比較都不能證明伺服器在你的環境中
使用哪個協定版本，或具備哪些
權限。

## 延伸練習

1. 比較兩種整合以完成某項工作。說明哪一種所需存取權較少，以及
   有哪些來源證據支持你的選擇。
2. 設計一個由三個伺服器組成的工作流程，並在每次寫入前設置獨立的
   審批界線。使用本機模擬伺服器，而非對外部服務進行實際寫入。
3. 以手動基準比較唯讀工作流程。記錄工作內容、
   樣本數量、錯誤率及所需時間，不要假設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何這些情境的
   測試通過，並不能證明任何外部伺服器具備相容性。

## 摘要及後續步驟

按工作選擇整合，檢查其發佈者及所要求的權限，
並分別檢查其在你的環境中的相容性及執行結果。

返回 [早期採用的課程](README.md)，或繼續前往
[模組 10：建立 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->