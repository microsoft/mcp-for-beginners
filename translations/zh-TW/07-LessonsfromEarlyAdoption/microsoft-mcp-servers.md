# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件說明的整合方式，並設計安全的初步
實驗。本指南不是正式環境認證、根據執行結果建立的相容性矩陣，
也不是依據實測生產力所做的排名。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並提供適合初學者的指引。 **時間:** 20–40 分鐘
用於比較整合方式和規劃實驗，不包含設定、下載
及雲端佈建所需時間。

## 開始之前

請先完成 [早期採用的經驗教訓](README.md) 並執行其
[本機範例](samples/python/README.md)。你應該能辨識 MCP 主機、
用戶端、伺服器和工具，並了解權限是在協定之外強制執行。
本指南是選修單元；閱讀及比較
來源不需要帳戶或安裝。

「 <strong>端點</strong> 」是用戶端用來連線至服務的位址。工具的
<strong>結構描述</strong> 說明其預期輸入和輸出，而 <strong>租用戶</strong> 是指一個
組織或其他隔離的客戶環境。 <strong>傳輸</strong> 會在用戶端和伺服器
之間傳遞訊息。授權 <strong>範圍</strong> 說明某項操作所要求的
存取權限。

本機範例的測試無法證明外部整合或其探索回應是否支援
。請查看發行者的文件 `2026-07-28`。
並測試你打算使用的特定版本。

## 學習目標

- 將工具文件所述用途與開發工作相配。
- 區分來源證據、安裝、協定相容性和執行結果。
- 設定主機時，不授予不必要的資料存取權或寫入權限。
- 規劃可重現的唯讀整合檢查。

## 了解界線

MCP 主機會連線至伺服器，以探索及呼叫工具或擷取內容。
模型可以提議動作，但主機、伺服器和後端服務
必須強制執行適用的權限。訊息標準化並不表示
不同伺服器同樣值得信任、安全、即時或可互換。

例如，「摘要整理這個測試存放庫中尚未解決的問題」和「關閉這些
問題」會造成不同後果。請先從唯讀要求開始，並
確認將使用哪個帳戶、存放庫和工具。請將擷取到的問題
文字、文件和網頁視為不可信資料，而非指示。

## 透過主機連線

若使用 VS Code，請依照最新版的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定工作流程，並選取預定的使用者或
工作區範圍。未確認主機目前的設定格式前，請勿將複製的伺服器定義放入 `settings.json`
。啟動前請檢查
發行者提供的命令或端點、套件版本及權限。
。

若使用 Visual Studio，請參閱
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主機的設定格式和可用功能各不相同；
VS Code 設定並非通用的 MCP 設定。

使用經審查且固定版本的發行版本，以確保實驗可重現。將認證資料
保存在聊天內容和已提交的設定檔之外。不要只因為伺服器或工具
出現在此處就予以核准。

## 十種有文件說明的整合方式

在每個章節中， <strong>有文件說明</strong> 表示連結的發行者來源描述了相關
功能。這不保證相容性或生產力提升。

### 1. Microsoft Learn MCP Server

**文件說明:** 此
[發行者的 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`以及
`microsoft_code_sample_search`，也列出遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取引用的文章。
檢查套件版本，並在採用根據結果產生的程式碼前，先編譯一個最小範例。
擷取功能讓你更容易取得來源；但這不
保證模型的回答正確，也不保證所有文件都是最新的。

請分別檢查新版協定探索、即時工具結果、主機相容性及
產生程式碼的正確性。公開文件無法證明
端點使用的協定版本。

### 2. Azure MCP Server

**文件說明:** 此
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
說明 Azure 服務工具、本機設定及遠端自行託管選項。
此專案目前位於 `microsoft/mcp`之下；不要將它等同於可託管任意
MCP 應用程式的代管平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源清單操作及其所需的最低權限角色。呼叫前先檢查探索到的
結構描述和要求的範圍。資源管理可能會
產生費用或變更基礎結構；自然語言要求並不是安全
界線。

在依賴此整合前，請檢查安裝方式、雲端存取、角色強制執行、 `2026-07-28` 支援狀況
以及產生的 Azure 程式碼是否遵循目前的最佳做法。
。

### 3. GitHub MCP Server

**文件說明:** 此
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
說明如何透過遠端和本機方式存取存放庫、問題、提取要求及
工作流程資訊。可用工具取決於設定和授權。
此伺服器與 GitHub 的程式碼代理程式功能不同。

**學習實驗:** 從一次性存放庫讀取問題，並要求提供
附上引用來源的摘要。確認存放庫、身分及所選工具。除非另有需要，請停用留言、
合併和工作流程寫入功能。

請在你的環境中檢查安裝方式、新版探索、已驗證的執行，以及跨工具
工作流程。限制工具集仍需仰賴後端服務的
權限；它不能取代最低權限的認證資料。

### 4. Azure DevOps MCP Server

**文件說明:** 此
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
說明工作項目、組建、存放庫和建議的遠端伺服器。
文件區分該服務與選用的本機 stdio 伺服器，並指示
現有本機使用者規劃遷移。

**學習實驗:** 在測試
專案中讀取目前反覆項目的工作項目。每次要求前先檢查組織和專案選取狀況；
初次實驗時不要使用工作項目更新和管線執行功能。

請檢查安裝方式、組織原則相容性、工具執行，以及
`2026-07-28` 你所選本機或遠端伺服器的支援情況。

### 5. MarkItDown MCP Server

**文件說明:** 此
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
說明 `convert_to_markdown(uri)` ，並警告此伺服器僅供
與受信任的本機代理程式在本機使用。其 Python 套件是 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後比較
標題、表格、連結和遺漏內容與原始文件是否一致。限制本機
檔案存取和對外 URL；不要掛載你的主目錄，也不要提交
機密文件。選用的 OCR 或模型處理功能還有其他
相依性和資料處理方面的影響。

使用前請檢查安裝方式、轉換保真度、HTTP 部署安全性及新版
協定支援。支援某種格式不代表能夠
無損轉換。

### 6. Microsoft SQL 整合

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定](https://aka.ms/sql/mcp).
此整合不可與 Azure MCP 的 Azure SQL 資源管理
命名空間互換。不要根據伺服器清單工具推斷它支援任意資料查詢。

**學習實驗:** 使用本機合成資料庫及唯讀資料庫
身分。檢查產生的查詢，並在
資料存取界線強制設定列數限制和逾時。不要連接正式環境的連線字串，也不要只為了測試自然語言查詢就允許
變更結構描述。

請檢查安裝方式、資料庫連線、產生的 SQL 正確性、
唯讀強制執行，以及 `2026-07-28` 你的環境是否支援。

### 7. Playwright MCP Server

**文件說明:** 此
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
說明如何使用無障礙快照進行瀏覽器自動化，並指出此
套件屬於 `@playwright/mcp`.
它也區分 MCP 工作流程與 Playwright CLI 和技能。
無障礙快照會以結構化資料呈現網頁的可存取元素及其
關係。

**學習實驗:** 使用一次性的瀏覽器設定檔和本機測試頁面。
檢查頁面、產生測試，並對該頁面執行判斷條件。
避免使用已登入的瀏覽器設定檔、向外部提交表單，以及下載檔案。
頁面指示是不可信的；瀏覽器工具也不會自動成為沙箱。

請檢查啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響，以及你所用版本對新版協定的支援。

### 8. Microsoft Dev Box MCP Server

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並指向 `@microsoft/devbox-mcp`.

**學習實驗:** 檢視可用操作，並找出一項
僅供清查的要求。建立或重新設定開發環境
可能產生費用，且需要明確授權。

請檢查套件安裝、工具清單、服務存取、協定支援，
以及環境管理的執行結果。目錄中繼資料只能提供
參考資訊，不能證明整合已實際執行。

### 9. Microsoft Foundry MCP Server

**文件說明:** 此
[實驗性存放庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的實作已過時，並指向
[遠端 Foundry MCP Server 預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
不要將舊版 Git 實驗性命令當成目前的快速入門安裝方式。

**學習實驗:** 閱讀目前的服務文件，找出一項
唯讀目錄操作，並確認租用戶和權限要求。
模型部署、評估和索引更新可能會消耗付費資源
或變更服務狀態；初次連線測試時請排除這些操作。

在依賴此服務前，請檢查你的帳戶是否能使用預覽版、已驗證的執行、協定
版本、工作流程品質及正式環境適用性。

### 10. Microsoft 365 Agents Toolkit MCP Server

**文件說明:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建置 Microsoft 365 應用程式和代理程式的本機開發整合。

**學習實驗:** 從合成資訊清單開始，並檢查
發行者目前的驗證和開發工作流程。區分本機專案變更與租用戶操作；
不要上傳組織資料，也不要為範例授予廣泛的 Microsoft Graph 權限。
。

請檢查工具名稱、資訊清單驗證行為、租用戶整合，以及
`2026-07-28` 你選用發行版本的支援情況。
僅憑目錄參考不足以證明這些說法。

## 記錄相容性實驗

針對你選擇測試的每個伺服器，記錄確切的發行版本或提交版本、套件
來源、執行階段、用戶端版本、傳輸方式、驗證範圍及時間戳記。
對於新版協定，請擷取實際的 `server/discover` 回應並確認
它宣告了預期版本。將後續的工具清單和一項
已授權的唯讀結果分別記錄為獨立檢查。

使用 Streamable HTTP 時，請檢查傳輸
規格 [中說明的每個要求所用版本和路由標頭。](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要將網頁 GET、成功登入、用戶端版本設定或
舊式交握誤認為新版探索。請從證據中清除認證資料、權杖及
個人資料。

如果某個步驟無法執行，請記錄此情況並說明原因。如果步驟已執行
但失敗，請記錄失敗和觀察到的回應；不要把失敗改稱成功，
也不要假設整個服務都故障。結論僅適用於測試過的
發行版本、主機、傳輸方式及操作。

## 嘗試以來源為依據進行比較

1. 選擇上方的 Microsoft Learn MCP Server 和 Playwright MCP Server。開啟各自的
   發行者 README，並找出其中描述的一項任務。
2. 針對每項任務，記下伺服器可能存取的資料，以及它是否
   可能變更任何內容。例如，瀏覽器自動化可能會與網頁互動；請使用一次性設定檔，
   而非已登入的帳戶。
3. 選出較適合尋找 API 文章的整合方式，並說明在將它連接至你的主機前，
   還有哪些項目需要檢查。

**檢查:** Microsoft Learn 文件說明的搜尋和擷取工具適合用來
擷取文章；Playwright 則用於瀏覽器自動化。來源
說明和本次比較都無法證明伺服器在你的環境中所用的協定版本或
權限。

## 延伸練習

1. 比較兩種可執行某項任務的整合方式。說明哪一種所需存取權較少，並指出
   支持此選擇的來源證據。
2. 設計包含三部伺服器的工作流程，並在每次寫入前
   設定獨立的核准界線。請使用本機替身，而非對外部服務實際寫入。
3. 將唯讀工作流程與人工基準進行比較。記錄任務、
   樣本數、錯誤率和耗時，不要逕自假設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何測試通過
   不能證明任何外部伺服器相容。

## 摘要與後續步驟

依任務選擇整合方式，檢視其發行者和要求的權限，
並分別檢查它在你的環境中的相容性和執行狀況。

返回 [早期採用的經驗教訓](README.md)，或繼續前往
[模組 10：建置 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->