# 模型上下文協定 (MCP) 新手指南

![MCP 新手指南](../../translated_images/zh-TW/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub 貢獻者](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub 問題](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub 提取要求](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![歡迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP 排行榜](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub 監看者](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub 星號](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

這份開放原始碼課程透過 .NET 中真實世界的跨語言範例，介紹模型上下文協定的基本概念 (MCP) ，涵蓋 (C#)、Java、TypeScript、JavaScript、Rust 和 Python。課程專為開發人員設計，著重於建置模組化、可擴充且安全的 AI 工作流程的實用技巧，內容從第一個以請求為基礎的伺服器，到探索、授權、測試、部署、路由及擴充。

## 您將學到什麼

- 說明 MCP 主機、用戶端、伺服器及其功能。
- 說明 MCP 無狀態、以請求為基礎的模型如何運作：不需要建立工作階段，伺服器會透過 `server/discover`來描述自身，而每個請求都會攜帶自己的中繼資料。
- 建置並測試 MCP 伺服器，並連接用戶端。
- 將安全性實務應用於 MCP 應用程式。
- 在實用專案中使用 MCP，並探索進階模式。

## 快速入門

您需要具備基本程式設計知識、 [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)，以及 [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)（包含 npm）。

1. 複製存放庫並在 VS Code 中開啟：

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   若要下載不含翻譯的版本，請使用 [多語言支援](#multi-language-support).
2. 中的 sparse-checkout 指示。安裝並建置 [TypeScript 第一個伺服器範例](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. 依照範例中的說明執行 `npm run inspector` 。使用已修補的 Inspector 2.18.0 版本，選取新版通訊協定、連線並呼叫 `add` ，使用 `1` 和 `2`；結果應為 `3`。 [Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會說明此工具以及 2.17.0 安全性公告。

   如果您的登錄檔中沒有 Inspector 套件，請依照 [從原始碼建置的指示](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)，然後從範例目錄執行此命令，並將 `<inspector-cli-path>` 替換為建置後的 CLI 路徑：

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 繼續閱讀 [第一個伺服器課程](./03-GettingStarted/01-first-server/README.md) 和 [學習旅程](#your-learning-journey)。若要使用其他語言，請選擇一個 [計算機範例](#basic-mcp-calculator-samples)，例如 [Python 計算機](./03-GettingStarted/samples/python/README.md).

## MCP 版本

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)為目標。MCP 使用以日期為基礎的通訊協定版本；詳情請參閱 [規格版本管理](https://modelcontextprotocol.io/specification/versioning) 和 [MCP 的變更內容](./01-CoreConcepts/mcp-2026-07-28.md) 。

版本 `2026-07-28` 移除了 `initialize` 交握程序和 `Mcp-Session-Id` 通訊協定工作階段。呼叫工具之前不必先開啟工作階段：每個請求都會包含通訊協定版本和用戶端功能，而且用戶端可以先呼叫 `server/discover` 以瞭解伺服器支援哪些功能。應用程式仍可保有自己的狀態；MCP 只是沒有要求通訊協定承載這些狀態。刻意保留舊行為的課程會標示為舊版。

## 目前狀態

截至 2026 年 12 月 4 日，模組 00-12 中的課程和第一方範例皆以 MCP `2026-07-28`為目標。課程中提到的外部伺服器、主機和提供者可能支援其他版本。

- **自動化檢查:** 「 [範例驗證工作流程](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([」定義](../../.github/workflows/samples-ci.yml)) 在 `main` 提交版本上通過了 60 項工作 `7977ad14`；另有一項條件式工作遭略過。檢查涵蓋 Rust、Java、JavaScript 和 TypeScript、.NET 及 Python。有些工作是共用測試套件，涵蓋多個範例。後續變更會在各自的提取要求中驗證。
- **檢查無法證明的事項:** 檢查會執行離線建置和測試，但不會執行課程中的每個程式碼片段，也不會測試即時模型或雲端提供者、登入流程或圖形工具。需要您自行準備帳戶或資源的步驟，請參閱各課程的先決條件。
- **詳細資訊與歷程:** 「 [變更記錄](./changelog.md) 」依日期列出課程變更。「 [修正報告](./REMEDIATION_REPORT.md) 」記錄驗證範圍及尚待解決的差距，而「 [稽核報告](./AUDIT_REPORT.md) 」則是 12 月 2 日的歷史基準。
- **翻譯:** 只有英文檔案會以手動方式更新。翻譯版本會自動產生，因此可能落後於近期的英文變更。

## 您的學習旅程

請依序完成這些階段，或使用課程表選擇主題。

1. **瞭解:** 從 [簡介](./00-Introduction/README.md) 和 [核心概念](./01-CoreConcepts/README.md).
2. **建置:** 建立 [第一個伺服器](./03-GettingStarted/01-first-server/README.md), [用戶端](./03-GettingStarted/02-client/README.md)和 [LLM 用戶端](./03-GettingStarted/03-llm-client/README.md)。接著探索 [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [可串流 HTTP](./03-GettingStarted/06-http-streaming/README.md)以及 [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)。您也可以試用 [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) 以及其他 [MCP 主機](./03-GettingStarted/12-mcp-hosts/README.md).
3. **保護:** 研讀 [安全性](./02-Security/README.md), [簡易驗證](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)和 [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **應用:** 探索 [測試](./03-GettingStarted/08-testing/README.md), [部署](./03-GettingStarted/09-deployment/README.md), [實務實作](./04-PracticalImplementation/README.md), [最佳做法](./08-BestPractices/README.md)和 [案例研究](./09-CaseStudy/README.md).
5. **更進一步:** 從其他 [進階主題](./05-AdvancedTopics/README.md), [社群貢獻](./06-CommunityContributions/README.md), [早期採用課程](./07-LessonsfromEarlyAdoption/README.md), [工作坊](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [資料庫實作課程](./11-MCPServerHandsOnLabs/README.md)和 [工具](./12-tooling/README.md)中選擇。您也可以探索 [進階伺服器用法](./03-GettingStarted/10-advanced/README.md), [MRTR 引導](./05-AdvancedTopics/mcp-protocol-features/README.md)和 [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## 完整課程

時間為規劃用的約略估計值，並非實際測量結果，且不包含設定、下載及佈建雲端資源所需的時間。索引僅供導覽，不代表額外的計時課程。 <strong>初級</strong> 假設您沒有 MCP 使用經驗； <strong>中級</strong> 假設您能建置本機工具； <strong>進階</strong> 假設您能保護並測試工具。每個連結的課程都列有自己的先決條件。

| 模組 | 主題 | 說明 | 連結 | 程度 | 預估時間 |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP 簡介 | 模型上下文協定概述及其在 AI 管線中的重要性 | [閱讀更多](./00-Introduction/README.md) | 初級 | 20–40 分鐘 |
| 0.1 | MCP 詞彙表 | 以淺白語言解釋主機、用戶端、伺服器、探索、授權及其他核心術語 | [詞彙表](./00-Introduction/glossary.md) | 初級 | 參考資料 |
| 01 | 核心概念說明 | 深入探索 MCP 核心概念 | [閱讀更多](./01-CoreConcepts/README.md) | 初級 | 20–40 分鐘 |
| 1.1 | MCP 的變更內容 (2026-07-28) | 目前規格中的無狀態通訊協定、Extensions 架構及功能棄用 | [指南](./01-CoreConcepts/mcp-2026-07-28.md) | 初級 | 20–40 分鐘 |
| 02 | MCP 安全性 | 安全性威脅與最佳做法；企業檢查清單為選用內容 | [閱讀更多](./02-Security/README.md) | 初級 | 20–40 分鐘 |
| 2.1 | CIMD 與 DCR 授權 | 使用受保護的 MCP 伺服器，比較優先採用的 CIMD 註冊方式與已棄用的 DCR 備援方式 | [範例](./02-Security/samples/cimd-dcr-auth/README.md) | 進階 | 60–120 分鐘 |
| 03 | 開始使用 MCP | 環境設定、基本伺服器/用戶端、整合 | [閱讀更多](./03-GettingStarted/README.md) | 初級 | 導覽 |
| 3.1 | 第一個伺服器 | 建立您的第一個 MCP 伺服器 | [指南](./03-GettingStarted/01-first-server/README.md) | 初級 | 45–90 分鐘 |
| 3.2 | 第一個用戶端 | 開發基本 MCP 用戶端 | [指南](./03-GettingStarted/02-client/README.md) | 初級 | 45–90 分鐘 |
| 3.3 | 搭配 LLM 的用戶端 | 整合大型語言模型 | [指南](./03-GettingStarted/03-llm-client/README.md) | 初級 | 45–90 分鐘 |
| 3.4 | VS Code 整合 | 在 VS Code 中使用 MCP 伺服器 | [指南](./03-GettingStarted/04-vscode/README.md) | 初級 | 45–90 分鐘 |
| 3.5 | stdio 伺服器 | 使用 stdio 傳輸建立伺服器 | [指南](./03-GettingStarted/05-stdio-server/README.md) | 初級 | 45–90 分鐘 |
| 3.6 | HTTP 串流 | 在 MCP 中實作 HTTP 串流 | [指南](./03-GettingStarted/06-http-streaming/README.md) | 初級 | 45–90 分鐘 |
| 3.7 | Microsoft Foundry Toolkit | 搭配 MCP 使用 Microsoft Foundry Toolkit | [指南](./03-GettingStarted/07-aitk/README.md) | 初級 | 45–90 分鐘 |
| 3.8 | 測試 | 測試您的 MCP 伺服器實作 | [指南](./03-GettingStarted/08-testing/README.md) | 中級 | 45–90 分鐘 |
| 3.9 | 部署 | 將 MCP 伺服器部署至正式環境 | [指南](./03-GettingStarted/09-deployment/README.md) | 中級 | 60–120 分鐘 |
| 3.10 | 進階伺服器用法 | 使用進階伺服器來運用進階功能並改善架構 | [指南](./03-GettingStarted/10-advanced/README.md) | 進階 | 60–120 分鐘 |
| 3.11 | 簡易驗證 | 從頭介紹驗證與 RBAC 的章節 | [指南](./03-GettingStarted/11-simple-auth/README.md) | 中級 | 60–120 分鐘 |
| 3.12 | MCP 主機 | 設定 Claude Desktop、Cursor、Cline 及其他 MCP 主機 | [指南](./03-GettingStarted/12-mcp-hosts/README.md) | 初級 | 45–90 分鐘 |
| 3.13 | MCP Inspector | 使用 Inspector 工具偵錯及測試 MCP 伺服器 | [指南](./03-GettingStarted/13-mcp-inspector/README.md) | 初級 | 30–45 分鐘 |
| 3.14 | 詢問使用者或模型 (已移至其他位置) | 保留供舊書籤使用：在 3.18 詢問使用者，在 5.6 或 3.3 詢問模型 | [接下來的學習方向](./03-GettingStarted/14-sampling/README.md) | 參考資料 | 5 分鐘 |
| 3.15 | MCP Apps | 建置 MCP Apps | [指南](./03-GettingStarted/15-mcp-apps/README.md) | 進階 | 60–120 分鐘 |
| 3.16 | 什麼是 Foundry Toolbox？ | **選用－需要雲端.** 使用 MCP Inspector 和 Python 列出 Microsoft Foundry 工具箱中的工具；需要 Azure (付費資源) | [指南](./03-GettingStarted/16-foundry-toolbox/README.md) | 中級 | 30–45 分鐘 |
| 3.17 | 無狀態要求與明確控制代碼 | 探索、中繼資料、呼叫端綁定的籃子，以及透過循環配置路由的兩個複本；Python、TypeScript、C#，另有核心交換功能的 Java 和 Rust 移植版本 | [指南](./03-GettingStarted/17-stateless-core/README.md) | 中級 | 45–60 分鐘 |
| 3.18 | 多輪使用者輸入 | 引導、明確同意、受保護的續接狀態與安全重試；URL 模式會在瀏覽器中詢問，不會暴露憑證；Python、TypeScript、C#，另有 Java URL 模式相容性用戶端 | [指南](./03-GettingStarted/18-multi-round-trip/README.md) | 中級 | 45–60 分鐘 |
| 3.19 | 訂閱與變更事件 | 監聽變更、確認收到、篩選、在串流中斷後重新監聽，並使用操作金鑰去重重試；Python | [指南](./03-GettingStarted/19-subscriptions/README.md) | 中級 | 30–45 分鐘 |
| 3.20 | 遷移舊版 November 同儕 | 探測新舊同儕，僅在允許時才回退，且絕不在授權錯誤時回退；透過線上追蹤證明執行的是哪個修訂版本；Python 實驗，並附 Python、TypeScript、C 的遷移卡#、Java 和 Rust | [指南](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 進階 | 60–75 分鐘 |
| 04 | 實務實作 | SDK、偵錯、測試、可重複使用的提示範本 | [深入了解](./04-PracticalImplementation/README.md) | 中級 | 60–120 分鐘 |
| 4.1 | 分頁 | 使用游標式分頁處理大型結果集 | [指南](./04-PracticalImplementation/pagination/README.md) | 中級 | 45–90 分鐘 |
| 4.2 | 快取 | 快取型錄而不共用租用戶資料： `ttlMs`, `cacheScope`依授權內容分別使用私人快取，並在變更時使快取失效 | [指南](./04-PracticalImplementation/caching/README.md) | 中級 | 30–45 分鐘 |
| 05 | MCP 進階主題 | 多模態 AI、擴充規模、企業用途 | [深入了解](./05-AdvancedTopics/README.md) | 進階 | 導覽 |
| 5.1 | Azure 整合 | 將 MCP 與 Azure 整合 | [指南](./05-AdvancedTopics/mcp-integration/README.md) | 進階 | 60–120 分鐘 |
| 5.2 | 多模態 | 使用多種模態 | [指南](./05-AdvancedTopics/mcp-multi-modality/README.md) | 進階 | 60–120 分鐘 |
| 5.3 | OAuth2 示範 | 實作 OAuth2 驗證 | [指南](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 中級 | 60–120 分鐘 |
| 5.4 | 明確的上下文 | 使用引數、資源 URI 和伺服器簽發的控制代碼；MCP 中的舊版 Roots 已棄用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-root-contexts/README.md) | 進階 | 60–120 分鐘 |
| 5.5 | 路由 | MCP 路由策略 | [指南](./05-AdvancedTopics/mcp-routing/README.md) | 進階 | 60–120 分鐘 |
| 5.6 | 直接呼叫模型 | 直接使用模型提供者產生內容，並設定成本上限及分開取得同意；MCP 中的舊版 Sampling 已棄用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-sampling/README.md) | 進階 | 60–120 分鐘 |
| 5.7 | 擴充規模 | 擴充 MCP 實作的規模 | [指南](./05-AdvancedTopics/mcp-scaling/README.md) | 進階 | 60–120 分鐘 |
| 5.8 | 安全性 | 進階安全性考量 | [指南](./05-AdvancedTopics/mcp-security/README.md) | 進階 | 60–120 分鐘 |
| 5.9 | 網頁搜尋 | 實作網頁搜尋功能 | [指南](./05-AdvancedTopics/web-search-mcp/README.md) | 進階 | 60–120 分鐘 |
| 5.10 | 即時串流 | 建立即時串流功能 | [指南](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 進階 | 60–120 分鐘 |
| 5.11 | 即時搜尋 | 實作即時搜尋 | [指南](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 進階 | 60–120 分鐘 |
| 5.12 | Entra ID 驗證 | 使用 Microsoft Entra ID 進行驗證 | [指南](./05-AdvancedTopics/mcp-security-entra/README.md) | 中級 | 60–120 分鐘 |
| 5.13 | Foundry 整合 | 與 Microsoft Foundry 整合 | [指南](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 進階 | 60–120 分鐘 |
| 5.14 | 上下文工程 | 有效的上下文工程技巧 | [指南](./05-AdvancedTopics/mcp-contextengineering/README.md) | 進階 | 60–120 分鐘 |
| 5.15 | MCP 自訂傳輸 | 自訂傳輸實作 | [指南](./05-AdvancedTopics/mcp-transport/README.md) | 進階 | 60–120 分鐘 |
| 5.16 | 通訊協定功能 | 進度通知、取消、資源範本 | [指南](./05-AdvancedTopics/mcp-protocol-features/README.md) | 進階 | 60–120 分鐘 |
| 5.17 | 對抗式多代理推理 | 兩個代理使用共用 MCP 工具辯論對立立場，再由評審代理進行評估 | [指南](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 進階 | 60–120 分鐘 |
| 5.18 | 搭配 Foundry Toolbox 的託管代理 | **選修 – 需要雲端.** 使用 Foundry toolbox 的 Python 或 .NET 託管代理，具備呼叫端核准檢查、版本固定與工具搜尋；需要 Azure (付費資源) | [指南](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 進階 | 60–90 分鐘 |
| 5.19 | Beta 擴充功能 | **選修.** 依生命週期階段比較 Skills、Server Cards 和 Events；執行本機輪詢模式的 Events 裝置 | [指南](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 進階 | 45–60 分鐘 |
| 5.20 | Tasks 擴充功能 | 回傳工作，而非承諾：選擇加入、輪詢、提供輸入、取消，並在重新啟動後繼續 (Beta 擴充功能)；Python、C# | [指南](./05-AdvancedTopics/mcp-tasks/README.md) | 進階 | 60–75 分鐘 |
| 5.21 | 閘道政策 | 授權閘道實際轉送的要求：檢查路由與 `Mcp-Param-*` 標頭是否與本文相符，依據權杖進行授權、逐步提升範圍、傳播 W3C 追蹤上下文，並安全重試遺失的寫入；Python、TypeScript；APIM 政策為選用 | [指南](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 進階 | 75–90 分鐘 |
| 5.22 | 企業驗證 (選修) | 這個權杖由誰簽發，又是發給誰的？比較使用者委派、用戶端憑證 (M2M) 以及 Enterprise-Managed Authorization ID-JAG 交換，依簽發者與對象進行比較，且僅使用本機簽發者；Python、TypeScript | [指南](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 進階 | 60–90 分鐘 |
| 06 | 社群貢獻 | 如何為 MCP 生態系做出貢獻 | [指南](./06-CommunityContributions/README.md) | 中級 | 20–40 分鐘 |
| 6.1 | 探索不等於信任 | 驗證登錄清單項目、固定工具定義，並將探索與權限分開處理 | [指南](./06-CommunityContributions/discover-vs-trust/README.md) | 中級 | 45–60 分鐘 |
| 07 | 早期採用者的心得 | 實際應用案例 | [指南](./07-LessonsfromEarlyAdoption/README.md) | 中級 | 20–40 分鐘 |
| 7.1 | Microsoft MCP 伺服器 | 探索 Microsoft MCP 伺服器範例 | [指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 中級 | 20–40 分鐘 |
| 08 | MCP 最佳實務 | 效能、容錯能力、復原能力 | [指南](./08-BestPractices/README.md) | 中級 | 20–40 分鐘 |
| 8.1 | 可靠性側車 | 探索可靠性模式 | [指南](./08-BestPractices/reliability-sidecars/README.md) | 中級 | 60–120 分鐘 |
| 8.2 | 工具設計 | 設計模型能夠選用、用戶端能夠信任的工具：結構化結果、結構描述限制、固定定義 | [指南](./08-BestPractices/tool-design/README.md) | 中級 | 60–90 分鐘 |
| 09 | MCP 案例研究 | 實務實作範例 | [指南](./09-CaseStudy/README.md) | 中級 | 20–40 分鐘 |
| 9.1 | 文件 MCP 案例研究 | 探索文件伺服器情境 | [指南](./09-CaseStudy/docs-mcp/README.md) | 中級 | 45–90 分鐘 |
| 10 | 實作工作坊 | 使用 Microsoft Foundry Toolkit 建置 MCP 伺服器 | [工作坊](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 中級 | 導覽 |
| 10.1 | 模型與代理 | 探索模型與代理 | [實驗 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 中級 | 45–90 分鐘 |
| 10.2 | 瀏覽器代理 | 連接瀏覽器代理 | [實驗 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 中級 | 45–90 分鐘 |
| 10.3 | 天氣伺服器 | 建置天氣伺服器 | [實驗 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 中級 | 45–90 分鐘 |
| 10.4 | 開發工作流程 | 自動化 Git 與編輯器工作流程 | [實驗 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 中級 | 45–90 分鐘 |
| 11 | MCP 伺服器資料庫整合 | 涵蓋 PostgreSQL 整合的完整 13 個實驗實作學習路徑 | [實驗](./11-MCPServerHandsOnLabs/README.md) | 進階 | 導覽 |
| 11.1 | 簡介 | MCP 與資料庫整合概述，以及零售分析使用案例 | [實驗 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.2 | 核心架構 | 了解 MCP 伺服器架構、資料庫層與安全性模式 | [實驗 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.3 | 安全性與多租用戶 | 資料列層級安全性、驗證與多租用戶資料存取 | [實驗 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.4 | 環境設定 | 設定開發環境、Docker 與 Azure 資源 | [實驗 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.5 | 資料庫設計 | PostgreSQL 設定、零售結構描述設計與範例資料 | [實驗 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.6 | MCP 伺服器實作 | 建置整合資料庫的伺服器 | [實驗 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.7 | 工具開發 | 建立資料庫查詢工具與結構描述內省功能 | [實驗 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.8 | 語意搜尋 | 使用 Azure OpenAI 和 pgvector 實作向量嵌入 | [實驗 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.9 | 測試與偵錯 | 測試策略、偵錯工具與驗證方法 | [實驗 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.10 | VS Code 整合 | 設定 VS Code MCP 整合與 AI Chat 使用方式 | [實驗 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.11 | 部署策略 | Docker 部署、Azure Container Apps 與擴充規模考量 | [實驗 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.11a | 兩個實際複本 | **選修.** 在兩個共用儲存區的複本程序上執行相同呼叫，重新啟動其中一個、安全地重試並關聯追蹤；另有可選的 Azure 範本並設有預算上限 | [指南](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 進階 | 45–60 分鐘 |
| 11.12 | 監控 | Application Insights、記錄、效能監控 | [實驗 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.13 | 最佳實務 | 效能最佳化、安全性強化與正式環境提示 | [實驗 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 進階 | 每個 45–90 分鐘 |
| 12 | 工具 | 將 MCP 伺服器連接到主控應用程式 | [指南](./12-tooling/README.md) | 中級 | 20–40 分鐘 |
| 12.1 | Copilot 應用程式 | 在 Copilot 應用程式中使用 MCP 伺服器 | [指南](./12-tooling/01-copilot-app/README.md) | 中級 | 45–90 分鐘 |

## 範例程式碼專案

選擇計算機範例開始，再探索實務實作。

### 基本 MCP 計算機範例

| 語言 | 描述 | 連結 |
|----------|-------------|------|
| C# | MCP 伺服器範例 | [檢視程式碼](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP 計算機 | [檢視程式碼](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP 示範 | [檢視程式碼](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP 伺服器 | [檢視程式碼](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP 範例 | [檢視程式碼](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP 範例 | [檢視程式碼](./03-GettingStarted/samples/rust/README.md) |

### 進階 MCP 實作

| 語言 | 說明 | 連結 |
|----------|-------------|------|
| C# | 進階範例 | [檢視程式碼](./04-PracticalImplementation/samples/csharp/README.md) |
| Java 搭配 Spring | 容器應用程式範例 | [檢視程式碼](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 進階範例 | [檢視程式碼](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 複雜實作 | [檢視程式碼](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | 容器範例 | [檢視程式碼](./04-PracticalImplementation/samples/typescript/README.md) |

## 重要背景知識

MCP 是一種通訊協定：一組用來交換資訊的共通規則。MCP <strong>主機</strong> 是管理與模型互動的應用程式，並會為每個 MCP <strong>用戶端</strong> 建立一個用戶端，以連線至 MCP <strong>伺服器</strong> 。每個用戶端只會與一部伺服器通訊。伺服器會提供工具、資源和提示等功能。模型本身不是 MCP 用戶端。

## 協助與資源

- 使用 [學習指南](./study_guide.md) 查看視覺化導覽和建議的學習路徑；使用 [詞彙表](./00-Introduction/glossary.md) 查詢不熟悉的術語，並透過 [變更記錄](./changelog.md) 了解課程更新。
- 加入 [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) 討論 MCP，或前往 [Microsoft Foundry 開發人員論壇](https://aka.ms/foundry/forum) 提供產品意見回饋並回報錯誤。
- 探索 [MCP 文件](https://modelcontextprotocol.io/) 和 [MCP 社群](https://modelcontextprotocol.io/community/communication).

### 多語言支援

#### 由以下工具維護的翻譯： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](../zh-MO/README.md) | [中文 (繁體，台灣)](./README.md) | [克羅埃西亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [義大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [奈及利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯語)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛維尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [史瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [塔加拉族文 (菲律賓文)](../tl/README.md) | [坦米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製存放庫?**
>
> 此存放庫包含 50 多種語言的翻譯，會大幅增加下載大小。若要在不下載翻譯的情況下複製存放庫，請使用 sparse checkout：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 這樣就能取得完成課程所需的一切，同時大幅加快下載速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 為學習社群做出貢獻

有了像你這樣的學習者參與貢獻，這套課程將更加完善! 無論是修正錯字、建議更清楚的說明，或是新增範例，你的貢獻都能幫助其他初學者順利學習。

感謝 Microsoft 傑出專業人士 [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) 提供程式碼範例。

我們致力於讓貢獻流程友善且能提供支持。大多數貢獻都需要簽署貢獻者授權協議 (CLA)，但自動化工具會順利引導你完成流程。

## 📜 開放原始碼學習

整套課程皆採用 MIT [授權條款](../../LICENSE)，因此你可以自由使用、修改及分享。這有助於我們實現使命，讓世界各地的開發人員都能取得 MCP 知識。
## 🤝 貢獻指南

本專案歡迎各界貢獻與建議。大多數貢獻都需要你同意
貢獻者授權協議 (CLA) ，聲明你有權利授予我們相關權利，並確實授予我們
使用你所提交貢獻的權利。詳情請參閱 <https://cla.opensource.microsoft.com>.

提交提取要求時，CLA 機器人會自動判斷你是否需要提供
CLA，並為提取要求加上適當標示 (例如狀態檢查、留言)。只要依照
機器人提供的指示操作即可。使用我們 CLA 的所有存放庫只需完成一次。

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/).
如需詳細資訊，請參閱 [行為準則常見問題](https://opensource.microsoft.com/codeofconduct/faq/) ，或
聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

---

*準備好展開 MCP 學習之旅了嗎？請從 [模組 00 - MCP 簡介](./00-Introduction/README.md) 開始，踏出進入模型內容通訊協定開發世界的第一步!*



## 🎒 其他課程
我們的團隊也製作了其他課程! 歡迎參閱：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者課程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者課程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者課程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理程式
[![AZD 初學者課程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者課程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者課程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理程式初學者課程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者課程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![機器學習初學者課程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![資料科學初學者課程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初學者課程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網路安全初學者課程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![網頁開發初學者課程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物聯網初學者課程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者課程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 結對程式設計](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 冒險](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->