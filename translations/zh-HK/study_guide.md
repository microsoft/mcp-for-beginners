# MCP 初學者學習指南

循序經歷五個階段，從了解 MCP 到建置、保護及應用
自己的整合。從 [主要 README](./README.md)開始，使用以下課程
地圖規劃學習，並將
[詞彙表](./00-Introduction/glossary.md) 放在手邊，以便查閱不熟悉的術語。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
規格和連結的課程起點已於
2026 年 12 月 3 日核對。課程的目標修訂版本並不保證每個
外部主機或服務都支援該版本；請遵循該課程的相容性說明。

## 選擇你的學習路徑

- **MCP 新手:** 從 [了解](#stage-1-understand)開始，然後完成
  [建置](#stage-2-build), [保護](#stage-3-secure)及
  [應用](#stage-4-apply) 再選擇一個 [深入探索](#stage-5-go-further) 主題。
- **可選快速路徑:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **預計需時 180–345 分鐘 (約 3–6 小時)，不包括設定時間.** 此路徑
  略過建置課程；你可以在 [第 2 階段](#stage-2-build) 重溫，然後再
  使用 LLM 用戶端、主機整合或遠端傳輸。
- **已建置本機伺服器:** 查看了解和建置階段的里程碑，
  然後從保護開始。選擇一種語言即可，無須嘗試每種實作。
- **沒有雲端存取權限，想先探索:** 完成了解階段，以及建置階段的本機
  伺服器/用戶端練習。模型提供者、身分識別提供者和
  部署練習各有不同的先決條件；不要只為了閱讀課程
  而佈建服務。

## 開始之前

了解階段無須 MCP 經驗或雲端帳戶。要進行建置，請熟悉如何
在一種支援的語言中編輯檔案及執行終端機指令。
使用 [開始使用](./03-GettingStarted/README.md) 來準備該語言的
執行環境、套件管理工具和編輯器。每個範例 README 都會列出自己的
相依項目和指令。

「 [主機](./00-Introduction/glossary.md#host) 負責管理模型存取權和權限；
其 [用戶端](./00-Introduction/glossary.md#client) 會與
[伺服器](./00-Introduction/glossary.md#server)通訊。模型可以提出
[工具](./00-Introduction/glossary.md#tool) 呼叫，但它本身並不是 MCP 用戶端。
先使用本機計算機，再連接真實資料或具有寫入能力的工具。

**等級說明入門技能:** 初級表示沒有 MCP 經驗；
中級表示你可以建置及檢查本機工具；高級表示你
亦可以測試工具，並說明其授權界線。

**所有時間均為規劃估算，並非實測完成時間.** 每個概念或個案研究閱讀預留
20–40 分鐘，一般動手實作課程預留 45–90 分鐘，高級整合預留
60–120 分鐘。以下會列出例外情況。時間不包括執行環境安裝、下載、雲端佈建
及疑難排解。導覽索引和其他語言的解決方案
不屬於額外計時課程。
」

## 五階段學習路徑

| 階段 | 目標 | 能夠做到以下各項後即可繼續… |
| --- | --- | --- |
| [1. 了解](#stage-1-understand) | 說明通訊協定及其界線 | 分辨主機、用戶端、伺服器、工具、資源和提示。 |
| [2. 建置](#stage-2-build) | 執行及檢查本機伺服器和用戶端 | 呼叫工具、檢查其引數和結果，並說明傳輸方式。 |
| [3. 保護](#stage-3-secure) | 分享整合之前先保護存取權 | 分辨驗證和授權，並拒絕未獲授權的操作。 |
| [4. 應用](#stage-4-apply) | 在真實情境中測試及使用整合 | 展示通過的測試、說明故障原因，並解釋部署控制措施的理據。 |
| [5. 深入探索](#stage-5-go-further) | 選擇專攻範疇或作出貢獻 | 完成所選分支，並記錄其假設和限制。 |

以下每課都只設一個 <strong>主要所屬階段</strong> 。資料夾編號保持不變：
學習次序並非單純按照目錄次序。輔助範例和解決方案
README 歸入其所屬主課程的同一階段。你可以在任何階段重溫參考資料和
詞彙表。

## 第 1 階段：了解

**入門要求:** 無 MCP 經驗。 **程度:** 初級。
按以下次序閱讀；請把詞彙表當作參考，而非背誦內容。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [00 Introduction](./00-Introduction/README.md) | 20–40 分鐘 |
| 2 | [01 Core concepts](./01-CoreConcepts/README.md) | 20–40 分鐘 |
| 3 | [2026-07-28 規格](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 分鐘 |

**檢查點:** 說明主機如何使用用戶端呼叫伺服器，並各舉一個
以下項目的例子： [資源](./00-Introduction/glossary.md#resource),
[提示](./00-Introduction/glossary.md#prompt)和工具。解釋為何工具
描述並不代表獲得執行工具的權限。然後繼續建置階段。

## 第 2 階段：建置

**入門要求:** 通過了解階段檢查點，並已設定一個程式設計環境。
**程度:** 初級。先完成
[環境設定](./03-GettingStarted/README.md)，然後按核心次序進行。
LLM 用戶端需要按照該課程所述設定提供者；
不要將憑證放進原始程式檔。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [03.01 Your first server](./03-GettingStarted/01-first-server/README.md) | 45–90 分鐘 |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45–90 分鐘 |
| 3 | [03.03 Client with an LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 分鐘 |
| 4 | [03.04 VS Code integration](./03-GettingStarted/04-vscode/README.md) | 45–90 分鐘 |
| 5 | [03.05 stdio transport](./03-GettingStarted/05-stdio-server/README.md) | 45–90 分鐘 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 分鐘 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 分鐘 |
| 可選 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 分鐘 |
| 可選 | [03.12 Configure MCP hosts](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 分鐘 |
| 可選－需要雲端 | [03.16 What is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、付費資源) | 30–45 分鐘 |

至於 03.02， [完整用戶端範例](./03-GettingStarted/02-client/complete_examples.md)
屬於可選的輔助資料，並非另一個計時核心步驟。

可選課程是其他主機/工具實作練習，並非所有後續課程的先決條件
。請按照課程列出的編輯器和帳戶要求操作。
如果你沒有模型提供者帳戶，請先完成本機伺服器、/用戶端
及傳輸練習，之後再回來完成 LLM 練習。

使用 Inspector 時，請採用已修補的 2.18.0 版本，並選擇現代通訊協定。
如果你的套件登錄檔沒有該版本，
[Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會連結至
從原始碼建置的 CLI 替代方案。不要改用受影響的 2.17.0 版本。

**檢查點:** 透過用戶端呼叫計算機、檢查結果，並說明
以下兩者的差異： [stdio](./00-Introduction/glossary.md#stdio) 與
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
如有需要，現在可先練習 [03.08 Testing](./03-GettingStarted/08-testing/README.md)
的本機檢查；該課程主要屬於應用階段。未經驗證的範例請只在本機使用，
然後先繼續保護階段，再使用敏感資料或分享伺服器。

## 第 3 階段：保護

**入門要求:** 通過建置階段檢查點。 **程度:** 動手實作屬中級；
初學者亦可閱讀安全概覽。以下亦會列出輔助閱讀資料
本身的程度。
在應用程式加入憑證之前，請先閱讀概覽。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [02 Security overview](./02-Security/README.md) | 20–40 分鐘 |
| 2 | [03.11 Simple authentication](./03-GettingStarted/11-simple-auth/README.md) | 60–120 分鐘 |
| 3 | [05 OAuth authorization](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 分鐘 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 分鐘 |

Entra 練習需要租用戶/應用程式設定，詳情請參閱其
README。如果你沒有相關存取權限，可以只閱讀設計內容而不進行佈建。
基本驗證或獨立的
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 示範不能取代
MCP HTTP 授權流程。

按需要閱讀以下輔助資料；全部均屬保護階段。企業
檢查清單屬可選參考資料，並非建立首個本機伺服器的先決條件。

| 閱讀資料或練習 | 程度 | 預計需時 |
| --- | --- | --- |
| [Security best practices](./02-Security/mcp-security-best-practices.md) | 中級至高級 | 30 分鐘 |
| [Security controls](./02-Security/mcp-security-controls.md) | 高級 | 40 分鐘 |
| [Best-practices quick reference](./02-Security/mcp-best-practices.md) | 中級 | 30 分鐘 |
| [Azure Content Safety concepts](./02-Security/azure-content-safety.md) | 初級至中級 | 20 分鐘 |
| [Azure Content Safety implementation](./02-Security/azure-content-safety-implementation.md) (設計參考資料) | 中級 | 20 分鐘 |
| [CIMD and legacy DCR comparison](./02-Security/samples/cimd-dcr-auth/README.md) | 高級 | 60–120 分鐘 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 用於描述
用戶端中繼資料； [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
則是已淘汰的註冊替代方案。

**檢查點:** 說明 [驗證](./00-Introduction/glossary.md#authentication)
與 [授權](./00-Introduction/glossary.md#authorization)的分別，指出
存取權杖是供哪項服務使用，並在本機練習中示範如何拒絕
未獲授權的要求。OAuth 和 Entra 課程雖然存放於模組 05，仍屬於
此階段。開始部署課程，以及任何依賴身分識別的深入探索整合之前，
請重溫這些課程。

## 第 4 階段：應用

**入門要求:** 通過保護階段檢查點。 **程度:** 中級。
返回模組 03 學習測試和部署，然後在
模組 04 實踐這些技能、在 08 檢視可靠性，再從 09 選擇個案研究。
部署需要符合課程中列出的特定平台先決條件，亦可能產生費用；
部署設計並不能證明環境已準備就緒。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [03.08 Testing](./03-GettingStarted/08-testing/README.md) | 45–90 分鐘 |
| 2 | [03.09 Deployment](./03-GettingStarted/09-deployment/README.md) | 60–120 分鐘 |
| 3 | [04 Practical implementation](./04-PracticalImplementation/README.md) | 60–120 分鐘 |
| 4 | [04 Pagination](./04-PracticalImplementation/pagination/README.md) | 45–90 分鐘 |
| 可選練習 | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30–45 分鐘 |
| 5 | [08 Best practices](./08-BestPractices/README.md) | 20–40 分鐘 |
| 可選練習 | [08 Reliability sidecars](./08-BestPractices/reliability-sidecars/README.md) | 60–120 分鐘 |
| 可選練習 | [08 Tool design](./08-BestPractices/tool-design/README.md) | 60–90 分鐘 |
| 6 | [09 Case-study overview](./09-CaseStudy/README.md) | 20–40 分鐘 |

完成核心練習後再選擇個案研究。這些是不同的選項，並非要求你
部署所有提及的服務：

| 個案研究 | 預計需時 |
| --- | --- |
| [Travel agents](./09-CaseStudy/travelagentsample.md) | 20–40 分鐘 |
| [Azure DevOps and YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 分鐘 |
| [文件檢索、學習計劃及編輯器整合](./09-CaseStudy/docs-mcp/README.md) | 45–90 分鐘 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 分鐘 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 分鐘 |
| [社交媒體發佈](./09-CaseStudy/publora-social-publishing.md) | 20–40 分鐘 |

**檢查點:** 為你選擇的範例執行檢查，解釋一項預期會出現的
失敗，並指出它對外部服務及權限的要求。
分享前，請返回 Secure，並在設定
變更後重新執行 Testing。繼續完成一個 Go further 分支；無須完成所有分支。

## 階段 5：深入探索

**入門要求:** 完成檢查點，並符合以下分支的先決條件。
選擇能配合你目標的主題，而非按目錄順序閱讀所有進階課程
。 [進階主題索引](./05-AdvancedTopics/README.md)
及 [範例索引](./05-AdvancedTopics/samples/README.md) 會將閱讀內容連結至
相關實作。OAuth 和 Entra 仍列於 Secure 部分。

### 擴展你的實作

**程度:** 進階。以已測試的本機伺服器作為起點。
需要使用服務提供者的主題，須具備各課程列明的憑證及資源；
直接由服務提供者生成並非已棄用的 MCP Sampling 功能。
直接生成練習請選擇與 Responses API 及推理力度設定相容的
支援部署。請查看課程的
先決條件及費用；本機測試無須雲端帳戶。

| 課程 | 額外先決條件或重點 | 預計時間 |
| --- | --- | --- |
| [03.10 進階伺服器用法](./03-GettingStarted/10-advanced/README.md) | 工具、資源及提示 | 60–120 分鐘 |
| [03.14 詢問使用者或模型 (已移動)](./03-GettingStarted/14-sampling/README.md) | 保留供舊書籤使用；連結至 3.18 (詢問使用者) 及 5.6 或 3.3 (詢問模型) | 5 分鐘 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | 支援 Apps 的相容主機 | 60–120 分鐘 |
| [03.16 什麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (選修 – 需要雲端) | Azure 訂用帳戶，以及已設定 toolbox 的 Foundry 專案 (付費資源) | 30–45 分鐘 |
| [03.17 無狀態請求及明確控制代碼](./03-GettingStarted/17-stateless-core/README.md) | 首個伺服器/及用戶端課程；Python、TypeScript 或 C# (Java 和 Rust 移植版只涵蓋核心交換流程)；無須依賴雲端 | 45–60 分鐘 |
| [03.18 多輪往返使用者輸入](./03-GettingStarted/18-multi-round-trip/README.md) | 無狀態請求；Python、TypeScript 或 C#；非敏感的本機輸入；Python 的 URL 模式，以及具備 Java URL 模式功能對等性的用戶端 | 45–60 分鐘 |
| [03.19 訂閱及變更事件](./03-GettingStarted/19-subscriptions/README.md) | 無狀態請求及快取實驗；僅限 Python；無須依賴雲端 | 30–45 分鐘 |
| [03.20 遷移 November 同儕項目，並證明實際使用的協定](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 無狀態請求；Python 實驗，以及適用於 Python、TypeScript、C#、Java 和 Rust 的遷移卡；無須依賴雲端 | 60–75 分鐘 |
| [05 Azure 整合](./05-AdvancedTopics/mcp-integration/README.md) | 適用於實際操作的 Azure 設定 | 60–120 分鐘 |
| [05 多模態](./05-AdvancedTopics/mcp-multi-modality/README.md) | 模型/服務提供者對所選媒體的支援 | 60–120 分鐘 |
| [05 OAuth 部署設計附錄](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (選修) | [本機 OAuth 課程](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 及 [案例研究](./09-CaseStudy/README.md) | 60–120 分鐘 |
| [05 明確內容](./05-AdvancedTopics/mcp-root-contexts/README.md) | 資源 URI 及授權 | 60–120 分鐘 |
| [05 路由](./05-AdvancedTopics/mcp-routing/README.md) | 請求處理及工具結構描述 | 60–120 分鐘 |
| [05 直接呼叫模型](./05-AdvancedTopics/mcp-sampling/README.md) | 明確的模型服務提供者設定、成本上限及同意 | 60–120 分鐘 |
| [05 擴展](./05-AdvancedTopics/mcp-scaling/README.md) | 應用可靠性及部署課程 | 60–120 分鐘 |
| [05 強化安全性](./05-AdvancedTopics/mcp-security/README.md) | 先重新溫習 Secure | 60–120 分鐘 |
| [05 網頁搜尋工具範例](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI 憑證，用於即時搜尋 | 60–120 分鐘 |
| [05 即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 可串流 HTTP 及取消 | 60–120 分鐘 |
| [05 即時搜尋](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 搜尋工作流程及結果處理 | 60–120 分鐘 |
| [05 Foundry 代理程式整合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 用於即時整合的 Foundry 設定 | 60–120 分鐘 |
| [05 內容工程](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明確內容及工具結果 | 60–120 分鐘 |
| [05 自訂傳輸](./05-AdvancedTopics/mcp-transport/README.md) | 標準傳輸及 JSON-RPC | 60–120 分鐘 |
| [05 協定功能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 探索、metadata 及錯誤 | 60–120 分鐘 |
| [05 對抗式多代理程式推理](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 代理程式協調及有限制的工具存取 | 60–120 分鐘 |
| [05.18 使用 Foundry Toolbox 的代管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (選修 – 需要雲端) | 課程 03.16；Azure 訂用帳戶、已設定 toolbox 的 Foundry 專案，以及已部署模型 (付費資源)；僅限 Python 或 .NET | 60–90 分鐘 |
| [05.19 Beta 擴充功能：Skills、Server Cards 及 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選修) | 協定功能；僅限 Python；本機輪詢模式 Events 測試裝置 | 45–60 分鐘 |
| [05.20 Tasks 擴充功能：傳回工作，而非承諾](./05-AdvancedTopics/mcp-tasks/README.md) | 協定功能；Python 或 C#；本機工作儲存區 | 60–75 分鐘 |
| [05.21 閘道政策：授權閘道實際轉送的請求](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 無狀態請求及 OAuth 基礎知識；Python 或 TypeScript；本機簽發者；選用的 APIM 政策不會套用 | 75–90 分鐘 |
| [05.22 企業驗證：此 Token 由誰簽發，對象又是誰？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 基礎知識及 [安全性課程](./02-Security/README.md)；Python 或 TypeScript；僅限本機簽發者，不使用 Entra 或 Okta 租用戶 | 60–90 分鐘 |

### 向社群學習

**程度:** 中級。準備一個具體問題或小型變更以供討論。
先閱讀 06，再讀 07；請將伺服器指南作為參考，而非視為對
所有列出整合的背書。

| 課程 | 預計時間 |
| --- | --- |
| [06 社群貢獻](./06-CommunityContributions/README.md) | 20–40 分鐘 |
| [06 探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 分鐘 |
| [07 早期採用經驗](./07-LessonsfromEarlyAdoption/README.md) | 20–40 分鐘 |
| [07 Microsoft MCP 伺服器指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 分鐘 |

### 建立完整工作流程

**程度:** 中級。請按照
[模組 10 的先決條件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
準備 Python、Git、編輯器及所選瀏覽器/模型練習。
請依次完成以下實驗：

| 實驗 | 預計時間 |
| --- | --- |
| [10.1 探索模型及代理程式](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 分鐘 |
| [10.2 連接瀏覽器代理程式](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 分鐘 |
| [10.3 建立天氣伺服器](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 分鐘 |
| [10.4 自動化開發工作流程](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 分鐘 |

### 新增資料庫檢索

**程度:** 進階。請使用
[資料庫及 RAG 實驗概覽](./11-MCPServerHandsOnLabs/README.md)
選擇離線練習或已設定的 PostgreSQL/Azure 工作。
學習 [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
及 [embeddings](./00-Introduction/glossary.md#embedding) 作為應用程式概念，
而非額外的 MCP 原語。請依次完成實驗；它們會逐步建立一個應用程式。

| 實驗 | 預計時間 |
| --- | --- |
| [11.00 簡介](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 分鐘 |
| [11.01 架構](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 分鐘 |
| [11.02 安全性](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 分鐘 |
| [11.03 設定](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 分鐘 |
| [11.04 資料庫](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 分鐘 |
| [11.05 MCP 伺服器](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 分鐘 |
| [11.06 工具](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 分鐘 |
| [11.07 語意搜尋](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 分鐘 |
| [11.08 測試](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 分鐘 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 分鐘 |
| [11.10 部署](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 分鐘 |
| [11.10 選修：兩個真實副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 分鐘 |
| [11.11 監視](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 分鐘 |
| [11.12 最佳做法](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 分鐘 |

### 探索其他主機

**程度:** 中級。請參閱
[工具概覽](./12-tooling/README.md) 並在連接伺服器前，查看主機支援的
協定修訂版本及權限模型。

| 課程 | 預計時間 |
| --- | --- |
| [12.01 GitHub Copilot 應用程式中的 MCP](./12-tooling/01-copilot-app/README.md) | 45–90 分鐘 |

**檢查點:** 解釋所選分支新增的內容，並在有提供時重現其本機
練習，並區分本機測試裝置與即時服務提供者的
行為。每當變更傳輸方式、憑證、資料存取
或副作用時，請返回 Testing 和 Secure。

## 繼續學習

使用 [詞彙表](./00-Introduction/glossary.md) 查閱定義，
[官方 MCP 文件](https://modelcontextprotocol.io/) 了解協定
指引，並前往 [MCP GitHub 組織](https://github.com/modelcontextprotocol)
了解 SDK 及規格的開發工作。

如要提交小型改進，請按照
[社群貢獻](./06-CommunityContributions/README.md).
課程包括特定語言的範例、原始碼插圖及
自動生成的翻譯；請以英文課程及其範例
README 作為修改原始碼的起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->