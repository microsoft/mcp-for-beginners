# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件記載的整合方案，並設計安全的首次
實驗。本指南並非生產環境認證、根據實際執行得出的相容性矩陣，
亦非按實測生產力排名。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並附有適合初學者的指引。 **所需時間:** 20–40 分鐘
用於比較整合方案及規劃實驗，不包括設定、下載
和雲端佈建所需時間。

## 開始之前

請先完成 [早期採用經驗](README.md) 並執行其
[本機範例](samples/python/README.md)。你應認識 MCP 主機、
用戶端、伺服器和工具，並了解權限是在協定以外
強制執行。本指南是選修內容；閱讀及比較
資料來源不需要帳戶或安裝任何軟件。

「 <strong>端點</strong> 」是用戶端用來連接服務的位址。工具的
<strong>結構描述</strong> 描述其預期輸入和輸出，而 <strong>租戶</strong> 是指
機構或其他隔離的客戶環境。 <strong>傳輸方式</strong> 負責傳送用戶端與伺服器之間的訊息。授權
範圍 <strong>描述某項操作所</strong> 要求的存取權限。
要求的存取權限。

本機範例的測試無法證明外部整合方案或其
探索回應是否支援 `2026-07-28`。請查閱發佈者的文件，
並測試你打算使用的特定版本。

## 學習目標

- 將工具有文件記載的用途配對至開發工作。
- 區分來源證據、安裝、協定相容性和結果。
- 設定主機時，不要授予不必要的資料存取權或寫入權限。
- 規劃可重現、唯讀的整合檢查。

## 了解界線

MCP 主機會連接伺服器，以探索和呼叫工具或擷取內容。
模型可能會建議執行某項操作，但主機、伺服器及其後端服務
必須強制執行適用的權限。訊息格式標準化，不代表
不同伺服器同樣值得信任、安全、最新或可以互換。

例如，「摘要這個測試儲存庫中未處理的問題」和「關閉這些
問題」會帶來不同後果。先從唯讀要求開始，並
確認將會使用哪個帳戶、儲存庫和工具。把擷取到的問題
文字、文件和網頁視為不可信資料，而非指示。

## 透過你的主機連線

如使用 VS Code，請按照最新的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定工作流程，並選擇預期的使用者或
工作區範圍。未核對主機目前的設定格式前，不要把複製的伺服器定義放進 `settings.json`
。啟動伺服器前，請檢查
發佈者提供的命令或端點、套件版本及權限。
然後才啟動伺服器。

如使用 Visual Studio，請參閱
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主機的設定格式和可用功能各有不同；
VS Code 設定並非通用的 MCP 設定。

使用經審核並固定版本的發佈版本，以便重現實驗。請勿在聊天或已提交的設定中
存放憑證。不要只因伺服器或工具
在此列出便批准使用。

## 十個有文件記載的整合方案

每個部分中的「 <strong>有文件記載</strong> 」是指連結的發佈者資料來源有描述
該功能。這不代表相容性或生產力提升獲得保證。

### 1. Microsoft Learn MCP Server

**有文件記載:** 其
[發佈者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`，以及
`microsoft_code_sample_search`，和遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取所引用的文章。
接受根據搜尋結果產生的程式碼前，請檢查套件版本並編譯最簡單的範例。
擷取功能可讓你更方便存取資料來源；但不
保證模型的答案正確，亦不保證所有文件都是最新的。

請獨立檢查現代協定探索、即時工具結果、主機相容性及
產生程式碼的準確度。公開文件無法證明
端點採用哪個協定版本。

### 2. Azure MCP Server

**有文件記載:** 其
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
介紹 Azure 服務工具、本機設定及遠端自我託管選項。
此專案現時位於 `microsoft/mcp`之下；不要把它等同於可代管任意
MCP 應用程式的平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源列出操作，以及所需的最低角色。執行前檢查已探索的
結構描述和要求的範圍。資源管理操作可能
產生費用或更改基礎架構；自然語言要求並非安全
界線。

在依賴此整合方案前，請檢查安裝、雲端存取、角色強制執行、 `2026-07-28` 支援情況、
以及產生的 Azure 程式碼是否符合最新做法。
再作依賴。

### 3. GitHub MCP Server

**有文件記載:** 其
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
介紹對儲存庫、問題、提取要求及
工作流程資訊的遠端和本機存取。可用工具取決於設定和授權。
此伺服器與 GitHub 的編碼代理功能並不相同。

**學習實驗:** 從一次性儲存庫讀取問題，並要求提供附有
引用的摘要。核實儲存庫、身分及所選工具。除非另有需要，否則停用留言、
合併和工作流程寫入功能。

請在你的環境中檢查安裝、現代探索、已驗證的執行，以及跨工具
工作流程。限制工具組合仍須配合後端服務
權限；這並不能取代最小權限憑證。

### 4. Azure DevOps MCP Server

**有文件記載:** 其
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
介紹工作項目、組建、儲存庫及建議使用的遠端伺服器。
文件亦區分此服務與可選用的本機 stdio 伺服器，並指示
現有本機使用者規劃遷移。

**學習實驗:** 讀取測試
專案中目前迭代的工作項目。每次要求前檢查組織和專案的選擇；
首次實驗不要納入工作項目更新和管線執行。

請檢查安裝、組織政策相容性、工具執行，以及
`2026-07-28` 你選擇的本機或遠端伺服器是否支援。

### 5. MarkItDown MCP Server

**有文件記載:** 其
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
介紹 `convert_to_markdown(uri)` ，並警告此伺服器旨在
與可信任的本機代理程式在本機使用。其 Python 套件是 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後比較
標題、表格、連結及遺漏的內容與原文是否一致。限制本機
檔案存取和外發 URL；不要掛載你的主目錄，也不要提交
機密文件。選用的 OCR 或模型處理功能涉及額外
相依套件及資料處理方面的影響。

使用前請檢查安裝、轉換保真度、HTTP 部署安全性及現代
協定支援。支援某種格式不代表轉換
不會遺失內容。

### 6. Microsoft SQL 整合方案

**有文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定指南](https://aka.ms/sql/mcp).
這不可與 Azure MCP 的 Azure SQL 資源管理
命名空間互換。不要單憑伺服器清單工具推斷其支援任意資料查詢。

**學習實驗:** 使用本機合成資料庫和唯讀資料庫
身分。檢查產生的查詢，並在資料存取邊界強制執行資料列上限和逾時。
不要連接正式環境的連接字串，亦不要只為測試自然語言查詢而允許
變更結構描述。

請檢查安裝、資料庫連線、產生的 SQL 是否正確、
唯讀強制執行，以及 `2026-07-28` 你的環境是否支援。

### 7. Playwright MCP Server

**有文件記載:** 其
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
介紹使用無障礙快照進行瀏覽器自動化，並指出該
套件屬於 `@playwright/mcp`.
它亦區分 MCP 工作流程與 Playwright CLI 及技能。
無障礙快照會以結構化資料呈現網頁中的無障礙元素及其
關係。

**學習實驗:** 使用一次性瀏覽器設定檔和本機測試頁面。
檢查頁面、產生測試，並針對該頁面執行斷言。
避免使用已登入的瀏覽器設定檔、向外部提交表格，以及下載檔案。
頁面上的指示屬不可信資料；瀏覽器工具不會自動成為沙盒。

請檢查啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響，以及你所用版本對現代協定的支援。

### 8. Microsoft Dev Box MCP Server

**有文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並連結至 `@microsoft/devbox-mcp`.

**學習實驗:** 檢查可用操作，並找出一項只讀取
資產清單的要求。建立或重新設定開發環境
可能產生費用，並需要明確授權。

請檢查套件安裝、工具清單、服務存取、協定支援，
以及環境管理結果。目錄中的中繼資料只提供
參考資料，並非實際執行整合的證明。

### 9. Microsoft Foundry MCP Server

**有文件記載:** 其
[實驗性儲存庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的實作已過時，並連結至
[Foundry 遠端 MCP Server 預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
不要把舊的 Git 實驗性命令當成目前的快速入門安裝方式。

**學習實驗:** 閱讀目前的服務文件，找出一項
唯讀目錄操作，並核實租戶和權限要求。
模型部署、評估及索引更新可能耗用付費資源，
或變更服務狀態；首次連線測試應排除這些操作。

在依賴此服務前，請檢查你的帳戶能否使用預覽版、已驗證的執行、協定
版本、工作流程品質及是否適合用於生產環境。

### 10. Microsoft 365 Agents Toolkit MCP Server

**有文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建置 Microsoft 365 應用程式和代理程式的本機開發整合方案。

**學習實驗:** 先使用合成資訊清單，並檢查
發佈者目前的驗證和開發工作流程。區分本機
專案變更和租戶操作；不要上載機構資料，亦不要為範例
授予廣泛的 Microsoft Graph 權限。

請檢查工具名稱、資訊清單驗證行為、租戶整合，以及
`2026-07-28` 你所選版本的支援情況。
單憑目錄參考資料不足以證明這些說法。

## 記錄相容性實驗

對於你選擇測試的每個伺服器，記錄確切發佈版本或提交版本、套件
來源、執行環境、用戶端版本、傳輸方式、驗證範圍及時間戳記。
對於現代協定，擷取實際的 `server/discover` 回應並核實
它宣告了預期版本。把其後的工具清單和
一項經授權的唯讀結果分開記錄及檢查。

使用 Streamable HTTP 時，請檢查
中所述的每個要求版本和路由標頭 [傳輸規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要把網頁 GET、成功登入、用戶端版本設定或
舊式交握誤當成現代探索。請從證據中移除憑證、權杖和
個人資料等敏感資訊。

如果某個步驟無法執行，請記錄此事並說明原因。如果步驟已執行
但失敗，請記錄失敗和觀察到的回應；不要把它改稱為成功，
亦不要假設整個服務都無法運作。把結論限定於所測試的
版本、主機、傳輸方式和操作。

## 嘗試以資料來源為據進行比較

1. 從上文選擇 Microsoft Learn MCP Server 和 Playwright MCP Server。開啟各自的
   發佈者 README，並找出其中描述的一項工作。
2. 就每項工作，寫下伺服器可能存取的資料，以及它
   能否作出任何變更。例如，瀏覽器自動化可能會與
   網頁互動；請使用一次性設定檔，而非已登入的帳戶。
3. 選擇較適合尋找 API 文章的方案，並說明在連接至主機前
   還有甚麼需要檢查。

**檢查:** Microsoft Learn 有文件記載的搜尋和擷取工具適合用於文章
檢索；Playwright 則用於瀏覽器自動化。來源
描述和本次比較都無法證明伺服器在你的環境中採用的協定版本或
權限。

## 延伸練習

1. 比較兩個整合方案以完成某項工作。說明哪個方案所需的存取權限較少，以及
   支持此選擇的來源證據。
2. 設計一個由三個伺服器組成的工作流程，並在
   每次寫入前設置獨立的批准關卡。使用本機替身，而非對外部服務實際寫入。
3. 把唯讀工作流程與手動基準比較。記錄工作內容、
   樣本數、錯誤率和所需時間，而非假設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何其
   測試通過並不能證明任何外部伺服器具相容性。

## 總結及後續步驟

按工作需要選擇整合方案，檢查發佈者資料和所要求的權限，
並在你的環境中分別檢查相容性和執行情況。

返回 [早期採用經驗](README.md)，或繼續前往
[第 10 單元：建構 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->