# MCP 初學者學習指南

依照五個階段，從了解 MCP 到建置、保護及應用
自己的整合。從 [主要 README](./README.md)開始，使用下方的課程
地圖規劃學習進度，並將
[詞彙表](./00-Introduction/glossary.md) 放在手邊，方便查閱不熟悉的術語。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
為目標。規格及連結的課程入口已於
2026 年 12 月 3 日確認。課程所標示的目標修訂版本，不代表所有
外部主機或服務都支援該版本；請遵循各課程的相容性說明。

## 選擇你的學習路徑

- **MCP 新手:** 從 [了解](#stage-1-understand)開始，接著完成
  [建置](#stage-2-build), [安全性](#stage-3-secure)以及
  [應用](#stage-4-apply) ，再選擇一個 [深入探索](#stage-5-go-further) 主題。
- **可選的快速學習路徑:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **預估 180–345 分鐘 (約 3–6 小時)，不含設定時間.** 此路徑
  略過建置課程；在 [第 2 階段](#stage-2-build) 之前，請先回頭完成這些課程，
  再依賴 LLM 用戶端、主機整合或遠端傳輸。
- **已建置本機伺服器:** 請確認「了解」和「建置」階段的檢核項目，
  然後從「安全性」階段開始。選擇一種語言即可，不必完成所有實作。
- **沒有雲端存取權限，想先探索:** 請完成「了解」階段，以及「建置」階段中的本機
  伺服器/用戶端練習。模型提供者、身分識別提供者及
  部署練習各有不同的先決條件；不必為了閱讀課程而
  佈建服務。

## 開始之前

「了解」階段不需要 MCP 經驗或雲端帳戶。「建置」階段則需要熟悉
如何在一種支援的語言中編輯檔案並執行終端機命令。
使用 [開始使用](./03-GettingStarted/README.md) 來準備該語言的
執行階段、套件管理員和編輯器。各範例的 README 都會列出自己的
相依項目和命令。

「 [主機](./00-Introduction/glossary.md#host) 負責管理模型存取權與權限；
其 [用戶端](./00-Introduction/glossary.md#client) 會與
[伺服器](./00-Introduction/glossary.md#server)通訊。模型可以提出
[工具](./00-Introduction/glossary.md#tool) 呼叫，但模型本身不是 MCP 用戶端。
先從本機計算機開始，再連接真實資料或可寫入資料的工具。

**程度描述的是入門技能:** 初學者表示沒有 MCP 相關經驗；
中級表示能建置並檢查本機工具；進階表示除了這些能力之外，還
能測試工具並說明其授權界線。

**所有時間皆為規劃估算，並非實際測得的完成時間.** 請預留
20–40 分鐘閱讀概念或案例研究、45–90 分鐘完成一般
實作課程，以及 60–120 分鐘完成進階整合。例外情況如下所示。
時間不包含執行環境安裝、下載、雲端佈建
及疑難排解。導覽索引和其他語言的解決方案
不算額外的計時課程。

## 五階段學習路徑

| 階段 | 目標 | 具備以下能力後即可進入下一階段…… |
| --- | --- | --- |
| [1. 了解](#stage-1-understand) | 說明通訊協定及其界線 | 分辨主機、用戶端、伺服器、工具、資源和提示。 |
| [2. 建置](#stage-2-build) | 執行並檢查本機伺服器和用戶端 | 呼叫工具、檢查其引數和結果，並說明傳輸方式。 |
| [3. 安全性](#stage-3-secure) | 在分享整合之前保護存取 | 分辨驗證和授權，並拒絕未獲授權的操作。 |
| [4. 應用](#stage-4-apply) | 在實際情境中測試並使用整合 | 展示通過的測試、說明失敗原因，並提出部署控制措施的理由。 |
| [5. 深入探索](#stage-5-go-further) | 選擇專業方向或參與貢獻 | 完成所選分支，並記錄其假設和限制。 |

每堂課在下方都有一個 <strong>所屬階段</strong> 。資料夾編號維持不變：
學習順序不只是依照目錄排序。輔助範例和解決方案的
README 與其所屬的父課程階段相同。參考資料和
詞彙表可在任何階段回頭查閱。

## 第 1 階段：了解

**入門條件:** 沒有 MCP 經驗。 **程度:** 初學者。
請依照以下順序閱讀；將詞彙表作為參考，不必刻意背誦。

| 順序 | 課程 | 預估時間 |
| --- | --- | --- |
| 1 | [00 導覽](./00-Introduction/README.md) | 20–40 分鐘 |
| 2 | [01 核心概念](./01-CoreConcepts/README.md) | 20–40 分鐘 |
| 3 | [2026-07-28 規格](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 分鐘 |

**檢核點:** 說明主機如何透過用戶端呼叫伺服器，並各舉出一個
以下項目的範例： [資源](./00-Introduction/glossary.md#resource),
[提示](./00-Introduction/glossary.md#prompt)和工具。說明為何工具
描述不代表有權執行該工具。接著進入「建置」階段。

## 第 2 階段：建置

**入門條件:** 通過「了解」階段的檢核，並設定好一種程式設計環境。
**程度:** 初學者。請先完成
[環境設定](./03-GettingStarted/README.md)，再依照核心課程順序進行。
LLM 用戶端需要依照該課程的說明設定提供者；
請勿將認證資料放入原始程式檔。

| 順序 | 課程 | 預估時間 |
| --- | --- | --- |
| 1 | [03.01 第一個伺服器](./03-GettingStarted/01-first-server/README.md) | 45–90 分鐘 |
| 2 | [03.02 用戶端](./03-GettingStarted/02-client/README.md) | 45–90 分鐘 |
| 3 | [03.03 搭配 LLM 的用戶端](./03-GettingStarted/03-llm-client/README.md) | 45–90 分鐘 |
| 4 | [03.04 VS Code 整合](./03-GettingStarted/04-vscode/README.md) | 45–90 分鐘 |
| 5 | [03.05 stdio 傳輸](./03-GettingStarted/05-stdio-server/README.md) | 45–90 分鐘 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 分鐘 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 分鐘 |
| 選修 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 分鐘 |
| 選修 | [03.12 設定 MCP 主機](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 分鐘 |
| 選修 – 需要雲端 | [03.16 什麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、付費資源) | 30–45 分鐘 |

03.02 的 [完整用戶端範例](./03-GettingStarted/02-client/complete_examples.md)
屬於選用的輔助教材，不是額外的計時核心步驟。

選修課程是替代的主機/工具練習，不是
後續每堂課的先決條件。請確認課程列出的編輯器和帳戶需求。
如果沒有模型提供者帳戶，請先完成本機伺服器、/用戶端
和傳輸練習，之後再回頭完成 LLM 練習。

使用 Inspector 時，請採用已修補的 2.18.0 版本，並選擇現代通訊協定。
如果你的套件登錄檔沒有該版本，
[Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會連結至一個
從原始碼建置的 CLI 替代方案。請勿改用受影響的 2.17.0 版本。

**檢核點:** 透過用戶端呼叫計算機，檢查結果，
並說明 [stdio](./00-Introduction/glossary.md#stdio) 和
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
之間的差異。若有幫助，現在可以先 [練習 03.08 測試](./03-GettingStarted/08-testing/README.md)
中的本機檢查；該課程所屬階段是「應用」。請將未經驗證的範例留在本機，
然後進入「安全性」階段，再使用敏感資料或分享伺服器。

## 第 3 階段：安全性

**入門條件:** 通過「建置」階段的檢核。 **程度:** 實作部分為中級；
安全性概覽適合初學者。輔助閱讀資料的
程度如下所示。
在應用程式加入認證資料之前，請先閱讀概覽。

| 順序 | 課程 | 預估時間 |
| --- | --- | --- |
| 1 | [02 安全性概覽](./02-Security/README.md) | 20–40 分鐘 |
| 2 | [03.11 簡易驗證](./03-GettingStarted/11-simple-auth/README.md) | 60–120 分鐘 |
| 3 | [05 OAuth 授權](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 分鐘 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 分鐘 |

Entra 練習需要租用戶/應用程式設定，詳情請參閱其
README。如果沒有相關存取權限，可以只閱讀設計內容，不必佈建。
基本驗證或獨立的
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 示範，不能取代
MCP HTTP 授權流程。

視需要閱讀以下輔助資料；這些內容都屬於「安全性」階段。企業
檢查清單是選用參考資料，並非建置第一個本機伺服器的先決條件。

| 閱讀資料或練習 | 程度 | 預估時間 |
| --- | --- | --- |
| [安全性最佳實務](./02-Security/mcp-security-best-practices.md) | 中級至進階 | 30 分鐘 |
| [安全性控制措施](./02-Security/mcp-security-controls.md) | 進階 | 40 分鐘 |
| [最佳實務快速參考](./02-Security/mcp-best-practices.md) | 中級 | 30 分鐘 |
| [Azure Content Safety 概念](./02-Security/azure-content-safety.md) | 初級至中級 | 20 分鐘 |
| [Azure Content Safety 實作](./02-Security/azure-content-safety-implementation.md) (設計參考資料) | 中級 | 20 分鐘 |
| [CIMD 與舊版 DCR 比較](./02-Security/samples/cimd-dcr-auth/README.md) | 進階 | 60–120 分鐘 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 說明
用戶端中繼資料； [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
則是已淘汰的註冊替代方案。

**檢核點:** 說明 [驗證](./00-Introduction/glossary.md#authentication)
和 [授權](./00-Introduction/glossary.md#authorization)之間的差異、指出
存取權杖的預定對象是哪項服務，並在本機練習中展示如何拒絕
未獲授權的要求。OAuth 和 Entra 課程雖然存放在模組 05，仍屬於
此階段。請在部署課程和任何依賴身分識別的「深入探索」整合之前，
回頭複習這些課程。

## 第 4 階段：應用

**入門條件:** 通過「安全性」階段的檢核。 **程度:** 中級。
回到模組 03 學習測試和部署，再將這些技能應用於
模組 04、在模組 08 檢視可靠性，並從模組 09 選擇案例研究。
部署需要符合課程所列的平台專屬先決條件，也可能
產生費用；部署設計並不能證明環境已準備就緒。

| 順序 | 課程 | 預估時間 |
| --- | --- | --- |
| 1 | [03.08 測試](./03-GettingStarted/08-testing/README.md) | 45–90 分鐘 |
| 2 | [03.09 部署](./03-GettingStarted/09-deployment/README.md) | 60–120 分鐘 |
| 3 | [04 實務實作](./04-PracticalImplementation/README.md) | 60–120 分鐘 |
| 4 | [04 分頁](./04-PracticalImplementation/pagination/README.md) | 45–90 分鐘 |
| 選修練習 | [04 快取](./04-PracticalImplementation/caching/README.md) | 30–45 分鐘 |
| 5 | [08 最佳實務](./08-BestPractices/README.md) | 20–40 分鐘 |
| 選修練習 | [08 可靠性側車](./08-BestPractices/reliability-sidecars/README.md) | 60–120 分鐘 |
| 選修練習 | [08 工具設計](./08-BestPractices/tool-design/README.md) | 60–90 分鐘 |
| 6 | [09 案例研究概覽](./09-CaseStudy/README.md) | 20–40 分鐘 |

完成核心練習後，再選擇一個案例研究。這些案例是替代選項，不必
部署所有提及的服務：

| 案例研究 | 預估時間 |
| --- | --- |
| [旅遊代理程式](./09-CaseStudy/travelagentsample.md) | 20–40 分鐘 |
| [Azure DevOps 和 YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 分鐘 |
| [文件擷取、學習計畫和編輯器整合](./09-CaseStudy/docs-mcp/README.md) | 45–90 分鐘 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 分鐘 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 分鐘 |
| [社群發布](./09-CaseStudy/publora-social-publishing.md) | 20–40 分鐘 |

**檢查點:** 執行所選範例的檢查，說明一項預期會發生的
失敗情況，並指出其外部服務與權限需求。
分享前，請返回「安全性」，並在設定
變更後重新執行「測試」。接著繼續學習一個進階分支；不必完成所有分支。

## 階段 5：深入探索

**入門條件:** 完成檢查點，並符合下方分支的前置條件。
選擇符合目標的主題，不必依照目錄順序閱讀所有進階課程
。 [進階主題索引](./05-AdvancedTopics/README.md)
與 [範例索引](./05-AdvancedTopics/samples/README.md) 可協助你將閱讀內容對應到
實作。OAuth 和 Entra 仍列於「安全性」必修內容。

### 擴充實作

**程度:** 進階。以已測試的本機伺服器為起點。
需要使用提供者的主題，必須準備各課程中列出的憑證與資源；
直接由提供者生成並非已棄用的 MCP Sampling 功能。
直接生成練習請選擇與 Responses API 和推理力度設定相容的
支援的部署方式。請確認課程的
前置條件和費用；本機測試不需要雲端帳戶。

| 課程 | 額外前置條件或重點 | 預估時間 |
| --- | --- | --- |
| [03.10 進階伺服器用法](./03-GettingStarted/10-advanced/README.md) | 工具、資源與提示 | 60–120 分鐘 |
| [03.14 詢問使用者或模型 (已移至)](./03-GettingStarted/14-sampling/README.md) | 保留供舊書籤使用；連結至 3.18 (詢問使用者) 以及 5.6 或 3.3 的 (詢問模型) | 5 分鐘 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | 支援 Apps 的相容主機 | 60–120 分鐘 |
| [03.16 什麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (選修－需要雲端) | Azure 訂用帳戶，以及含有 toolbox 的 Foundry 專案 (付費資源) | 30–45 分鐘 |
| [03.17 無狀態要求與明確控制代碼](./03-GettingStarted/17-stateless-core/README.md) | 第一個伺服器/用戶端課程；Python、TypeScript 或 C# (Java 和 Rust 移植版僅涵蓋核心交換流程)；不依賴雲端 | 45–60 分鐘 |
| [03.18 多輪使用者輸入](./03-GettingStarted/18-multi-round-trip/README.md) | 無狀態要求；Python、TypeScript 或 C#；非敏感的本機輸入；Python 的 URL 模式，另有符合 Java URL 模式的用戶端 | 45–60 分鐘 |
| [03.19 訂閱與變更事件](./03-GettingStarted/19-subscriptions/README.md) | 無狀態要求與快取實驗；僅限 Python；不依賴雲端 | 30–45 分鐘 |
| [03.20 移轉 November 同儕並驗證使用的通訊協定](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 無狀態要求；Python 實驗，並附有 Python、TypeScript、C#、Java 和 Rust 的移轉卡；不依賴雲端 | 60–75 分鐘 |
| [05 Azure 整合](./05-AdvancedTopics/mcp-integration/README.md) | 供實際操作使用的 Azure 設定 | 60–120 分鐘 |
| [05 多模態](./05-AdvancedTopics/mcp-multi-modality/README.md) | 模型/提供者對所選媒體的支援 | 60–120 分鐘 |
| [05 OAuth 部署設計附錄](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (選修) | [本機 OAuth 課程](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 與 [案例研究](./09-CaseStudy/README.md) | 60–120 分鐘 |
| [05 明確內容脈絡](./05-AdvancedTopics/mcp-root-contexts/README.md) | 資源 URI 與授權 | 60–120 分鐘 |
| [05 路由](./05-AdvancedTopics/mcp-routing/README.md) | 要求處理與工具結構描述 | 60–120 分鐘 |
| [05 直接呼叫模型](./05-AdvancedTopics/mcp-sampling/README.md) | 明確的模型提供者設定、費用上限與同意 | 60–120 分鐘 |
| [05 擴充規模](./05-AdvancedTopics/mcp-scaling/README.md) | 套用可靠性與部署課程內容 | 60–120 分鐘 |
| [05 強化安全性](./05-AdvancedTopics/mcp-security/README.md) | 先重新學習「安全性」 | 60–120 分鐘 |
| [05 網頁搜尋工具範例](./05-AdvancedTopics/web-search-mcp/README.md) | 用於即時搜尋的 SerpAPI 憑證 | 60–120 分鐘 |
| [05 即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 可串流 HTTP 與取消 | 60–120 分鐘 |
| [05 即時搜尋](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 搜尋工作流程與結果處理 | 60–120 分鐘 |
| [05 Foundry 代理程式整合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 供即時整合使用的 Foundry 設定 | 60–120 分鐘 |
| [05 脈絡工程](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明確脈絡與工具結果 | 60–120 分鐘 |
| [05 自訂傳輸](./05-AdvancedTopics/mcp-transport/README.md) | 標準傳輸與 JSON-RPC | 60–120 分鐘 |
| [05 通訊協定功能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 探索、中繼資料與錯誤 | 60–120 分鐘 |
| [05 對抗式多代理程式推理](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 代理程式協調與受限的工具存取 | 60–120 分鐘 |
| [05.18 使用 Foundry Toolbox 的託管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (選修－需要雲端) | 課程 03.16；Azure 訂用帳戶、含有 toolbox 的 Foundry 專案，以及已部署的模型 (付費資源)；僅限 Python 或 .NET | 60–90 分鐘 |
| [05.19 Beta 擴充功能：Skills、Server Cards 與 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選修) | 通訊協定功能；僅限 Python；本機輪詢模式 Events 測試裝置 | 45–60 分鐘 |
| [05.20 Tasks 擴充功能：傳回工作，而非承諾](./05-AdvancedTopics/mcp-tasks/README.md) | 通訊協定功能；Python 或 C#；本機工作儲存區 | 60–75 分鐘 |
| [05.21 閘道原則：授權閘道實際轉送的要求](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 無狀態要求與 OAuth 基礎；Python 或 TypeScript；本機簽發者；選用的 APIM 原則不會套用 | 75–90 分鐘 |
| [05.22 企業驗證：這個權杖由誰簽發，又是簽發給誰？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 基礎與 [安全性課程](./02-Security/README.md)；僅限 Python 或 TypeScript；僅使用本機簽發者，不使用 Entra 或 Okta 租用戶 | 60–90 分鐘 |

### 向社群學習

**程度:** 中級。準備一個具體問題或小幅變更以供討論。
先閱讀 06，再閱讀 07；將伺服器指南做為參考，而非視為對
其中列出的所有整合方案的背書。

| 課程 | 預估時間 |
| --- | --- |
| [06 社群貢獻](./06-CommunityContributions/README.md) | 20–40 分鐘 |
| [06 探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 分鐘 |
| [07 早期採用的經驗教訓](./07-LessonsfromEarlyAdoption/README.md) | 20–40 分鐘 |
| [07 Microsoft MCP 伺服器指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 分鐘 |

### 建置完整工作流程

**程度:** 中級。依照
[模組 10 的前置條件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
準備 Python、Git、編輯器，以及所選的瀏覽器/模型練習。
依照順序完成以下實驗：

| 實驗 | 預估時間 |
| --- | --- |
| [10.1 探索模型與代理程式](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 分鐘 |
| [10.2 連接瀏覽器代理程式](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 分鐘 |
| [10.3 建置天氣伺服器](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 分鐘 |
| [10.4 自動化開發工作流程](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 分鐘 |

### 新增資料庫檢索

**程度:** 進階。使用
[資料庫與 RAG 實驗概覽](./11-MCPServerHandsOnLabs/README.md)
選擇離線練習，或設定 PostgreSQL/Azure 作業。
學習 [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
與 [嵌入](./00-Introduction/glossary.md#embedding) 做為應用程式概念，
而非額外的 MCP 基元。依照順序完成實驗；這些實驗會逐步建置同一個應用程式。

| 實驗 | 預估時間 |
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
| [11.10 選修：兩個實際副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 分鐘 |
| [11.11 監控](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 分鐘 |
| [11.12 最佳做法](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 分鐘 |

### 探索其他主機

**程度:** 中級。使用
[工具概覽](./12-tooling/README.md) 並在連接伺服器前，確認主機支援的
通訊協定修訂版本與權限模型。

| 課程 | 預估時間 |
| --- | --- |
| [12.01 GitHub Copilot 應用程式中的 MCP](./12-tooling/01-copilot-app/README.md) | 45–90 分鐘 |

**檢查點:** 說明所選分支新增的內容，並在可行時重現其本機
練習，並區分本機測試裝置與即時提供者的
行為。每當變更傳輸方式、
憑證、資料存取或副作用時，請返回「測試」和「安全性」。

## 持續學習

使用 [詞彙表](./00-Introduction/glossary.md) 查閱定義，
[官方 MCP 文件](https://modelcontextprotocol.io/) 了解通訊協定
指南，並透過 [MCP GitHub 組織](https://github.com/modelcontextprotocol)
了解 SDK 與規格的開發情況。

若要貢獻小幅改進，請依照
[社群貢獻](./06-CommunityContributions/README.md).
課程包含各語言的範例、原始碼插圖，以及
自動產生的翻譯；請以英文課程及其範例
README 做為原始碼變更的起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->