# 變更記錄：MCP 入門課程

本文件記錄 Model Context Protocol (MCP) 入門課程的所有重大變更。變更按倒序排列 (最新變更列於最前).

## 2026年12月10日

### 更新工具、模型範例及相依項目

- 新增可選的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可丟棄的存放庫，以及 Python stdio 用戶端和伺服器。內容
  說明程序權限、本機快取和模型資料暴露風險。
- 更新目前的 Inspector 指引及可執行命令，以使用已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受到
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  影響。歷史驗證記錄會保留測試時使用的版本。
- Foundry Toolbox 設定中的已棄用模型範例已替換
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  中的範例已改為 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  effort，而非 temperature，並說明輸出 token 限制。
- 更新受影響範例中的 OpenAI、httpx2 和 Azure Identity 相依項目。
  模組 10 現在會檢查 lockfile 一致性，並在 CI 中驗證凍結的 `uv` 及
  經雜湊檢查的 `pip` 安裝。
- 固定模組 11 的 `httpx2` 至 `2.17.1`，與文件所述的
  Python 3.13 執行環境相容，並新增 `aiohttp`，這是非同步 Azure Identity 所需的項目。
- 修復 [C# 用戶端課程中的](./03-GettingStarted/02-client/README.md)
  官方提示及資源範例連結。

## 2026年12月5日

### 處理面向公眾發布前的準備工作

- 更新不可變的 `cross-spawn` 覆寫設定，以使用上游 7.1.1 版本
  提交，並更新受影響的 npm lockfile，以修補
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  這取代了針對新發布安全公告而採用的較早 7.1.0 緩解措施；
  有日期的遷移記錄維持不變。
- 在轉送供應商請求前移除未經核准的 baggage 屬性，
  並在本機 token
  端點拒絕多種用戶端驗證方法。Python 和 TypeScript 回歸測試涵蓋這些修正。
- 更新 Microsoft 安全性報告範本，並忽略本機
  環境變體、巢狀建置輸出和 pytest 快取，同時保留
  環境範本。
- 從原始碼控制中移除三個產生的 MCP Apps 檔案。範例的
  指示現在會在啟動前建置 UI 套件；乾淨建置和
  以 SDK 為基礎的資源測試會重新產生所需輸出。
- 修正目前的相容性摘要，將 README 的範例 CI
  證據更新至最新的 37/37 次主分支執行結果，並替換兩個失效的 Watch
  和 Star 徽章目的地。較早的有日期稽核結果維持不變。

### 完成用戶端/伺服器相容性閘道

- 新增僅限 loopback 的 Python SDK 驅動程式，涵蓋所有 32 個必要的上游用戶端
  情境；沒有失敗基準，並保留每個情境的線路記錄。
- 新增必須在精確的缺少中繼資料檢查中失敗的負向用戶端。
  執行器測試會拒絕缺少證據、意外通過及不相關的失敗。
- 修正標準 Python 閘道緩衝訂閱回覆的問題，並新增
  副本身分中繼資料。現在有四項檢查通過，基準由
  34 降至 30；其餘差距已明確列出，並未宣稱完全符合標準。
- 之後修復 loopback-Origin，將基準降至 29 項檢查，
  每項均標示為 `not implemented in lesson scope`。獨立的參考
  測試裝置通過了 37/37 個必要的伺服器情境，且沒有基準；其
  結果並不代表 basket 課程範例已獲認證。
- 更新了 [閘道文件](./.github/conformance/README.md)、測試
  課程、功能矩陣和實作報告。這取代了
  較早只涵蓋伺服器的閘道聲明；歷史結果仍保留在 Git 歷史記錄中。

### 保留有日期的遠端互通性證據

- 新增 [Microsoft Learn 線路觀察記錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  一次遭拒的 7 月探索探測，以及另一次明確的舊版連線，
  該連線協商使用 2025-06-18 並列出工具。沒有呼叫工具或使用認證資料。
- 新增可選的觀察器及五項離線測試，以拒絕靜默降級，
  區分授權失敗，並防止將舊版目錄
  描述為 7 月證據。若擷取資料有變更，範例 CI 也會重新執行這些測試。
- 更新功能矩陣和實作報告，同時保留
  Foundry 託管端點注意事項及 12 月 3 日的觀察記錄。

## 2026年12月4日

### 補齊決策簡報中的正式環境缺口

- 新增實作實驗，每項均附有本機測試裝置和負向測試：
  - [持久化工作](./05-AdvancedTopics/mcp-tasks/README.md)：可選、
    已儲存的控制代碼、 `tasks/update` 輸入、取消意圖，以及一名
    遭拒的不同呼叫者。
  - [閘道政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由，以及 `Mcp-Param-*` 根據本文檢查標頭、範圍升級，
    和 W3C 追蹤內容。
  - [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端認證及 EMA ID-JAG 交換，並使用
    三個不同的受眾。
  - [探索並不代表信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證、按階段標示的 Beta 擴充功能，以及一項
    比較受信任技能與已變更技能的 Skills 選修課。
  - [遷移 11 月的同級端點](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    新舊追蹤記錄、靜默降級時的失敗，以及
    各語言的遷移卡。Python、TypeScript、C#、Rust 和 Java 解決方案使用各自的 SDK，驅動相同的凍結同級端點，
    並各自證明權限
    錯誤不會選用較舊版本。
  - [兩個真實副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    及 [工具設計](./08-BestPractices/tool-design/README.md).
- 擴充現有課程：
  - 3.18 新增 URL 模式的同意流程。
  - 3.19 新增應用程式層級的去重處理和線路記錄器。
  - 5.4 現在會先介紹明確引數、資源 URI 和授權。
  - 5.6 更名為「直接呼叫模型」。
  - 3.2 和 3.13 中有關生命週期的句子不再聲稱所有情況下第一次
    請求都會如此。
- 將無狀態核心課程移植至 Java 和 Rust，並將多次往返
  課程移植至 Java。現在五種語言都會在範例 CI 中重播同一份共用線路逐字稿。
  範例 CI。
- 發現 TypeScript SDK 2.4.0 的 `serveStdio` 在第一個現代請求後便停止檢查通訊協定
  版本。TypeScript 無狀態核心範例新增有標籤的逐請求檢查，會傳回
  ，而 `-32022`，而
  [TypeScript 遷移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  說明原因。
- 更新 C# 範例和測試，從 `ModelContextProtocol` 2.4.0 升級至 2.4.1。
- 新增固定使用上游版本的相容性工作流程
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。它會使用已記錄的已知失敗基準執行課程 3.17
  伺服器，要求測試裝置伺服器通過每個必要情境，並要求刻意損壞的
  伺服器在版本檢查中失敗。
  伺服器在版本檢查中失敗。
- 更新 `AGENTS.md`：00–12 範圍、有日期的 SDK 矩陣，以及
  Inspector、套件還原和相容性結果之間的區別。
- 新增 TypeScript 版本的
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [閘道政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  以及
  [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  的核心合約。每項均在範例 CI 中執行。
- 在 [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  和 [可靠性輔助說明](./08-BestPractices/reliability-sidecars/README.md):
  中新增擷取的追蹤記錄：「稍後再問」、「目錄有變時通知我」和「告訴我這個
  請求的進度」，並各附一個失敗追蹤記錄。
- 新增 [功能矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  ，為每個語言欄位列出證據或 UNVERIFIED 原因。

### 新增訂閱及快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) 中的
  Python 範例： `subscriptions/listen` 附有資源篩選器的串流、
  已確認的篩選器和訂閱 ID、在伺服器正常關閉時清除快取， `ResourceUpdated`,
  以及因錯過的事件不會重播，故重新監聽並重新擷取。八項 SDK 測試會在 CI 中執行，包括突然的傳輸
  EOF、新連線、過期快取調整，以及復原後的更新。
  新增
- 快取實驗 [至](./04-PracticalImplementation/caching/README.md) 模組 4：
  以及 `ttlMs` 提示、 `cacheScope` 快取 `use`/`refresh`/`bypass` 模式、過期游標清除和分割的共用儲存區。私人快取
  分區會包含經驗證的認證資料和有效授權
  內容，而不只是使用者 ID。回歸測試涵蓋範圍縮減、token 輪替、
  同一主體的政策變更和租戶變更。
  同一主體的政策變更和租戶變更。
- 修正 Inspector 訊息記錄 (這是先探索的範例，並非
  強制交握)；用戶端課程中的 `ping` 和探索說明、安全
  課程中的 `_meta` 要求及 OAuth 強化項目，以及
  2026-07-28 指南中關於訂閱復原的措辭和擴充階段。
  最佳做法現在會列出 Tasks 擴充功能的 `task` 結果類型。

### 透過新閘道轉送分塊請求

- 修正課程 3.17 的 TypeScript 閘道對有效分塊
  請求傳回 HTTP 500 的問題：轉送緩衝本文前先移除傳入的 transfer-encoding 標頭。
  跨副本測試現在會直接透過每種語言的閘道傳送分塊請求，
  不使用測試記錄器。

### 修補新範例中會啟動程序的相依項目

- 固定兩個新的 TypeScript 範例所依賴的轉移性 `cross-spawn` 相依項目至
  經驗證的上游 7.1.0 版本提交，與現有範例一致。
  這修正了 [Windows 批次檔命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  和 [Windows 引數注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  問題，而不會變更 MCP SDK 的固定版本。

### 新增多次往返的引出回應範例

- 新增 [課程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 中的
  Python、TypeScript 和 C#範例：以明確的使用者決定選擇非敏感的樣式，並包含
  受保護狀態、全新的重試 ID，以及精確的狀態回顯。
- 新增功能、接受/拒絕/取消、格式錯誤的輸入、竄改、到期、
  呼叫者/引數繫結，以及針對實際 SDK 伺服器和用戶端的重播檢查。
  預覽為唯讀；狀態保護並非一次性使用強制措施。
- 從
  [Sampling 替代方案說明](./03-GettingStarted/14-sampling/README.md).
  連結至新的引出回應和明確內容課程。直接使用供應商的範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) 至 Python、
  TypeScript 和 C#範例：真實探索、獨立請求中繼資料、明確
  綁定呼叫者的 basket 控制代碼、允許清單中的文件，以及兩個 SDK 監聽器
  位於輪詢式閘道之後。
- 新增線路及 SDK 用戶端測試，檢查跨副本延續、擁有權、
  標頭一致性、版本錯誤和私人快取提示。範例使用
  loopback 教學用身分和程序內共用儲存區，而非正式環境
  驗證或分散式持久化。

### 修補有漏洞的 dotenv 相依項目

- 更新 Python 模型用戶端和範圍驗證解決方案，從
  `python-dotenv==1.2.1` 升級至 `1.2.2`，這是針對
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的首個已修補版本。該安全公告涉及重寫時跟隨符號連結；這些 `.env` 範例會載入環境檔案，而非呼叫受影響的寫入 API。
  範例會載入環境檔案，而非呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示引用了移除層中已刪除的課程 3.14 清單。
  移除後，GitHub 現在將警示 1602/和 1603 報告為已修復，因為移除作業
  已合併至預設分支；這些警示並非手動關閉。

### 移除無效的獨立 MCP 範例

- 移除已無主的 Rust 用戶端清單：其舊版生命週期和不存在的
  同級路徑已由可執行的
  [現代 Rust 用戶端](./03-GettingStarted/02-client/solution/rust/README.md).
- 取代。移除課程 3.14 中獨立的 Sampling 程式碼、產品指派，以及
  重複的直接供應商比較。即使在 MRTR 中，Sampling 仍已棄用；
  ； [此處的替代內容](./03-GettingStarted/14-sampling/README.md)
  連結至直接供應商用戶端、直接生成和目前的引出回應。
- 已更新導覽及 sample-suite 成員資格。延續完整性、
  到期時間、請求/呼叫方繫結及重播檢查仍保留在僅供 elicitation 使用的測試 fixture 中；不需要已棄用的 Sampling payload。
  已保留
- 變更摘要課程 [Module 05 的明確上下文及直接生成課程，以及以下歷史記錄。SDK 版本沒有變更，亦沒有新增課程範例。](./01-CoreConcepts/mcp-2026-07-28.md),
  沒有修改翻譯檔案。確切的移除項目、替代連結、
  驗證限制及重新產生來源均記錄在
- 遷移記錄
  MCP 2026-07-28 範例遷移審核
  [審核每個範例是否符合](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 規格 2026-07-28

後發現儲存庫已使用目標 SDK，因此遷移規模不大。 [完整清單及結果載於](https://modelcontextprotocol.io/specification/2026-07-28)
工作文件
mcp-2026-07-28-migration.md
[資料庫實驗室伺服器/不再呼叫](./working/mcp-2026-07-28-migration.md).

- **SDK 中已棄用的協定記錄 helper。報告工具透過 Python 的 (`11-MCPServerHandsOnLabs/solution`)** 模組，將已清理的資料列數目記錄到 stderr，因為 Logging
  功能在 2026-07-28 中已棄用。線路測試及英文實驗室
  文字亦已相應更新，而測試套件現已在將棄用 `logging` 警告視為錯誤的情況下通過。
  TypeScript stdio 伺服器
  套件說明現已列明規格 2026-07-28，而非 2025-11-25。
  程式碼原本已使用現代化的
- **進入點。 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  SDK 版本沒有變更；現有的固定版本已符合目前目標。
  2026 年 12 月 3 日 `serveStdio` 本日期的項目按最新在前排列。
- Microsoft Foundry Toolbox 涵蓋階段

## 第 1–3 階段

於 2026 年 12 月 3 日以三個疊加的 PR 合併：

### 第 1 階段 (第 2 階段)

以及
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (第 3 階段),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (每個階段均建基於前一階段。) 在第 3.7 課及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (第 5.13 課中說明 Foundry Toolkit、Toolbox 與 MCP bridge 的分別。新增了互相連結的 Foundry Toolkit、Foundry),
Toolbox 及 MCP bridge 詞彙表項目，令

- <strong>詞彙表</strong> 增至 45 個詞條
  新增可選課程 3.16，
  甚麼是 Foundry Toolbox？
  [並標示為](./00-Introduction/glossary.md) 可選 – 需要雲端 (#1335).
- **課程會使用 MCP Inspector 及 Python 用戶端列出 toolbox 的工具，說明
  [不會在端點阻止呼叫，並提供清理步驟。離線](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  測試位於 *；未有對真實 toolbox 進行即時測試*. 新增可選課程 5.18，
  使用 Foundry Toolbox 的託管代理程式 `require_approval=always`
  並標示為
  可選 – 需要雲端 `03-GettingStarted/tests/python/test_toolbox.py`課程只提供 Python 和 .NET 範例。呼叫方會在使用任何需要核准的工具前先詢問使用者，若無人可以回應則會拒絕。課程亦涵蓋版本固定、工具搜尋及
  以使用者名義登入，標示 Preview 功能，並包括 (#1336).
- **清理步驟。CI 中會執行離線核准測試：Python 使用
  [pytest，.NET 使用](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  ；未有對真實 toolbox 進行即時測試 *在根目錄 README、*, 學習指南及 Module 03 和 Module 05 課程清單中，均將兩課列為
  可選 – 需要雲端
  。每項說明均指出課程需要 Azure
  付費資源
  。範例驗證登記冊 (現已包含課程 3.16 的 Python 範例，以及
  課程 5.18 的 .NET 專案；Dependabot 亦會檢查)主分支驗證
  (#1337).
- **在 *提交*** 中，
  範例驗證執行
  通過全部 31 個工作 (包括一個選擇工作及 30 個範例專案工作)。當中
  (`.github/samples.json`) 包括涵蓋課程 3.16 的 Module 03 Python 測試，以及課程 5.18 的
  Python 和 .NET 工作。
  `05-AdvancedTopics`.
- **CodeQL 執行:** 通過全部六種語言分析。由於工作流程會在有較新的推送時取消進行中的執行，兩個較早合併提交的範例驗證執行均已取消。範例測試會離線執行；沒有使用即時 `main` toolbox、Azure 資源或已部署模型。 `8c13e61`本課程尚未測試
  [Toolbox 與 MCP 的相容性。追蹤問題](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  已附註會與 Toolbox 團隊跟進驗證，並據此 (結案。此處沒有記錄任何相容性測試結果。)英文來源變更需要自動重新翻譯，包括新課程及範例 README。生成的翻譯及已翻譯圖片
  均未作修改。
  初學者學習路徑及目前狀態
  [已透過 PR](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  合併，
  每個範圍各有一個 PR。這主要是文件變更，但其中四個 PR 亦
  修改了程式碼、notebook 或測試（如下所列）
  將根目錄 README 的重點重新放在
- 快速入門、學習目標、五階段 `2026-07-28` 學習路徑、程度及時間估算，以及必要背景知識上。維護者狀態相關內容已從學習者文件移出，並放入此
  變更記錄及
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)修正報告
  新增了包含 42 個核心詞條的詞彙表，位於
  並更新了
- 學習指南
  加入學習路徑，包括
  快速進度路線：00、01、03.01、03.02、03.13，然後是 02

### 及時間估算。

為初學者修訂全部 13 個模組 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
，令目標更清晰， [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)並列出先決條件及後續步驟。每個模組的 PR 均列出已變更的英文
來源。
配合課程修改程式碼及測試 (五種語言的 LLM 用戶端解決方案中，模型建議的工具呼叫現需核准；MCP Apps 課程亦為其控制項加上標示).

- **。簡易驗證 TypeScript 解決方案會在專用模組中處理權杖檔案** ，並加入權杖測試
  。新增 Python 計算機測試
  及
  資料庫實驗室文件測試 [。修訂兩個 Module 05 notebook](./REMEDIATION_REPORT.md).
- **，並更新範例驗證** 登記冊
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 及其測試
  主分支驗證 [在](./study_guide.md) 提交
  中， (範例驗證執行) 通過全部 29 個工作
- **包括一個選擇工作及 28 個範例專案工作 (00-12)** ，而
  CodeQL 執行
  通過全部六種語言分析。這些數字只涵蓋上述工作流程。
- **這些數字並不能證明每段課程程式碼片段都能執行，亦不涵蓋即時供應商、圖形工具或輔助科技、Windows 權杖檔案私隱，或任何安全警示是否已結案。:**
  - 英文來源變更需要自動重新翻譯。自 12 月 2 日以來沒有合併翻譯變更，因此翻譯版本可能未反映這些更新。生成的翻譯及已翻譯圖片均未作修改。
    MCP 2026-07-28 遷移、CI 涵蓋範圍及相依項目更新
    (#1332).
  - 於 2026 年 12 月 3 日透過 PR
    至 (#1332).
  - 合併
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 將 Module 00-12 的第一方課程及範例遷移至 MCP
    ：無狀態請求、
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 請求中繼資料、 (#1323) 以及修訂後的授權和安全指引。各模組
    PR： (`.github/samples.json`) ，以及 (#1332).
- **以可執行的現行範例:** 取代過時或不受支援的範例 `main` 、虛構 API、舊式 `5fea3b7`旁路通訊，以及不受支援的統計和合規聲稱。
  [合併了適用於模組](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  02、03、04 及 (的相依項目更新，並且)。Module 04 在
  [中的完整遷移](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  取代了
  中最精簡的
  更新。
  新增範例驗證及更新涵蓋範圍
- ，詳見
  PR
  ：新增範例登記冊、按路徑篩選的原生驗證、manifest 探索及 Dependabot 涵蓋範圍。亦新增了

### 修正報告

。缺少指令、非零結束碼及找不到任何測試，均會令流程失敗而非略過。
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 合併歷史文件更新
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **，詳見** PR
  `2026-07-28`。合併例行相依項目更新 `server/discover`：CIMD
  `resultType`DCR 驗證範例中的 2.1.0
  、Spring Boot starter parent 4.2.0 [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)及 pydantic、httpx 和 python-dotenv
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **合併的修補程式不能證明 GitHub 安全警示已結案。維護者應透過獲授權的 Security 標籤頁存取權，確認警示狀態、機密掃描及有效的 CodeQL 設定。詳情不會列於此公開檔案。** (歷史基準及修正導覽
  將) 審核報告
  標記為 12 月 2 日的歷史基準，沒有改寫原有數字或範例結果。
- <strong>連結至</strong> 修正報告
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)，記錄後續
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))變更、目前驗證涵蓋範圍及尚待解決的阻礙。此配套文件已於
  PR #合併 #。在根目錄 README 及學習指南中釐清 host、用戶端、伺服器及模型各自的職責。單憑 SDK 版本並不足以證明符合規範。
- **記錄 12 月 3 日初期分頁式 Dependabot 警示快照** ：回傳的記錄中有一項已修正
  [，並將其標記為歷史資料，而非目前的警示狀態。尚未合併的修補程式不代表問題已即時解決；無法存取的機密掃描及安全設定仍未經驗證。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)2026 年 12 月 2 日
  驗證審核及協定釐清
  新增附有日期的 [審核報告](./REMEDIATION_REPORT.md).
  ，當中包括官方來源基準、範例清單、觀察到的指令結果、涵蓋範圍缺口及按優先次序排列的後續工作。這是部分審核，並非安全認證，亦沒有聲稱所有範例都能運作。
  修正了
- **MRTR 範例、必要的結果及快取欄位、傳輸方式的移除項目、探索要求，以及授權回應中的 issuer 檢查。並釐清回傳狀態的完整性保護及呼叫方繫結。** 區分刻意保留的舊版 SDK 範例與目前 SDK 的支援情況，並修正學習指南中的 Tasks 及 SSE 標籤。
  [更新翻譯文件的自動重新翻譯要求。 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **新增的課程及範例 README 亦需自動重新翻譯。生成的翻譯及已翻譯圖片均未作修改。:** `@modelcontextprotocol/node` 此配套文件已於
  PR/合併。 (#1304)現行驗證範圍不代表即時供應商或 Azure 資源已經測試。 (#1313),
  沒有記錄即時測試結果。 (#任何安全警示是否已結案，仍需維護者確認。 #1317).
- 在根目錄 README 中釐清 host、用戶端、伺服器及模型各自的職責。
  更新了學習指南中的 Tasks 及 SSE 標籤。
  單憑 SDK 版本並不足以證明符合規範。
  仍未驗證安全設定。

### 早期 12 月 3 日分頁式 Dependabot 警示快照

- 回傳的記錄中有一項已修正 [，並將其標記為歷史資料，而非目前的](./AUDIT_REPORT.md) 警示狀態。
  尚未合併的修補程式不代表問題已即時解決；無法存取的機密掃描及安全設定仍未經驗證。
- 新增附有日期的 [審核報告](./REMEDIATION_REPORT.md) ，並附上官方來源
  基準、範例清單、觀察到的指令結果、涵蓋範圍缺口及按優先次序排列的後續工作。這是部分審核，並非安全認證，亦沒有聲稱所有範例都能運作。
  修正了
  [MRTR 範例、必要的結果及快取欄位、傳輸方式的移除項目、探索要求，以及授權回應中的 issuer 檢查。並釐清回傳狀態的完整性保護及呼叫方繫結。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 區分刻意保留的舊版 SDK 範例與目前 SDK 的支援情況，並修正學習指南中的 Tasks 及 SSE 標籤。
  2026 年 12 月 2 日
- 驗證審核及協定釐清 (185
  新增附有日期的) 審核報告
  ，當中包括官方來源
  基準、範例清單、觀察到的指令結果、涵蓋範圍缺口及按優先次序排列的後續工作。

## 這是部分審核，並非安全認證，亦沒有聲稱所有範例都能運作。

### 修正了

- MRTR 範例、必要的結果及快取欄位、傳輸方式的移除項目、探索要求，以及授權回應中的 issuer 檢查。並釐清回傳狀態的完整性保護及呼叫方繫結。 [區分刻意保留的舊版 SDK 範例與目前 SDK 的支援情況，並修正學習指南中的 Tasks 及 SSE 標籤。](./AUDIT_REPORT.md) 確認此處記載的是歷史基準及後續修正，而非安全認證。
  完整範例清單及驗證結果見審核報告。
  維護者仍須確認 GitHub 安全警示狀態、機密掃描及有效的 CodeQL 設定。
  沒有修改翻譯檔案。
- 自 12 月 2 日以來沒有合併翻譯變更。 `2026-07-28` 翻譯版本可能未反映最新更新。
  生成的翻譯及已翻譯圖片均未作修改。
  需自動重新翻譯英文來源變更。
- 此處不會列出安全設定詳情。
  目前的警示狀態仍未經驗證。
- 已準備好分開的模組範圍相依項目及計算器修正；其
  驗證及合併狀態已記錄在審核報告中，而就
  較後期的遷移而言，則記錄在 [補救報告](./REMEDIATION_REPORT.md).
- 亦於 12 月 2 日合併：Python 用戶端現會遵循工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  已修正進階安全性資源的失效連結
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))；Python
  範例已配合受支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))；而
  常規相依項目更新亦已合併 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文來源內容有變更，需要自動重新翻譯。未有編輯
  生成的翻譯及已翻譯圖片。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格對齊

將英文課程由候選版本及 `2025-11-25`
基準指引更新至最終 MCP `2026-07-28` 規格。

- <strong>更新</strong>: 現行版本參考資料、規格連結、無狀態
  請求指引 `server/discover`、Streamable HTTP 標頭，以及 Tasks
  擴充功能生命週期，涵蓋 38 份英文文件。
- <strong>修正</strong>: Elicitation 現在使用 `elicitation/create`；Sampling 使用
  `sampling/createMessage`；而 `InputRequiredResult.resultType` 則使用
  `"input_required"`.
- <strong>取代</strong>: 不準確的 Root Context 對話狀態課程，改為符合
  協定規範的 Roots 課程，涵蓋資訊性檔案系統提示、
  現行多次往返流程、安全界線及遷移選項。
- <strong>說明</strong>: Roots、Sampling、Logging 及 Dynamic Client Registration 已
  棄用於 `2026-07-28`，並記錄其建議替代方案及最早
  移除日期。
- <strong>標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，保留作舊版
  相容性範例，而非當作現行實作。
- <strong>安全指引</strong>: 更新獨立安全指南，改用
  每個請求的授權及明確的應用程式狀態控制代碼，取代
  已移除的協定工作階段 ID。Client ID Metadata Documents 現在是
  首選的註冊途徑，而 DCR 則記錄為僅供相容用途。
- <strong>輔助資料</strong>: 更新了學習指南、貢獻者檢查清單、
  Publora 個案研究及 APIM 個案研究。APIM 操作指南現在建議使用
  現行的 Streamable HTTP `/mcp` 端點，取代已棄用的 `/sse`.
- <strong>標準連結</strong>: 在英文
  來源 Markdown 中，將已停用及草案規格網址替換為有版本號的 `2026-07-28` 連結，同時保留
  範例仍固定使用較舊工具時，指向舊版的明確連結。
- <strong>穩定檔案名稱</strong>: 重新命名最終規格指南及兩份安全指南，移除候選版本及年份後綴，然後更新所有英文
  超連結，指向其穩定路徑。
  其穩定路徑。
- <strong>新增授權範例</strong>: 新增經測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  ，比較首選的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 後備機制。範例包含 RFC 9728 探索、JWKS
  驗證、每項工具的範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 只編輯了英文來源檔案；生成的
  翻譯及已翻譯圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 新增 Module 08 配套課程：可靠性 Sidecar 與安全重試

新增一課與供應商無關的配套課程，介紹會產生現實世界
影響的 MCP 工具，並配合最終 `2026-07-28` 規格。

- <strong>新增</strong>: 這份 [可靠性 sidecar 配套課程][reliability-sidecar]
  透過一個支援單故事、兩個 Mermaid 圖表及重試決策
  流程，講解穩定的操作鍵、原子式重複請求准入、
  調和、證據及 Tasks 擴充功能的界線。
- <strong>新增</strong>: 使用標準程式庫 Python 及 SQLite 的故障注入練習
  使用分開的操作及支援單資料存放區，示範外部效果提交後
  回應遺失的情況。六項確定性測試涵蓋天真的
  重複操作、防護式重新啟動復原、負載衝突、快取結果、
  有效中的操作認領，以及並行重複請求准入。
- <strong>更新</strong>: Module 08 現在連結至配套課程，指出
  最終 `2026-07-28` 無狀態請求模型，區分 OpenTelemetry
  可觀測性與已棄用的 MCP logging 功能，並將其
  一般重試範例限制為唯讀操作。
- <strong>可選</strong>: 課程將其可移植概念對應至一個有標籤的社群
  實作，且不會將託管服務或網絡呼叫納入
  練習。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新增課程：2026-07-28 MCP 規格候選版本

新增即將推出的 `2026-07-28` MCP 規格候選版本 (於 2026 年 5 月 21 日公布；最終版本定於 2026 年 7 月 28 日推出)，內容摘要自 [官方公告網誌文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。課程的基準仍是 **MCP 規格 2025-11-25** ，直至新版本推出為止，因此本課程提供前瞻性指引，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 完整課程，涵蓋無狀態協定核心 (移除 `initialize` 交握，以及新的 `Mcp-Session-Id`)、路由標頭、 `Mcp-Method`/`Mcp-Name` 快取中繼資料、 `ttlMs`/`cacheScope` 中的 W3C Trace Context，以及正式的 Extensions 框架 `_meta`MCP Apps 及新的 Tasks 擴充功能 (、六項強化授權的 SEP、Roots 的棄用)、Sampling/、Logging，以及工具結構描述改用完整 JSON Schema 2020-12。/及工具結構描述改用完整 JSON Schema 2020-12。
- <strong>更新</strong> 並加入前瞻性提示，連結至新課程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本備註、Sampling/Roots/Logging/Tasks 章節，以及「下一步」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用及 Tasks 擴充功能提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示
  - [README.md](./README.md)：規格部分中的「展望未來」備註，以及新增的 `1.1` 課程模組表項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽下的前瞻性項目及有日期的附錄備註
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：在 `mcp-session-id` 無狀態請求模型之前加入有關傳輸對應的提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：模組概覽中有關 Root Contexts 的提示/、Sampling 的棄用及 Tasks 擴充功能
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示

## 2026 年 6 月 24 日

### 新增課程：在 Copilot app 中使用 MCP

- [工具部分](./12-tooling/README.md) 已新增工具部分。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格對齊及範例驗證

已根據現行的 **MCP 規格 2025-11-25** 及最新官方 SDK 驗證課程，然後修正其餘過時的規格參考資料，並確認核心範例仍可建置及執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

更新仍聲稱較舊規格修訂版本是 *現行/最新* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 更新「現行標準」橫幅、引言、核心安全原則標題、強制要求標題、Microsoft Entra ID 部分、「參考資料及資源」連結，以及結尾安全提示 (8 個參考資料) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 將「其他資源」規格連結及「現行標準」橫幅更新至 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 將過時的 `2025-03-26` security-and-trust 連結替換為現行的 2025-11-25 安全最佳實務頁面
- **03-GettingStarted/14-sampling/README.md**: 將官方 Sampling 文件連結更新至 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: 將現在時態的「現行 MCP 規格」參考資料及「其他資源」規格連結更新至 2025-11-25 (為求準確，保留 SSE 棄用的歷史備註)

#### 根據現行 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，沒有類型錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 在隔離的 `.venv` 環境中驗證， `mcp[cli]` (1.27.2); `py_compile` 通過，並 `FastMCP.list_tools()` 正確傳回 `add` 及 `subtract` 工具
- 已確認所有範例 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 均能順利解析至現行 `1.29.0` ，且沒有破壞性 API 變更

#### 相依項目固定版本對齊 (填補版本差距)

提升過時的 SDK 固定版本，讓每個範例均使用現行 MCP 版本，並符合整個程式碼庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 將 `@modelcontextprotocol/sdk` 由 `^1.8.0` → `>=1.26.0` 提升，並更新過時的 `"updated for MCP 2025-06-18"` 套件描述為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 和 **lab4/code/github_mcp_server/pyproject.toml**: 提升精確固定版本 `mcp==1.23.0` → `mcp>=1.26.0`；重新生成兩個 `uv.lock` 檔案 (`uv lock`) ，令鎖定檔解析至現行 `mcp 1.27.2` 並與資訊清單保持同步

#### 課程差距分析 — 最新規格功能涵蓋範圍

已確認課程涵蓋 MCP 2025-11-25 引入或/擴充的所有基本功能，因此沒有內容缺口：
- **Sampling**: 課程 03-GettingStarted/14-sampling 及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已於 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- **Roots**: 已於 00-Introduction、01-CoreConcepts 及 05-AdvancedTopics/mcp-root-contexts
- **Tasks (實驗性長時間執行操作)**: 已於 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- <strong>工具註解</strong> (`readOnlyHint` / `destructiveHint`)：已於 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features

### 安全強化及相依項目漏洞補救

已全面檢查所有相依項目資訊清單及範例原始碼，並補救所有回報的 npm 安全公告及一項程式碼層級問題。補救後， `npm audit` 報告顯示 **0 個漏洞** 每個已審核目錄均沒有漏洞。

#### npm 相依項目漏洞 (間接) — 已修正

已審核全部 15 個已提交的 `package-lock.json` 檔案。漏洞僅限於 MCP Inspector 開發工具、OpenAI 用戶端及 MCP SDK 引入的間接相依項目；現已全部修正，且沒有破壞範例：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 及 **lab3/code/weather_mcp/inspector**: 已升級 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，令隨附的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 及 `ws` 新增 npm `overrides` 強制使用已修補的 `shell-quote@1.8.4` 以消除由以下項目帶來的剩餘嚴重安全建議： `concurrently`；並重新產生兩個鎖定檔 (目前有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 將傳遞相依項目更新至 `qs` (中度) 的已修補版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 將傳遞相依項目更新至 `hono` (中度) 的已修補版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 將傳遞相依項目更新至 `form-data` (高危) 的已修補版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 產生缺少的 `package-lock.json` ，令專案可重現及可稽核 (0 個漏洞)

#### 程式碼層級安全修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` 自該 `open_in_vscode` 工具。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會令資料夾路徑中的 Shell 元字元被 `cmd.exe` (命令注入攻擊向量)。現在會直接啟動已解析的 `Code.exe` ，並將資料夾作為引數傳入——不使用 Shell——功能相同而且安全

#### Python 相依性稽核

- 已使用以下工具稽核所有 Python requirements 集合： `pip-audit`. `05-AdvancedTopics` 並 `03-GettingStarted/samples/python` 報告 <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本範圍會解析至目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 標示了傳遞相依項目 **`werkzeug` 3.1.1** 有三項 `safe_join` Windows 裝置名稱 DoS 安全建議—— `CVE-2025-66221`, `CVE-2026-21860`，而且 `CVE-2026-27199` (全部已在 3.1.6 中修正)。新增明確的安全性固定版本 `werkzeug>=3.1.6` 以確保解析至已修補版本；已驗證該限制可透過以下方式正常解析： `chainlit` / `mcp` / `semantic-kernel` 堆疊

### 產品名稱重新命名

已更新所有課程內容，以反映 Microsoft 的產品重新命名：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社群連結
- **AGENTS.md**: 已更新 Discord 伺服器參照
- **README.md**: 已更新技術生態系統參照
- **study_guide.md**: 已更新案例研究參照
- **05-AdvancedTopics/README.md**: 已更新模組 5.13 的標題及描述
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題及描述
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已全面更新模組標題及內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究參照
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章及功能
- **08-BestPractices/README.md**: 已更新 Discord 社群連結
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 頻道參照
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署參照
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服務表格
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新資源參照

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: 已更新主要課程參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模組標題、概覽及所有模組標題
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新標題、學習目標、設定指示及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新標題、學習目標、MCP 主機表格及交叉參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新標題、徽章、先決條件及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 參照及意見回饋連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件及擴充功能參照

---

## 2026年4月11日

### 新增課程、文件修正及相依性更新

#### 新增課程內容

**模組 05 - 進階主題**
- **課程 5.17：使用 MCP 進行對抗式多智能體推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：全新全面指南，涵蓋多智能體系統的對抗式辯論模式
  - Mermaid 架構圖：兩個智能體 → 共用 MCP 伺服器 → 辯論紀錄 → 裁判 → 裁決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 對立的系統提示 (支持 / 反對 / 裁判) 並明確規定工具使用要求
  - 以 Python、TypeScript 和 C 編寫的辯論協調器# 負責管理回合及傳遞論點
  - MCP `ClientSession` 協調器連接至實際工具呼叫的接線設定
  - 使用案例表格 (幻覺偵測、威脅建模、API 設計檢視、事實核實、技術選型)
  - 安全考量：沙盒執行、工具呼叫驗證、速率限制、稽核記錄
  - 包含三個實用情境的結構化練習 (程式碼檢視、架構決策、內容審核)

#### 文件修正

**模組 03 - 入門**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸執行個體化程式碼 (`new StdioServerTransport()`) 及 `server.connect(transport)` 呼叫，使其與同一章節中的 Python 及 .NET 範例一致
- **14-sampling/README.md**: 修正錯字——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主要 README.md**
- 新增項目 5.17 (使用 MCP 進行對抗式多智能體推理) 至課程表，並附上新課程的直接連結

**05-AdvancedTopics/README.md**
- 已在課程表新增課程 5.17

**study_guide.md**
- 已在心智圖及進階主題的文字描述中新增對抗式多智能體推理主題

#### 程式碼及安全修正

**模組 05 - 對抗式智能體 (`mcp-adversarial-agents`)**
- **安全修正 — 命令注入**: 已將 `execSync` Shell 插值替換為 `execFile` + `promisify` TypeScript 中的 `run_python` 工具，消除了命令注入攻擊面 (現在會將由 LLM 控制的程式碼作為字面 argv 元素傳遞，不涉及 Shell)
- **MCP 工具迴圈接線**: 已更新 Python 辯論協調器，改用 `AsyncAnthropic` 用戶端 (取代會造成阻塞的同步 `Anthropic`)，並將即時 `ClientSession` 直接傳入每個智能體回合，透過以下方式取得工具定義： `session.list_tools()` 每個回合，並透過以下方式派發 `tool_use` 區塊： `session.call_tool()` 在迴圈中執行，直至模型輸出最終文字回應

#### 相依性更新

- 已升級 `hono` 多個套件至 4.12.12 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件中的版本由 1.19.11 升至 1.19.13
- 已升級 `cryptography` Python 套件中的版本由 46.0.5 升至 46.0.7 (10-StreamliningAIWorkflows labs 3 and 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 中的版本由 4.17.23 升至 4.18.1

#### 翻譯

- 已將 48 種以上語言的翻譯同步至最新來源變更 (i18n 更新)

---

## 2026年2月5日

### 全儲存庫驗證及導覽改善

#### 新增課程內容

**模組 03 - 入門**
- **12-mcp-hosts/README.md**: 全新全面指南，介紹如何設定 MCP 主機
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題疑難排解
  - 主機設定的安全最佳做法

- **13-mcp-inspector/README.md**: MCP Inspector 全新除錯指南
  - 安裝方法 (npx、全域 npm、從原始碼安裝)
  - 透過 stdio 及 HTTP 連接至伺服器/SSE
  - 測試工具、資源及提示的工作流程
  - VS Code 與 MCP Inspector 整合
  - 常見除錯情境及解決方案

**模組 04 - 實作應用**
- **pagination/README.md**: 全新分頁實作指南
  - Python、TypeScript、Java 中以游標為基礎的分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**模組 05 - 進階主題**
- **mcp-protocol-features/README.md**: 全新深入探討通訊協定功能
  - 進度通知實作
  - 要求取消模式
  - 使用 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 使用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (已更新 24 個以上檔案)

**主要模組 README**
 現在同時連結至第一課及下一個模組

**02-Security 子檔案**
- 所有 5 份安全性補充文件現已加入「接下來的內容」導覽：

**09-CaseStudy 檔案**
- 所有案例研究檔案現已加入順序導覽：

**10-StreamliningAI 實驗**
已在模組 10 概覽及模組 11 新增「接下來的內容」章節

#### 程式碼及內容修正

**SDK 及相依性更新**
已修正空白的 openai 版本，更新為 `^4.95.0`
已將 SDK 由 `^1.8.0` 更新至 `>=1.26.0`
已將 mcp 版本固定值更新為 `>=1.26.0`

<strong>程式碼修正</strong>
已修正無效的模型 `gpt-4o-mini` 為 `gpt-4.1-mini`

<strong>內容修正</strong>
已修正失效連結 `READMEmd` → `README.md`，修正課程標題 `Module 1-3` → `Module 0-3`，修正區分大小寫的路徑
已移除損壞的重複案例研究 5 內容

<strong>初學者指引改善</strong>
已為初學者加入合適的簡介、學習目標及先決條件

#### 課程更新

**主要 README.md**
- 已新增項目 3.12 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (通訊協定功能) 至課程表

**模組 README**
已在課程清單新增課程 12 及 13
已新增實用指南章節，並加入分頁連結
已新增課程 5.15 (自訂傳輸) 及 5.16 (通訊協定功能)

**study_guide.md**
- 已更新心智圖，加入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、通訊協定功能深入探討

## 2026年1月28日

### MCP 規格 2025-11-25 合規性檢視

#### 核心概念強化 (01-CoreConcepts/)
- **新增用戶端基本元素 — Roots**: 新增有關 Roots 用戶端基本元素的全面文件，讓伺服器了解檔案系統邊界及存取權限
- <strong>工具註解</strong>: 新增工具行為註解的文件 (`readOnlyHint`, `destructiveHint`) 以便更妥善地決定工具執行方式
- **Sampling 中的工具呼叫**: 已更新 Sampling 文件，加入 `tools` 及 `toolChoice` 參數，以便在 Sampling 要求期間由模型驅動工具呼叫
- **URL 模式引導**: 新增有關以 URL 為基礎的引導功能文件，支援由伺服器發起的外部網頁互動
- **工作 (實驗性)**: 新增章節，記錄實驗性 Tasks 功能，涵蓋持久執行包裝程式及延後擷取結果
- <strong>圖示支援</strong>: 註明工具、資源、資源範本及提示現可將圖示加入為額外中繼資料

#### 文件更新
- **README.md**: 加入 MCP 規格 2025-11-25 版本參照及按日期版本控制的說明
- **study_guide.md**: 更新課程地圖，在核心概念章節加入 Tasks 和 Tool Annotations；更新文件時間戳記

#### 規格符合性驗證
- <strong>通訊協定版本</strong>: 確認所有文件均參照現行 MCP 規格 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件準確度
- <strong>原語文件</strong>: 驗證伺服器原語 (資源、提示、工具) 及用戶端原語 (Sampling、Elicitation、Logging、Roots)
- <strong>傳輸機制</strong>: 確認 STDIO 和 Streamable HTTP 傳輸文件準確無誤
- <strong>安全指引</strong>: 確認內容符合現行 MCP 安全最佳做法文件

#### 已記錄的 MCP 2025-11-25 主要功能
- **OpenID Connect 探索**: 透過 OIDC 探索驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級制度**: 正式訂明 SDK 功能支援及維護要求
- <strong>管治架構</strong>: 正式訂明 MCP 管治中的工作組及興趣小組

### 安全文件重大更新 (02-Security/)

#### MCP 安全峰會工作坊 (嚮導) 整合
- <strong>全新實作培訓資源</strong>: 新增全面整合 [MCP 安全峰會工作坊 (嚮導)](https://azure-samples.github.io/sherpa/) 涵蓋所有安全文件
- <strong>遠征路線涵蓋範圍</strong>: 記錄從大本營到峰頂的完整營地至營地行程
- **OWASP 一致性**: 所有安全指引現均對應 OWASP MCP Azure 安全指南中的風險

#### 整合 OWASP MCP 十大風險
- <strong>新章節</strong>: 在主要安全 README 加入 OWASP MCP 十大安全風險表及 Azure 緩解措施
- <strong>以風險為本的文件</strong>: 更新 mcp-security-controls-2025.md，為各安全範疇加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure 安全指南的參考架構及實作模式

#### 已更新的安全檔案
- **README.md**: 加入嚮導工作坊概覽、遠征路線表、OWASP MCP 十大風險摘要及實作培訓章節
- **mcp-security-controls-2025.md**: 將標題更新至 2026 年 2 月，加入 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致問題
- **mcp-security-best-practices-2025.md**: 加入嚮導及 OWASP 資源章節，更新時間戳記
- **mcp-best-practices.md**: 加入包含嚮導及 OWASP 連結的實作培訓章節
- **azure-content-safety-implementation.md**: 加入 OWASP MCP06 參照、嚮導營地 3 一致性內容及額外資源章節

#### 新增資源連結
- [MCP 安全峰會工作坊 (嚮導)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP 十大風險](https://owasp.org/www-project-mcp-top-10/)
- 個別 OWASP MCP 風險頁面 (MCP01-MCP10)

### 全課程與 MCP 規格 2025-11-25 保持一致

#### 模組 03 - 入門
- **SDK 文件**: 將 Go SDK 加入官方 SDK 清單；更新所有 SDK 參照，使其符合 MCP 規格 2025-11-25
- <strong>傳輸方式說明</strong>: 更新 STDIO 和 HTTP Streaming 傳輸說明，明確列出規格參照

#### 模組 04 - 實作應用
- **SDK 更新**: 加入 Go SDK；更新 SDK 清單並加入規格版本參照
- <strong>授權規格</strong>: 將 MCP 授權規格連結更新至現行 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 加入有關 MCP 規格 2025-11-25 新功能的備註 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>安全資源</strong>: 在其他參考資料中加入 OWASP MCP 十大風險及嚮導工作坊連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 加入 Swift 和 Rust SDK；將規格連結更新至 2025-11-25
- <strong>規格參照</strong>: 將 MCP 規格連結更新至直接規格網址

#### 模組 07 - 早期採用經驗
- <strong>資源更新</strong>: 在其他資源中加入 MCP 規格 2025-11-25 連結及 OWASP MCP 十大風險

#### 模組 08 - 最佳做法
- <strong>規格版本</strong>: 將 MCP 規格參照更新至 2025-11-25
- <strong>安全資源</strong>: 在其他參考資料中加入 OWASP MCP 十大風險及嚮導工作坊

#### 模組 10 - 簡化 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章由 SDK 版本 (1.9.3) 改為規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP 規格連結；加入 OWASP MCP 十大風險

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP 規格連結更新至 2025-11-25 版本
- <strong>安全資源</strong>: 將 OWASP MCP 十大風險加入官方資源

## 2025 年 12 月 18 日

### 安全文件更新 - MCP 規格 2025-11-25

#### MCP 安全最佳做法 (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>通訊協定版本更新</strong>: 更新為參照最新 MCP 規格 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照由 2025-06-18 更新至 2025-11-25
  - 將文件日期參照由 2025 年 8 月 18 日更新至 2025 年 12 月 18 日
  - 確認所有規格網址均指向現行文件
- <strong>內容驗證</strong>: 根據最新標準全面驗證安全最佳做法
  - **Microsoft 安全方案**: 確認 Prompt Shields 的現行術語及連結 (先前稱為「越獄風險偵測」)、Azure Content Safety、Microsoft Entra ID 及 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認符合最新 OAuth 安全最佳做法
  - **OWASP 標準**: 驗證 OWASP 大型語言模型十大風險的參照仍為最新
  - **Azure 服務**: 確認所有 Microsoft Azure 文件連結及最佳做法
- <strong>標準一致性</strong>: 確認所有參照的安全標準均為最新
  - NIST AI 風險管理框架
  - ISO 27001:2022
  - OAuth 2.1 安全最佳做法
  - Azure 安全及合規框架
- <strong>實作資源</strong>: 驗證所有實作指南連結及資源
  - Azure API Management 驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 密碼管理
  - DevSecOps 管道及監察方案

### 文件品質保證
- <strong>規格符合性</strong>: 確保所有強制性 MCP 安全要求 (必須/不得) 均符合最新規格
- <strong>資源時效性</strong>: 驗證所有連至 Microsoft 文件、安全標準及實作指南的外部連結
- <strong>最佳做法涵蓋範圍</strong>: 確認全面涵蓋驗證、授權、AI 特有威脅、供應鏈安全及企業模式

## 2025 年 10 月 6 日

### 擴展入門章節 – 進階伺服器用法及簡易驗證

#### 進階伺服器用法 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 介紹進階 MCP 伺服器用法的全面指南，涵蓋一般及低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 詳細比較兩種方法，並提供 Python 和 TypeScript 程式碼範例。
  - <strong>以處理常式為本的設計</strong>: 說明以處理常式為本的工具/資源/及提示管理方式，適用於可擴展且靈活的伺服器實作。
  - <strong>實用模式</strong>: 介紹低階伺服器模式在進階功能及架構中發揮作用的真實情境。

#### 簡易驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步指南：在 MCP 伺服器中實作簡易驗證。
  - <strong>驗證概念</strong>: 清楚說明驗證與授權的分別，以及憑證處理方式。
  - <strong>基本驗證實作</strong>: 以中介軟件為本的驗證模式，適用於 Python (Starlette) 及 TypeScript (Express)，並附有程式碼範例。
  - <strong>邁向進階安全性</strong>: 指引說明如何從簡易驗證開始，逐步進階至 OAuth 2.1 和 RBAC，並參照進階安全模組。

這些新增內容提供實用的操作指引，協助建構更穩健、安全及靈活的 MCP 伺服器實作，並連繫基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 全面實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗室學習路徑**: 新增全面的實作課程，教授如何建構整合 PostgreSQL 資料庫、可用於正式環境的 MCP 伺服器
  - <strong>真實世界實作</strong>: 以 Zava Retail 分析用途展示企業級模式
  - <strong>循序漸進的學習安排</strong>:
    - **實驗室 00-03：基礎** - 簡介、核心架構、安全性及多租戶、環境設定
    - **實驗室 04-06：建構 MCP 伺服器** - 資料庫設計及結構描述、MCP 伺服器實作、工具開發  
    - **實驗室 07-09：進階功能** - 語義搜尋整合、測試及偵錯、VS Code 整合
    - **實驗室 10-12：正式環境及最佳做法** - 部署策略、監察及可觀測性、最佳做法及最佳化
  - <strong>企業級技術</strong>: FastMCP 架構、採用 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語義搜尋、多租戶資料存取、向量嵌入、即時監察

#### 術語標準化 - 將模組改稱為實驗室
- <strong>全面更新文件</strong>: 有系統地更新 11-MCPServerHandsOnLabs 中所有 README 檔案，統一使用「實驗室」而非「模組」一詞
  - <strong>章節標題</strong>: 在全部 13 個實驗室中，將「本模組涵蓋的內容」更新為「本實驗室涵蓋的內容」
  - <strong>內容描述</strong>: 在整份文件中將「本模組提供……」改為「本實驗室提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」 
  - <strong>導覽連結</strong>: 在交互參照及導覽中，將所有「模組 XX:」改為「實驗室 XX:」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」
  - <strong>保留技術參照</strong>: 保留組態檔案中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 學習指南增補 (study_guide.md)
- <strong>課程視覺地圖</strong>: 新增「11. 資料庫整合實驗室」章節，並以視覺方式全面呈現實驗室架構
- <strong>存放庫結構</strong>: 將主要章節由十個增至十一個，並詳細說明 11-MCPServerHandsOnLabs
- <strong>學習路徑指引</strong>: 加強導覽指示，涵蓋 00-11 各章節
- <strong>技術涵蓋範圍</strong>: 加入 FastMCP、PostgreSQL 及 Azure 服務整合的詳細內容
- <strong>學習成果</strong>: 強調可用於正式環境的伺服器開發、資料庫整合模式及企業安全性

#### 主要 README 結構增補
- <strong>以實驗室為本的術語</strong>: 更新 11-MCPServerHandsOnLabs 中的主要 README.md，統一採用「實驗室」架構
- <strong>學習路徑編排</strong>: 清晰地從基礎概念循序進展至進階實作及正式環境部署
- <strong>聚焦真實世界應用</strong>: 著重透過企業級模式及技術進行實用的動手學習

### 文件品質及一致性改善
- <strong>強調實作學習</strong>: 在整份文件中加強以實驗室為本的實作方式
- <strong>聚焦企業模式</strong>: 突顯可用於正式環境的實作及企業安全考量
- <strong>技術整合</strong>: 全面涵蓋現代 Azure 服務及 AI 整合模式
- <strong>循序學習</strong>: 清晰而有系統地從基本概念逐步邁向正式環境部署

## 2025 年 9 月 26 日

### 個案研究增補 - GitHub MCP Registry 整合

#### 個案研究 (09-CaseStudy/) - 聚焦生態系統發展
- **README.md**: 大幅擴充，加入全面的 GitHub MCP Registry 個案研究
  - **GitHub MCP Registry 個案研究**: 新增全面個案研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索及部署過程中的零散問題與挑戰
    - <strong>方案架構</strong>: GitHub 的集中式 Registry 方案，支援一鍵安裝至 VS Code
    - <strong>業務影響</strong>: 開發人員入門及生產力的可量化改善
    - <strong>策略價值</strong>: 聚焦模組化代理部署及跨工具互通性
    - <strong>生態系統發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化個案研究結構</strong>: 以一致格式更新全部七個個案研究，並加入全面描述
    - Azure AI 旅遊代理：著重多代理協調
    - Azure DevOps 整合：聚焦工作流程自動化
    - 即時文件擷取：Python 主控台用戶端實作
    - 互動式學習計劃產生器：Chainlit 對話式網頁應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>全面總結</strong>: 重寫總結部分，重點介紹涵蓋多個 MCP 實作範疇的七個案例研究
    - 企業整合、多代理協調、開發者生產力
    - 生態系統發展、教育應用分類
    - 深入剖析架構模式、實作策略及最佳實務
    - 強調 MCP 是成熟且適用於生產環境的協定

#### 學習指南更新 (study_guide.md)
- <strong>課程視覺導覽圖</strong>: 更新心智圖，在案例研究部分加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 由概括描述擴展為七個全面案例研究的詳細分項
- <strong>儲存庫結構</strong>: 更新第 10 節，以反映全面的案例研究內容及具體實作細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日項目，記錄加入 GitHub MCP Registry 及案例研究改進
- <strong>日期更新</strong>: 更新頁尾時間戳記，以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改進
- <strong>一致性提升</strong>: 統一全部七個範例的案例研究格式及結構
- <strong>全面涵蓋</strong>: 案例研究現涵蓋企業、開發者生產力及生態系統發展情境
- <strong>策略定位</strong>: 加強強調 MCP 是部署代理式系統的基礎平台
- <strong>資源整合</strong>: 更新其他資源，加入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴展 — 自訂傳輸及脈絡工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) — 全新進階實作指南
- **README.md**: 自訂 MCP 傳輸機制的完整實作指南
  - **Azure Event Grid 傳輸**: 全面的無伺服器事件驅動傳輸實作
    - C#、TypeScript 及 Python 範例，並整合 Azure Functions
    - 可擴展 MCP 方案的事件驅動架構模式
    - Webhook 接收端及推送式訊息處理
  - **Azure Event Hubs 傳輸**: 高吞吐量串流傳輸實作
    - 適用於低延遲情境的即時串流功能
    - 分區策略及檢查點管理
    - 訊息批次處理及效能最佳化
  - <strong>企業整合模式</strong>: 適用於正式環境的架構範例
    - 透過多個 Azure Functions 進行分散式 MCP 處理
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性及錯誤處理策略
  - <strong>安全性及監控</strong>: Azure Key Vault 整合及可觀測性模式
    - 受控身分驗證及最低權限存取
    - Application Insights 遙測及效能監控
    - 斷路器及容錯模式
  - <strong>測試框架</strong>: 自訂傳輸的全面測試策略
    - 使用測試替身及模擬框架進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能及負載測試注意事項

#### 脈絡工程 (05-AdvancedTopics/mcp-contextengineering/) — 新興 AI 領域
- **README.md**: 全面探討脈絡工程這個新興領域
  - <strong>核心原則</strong>: 完整的脈絡共享、動作決策意識及脈絡視窗管理
  - **MCP 協定的一致性**: MCP 設計如何應對脈絡工程挑戰
    - 脈絡視窗限制及漸進式載入策略
    - 相關性判定及動態脈絡擷取
    - 多模態脈絡處理及安全性考量
  - <strong>實作方法</strong>: 單執行緒與多代理架構
    - 脈絡分塊及優先次序設定技巧
    - 漸進式脈絡載入及壓縮策略
    - 分層脈絡方法及擷取最佳化
  - <strong>評估框架</strong>: 評估脈絡成效的新興指標
    - 輸入效率、效能、質素及使用者體驗方面的考量
    - 脈絡最佳化的實驗方法
    - 故障分析及改進方法

#### 課程導覽更新 (README.md)
- <strong>強化模組結構</strong>: 更新課程表，加入新的進階主題
  - 新增脈絡工程 (5.14) 及自訂傳輸 (5.15) 項目
  - 所有模組均採用一致的格式及導覽連結
  - 更新說明，以反映目前內容範圍

### 目錄結構改進
- <strong>命名標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，與其他進階主題資料夾保持一致
- <strong>內容組織</strong>: 所有 05-AdvancedTopics 資料夾現均遵循一致的命名模式 (mcp-[topic])

### 文件品質提升
- **符合 MCP 規格**: 所有新內容均參照現行 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: C#、TypeScript 及 Python 的全面程式碼範例
- <strong>企業重點</strong>: 內容全面採用適用於正式環境的模式及 Azure 雲端整合
- <strong>視覺化文件</strong>: 使用 Mermaid 圖表呈現架構及流程

## 2025 年 8 月 18 日

### 文件全面更新 — MCP 2025-06-18 標準

#### MCP 安全性最佳實務 (02-Security/) — 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面重寫，符合 MCP Specification 2025-06-18
  - <strong>強制要求</strong>: 加入明確的 MUST/及 MUST NOT 要求，取自官方規格並以清晰的視覺標示呈現
  - **12 項核心安全實務**: 由 15 項清單重組為全面的安全領域
    - Token 安全及驗證，整合外部身分識別提供者
    - 工作階段管理及傳輸安全，包含加密要求
    - AI 專屬威脅防護，整合 Microsoft Prompt Shields
    - 存取控制及權限，遵循最低權限原則
    - 內容安全及監控，整合 Azure Content Safety
    - 供應鏈安全，全面驗證元件
    - OAuth 安全及混淆代理防範，採用 PKCE 實作
    - 事件回應及復原，具備自動化功能
    - 合規及管治，符合監管要求
    - 進階安全控制，採用零信任架構
    - 全面整合 Microsoft 安全生態系統方案
    - 持續演進安全措施，採用適應性實務
  - **Microsoft 安全方案**: 加強 Prompt Shields、Azure Content Safety、Entra ID 及 GitHub Advanced Security 的整合指南
  - <strong>實作資源</strong>: 按官方 MCP 文件、Microsoft 安全方案、安全標準及實作指南分類的全面資源連結

#### 進階安全控制 (02-Security/) — 企業實作
- **MCP-SECURITY-CONTROLS-2025.md**: 全面翻新，採用企業級安全框架
  - **9 個全面的安全領域**: 由基本控制措施擴展為詳細的企業級框架
    - 進階驗證及授權，整合 Microsoft Entra ID
    - Token 安全及防止直接傳遞控制，並進行全面驗證
    - 工作階段安全控制，防止工作階段劫持
    - AI 專屬安全控制，防止提示注入及工具中毒
    - 防止混淆代理攻擊，確保 OAuth Proxy 安全
    - 工具執行安全，採用沙盒及隔離機制
    - 供應鏈安全控制，驗證相依項目
    - 監控及偵測控制，整合 SIEM
    - 事件回應及復原，具備自動化功能
  - <strong>實作範例</strong>: 加入詳細的 YAML 設定區塊及程式碼範例
  - **Microsoft 方案整合**: 全面涵蓋 Azure 安全服務、GitHub Advanced Security 及企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) — 適用於正式環境的實作
- **README.md**: 全面重寫，涵蓋企業安全實作
  - <strong>符合現行規格</strong>: 更新至 MCP Specification 2025-06-18，並納入強制安全要求
  - <strong>強化驗證</strong>: 整合 Microsoft Entra ID，並提供全面的 .NET 及 Java Spring Security 範例
  - **AI 安全整合**: 實作 Microsoft Prompt Shields 及 Azure Content Safety，並提供詳細的 Python 範例
  - <strong>進階威脅緩解</strong>: 以下項目的全面實作範例：
    - 使用 PKCE 及使用者同意驗證防止混淆代理攻擊
    - 透過受眾驗證及安全 Token 管理防止 Token 直接傳遞
    - 透過加密綁定及行為分析防止工作階段劫持
  - <strong>企業安全整合</strong>: Azure Application Insights 監控、威脅偵測流程及供應鏈安全
  - <strong>實作檢查清單</strong>: 清晰區分強制與建議的安全控制，並說明 Microsoft 安全生態系統的優勢

### 文件品質及標準一致性
- <strong>規格參考</strong>: 更新所有參考資料，指向現行 MCP Specification 2025-06-18
- **Microsoft 安全生態系統**: 加強所有安全文件的整合指南
- <strong>實用實作</strong>: 加入 .NET、Java 及 Python 的詳細程式碼範例，並採用企業模式
- <strong>資源整理</strong>: 全面分類官方文件、安全標準及實作指南
- <strong>視覺標示</strong>: 清晰標示強制要求與建議實務


#### 核心概念 (01-CoreConcepts/) — 全面現代化
- <strong>協定版本更新</strong>: 更新為參照現行 MCP Specification 2025-06-18，並採用日期式版本編號 (YYYY-MM-DD 格式)
- <strong>架構調整</strong>: 加強對 Hosts、Clients 及 Servers 的說明，以反映現行 MCP 架構模式
  - 明確界定 Hosts 為協調多個 MCP client 連線的 AI 應用程式
  - 說明 Clients 是維持一對一伺服器關係的協定連接器
  - 補充 Servers 的本機與遠端部署情境
- <strong>基本元素重組</strong>: 全面翻新伺服器及用戶端基本元素
  - 伺服器基本元素：Resources (資料來源)、Prompts (範本)、Tools (可執行函式) ，並提供詳細說明及範例
  - 用戶端基本元素：Sampling (LLM 完成內容)、Elicitation (使用者輸入)、Logging (除錯/監控)
  - 更新為現行的探索 (`*/list`)、擷取 (`*/get`)及執行 (`*/call`) 方法模式
- <strong>協定架構</strong>: 引入雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，並具備生命週期管理及基本元素
  - 傳輸層：STDIO (本機) 及支援 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全框架</strong>: 全面的安全原則，包括明確的使用者同意、資料私隱保護、工具執行安全及傳輸層安全
- <strong>通訊模式</strong>: 更新協定訊息，以展示初始化、探索、執行及通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映現行 MCP SDK 模式

#### 安全性 (02-Security/) — 全面安全性改進  
- <strong>符合標準</strong>: 全面符合 MCP Specification 2025-06-18 的安全要求
- <strong>驗證演進</strong>: 記錄從自訂 OAuth 伺服器轉向委派予外部身分識別提供者的演進 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 加強涵蓋現代 AI 攻擊媒介
  - 詳細介紹提示注入攻擊情境及真實案例
  - 工具中毒機制及「rug pull」攻擊模式
  - 脈絡視窗中毒及模型混淆攻擊
- **Microsoft AI 安全方案**: 全面涵蓋 Microsoft 安全生態系統
  - AI Prompt Shields，具備進階偵測、重點標示及分隔符技巧
  - Azure Content Safety 整合模式
  - 使用 GitHub Advanced Security 保護供應鏈
- <strong>進階威脅緩解</strong>: 以下項目的詳細安全控制：
  - 工作階段劫持，包含 MCP 專屬攻擊情境及加密工作階段 ID 要求
  - MCP Proxy 情境中的混淆代理問題，並明確要求取得同意
  - Token 直接傳遞漏洞及強制驗證控制
- <strong>供應鏈安全</strong>: 擴展 AI 供應鏈涵蓋範圍，包括基礎模型、嵌入服務、脈絡提供者及第三方 API
- <strong>基礎安全性</strong>: 加強與企業安全模式的整合，包括零信任架構及 Microsoft 安全生態系統
- <strong>資源整理</strong>: 按類型分類的全面資源連結 (官方文件、標準、研究、Microsoft 方案、實作指南)

### 文件品質改進
- <strong>結構化學習目標</strong>: 強化學習目標，訂明具體且可執行的成果 
- <strong>交叉參照</strong>: 加入相關安全及核心概念主題之間的連結
- <strong>最新資訊</strong>: 更新所有日期參考及規格連結，以符合現行標準
- <strong>實作指引</strong>: 在兩個章節中加入具體且可執行的實作指引

## 2025 年 7 月 16 日

### README 及導覽改進
- 全面重新設計 README.md 中的課程導覽
- 將 `<details>` 標籤改為更易使用的表格格式
- 在新的「alternative_layouts」資料夾中建立替代版面選項
- 新增卡片式、分頁式及手風琴式導覽範例
- 更新儲存庫結構一節，列出所有最新檔案
- 加強「如何使用本課程」一節，提供清晰建議
- 更新 MCP 規格連結，指向正確網址
- 新增脈絡工程一節 (5.14) 至課程結構

### 學習指南更新
- 全面修訂學習指南，使其符合現行儲存庫結構
- 新增 MCP Clients and Tools 及 Popular MCP Servers 章節
- 更新課程視覺導覽圖，準確呈現所有主題
- 加強進階主題說明，涵蓋所有專門範疇
- 更新案例研究一節，以反映實際範例
- 新增這份全面的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 新增 MCP 圖像生成伺服器的詳細資訊
- 新增使用 Claude in VSCode 的完整章節
- 新增 Cline 終端機用戶端的設定及使用說明
- 更新 MCP 用戶端一節，納入所有熱門用戶端選項
- 改進貢獻範例，採用更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 統一整理所有專門主題資料夾的命名
- 新增脈絡工程資料及範例
- 新增 Foundry 代理整合文件
- 加強 Entra ID 安全性整合文件

## 2025 年 6 月 11 日

### 初次建立
- 發布 MCP 初學者課程的首個版本
- 為全部 10 個主要章節建立基本架構
- 加入視覺化課程地圖，方便導覽
- 加入以多種程式語言編寫的初始範例專案

### 開始使用 (03-GettingStarted/)
- 建立首批伺服器實作範例
- 加入用戶端開發指引
- 加入 LLM 用戶端整合指示
- 加入 VS Code 整合文件
- 實作伺服器發送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 加入用戶端－伺服器架構的詳細說明
- 建立有關主要協定元件的文件
- 記錄 MCP 中的訊息模式

## 2025 年 5 月 23 日

### 儲存庫結構
- 以基本資料夾結構初始化儲存庫
- 為每個主要章節建立 README 檔案
- 設定翻譯基礎架構
- 加入圖片素材及示意圖

### 文件
- 建立介紹課程概覽的初始 README.md
- 新增 CODE_OF_CONDUCT.md 及 SECURITY.md
- 設定 SUPPORT.md，提供尋求協助的指引
- 建立初步的學習指南架構

## 2025 年 4 月 15 日

### 規劃與框架
- 初步規劃 MCP 初學者課程
- 訂定學習目標及目標受眾
- 勾劃課程的 10 個章節架構
- 為範例及個案研究建立概念框架
- 為核心概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->