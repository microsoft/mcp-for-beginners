# 模型上下文協定 (MCP) 初學者指南

![MCP 初學者指南](../../translated_images/zh-MO/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub 貢獻者](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub 問題](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub 合併要求](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![歡迎提交合併要求](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP 排行榜](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub 監視者](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub 星標](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

這個開源課程透過 .NET 中真實世界、跨語言的範例，介紹模型上下文協定的基礎 (MCP) ， (C#)、Java、TypeScript、JavaScript、Rust 和 Python。課程專為開發人員設計，著重實用技巧，協助建立模組化、可擴充且安全的 AI 工作流程，內容涵蓋由第一個以要求為基礎的伺服器，到探索、授權、測試、部署、路由及擴充。

## 你將學到的內容

- 說明 MCP 主機、用戶端、伺服器及其功能。
- 說明 MCP 無狀態、以要求為基礎的模型如何運作：無須設定工作階段，伺服器會透過 `server/discover`自我描述，而每個要求都會附帶自己的中繼資料。
- 建立並測試 MCP 伺服器，並連接用戶端。
- 在 MCP 應用程式中套用安全實務。
- 在實際專案中使用 MCP，並探索進階模式。

## 快速入門

你需要具備基本程式設計知識、 [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)，以及 [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)，其中包含 npm。

1. 複製儲存庫並在 VS Code 中開啟：

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   如要下載不含翻譯的版本，請使用 [多語言支援](#multi-language-support).
2. 安裝並建置 [TypeScript first-server 範例](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. 執行 `npm run inspector` ，如範例所述。使用已修補的 Inspector 2.18.0 版本，選取新式協定、連線並呼叫 `add` ，並使用 `1` 和 `2`；結果應為 `3`。 [Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 會說明這項工具及 2.17.0 安全公告。

   如果你的登錄檔中沒有 Inspector 套件，請按照 [從原始碼建置的指示](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)，然後在範例目錄中執行此命令，並將 `<inspector-cli-path>` 替換為建置後的 CLI 路徑：

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 繼續閱讀 [第一個伺服器課程](./03-GettingStarted/01-first-server/README.md) 和 [學習旅程](#your-learning-journey)。如要使用其他語言，請選擇一個 [計算機範例](#basic-mcp-calculator-samples)，例如 [Python 計算機](./03-GettingStarted/samples/python/README.md).

## MCP 版本

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)為目標。MCP 使用以日期為基礎的協定版本；詳情請參閱 [規格版本管理](https://modelcontextprotocol.io/specification/versioning) 及 [MCP 的變更](./01-CoreConcepts/mcp-2026-07-28.md) 。

版本 `2026-07-28` 已移除 `initialize` 交握流程和 `Mcp-Session-Id` 協定工作階段。呼叫工具前無須開啟工作階段：每個要求都會包含協定版本和用戶端功能，而用戶端可先呼叫 `server/discover` 以了解伺服器支援的功能。應用程式仍可保留自己的狀態；MCP 只是不要求協定承載狀態。刻意保留舊有行為的課程會標示為舊版。

## 目前狀態

截至 2026 年 12 月 4 日，模組 00-12 的課程及第一方範例均以 MCP `2026-07-28`為目標。課程中提及的外部伺服器、主機及供應商可能支援其他版本。

- **自動化檢查:** 「 [範例驗證工作流程](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([」定義](../../.github/workflows/samples-ci.yml)) 在 `main` 提交版本上通過了 60 項工作 `7977ad14`；另有一項條件式工作遭略過。涵蓋 Rust、Java、JavaScript 和 TypeScript、.NET 及 Python。部分工作是涵蓋多個範例的共用測試套件。後續變更會在各自的合併要求中驗證。
- **檢查無法證明的事項:** 檢查會執行離線建置和測試，但不會執行課程中的每段程式碼，也不會測試即時模型或雲端供應商、登入流程或圖形工具。需要使用你自己的帳戶或資源的步驟，請查看各課程的先決條件。
- **詳情與歷史記錄:** 「 [變更記錄](./changelog.md) 」按日期列出課程變更。「 [修正報告](./REMEDIATION_REPORT.md) 」記錄驗證範圍和仍待處理的差距，而 [稽核報告](./AUDIT_REPORT.md) 則是 12 月 2 日的歷史基準。
- **翻譯:** 只有英文檔案會手動更新。翻譯版本會自動產生，可能未能即時反映近期的英文變更。

## 你的學習旅程

請依序完成這些階段，或使用課程表選擇主題。

1. **了解:** 從 [簡介](./00-Introduction/README.md) 和 [核心概念](./01-CoreConcepts/README.md).
2. **建置:** 建立 [第一個伺服器](./03-GettingStarted/01-first-server/README.md), [用戶端](./03-GettingStarted/02-client/README.md)，以及 [LLM 用戶端](./03-GettingStarted/03-llm-client/README.md)。接着探索 [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [可串流 HTTP](./03-GettingStarted/06-http-streaming/README.md)和 [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)。你也可以試用 [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) 及其他 [MCP 主機](./03-GettingStarted/12-mcp-hosts/README.md).
3. **保護:** 研習 [安全性](./02-Security/README.md), [簡易驗證](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)及 [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **應用:** 探索 [測試](./03-GettingStarted/08-testing/README.md), [部署](./03-GettingStarted/09-deployment/README.md), [實用實作](./04-PracticalImplementation/README.md), [最佳實務](./08-BestPractices/README.md)及 [案例研究](./09-CaseStudy/README.md).
5. **進一步探索:** 從其餘的 [進階主題](./05-AdvancedTopics/README.md), [社群貢獻](./06-CommunityContributions/README.md), [早期採用課程](./07-LessonsfromEarlyAdoption/README.md), [工作坊](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [資料庫實驗](./11-MCPServerHandsOnLabs/README.md)及 [工具](./12-tooling/README.md)。你也可以探索 [進階伺服器用法](./03-GettingStarted/10-advanced/README.md), [MRTR 引導](./05-AdvancedTopics/mcp-protocol-features/README.md)及 [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## 完整課程

所需時間為大約規劃估算，並非實際測量時間；不包括設定、下載及佈建雲端資源所需時間。索引僅供導覽，並非額外計時課程。 <strong>初級</strong> 假設你沒有 MCP 經驗； <strong>中級</strong> 假設你能建立本機工具； <strong>進階</strong> 假設你能為工具實施安全防護及測試。每個連結課程均列有自己的先決條件。

| 模組 | 主題 | 說明 | 連結 | 程度 | 預計時間 |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP 簡介 | 模型上下文協定概覽及其在 AI 流程中的重要性 | [閱讀詳情](./00-Introduction/README.md) | 初級 | 20–40 分鐘 |
| 0.1 | MCP 詞彙表 | 以淺白語言解釋主機、用戶端、伺服器、探索、授權及其他核心術語 | [詞彙表](./00-Introduction/glossary.md) | 初級 | 參考資料 |
| 01 | 核心概念說明 | 深入探索 MCP 核心概念 | [閱讀詳情](./01-CoreConcepts/README.md) | 初級 | 20–40 分鐘 |
| 1.1 | MCP 的變更 (2026-07-28) | 目前規格中的無狀態協定、Extensions 架構及功能棄用事項 | [指南](./01-CoreConcepts/mcp-2026-07-28.md) | 初級 | 20–40 分鐘 |
| 02 | MCP 安全性 | 安全威脅及最佳實務；企業檢查清單為選讀內容 | [閱讀詳情](./02-Security/README.md) | 初級 | 20–40 分鐘 |
| 2.1 | CIMD 和 DCR 授權 | 使用受保護的 MCP 伺服器，比較建議採用的 CIMD 註冊方式與已棄用的 DCR 後備方式 | [範例](./02-Security/samples/cimd-dcr-auth/README.md) | 進階 | 60–120 分鐘 |
| 03 | 開始使用 MCP | 環境設定、基本伺服器/用戶端、整合 | [閱讀詳情](./03-GettingStarted/README.md) | 初級 | 導覽 |
| 3.1 | 第一個伺服器 | 建立你的第一個 MCP 伺服器 | [指南](./03-GettingStarted/01-first-server/README.md) | 初級 | 45–90 分鐘 |
| 3.2 | 第一個用戶端 | 開發基本 MCP 用戶端 | [指南](./03-GettingStarted/02-client/README.md) | 初級 | 45–90 分鐘 |
| 3.3 | 搭配 LLM 的用戶端 | 整合大型語言模型 | [指南](./03-GettingStarted/03-llm-client/README.md) | 初級 | 45–90 分鐘 |
| 3.4 | VS Code 整合 | 在 VS Code 中使用 MCP 伺服器 | [指南](./03-GettingStarted/04-vscode/README.md) | 初級 | 45–90 分鐘 |
| 3.5 | stdio 伺服器 | 使用 stdio 傳輸建立伺服器 | [指南](./03-GettingStarted/05-stdio-server/README.md) | 初級 | 45–90 分鐘 |
| 3.6 | HTTP 串流 | 在 MCP 中實作 HTTP 串流 | [指南](./03-GettingStarted/06-http-streaming/README.md) | 初級 | 45–90 分鐘 |
| 3.7 | Microsoft Foundry Toolkit | 將 Microsoft Foundry Toolkit 與 MCP 搭配使用 | [指南](./03-GettingStarted/07-aitk/README.md) | 初級 | 45–90 分鐘 |
| 3.8 | 測試 | 測試你的 MCP 伺服器實作 | [指南](./03-GettingStarted/08-testing/README.md) | 中級 | 45–90 分鐘 |
| 3.9 | 部署 | 將 MCP 伺服器部署至正式環境 | [指南](./03-GettingStarted/09-deployment/README.md) | 中級 | 60–120 分鐘 |
| 3.10 | 進階伺服器用法 | 使用進階伺服器以運用進階功能並改善架構 | [指南](./03-GettingStarted/10-advanced/README.md) | 進階 | 60–120 分鐘 |
| 3.11 | 簡易驗證 | 從基礎開始介紹驗證和 RBAC 的章節 | [指南](./03-GettingStarted/11-simple-auth/README.md) | 中級 | 60–120 分鐘 |
| 3.12 | MCP 主機 | 設定 Claude Desktop、Cursor、Cline 及其他 MCP 主機 | [指南](./03-GettingStarted/12-mcp-hosts/README.md) | 初級 | 45–90 分鐘 |
| 3.13 | MCP Inspector | 使用 Inspector 工具偵錯及測試 MCP 伺服器 | [指南](./03-GettingStarted/13-mcp-inspector/README.md) | 初級 | 30–45 分鐘 |
| 3.14 | 詢問使用者或模型 (已移動) | 供舊書籤使用：在 3.18 詢問使用者，在 5.6 或 3.3 詢問模型 | [接下來的方向](./03-GettingStarted/14-sampling/README.md) | 參考資料 | 5 分鐘 |
| 3.15 | MCP Apps | 建立 MCP Apps | [指南](./03-GettingStarted/15-mcp-apps/README.md) | 進階 | 60–120 分鐘 |
| 3.16 | 甚麼是 Foundry Toolbox？ | **選讀 – 需要雲端資源.** 使用 MCP Inspector 和 Python 列出 Microsoft Foundry 工具箱中的工具；需要 Azure (付費資源) | [指南](./03-GettingStarted/16-foundry-toolbox/README.md) | 中級 | 30–45 分鐘 |
| 3.17 | 無狀態要求與明確控制代碼 | 探索、元資料、與呼叫方繫結的籃子，以及透過循環路由連接的兩個副本；Python、TypeScript、C#，另有核心交換功能的 Java 和 Rust 移植版本 | [指南](./03-GettingStarted/17-stateless-core/README.md) | 中級 | 45–60 分鐘 |
| 3.18 | 多輪使用者輸入 | 引導、明確同意、受保護的延續狀態及安全重試；URL 模式會在瀏覽器中詢問，不會公開憑證；Python、TypeScript、C#，另有 Java URL 模式相容用戶端 | [指南](./03-GettingStarted/18-multi-round-trip/README.md) | 中級 | 45–60 分鐘 |
| 3.19 | 訂閱與變更事件 | 監聽變更、確認、篩選、在串流中斷後重新監聽，並使用操作金鑰去重重試；Python | [指南](./03-GettingStarted/19-subscriptions/README.md) | 中級 | 30–45 分鐘 |
| 3.20 | 遷移 November 同儕 | 探測舊同儕與新同儕，只在獲准時才回退，絕不在授權錯誤時回退，並透過線路追蹤證明執行的是哪個修訂版本；Python 實驗，並附有 Python、TypeScript、C 的遷移卡#、Java 和 Rust | [指南](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 進階 | 60–75 分鐘 |
| 04 | 實作應用 | SDK、除錯、測試、可重用提示範本 | [閱讀更多](./04-PracticalImplementation/README.md) | 中級 | 60–120 分鐘 |
| 4.1 | 分頁 | 使用以游標為基礎的分頁處理大型結果集 | [指南](./04-PracticalImplementation/pagination/README.md) | 中級 | 45–90 分鐘 |
| 4.2 | 快取 | 快取目錄，但不共用租戶資料： `ttlMs`, `cacheScope`，按授權情境使用獨立的私有快取，並在變更時失效 | [指南](./04-PracticalImplementation/caching/README.md) | 中級 | 30–45 分鐘 |
| 05 | MCP 進階主題 | 多模態 AI、擴展、企業應用 | [閱讀更多](./05-AdvancedTopics/README.md) | 進階 | 導覽 |
| 5.1 | Azure 整合 | 與 Azure 整合 MCP | [指南](./05-AdvancedTopics/mcp-integration/README.md) | 進階 | 60–120 分鐘 |
| 5.2 | 多模態 | 使用多種模態 | [指南](./05-AdvancedTopics/mcp-multi-modality/README.md) | 進階 | 60–120 分鐘 |
| 5.3 | OAuth2 示範 | 實作 OAuth2 驗證 | [指南](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 中級 | 60–120 分鐘 |
| 5.4 | 明確情境 | 使用引數、資源 URI 及由伺服器簽發的控制代碼；舊版 Roots 已在 MCP 中棄用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-root-contexts/README.md) | 進階 | 60–120 分鐘 |
| 5.5 | 路由 | MCP 路由策略 | [指南](./05-AdvancedTopics/mcp-routing/README.md) | 進階 | 60–120 分鐘 |
| 5.6 | 直接呼叫模型 | 直接使用模型提供者生成內容，並設定成本限制及獨立同意；舊版 Sampling 已在 MCP 中棄用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-sampling/README.md) | 進階 | 60–120 分鐘 |
| 5.7 | 擴展 | 擴展 MCP 實作 | [指南](./05-AdvancedTopics/mcp-scaling/README.md) | 進階 | 60–120 分鐘 |
| 5.8 | 安全性 | 進階安全考量 | [指南](./05-AdvancedTopics/mcp-security/README.md) | 進階 | 60–120 分鐘 |
| 5.9 | 網絡搜尋 | 實作網絡搜尋功能 | [指南](./05-AdvancedTopics/web-search-mcp/README.md) | 進階 | 60–120 分鐘 |
| 5.10 | 即時串流 | 建立即時串流功能 | [指南](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 進階 | 60–120 分鐘 |
| 5.11 | 即時搜尋 | 實作即時搜尋 | [指南](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 進階 | 60–120 分鐘 |
| 5.12 | Entra ID 驗證 | 使用 Microsoft Entra ID 驗證 | [指南](./05-AdvancedTopics/mcp-security-entra/README.md) | 中級 | 60–120 分鐘 |
| 5.13 | Foundry 整合 | 與 Microsoft Foundry 整合 | [指南](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 進階 | 60–120 分鐘 |
| 5.14 | 情境工程 | 有效進行情境工程的技巧 | [指南](./05-AdvancedTopics/mcp-contextengineering/README.md) | 進階 | 60–120 分鐘 |
| 5.15 | MCP 自訂傳輸 | 自訂傳輸實作 | [指南](./05-AdvancedTopics/mcp-transport/README.md) | 進階 | 60–120 分鐘 |
| 5.16 | 協定功能 | 進度通知、取消、資源範本 | [指南](./05-AdvancedTopics/mcp-protocol-features/README.md) | 進階 | 60–120 分鐘 |
| 5.17 | 對抗式多智能體推理 | 兩個智能體使用共用 MCP 工具辯論對立觀點，並由評審智能體評估 | [指南](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 進階 | 60–120 分鐘 |
| 5.18 | 使用 Foundry Toolbox 的代管智能體 | **選修 – 需要雲端.** 使用 Foundry toolbox 的 Python 或 .NET 代管智能體，並具備呼叫方核准檢查、版本固定及工具搜尋；需要 Azure (付費資源) | [指南](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 進階 | 60–90 分鐘 |
| 5.19 | Beta 擴充功能 | **選修.** 按生命週期階段比較 Skills、Server Cards 和 Events；執行本機輪詢模式 Events 測試配置 | [指南](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 進階 | 45–60 分鐘 |
| 5.20 | Tasks 擴充功能 | 傳回工作，而非承諾：選擇加入、輪詢、提供輸入、取消，並在重新啟動後繼續 (Beta 擴充功能)；Python、C# | [指南](./05-AdvancedTopics/mcp-tasks/README.md) | 進階 | 60–75 分鐘 |
| 5.21 | 閘道政策 | 授權閘道實際轉送的要求：檢查路由及 `Mcp-Param-*` 標頭是否與本文相符，根據權杖授權、提升範圍、傳播 W3C 追蹤情境，並安全重試遺失的寫入；Python、TypeScript；可選用 APIM 政策 | [指南](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 進階 | 75–90 分鐘 |
| 5.22 | 企業驗證 (選修) | 誰簽發了此權杖？權杖是發給誰的？比較使用者委派、用戶端憑證 (M2M) 以及 Enterprise-Managed Authorization ID-JAG 交換，按簽發者和受眾進行比較，僅使用本機簽發者；Python、TypeScript | [指南](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 進階 | 60–90 分鐘 |
| 06 | 社群貢獻 | 如何為 MCP 生態系作出貢獻 | [指南](./06-CommunityContributions/README.md) | 中級 | 20–40 分鐘 |
| 6.1 | 探索不等於信任 | 驗證登錄檔項目、固定工具定義，並將探索與權限分開處理 | [指南](./06-CommunityContributions/discover-vs-trust/README.md) | 中級 | 45–60 分鐘 |
| 07 | 早期採用經驗 | 真實世界的實作案例 | [指南](./07-LessonsfromEarlyAdoption/README.md) | 中級 | 20–40 分鐘 |
| 7.1 | Microsoft MCP 伺服器 | 探索 Microsoft MCP 伺服器範例 | [指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 中級 | 20–40 分鐘 |
| 08 | MCP 最佳做法 | 效能、容錯能力、韌性 | [指南](./08-BestPractices/README.md) | 中級 | 20–40 分鐘 |
| 8.1 | 可靠性 sidecar | 探索可靠性模式 | [指南](./08-BestPractices/reliability-sidecars/README.md) | 中級 | 60–120 分鐘 |
| 8.2 | 工具設計 | 設計模型能夠選擇、用戶端能夠信任的工具：結構化結果、結構描述限制、固定定義 | [指南](./08-BestPractices/tool-design/README.md) | 中級 | 60–90 分鐘 |
| 09 | MCP 個案研究 | 實作案例 | [指南](./09-CaseStudy/README.md) | 中級 | 20–40 分鐘 |
| 9.1 | 文件 MCP 個案研究 | 探索文件伺服器情境 | [指南](./09-CaseStudy/docs-mcp/README.md) | 中級 | 45–90 分鐘 |
| 10 | 實作工作坊 | 使用 Microsoft Foundry Toolkit 建立 MCP 伺服器 | [工作坊](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 中級 | 導覽 |
| 10.1 | 模型與智能體 | 探索模型與智能體 | [實驗室 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 中級 | 45–90 分鐘 |
| 10.2 | 瀏覽器智能體 | 連接瀏覽器智能體 | [實驗室 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 中級 | 45–90 分鐘 |
| 10.3 | 天氣伺服器 | 建立天氣伺服器 | [實驗室 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 中級 | 45–90 分鐘 |
| 10.4 | 開發工作流程 | 自動化 Git 和編輯器工作流程 | [實驗室 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 中級 | 45–90 分鐘 |
| 11 | MCP 伺服器資料庫整合 | 涵蓋 PostgreSQL 整合的完整 13 個實驗室實作學習路徑 | [實驗室](./11-MCPServerHandsOnLabs/README.md) | 進階 | 導覽 |
| 11.1 | 簡介 | MCP 與資料庫整合概述，以及零售分析應用案例 | [實驗室 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.2 | 核心架構 | 了解 MCP 伺服器架構、資料庫層及安全模式 | [實驗室 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.3 | 安全性與多租戶 | 資料列層級安全性、驗證及多租戶資料存取 | [實驗室 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.4 | 環境設定 | 設定開發環境、Docker 及 Azure 資源 | [實驗室 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.5 | 資料庫設計 | PostgreSQL 設定、零售結構描述設計及範例資料 | [實驗室 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.6 | MCP 伺服器實作 | 建立整合資料庫的伺服器 | [實驗室 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.7 | 工具開發 | 建立資料庫查詢工具及結構描述自我檢查功能 | [實驗室 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.8 | 語意搜尋 | 使用 Azure OpenAI 和 pgvector 實作向量嵌入 | [實驗室 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.9 | 測試與除錯 | 測試策略、除錯工具及驗證方法 | [實驗室 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.10 | VS Code 整合 | 設定 VS Code MCP 整合及 AI Chat 用法 | [實驗室 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.11 | 部署策略 | Docker 部署、Azure Container Apps 及擴展考量 | [實驗室 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.11a | 兩個實際副本 | **選修.** 使用共用儲存區，在兩個副本程序上執行相同呼叫，重新啟動其中一個副本、安全重試並關聯追蹤；可選用設有預算上限的 Azure 範本 | [指南](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 進階 | 45–60 分鐘 |
| 11.12 | 監控 | Application Insights、記錄、效能監控 | [實驗室 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 進階 | 每個 45–90 分鐘 |
| 11.13 | 最佳做法 | 效能最佳化、安全強化及正式環境提示 | [實驗室 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 進階 | 每個 45–90 分鐘 |
| 12 | 工具 | 將 MCP 伺服器連接至主控應用程式 | [指南](./12-tooling/README.md) | 中級 | 20–40 分鐘 |
| 12.1 | Copilot 應用程式 | 在 Copilot 應用程式中使用 MCP 伺服器 | [指南](./12-tooling/01-copilot-app/README.md) | 中級 | 45–90 分鐘 |

## 範例程式碼專案

選擇計算機範例開始，然後探索實際應用。

### 基本 MCP 計算機範例

| 語言 | 說明 | 連結 |
|----------|-------------|------|
| C# | MCP 伺服器範例 | [檢視程式碼](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP 計算機 | [檢視程式碼](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP 示範 | [查看程式碼](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP 伺服器 | [查看程式碼](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP 範例 | [查看程式碼](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP 範例 | [查看程式碼](./03-GettingStarted/samples/rust/README.md) |

### 進階 MCP 實作

| 語言 | 說明 | 連結 |
|----------|-------------|------|
| C# | 進階範例 | [查看程式碼](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | 容器應用程式範例 | [查看程式碼](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 進階範例 | [查看程式碼](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 複雜實作 | [查看程式碼](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | 容器範例 | [查看程式碼](./04-PracticalImplementation/samples/typescript/README.md) |

## 必要背景知識

MCP 是一種通訊協定：一套用於交換資訊的共通規則。MCP <strong>主機</strong> 是管理與模型互動的應用程式，並會為每個 MCP 建立一個 <strong>用戶端</strong> ，以連接至每個 MCP <strong>伺服器</strong> 。每個用戶端只會與一部伺服器通訊。伺服器會提供工具、資源和提示等功能。模型本身並不是 MCP 用戶端。

## 協助與資源

- 使用 [學習指南](./study_guide.md) 查看視覺化概覽和建議的學習路徑，使用 [詞彙表](./00-Introduction/glossary.md) 查閱不熟悉的術語，並透過 [變更記錄](./changelog.md) 了解課程更新。
- 加入 [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) 討論 MCP，或前往 [Microsoft Foundry 開發人員論壇](https://aka.ms/foundry/forum) 提供產品意見和回報錯誤。
- 探索 [MCP 文件](https://modelcontextprotocol.io/) 及 [MCP 社群](https://modelcontextprotocol.io/community/communication).

### 多語言支援

#### 由以下項目維護的翻譯： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](./README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [意大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯語)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛文尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [斯瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿文 (菲律賓語)](../tl/README.md) | [泰米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製存放庫?**
>
> 此存放庫包含 50 多種語言的翻譯，大幅增加了下載大小。如要在不下載翻譯的情況下複製存放庫，請使用 sparse checkout：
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
> 這樣便可取得完成課程所需的一切內容，而且下載速度會快得多。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 為學習社群作出貢獻

有了像你一樣的學員參與貢獻，本課程內容便能日益完善! 無論是修正錯字、建議更清晰的說明，還是新增範例，你的貢獻都能幫助其他初學者取得成功。

感謝 Microsoft 傑出專家 [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) 提供程式碼範例。

我們致力令貢獻流程友善而且充滿支援。大部分貢獻都需要簽署貢獻者授權協議 (CLA)，但自動化工具會順利引導你完成流程。

## 📜 開源學習

本課程全部內容均以 MIT [授權條款](../../LICENSE)發佈，這表示你可以自由使用、修改及分享。這有助我們實現使命，讓世界各地的開發人員都能接觸 MCP 知識。
## 🤝 貢獻指南

本專案歡迎各位作出貢獻和提出建議。大部分貢獻都需要你同意
貢獻者授權協議 (CLA) ，聲明你有權而且確實授予我們
使用你所作貢獻的權利。詳情請參閱 <https://cla.opensource.microsoft.com>.

當你提交提取要求時，CLA 機械人會自動判斷你是否需要提供
CLA，並為提取要求加上相應標示 (例如狀態檢查、留言)。只需按照機械人提供的指示
操作即可。使用我們 CLA 的所有存放庫只需完成一次。

本專案採用了 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/).
如需更多資訊，請參閱 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/) 或
聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

---

*準備好展開 MCP 學習之旅了嗎？從 [模組 00 - MCP 入門](./00-Introduction/README.md) 開始，踏出學習模型上下文協定開發的第一步!*



## 🎒 其他課程
我們的團隊亦會製作其他課程! 歡迎參閱：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者課程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者課程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者課程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理
[![AZD 初學者課程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者課程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者課程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理初學者課程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者課程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![機器學習初學者課程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![數據科學初學者課程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初學者課程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網絡安全初學者課程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![網頁開發初學者課程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物聯網初學者課程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者課程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![AI 配對程式設計 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C 語言 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->