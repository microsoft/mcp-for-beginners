# 變更記錄：初學者 MCP 課程

本文記錄模型上下文協定 (MCP) 初學者課程的所有重大變更，並按時間倒序記錄 (最新變更排在最前).

## 2026年12月10日

### 更新工具、模型範例及相依項

- 新增可選的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可拋棄式儲存庫及 Python stdio 用戶端和伺服器。內容
  說明程序權限、本機快取及模型資料暴露風險。
- 更新目前的 Inspector 指引及可執行指令，改用已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受到一項
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  歷史驗證記錄保留當時測試的版本。
- 替換 Foundry Toolbox 設定中已棄用模型的範例
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  中的範例，改用 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  effort，而非 temperature，並說明輸出 token 限制。
- 更新受影響範例中的 OpenAI、httpx2 及 Azure Identity 相依項。
  Module 10 現在會檢查 lockfile 一致性，並驗證凍結 `uv` 及
  雜湊校驗 `pip` 安裝在 CI 中的情況。
- 鎖定 Module 11 的 `httpx2` 版本至 `2.17.1`，與文件記載的
  Python 3.13 執行環境相容，並新增 `aiohttp`，這是非同步 Azure Identity 所需的相依項。
- 修正 [C# 用戶端課程中的](./03-GettingStarted/02-client/README.md)
  官方提示及資源範例連結。

## 2026年12月5日

### 處理公開發布準備工作的調查結果

- 更新不可變的 `cross-spawn` 覆寫，使其採用上游 7.1.1 版本
  提交，並更新受影響的 npm lockfile，以修正
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  此更新取代了較早針對新發布安全公告而採取的 7.1.0 緩解措施；
  附日期的遷移記錄保持不變。
- 在轉發供應商請求前，移除未獲批准的 baggage 屬性，
  並在兩個本機 token
  端點拒絕多種用戶端驗證方法。Python 和 TypeScript 回歸案例涵蓋這些修正。
- 更新 Microsoft 安全報告範本，並忽略本機
  環境變體、巢狀建置輸出及 pytest 快取，同時保留
  環境範本。
- 從原始碼控制中移除三個生成的 MCP Apps 檔案。範例的
  指示現在會在啟動前建置其 UI 套件；乾淨建置及
  以 SDK 為基礎的資源測試會重新生成所需輸出。
- 修正目前的一致性摘要，將 README 的範例 CI
  證據更新至最新的 37/37 次主分支執行結果，並替換兩個失效的 Watch
  及 Star 徽章連結。較早的附日期審核結果保持不變。

### 完成用戶端/伺服器一致性檢查關卡

- 新增僅限 loopback 的 Python SDK 驅動程式，涵蓋全部 32 個上游必要用戶端
  情境，不設失敗基準，並保留各情境的線路記錄。
- 新增一個必須因缺少中繼資料的精確檢查而失敗的負向用戶端。
  執行程式測試會拒絕缺少證據、意外通過及不相關的失敗。
- 修正標準 Python gateway 緩衝訂閱回覆的問題，並新增
  副本識別中繼資料。現在有四項檢查通過，基準數由
  34 降至 30；其餘差距均有明確說明，並非宣稱完全符合規範。
- 其後修復 loopback Origin，將基準降至 29 項檢查，
  每項均標示為 `not implemented in lesson scope`。獨立的參考
  測試裝置通過 37/項必要伺服器情境，且不設基準；其
  結果並不代表 basket 課程範例已獲認證。
- 更新了 [關卡文件](./.github/conformance/README.md)、測試
  課程、一致性能力矩陣及實作報告。這取代了
  較早僅涵蓋伺服器的關卡聲明；歷史結果仍保留在 Git 記錄中。

### 保留附日期的遠端互通性證據

- 新增 [Microsoft Learn 線路觀察記錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  記錄一項遭拒的 7 月探索探測，以及另一項明確的舊版連線，
  該連線協商採用 2025-06-18 並列出工具。沒有工具呼叫或憑證。
- 新增選擇加入的觀察器及五項離線測試，以拒絕靜默降級、
  區分授權失敗，並防止將舊版目錄
  描述為 7 月證據。範例 CI 亦會在擷取內容變更時重新執行這些測試。
- 更新能力矩陣及實作報告，同時保留
  Foundry 託管端點的注意事項及 12 月 3 日的觀察記錄。

## 2026年12月4日

### 補齊決策簡報中的生產環境缺口

- 新增實作實驗，每項均包含本機測試裝置及負向測試：
  - [持久化 Tasks](./05-AdvancedTopics/mcp-tasks/README.md)：選擇加入，
    持久化控制代碼、 `tasks/update` 輸入、取消意圖，以及
    拒絕不同的呼叫者。
  - [Gateway 政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由及 `Mcp-Param-*` 根據本文檢查標頭、範圍升級，
    以及 W3C 追蹤內容。
  - [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端憑證及 EMA ID-JAG 交換，並設有
    三個不同的受眾。
  - [探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證，按階段標示 Beta 擴充功能，以及一項
    技能選修課，會比較受信任的技能與經修改的技能。
  - [遷移一個 11 月的同儕端](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    舊版及新版追蹤記錄、靜默降級時的失敗，以及每種語言各一張
    遷移卡。Python、TypeScript、C#、Rust 及 Java 解決方案使用各自的 SDK，驅動相同的凍結同儕端，並且每項都證明權限
    錯誤不會選用較舊的版本。
    錯誤永遠不會選用較舊版本。
  - [兩個真實副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    及 [工具設計](./08-BestPractices/tool-design/README.md).
- 擴充現有課程：
  - 3.18 新增 URL 模式的同意流程。
  - 3.19 新增應用程式層級去重及線路記錄器。
  - 5.4 現在以明確參數、資源 URI 及授權為重點。
  - 5.6 更名為「直接呼叫模型」。
  - 3.2 及 3.13 中有關生命週期的句子不再聲稱每種情況都會以第一個
    請求開始。
- 將無狀態核心課程移植至 Java 和 Rust，並將多次往返
  課程移植至 Java。五種語言現在都會在範例 CI 中重播同一份共用線路逐字稿。
  範例 CI 中重播同一份共用線路逐字稿。
- 發現 TypeScript SDK 2.4.0 的 `serveStdio` 在第一個現代請求後便停止檢查協定
  版本。TypeScript 無狀態核心範例
  新增了每個請求均會執行的標示檢查，並傳回 `-32022`，而
  [TypeScript 遷移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  會說明原因。
- 更新 C# 範例及測試，將版本由 `ModelContextProtocol` 2.4.0 更新至 2.4.1。
- 新增一個固定採用上游版本的相容性工作流程
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。該流程會執行課程 3.17
  伺服器，並以已知失敗的記錄基準進行比對；要求測試裝置
  伺服器通過所有必要情境，並要求刻意損壞的
  伺服器未能通過版本檢查。
- 更新 `AGENTS.md`：00–12 範圍、附日期的 SDK 矩陣，以及
  Inspector、套件還原及一致性結果之間的區別。
- 新增 TypeScript 版本的
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [gateway 政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  及
  [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  核心約定。每項均在範例 CI 中執行。
- 在以下項目新增擷取的追蹤記錄： [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  及 [可靠性輔助範例](./08-BestPractices/reliability-sidecars/README.md):
  「稍後再問」、「目錄變更時通知我」及「告訴我這個
  請求的進度」，並列呈現，每項各有一個失敗追蹤記錄。
- 新增 [能力矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  為每種語言的每個欄位列出證據或 UNVERIFIED 原因。

### 新增訂閱及快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) 中的
  Python 範例：一個 `subscriptions/listen` 帶有資源篩選條件的串流、
  已確認的篩選條件及訂閱 ID、伺服器正常關閉時的快取逐出， `ResourceUpdated`,
  以及因錯過的事件不會重播而重新擷取資料後再次監聽。
  八項 SDK 測試在 CI 中執行，包括傳輸意外 EOF、
  新連線、過期快取協調及復原後更新。
- 新增 [快取實驗](./04-PracticalImplementation/caching/README.md) 至
  模組 4： `ttlMs` 以及 `cacheScope` 提示， `use`/`refresh`/`bypass` 快取
  模式、過期游標逐出及分區共用儲存區。私有快取
  分區包含已驗證的憑證及有效授權
  上下文，而不只是使用者 ID。回歸測試涵蓋範圍縮減、token 輪換、
  政策變更及同一主體的租戶變更。
- 修正 Inspector 訊息記錄 (中的範例：先探索，而非
  強制交握)；以及用戶端課程中的 `ping` 探索說明、安全
  課程中的 `_meta` 要求及 OAuth 強化項目，並修正
  2026-07-28 指引中有關訂閱復原的措辭及擴充階段。
  最佳實務現在列出 Tasks 擴充功能的 `task` 結果類型。

### 透過新的 gateway 轉發分塊請求

- 修正課程 3.17 的 TypeScript gateway 對有效分塊請求傳回 HTTP 500 的問題：
  轉發緩衝本文前先移除傳入的 transfer-encoding 標頭。跨副本測試現在會直接
  透過每種語言的 gateway 傳送分塊請求，不經測試記錄器。
  不經測試記錄器。

### 修補新範例中會啟動程序的相依項

- 將兩個新 TypeScript 範例的傳遞性 `cross-spawn` 相依項固定至
  已驗證的上游 7.1.0 版本提交，與現有範例一致。
  這修正了 [Windows 批次檔命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  及 [Windows 引數注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  問題，同時不變更 MCP SDK 的固定版本。

### 新增多次往返的徵詢範例

- 新增 [課程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 中的
  Python、TypeScript 及 C#範例：以明確的使用者決定選擇非敏感樣式，
  並包括受保護狀態、新的重試 ID 及精確狀態回傳。
- 新增能力、接受/拒絕/取消、格式錯誤的輸入、竄改、過期、
  呼叫者/引數綁定及重播檢查，並以實際 SDK 伺服器及用戶端進行測試。
  預覽為唯讀；狀態保護並非一次性使用限制。
- 從
  [Sampling 替代方案說明](./03-GettingStarted/14-sampling/README.md).
  連結至新的徵詢課程及明確上下文課程。直接供應商範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) 的 Python、
  TypeScript 及 C#範例：真實探索、獨立請求中繼資料、明確的
  呼叫者綁定 basket 控制代碼、允許清單中的文件，以及兩個 SDK 監聽器
  位於輪詢 gateway 後方。
- 新增線路及 SDK 用戶端測試，涵蓋跨副本續接、所有權、
  標頭一致性、版本錯誤及私有快取提示。範例使用
  loopback 教學身分及程序內共用儲存，而非生產環境驗證或分散式持久化。
  或分散式持久化。

### 修補有漏洞的 dotenv 相依項

- 將 Python 模型用戶端及範圍驗證解決方案由
  `python-dotenv==1.2.1` 更新至 `1.2.2`，這是
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的首個已修補版本。該安全公告涉及重新 `.env` 寫入時跟隨符號連結；這些
  範例會載入環境檔案，而非呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示指向移除層中已刪除的課程 3.14 清單。
  移除後，GitHub 現在將警示 1602/及 1603 列為已修正，因為移除項目
  已進入預設分支；並非手動將警示關閉。

### 移除無效的獨立 MCP 範例

- 移除孤立的 Rust 用戶端清單：其舊版生命週期說明及不存在的
  同級路徑已由可執行的
  [現代 Rust 用戶端取代](./03-GettingStarted/02-client/solution/rust/README.md).
- 移除課程 3.14 的獨立 Sampling 程式碼、產品指派及
  重複的直接供應商比較。即使在 MRTR 中，Sampling 仍已棄用；
  在 MRTR 中， [此處說明的替代方案](./03-GettingStarted/14-sampling/README.md)
  連結至直接供應商用戶端、直接生成及目前的徵詢課程。
- 已更新導覽及 sample-suite 成員資格。延續性完整性，
  到期時間、請求/呼叫者綁定及重播檢查仍保留在僅供 elicitation 使用的
  測試 fixture 中；無需使用已棄用的 Sampling payload。
- 保留了 [變更內容課程](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05 中明確上下文及直接生成的課程，以及以下歷史
  項目。SDK 版本沒有變更，也沒有新增課程 sample。
- 沒有編輯翻譯檔案。確切的移除項目、替換連結、
  驗證限制及重新生成來源均記錄在
  [遷移記錄](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 sample 遷移審核

對每個 sample 與 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
進行審核後發現，repository 已使用目標 SDK，因此遷移規模很小。
完整清單及結果載於
[工作文件/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **資料庫實驗室伺服器 (`11-MCPServerHandsOnLabs/solution`)** 不再呼叫
  SDK 中已棄用的協定記錄 helper。報告工具會透過 Python 的
  模組將經清理的資料列數記錄到 stderr，因為 Logging `logging` 功能已在 2026-07-28 中棄用。線路測試及英文實驗室
  文字已作相應更新，而測試套件現已在將棄用
  警告視為錯誤時通過。
  警告視為錯誤時通過。
- **TypeScript stdio 伺服器 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  套件說明現改為指定規範 2026-07-28，而非 2025-11-25。
  程式碼已使用現代化的 `serveStdio` 進入點。
- SDK 版本沒有變更；現有固定版本已符合目前目標。

## 2026年12月3日

此日期的項目按時間由新至舊排列。

### Microsoft Foundry Toolbox 涵蓋內容 (階段 1–3)

於2026年12月3日以三個堆疊 PR 合併：
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (階段 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (階段 2) 及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (階段 3),
每個階段均以之前的階段為基礎。

- **在課程 3.7 中說明 Foundry Toolkit、Toolbox 與 MCP bridge 的分別** ，以及
  課程 5.13。新增 Foundry Toolkit、Foundry Toolbox 及 MCP bridge 的交叉連結詞彙條目，使
  詞彙表
  [增至](./00-Introduction/glossary.md) 45 個術語 (#1335).
- **新增選修課程 3.16，
  [甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  標示為 *選修 – 需要雲端*. 課程使用 MCP Inspector 及 Python 用戶端列出 toolbox 的工具，
  並解釋 `require_approval=always`
  不會在端點阻止呼叫，亦包括清理步驟。離線
  測試載於 `03-GettingStarted/tests/python/test_toolbox.py`；未有進行對真實 toolbox 的即時
  測試 (#1336).
- **新增選修課程 5.18，
  [使用 Foundry Toolbox 的託管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  標示為 *選修 – 需要雲端*, 只提供 Python 及 .NET sample。呼叫者會在使用任何需要核准的工具前
  先詢問使用者，若無人可作答則拒絕。課程亦涵蓋版本固定、工具搜尋及
  代表使用者登入，標示預覽功能，並包括
  清理步驟。離線核准測試已在 CI 中執行
  ；Python 使用 pytest，並以 (Python 的 pytest 及
  .NET smoke runner)進行測試；未有對真實 toolbox 進行即時測試
  (#1337).
- **在 root README、 *學習指南及 Module 03 和 Module 05 的課程清單中，均將兩課列為*** 選修 – 需要雲端
  。每項均註明課程需要 Azure
  付費資源 (。sample 驗證登記冊)現已納入課程 3.16 的 Python sample 及
  (`.github/samples.json`) 課程 5.18 的 .NET 專案，而 Dependabot 亦會檢查以下項目的 NuGet 套件：
  主分支驗證
  `05-AdvancedTopics`.
- **在:** 提交 `main` 時， `8c13e61`Sample validation run
  [通過全部 31 項工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  （一項選擇工作及 30 項 sample 專案工作） (。這些工作)包括涵蓋課程 3.16 的 Module 03 Python 測試，以及 5.18 的
  Python 和 .NET 工作。
  CodeQL run
  [通過全部六種語言的分析。兩個較早合併提交的 sample 驗證工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  已取消，因為有新推送時，工作流程會取消正在進行的執行。sample 測試以離線方式執行；沒有使用即時
  toolbox、Azure 資源或已部署模型。
  本課程尚未測試
  Toolbox 與 MCP 的相容性。追蹤問題
- 已 `2026-07-28` 關閉，並註明正與 Toolbox 團隊跟進驗證。此處沒有記錄任何相容性測試結果。
  英文來源變更需要自動重新翻譯，包括新增的
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)課程及 sample README。
  未有編輯已生成的翻譯及已翻譯圖片。
  初學者學習旅程及目前狀態
- 透過 PR 合併
  至
  ，每個範疇各有一個 PR。這主要是文件變更，但其中四個 PR 亦有

### 修改程式碼、notebook 或測試

（詳見下文）。 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
將 root README 的重點 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)重新放在快速入門、學習目標、五階段
學習旅程、程度與所需時間估算，以及必要背景知識上。
維護者狀態相關內容已移出學員內容，並移至本 (變更記錄及).

- <strong>修正報告</strong> 新增包含 42 個核心術語的詞彙表
  ，載於
  ，並更新了
  學習指南 [，加入學習路徑，包括](./REMEDIATION_REPORT.md).
- <strong>快速進階路線</strong> 00、01、03.01、03.02、03.13，然後是 02
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 並附上所需時間估算。
  為初學者修訂全部 13 個模組 [，使目標、](./study_guide.md) 先決條件及後續步驟更清晰。每個模組 PR 均列出已變更的英文
  來源。 (在修訂課程的同時修改程式碼及測試) 五種語言的 LLM 用戶端解決方案中，模型建議的工具呼叫現需核准；MCP Apps 課程亦為其控制項
- **加上標示 (00-12)** 簡易驗證 TypeScript 解決方案會在專用模組中處理 token 檔案，並設有 token 測試
  新增 Python calculator 測試
  及
- **資料庫實驗室文件測試:**
  - 修訂兩個 Module 05 notebook
    ，並更新 sample 驗證
    (#1332).
  - 登記冊
    及其測試 (#1332).
  - 主分支驗證
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 在
    提交
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 時， (#1323) Sample validation run
    通過全部 29 項工作 (`.github/samples.json`) （一項選擇工作及 28 項 sample 專案工作） (#1332).
- **，而:** CodeQL run `main` 通過全部六種語言的分析。這些數字只涵蓋上述工作流程。 `5fea3b7`這並不能證明每段課程程式碼片段均可執行，也不涵蓋即時
  [服務供應商、圖形工具或輔助技術、Windows token 檔案](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  私隱，亦不代表任何安全警示已關閉。 (英文來源變更需要自動重新翻譯。自12月2日以來沒有新的翻譯變更)合併，因此已翻譯版本可能落後於這些
  [更新。未有編輯已生成的翻譯及已翻譯圖片。](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  MCP 2026-07-28 遷移、CI 涵蓋範圍及相依項目更新
  於2026年12月3日透過 PR 合併
  至
  ，涵蓋
- 將 Module 00-12 的第一方課程及 sample
  遷移至 MCP
  : 無狀態請求、

### 、請求 metadata、

，以及修訂後的授權及安全指引。Module
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) PR：
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **，以及** 和
  `2026-07-28`。Module 04 在 `server/discover`中的完整遷移
  `resultType`取代了精簡的
  更新。 [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)新增 sample 驗證及更新涵蓋範圍
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **，載於** (PR
  ：sample 登記冊、依路徑篩選的原生驗證、manifest 探索，以及) Dependabot 涵蓋範圍。另新增了
  修正報告
- **缺少指令、非零結束狀態及找不到測試，均會導致失敗而非** 略過。
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)合併了歷史文件更新
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))，載於
  PR #合併例行相依項目更新 #2.1.0（CIMD
- **DCR 驗證 sample** ）、Spring Boot starter parent 4.2.0
  [，以及 pydantic、httpx 和 python-dotenv #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)1314 至
  。
  已合併的修補程式不能證明 GitHub 安全警示已關閉。 [維護者應在具備授權的 Security 分頁存取權限下，確認警示狀態、機密掃描及](./REMEDIATION_REPORT.md).
  CodeQL 的有效設定。詳情不會列於本
  公開檔案中。
- <strong>歷史基準及修正導覽</strong> 將
  [審核報告 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **標示為2026年12月2日的歷史:** `@modelcontextprotocol/node` 基準資料，不改寫原有的數字或 sample 結果。
  連結至/修正報告 (#1304)以了解後續 (#1313),
  變更、目前驗證涵蓋範圍及尚待解決的事項。此配套文件已在 (#PR #1317).
- 中合併
  在 root README 及學習指南中釐清 host、用戶端、伺服器及模型各自的職責。單憑 SDK 版本不足以證明符合規範。
  記錄了12月3日初期帶分頁的 Dependabot 警示快照
  ：回傳的記錄中有一項已修正

### ，並將其視為歷史資料，而非目前的

- 警示狀態。尚未套用的修補程式不代表警示已即時關閉；無法存取的機密掃描 [及安全設定仍未經核實。](./AUDIT_REPORT.md) 2026年12月2日
  驗證審核及協定釐清
- 新增有日期的 [審核報告](./REMEDIATION_REPORT.md) ，內含官方來源
  基準、sample 清單、已觀察到的指令結果、涵蓋缺口，以及
  按優先次序排列的後續工作。這是部分審核，並非安全認證
  [，亦不代表所有 sample 均能正常運作。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 修正了
  MRTR 範例、必要的結果及快取欄位、
- 傳輸移除項目、探索要求，以及授權回應的 issuer (185
  檢查。並釐清回傳狀態的完整性保護及呼叫者綁定。) 區分刻意保留的舊版 SDK 範例與目前 SDK 的
  可用性，並修正學習指南中 Tasks 及 SSE 的標籤。
  December 2, 2026

## 驗證審核及協定釐清

### 新增有日期的

- 審核報告 [，並載有官方來源](./AUDIT_REPORT.md) 基準、sample 清單、已觀察到的指令結果、涵蓋缺口，以及
  按優先次序排列的後續工作。這是部分審核，並非安全認證
  ，亦不代表所有 sample 均能正常運作。
  修正了
- MRTR 範例、必要的結果及快取欄位、 `2026-07-28` 傳輸移除項目、探索要求，以及授權回應的 issuer
  檢查。並釐清回傳狀態的完整性保護及呼叫者綁定。
  區分刻意保留的舊版 SDK 範例與目前 SDK 的
- 可用性，並修正學習指南中 Tasks 及 SSE 的標籤。
  可用性，並修正學習指南中 Tasks 及 SSE 的標籤。
- 已準備好分開、以模組為範圍的相依項目及計算器修正；其
  驗證及合併狀態已記錄在審核報告中，而就
  其後的遷移而言，則記錄在 [補救報告](./REMEDIATION_REPORT.md).
- 亦於 12 月 2 日合併：Python 用戶端現在會遵循工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  已修正進階安全性資源的失效連結
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))，Python
  範例已配合受支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))，而
  常規相依項目更新亦已合併 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文原始碼變更需要自動重新翻譯。沒有編輯產生的翻譯
  及已翻譯圖片。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格對齊

將英文課程內容由候選版本及 `2025-11-25`
基準指引更新至最終 MCP `2026-07-28` 規格。

- <strong>已更新</strong>: 目前版本參照、規格連結、無狀態
  請求指引、 `server/discover`、Streamable HTTP 標頭，以及 Tasks
  擴充功能生命週期，涵蓋 38 個英文文件檔案。
- <strong>已修正</strong>: Elicitation 現在使用 `elicitation/create`，Sampling 使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 使用
  `"input_required"`.
- <strong>已取代</strong>: 不準確的 Root Context 對話狀態課程，改為
  符合協定的 Roots 課程，涵蓋資訊性檔案系統提示、
  目前的多輪往返流程、安全邊界及遷移選項。
- <strong>已說明</strong>: Roots、Sampling、Logging 及 Dynamic Client Registration 已
  棄用於 `2026-07-28`，並記錄建議的替代方案及最早
  移除日期。
- <strong>已標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，並將其保留為舊版
  相容性範例，而非當作目前的實作。
- <strong>安全性指引</strong>: 已更新獨立安全性指南，改用
  每個請求的授權及明確的應用程式狀態控制代碼，取代
  已移除的協定工作階段 ID。Client ID Metadata Documents 現在是
  首選註冊方式，DCR 則僅記載為相容性用途。
- <strong>輔助資料</strong>: 已更新學習指南、貢獻者檢查清單、
  Publora 個案研究及 APIM 個案研究。APIM 操作指南現在建議使用
  目前的 Streamable HTTP `/mcp` 端點，取代已棄用的 `/sse`.
- <strong>標準連結</strong>: 已在英文
  原始 Markdown 中，將已停用及草稿規格 URL 替換為具版本的 `2026-07-28` 連結，同時保留明確的
  舊版連結，以供仍固定使用較舊工具的範例參照。
- <strong>穩定檔名</strong>: 已重新命名最終規格指南及兩份安全性
  指南，移除候選版本及年份後綴，並更新所有英文
  超連結，指向穩定路徑。
- <strong>新增授權範例</strong>: 新增已測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  ，比較首選的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 後備方式。範例包括 RFC 9728 探索、JWKS
  驗證、每項工具的範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 僅編輯英文原始檔；產生的
  翻譯及已翻譯圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 全新 Module 08 配套教材：可靠性 Sidecar 與安全重試

新增一課與供應商無關的配套教材，介紹會產生實際影響的 MCP 工具，
並配合最終 `2026-07-28` 規格。

- <strong>新增</strong>: 這份 [可靠性 sidecar 配套課程][reliability-sidecar]
  以一個支援工單故事、兩張 Mermaid 圖表及重試決策
  流程，說明穩定的操作金鑰、原子式重複請求准入、
  重新核對、證據及 Tasks 擴充功能的界線。
- <strong>新增</strong>: 一項使用 Python 標準程式庫及 SQLite 的故障注入練習，
  使用分開的操作及工單資料庫，示範外部效果提交後遺失回應的情況。六項確定性測試涵蓋天真的
  重複處理、受保護的重新啟動復原、負載衝突、快取結果、
  使用中的請求及並行重複請求准入。
  並行重複請求准入。
- <strong>已更新</strong>: Module 08 現在連結至配套課程，指出
  最終 `2026-07-28` 無狀態請求模型，區分 OpenTelemetry
  可觀察性與已棄用的 MCP logging 功能，並將其
  通用重試範例限制為唯讀操作。
- <strong>選用</strong>: 該課程將可攜式概念對應至一項已標記版本的社群
  實作，而不會將託管服務或網絡呼叫納入
  練習。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新課程：2026-07-28 MCP 規格候選版本

新增即將推出的 `2026-07-28` MCP 規格候選版本 (於 2026 年 5 月 21 日公布；最終版本預定於 2026 年 7 月 28 日推出)的相關內容，並摘述自 [官方公告網誌文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。課程的基準仍為 **MCP Specification 2025-11-25** ，直至新版本推出為止，因此本課程屬於前瞻性指引，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 完整課程，涵蓋無狀態協定核心、 (移除 `initialize` 交握及 `Mcp-Session-Id`)、新增的 `Mcp-Method`/`Mcp-Name` 路由標頭、 `ttlMs`/`cacheScope` 快取中繼資料、中的 W3C Trace Context `_meta`、正式的 Extensions 框架 (MCP Apps 及新的 Tasks 擴充功能)、六項授權強化 SEP、Roots 的棄用/Sampling/Logging，以及工具結構描述全面改用 JSON Schema 2020-12。
- <strong>已更新</strong> ，加入連結至新課程的前瞻提示：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本說明、Sampling/Roots/Logging/Tasks 各節，以及「下一步」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用及 Tasks 擴充功能提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示
  - [README.md](./README.md)：規格一節中的「展望未來」說明，以及新增的 `1.1` 課程模組表項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽下的前瞻項目及附有日期的補充說明
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：關於 `mcp-session-id` 無狀態請求模型之前的傳輸概覽提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：模組概覽中關於 Root Contexts 的提示/Sampling 棄用及 Tasks 擴充功能
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示

## 2026 年 6 月 24 日

### 新課程：在 Copilot app 中使用 MCP

- [工具部分](./12-tooling/README.md) 新增工具部分。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格對齊與範例驗證

已根據目前的 **MCP Specification 2025-11-25** 及最新的官方 SDK 驗證課程，然後修正其餘過時的規格參照，並確認核心範例仍可建置及執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

已更新仍將較舊規格修訂版稱為 *目前/最新* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 已更新「目前標準」橫幅、引言、核心安全原則標題、強制要求標題、Microsoft Entra ID 一節、「參考資料與資源」連結，以及結尾的安全提示 (8 個參照) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 已將「其他資源」中的規格連結及「目前標準」橫幅更新為 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 已替換過時的 `2025-03-26` security-and-trust 連結，改為目前 2025-11-25 版的安全最佳實務頁面
- **03-GettingStarted/14-sampling/README.md**: 已將官方 sampling 文件連結更新為 2025-11-25 版
- **03-GettingStarted/05-stdio-server/README.md**: 已更新現在時態的「目前 MCP 規格」參照，以及「其他資源」中的規格連結至 2025-11-25 版 (為確保準確性，保留歷史性的 SSE 棄用說明)

#### 根據目前 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解決 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，沒有型別錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 已在隔離環境中驗證 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 已通過，並 `FastMCP.list_tools()` 正確傳回 `add` 及 `subtract` 工具
- 已確認所有範例的 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 均可順利解析為目前的 `1.29.0` ，沒有破壞性 API 變更

#### 相依項目固定版本對齊 (填補版本差距)

已提升過時的 SDK 固定版本，讓每個範例均使用目前的 MCP 版本，並符合整個儲存庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 已提升 `@modelcontextprotocol/sdk` 由 `^1.8.0` → `>=1.26.0` ，並將過時的 `"updated for MCP 2025-06-18"` 套件說明更新為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 及 **lab4/code/github_mcp_server/pyproject.toml**: 已提升精確固定版本 `mcp==1.23.0` → `mcp>=1.26.0`；重新產生兩個 `uv.lock` 檔案 (`uv lock`) ，確保鎖定檔解析至目前的 `mcp 1.27.2` ，並與資訊清單保持同步

#### 課程差距分析 — 最新規格功能涵蓋範圍

已確認課程已涵蓋 MCP 2025-11-25 引入及/擴展的所有基本元件，因此沒有剩餘內容缺口：
- **Sampling**: 課程 03-GettingStarted/14-sampling 及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- **Roots**: 已在 00-Introduction、01-CoreConcepts 及 05-AdvancedTopics/mcp-root-contexts
- **Tasks (實驗性長時間執行操作)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- <strong>工具註釋</strong> (`readOnlyHint` / `destructiveHint`)：已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features

### 安全性強化與相依項目漏洞補救

已對每份相依項目資訊清單及範例原始碼進行全面安全審查，並補救所有已報告的 npm 安全公告及一項程式碼層級問題。補救完成後， `npm audit` 報告顯示 **0 個漏洞** 於每個已審核目錄中。

#### npm 相依項目漏洞 (間接相依項目) — 已修正

已審核所有 15 個已提交的 `package-lock.json` 檔案。漏洞僅涉及由 MCP Inspector 開發工具、OpenAI 用戶端及 MCP SDK 引入的間接相依項目；現已全部解決，且範例沒有因此損壞：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 及 **lab3/code/weather_mcp/inspector**: 已升級 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，並清除了套件中包含的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 及 `ws` 安全公告。新增 npm `overrides` 項目，強制使用已修補的 `shell-quote@1.8.4` 以消除 `concurrently`所帶來的其餘嚴重安全公告；並重新產生兩個鎖定檔 (現時有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 已將傳遞相依項目更新至 `qs` (中等風險) 的已修補版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 已將傳遞相依項目更新至 `hono` (中等風險) 的已修補版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 已將傳遞相依項目更新至 `form-data` (高風險) 的已修補版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 已產生缺少的 `package-lock.json` ，確保專案可重現及可審核 (0 個漏洞)

#### 程式碼層級安全修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已從 `shell=True` 工具中移除 `open_in_vscode` 。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會讓資料夾路徑中的 Shell 中繼字元被 `cmd.exe` (解讀，形成命令注入漏洞)。現時會直接啟動已解析的 `Code.exe` ，並將資料夾作為引數傳入——不使用 Shell；功能相同而且安全

#### Python 相依項目審核

- 使用 `pip-audit`. `05-AdvancedTopics` 審核了所有 Python requirements 組合，並 `03-GettingStarted/samples/python` 報告 <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 範圍會解析至目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 指出傳遞相依項目 **`werkzeug` 3.1.1** 存在三項 `safe_join` Windows 裝置名稱 DoS 安全公告—— `CVE-2025-66221`, `CVE-2026-21860`，而 `CVE-2026-27199` (全部已在 3.1.6 中修正)。新增明確的安全固定版本 `werkzeug>=3.1.6` 以確保解析至已修補版本；並使用 `chainlit` / `mcp` / `semantic-kernel` 堆疊確認該限制可正常解析

### 產品名稱重新命名

已更新所有課程內容，以反映 Microsoft 的產品重新命名：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社群連結
- **AGENTS.md**: 已更新 Discord 伺服器參照
- **README.md**: 已更新技術生態系統參照
- **study_guide.md**: 已更新案例研究參照
- **05-AdvancedTopics/README.md**: 已更新模組 5.13 的標題和說明
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題和說明
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已全面更新模組標題和內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究參照
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章和功能
- **08-BestPractices/README.md**: 已更新 Discord 社群連結
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 頻道參照
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署參照
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服務表格
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新資源參照

#### AI Toolkit / AITK → VS Code 的 Microsoft Foundry Toolkit Extension
- **README.md**: 已更新課程主要參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模組標題、概覽及所有模組標題
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新標題、學習目標、設定指示及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新標題、學習目標、MCP 主機表格及交叉參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新標題、徽章、先決條件及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 參照及意見回饋連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件及擴充功能參照

---

## 2026 年 4 月 11 日

### 新增課程、文件修正及相依項目更新

#### 新增課程內容

**模組 05 - 進階主題**
- **課程 5.17：使用 MCP 進行對抗式多智能體推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：新增全面指南，介紹多智能體系統的對抗式辯論模式
  - Mermaid 架構圖：兩個智能體 → 共用 MCP 伺服器 → 辯論逐字稿 → 評審 → 判決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 互相對立的系統提示 (支持方 / 反對方 / 評審) 並明確規定工具使用要求
  - 以 Python、TypeScript 和 C 編寫的辯論協調器# 負責管理回合及轉送論點
  - MCP `ClientSession` 讓協調器連接至實際工具呼叫
  - 用途表格 (幻覺偵測、威脅建模、API 設計審查、事實核實、技術選擇)
  - 安全考量：沙箱執行、工具呼叫驗證、速率限制、審核記錄
  - 包含三個實際情境的結構化練習 (程式碼審查、架構決策、內容審核)

#### 文件修正

**模組 03 - 入門指南**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸執行個體化 (`new StdioServerTransport()`) 及 `server.connect(transport)` 呼叫，使其與同一章節中的 Python 和 .NET 範例一致
- **14-sampling/README.md**: 修正拼寫錯誤——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主要 README.md**
- 新增 5.17 項目 (使用 MCP 進行對抗式多智能體推理) 至課程表格，並直接連結至新課程

**05-AdvancedTopics/README.md**
- 在課程表中新增課程 5.17 的一列

**study_guide.md**
- 在心智圖及進階主題的文字說明中新增對抗式多智能體推理主題

#### 程式碼及安全修正

**模組 05 - 對抗式智能體 (`mcp-adversarial-agents`)**
- **安全修正 — 命令注入**: 將 `execSync` Shell 插值替換為 `execFile` + `promisify` TypeScript 中的 `run_python` 工具，消除了命令注入攻擊面 (現時會將由 LLM 控制的程式碼作為字面 argv 元素傳遞，不涉及 Shell)
- **MCP 工具迴圈連接**: 更新 Python 辯論協調器，改用 `AsyncAnthropic` 用戶端 (以取代會阻塞的同步呼叫 `Anthropic`)，並將即時的 `ClientSession` 直接傳遞至每個智能體回合，透過 `session.list_tools()` 每個回合取得工具定義，並透過 `tool_use` 在迴圈中分派 `session.call_tool()` 區塊，直至模型輸出最終文字回應

#### 相依項目更新

- 已升級 `hono` 至 4.12.12，並套用至多個套件 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件中的版本由 1.19.11 升至 1.19.13
- 已升級 `cryptography` Python 套件中的版本由 46.0.5 升至 46.0.7 (10-StreamliningAIWorkflows 的實驗 3 和 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 中的版本由 4.17.23 升至 4.18.1

#### 翻譯

- 已將 48 種以上語言的翻譯與最新來源變更同步 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全儲存庫驗證及導覽改善

#### 新增課程內容

**模組 03 - 入門指南**
- **12-mcp-hosts/README.md**: 新增 MCP 主機設定的全面指南
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題的疑難排解
  - 主機設定的安全最佳做法

- **13-mcp-inspector/README.md**: 新增 MCP Inspector 偵錯指南
  - 安裝方法 (npx、全域 npm、從原始碼安裝)
  - 透過 stdio 和 HTTP 連接至伺服器/SSE
  - 測試工具、資源及提示工作流程
  - MCP Inspector 與 VS Code 整合
  - 常見偵錯情境及解決方案

**模組 04 - 實作應用**
- **pagination/README.md**: 新增分頁實作指南
  - Python、TypeScript、Java 的游標式分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**模組 05 - 進階主題**
- **mcp-protocol-features/README.md**: 新增協定功能深入解析
  - 進度通知實作
  - 請求取消模式
  - 採用 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 採用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (已更新 24 個以上檔案)

**主要模組 README**
 現時會同時連結至第一課及下一個模組

**02-Security 子檔案**
- 所有 5 份安全補充文件現時均新增「接下來的內容」導覽：

**09-CaseStudy 檔案**
- 所有案例研究檔案現時均新增順序導覽：

**10-StreamliningAI 實驗**
已在模組 10 概覽及模組 11 新增「接下來的內容」一節

#### 程式碼及內容修正

**SDK 及相依項目更新**
修正空白的 openai 版本，使其設為 `^4.95.0`
已將 SDK 由 `^1.8.0` 更新至 `>=1.26.0`
已將 mcp 版本固定為 `>=1.26.0`

<strong>程式碼修正</strong>
修正無效的模型 `gpt-4o-mini` ，改為 `gpt-4.1-mini`

<strong>內容修正</strong>
修正失效連結 `READMEmd` → `README.md`，修正課程標題 `Module 1-3` → `Module 0-3`，修正區分大小寫的路徑
已移除損毀的重複案例研究 5 內容

<strong>初學者指引改善</strong>
為初學者新增適當的導言、學習目標及先決條件

#### 課程更新

**主要 README.md**
- 新增 3.12 項目 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (協定功能) 至課程表格

**模組 README**
將課程 12 和 13 新增至課程清單
新增實用指南一節，並加入分頁連結
新增課程 5.15 (自訂傳輸) 及 5.16 (協定功能)

**study_guide.md**
- 已更新心智圖，加入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、協定功能深入解析

## 2026 年 1 月 28 日

### MCP 規格 2025-11-25 合規性審查

#### 核心概念強化 (01-CoreConcepts/)
- **新增用戶端原語 — Roots**: 新增 Roots 用戶端原語的完整文件，讓伺服器了解檔案系統界線及存取權限
- <strong>工具註釋</strong>: 新增工具行為註釋的文件 (`readOnlyHint`, `destructiveHint`) 以便更妥善地決定工具執行方式
- **Sampling 中的工具呼叫**: 已更新 Sampling 文件，加入 `tools` 及 `toolChoice` 參數，以便在 sampling 請求期間由模型驅動工具呼叫
- **URL 模式引導**: 新增以 URL 為基礎的引導文件，說明由伺服器發起的外部網絡互動
- **工作 (實驗性)**: 新增章節，記錄實驗性 Tasks 功能，涵蓋持久執行包裝器及延後擷取結果
- <strong>圖示支援</strong>: 註明工具、資源、資源範本及提示現可將圖示納入額外中繼資料

#### 文件更新
- **README.md**: 新增 MCP Specification 2025-11-25 版本參照及按日期版本控制的說明
- **study_guide.md**: 更新課程地圖，在核心概念章節加入 Tasks 和 Tool Annotations；更新文件時間戳記

#### 規格合規性驗證
- <strong>通訊協定版本</strong>: 確認所有文件中的參照均指向現行 MCP Specification 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件準確性
- <strong>基元文件</strong>: 驗證伺服器基元 (資源、提示、工具) 及用戶端基元 (取樣、引導、記錄、根目錄)
- <strong>傳輸機制</strong>: 驗證 STDIO 及 Streamable HTTP 傳輸文件的準確性
- <strong>安全指引</strong>: 確認內容符合現行 MCP Security Best Practices 文件

#### 已記錄的 MCP 2025-11-25 主要功能
- **OpenID Connect 探索**: 透過 OIDC 探索身份驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級制度**: 正式制定 SDK 功能支援及維護要求
- <strong>治理架構</strong>: 正式制定 MCP 治理中的工作組及興趣組

### 安全文件重大更新 (02-Security/)

#### MCP Security Summit 工作坊 (Sherpa) 整合
- <strong>新增實作培訓資源</strong>: 新增全面整合 [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) 至所有安全文件
- <strong>遠征路線涵蓋範圍</strong>: 記錄由大本營至峰頂的完整營地間進程
- **符合 OWASP 指引**: 所有安全指引現均對應 OWASP MCP Azure Security Guide 中的風險

#### 整合 OWASP MCP Top 10
- <strong>新增章節</strong>: 在主要 Security README 中新增 OWASP MCP Top 10 安全風險表及 Azure 緩解措施
- <strong>以風險為本的文件</strong>: 更新 mcp-security-controls-2025.md，為各安全領域加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure Security Guide 參考架構及實作模式

#### 已更新的安全檔案
- **README.md**: 新增 Sherpa Workshop 概覽、遠征路線表、OWASP MCP Top 10 風險摘要及實作培訓章節
- **mcp-security-controls-2025.md**: 將標題更新至 2026 年 2 月，並加入 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致問題
- **mcp-security-best-practices-2025.md**: 新增 Sherpa 及 OWASP 資源章節，並更新時間戳記
- **mcp-best-practices.md**: 新增實作培訓章節，包含 Sherpa 及 OWASP 連結
- **azure-content-safety-implementation.md**: 新增 OWASP MCP06 參照、Sherpa Camp 3 一致性內容及其他資源章節

#### 新增資源連結
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 個別 OWASP MCP 風險頁面 (MCP01-MCP10)

### 全課程符合 MCP Specification 2025-11-25

#### 模組 03 - 入門
- **SDK 文件**: 將 Go SDK 加入官方 SDK 清單；更新所有 SDK 參照，以符合 MCP Specification 2025-11-25
- <strong>傳輸方式說明</strong>: 更新 STDIO 及 HTTP Streaming 傳輸說明，明確列出規格參照

#### 模組 04 - 實作應用
- **SDK 更新**: 新增 Go SDK；更新 SDK 清單並加入規格版本參照
- <strong>授權規格</strong>: 將 MCP Authorization 規格連結更新至現行 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 新增有關 MCP Specification 2025-11-25 新功能的說明 (Tasks、Tool Annotations、URL Mode 引導、根目錄)
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 及 Sherpa 工作坊連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 新增 Swift 及 Rust SDK；將規格連結更新至 2025-11-25
- <strong>規格參照</strong>: 將 MCP Specification 連結更新為直接連至規格的網址

#### 模組 07 - 早期採用經驗
- <strong>資源更新</strong>: 在其他資源中新增 MCP Specification 2025-11-25 連結及 OWASP MCP Top 10

#### 模組 08 - 最佳實務
- <strong>規格版本</strong>: 將 MCP Specification 參照更新至 2025-11-25
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 及 Sherpa 工作坊

#### 模組 10 - 簡化 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章由 SDK 版本 (1.9.3) 更改為規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP Specification 連結；新增 OWASP MCP Top 10

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP Specification 連結更新至 2025-11-25 版本
- <strong>安全資源</strong>: 將 OWASP MCP Top 10 加入官方資源

## 2025 年 12 月 18 日

### 安全文件更新 - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>通訊協定版本更新</strong>: 更新為參照最新的 MCP Specification 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照由 2025-06-18 更新至 2025-11-25
  - 將文件日期參照由 2025 年 8 月 18 日更新至 2025 年 12 月 18 日
  - 確認所有規格網址均指向現行文件
- <strong>內容驗證</strong>: 根據最新標準全面驗證安全最佳實務
  - **Microsoft 安全方案**: 核實 Prompt Shields 的現行術語及連結 (之前稱為「越獄風險偵測」)、Azure Content Safety、Microsoft Entra ID 及 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認符合最新 OAuth 安全最佳實務
  - **OWASP 標準**: 驗證 OWASP Top 10 for LLMs 參照仍為最新
  - **Azure 服務**: 核實所有 Microsoft Azure 文件連結及最佳實務
- <strong>標準一致性</strong>: 確認所有引用的安全標準均為現行版本
  - NIST AI 風險管理框架
  - ISO 27001:2022
  - OAuth 2.1 安全最佳實務
  - Azure 安全及合規框架
- <strong>實作資源</strong>: 驗證所有實作指南連結及資源
  - Azure API Management 身份驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 密碼管理
  - DevSecOps 管線及監察方案

### 文件品質保證
- <strong>規格合規性</strong>: 確保所有強制性 MCP 安全要求 (必須/不得) 符合最新規格
- <strong>資源時效性</strong>: 核實所有指向 Microsoft 文件、安全標準及實作指南的外部連結
- <strong>最佳實務涵蓋範圍</strong>: 確認全面涵蓋身份驗證、授權、AI 特有威脅、供應鏈安全及企業模式

## 2025 年 10 月 6 日

### 擴展入門章節 – 進階伺服器用法及簡易身份驗證

#### 進階伺服器用法 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 介紹進階 MCP 伺服器用法的全面指南，涵蓋一般及低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 為兩種方法提供 Python 及 TypeScript 的詳細比較和程式碼範例。
  - <strong>以處理常式為本的設計</strong>: 說明以處理常式為本的工具/資源/提示管理方式，適用於可擴展且靈活的伺服器實作。
  - <strong>實用模式</strong>: 介紹低階伺服器模式在進階功能及架構中的實際適用情境。

#### 簡易身份驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步講解如何在 MCP 伺服器中實作簡易身份驗證。
  - <strong>身份驗證概念</strong>: 清晰說明身份驗證與授權的分別，以及憑證處理方式。
  - <strong>基本身份驗證實作</strong>: 以中介軟件為本的 Python 身份驗證模式 (Starlette) 及 TypeScript (Express)，並附有程式碼範例。
  - <strong>邁向進階安全性</strong>: 指引如何從簡易身份驗證開始，進一步採用 OAuth 2.1 及 RBAC，並參照進階安全模組。

這些新增內容為建構更穩健、安全且靈活的 MCP 伺服器實作提供實用的操作指引，並銜接基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 全面實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗室學習路徑**: 新增全面的實作課程，教授如何建構整合 PostgreSQL 資料庫、可供正式環境使用的 MCP 伺服器
  - <strong>實際應用實作</strong>: 以 Zava Retail 分析用例展示企業級模式
  - <strong>有系統的學習進程</strong>:
    - **實驗室 00-03：基礎** - 簡介、核心架構、安全與多租戶、環境設定
    - **實驗室 04-06：建構 MCP 伺服器** - 資料庫設計與結構描述、MCP 伺服器實作、工具開發  
    - **實驗室 07-09：進階功能** - 語義搜尋整合、測試與除錯、VS Code 整合
    - **實驗室 10-12：正式環境與最佳實務** - 部署策略、監察與可觀測性、最佳實務與最佳化
  - <strong>企業技術</strong>: FastMCP 框架、採用 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語義搜尋、多租戶資料存取、向量嵌入、即時監察

#### 術語標準化 - 將模組改為實驗室
- <strong>全面更新文件</strong>: 有系統地更新 11-MCPServerHandsOnLabs 中所有 README 檔案，改用「實驗室」一詞取代「模組」
  - <strong>章節標題</strong>: 在全部 13 個實驗室中，將「本模組涵蓋內容」更新為「本實驗室涵蓋內容」
  - <strong>內容描述</strong>: 在整份文件中，將「本模組提供……」改為「本實驗室提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」 
  - <strong>導覽連結</strong>: 在交互參照及導覽中，將所有「模組 XX：」改為「實驗室 XX：」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」
  - <strong>保留技術參照</strong>: 保留設定檔案中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 學習指南強化 (study_guide.md)
- <strong>課程視覺地圖</strong>: 新增「11. 資料庫整合實驗室」章節，並以視覺方式全面呈現實驗室架構
- <strong>儲存庫結構</strong>: 將十個主要章節更新為十一個，並詳細介紹 11-MCPServerHandsOnLabs
- <strong>學習路徑指引</strong>: 加強導覽說明，涵蓋 00-11 章節
- <strong>技術涵蓋範圍</strong>: 新增 FastMCP、PostgreSQL 及 Azure 服務整合詳情
- <strong>學習成果</strong>: 強調可供正式環境使用的伺服器開發、資料庫整合模式及企業安全

#### 主要 README 結構強化
- <strong>以實驗室為本的術語</strong>: 更新 11-MCPServerHandsOnLabs 的主要 README.md，統一採用「實驗室」架構
- <strong>學習路徑編排</strong>: 清晰地從基礎概念逐步進展至進階實作，再到正式環境部署
- <strong>着重實際應用</strong>: 強調透過企業級模式及技術進行實用的動手學習

### 文件品質及一致性改善
- <strong>強調動手學習</strong>: 在整份文件中加強以實驗室為本的實踐方式
- <strong>着重企業模式</strong>: 突顯可供正式環境使用的實作及企業安全考量
- <strong>技術整合</strong>: 全面涵蓋現代 Azure 服務及 AI 整合模式
- <strong>學習進程</strong>: 從基本概念到正式環境部署的清晰、有系統路徑

## 2025 年 9 月 26 日

### 案例研究強化 - 整合 GitHub MCP Registry

#### 案例研究 (09-CaseStudy/) - 聚焦生態系統發展
- **README.md**: 大幅擴展，新增全面的 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增全面案例研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索及部署所面臨的分散化挑戰
    - <strong>解決方案架構</strong>: GitHub 的集中式 Registry 方案，支援一鍵安裝至 VS Code
    - <strong>業務影響</strong>: 開發人員入職及生產力方面的可量度改善
    - <strong>策略價值</strong>: 聚焦模組化代理程式部署及跨工具互通性
    - <strong>生態系統發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化案例研究結構</strong>: 以一致格式及全面描述更新全部七個案例研究
    - Azure AI Travel Agents：着重多代理程式協調
    - Azure DevOps 整合：着重工作流程自動化
    - 即時文件擷取：Python 主控台用戶端實作
    - 互動式學習計劃產生器：Chainlit 對話式網頁應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>全面總結</strong>: 重寫總結部分，重點介紹涵蓋多個 MCP 實作範疇的七個案例研究
    - 企業整合、多代理協作編排、開發者生產力
    - 生態系統發展、教育應用分類
    - 深入剖析架構模式、實作策略及最佳實務
    - 強調 MCP 是成熟且可供正式環境使用的協定

#### 學習指南更新 (study_guide.md)
- <strong>課程視覺導覽圖</strong>: 更新心智圖，在案例研究部分加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 由一般描述改為詳細剖析七個全面的案例研究
- <strong>儲存庫結構</strong>: 更新第 10 節，以反映全面的案例研究範圍及具體實作細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日項目，記錄加入 GitHub MCP Registry 及案例研究的改進
- <strong>日期更新</strong>: 更新頁尾時間戳記，以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改進
- <strong>一致性提升</strong>: 統一全部七個案例的格式和結構
- <strong>全面涵蓋</strong>: 案例研究現涵蓋企業、開發者生產力及生態系統發展情境
- <strong>策略定位</strong>: 加強聚焦 MCP 作為部署代理式系統的基礎平台
- <strong>資源整合</strong>: 更新其他資源，加入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴充——自訂傳輸及上下文工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) - 全新進階實作指南
- **README.md**: 自訂 MCP 傳輸機制的完整實作指南
  - **Azure Event Grid 傳輸**: 全面的無伺服器事件驅動傳輸實作
    - C#、TypeScript 及 Python 範例，並整合 Azure Functions
    - 適用於可擴充 MCP 解決方案的事件驅動架構模式
    - Webhook 接收器及推送式訊息處理
  - **Azure Event Hubs 傳輸**: 高吞吐量串流傳輸實作
    - 適用於低延遲情境的即時串流功能
    - 分區策略及檢查點管理
    - 訊息批次處理及效能最佳化
  - <strong>企業整合模式</strong>: 可供正式環境使用的架構範例
    - 透過多個 Azure Functions 分散處理 MCP
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性及錯誤處理策略
  - <strong>安全性及監察</strong>: Azure Key Vault 整合及可觀測性模式
    - 受控身分驗證及最低權限存取
    - Application Insights 遙測及效能監察
    - 斷路器及容錯模式
  - <strong>測試框架</strong>: 自訂傳輸的全面測試策略
    - 使用測試替身及模擬框架進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能及負載測試注意事項

#### 上下文工程 (05-AdvancedTopics/mcp-contextengineering/) - 新興 AI 領域
- **README.md**: 全面探討上下文工程這個新興領域
  - <strong>核心原則</strong>: 完整的上下文共用、動作決策認知及上下文視窗管理
  - **與 MCP 協定的對應**: MCP 設計如何應對上下文工程的挑戰
    - 上下文視窗限制及漸進式載入策略
    - 相關性判定及動態上下文擷取
    - 多模態上下文處理及安全考量
  - <strong>實作方法</strong>: 單執行緒與多代理架構
    - 上下文分塊及優先次序技巧
    - 漸進式上下文載入及壓縮策略
    - 分層上下文方法及擷取最佳化
  - <strong>衡量框架</strong>: 用於評估上下文效能的新興指標
    - 輸入效率、效能、品質及使用者體驗考量
    - 上下文最佳化的實驗方法
    - 失效分析及改進方法

#### 課程導覽更新 (README.md)
- <strong>改進模組結構</strong>: 更新課程表，加入新的進階主題
  - 加入上下文工程 (5.14) 及自訂傳輸 (5.15) 項目
  - 所有模組均採用一致的格式及導覽連結
  - 更新說明，以反映目前內容範圍

### 目錄結構改進
- <strong>名稱標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，以與其他進階主題資料夾保持一致
- <strong>內容整理</strong>: 所有 05-AdvancedTopics 資料夾現均採用一致的命名模式 (mcp-[topic])

### 文件品質提升
- **與 MCP 規格對齊**: 所有新內容均參照現行 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: 全面的程式碼範例，涵蓋 C#、TypeScript 及 Python
- <strong>聚焦企業應用</strong>: 全程採用可供正式環境使用的模式及 Azure 雲端整合
- <strong>視覺化文件</strong>: 使用 Mermaid 圖表呈現架構及流程

## 2025 年 8 月 18 日

### 文件全面更新——MCP 2025-06-18 標準

#### MCP 安全最佳實務 (02-Security/) - 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面改寫，並與 MCP Specification 2025-06-18 對齊
  - <strong>強制要求</strong>: 加入明確的 MUST/及 MUST NOT 要求，取自官方規格並配有清晰的視覺標示
  - **12 項核心安全實務**: 由 15 項清單重整為全面的安全範疇
    - 整合外部身分識別提供者的權杖安全及驗證
    - 具備密碼編譯要求的工作階段管理及傳輸安全
    - 整合 Microsoft Prompt Shields 的 AI 專屬威脅防護
    - 遵循最低權限原則的存取控制及權限管理
    - 整合 Azure Content Safety 的內容安全及監察
    - 全面元件驗證的供應鏈安全
    - 採用 PKCE 實作的 OAuth 安全及混淆代理防護
    - 具備自動化功能的事故回應及復原
    - 符合監管規範的合規及管治
    - 採用零信任架構的進階安全控制
    - 全面整合 Microsoft 安全生態系統解決方案
    - 採用自適應實務持續演進安全措施
  - **Microsoft 安全解決方案**: 加強 Prompt Shields、Azure Content Safety、Entra ID 及 GitHub Advanced Security 的整合指引
  - <strong>實作資源</strong>: 按官方 MCP 文件、Microsoft 安全解決方案、安全標準及實作指南分類的全面資源連結

#### 進階安全控制 (02-Security/) - 企業級實作
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改造為企業級安全框架
  - **9 個全面的安全範疇**: 由基本控制措施擴展為詳細的企業級框架
    - 整合 Microsoft Entra ID 的進階驗證及授權
    - 全面驗證的權杖安全及防透傳控制
    - 防止劫持的工作階段安全控制
    - 防止提示注入及工具投毒的 AI 專屬安全控制
    - 採用 OAuth Proxy 安全性的混淆代理攻擊防護
    - 具備沙盒及隔離功能的工具執行安全
    - 具備相依性驗證功能的供應鏈安全控制
    - 整合 SIEM 的監察及偵測控制
    - 具備自動化功能的事故回應及復原
  - <strong>實作範例</strong>: 加入詳細的 YAML 設定區塊及程式碼範例
  - **Microsoft 解決方案整合**: 全面涵蓋 Azure 安全服務、GitHub Advanced Security 及企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) - 可供正式環境使用的實作
- **README.md**: 全面改寫，提供企業級安全實作內容
  - <strong>與現行規格對齊</strong>: 更新至 MCP Specification 2025-06-18，並納入強制安全要求
  - <strong>加強驗證</strong>: 整合 Microsoft Entra ID，並提供全面的 .NET 及 Java Spring Security 範例
  - **AI 安全整合**: Microsoft Prompt Shields 及 Azure Content Safety 實作，並提供詳細的 Python 範例
  - <strong>進階威脅緩解</strong>: 以下項目的全面實作範例
    - 採用 PKCE 及使用者同意驗證的混淆代理攻擊防護
    - 採用對象驗證及安全權杖管理的權杖透傳防護
    - 採用密碼編譯綁定及行為分析的工作階段劫持防護
  - <strong>企業安全整合</strong>: Azure Application Insights 監察、威脅偵測管線及供應鏈安全
  - <strong>實作檢查清單</strong>: 清晰區分強制與建議的安全控制，並說明 Microsoft 安全生態系統的優勢

### 文件品質及標準對齊
- <strong>規格參照</strong>: 更新所有參照，指向現行 MCP Specification 2025-06-18
- **Microsoft 安全生態系統**: 全面加強整合指引，涵蓋所有安全文件
- <strong>實用實作</strong>: 加入 .NET、Java 及 Python 的詳細程式碼範例和企業模式
- <strong>資源整理</strong>: 全面分類官方文件、安全標準及實作指南
- <strong>視覺標示</strong>: 清晰標示強制要求與建議實務


#### 核心概念 (01-CoreConcepts/) - 全面現代化
- <strong>協定版本更新</strong>: 更新參照，採用現行 MCP Specification 2025-06-18 及以日期為基礎的版本編號 (YYYY-MM-DD 格式)
- <strong>架構調整</strong>: 加強對 Hosts、Clients 及 Servers 的說明，以反映現行 MCP 架構模式
  - 明確將 Hosts 定義為協調多個 MCP 用戶端連線的 AI 應用程式
  - 將 Clients 說明為維持與伺服器一對一關係的協定連接器
  - 補充 Servers 的本機及遠端部署情境
- <strong>原語重整</strong>: 全面改造伺服器及用戶端原語
  - 伺服器原語：資源 (資料來源)、提示 (範本)、工具 (可執行函式) 並附有詳細說明及範例
  - 用戶端原語：抽樣 (LLM 生成結果)、引導輸入 (使用者輸入)、記錄 (偵錯/監察)
  - 更新內容，涵蓋現行的探索 (`*/list`)、擷取 (`*/get`)及執行 (`*/call`) 方法模式
- <strong>協定架構</strong>: 引入雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，並具備生命週期管理及原語
  - 傳輸層：STDIO (本機) 及具備 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全框架</strong>: 全面的安全原則，包括明確的使用者同意、資料私隱保護、工具執行安全及傳輸層安全
- <strong>通訊模式</strong>: 更新協定訊息，以展示初始化、探索、執行及通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映現行 MCP SDK 模式

#### 安全性 (02-Security/) - 全面安全性改革  
- <strong>標準對齊</strong>: 全面符合 MCP Specification 2025-06-18 的安全要求
- <strong>驗證方式演進</strong>: 記錄由自訂 OAuth 伺服器轉向委派予外部身分識別提供者的演進 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 加強涵蓋現代 AI 攻擊途徑
  - 提供具真實案例的詳細提示注入攻擊情境
  - 工具投毒機制及「抽身」攻擊模式
  - 上下文視窗投毒及模型混淆攻擊
- **Microsoft AI 安全解決方案**: 全面涵蓋 Microsoft 安全生態系統
  - AI Prompt Shields 的進階偵測、聚焦提示及分隔符技巧
  - Azure Content Safety 整合模式
  - 用於供應鏈防護的 GitHub Advanced Security
- <strong>進階威脅緩解</strong>: 以下項目的詳細安全控制
  - MCP 專屬攻擊情境及密碼編譯工作階段 ID 要求下的工作階段劫持
  - MCP Proxy 情境中的混淆代理問題，並明確要求取得同意
  - 具備強制驗證控制的權杖透傳漏洞
- <strong>供應鏈安全</strong>: 擴大 AI 供應鏈涵蓋範圍，包括基礎模型、嵌入服務、上下文提供者及第三方 API
- <strong>基礎安全性</strong>: 加強與企業安全模式的整合，包括零信任架構及 Microsoft 安全生態系統
- <strong>資源整理</strong>: 按類型分類的全面資源連結 (官方文件、標準、研究、Microsoft 解決方案、實作指南)

### 文件品質改進
- <strong>結構化學習目標</strong>: 加強學習目標，訂明具體且可執行的成果 
- <strong>交叉參照</strong>: 加入相關安全及核心概念主題之間的連結
- <strong>最新資訊</strong>: 更新所有日期參照及規格連結，以符合現行標準
- <strong>實作指引</strong>: 在兩個部分中加入具體且可執行的實作指引

## 2025 年 7 月 16 日

### README 及導覽改進
- 全面重新設計 README.md 中的課程導覽
- 以更易於瀏覽的表格格式取代 `<details>` 標籤
- 在新的「alternative_layouts」資料夾中建立替代版面選項
- 加入卡片式、分頁式及手風琴式導覽範例
- 更新儲存庫結構部分，納入所有最新檔案
- 加強「如何使用本課程」部分，提供清晰建議
- 更新 MCP 規格連結，指向正確網址
- 加入上下文工程部分 (5.14) 至課程結構

### 學習指南更新
- 全面修訂學習指南，使其符合現行儲存庫結構
- 新增 MCP 用戶端與工具，以及熱門 MCP 伺服器部分
- 更新課程視覺導覽圖，準確反映所有主題
- 加強進階主題說明，涵蓋所有專門範疇
- 更新案例研究部分，以反映實際範例
- 加入本全面的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 加入 MCP 圖像生成伺服器的詳細資訊
- 加入在 VSCode 使用 Claude 的全面章節
- 加入 Cline 終端用戶端的設定及使用說明
- 更新 MCP 用戶端部分，納入所有熱門用戶端選項
- 改進貢獻範例，提供更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 整理所有專門主題資料夾，並統一命名方式
- 加入上下文工程教材及範例
- 加入 Foundry 代理整合文件
- 加強 Entra ID 安全整合文件

## 2025 年 6 月 11 日

### 初次建立
- 發布 MCP 初學者課程的首個版本
- 為全部 10 個主要章節建立基本結構
- 加入視覺化課程地圖以便導覽
- 加入以多種程式語言編寫的初始範例專案

### 開始使用 (03-GettingStarted/)
- 建立首批伺服器實作範例
- 加入用戶端開發指南
- 加入 LLM 用戶端整合指引
- 加入 VS Code 整合文件
- 實作了伺服器傳送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 加入用戶端－伺服器架構的詳細說明
- 建立有關主要協定元件的文件
- 記錄 MCP 中的訊息傳遞模式

## 2025年5月23日

### 儲存庫結構
- 以基本資料夾結構初始化儲存庫
- 為各個主要章節建立 README 檔案
- 設定翻譯基礎設施
- 加入圖片素材和圖表

### 文件
- 建立介紹課程概覽的初始 README.md
- 新增了 CODE_OF_CONDUCT.md 和 SECURITY.md
- 設定 SUPPORT.md，提供尋求協助的指引
- 建立初步的學習指南結構

## 2025年4月15日

### 規劃與框架
- 初步規劃 MCP 初學者課程
- 訂定學習目標和目標受眾
- 規劃課程的 10 個章節結構
- 為範例和案例研究制定概念框架
- 為主要概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->