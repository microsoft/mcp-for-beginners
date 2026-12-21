# Microsoft MCP 伺服器：功能與安全實驗

使用本指南選擇有文件記載的整合方式，並設計安全的初步
實驗。本指南並非正式環境認證、根據實際執行結果製作的相容性矩陣，
也不是依據生產力測量結果所做的排名。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級，並提供適合初學者的指引。 **時間:** 20–40 分鐘
用於比較整合方式並規劃實驗，不含設定、下載
及雲端佈建。

## 開始之前

請先完成 [早期採用的經驗教訓](README.md) 並執行其
[本機範例](samples/python/README.md)。您應了解 MCP 主機、
用戶端、伺服器和工具，並理解權限是在通訊協定之外
強制執行。本指南是選修分支；閱讀和比較
來源不需要帳戶或安裝。

「 <strong>端點</strong> 」是用戶端用來連線至服務的位址。工具的
<strong>結構描述</strong> 會說明預期的輸入和輸出，而「 <strong>租用戶</strong> 」是
組織或其他隔離的客戶環境。「 <strong>傳輸</strong> 」會在用戶端與伺服器之間
傳遞訊息。「授權 <strong>範圍</strong> 」則說明操作所要求的
存取權。

本機範例的測試無法證明外部整合或其
探索回應是否支援 `2026-07-28`。請查看發行者的文件，
並測試您打算使用的特定版本。

## 學習目標

- 將工具文件記載的用途對應至開發工作。
- 區分來源證據、安裝、通訊協定相容性和結果。
- 設定主機時，不授予不必要的資料存取權或寫入權限。
- 規劃可重現、唯讀的整合檢查。

## 了解界線

MCP 主機會連線至伺服器，以探索及呼叫工具或擷取內容。
模型可以提出動作，但主機、伺服器和後端服務
必須強制執行適用的權限。訊息格式標準化，並不代表
不同伺服器具有相同的信任程度、安全性、新舊程度或可互換性。

例如，「摘要這個測試存放庫中尚未結案的問題」和「結案這些
問題」造成的影響不同。請先從唯讀要求開始，並
確認將使用哪個帳戶、存放庫和工具。應將擷取到的問題
文字、文件和網頁視為不可信資料，而不是指令。

## 透過主機連線

若使用 VS Code，請依照目前的
[MCP 伺服器指示](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引導式伺服器設定流程，並選取預期的使用者或
工作區範圍。未確認主機目前的設定格式前，請勿將複製的伺服器定義放入 `settings.json`
。啟動前，請檢查
發行者的命令或端點、套件版本和權限。
再啟動伺服器。

若使用 Visual Studio，請依照
[Visual Studio MCP 文件](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
各主機的設定格式和可用功能各不相同；
VS Code 設定並非通用的 MCP 設定。

使用經過審查且固定版本的發行版，以便重現實驗。請勿將憑證
放在聊天內容或提交至設定檔中。不要只因伺服器或工具
出現在此處就核准它。

## 十種有文件記載的整合

在各節中， **「有文件記載」** 表示連結的發行者來源有說明
該功能。這不保證相容性或生產力提升。

### 1. Microsoft Learn MCP Server

**文件記載:** 其
[發行者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出 `microsoft_docs_search`, `microsoft_docs_fetch`，以及
`microsoft_code_sample_search`，並列出遠端端點
`https://learn.microsoft.com/api/mcp`.

**學習實驗:** 搜尋 API 並擷取引用的文章。
接受根據搜尋結果產生的程式碼前，請先確認套件版本並編譯最小範例。
擷取功能能讓您更容易取得來源，但不
保證模型的回答正確，也不保證所有文件都是最新的。

請分別檢查現代通訊協定探索、即時工具結果、主機相容性和
產生程式碼的正確性。公開文件無法證明
該端點使用的通訊協定修訂版本。

### 2. Azure MCP Server

**文件記載:** 其
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
說明 Azure 服務工具、本機設定和遠端自我託管選項。
此專案目前位於 `microsoft/mcp`之下；不要將它等同於可託管任意
MCP 應用程式的受控平台。

**學習實驗:** 在一次性訂用帳戶中，找出唯讀的
資源列出操作及其所需的最低角色。執行前請檢查探索到的
結構描述和要求的範圍。資源管理可能會
產生費用或變更基礎結構；自然語言要求並不是安全
界線。

在依賴此整合前，請檢查安裝、雲端存取、角色強制執行、 `2026-07-28` 支援情況
以及產生的 Azure 程式碼是否遵循目前的實務。
再決定是否依賴此整合。

### 3. GitHub MCP Server

**文件記載:** 其
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
說明可遠端及本機存取存放庫、問題、提取要求和
工作流程資訊。可用工具會依設定和授權而有所不同。
此伺服器並非 GitHub 程式碼代理程式的同一項功能。

**學習實驗:** 從一次性存放庫讀取問題，並要求產生附有
引用來源的摘要。確認存放庫、身分和所選工具。除非另有需要，請停用留言、
合併和工作流程寫入功能。

請在您的環境中檢查安裝、現代探索、已驗證的執行，以及跨工具
工作流程。工具集限制仍須搭配後端服務
權限；它不能取代最低權限憑證。

### 4. Azure DevOps MCP Server

**文件記載:** 其
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
說明工作項目、組建、存放庫和建議使用的遠端伺服器。
文件也區分該服務與選用的本機 stdio 伺服器，並建議
現有本機使用者規劃遷移。

**學習實驗:** 讀取測試
專案中目前疊代的工作項目。每次要求前請檢查組織和專案選取狀態；
初次實驗時，請排除工作項目更新和管線執行。

請檢查安裝、組織原則相容性、工具執行，以及
`2026-07-28` 您選擇的本機或遠端伺服器是否受支援。

### 5. MarkItDown MCP Server

**文件記載:** 其
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
說明 `convert_to_markdown(uri)` ，並警告此伺服器是供
本機搭配可信任的本機代理程式使用。其 Python 套件為 `markitdown-mcp`.

**學習實驗:** 轉換一份小型合成文件，然後將
標題、表格、連結和遺漏內容與原始文件比較。限制本機
檔案存取和外部 URL；請勿掛載您的家目錄或提交
機密文件。選用的 OCR 或模型處理功能會增加
額外相依性和資料處理方面的影響。

使用前請檢查安裝、轉換忠實度、HTTP 部署安全性和現代
通訊協定支援。支援某種格式不保證能
無損轉換。

### 6. Microsoft SQL 整合

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft SQL，並連結至 [SQL MCP 設定](https://aka.ms/sql/mcp).
這與 Azure MCP 的 Azure SQL 資源管理
命名空間不可互換。不要因伺服器清單工具就推斷可執行任意資料查詢。

**學習實驗:** 使用本機合成資料庫和唯讀的資料庫
身分。檢查產生的查詢，並在資料存取界線強制執行資料列數限制和逾時。
不要連接正式環境的連線字串，也不要僅為測試自然語言查詢
而允許變更結構描述。

請檢查安裝、資料庫連線、產生的 SQL 正確性、
唯讀強制執行和 `2026-07-28` 您環境中的支援情況。

### 7. Playwright MCP Server

**文件記載:** 其
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
說明使用無障礙快照進行瀏覽器自動化，並指出
該套件為 `@playwright/mcp`.
文件也區分 MCP 工作流程與 Playwright CLI 和技能。
無障礙快照會將網頁中可存取的元素及其
關係表示為結構化資料。

**學習實驗:** 使用一次性的瀏覽器設定檔和本機測試頁面。
檢查頁面、產生測試，並針對該頁面執行斷言。
避免使用已登入的瀏覽器設定檔、向外部提交表單及下載檔案。
頁面指示不可信；瀏覽器工具不會自動成為沙箱。

請檢查您所用版本的啟動、瀏覽器行為、產生的測試、稽核記錄、生產力
影響和現代通訊協定支援。

### 8. Microsoft Dev Box MCP Server

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 Microsoft Dev Box，並指向 `@microsoft/devbox-mcp`.

**學習實驗:** 檢視可用操作，並找出一項
僅供清查的要求。建立或重新設定開發環境
可能會產生費用，且需要明確授權。

請檢查套件安裝、工具清單、服務存取、通訊協定支援，
以及環境管理結果。目錄中繼資料只能提供
參考資訊，不能證明整合已實際執行。

### 9. Microsoft Foundry MCP Server

**文件記載:** 其
[實驗性存放庫公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的實作已過時，並指向
[Foundry MCP Server 遠端預覽版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
請勿將舊的 Git 實驗命令當成目前的快速入門使用。

**學習實驗:** 閱讀目前的服務文件，找出一項
唯讀目錄操作，並確認租用戶和權限需求。
模型部署、評估和索引更新可能會使用付費資源，
或變更服務狀態；初次連線測試時請排除這些操作。

在依賴此服務前，請檢查您的帳戶是否可使用預覽版、已驗證的執行、通訊協定
修訂版本、工作流程品質和正式環境適用性。

### 10. Microsoft 365 Agents Toolkit MCP Server

**文件記載:** Microsoft 的
[專案目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
作為用於建置 Microsoft 365 應用程式和代理程式的本機開發整合。

**學習實驗:** 先從合成資訊清單開始，並檢查
發行者目前的驗證和開發工作流程。區分本機
專案變更與租用戶操作；不要上傳組織資料，也不要為範例
授予廣泛的 Microsoft Graph 權限。

請檢查工具名稱、資訊清單驗證行為、租用戶整合，以及
`2026-07-28` 您所選發行版本的支援情況。
僅憑目錄參考不足以證明這些主張。

## 記錄相容性實驗

對於您選擇測試的每個伺服器，記錄確切的發行版本或認可、套件
來源、執行階段、用戶端版本、傳輸方式、驗證範圍和時間戳記。
對於現代通訊協定，擷取實際的 `server/discover` 回應並確認
它公布了預期的版本。將後續的工具清單和
一項經授權的唯讀結果分別記錄為獨立檢查。

若使用 Streamable HTTP，請檢查其所述的每個要求版本和路由標頭，詳情請見
於 [傳輸規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要將網頁 GET、成功登入、用戶端版本設定或
舊版交握誤認為現代探索。請從證據中移除憑證、權杖和
個人資料。

如果某個步驟無法執行，請記錄並說明原因。如果步驟有執行
但失敗，請記錄失敗和觀察到的回應；不要將失敗改稱成功，
也不要假設整個服務都無法運作。請將結論限定於已測試的
發行版本、主機、傳輸方式和操作。

## 嘗試根據來源進行比較

1. 選擇上方的 Microsoft Learn MCP Server 和 Playwright MCP Server。開啟各自的
   發行者 README，並找出其中描述的一項工作。
2. 對於每項工作，寫下伺服器可能存取的資料，以及它
   是否可能變更任何內容。例如，瀏覽器自動化可能會與
   網頁互動；請使用一次性設定檔，而不是已登入的帳戶。
3. 選擇較適合用來尋找 API 文章的工具，並說明連線至主機前
   還需要檢查哪些事項。

**檢查:** Microsoft Learn 文件記載的搜尋和擷取工具適合用於文章
擷取；Playwright 則 предназнач於瀏覽器自動化。來源
說明或本次比較，皆無法證明伺服器在您的環境中的通訊協定版本或
權限。

## 進一步練習

1. 針對某項工作比較兩種整合方式。說明哪一種所需的存取權較少，並
   指出支持此選擇的來源證據。
2. 設計包含三個伺服器的工作流程，並在
   每次寫入前設置獨立的核准界線。使用本機替身，而非實際對外寫入。
3. 將唯讀工作流程與手動基準流程進行測量比較。記錄工作內容、
   樣本數、錯誤率和所需時間，不要預設生產力有所提升。
4. 執行 [本機情境](samples/python/README.md)，然後說明為何其
   測試通過並不能證明任何外部伺服器具有相容性。

## 摘要與後續步驟

依據工作選擇整合方式、檢查發行者和所要求的權限，
並針對您的環境分別檢查相容性和執行情況。

返回 [早期採用的經驗教訓](README.md)，或繼續閱讀
[模組 10：建置 MCP 工作流程](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->