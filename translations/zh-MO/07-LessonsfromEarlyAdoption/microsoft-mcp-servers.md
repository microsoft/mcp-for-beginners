# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件記載的整合方案，並設計安全的首次
實驗。本指南並非生產環境認證、根據實際執行得出的相容性矩陣，
亦非按生產力測量結果作出的排名。

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並提供適合初學者的指引。 **時間:** 20–40 分鐘
用於比較整合方案及規劃實驗，不包括設定、下載
及雲端資源配置。

## 開始之前

請先完成 [早期採用的經驗](README.md) 並執行其
[本機範例](samples/python/README.md)。你應認識 MCP 主機、
用戶端、伺服器和工具，並了解權限是在協定以外強制執行。
本指南是可選的延伸內容；閱讀和比較
資料來源毋須帳戶或安裝。

「 <strong>端點</strong> 」是用戶端用來連接服務的位址。工具的
**「結構描述」** 會說明其預期輸入和輸出； **「租戶」** 則是
一個機構或其他隔離的客戶環境。 **「傳輸」** 負責在用戶端與伺服器之間
傳送訊息。「授權 <strong>範圍</strong> 」則說明某項操作所
要求的存取權限。

本機範例的測試並不能證明外部整合方案或其
探索回應支援 `2026-07-28`。請查閱發佈者的文件
並測試你計劃使用的特定版本。

## 學習目標

- 把工具文件所述的用途與開發工作相配。
- 區分來源證據、安裝、協定相容性和實際結果。
- 設定主機時，不授予不必要的資料存取權或寫入權限。
- 規劃可重現、唯讀的整合檢查。

## 了解界線

MCP 主機會連接伺服器，以探索和呼叫工具或擷取內容。
模型可以提出操作建議，但主機、伺服器及後端服務
必須強制執行適用的權限。標準化訊息並不代表
不同伺服器具有相同的可信度、安全性、時效性或可互換性。

例如，「總結此測試儲存庫中尚未解決的問題」與「關閉那些
問題」所造成的後果並不相同。先從唯讀要求開始，
並確認將使用哪個帳戶、儲存庫和工具。請把擷取到的問題
文字、文件和網頁視為不可信資料，而非指示。

## 透過主機連線

如要使用 VS Code，請依照最新的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定流程，並選擇預期的使用者或
工作區範圍。未確認主機目前的設定格式前，請勿把複製的伺服器定義放入 `settings.json`
。啟動前，請檢查
發佈者提供的命令或端點、套件版本及權限。
。

如要使用 Visual Studio，請參閱
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主機的設定格式和可用功能各有不同；
VS Code 設定並非通用的 MCP 設定。

為了讓實驗可重現，請使用經審查並固定版本的發行版。請勿把認證資料
放在聊天內容或已提交的設定檔中。不要只因某伺服器或工具
出現在此處就予以核准。

## 十個有文件記載的整合方案

在每個部分中，「 <strong>有文件記載</strong> 」是指連結的發佈者來源有說明
相關功能。這並不保證相容性或生產力提升。

### 1. Microsoft Learn MCP Server

**文件記載:** 該
[發佈者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`，以及
`microsoft_code_sample_search`，還有遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取引用的文章。
接受根據結果產生的程式碼前，請檢查套件版本並編譯最簡範例。
擷取功能可讓你更容易查閱來源；但不能
保證模型的答案正確，或所有文件都是最新的。

請獨立檢查現代協定探索、即時工具結果、主機相容性及
產生程式碼的準確度。公開文件並不能證明
端點採用的協定修訂版本。

### 2. Azure MCP Server

**文件記載:** 該
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
說明 Azure 服務工具、本機設定及遠端自行託管選項。
該專案現已移至 `microsoft/mcp`；不要把它等同於可代管任意
MCP 應用程式的平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源清單操作，以及該操作所需的最低角色。呼叫前，請檢查已探索的
結構描述和要求的範圍。資源管理可能
產生費用或變更基礎架構；自然語言要求並非安全界線。
。

在依賴此整合方案前，請檢查安裝、雲端存取、角色執行、 `2026-07-28` 支援情況、
以及產生的 Azure 程式碼是否符合現行做法。
。

### 3. GitHub MCP Server

**文件記載:** 該
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
說明如何遠端及本機存取儲存庫、問題、提取要求及
工作流程資訊。可用工具取決於設定和授權。
此伺服器並非 GitHub 編碼代理功能。

**學習實驗:** 從一次性儲存庫讀取問題，並要求提供附有
引用來源的摘要。請核實儲存庫、身分及已選工具。除非另有需要，請停用留言、
合併及工作流程寫入功能。

請在你的環境中檢查安裝、現代探索、已驗證的執行及跨工具
工作流程。限制工具組合也需要後端服務
權限配合；它不能取代最小權限的認證資料。

### 4. Azure DevOps MCP Server

**文件記載:** 該
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
說明工作項目、組建、儲存庫及建議使用的遠端伺服器。
文件亦區分該服務與可選的本機 stdio 伺服器，並建議
現有本機使用者規劃遷移。

**學習實驗:** 讀取測試專案目前迭代的工作項目。
每次要求前檢查組織和專案的選取情況；
首次實驗不包括工作項目更新和管線執行。

請檢查安裝、組織政策相容性、工具執行，以及
`2026-07-28` 你所選本機或遠端伺服器的支援情況。

### 5. MarkItDown MCP Server

**文件記載:** 該
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
說明 `convert_to_markdown(uri)` ，並警告此伺服器 предназнач於
與可信任的本機代理程式一同在本機使用。其 Python 套件是 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後把標題、表格、連結及遺漏內容
與原始文件比較。限制本機檔案存取及外發 URL；不要掛載
你的主目錄或提交機密文件。選用的 OCR 或由模型支援的處理方式，
亦涉及額外依賴項及資料處理方面的影響。
。

使用前請檢查安裝、轉換保真度、HTTP 部署安全性及現代
協定支援。支援某種格式並不保證可以無損
轉換。

### 6. Microsoft SQL 整合

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定](https://aka.ms/sql/mcp).
此整合不可與 Azure MCP 的 Azure SQL 資源管理
命名空間互換。不要從伺服器清單工具推斷它支援任意資料查詢。

**學習實驗:** 使用本機合成資料庫及唯讀的資料庫
身分。檢查產生的查詢，並在資料存取邊界強制執行資料列數上限和逾時。
不要連接正式環境的連線字串，也不要只為測試自然語言查詢而允許
變更結構描述。

請檢查安裝、資料庫連線、產生的 SQL 是否正確、
唯讀權限的強制執行，以及 `2026-07-28` 你的環境是否支援。

### 7. Playwright MCP Server

**文件記載:** 該
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
說明如何使用無障礙快照進行瀏覽器自動化，並指出該
套件為 `@playwright/mcp`.
亦區分 MCP 工作流程與 Playwright CLI 及技能。
無障礙快照會以結構化資料表示網頁中可存取的元素及其
關係。

**學習實驗:** 使用一次性瀏覽器設定檔及本機測試頁面。
檢查頁面、產生測試，並對該頁面執行斷言。
避免使用已登入的瀏覽器設定檔、向外部提交表格或下載檔案。
頁面指示屬不可信內容；瀏覽器工具不會自動成為沙盒。

請檢查啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響，以及你所用版本對現代協定的支援情況。

### 8. Microsoft Dev Box MCP Server

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並指向 `@microsoft/devbox-mcp`.

**學習實驗:** 檢視可用操作，並找出一項
僅查詢資產清單的要求。建立或重新設定開發環境
可能產生費用，並須獲得明確授權。

請檢查套件安裝、工具清單、服務存取、協定支援
及環境管理結果。目錄資料只構成
參考資料，並非已執行整合的證據。

### 9. Microsoft Foundry MCP Server

**文件記載:** 該
[實驗性儲存庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的實作已過時，並指向
[遠端 Foundry MCP Server 預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
請勿把舊的 Git 實驗性命令安裝為現行快速入門方案。

**學習實驗:** 閱讀現行服務文件，找出一項
唯讀目錄操作，並核實租戶和權限要求。
模型部署、評估及索引更新可能會耗用付費資源
或變更服務狀態；首次連線測試不應包括這些操作。

在依賴此服務前，請檢查你的帳戶能否使用預覽版、已驗證的執行、協定
修訂版本、工作流程品質及是否適合生產環境。

### 10. Microsoft 365 Agents Toolkit MCP Server

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建置 Microsoft 365 應用程式及代理程式的本機開發整合方案。

**學習實驗:** 先使用合成資訊清單，檢查
發佈者現行的驗證和開發工作流程。區分本機
專案變更與租戶操作；不要上載機構資料，亦不要為範例
授予廣泛的 Microsoft Graph 權限。

請檢查工具名稱、資訊清單驗證行為、租戶整合，以及
`2026-07-28` 你所選發行版的支援情況。
單靠目錄參考不足以證明這些說法。

## 記錄相容性實驗

對於你選擇測試的每個伺服器，記錄確切的發行版或提交版本、套件
來源、執行環境、用戶端版本、傳輸方式、驗證範圍及時間戳記。
如採用現代協定，請擷取實際的 `server/discover` 回應並核實
它是否宣告預期版本。請把其後的工具清單和
一項經授權的唯讀結果，分別記錄為獨立檢查。

如使用 Streamable HTTP，請檢查傳輸規範所述的每項要求版本及路由標頭，
詳情見 [傳輸規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要把網頁 GET 要求、成功登入、用戶端的版本設定或
舊式握手誤當成現代探索。請從證據中刪除認證資料、權杖及
個人資料。

若某步驟無法執行，請記錄此情況及原因。若執行後
失敗，請記錄失敗情況和觀察到的回應；不要把它改稱成功，
亦不要假設整項服務均已故障。結論應限於已測試的
發行版、主機、傳輸方式及操作。

## 嘗試以來源為依據作比較

1. 選擇上述 Microsoft Learn MCP Server 和 Playwright MCP Server。開啟各自的
   發佈者 README，並找出其中描述的一項工作。
2. 對每項工作，記下伺服器可能存取的資料，以及它
   能否變更任何內容。例如，瀏覽器自動化可能會與
   網頁互動；請使用一次性設定檔，而非已登入的帳戶。
3. 選出較適合尋找 API 文章的方案，並說明連接至你的主機前
   還需檢查哪些事項。

**檢查:** Microsoft Learn 有文件記載的搜尋及擷取工具適合用來
查閱文章；Playwright 則用於瀏覽器自動化。來源
說明及本次比較都不能證明伺服器在你的環境中採用的協定版本或
權限。

## 延伸練習

1. 針對一項工作比較兩個整合方案。說明哪個所需存取權限較少，
   以及有哪些來源證據支持你的選擇。
2. 設計一個由三個伺服器組成的工作流程，並在每項寫入操作
   前設置獨立的核准界線。使用本機存根，而非實際對外寫入。
3. 把唯讀工作流程與人工基準作比較。記錄工作內容、
   樣本數、錯誤率及所需時間，不要假設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何其
   測試通過並不能證明任何外部伺服器具有相容性。

## 總結及後續步驟

按工作選擇整合方案，檢查其發佈者及所要求的權限，
並分別在你的環境中檢查相容性和執行情況。

返回 [早期採用的經驗](README.md)，或繼續前往
[第 10 單元：建置 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->