# MCP 初學者學習指南

循序經歷五個階段，從了解 MCP 到建置、保安及應用
自己的整合。請從 [主要 README](./README.md)開始，使用以下課程
地圖規劃學習，並在需要時參閱
[詞彙表](./00-Introduction/glossary.md) 了解不熟悉的術語。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
規格及連結的課程入口已於
2026 年 12 月 3 日核對。課程目標修訂版本並不保證每個
外部主機或服務均支援該版本；請遵循該課程的相容性說明。

## 選擇你的學習路徑

- **初次接觸 MCP:** 從 [了解](#stage-1-understand)開始，然後完成
  [建置](#stage-2-build), [保安](#stage-3-secure)及
  [應用](#stage-4-apply) 再選擇一個 [深入探索](#stage-5-go-further) 主題。
- **可選快速學習路徑:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **預計需時 180–345 分鐘 (約 3–6 小時)，不包括設定時間.** 此路徑
  略過建置課程；開始使用前，請先從 [第 2 階段](#stage-2-build) 補修相關課程，
  以免依賴 LLM 用戶端、主機整合或遠端傳輸。
- **已建置本機伺服器:** 請檢查「了解」和「建置」階段的里程碑，
  然後從「保安」開始。選擇一種語言即可，毋須學習所有實作方式。
- **沒有雲端存取權限:** 請完成「了解」及「建置」中的本機
  伺服器/用戶端練習。模型供應商、身分識別供應商及
  部署練習各有不同的先決條件；不要只為閱讀課程而
  配置服務。

## 開始之前

「了解」階段不需要 MCP 經驗或雲端帳戶。「建置」階段則需要熟悉
如何在一種支援的語言中編輯檔案及執行終端機指令。
使用 [開始使用](./03-GettingStarted/README.md) 以準備該語言的
執行環境、套件管理程式及編輯器。每個範例 README 都會提供其
相依項目及指令。

「 [主機](./00-Introduction/glossary.md#host) 」負責管理模型存取權及權限；
其 [用戶端](./00-Introduction/glossary.md#client) 會與
[伺服器](./00-Introduction/glossary.md#server)通訊。模型可以提出
[工具](./00-Introduction/glossary.md#tool) 呼叫，但它並不是 MCP 用戶端。
先使用本機計算機，再連接真實資料或具寫入能力的工具。

**程度說明入門技能:** 初級表示沒有 MCP 經驗；
中級表示能夠建置及檢查本機工具；高級表示除了上述能力，亦能
測試工具並說明其授權界限。

**所有時間均為規劃估算，並非實際完成時間.** 每個概念或案例研究閱讀預留
20–40 分鐘；一般實作課程預留 45–90 分鐘；高級整合預留
60–120 分鐘。例外情況會在下文列出。時間不包括執行環境安裝、下載、雲端配置，
及疑難排解。導覽索引及其他語言的解決方案
不計作額外的計時課程。
」

## 五階段學習路徑

| 階段 | 目標 | 可以做到以下事項後，即可進入下一階段…… |
| --- | --- | --- |
| [1. 了解](#stage-1-understand) | 說明協定及其界限 | 分辨主機、用戶端、伺服器、工具、資源及提示。 |
| [2. 建置](#stage-2-build) | 執行及檢查本機伺服器和用戶端 | 呼叫工具、檢查其引數和結果，並說明傳輸方式。 |
| [3. 保安](#stage-3-secure) | 分享整合前保護存取權 | 分辨驗證與授權，並拒絕未獲授權的操作。 |
| [4. 應用](#stage-4-apply) | 在實際情境中測試及使用整合 | 展示通過的測試、說明失敗原因，並解釋部署控制措施。 |
| [5. 深入探索](#stage-5-go-further) | 選擇專門方向或作出貢獻 | 完成所選分支，並記錄其假設及限制。 |

以下為每個課程指定一個 <strong>所屬階段</strong> 。資料夾編號維持不變：
學習次序並非單純按照目錄順序排列。相關範例及解決方案的
README 與其所屬的課程歸於同一階段。參考資料及
詞彙表可在任何階段重溫。

## 第 1 階段：了解

**入門要求:** 不需要 MCP 經驗。 **程度:** 初級。
請按以下次序閱讀；把詞彙表當作參考資料，而不是背誦內容。

| 次序 | 課程 | 預計時間 |
| --- | --- | --- |
| 1 | [00 導言](./00-Introduction/README.md) | 20–40 分鐘 |
| 2 | [01 核心概念](./01-CoreConcepts/README.md) | 20–40 分鐘 |
| 3 | [2026-07-28 規格](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 分鐘 |

**階段檢查:** 說明主機如何透過用戶端呼叫伺服器，並分別舉出
以下項目的例子： [資源](./00-Introduction/glossary.md#resource),
[提示](./00-Introduction/glossary.md#prompt)及工具。說明為何工具
描述不代表獲准執行該工具。然後繼續進入「建置」階段。

## 第 2 階段：建置

**入門要求:** 完成「了解」階段檢查，並配置好一種程式語言環境。
**程度:** 初級。先完成
[環境設定](./03-GettingStarted/README.md)，然後按核心次序學習。
LLM 用戶端需要按該課程所述配置供應商；
不要將認證資料放入原始碼檔案。

| 次序 | 課程 | 預計時間 |
| --- | --- | --- |
| 1 | [03.01 你的第一個伺服器](./03-GettingStarted/01-first-server/README.md) | 45–90 分鐘 |
| 2 | [03.02 用戶端](./03-GettingStarted/02-client/README.md) | 45–90 分鐘 |
| 3 | [03.03 配合 LLM 使用用戶端](./03-GettingStarted/03-llm-client/README.md) | 45–90 分鐘 |
| 4 | [03.04 VS Code 整合](./03-GettingStarted/04-vscode/README.md) | 45–90 分鐘 |
| 5 | [03.05 stdio 傳輸](./03-GettingStarted/05-stdio-server/README.md) | 45–90 分鐘 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 分鐘 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 分鐘 |
| 可選 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 分鐘 |
| 可選 | [03.12 配置 MCP 主機](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 分鐘 |
| 可選 — 需要雲端 | [03.16 甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、付費資源) | 30–45 分鐘 |

03.02 的 [完整用戶端範例](./03-GettingStarted/02-client/complete_examples.md)
屬於可選輔助教材，並非另一個計時核心步驟。

可選課程是其他主機/工具的實習，而非
所有後續課程的先決條件。請留意課程列出的編輯器及帳戶要求。
如果你沒有模型供應商帳戶，請先完成本機伺服器/用戶端
及傳輸練習，之後再回來完成 LLM 練習。

使用 Inspector 時，請使用已修補的 2.18.0 版本，並選擇現代協定。
如果你的登錄中沒有該版本，
[Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會提供連結，指向
從原始碼建置的 CLI 替代方案。請勿改用受影響的 2.17.0 版本。

**階段檢查:** 透過用戶端呼叫計算機工具，檢查結果，
並說明 [stdio](./00-Introduction/glossary.md#stdio) 與
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
如有需要，可現在練習本機檢查程序： [03.08 測試](./03-GettingStarted/08-testing/README.md)
的所屬階段是「應用」。未經驗證的範例只限本機使用；
然後繼續進入「保安」階段，再使用敏感資料或分享伺服器。

## 第 3 階段：保安

**入門要求:** 完成「建置」階段檢查。 **程度:** 實作部分為中級；
安全概覽則適合初學者。以下輔助閱讀資料
另有各自的程度說明。
在應用程式加入認證資料前，請先閱讀概覽。

| 次序 | 課程 | 預計時間 |
| --- | --- | --- |
| 1 | [02 安全概覽](./02-Security/README.md) | 20–40 分鐘 |
| 2 | [03.11 簡易驗證](./03-GettingStarted/11-simple-auth/README.md) | 60–120 分鐘 |
| 3 | [05 OAuth 授權](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 分鐘 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 分鐘 |

Entra 練習需要租用戶/應用程式配置；詳情請參閱其
README。如果你沒有相關存取權限，可先閱讀設計，而毋須配置資源。
基本驗證或獨立的
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 示範並不能取代
MCP HTTP 授權流程。

按需要閱讀以下輔助資料；全部均屬於「保安」階段。企業
檢查清單屬於可選參考資料，並非建置首個本機伺服器的先決條件。

| 閱讀資料或練習 | 程度 | 預計時間 |
| --- | --- | --- |
| [安全最佳實務](./02-Security/mcp-security-best-practices.md) | 中級至高級 | 30 分鐘 |
| [安全控制措施](./02-Security/mcp-security-controls.md) | 高級 | 40 分鐘 |
| [最佳實務速查指南](./02-Security/mcp-best-practices.md) | 中級 | 30 分鐘 |
| [Azure Content Safety 概念](./02-Security/azure-content-safety.md) | 初級至中級 | 20 分鐘 |
| [Azure Content Safety 實作](./02-Security/azure-content-safety-implementation.md) (設計參考資料) | 中級 | 20 分鐘 |
| [CIMD 與舊版 DCR 比較](./02-Security/samples/cimd-dcr-auth/README.md) | 高級 | 60–120 分鐘 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 描述
用戶端中繼資料； [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
則是已棄用的註冊替代方案。

**階段檢查:** 說明 [驗證](./00-Introduction/glossary.md#authentication)
與 [授權](./00-Introduction/glossary.md#authorization)的分別，指出
存取權杖預期供哪項服務使用，並在本機練習中示範拒絕
未獲授權的要求。OAuth 和 Entra 課程雖然存放在模組 05，仍屬於此階段。
在進行
部署課程及任何依賴身分識別的「深入探索」整合前，請重溫這些內容。

## 第 4 階段：應用

**入門要求:** 完成「保安」階段檢查。 **程度:** 中級。
返回模組 03 學習測試及部署，然後在
模組 04 應用相關技能、在模組 08 檢視可靠性，並從模組 09 選擇案例研究。
部署需要符合課程所列的平台特定先決條件，亦可能
產生費用；部署設計並不能證明環境已準備就緒。

| 次序 | 課程 | 預計時間 |
| --- | --- | --- |
| 1 | [03.08 測試](./03-GettingStarted/08-testing/README.md) | 45–90 分鐘 |
| 2 | [03.09 部署](./03-GettingStarted/09-deployment/README.md) | 60–120 分鐘 |
| 3 | [04 實作應用](./04-PracticalImplementation/README.md) | 60–120 分鐘 |
| 4 | [04 分頁](./04-PracticalImplementation/pagination/README.md) | 45–90 分鐘 |
| 可選練習 | [04 快取](./04-PracticalImplementation/caching/README.md) | 30–45 分鐘 |
| 5 | [08 最佳實務](./08-BestPractices/README.md) | 20–40 分鐘 |
| 可選練習 | [08 可靠性 sidecar](./08-BestPractices/reliability-sidecars/README.md) | 60–120 分鐘 |
| 可選練習 | [08 工具設計](./08-BestPractices/tool-design/README.md) | 60–90 分鐘 |
| 6 | [09 案例研究概覽](./09-CaseStudy/README.md) | 20–40 分鐘 |

完成核心練習後再選擇案例研究。這些是替代方案，並非要求
部署每項提及的服務：

| 案例研究 | 預計時間 |
| --- | --- |
| [旅遊代理程式](./09-CaseStudy/travelagentsample.md) | 20–40 分鐘 |
| [Azure DevOps 與 YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 分鐘 |
| [文件檢索、學習計劃及編輯器整合](./09-CaseStudy/docs-mcp/README.md) | 45–90 分鐘 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 分鐘 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 分鐘 |
| [社交媒體發佈](./09-CaseStudy/publora-social-publishing.md) | 20-40 分鐘 |

**檢查點:** 執行所選範例的檢查，說明一項預期會出現的
失敗，並指出其外部服務及權限要求。
分享前，返回「安全性」，並在設定
變更後重複進行測試。繼續進入一個「進一步探索」分支；無須完成所有分支。

## 第 5 階段：進一步探索

**入門條件:** 完成檢查點，並符合以下分支的先決條件。
選擇有助於達成目標的主題，而非按目錄順序閱讀所有進階課程
。 [進階主題索引](./05-AdvancedTopics/README.md)
及 [範例索引](./05-AdvancedTopics/samples/README.md) 會將閱讀內容與
其實作連結起來。OAuth 和 Entra 仍屬於「安全性」的指定內容。

### 擴展你的實作

**程度:** 進階。以經測試的本機伺服器作為起點。
依賴供應商的主題需要各課程
中列出的認證和資源；直接由供應商產生內容並非已棄用的 MCP Sampling 功能。
進行直接生成練習時，請選擇與 Responses API 及推理力度設定相容的
支援部署選項。請查看課程的
先決條件和費用；本機測試無須雲端帳戶。

| 課程 | 額外先決條件或重點 | 預計時間 |
| --- | --- | --- |
| [03.10 進階伺服器用法](./03-GettingStarted/10-advanced/README.md) | 工具、資源及提示 | 60-120 分鐘 |
| [03.14 詢問使用者或模型 (已移動)](./03-GettingStarted/14-sampling/README.md) | 保留供舊書籤使用；連結至 3.18 (詢問使用者) 以及 5.6 或 3.3 (詢問模型) | 5 分鐘 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | 支援 Apps 的相容主機 | 60-120 分鐘 |
| [03.16 甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (可選－需要雲端) | Azure 訂閱及配有 toolbox 的 Foundry 專案 (付費資源) | 30-45 分鐘 |
| [03.17 無狀態請求和明確控制代碼](./03-GettingStarted/17-stateless-core/README.md) | 首個伺服器/用戶端課程；Python、TypeScript 或 C# (Java 和 Rust 移植版僅涵蓋核心交換流程)；不依賴雲端 | 45-60 分鐘 |
| [03.18 多輪使用者輸入](./03-GettingStarted/18-multi-round-trip/README.md) | 無狀態請求；Python、TypeScript 或 C#；非敏感的本機輸入；Python 中的 URL 模式，以及 Java URL 模式相容用戶端 | 45-60 分鐘 |
| [03.19 訂閱和變更事件](./03-GettingStarted/19-subscriptions/README.md) | 無狀態請求和快取實驗；僅限 Python；不依賴雲端 | 30-45 分鐘 |
| [03.20 移轉一個 November 同級項目，並證明實際執行的是哪種協定](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 無狀態請求；Python 實驗，並附有 Python、TypeScript、C#、Java 和 Rust 的移轉卡；不依賴雲端 | 60-75 分鐘 |
| [05 Azure 整合](./05-AdvancedTopics/mcp-integration/README.md) | 即時作業的 Azure 設定 | 60-120 分鐘 |
| [05 多模態](./05-AdvancedTopics/mcp-multi-modality/README.md) | 所選媒體的模型/供應商支援 | 60-120 分鐘 |
| [05 OAuth 部署設計附錄](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (可選) | [本機 OAuth 課程](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 及 [案例研究](./09-CaseStudy/README.md) | 60-120 分鐘 |
| [05 明確上下文](./05-AdvancedTopics/mcp-root-contexts/README.md) | 資源 URI 和授權 | 60-120 分鐘 |
| [05 路由](./05-AdvancedTopics/mcp-routing/README.md) | 請求處理和工具結構描述 | 60-120 分鐘 |
| [05 直接呼叫模型](./05-AdvancedTopics/mcp-sampling/README.md) | 明確的模型供應商設定、費用上限及同意 | 60-120 分鐘 |
| [05 擴展](./05-AdvancedTopics/mcp-scaling/README.md) | 應用可靠性和部署課程 | 60-120 分鐘 |
| [05 強化安全性](./05-AdvancedTopics/mcp-security/README.md) | 先重溫「安全性」 | 60-120 分鐘 |
| [05 網頁搜尋工具範例](./05-AdvancedTopics/web-search-mcp/README.md) | 即時搜尋所需的 SerpAPI 認證 | 60-120 分鐘 |
| [05 即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 可串流的 HTTP 和取消 | 60-120 分鐘 |
| [05 即時搜尋](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 搜尋工作流程和結果處理 | 60-120 分鐘 |
| [05 Foundry 代理整合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 即時整合所需的 Foundry 設定 | 60-120 分鐘 |
| [05 上下文工程](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明確上下文和工具結果 | 60-120 分鐘 |
| [05 自訂傳輸](./05-AdvancedTopics/mcp-transport/README.md) | 標準傳輸和 JSON-RPC | 60-120 分鐘 |
| [05 協定功能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 探索、元資料和錯誤 | 60-120 分鐘 |
| [05 對抗式多代理推理](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 代理協調和受限工具存取 | 60-120 分鐘 |
| [05.18 使用 Foundry Toolbox 的託管代理](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (可選－需要雲端) | 課程 03.16；Azure 訂閱、配有 toolbox 的 Foundry 專案，以及已部署的模型 (付費資源)；僅限 Python 或 .NET | 60-90 分鐘 |
| [05.19 Beta 擴充功能：Skills、Server Cards 和 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選修) | 協定功能；僅限 Python；本機輪詢模式 Events 測試裝置 | 45-60 分鐘 |
| [05.20 Tasks 擴充功能：傳回工作，而非承諾](./05-AdvancedTopics/mcp-tasks/README.md) | 協定功能；Python 或 C#；本機工作儲存區 | 60-75 分鐘 |
| [05.21 閘道政策：授權閘道實際轉發的請求](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 無狀態請求和 OAuth 基礎知識；Python 或 TypeScript；本機簽發者；可選的 APIM 政策不會套用 | 75-90 分鐘 |
| [05.22 企業驗證：這個權杖由誰簽發，又是發給誰的？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 基礎知識和 [安全性課程](./02-Security/README.md)；Python 或 TypeScript；僅限本機簽發者，不使用 Entra 或 Okta 租戶 | 60-90 分鐘 |

### 向社群學習

**程度:** 中級。帶上一個具體問題或小型改動來討論。
先閱讀 06，再閱讀 07；將伺服器指南作為參考，而非視為對
其中所有整合方案的認可。

| 課程 | 預計時間 |
| --- | --- |
| [06 社群貢獻](./06-CommunityContributions/README.md) | 20-40 分鐘 |
| [06 探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 分鐘 |
| [07 早期採用的經驗](./07-LessonsfromEarlyAdoption/README.md) | 20-40 分鐘 |
| [07 Microsoft MCP 伺服器指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 分鐘 |

### 建構完整工作流程

**程度:** 中級。請遵循
[模組 10 的先決條件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
以準備 Python、Git、編輯器及所選瀏覽器/模型練習。
依次完成以下實驗：

| 實驗 | 預計時間 |
| --- | --- |
| [10.1 探索模型和代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 分鐘 |
| [10.2 連接瀏覽器代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 分鐘 |
| [10.3 建構天氣伺服器](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 分鐘 |
| [10.4 自動化開發工作流程](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 分鐘 |

### 新增資料庫擷取

**程度:** 進階。使用
[資料庫和 RAG 實驗概覽](./11-MCPServerHandsOnLabs/README.md)
選擇離線練習或已設定的 PostgreSQL/Azure 工作。
學習 [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
和 [embeddings](./00-Introduction/glossary.md#embedding) 等應用程式概念，
而非額外的 MCP 基本元素。依次完成各項實驗；它們會逐步建構同一個應用程式。

| 實驗 | 預計時間 |
| --- | --- |
| [11.00 簡介](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 分鐘 |
| [11.01 架構](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 分鐘 |
| [11.02 安全性](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 分鐘 |
| [11.03 設定](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 分鐘 |
| [11.04 資料庫](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 分鐘 |
| [11.05 MCP 伺服器](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 分鐘 |
| [11.06 工具](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 分鐘 |
| [11.07 語意搜尋](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 分鐘 |
| [11.08 測試](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 分鐘 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 分鐘 |
| [11.10 部署](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 分鐘 |
| [11.10 選修：兩個實際副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 分鐘 |
| [11.11 監察](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 分鐘 |
| [11.12 最佳做法](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 分鐘 |

### 探索其他主機

**程度:** 中級。使用
[工具概覽](./12-tooling/README.md) 並在連接伺服器前，查看主機支援的
協定修訂版本和權限模型。

| 課程 | 預計時間 |
| --- | --- |
| [12.01 GitHub Copilot 應用程式中的 MCP](./12-tooling/01-copilot-app/README.md) | 45-90 分鐘 |

**檢查點:** 說明所選分支帶來的新增內容，並在有提供時重現其本機
練習，同時區分本機測試裝置和即時供應商的
行為。每當更改傳輸、
認證、資料存取或副作用時，請返回「測試」和「安全性」。

## 持續學習

使用 [詞彙表](./00-Introduction/glossary.md) 查閱定義，
[官方 MCP 文件](https://modelcontextprotocol.io/) 了解協定
指引，並透過 [MCP GitHub 組織](https://github.com/modelcontextprotocol)
了解 SDK 和規格的開發。

如要提交小型改進，請遵循
[社群貢獻](./06-CommunityContributions/README.md).
課程包括特定語言的範例、原始碼示意，以及
自動生成的翻譯；請以英文課程及其範例
README 作為修改原始碼的起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->