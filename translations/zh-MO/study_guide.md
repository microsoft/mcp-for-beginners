# MCP 初學者研習指南

按照五個階段，從了解 MCP 到建置、保護及應用
自己的整合。請從 [主 README](./README.md)開始，使用下方的課程
路線圖規劃學習，並在附近查看
[詞彙表](./00-Introduction/glossary.md) 以了解不熟悉的術語。

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
規範及連結的課程入口已於
2026 年 12 月 3 日核對。課程所針對的修訂版本，不保證每個
外部主機或服務都支援該版本；請參閱該課程的相容性說明。

## 選擇你的學習路徑

- **MCP 初學者:** 從 [了解](#stage-1-understand)開始，然後完成
  [建置](#stage-2-build), [保護](#stage-3-secure)及
  [應用](#stage-4-apply) 再選擇一個 [深入探索](#stage-5-go-further) 主題。
- **可選的快速學習路徑:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **預計需時 180–345 分鐘 (約 3–6 小時)不包括設定時間.** 這條路徑
  略過建置階段的課程；開始 [第 2 階段](#stage-2-build) 之前，
  請勿依賴 LLM 用戶端、主機整合或遠端傳輸。
- **已建置本機伺服器:** 檢查「了解」及「建置」階段的里程碑，
  然後從「保護」階段開始。選擇一種語言即可，毋須完成所有實作。
- **無法使用雲端服務:** 請完成「了解」階段，以及「建置」階段中的本機
  伺服器/用戶端練習。模型提供者、身分識別提供者及
  部署練習各有不同的先決條件；毋須為了閱讀課程內容而
  配置服務。

## 開始之前

「了解」階段不需要 MCP 經驗或雲端帳戶。「建置」階段則需要熟悉
如何在一種支援的語言中編輯檔案及執行終端機指令。
使用 [開始使用](./03-GettingStarted/README.md) 以準備該語言的
執行環境、套件管理程式及編輯器。每個範例 README 都會列出所需的
相依項目及指令。

「 [主機](./00-Introduction/glossary.md#host) 會管理模型存取權及權限；其
用戶端 [會與](./00-Introduction/glossary.md#client) 伺服器
[通訊。模型可以建議呼叫](./00-Introduction/glossary.md#server)工具
[，但它並不是 MCP 用戶端。](./00-Introduction/glossary.md#tool) 在連接真實資料或可寫入資料的工具之前，請先使用本機計算機。
先以本機計算機開始，再連接真實資料或可寫入資料的工具。

**技能程度說明入門要求:** 初級表示沒有 MCP 經驗；
中級表示能建置及檢查本機工具；高級表示還能測試工具，並說明其授權界線。
並說明其授權界線。

**所有時間均為規劃估算，並非實際完成時間.** 預留
20–40 分鐘閱讀概念或個案研究、45–90 分鐘完成一般實作課程，以及
60–120 分鐘完成進階整合。例外情況如下所示。時間不包括
執行環境安裝、下載、雲端配置及疑難排解。導覽索引及其他語言的解決方案
不會另行計入課程時間。
不會另行計入課程時間。

## 五階段學習路徑

| 階段 | 目標 | 具備以下能力後即可進入下一階段…… |
| --- | --- | --- |
| [1. 了解](#stage-1-understand) | 說明通訊協定及其界線 | 分辨主機、用戶端、伺服器、工具、資源及提示。 |
| [2. 建置](#stage-2-build) | 執行及檢查本機伺服器與用戶端 | 呼叫工具、檢查其引數及結果，並說明傳輸方式。 |
| [3. 保護](#stage-3-secure) | 分享整合之前先保護存取權 | 分辨驗證與授權，並拒絕未獲授權的操作。 |
| [4. 應用](#stage-4-apply) | 在實際情境中測試及使用整合 | 展示通過的測試、說明失敗原因，並證明部署控制措施合理。 |
| [5. 深入探索](#stage-5-go-further) | 選擇專門方向或作出貢獻 | 完成選定的分支課程，並記錄其假設及限制。 |

每個課程在下方均有一個 <strong>所屬階段</strong> 。資料夾編號維持不變：
學習次序不單純按照目錄排列。輔助範例及解決方案
README 與其所屬的父課程屬於同一階段。參考資料及
詞彙表可在任何階段重溫。

## 第 1 階段：了解

**入門要求:** 沒有 MCP 經驗。 **程度:** 初級。
請依照此順序閱讀；將詞彙表作為參考資料，而非背誦內容。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [00 簡介](./00-Introduction/README.md) | 20–40 分鐘 |
| 2 | [01 核心概念](./01-CoreConcepts/README.md) | 20–40 分鐘 |
| 3 | [2026-07-28 規範](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 分鐘 |

**檢核點:** 說明主機如何透過用戶端呼叫伺服器，並分別舉出
一個 [資源](./00-Introduction/glossary.md#resource),
[提示](./00-Introduction/glossary.md#prompt)及工具的例子。說明為何工具
的描述並不代表獲准執行該工具。然後繼續進入「建置」階段。

## 第 2 階段：建置

**入門要求:** 通過「了解」階段的檢核點，並設定好一個程式設計環境。
**程度:** 初級。先完成
[環境設定](./03-GettingStarted/README.md)，然後依照核心課程順序進行。
LLM 用戶端需要按照該課程所述設定提供者；
請勿將憑證放入原始碼檔案。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [03.01 第一個伺服器](./03-GettingStarted/01-first-server/README.md) | 45–90 分鐘 |
| 2 | [03.02 用戶端](./03-GettingStarted/02-client/README.md) | 45–90 分鐘 |
| 3 | [03.03 使用 LLM 的用戶端](./03-GettingStarted/03-llm-client/README.md) | 45–90 分鐘 |
| 4 | [03.04 VS Code 整合](./03-GettingStarted/04-vscode/README.md) | 45–90 分鐘 |
| 5 | [03.05 stdio 傳輸](./03-GettingStarted/05-stdio-server/README.md) | 45–90 分鐘 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 分鐘 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 分鐘 |
| 可選 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 分鐘 |
| 可選 | [03.12 設定 MCP 主機](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 分鐘 |
| 可選－需要雲端 | [03.16 甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure 付費資源) | 30–45 分鐘 |

至於 03.02， [完整的用戶端範例](./03-GettingStarted/02-client/complete_examples.md)
屬於可選的輔助材料，並非額外的計時核心步驟。

可選課程是其他主機/工具練習，並非
所有後續課程的先決條件。請留意課程列出的編輯器及帳戶要求。
如果你沒有模型提供者帳戶，請先完成本機伺服器、/用戶端
及傳輸部分，稍後再回來進行 LLM 練習。

使用 Inspector 時，請使用已修補的 2.18.0 版本，並選取新版通訊協定。
如果你的套件登錄中沒有該版本，
[Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會連結至一個
以原始碼建置的 CLI 替代方案。請勿改用受影響的 2.17.0 版本。

**檢核點:** 透過用戶端呼叫計算機、檢查結果，並說明
stdio [與](./00-Introduction/glossary.md#stdio) Streamable HTTP
[的分別。](./00-Introduction/glossary.md#streamable-http).
如有需要，現在可練習本機檢查：請參閱 [03.08 測試](./03-GettingStarted/08-testing/README.md)
；其所屬階段為「應用」。未經驗證的範例請只在本機使用，
然後繼續進入「保護」階段，再使用敏感資料或分享伺服器。

## 第 3 階段：保護

**入門要求:** 通過「建置」階段的檢核點。 **程度:** 實作部分為中級；
安全性概覽適合初學者。輔助閱讀材料
的程度會在下方各自列出。
在為應用程式加入憑證之前，請先閱讀概覽。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [02 安全性概覽](./02-Security/README.md) | 20–40 分鐘 |
| 2 | [03.11 簡易驗證](./03-GettingStarted/11-simple-auth/README.md) | 60–120 分鐘 |
| 3 | [05 OAuth 授權](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 分鐘 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 分鐘 |

Entra 練習需要先設定租用戶/應用程式；設定方法載於其
README。如果你沒有相關存取權，亦可只閱讀設計內容，而不配置服務。
基本驗證或獨立的
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 示範並不能取代
MCP HTTP 授權流程。

按需要閱讀以下輔助資料；全部均屬於「保護」階段。企業
檢查清單屬可選參考資料，並非首次建置本機伺服器的先決條件。

| 閱讀材料或練習 | 程度 | 預計需時 |
| --- | --- | --- |
| [安全性最佳做法](./02-Security/mcp-security-best-practices.md) | 中級至高級 | 30 分鐘 |
| [安全控制措施](./02-Security/mcp-security-controls.md) | 高級 | 40 分鐘 |
| [最佳做法速查參考](./02-Security/mcp-best-practices.md) | 中級 | 30 分鐘 |
| [Azure Content Safety 概念](./02-Security/azure-content-safety.md) | 初級至中級 | 20 分鐘 |
| [Azure Content Safety 實作](./02-Security/azure-content-safety-implementation.md) (設計參考) | 中級 | 20 分鐘 |
| [CIMD 與舊版 DCR 比較](./02-Security/samples/cimd-dcr-auth/README.md) | 高級 | 60–120 分鐘 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 說明
用戶端中繼資料； [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
則是已棄用的註冊替代方案。

**檢核點:** 說明 [驗證](./00-Introduction/glossary.md#authentication)
與 [授權](./00-Introduction/glossary.md#authorization)的分別，指出
存取權杖的預定服務對象，並在本機練習中示範如何拒絕
未獲授權的要求。OAuth 及 Entra 課程雖然儲存在模組 05，仍屬於
此階段。請在部署課程及任何依賴身分識別的「深入探索」整合之前
重溫這些課程。

## 第 4 階段：應用

**入門要求:** 通過「保護」階段的檢核點。 **程度:** 中級。
返回模組 03 進行測試及部署，然後在
模組 04 應用這些技能、在 08 檢視可靠性，並從 09 選擇個案研究。
部署需要符合課程所列的平台特定先決條件，亦可能
產生費用；部署設計並不能證明環境已準備就緒。

| 次序 | 課程 | 預計需時 |
| --- | --- | --- |
| 1 | [03.08 測試](./03-GettingStarted/08-testing/README.md) | 45–90 分鐘 |
| 2 | [03.09 部署](./03-GettingStarted/09-deployment/README.md) | 60–120 分鐘 |
| 3 | [04 實作](./04-PracticalImplementation/README.md) | 60–120 分鐘 |
| 4 | [04 分頁](./04-PracticalImplementation/pagination/README.md) | 45–90 分鐘 |
| 可選練習 | [04 快取](./04-PracticalImplementation/caching/README.md) | 30–45 分鐘 |
| 5 | [08 最佳做法](./08-BestPractices/README.md) | 20–40 分鐘 |
| 可選練習 | [08 可靠性 Sidecar](./08-BestPractices/reliability-sidecars/README.md) | 60–120 分鐘 |
| 可選練習 | [08 工具設計](./08-BestPractices/tool-design/README.md) | 60–90 分鐘 |
| 6 | [09 個案研究概覽](./09-CaseStudy/README.md) | 20–40 分鐘 |

完成核心練習後再選擇個案研究。這些個案可供選擇，並非
必須部署所有提及的服務：

| 個案研究 | 預計需時 |
| --- | --- |
| [旅遊代理](./09-CaseStudy/travelagentsample.md) | 20–40 分鐘 |
| [Azure DevOps 和 YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 分鐘 |
| [文件檢索、學習計劃及編輯器整合](./09-CaseStudy/docs-mcp/README.md) | 45–90 分鐘 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 分鐘 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 分鐘 |
| [社交媒體發佈](./09-CaseStudy/publora-social-publishing.md) | 20–40 分鐘 |

**檢查點:** 為你選擇的範例執行檢查，解釋一項預期會出現的
失敗情況，並指出其外部服務及權限要求。
分享之前，返回「安全」部分，並在設定
變更後重複進行「測試」。繼續選擇一個「深入探索」分支；無需完成所有分支。

## 階段 5：深入探索

**入門條件:** 完成檢查點，並符合以下分支的先決條件。
選擇有助達成目標的主題，而不必依照目錄順序閱讀所有進階課程。
「 [進階主題索引](./05-AdvancedTopics/README.md)
」和 [範例索引](./05-AdvancedTopics/samples/README.md) 」會將閱讀內容與其
實作相連。OAuth 和 Entra 仍屬於「安全」部分的指定內容。

### 擴展你的實作

**程度:** 進階。以已測試的本機伺服器作為起點。
需要連接服務供應商的主題，須具備各課程列明的憑證及資源；
直接由服務供應商生成內容，並非已棄用的 MCP Sampling 功能。
進行直接生成練習時，請選擇與 Responses API 及推理力度設定相容的
支援部署方案。查看課程的
先決條件及費用；本機測試無需雲端帳戶。

| 課程 | 額外先決條件或重點 | 預計時間 |
| --- | --- | --- |
| [03.10 進階伺服器使用方式](./03-GettingStarted/10-advanced/README.md) | 工具、資源及提示 | 60–120 分鐘 |
| [03.14 詢問使用者或模型 (已移動)](./03-GettingStarted/14-sampling/README.md) | 保留供舊書籤使用；連結至 3.18 (詢問使用者) 以及 5.6 或 3.3 (詢問模型) | 5 分鐘 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | 支援 Apps 的相容主機 | 60–120 分鐘 |
| [03.16 甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (選修 – 需要雲端) | Azure 訂閱，以及包含 toolbox 的 Foundry 專案 (付費資源) | 30–45 分鐘 |
| [03.17 無狀態請求及明確控制代碼](./03-GettingStarted/17-stateless-core/README.md) | 首個伺服器/用戶端課程；Python、TypeScript 或 C# (Java 和 Rust 移植版本僅涵蓋核心交換)；無需依賴雲端 | 45–60 分鐘 |
| [03.18 多輪使用者輸入](./03-GettingStarted/18-multi-round-trip/README.md) | 無狀態請求；Python、TypeScript 或 C#；非敏感的本機輸入；Python 中的 URL 模式，另有 Java URL 模式相容用戶端 | 45–60 分鐘 |
| [03.19 訂閱及變更事件](./03-GettingStarted/19-subscriptions/README.md) | 無狀態請求及快取實驗；僅限 Python；無需依賴雲端 | 30–45 分鐘 |
| [03.20 遷移 November 對等端並證明執行了哪種協定](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 無狀態請求；Python 實驗，另附 Python、TypeScript、C#、Java 及 Rust 的遷移卡；無需依賴雲端 | 60–75 分鐘 |
| [05 Azure 整合](./05-AdvancedTopics/mcp-integration/README.md) | 供實際操作使用的 Azure 設定 | 60–120 分鐘 |
| [05 多模態](./05-AdvancedTopics/mcp-multi-modality/README.md) | 模型/供應商對所選媒體的支援 | 60–120 分鐘 |
| [05 OAuth 部署設計附錄](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (選修) | [本機 OAuth 課程](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 及 [案例研究](./09-CaseStudy/README.md) | 60–120 分鐘 |
| [05 明確上下文](./05-AdvancedTopics/mcp-root-contexts/README.md) | 資源 URI 及授權 | 60–120 分鐘 |
| [05 路由](./05-AdvancedTopics/mcp-routing/README.md) | 請求處理及工具結構描述 | 60–120 分鐘 |
| [05 直接呼叫模型](./05-AdvancedTopics/mcp-sampling/README.md) | 明確的模型供應商設定、成本上限及同意 | 60–120 分鐘 |
| [05 擴展](./05-AdvancedTopics/mcp-scaling/README.md) | 應用可靠性及部署課程 | 60–120 分鐘 |
| [05 強化安全性](./05-AdvancedTopics/mcp-security/README.md) | 先重溫「安全」部分 | 60–120 分鐘 |
| [05 網絡搜尋工具範例](./05-AdvancedTopics/web-search-mcp/README.md) | 進行即時搜尋所需的 SerpAPI 憑證 | 60–120 分鐘 |
| [05 即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 可串流 HTTP 及取消 | 60–120 分鐘 |
| [05 即時搜尋](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 搜尋工作流程及結果處理 | 60–120 分鐘 |
| [05 Foundry 代理整合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 供即時整合使用的 Foundry 設定 | 60–120 分鐘 |
| [05 上下文工程](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明確上下文及工具結果 | 60–120 分鐘 |
| [05 自訂傳輸](./05-AdvancedTopics/mcp-transport/README.md) | 標準傳輸及 JSON-RPC | 60–120 分鐘 |
| [05 協定功能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 探索、metadata 及錯誤 | 60–120 分鐘 |
| [05 對抗式多代理推理](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 代理協調及有界工具存取 | 60–120 分鐘 |
| [05.18 使用 Foundry Toolbox 的託管代理](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (選修 – 需要雲端) | 課程 03.16；Azure 訂閱、包含 toolbox 的 Foundry 專案，以及已部署的模型 (付費資源)；僅限 Python 或 .NET | 60–90 分鐘 |
| [05.19 Beta 擴充功能：Skills、Server Cards 及 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選修) | 協定功能；僅限 Python；本機輪詢模式 Events 測試裝置 | 45–60 分鐘 |
| [05.20 Tasks 擴充功能：傳回工作，而非承諾](./05-AdvancedTopics/mcp-tasks/README.md) | 協定功能；Python 或 C#；本機工作儲存區 | 60–75 分鐘 |
| [05.21 閘道政策：授權閘道實際轉送的請求](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 無狀態請求及 OAuth 基礎知識；Python 或 TypeScript；本機發行者；不會套用選用的 APIM 政策 | 75–90 分鐘 |
| [05.22 企業驗證：這個 token 由誰發出？又是發給誰的？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 基礎知識及 [安全課程](./02-Security/README.md)；Python 或 TypeScript；僅限本機發行者，不使用 Entra 或 Okta 租用戶 | 60–90 分鐘 |

### 向社群學習

**程度:** 中級。帶上一個具體問題或小型修改供大家討論。
先閱讀 06，再閱讀 07；將伺服器指南用作參考，而非視為對
所有列出整合的認可。

| 課程 | 預計時間 |
| --- | --- |
| [06 社群貢獻](./06-CommunityContributions/README.md) | 20–40 分鐘 |
| [06 探索不等同信任](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 分鐘 |
| [07 早期採用的經驗](./07-LessonsfromEarlyAdoption/README.md) | 20–40 分鐘 |
| [07 Microsoft MCP 伺服器指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 分鐘 |

### 建立完整工作流程

**程度:** 中級。按照
[模組 10 的先決條件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
準備 Python、Git、編輯器及所選瀏覽器/模型練習。
按順序完成以下實驗：

| 實驗 | 預計時間 |
| --- | --- |
| [10.1 探索模型及代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 分鐘 |
| [10.2 連接瀏覽器代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 分鐘 |
| [10.3 建立天氣伺服器](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 分鐘 |
| [10.4 自動化開發工作流程](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 分鐘 |

### 新增資料庫檢索

**程度:** 進階。使用
[資料庫及 RAG 實驗概覽](./11-MCPServerHandsOnLabs/README.md)
選擇離線練習或已設定的 PostgreSQL/Azure 工作。
學習 [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
及 [embeddings](./00-Introduction/glossary.md#embedding) 等應用程式概念，
而非額外的 MCP 原語。按順序進行實驗；它們會逐步建立同一個應用程式。

| 實驗 | 預計時間 |
| --- | --- |
| [11.00 簡介](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 分鐘 |
| [11.01 架構](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 分鐘 |
| [11.02 安全性](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 分鐘 |
| [11.03 設定](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 分鐘 |
| [11.04 資料庫](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 分鐘 |
| [11.05 MCP 伺服器](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 分鐘 |
| [11.06 工具](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 分鐘 |
| [11.07 語義搜尋](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 分鐘 |
| [11.08 測試](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 分鐘 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 分鐘 |
| [11.10 部署](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 分鐘 |
| [11.10 選修：兩個實際複本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 分鐘 |
| [11.11 監控](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 分鐘 |
| [11.12 最佳實務](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 分鐘 |

### 探索其他主機

**程度:** 中級。使用
[工具概覽](./12-tooling/README.md) 並在連接伺服器前，查看主機支援的
協定修訂版本及權限模型。

| 課程 | 預計時間 |
| --- | --- |
| [12.01 GitHub Copilot 應用程式中的 MCP](./12-tooling/01-copilot-app/README.md) | 45–90 分鐘 |

**檢查點:** 解釋所選分支新增了甚麼，並在有提供時重現其本機
練習，區分本機測試裝置與即時服務供應商的
行為。每當變更傳輸方式、
憑證、資料存取或副作用時，返回「測試」及「安全」部分。

## 持續學習

使用 [詞彙表](./00-Introduction/glossary.md) 查閱定義，使用
[MCP 官方文件](https://modelcontextprotocol.io/) 了解協定
指引，並透過 [MCP GitHub 組織](https://github.com/modelcontextprotocol)
了解 SDK 及規格的開發。

如要貢獻小型改進，請按照
[社群貢獻](./06-CommunityContributions/README.md).
課程包含特定語言的範例、原始碼插圖及
自動生成的翻譯；請以英文課程及其範例
README 作為原始碼修改的起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->