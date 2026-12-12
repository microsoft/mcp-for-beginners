# 變更記錄：MCP 初學者課程

本文件記錄 Model Context Protocol (MCP) 初學者課程的所有重大變更。變更依時間倒序記錄 (最新的變更列在最前面).

## 2026 年 12 月 10 日

### 更新工具、模型範例與相依性

- 新增選用的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可丟棄的儲存庫，以及 Python stdio 用戶端和伺服器。內容
  說明程序權限、本機快取及模型資料暴露風險。
- 更新目前的 Inspector 指引和可執行命令，改用已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受到一則
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  歷史驗證紀錄保留受測時使用的版本。
- 替換 Foundry Toolbox 設定中的已棄用模型範例
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  改用 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  effort，而非 temperature，並說明輸出 token 限制。
- 更新受影響範例中的 OpenAI、httpx2 和 Azure Identity 相依性。
  Module 10 現在會檢查鎖定檔一致性，並驗證凍結 `uv` 和
  經雜湊檢查的 `pip` CI 安裝。
- 固定 Module 11 的 `httpx2` 至 `2.17.1`，與文件所述的
  Python 3.13 執行環境相容，並新增 `aiohttp`，這是非同步 Azure Identity 所需的相依性。
- 修復 [C# 用戶端課程中](./03-GettingStarted/02-client/README.md)
  指向官方提示和資源範例的連結。

## 2026 年 12 月 5 日

### 處理公開發布準備度調查結果

- 將不可變的 `cross-spawn` 覆寫更新為上游 7.1.1 版本
  提交，並更新受影響的 npm 鎖定檔，以處理
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  這取代了先前針對新發布公告所採用的 7.1.0 緩解措施；
  日期標記的遷移紀錄維持不變。
- 在轉送供應商請求前，移除未核准的 baggage 屬性，
  並在兩個本機 token
  端點拒絕多種用戶端驗證方法。Python 和 TypeScript 回歸測試涵蓋這些修正。
- 更新 Microsoft 安全性回報範本，並忽略本機
  環境變體、巢狀建置輸出和 pytest 快取，同時保留
  環境範本。
- 從原始碼控管中移除三個產生的 MCP Apps 檔案。範例的
  指示現在會在啟動前建置 UI 套件；乾淨建置和
  以 SDK 為基礎的資源測試會重新產生所需輸出。
- 修正目前的一致性摘要，將 README 中的範例 CI
  證據更新為最新的 37/37 次主要分支執行結果，並更換兩個失效的 Watch
  和 Star 徽章連結。較早日期的稽核結果維持不變。

### 完成用戶端/伺服器一致性閘門

- 新增僅限迴送位址的 Python SDK 驅動程式，涵蓋上游 32 個必要用戶端
  情境，不設失敗基準，並保留每個情境的線路紀錄。
- 新增一個必須在精確的缺少中繼資料檢查中失敗的負向測試用戶端。
  執行器測試會拒絕缺少證據、非預期的通過，以及不相關的失敗。
- 修正標準 Python 閘道緩衝訂閱回覆的問題，並新增
  複本識別中繼資料。現在有四項檢查通過，基準從
  34 降至 30；其餘缺口均有明確說明，不宣稱已完全符合規範。
- 後續修復迴送 Origin 後，基準降至 29 項檢查，
  每項都標示為 `not implemented in lesson scope`。獨立的參考
  治具通過 37/37 個必要伺服器情境，且不設基準；其
  結果不代表 basket 課程範例已通過認證。
- 更新了 [閘門文件](./.github/conformance/README.md)、測試
  課程、功能矩陣和實作報告。這取代了
  較早僅針對伺服器的閘門聲明；歷史結果仍保留在 Git 歷史記錄中。

### 保留有日期標記的遠端互通性證據

- 新增 [Microsoft Learn 線路觀察紀錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  一次遭拒的 7 月探索探測，以及一個獨立且明確的舊版連線
  其協商版本為 2025-06-18，並列出工具。沒有工具呼叫或憑證。
- 新增選擇性觀察器和五項離線測試，以拒絕靜默降級、
  區分授權失敗，並避免將舊版目錄
  描述成 7 月的證據。樣本 CI 也會在擷取資料變更時重新執行這些測試。
- 更新功能矩陣和實作報告，同時保留
  Foundry 託管端點的注意事項和 12 月 3 日的觀察紀錄。

## 2026 年 12 月 4 日

### 補齊決策簡報中的正式環境缺口

- 新增實作實驗，每項皆附本機治具和負向測試：
  - [持久性工作](./05-AdvancedTopics/mcp-tasks/README.md)：選擇性、
    已持久化的控制代碼、 `tasks/update` 輸入、取消意圖，以及
    遭拒的不同呼叫者。
  - [閘道政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由，以及 `Mcp-Param-*` 根據本文檢查的標頭、範圍升級、
    和 W3C 追蹤內容。
  - [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端憑證和 EMA ID-JAG 交換，具備
    三種不同的受眾。
  - [探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證、依階段標示的 Beta 擴充功能，以及一門
    比較受信任技能與變更後技能的 Skills 選修課。
  - [遷移 11 月的對等端](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    舊版和新版追蹤記錄、靜默降級時的失敗，以及每種語言各一張
    遷移卡。Python、TypeScript、C#、Rust 和 Java 解決方案會使用各自的 SDK，操作相同的凍結對等端，並各自證明權限
    錯誤絕不會選取較舊的修訂版本。
    兩個真實複本
  - [以及](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    工具設計 [擴充現有課程：](./08-BestPractices/tool-design/README.md).
- 3.18 新增 URL 模式的同意流程。
  - 3.19 新增應用程式層級的去重功能和線路記錄器。
  - 5.4 現在優先介紹明確引數、資源 URI 和授權。
  - 5.6 更名為「直接呼叫模型」。
  - 3.2 和 3.13 中的生命週期句子不再聲稱第一個
  - 請求必定如此。
    將無狀態核心課程移植至 Java 和 Rust，並將多次往返
- 課程移植至 Java。五種語言現在都會在
  範例 CI 中重播同一份共用線路記錄。
  發現 TypeScript SDK 2.4.0 的
- 在第一個現代請求後便停止檢查通訊協定 `serveStdio` 版本。TypeScript 無狀態核心範例
  新增標示清楚的逐請求檢查，並回傳
  ，而 `-32022`TypeScript 遷移卡
  [則說明原因。](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  更新 C
- 範例和測試，從# 2.4.0 升級至 2.4.1。 `ModelContextProtocol` 新增釘選至
- 的上游一致性工作流程。它會執行課程 3.17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`伺服器，並以已知失敗項目的記錄基準進行比對；要求治具
  伺服器通過所有必要情境，並要求刻意破壞的
  伺服器在版本檢查中失敗。
  更新
- ：00–12 範圍、附日期的 SDK 矩陣，以及 `AGENTS.md`Inspector、套件還原和一致性結果之間的
  區別。
- 新增 TypeScript 版本的
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [閘道政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  以及
  [企業驗證選修課的核心契約。](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  每項都會在範例 CI 中執行。
- 新增擷取的追蹤記錄至 [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  和 [可靠性輔助項目](./08-BestPractices/reliability-sidecars/README.md):
  「稍後再問」、「目錄變更時通知我」和「告訴我這個
  請求的進度」，並列呈現，每項各附一筆失敗追蹤記錄。
- 新增 [功能矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  為每個語言欄位列出證據，或說明 UNVERIFIED 的原因。

### 新增訂閱和快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) 中的
  Python 範例： `subscriptions/listen` 附資源篩選器的串流、
  已確認的篩選條件和訂閱 ID、 `ResourceUpdated`,
  伺服器正常關閉時的快取逐出，以及重新監聽並重新擷取資料，因為遺漏的
  事件不會重播。CI 會執行八項 SDK 測試，包括非預期的傳輸
  EOF、新連線、過期快取調和，以及復原後的更新。
- 新增 [快取實驗](./04-PracticalImplementation/caching/README.md) 至
  module 4： `ttlMs` 和 `cacheScope` 提示、 `use`/`refresh`/`bypass` 快取
  模式、過期游標逐出，以及分割的共用儲存區。私有快取
  分區包含已驗證的憑證和有效授權
  內容，而不只是使用者 ID。回歸測試涵蓋相同主體的範圍縮減、token 輪替、
  政策變更和租用戶變更。
- 修正 Inspector 訊息記錄 (這是以探索為先的範例，而非
  強制交握)；用戶端課程的 `ping` 與探索說明、
  安全性課程的 `_meta` 需求和 OAuth 強化項目，以及
  2026-07-28 指南中的訂閱復原措辭和擴充階段說明。
  最佳實務現在列出 Tasks 擴充功能的 `task` 結果類型。

### 透過新的閘道轉送分塊請求

- 修正課程 3.17 的 TypeScript 閘道因有效分塊請求而回傳 HTTP 500 的問題，
  方法是在轉送緩衝後的本文前，移除傳入的 transfer-encoding 標頭。跨複本測試現在會將分塊請求直接
  送至各語言的閘道，不使用測試記錄器。
  修補新範例中的程序啟動相依性

### 將兩個新 TypeScript 範例的傳遞相依性

- 固定至 `cross-spawn` 已驗證的上游 7.1.0 版本提交，與現有範例一致。
  這修正了
  Windows 批次檔命令注入 [和](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Windows 引數注入 [問題，且不變更 MCP SDK 的固定版本。](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  新增多次往返的引導範例

### 新增

- 課程 3.18 [中的](./03-GettingStarted/18-multi-round-trip/README.md) Python、TypeScript 和 C
  ：以明確的使用者#決策進行非敏感的樣式選擇，並包含受保護的狀態、新的重試 ID 和精確的狀態回傳。
  新增功能、接受
- 拒絕/取消、輸入格式錯誤、竄改、到期、/呼叫者
  引數綁定，以及針對實際 SDK 伺服器和/用戶端進行重播檢查。預覽為唯讀；狀態保護不代表只允許使用一次。
  從
- Sampling 替代方案說明
  [連結至新的引導和明確內容課程。](./03-GettingStarted/14-sampling/README.md).
  直接使用供應商的範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) 中的 Python、
  TypeScript 和 C#：實際探索、獨立的請求中繼資料、明確綁定呼叫者的
  basket 控制代碼、允許清單中的文件，以及輪詢式閘道後方的兩個 SDK 監聽器。
  新增線路和 SDK 用戶端測試，涵蓋跨複本延續、所有權、
- 標頭一致性、版本錯誤和私有快取提示。範例使用
  迴送教學用身分和程序內共用儲存區，而非正式環境
  驗證或分散式持久化。
  修補有弱點的 dotenv 相依性

### 更新 Python 模型用戶端和範圍限定驗證解決方案，從

- 升級
  `python-dotenv==1.2.1` 至 `1.2.2`，這是
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的第一個已修補版本。該公告涉及符號連結追蹤問題，此問題發生於 `.env` 重寫期間；這些
  範例會載入環境檔案，而不會呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示提及的，是在移除層中已刪除的課程 3.14 資訊清單。
  GitHub 現在回報警示 1602/和 1603 已於移除內容
  進入預設分支後修復；並未手動將警示標記為已忽略。

### 移除無效的獨立 MCP 範例

- 移除孤立的 Rust 用戶端清單：其舊版生命週期和不存在的
  同層路徑，已由可執行的
  [現代 Rust 用戶端取代。](./03-GettingStarted/02-client/solution/rust/README.md).
- 移除課程 3.14 的獨立 Sampling 程式碼、產品作業和
  重複的直接供應商比較。即使在 MRTR 中，Sampling 仍已棄用；
  其替代方案 [連結至直接供應商用戶端、直接生成和目前的引導課程。](./03-GettingStarted/14-sampling/README.md)
  」
- 已更新導覽與範例套件的成員項目。延續性完整性、
  到期時間、請求/呼叫端綁定和重播檢查仍保留在僅供 elicitation 使用的測試 fixture 中；不需要已棄用的 Sampling payload。
  不需要已棄用的 Sampling payload。
- 保留了 [變更內容課程](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05 的明確脈絡與直接生成課程，以及下方的歷史
  項目。SDK 版本未變更，也未新增課程範例。
- 未編輯翻譯檔案。確切的移除項目、替換連結、
  驗證限制和重新產生來源記錄於
  [遷移紀錄](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 範例遷移稽核

針對每個範例進行稽核，並與 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
比對後發現，儲存庫已使用目標 SDK，因此遷移幅度不大。
完整清單和結果列於
[工作中的/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **資料庫實驗課伺服器 (`11-MCPServerHandsOnLabs/solution`)** 不再呼叫
  SDK 已棄用的通訊協定記錄輔助程式。報告工具會透過 Python 的
  模組，將經過清理的資料列數量記錄到 stderr；因為 Logging `logging` 功能已在 2026-07-28 棄用。線路測試和英文實驗課
  文字已同步更新，現在套件在將棄用警告視為錯誤時
  仍可通過。
  棄用警告視為錯誤時仍可通過。
- **TypeScript stdio 伺服器 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  套件說明現在改為標示規格 2026-07-28，而非 2025-11-25。
  程式碼原本就已使用新版 `serveStdio` 進入點。
- SDK 版本未變更；現有固定版本已符合目前的目標。

## 2026 年 12 月 3 日

此日期的項目依時間由新到舊排列。

### Microsoft Foundry Toolbox 涵蓋範圍 (第 1–3 階段)

於 2026 年 12 月 3 日透過三個依序堆疊的 PR 合併：
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (第 1 階段),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (第 2 階段) 以及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (第 3 階段),
每個階段都以之前的階段為基礎。

- **說明 Foundry Toolkit、Toolbox 與 MCP bridge 之間的差異** 內容見課程 3.7 和
  課程 5.13。新增 Foundry Toolkit、Foundry
  Toolbox 和 MCP bridge 的交叉連結詞彙表項目，使
  [詞彙表](./00-Introduction/glossary.md) 共收錄 45 個詞彙 (#1335).
- **新增選修課程 3.16，
  [什麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  標示為 *選修－需要雲端資源*. 課程使用 MCP
  Inspector 和 Python 用戶端列出 toolbox 的工具，並說明 `require_approval=always`
  不會在端點封鎖呼叫，也包含清理步驟。離線
  測試位於 `03-GettingStarted/tests/python/test_toolbox.py`；未進行實際執行
  ，以連線至真實 toolbox (#1336).
- **新增選修課程 5.18，
  [使用 Foundry Toolbox 的代管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  標示為 *選修－需要雲端資源*, 僅提供 Python 和 .NET 範例。呼叫
  端在使用任何需要核准的工具前，都會先詢問使用者；若無人能回覆，則會拒絕呼叫。
  課程也涵蓋版本固定、工具搜尋，以及代表使用者登入，並將
  預覽功能加上標示，也包含
  清理步驟。CI 會執行離線核准測試 (Python 使用 pytest，並以
  .NET smoke runner)執行測試；未以真實 toolbox 進行實際執行
  (#1337).
- **在以下位置將這兩堂課都列為 *選修－需要雲端資源*** ：根目錄 README、
  study guide，以及 Module 03 和 Module 05 的課程清單。每個清單都
  指出課程需要 Azure (付費資源)。範例驗證登錄檔
  (`.github/samples.json`) 現在包含課程 3.16 的 Python 範例及
  課程 5.18 的 .NET 專案，Dependabot 也會檢查
  `05-AdvancedTopics`.
- **主分支驗證:** 在 `main` 提交 `8c13e61`上，
  [範例驗證執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  31 個工作全部通過 (包括 1 個選擇工作和 30 個範例專案工作)。這些工作
  包含 Module 03 的 Python 測試（涵蓋課程 3.16），以及 5.18 的
  Python 和 .NET 工作。
  [CodeQL 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  通過全部六種語言分析。較早兩個合併提交的範例驗證執行
  已取消，因為有新推送時，工作流程會取消正在進行的執行。範例測試皆離線執行；沒有任何測試使用線上
  toolbox、Azure 資源或已部署模型。
  範例測試皆離線執行；沒有任何測試使用線上 toolbox、Azure 資源或已部署模型。
- 尚未測試 Toolbox 與 MCP 的相容性 `2026-07-28` 在本
  課程中。追蹤議題
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)，已
  以後續將與 Toolbox 團隊共同進行驗證的註記結案。此處未記錄任何相容性測試結果。
  此處未記錄任何相容性測試結果。
- 英文來源變更需要自動重新翻譯，包括新
  課程和範例 README。未編輯產生的翻譯內容和翻譯圖片。
  未編輯產生的翻譯內容和翻譯圖片。

### 初學者學習路徑與目前狀態

已透過 PR 合併 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
至 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)，每個領域各一個
PR。這些變更大多是文件更新，但其中四個 PR 也
變更了程式碼、筆記本或測試 (如下所列).

- **重新聚焦根目錄 README** 內容，著重於快速入門、學習目標、五階段
  學習路徑、程度與所需時間，以及必要背景知識。
  維護者狀態相關內容已從學習者文件移出，改列於本
  變更記錄和 [修正報告](./REMEDIATION_REPORT.md).
- <strong>新增詞彙表</strong> 收錄 42 個核心詞彙，位於
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 並更新了
  其中的 [study guide](./study_guide.md) ，加入學習路徑，包括
  快速進修路線 (00、01、03.01、03.02、03.13，接著是 02) 並附上所需時間。
- **修訂全部 13 個模組 (00-12)** 使其適合初學者，並讓目標、
  先決條件和後續步驟更加清楚。每個模組的 PR 都列出已變更的英文
  來源。
- **同步更新課程中的程式碼和測試:**
  - 五種語言的 LLM 用戶端解決方案中，現在都要求核准由模型建議的工具呼叫
    ，而 MCP Apps 課程也標示了其控制項
    (#1332).
  - 簡易驗證的 TypeScript 解決方案會在專用
    模組中處理權杖檔案，並包含權杖測試 (#1332).
  - 新增 Python 計算機測試
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 以及
    資料庫實驗課文件測試
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 修訂兩個 Module 05 筆記本 (#1323) 並更新範例驗證
    登錄檔 (`.github/samples.json`) 及其測試 (#1332).
- **主分支驗證:** 在 `main` 提交 `5fea3b7`上，
  [範例驗證執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  29 個工作全部通過 (包括 1 個選擇工作和 28 個範例專案工作)，而且
  [CodeQL 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  通過全部六種語言分析。這些數量僅涵蓋上述工作流程。
  這不代表每段課程程式碼片段都能執行，也未涵蓋線上
  服務提供者、圖形工具或輔助技術、Windows 權杖檔案
  隱私，或任何安全性警示是否已結案。
- 英文來源變更需要自動重新翻譯。自 12 月 2 日以來尚未合併翻譯變更，
  因此翻譯版本可能落後於這些
  更新。未編輯產生的翻譯內容和翻譯圖片。

### MCP 2026-07-28 遷移、CI 涵蓋範圍與相依性更新

於 2026 年 12 月 3 日透過以下 PR 合併
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 至
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **將 Module 00-12 的第一方課程和範例遷移** 至 MCP
  `2026-07-28`：無狀態請求、 `server/discover`請求中繼資料、
  `resultType`以及修訂後的授權與安全性指引。各模組
  PR： [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)以及
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- <strong>以過時或不受支援的範例</strong> (虛構 API、舊式
  旁路通道，以及不受支援的統計數據與法規遵循聲明) 替換為
  可執行的現行範例。
- <strong>合併各模組範圍的相依性更新</strong> 涵蓋模組 02、03、04，及
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)，以及
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))。Module 04 的
  完整遷移位於 #1301，取代了最小幅度的 #1282 更新。
- <strong>新增範例驗證與更新涵蓋範圍</strong> 位於
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)：新增
  範例登錄檔、依路徑篩選的原生驗證、資訊清單探索，以及
  Dependabot 涵蓋範圍。也新增了 [修正報告](./REMEDIATION_REPORT.md).
  缺少命令、非零結束狀態和未發現測試，都會導致失敗而非
  略過。
- <strong>合併歷史文件更新</strong> 位於
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **合併例行相依性更新:** `@modelcontextprotocol/node` 2.1.0，位於
  CIMD/DCR 驗證範例 (#1304)，Spring Boot starter parent 4.2.0 (#1313),
  以及 pydantic、httpx 和 python-dotenv (#1314 至 #1317).
- 已合併的修補程式並不能證明 GitHub 安全性警示已結案。
  維護者應使用經授權的 Security 索引標籤存取權，確認警示狀態、機密掃描和
  有效的 CodeQL 設定。詳細資訊不會放在此
  公開檔案中。

### 歷史基準與修正導覽

- 將 [稽核報告](./AUDIT_REPORT.md) 標示為 12 月 2 日的歷史
  基準，未改寫原始數量或範例結果。
- 連結至 [修正報告](./REMEDIATION_REPORT.md) ，以查看後續
  變更、目前的驗證涵蓋範圍和剩餘阻礙。這份
  配套文件已透過
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 釐清根目錄 README 和 study guide 中主機、用戶端、伺服器和模型各自的職責。僅憑 SDK 版本無法證明符合規範。
  SDK 版本本身不足以證明符合規範。
- 記錄 12 月 3 日初期分頁式 Dependabot 警示快照 (185
  回傳的記錄中有一筆已修正) ，並標示為歷史快照，而非目前的
  警示狀態。尚未合併的修補程式不代表線上問題已結案；無法存取的機密掃描
  和安全性設定仍未經驗證。

## 2026 年 12 月 2 日

### 驗證稽核與通訊協定釐清

- 新增一份附日期的 [稽核報告](./AUDIT_REPORT.md) ，內容包含官方來源
  基準、範例清單、已觀察到的命令結果、涵蓋缺口和
  優先後續工作。這是部分稽核，不是安全性認證
  ，也不代表所有範例都能運作。
- 修正了 `2026-07-28` MRTR 範例、必要的結果與快取欄位、
  傳輸移除項目、探索需求，以及授權回應中的簽發者
  檢查。釐清回傳狀態的完整性保護與呼叫端綁定。
- 區分刻意保留的舊版 SDK 範例與目前 SDK 的
  可用性，並修正 study guide 中的 Tasks 和 SSE 標示。
- 已準備好分別以模組為範圍的相依性與計算器修正；其
  驗證與合併狀態記錄於稽核報告中，而較晚的遷移
  則記錄於 [補救報告](./REMEDIATION_REPORT.md).
- 也於 12 月 2 日合併：Python 用戶端現在會遵循工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  已修正損壞的進階安全性資源連結
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))；Python
  範例已調整為符合支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))，而
  例行相依性更新已合併 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文原始碼變更需要自動重新翻譯。產生的翻譯
  和翻譯圖片均未編輯。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格調整

將英文課程從候選版本與 `2025-11-25`
基準指南更新為最終 MCP `2026-07-28` 規格。

- <strong>更新</strong>: 目前版本參照、規格連結、無狀態
  要求指南 `server/discover`、Streamable HTTP 標頭和 Tasks
  擴充功能生命週期，涵蓋 38 個英文文件檔案。
- <strong>修正</strong>: Elicitation 現在使用 `elicitation/create`，Sampling 使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 則使用
  `"input_required"`.
- <strong>取代</strong>: 不正確的 Root Context 對話狀態課程，改為
  符合協定規範的 Roots 課程，內容涵蓋資訊性檔案系統提示、
  目前的多次往返流程、安全界線與遷移選項。
- <strong>釐清</strong>: Roots、Sampling、Logging 和 Dynamic Client Registration 已在
  中棄用 `2026-07-28`，並記錄建議的替代方案及最早
  移除日期。
- <strong>標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，並將其保留為舊版
  相容性範例，而非當前實作。
- <strong>安全性指南</strong>: 更新獨立的安全性指南，改用
  每個要求的授權，以及明確的應用程式狀態控制代碼，取代
  已移除的協定工作階段 ID。現在優先採用 Client ID Metadata Documents
  進行註冊，DCR 則僅記錄為相容性方案。
- <strong>輔助資料</strong>: 更新了學習指南、貢獻者檢查清單、
  Publora 案例研究和 APIM 案例研究。APIM 操作指南現在建議使用
  其目前的 Streamable HTTP `/mcp` 端點，取代已棄用的 `/sse`.
- <strong>標準連結</strong>: 將英文
  來源 Markdown 中已停用及草稿規格網址，替換為具版本的 `2026-07-28` 連結，同時保留
  明確指向舊版的連結，以供仍固定使用舊工具的範例參照。
- <strong>穩定檔名</strong>: 重新命名最終規格指南及兩份安全性
  指南，移除候選版本與年份後綴，並更新所有英文
  超連結，改為指向穩定路徑。
- <strong>新增授權範例</strong>: 新增經過測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  ，比較優先採用的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 備援機制。此範例包含 RFC 9728 探索、JWKS
  驗證、每個工具的範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 僅編輯英文原始檔；產生的
  翻譯和翻譯圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 新增模組 08 補充課程：可靠性 Sidecar 與安全重試

新增一堂供會產生真實世界
效果的 MCP 工具使用、與最終 `2026-07-28` 規格一致的廠商中立補充課程。

- <strong>新增</strong>: 此 [可靠性 sidecar 補充課程][reliability-sidecar]
  使用一則支援工單故事、兩張 Mermaid 圖表及重試決策
  流程，說明穩定的操作索引鍵、原子化重複請求受理、
  調解、證據及 Tasks 擴充功能的界線。
- <strong>新增</strong>: 使用 Python 標準函式庫與 SQLite 的故障注入練習
  透過分開的操作與工單資料存放區，示範外部效果已提交後、回應卻遺失的情況。
  六項確定性測試涵蓋天真的
  重複執行、具防護的重新啟動復原、承載資料衝突、快取結果、
  作用中的請求及並行重複請求受理。
- <strong>更新</strong>: 模組 08 現在連結至補充課程，指出
  最終 `2026-07-28` 無狀態要求模型，區分 OpenTelemetry
  可觀測性與已棄用的 MCP Logging 功能，並將其
  通用重試範例限定為唯讀操作。
- <strong>選用</strong>: 此課程將可攜式概念對應至一項附有標籤的社群
  實作，不會要求在練習中使用託管服務或進行網路呼叫。
  。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新增課程：2026-07-28 MCP 規格候選版本

新增即將推出的 `2026-07-28` MCP 規格候選版本 (於 2026 年 5 月 21 日公布；最終版本預定於 2026 年 7 月 28 日發布)，內容摘要自 [官方公告部落格文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。課程的基準仍為 **MCP 規格 2025-11-25** ，直到新版本發布為止，因此本課程呈現的是前瞻性指南，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 完整課程，涵蓋無狀態協定核心 (移除 `initialize` 交握，以及新的 `Mcp-Session-Id`)、新的 `Mcp-Method`/`Mcp-Name` 路由標頭、 `ttlMs`/`cacheScope` 快取中繼資料、中的 W3C Trace Context `_meta`、正式的 Extensions 架構 (MCP Apps 和新的 Tasks 擴充功能)、六項強化授權的 SEP、Roots 的棄用/Sampling/Logging，以及工具結構描述全面改用 JSON Schema 2020-12。
- <strong>更新</strong> ，新增前瞻性提示方塊連結至新課程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本說明、Sampling/Roots/Logging/Tasks 章節，以及「接下來會如何」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示方塊
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示方塊
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示方塊
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用與 Tasks 擴充功能提示方塊
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示方塊
  - [README.md](./README.md)：規格章節中的「展望未來」說明，以及一筆新的 `1.1` 課程模組表項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽中的前瞻性項目符號說明，以及一則附日期的增補說明
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：在無狀態要求模型之前，加入關於 `mcp-session-id` 傳輸對應圖的提示方塊
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：模組概覽中關於 Root Context 的提示方塊/Sampling 棄用與 Tasks 擴充功能
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示方塊

## 2026 年 6 月 24 日

### 新增課程：在 Copilot app 中使用 MCP

- [工具區段](./12-tooling/README.md) 新增工具區段。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格調整與範例驗證

根據目前的 **MCP 規格 2025-11-25** 及最新官方 SDK 驗證課程，接著修正剩餘的過時規格參照，並確認核心範例仍可建置及執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

更新仍宣稱較舊規格版本為 *目前/最新* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 更新「目前標準」橫幅、簡介、核心安全性原則標題、強制需求標題、Microsoft Entra ID 章節、「參考資料與資源」連結，以及結尾的安全性通知 (8 個參照) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 將「其他資源」中的規格連結及「目前標準」橫幅更新為 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 將過時的 `2025-03-26` security-and-trust 連結替換為目前的 2025-11-25 安全性最佳作法頁面
- **03-GettingStarted/14-sampling/README.md**: 將官方 Sampling 文件連結更新為 2025-11-25 版本
- **03-GettingStarted/05-stdio-server/README.md**: 將現在式的「目前 MCP 規格」參照及「其他資源」中的規格連結更新為 2025-11-25 (為求準確，保留了 SSE 棄用的歷史說明)

#### 依據目前 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，沒有型別錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 在隔離環境中驗證 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 通過，且 `FastMCP.list_tools()` 正確回傳 `add` 及 `subtract` 工具
- 確認所有範例 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 都能順利解析為目前的 `1.29.0` ，且沒有破壞性 API 變更

#### 相依性版本固定值調整 (縮小版本差距)

提升過時的 SDK 版本固定值，使每個範例都使用目前的 MCP 版本，並符合整個儲存庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 將 `@modelcontextprotocol/sdk` 從 `^1.8.0` → `>=1.26.0` 升級，並更新過時的 `"updated for MCP 2025-06-18"` 套件描述為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 和 **lab4/code/github_mcp_server/pyproject.toml**: 將精確版本固定值 `mcp==1.23.0` → `mcp>=1.26.0`升級；重新產生兩個 `uv.lock` 檔案 (`uv lock`) ，讓鎖定檔解析為目前的 `mcp 1.27.2` ，並與資訊清單保持同步

#### 課程差距分析 — 最新規格功能涵蓋範圍

已確認課程涵蓋 MCP 2025-11-25 新增/擴充的所有基本元件，因此沒有遺漏的內容：
- **Sampling**: 課程 03-GettingStarted/14-sampling 及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已記錄於 01-CoreConcepts 和 05-AdvancedTopics/mcp-protocol-features
- **Roots**: 已記錄於 00-Introduction、01-CoreConcepts 和 05-AdvancedTopics/mcp-root-contexts
- **Tasks (實驗性長時間執行作業)**: 已記錄於 01-CoreConcepts 和 05-AdvancedTopics/mcp-protocol-features
- <strong>工具註解</strong> (`readOnlyHint` / `destructiveHint`)：已記錄於 01-CoreConcepts 和 05-AdvancedTopics/mcp-protocol-features

### 安全性強化與相依性弱點修補

全面檢查所有相依性資訊清單及範例原始碼，接著修補所有回報的 npm 安全性公告和一項程式碼層級問題。修補後， `npm audit` 報告顯示 **0 個弱點** 於每個已稽核的目錄中。

#### npm 相依性弱點 (傳遞性) — 已修正

已稽核所有 15 個已提交的 `package-lock.json` 檔案。弱點僅限於 MCP Inspector 開發工具、OpenAI 用戶端及 MCP SDK 所引入的傳遞性相依性；目前均已修正，且範例不受影響：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 與 **lab3/code/weather_mcp/inspector**: 已升級 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，清除了隨附的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 及 `ws` 。新增 npm `overrides` 項目，強制使用已修補的 `shell-quote@1.8.4` ，以消除由 `concurrently`引入的剩餘重大安全公告；並重新產生兩個鎖定檔 (目前有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 已將傳遞相依性 `qs` (中度) 更新至已修補版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 已將傳遞相依性 `hono` (中度) 更新至已修補版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 已將傳遞相依性 `form-data` (高) 更新至已修補版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 產生缺少的 `package-lock.json` ，讓專案可重現且可稽核 (0 個漏洞)

#### 程式碼層級安全性修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` 來自 `open_in_vscode` 工具的項目。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會讓資料夾路徑中的 Shell 中繼字元被 `cmd.exe` (命令注入攻擊向量)解讀。現在會直接啟動解析後的 `Code.exe` ，並將資料夾作為引數傳入——不使用 Shell——功能等效且安全

#### Python 相依性稽核

- 已使用 `pip-audit`. `05-AdvancedTopics` 稽核所有 Python requirements 集合，並 `03-GettingStarted/samples/python` 回報 <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本範圍會解析至目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 指出傳遞相依性 **`werkzeug` 3.1.1** 有三項 `safe_join` Windows 裝置名稱阻斷服務公告—— `CVE-2025-66221`, `CVE-2026-21860`，且 `CVE-2026-27199` (全都已在 3.1.6 修正)。新增明確的安全性固定版本 `werkzeug>=3.1.6` ，以確保解析至已修補版本；並使用 `chainlit` / `mcp` / `semantic-kernel` 堆疊確認此限制可順利解析

### 產品名稱重新命名

已更新所有課程內容，以反映 Microsoft 產品重新命名：

#### SUPPORT.md
- **已更新 Discord 社群連結**: AGENTS.md
- **已更新 Discord 伺服器參照**: README.md
- <strong>已更新技術生態系統參照</strong>: 已更新案例研究參照
- **study_guide.md**: 已更新案例研究參照
- **05-AdvancedTopics/README.md**: 已更新模組 5.13 的標題和說明
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題和說明
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已更新完整模組標題和內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交互參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究參照
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章和功能
- **08-BestPractices/README.md**: 已更新 Discord 社群連結
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 頻道參照
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署參照
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服務表格
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新資源參照

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: 已更新主要課程參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模組標題、概觀和所有模組標頭
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新標題、學習目標、設定指示和資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新標題、學習目標、MCP 主機表格和交互參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新標題、徽章、先決條件和資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 參照和意見回饋連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件和擴充功能參照

---

## 2026 年 4 月 11 日

### 新增課程、文件修正與相依性更新

#### 新增課程內容

**模組 05 - 進階主題**
- **課程 5.17：使用 MCP 進行對抗式多代理程式推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：新增完整指南，介紹多代理程式系統的對抗辯論模式
  - Mermaid 架構圖：兩個代理程式 → 共用 MCP 伺服器 → 辯論逐字稿 → 評審 → 判決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 對立的系統提示 (支持 / 反對 / 評審) 並明確規定工具使用要求
  - 以 Python、TypeScript 和 C 撰寫的辯論協調器# 用於管理回合並轉送論點
  - MCP `ClientSession` 協調器連接至實際工具呼叫的接線
  - 使用案例表格 (幻覺偵測、威脅建模、API 設計審查、事實查證、技術選型)
  - 安全性考量：沙箱執行、工具呼叫驗證、速率限制、稽核記錄
  - 包含三個實務情境的結構化練習 (程式碼審查、架構決策、內容審核)

#### 文件修正

**模組 03 - 入門**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸執行個體 (`new StdioServerTransport()`) 以及 `server.connect(transport)` 呼叫，使其與同一節中的 Python 和 .NET 範例一致
- **14-sampling/README.md**: 修正錯字——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主要 README.md**
- 新增項目 5.17 (使用 MCP 進行對抗式多代理程式推理) 至課程表，並附上新課程的直接連結

**05-AdvancedTopics/README.md**
- 在課程表中新增課程 5.17 項目

**study_guide.md**
- 在心智圖和進階主題的文字說明中新增「對抗式多代理程式推理」主題

#### 程式碼與安全性修正

**模組 05 - 對抗式代理程式 (`mcp-adversarial-agents`)**
- **安全性修正 — 命令注入**: 已將 `execSync` Shell 插值改為 `execFile` + `promisify` 用於 TypeScript `run_python` 工具，消除了命令注入攻擊面 (由 LLM 控制的程式碼現在會以字面 argv 元素傳入，不涉及 Shell)
- **MCP 工具迴圈接線**: 已更新 Python 辯論協調器，改為使用 `AsyncAnthropic` 用戶端 (取代會阻塞的同步 `Anthropic`)，並將即時的 `ClientSession` 直接傳給每個代理程式回合，透過 `session.list_tools()` 在每個回合擷取工具定義，並透過 `tool_use` 在迴圈中分派 `session.call_tool()` 區塊，直到模型輸出最終文字回應

#### 相依性更新

- 已升級 `hono` ，並套用至多個套件，版本為 4.12.12 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件從 1.19.11 更新至 1.19.13
- 已升級 `cryptography` Python 套件從 46.0.5 更新至 46.0.7 (10-StreamliningAIWorkflows 的實驗 3 和 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 從 4.17.23 更新至 4.18.1

#### 翻譯

- 已將 48 種以上語言的翻譯同步至最新原始內容 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全存放庫驗證與導覽改善

#### 新增課程內容

**模組 03 - 入門**
- **12-mcp-hosts/README.md**: 全新完整的 MCP 主機設定指南
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題疑難排解
  - 主機設定安全性最佳做法

- **13-mcp-inspector/README.md**: 全新 MCP Inspector 除錯指南
  - 安裝方式 (npx、全域 npm、從原始程式碼安裝)
  - 透過 stdio 和 HTTP 連線至伺服器/SSE
  - 測試工具、資源和提示工作流程
  - VS Code 與 MCP Inspector 整合
  - 常見除錯情境及解決方案

**模組 04 - 實務實作**
- **pagination/README.md**: 全新分頁實作指南
  - Python、TypeScript、Java 中以游標為基礎的分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**模組 05 - 進階主題**
- **mcp-protocol-features/README.md**: 全新深入解析協定功能
  - 進度通知實作
  - 要求取消模式
  - 使用 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 使用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (已更新 24 個以上的檔案)

**主要模組 README**
 現在同時連結至第一堂課程和下一個模組

**02-Security 子檔案**
- 所有 5 份補充安全性文件現在都有「接下來的內容」導覽：

**09-CaseStudy 檔案**
- 所有案例研究檔案現在都有循序導覽：

**10-StreamliningAI Labs**
已在模組 10 概觀和模組 11 中新增「接下來的內容」章節

#### 程式碼與內容修正

**SDK 與相依性更新**
已修正空白的 openai 版本，改為 `^4.95.0`
已將 SDK 從 `^1.8.0` 更新至 `>=1.26.0`
已將 mcp 版本固定更新為 `>=1.26.0`

<strong>程式碼修正</strong>
已修正無效的模型 `gpt-4o-mini` 改為 `gpt-4.1-mini`

<strong>內容修正</strong>
已修正失效連結 `READMEmd` → `README.md`、修正課程標頭 `Module 1-3` → `Module 0-3`、修正區分大小寫的路徑
已移除損毀的重複案例研究 5 內容

<strong>初學者指引改善</strong>
已為初學者新增適當的介紹、學習目標和先決條件

#### 課程更新

**主要 README.md**
- 新增項目 3.12 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (協定功能) 至課程表

**模組 README**
在課程清單中新增課程 12 和 13
新增實用指南章節，並加入分頁連結
新增課程 5.15 (自訂傳輸) 和 5.16 (協定功能)

**study_guide.md**
- 已更新心智圖，納入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、協定功能深入解析

## 2026 年 1 月 28 日

### MCP 規格 2025-11-25 符合性檢視

#### 核心概念強化 (01-CoreConcepts/)
- **新的用戶端基本功能 - Roots**: 新增 Roots 用戶端基本功能的完整文件，讓伺服器能夠理解檔案系統界限和存取權限
- <strong>工具註解</strong>: 新增工具行為註解的文件 (`readOnlyHint`, `destructiveHint`) 以利做出更好的工具執行決策
- **Sampling 中的工具呼叫**: 已更新 Sampling 文件，納入 `tools` 和 `toolChoice` 參數，以便在 Sampling 要求期間由模型驅動工具叫用
- **URL 模式引導**: 新增以 URL 為基礎的引導文件，說明由伺服器啟動的外部網頁互動
- **工作項目 (實驗性)**: 新增章節，說明實驗性 Tasks 功能，涵蓋耐久執行包裝器與延遲結果擷取
- <strong>圖示支援</strong>: 註明工具、資源、資源範本和提示現在都可以將圖示納入其他中繼資料

#### 文件更新
- **README.md**: 新增 MCP Specification 2025-11-25 版本參照與依日期版本控管的說明
- **study_guide.md**: 更新課程地圖，在核心概念章節納入 Tasks 和 Tool Annotations；更新文件時間戳記

#### 規格遵循驗證
- <strong>通訊協定版本</strong>: 確認所有文件中的參照皆指向目前的 MCP Specification 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件正確性
- <strong>基本元件文件</strong>: 驗證伺服器基本元件 (Resources、Prompts、Tools) 以及用戶端基本元件 (Sampling、Elicitation、Logging、Roots)
- <strong>傳輸機制</strong>: 驗證 STDIO 和 Streamable HTTP 傳輸文件的正確性
- <strong>安全性指引</strong>: 確認內容符合目前的 MCP Security Best Practices 文件

#### MCP 2025-11-25 已記錄的重要功能
- **OpenID Connect 探索**: 透過 OIDC 探索驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級系統**: 正式化 SDK 功能支援與維護的要求
- <strong>治理架構</strong>: 正式化 MCP 治理中的工作小組和興趣小組

### 安全性文件重大更新 (02-Security/)

#### MCP Security Summit 工作坊 (Sherpa) 整合
- <strong>新增實作訓練資源</strong>: 新增完整整合內容，納入 [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) 涵蓋所有安全性文件
- <strong>探險路線涵蓋範圍</strong>: 記錄從大本營到山頂的完整營地間行進路線
- **OWASP 一致性**: 所有安全性指引現在都對應至 OWASP MCP Azure Security Guide 中的風險

#### 整合 OWASP MCP Top 10
- <strong>新增章節</strong>: 在主要的 Security README 中新增含 Azure 緩解措施的 OWASP MCP Top 10 安全風險表格
- <strong>以風險為基礎的文件</strong>: 更新 mcp-security-controls-2025.md，為各安全性領域加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure Security Guide 的參考架構與實作模式

#### 更新的安全性檔案
- **README.md**: 新增 Sherpa 工作坊概覽、探險路線表、OWASP MCP Top 10 風險摘要及實作訓練章節
- **mcp-security-controls-2025.md**: 將標頭更新為 2026 年 2 月，新增 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致的問題
- **mcp-security-best-practices-2025.md**: 新增 Sherpa 和 OWASP 資源章節，更新時間戳記
- **mcp-best-practices.md**: 新增包含 Sherpa 和 OWASP 連結的實作訓練章節
- **azure-content-safety-implementation.md**: 新增 OWASP MCP06 參照、Sherpa 營地 3 一致性說明及其他資源章節

#### 新增的資源連結
- [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 個別 OWASP MCP 風險頁面 (MCP01-MCP10)

### 全課程範圍皆符合 MCP Specification 2025-11-25

#### 模組 03 - 開始使用
- **SDK 文件**: 將 Go SDK 新增至官方 SDK 清單；更新所有 SDK 參照，使其符合 MCP Specification 2025-11-25
- <strong>傳輸方式釐清</strong>: 更新 STDIO 和 HTTP Streaming 傳輸說明，並明確引用規格

#### 模組 04 - 實作練習
- **SDK 更新**: 新增 Go SDK；更新 SDK 清單並引用規格版本
- <strong>授權規格</strong>: 將 MCP Authorization 規格連結更新至目前的 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 新增 MCP Specification 2025-11-25 新功能的說明 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>安全性資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 新增 Swift 和 Rust SDK；將規格連結更新至 2025-11-25 版本
- <strong>規格參照</strong>: 將 MCP Specification 連結更新為直接連至規格的網址

#### 模組 07 - 早期採用的經驗
- <strong>資源更新</strong>: 在其他資源中新增 MCP Specification 2025-11-25 連結和 OWASP MCP Top 10

#### 模組 08 - 最佳做法
- <strong>規格版本</strong>: 將 MCP Specification 參照更新至 2025-11-25
- <strong>安全性資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊

#### 模組 10 - 簡化 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章從 SDK 版本 (1.9.3) 改為規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP Specification 連結；新增 OWASP MCP Top 10

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP Specification 連結更新至 2025-11-25 版本
- <strong>安全性資源</strong>: 將 OWASP MCP Top 10 新增至官方資源

## 2025 年 12 月 18 日

### 安全性文件更新 - MCP Specification 2025-11-25

#### MCP 安全性最佳做法 (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>通訊協定版本更新</strong>: 更新為參照最新的 MCP Specification 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照從 2025-06-18 更新為 2025-11-25
  - 將文件日期參照從 2025 年 8 月 18 日更新為 2025 年 12 月 18 日
  - 確認所有規格網址皆指向目前的文件
- <strong>內容驗證</strong>: 依據最新標準全面驗證安全性最佳做法
  - **Microsoft 安全性解決方案**: 確認 Prompt Shields 的術語和連結皆為最新 (先前稱為「越獄風險偵測」)，以及 Azure Content Safety、Microsoft Entra ID 和 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認符合最新的 OAuth 安全性最佳做法
  - **OWASP 標準**: 驗證 OWASP Top 10 for LLMs 參照仍為最新
  - **Azure 服務**: 確認所有 Microsoft Azure 文件連結和最佳做法
- <strong>標準一致性</strong>: 確認所有參照的安全性標準皆為最新
  - NIST AI 風險管理架構
  - ISO 27001:2022
  - OAuth 2.1 安全性最佳做法
  - Azure 安全性與合規性架構
- <strong>實作資源</strong>: 驗證所有實作指南連結和資源
  - Azure API Management 驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 秘密管理
  - DevSecOps 管線與監視解決方案

### 文件品質保證
- <strong>規格遵循</strong>: 確保所有 MCP 強制性安全性要求 (MUST/MUST NOT) 皆符合最新規格
- <strong>資源時效性</strong>: 驗證所有連至 Microsoft 文件、安全性標準和實作指南的外部連結
- <strong>最佳做法涵蓋範圍</strong>: 確認完整涵蓋驗證、授權、AI 特定威脅、供應鏈安全性和企業模式

## 2025 年 10 月 6 日

### 擴充「開始使用」章節 – 進階伺服器使用方式與簡易驗證

#### 進階伺服器使用方式 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 介紹進階 MCP 伺服器使用方式的完整指南，涵蓋一般伺服器和低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 針對這兩種方式提供詳細比較，以及 Python 和 TypeScript 程式碼範例。
  - <strong>以處理常式為基礎的設計</strong>: 說明以處理常式為基礎的工具/資源/提示管理方式，協助建置可擴充且彈性的伺服器實作。
  - <strong>實用模式</strong>: 說明進階功能與架構中，低階伺服器模式具有優勢的實際情境。

#### 簡易驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步說明如何在 MCP 伺服器中實作簡易驗證。
  - <strong>驗證概念</strong>: 清楚說明驗證與授權的差異，以及認證資料的處理方式。
  - <strong>基本驗證實作</strong>: 以中介軟體為基礎的 Python 驗證模式 (Starlette) 和 TypeScript (Express)，並附上程式碼範例。
  - <strong>邁向進階安全性</strong>: 提供從簡易驗證開始，逐步進階至 OAuth 2.1 和 RBAC 的指引，並附上進階安全性模組的參照。

這些新增內容提供實用的操作指引，協助建置更穩健、安全且彈性的 MCP 伺服器實作，並銜接基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 完整實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗室學習路徑**: 新增完整實作課程，學習建置整合 PostgreSQL 資料庫、可用於正式環境的 MCP 伺服器
  - <strong>真實世界實作</strong>: 以 Zava Retail 分析使用案例示範企業級模式
  - <strong>循序漸進的學習安排</strong>:
    - **實驗室 00-03：基礎** - 簡介、核心架構、安全性與多租用戶、環境設定
    - **實驗室 04-06：建置 MCP 伺服器** - 資料庫設計與結構描述、MCP 伺服器實作、工具開發  
    - **實驗室 07-09：進階功能** - 語意搜尋整合、測試與偵錯、VS Code 整合
    - **實驗室 10-12：正式環境與最佳做法** - 部署策略、監視與可觀測性、最佳做法與最佳化
  - <strong>企業級技術</strong>: FastMCP 架構、搭配 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語意搜尋、多租用戶資料存取、向量嵌入、即時監視

#### 術語標準化 - 將模組改稱實驗室
- <strong>全面更新文件</strong>: 系統性更新 11-MCPServerHandsOnLabs 中的所有 README 檔案，將「Module」改為「Lab」
  - <strong>章節標題</strong>: 將 13 個實驗室中的「本模組涵蓋內容」更新為「本實驗室涵蓋內容」
  - <strong>內容說明</strong>: 在整份文件中將「本模組提供……」改為「本實驗室提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」 
  - <strong>導覽連結</strong>: 在交互參照和導覽中，將所有「Module XX:」改為「Lab XX:」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」
  - <strong>保留技術參照</strong>: 保留組態檔案中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 強化學習指南 (study_guide.md)
- <strong>視覺化課程地圖</strong>: 新增「11. 資料庫整合實驗室」章節，以完整的實驗室架構圖呈現內容
- <strong>存放庫結構</strong>: 將十個主要章節更新為十一個，並詳細說明 11-MCPServerHandsOnLabs
- <strong>學習路徑指引</strong>: 強化導覽說明，涵蓋 00-11 章節
- <strong>技術涵蓋範圍</strong>: 新增 FastMCP、PostgreSQL 和 Azure 服務整合的詳細資訊
- <strong>學習成果</strong>: 強調可用於正式環境的伺服器開發、資料庫整合模式及企業安全性

#### 強化主要 README 結構
- <strong>以實驗室為基礎的術語</strong>: 更新 11-MCPServerHandsOnLabs 中的主要 README.md，一致採用「Lab」結構
- <strong>學習路徑組織方式</strong>: 清楚呈現從基礎概念、進階實作到正式環境部署的循序進展
- <strong>著重真實情境</strong>: 強調以企業級模式和技術進行實作學習

### 改善文件品質與一致性
- <strong>強調實作學習</strong>: 在整份文件中強化以實驗室為基礎的實作方式
- <strong>著重企業模式</strong>: 凸顯可用於正式環境的實作和企業安全性考量
- <strong>技術整合</strong>: 完整涵蓋新式 Azure 服務與 AI 整合模式
- <strong>學習進程</strong>: 從基本概念到正式環境部署的清晰結構化路徑

## 2025 年 9 月 26 日

### 強化案例研究 - 整合 GitHub MCP Registry

#### 案例研究 (09-CaseStudy/) - 著重生態系發展
- **README.md**: 大幅擴充，新增完整的 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增完整案例研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索與部署方面的零散問題
    - <strong>解決方案架構</strong>: GitHub 採用集中式登錄的方法，並支援一鍵安裝至 VS Code
    - <strong>業務影響</strong>: 開發人員上手速度和生產力的可量化改善
    - <strong>策略價值</strong>: 著重模組化代理程式部署和跨工具互通性
    - <strong>生態系發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化案例研究結構</strong>: 以一致格式更新全部七個案例研究，並補上完整說明
    - Azure AI Travel Agents：著重多代理程式協調
    - Azure DevOps 整合：著重工作流程自動化
    - 即時文件擷取：Python 主控台用戶端實作
    - 互動式學習計畫產生器：Chainlit 對話式網頁應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>完整結論</strong>: 重寫結論章節，強調涵蓋多個 MCP 實作面向的七個案例研究
    - 企業整合、多代理協作、開發者生產力
    - 生態系發展、教育應用分類
    - 深入解析架構模式、實作策略與最佳實務
    - 強調 MCP 是成熟且可用於正式環境的通訊協定

#### 學習指南更新 (study_guide.md)
- <strong>視覺化課程地圖</strong>: 更新心智圖，在案例研究區段加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 從一般性描述擴充為七個完整案例研究的詳細說明
- <strong>儲存庫結構</strong>: 更新第 10 節，反映完整的案例研究涵蓋範圍與具體實作細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日的項目，記錄 GitHub MCP Registry 的加入與案例研究強化
- <strong>日期更新</strong>: 更新頁尾時間戳記以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改進
- <strong>一致性強化</strong>: 統一所有七個範例的案例研究格式與結構
- <strong>完整涵蓋</strong>: 案例研究現涵蓋企業、開發者生產力與生態系發展情境
- <strong>策略定位</strong>: 強化 MCP 作為代理式系統部署基礎平台的定位
- <strong>資源整合</strong>: 更新其他資源，加入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴充 - 自訂傳輸與脈絡工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) - 全新進階實作指南
- **README.md**: 自訂 MCP 傳輸機制的完整實作指南
  - **Azure Event Grid 傳輸**: 完整的無伺服器事件驅動傳輸實作
    - C#、TypeScript 和 Python 範例，並整合 Azure Functions
    - 適用於可擴充 MCP 解決方案的事件驅動架構模式
    - Webhook 接收器與推送式訊息處理
  - **Azure Event Hubs 傳輸**: 高輸送量串流傳輸實作
    - 適用於低延遲情境的即時串流功能
    - 分割策略與檢查點管理
    - 訊息批次處理與效能最佳化
  - <strong>企業整合模式</strong>: 可用於正式環境的架構範例
    - 透過多個 Azure Functions 分散式處理 MCP
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性與錯誤處理策略
  - <strong>安全性與監控</strong>: Azure Key Vault 整合與可觀測性模式
    - 受控識別驗證與最低權限存取
    - Application Insights 遙測與效能監控
    - 斷路器與容錯模式
  - <strong>測試架構</strong>: 自訂傳輸的完整測試策略
    - 使用測試替身與模擬架構進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能與負載測試注意事項

#### 脈絡工程 (05-AdvancedTopics/mcp-contextengineering/) - 新興 AI 領域
- **README.md**: 完整探討脈絡工程這個新興領域
  - <strong>核心原則</strong>: 完整的脈絡共用、行動決策感知與脈絡視窗管理
  - **MCP 通訊協定的一致性**: MCP 設計如何因應脈絡工程挑戰
    - 脈絡視窗限制與漸進式載入策略
    - 相關性判定與動態脈絡擷取
    - 多模態脈絡處理與安全性考量
  - <strong>實作方法</strong>: 單一執行緒與多代理架構
    - 脈絡分塊與優先順序設定技巧
    - 漸進式脈絡載入與壓縮策略
    - 分層脈絡方法與擷取最佳化
  - <strong>衡量架構</strong>: 用於評估脈絡效能的新興指標
    - 輸入效率、效能、品質與使用者體驗考量
    - 脈絡最佳化的實驗方法
    - 失敗分析與改進方法

#### 課程導覽更新 (README.md)
- <strong>強化模組結構</strong>: 更新課程表，加入新的進階主題
  - 新增脈絡工程 (5.14) 與自訂傳輸 (5.15) 項目
  - 所有模組皆採用一致的格式與導覽連結
  - 更新說明以反映目前內容範圍

### 目錄結構改進
- <strong>命名標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，使其與其他進階主題資料夾一致
- <strong>內容組織</strong>: 所有 05-AdvancedTopics 資料夾現在皆採用一致的命名模式 (mcp-[topic])

### 文件品質提升
- **符合 MCP 規格**: 所有新內容皆參照最新版 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: 完整的程式碼範例，涵蓋 C#、TypeScript 和 Python
- <strong>企業導向</strong>: 全篇採用可用於正式環境的模式，並整合 Azure 雲端
- <strong>視覺化文件</strong>: 使用 Mermaid 圖表呈現架構與流程

## 2025 年 8 月 18 日

### 文件全面更新 - MCP 2025-06-18 標準

#### MCP 安全性最佳實務 (02-Security/) - 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面重寫，並符合 MCP Specification 2025-06-18
  - <strong>強制性要求</strong>: 新增明確的 MUST/和 MUST NOT 要求，取自官方規格並搭配清楚的視覺標示
  - **12 項核心安全實務**: 從 15 項清單重新整理為完整的安全領域
    - 權杖安全性與驗證，並整合外部身分識別提供者
    - 工作階段管理與傳輸安全性，並納入密碼編譯要求
    - AI 專屬威脅防護，並整合 Microsoft Prompt Shields
    - 存取控制與權限，並遵循最低權限原則
    - 內容安全與監控，並整合 Azure Content Safety
    - 供應鏈安全性，並全面驗證元件
    - OAuth 安全性與混淆代理程式防護，並採用 PKCE 實作
    - 事件回應與復原，並提供自動化功能
    - 法規遵循與治理，並符合相關法規
    - 進階安全性控制，並採用零信任架構
    - Microsoft 安全性生態系整合，並提供完整解決方案
    - 透過適應性實務持續演進安全性
  - **Microsoft 安全性解決方案**: 強化 Prompt Shields、Azure Content Safety、Entra ID 和 GitHub Advanced Security 的整合指南
  - <strong>實作資源</strong>: 依官方 MCP 文件、Microsoft 安全性解決方案、安全性標準和實作指南分類的完整資源連結

#### 進階安全性控制 (02-Security/) - 企業級實作
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改版，採用企業級安全性架構
  - **9 個完整安全性領域**: 從基本控制措施擴充為詳細的企業架構
    - 進階驗證與授權，並整合 Microsoft Entra ID
    - 權杖安全性與防止權杖直通控制，並進行完整驗證
    - 工作階段安全性控制，並防止工作階段劫持
    - AI 專屬安全性控制，並防止提示注入與工具投毒
    - 混淆代理程式攻擊防護，並確保 OAuth Proxy 安全性
    - 工具執行安全性，並採用沙箱與隔離機制
    - 供應鏈安全性控制，並驗證相依性
    - 監控與偵測控制，並整合 SIEM
    - 事件回應與復原，並提供自動化功能
  - <strong>實作範例</strong>: 新增詳細的 YAML 設定區塊與程式碼範例
  - **Microsoft 解決方案整合**: 完整涵蓋 Azure 安全性服務、GitHub Advanced Security 與企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) - 可用於正式環境的實作
- **README.md**: 全面重寫，聚焦企業安全性實作
  - <strong>符合最新版規格</strong>: 更新為 MCP Specification 2025-06-18，並納入強制性安全要求
  - <strong>強化驗證</strong>: 整合 Microsoft Entra ID，並提供完整的 .NET 與 Java Spring Security 範例
  - **AI 安全性整合**: 實作 Microsoft Prompt Shields 和 Azure Content Safety，並提供詳細的 Python 範例
  - <strong>進階威脅緩解</strong>: 完整的實作範例，涵蓋
    - 使用 PKCE 與使用者同意驗證防止混淆代理程式攻擊
    - 透過受眾驗證與安全權杖管理防止權杖直通
    - 透過密碼編譯綁定與行為分析防止工作階段劫持
  - <strong>企業安全性整合</strong>: Azure Application Insights 監控、威脅偵測管線與供應鏈安全性
  - <strong>實作檢查清單</strong>: 清楚區分強制性與建議採用的安全性控制措施，並說明 Microsoft 安全性生態系的優勢

### 文件品質與標準一致性
- <strong>規格參考資料</strong>: 將所有參考資料更新為最新版 MCP Specification 2025-06-18
- **Microsoft 安全性生態系**: 強化所有安全性文件中的整合指南
- <strong>實務實作</strong>: 新增 .NET、Java 和 Python 的詳細程式碼範例與企業模式
- <strong>資源組織</strong>: 完整分類官方文件、安全性標準與實作指南
- <strong>視覺標示</strong>: 清楚標示強制性要求與建議實務


#### 核心概念 (01-CoreConcepts/) - 全面現代化
- <strong>通訊協定版本更新</strong>: 更新為參照最新版 MCP Specification 2025-06-18，並採用日期式版本控制 (YYYY-MM-DD 格式)
- <strong>架構調整</strong>: 強化 Hosts、Clients 和 Servers 的說明，以反映目前的 MCP 架構模式
  - 明確定義 Hosts 為協調多個 MCP 用戶端連線的 AI 應用程式
  - 說明 Clients 是維持與伺服器一對一關係的通訊協定連接器
  - 補充 Servers 的本機與遠端部署情境
- <strong>原語重整</strong>: 全面改版伺服器與用戶端原語
  - 伺服器原語：資源 (資料來源)、提示 (範本)、工具 (可執行函式) 並附上詳細說明與範例
  - 用戶端原語：取樣 (LLM 續寫)、引導式輸入 (使用者輸入)、記錄 (偵錯/監控)
  - 更新內容，反映目前的探索 (`*/list`)、擷取 (`*/get`)與執行 (`*/call`) 模式方法
- <strong>通訊協定架構</strong>: 介紹雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，並具備生命週期管理與原語
  - 傳輸層：STDIO (本機) 與含 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全性架構</strong>: 完整的安全性原則，包括明確的使用者同意、資料隱私保護、工具執行安全性與傳輸層安全性
- <strong>通訊模式</strong>: 更新通訊協定訊息，呈現初始化、探索、執行與通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映目前的 MCP SDK 模式

#### 安全性 (02-Security/) - 全面安全性改版  
- <strong>標準一致性</strong>: 全面符合 MCP Specification 2025-06-18 的安全性要求
- <strong>驗證機制演進</strong>: 記錄從自訂 OAuth 伺服器演進至委派給外部身分識別提供者的過程 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 擴充對現代 AI 攻擊途徑的涵蓋範圍
  - 提供詳細的提示注入攻擊情境與真實案例
  - 工具投毒機制與「拉高地毯」攻擊模式
  - 脈絡視窗投毒與模型混淆攻擊
- **Microsoft AI 安全性解決方案**: 完整涵蓋 Microsoft 安全性生態系
  - AI Prompt Shields，具備進階偵測、聚焦標示與分隔符技巧
  - Azure Content Safety 整合模式
  - 用於供應鏈防護的 GitHub Advanced Security
- <strong>進階威脅緩解</strong>: 詳細的安全性控制措施，涵蓋
  - MCP 專屬攻擊情境中的工作階段劫持，以及密碼編譯工作階段 ID 要求
  - MCP Proxy 情境中的混淆代理程式問題，以及明確的同意要求
  - 權杖直通漏洞，以及強制驗證控制措施
- <strong>供應鏈安全性</strong>: 擴大 AI 供應鏈涵蓋範圍，包括基礎模型、嵌入服務、脈絡提供者與第三方 API
- <strong>基礎安全性</strong>: 強化與企業安全性模式的整合，包括零信任架構與 Microsoft 安全性生態系
- <strong>資源組織</strong>: 依類型分類的完整資源連結 (官方文件、標準、研究、Microsoft 解決方案、實作指南)

### 文件品質改進
- <strong>結構化學習目標</strong>: 強化學習目標，提供明確且可執行的成果 
- <strong>交叉參照</strong>: 新增相關安全性與核心概念主題之間的連結
- <strong>最新資訊</strong>: 將所有日期參照與規格連結更新為現行標準
- <strong>實作指南</strong>: 在兩個章節中新增具體且可執行的實作指南

## 2025 年 7 月 16 日

### README 與導覽改進
- 全面重新設計 README.md 中的課程導覽
- 將 `<details>` 標籤替換為更易於使用的表格格式
- 在新的「alternative_layouts」資料夾中建立替代版面配置選項
- 新增卡片式、分頁式與手風琴式導覽範例
- 更新儲存庫結構章節，納入所有最新檔案
- 強化「如何使用本課程」章節，提供明確建議
- 更新 MCP 規格連結，指向正確的 URL
- 新增脈絡工程章節 (5.14) 至課程結構

### 學習指南更新
- 全面修訂學習指南，使其符合目前的儲存庫結構
- 新增 MCP 用戶端與工具，以及熱門 MCP 伺服器等章節
- 更新視覺化課程地圖，正確呈現所有主題
- 強化進階主題說明，涵蓋所有專門領域
- 更新案例研究章節，以反映實際範例
- 新增這份完整的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 新增 MCP 圖像生成伺服器的詳細資訊
- 新增在 VSCode 中使用 Claude 的完整章節
- 新增 Cline 終端機用戶端的設定與使用說明
- 更新 MCP 用戶端章節，納入所有熱門用戶端選項
- 強化貢獻範例，提供更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 以一致的命名方式整理所有專門主題資料夾
- 新增脈絡工程教材與範例
- 新增 Foundry 代理程式整合文件
- 強化 Entra ID 安全性整合文件

## 2025 年 6 月 11 日

### 初始建立
- 發布第一版「MCP 初學者課程」
- 為全部 10 個主要章節建立基本架構
- 新增視覺化課程地圖，方便瀏覽
- 新增以多種程式語言撰寫的初始範例專案

### 開始使用 (03-GettingStarted/)
- 建立第一個伺服器實作範例
- 新增用戶端開發指南
- 納入 LLM 用戶端整合說明
- 新增 VS Code 整合文件
- 實作伺服器傳送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 新增用戶端－伺服器架構的詳細說明
- 建立關於重要通訊協定元件的文件
- 記錄 MCP 中的訊息模式

## 2025 年 5 月 23 日

### 儲存庫結構
- 以基本資料夾結構初始化儲存庫
- 為各主要章節建立 README 檔案
- 建立翻譯基礎架構
- 新增圖片素材和圖表

### 文件
- 建立初版 README.md，概述課程內容
- 新增 CODE_OF_CONDUCT.md 和 SECURITY.md
- 建立 SUPPORT.md，提供取得協助的指引
- 建立初步的學習指南架構

## 2025 年 4 月 15 日

### 規劃與架構
- 初步規劃「MCP 初學者課程」
- 定義學習目標和目標對象
- 規劃課程的 10 個章節架構
- 為範例和案例研究制定概念架構
- 為重要概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->