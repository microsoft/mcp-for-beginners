# 變更記錄：初學者 MCP 課程

本文件記錄 Model Context Protocol (MCP) 初學者課程的所有重大變更。變更依時間倒序記錄 (最新的變更列於最前面).

## 2026 年 12 月 10 日

### 更新工具、模型範例與相依項目

- 新增選用的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可丟棄的儲存庫，以及 Python stdio 用戶端與伺服器。內容
  說明程序權限、本機快取及模型資料暴露風險。
- 更新目前的 Inspector 指引與可執行命令，以使用已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受到一項
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  歷史驗證記錄仍保留當時測試的版本。
- 替換 Foundry Toolbox 設定中的已棄用模型範例
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  所使用的版本 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  effort，而非 temperature，並說明輸出 token 限制。
- 更新受影響範例中的 OpenAI、httpx2 和 Azure Identity 相依項目。
  Module 10 現在會檢查鎖定檔一致性，並驗證凍結的 `uv` 以及
  經雜湊檢查的 `pip` CI 安裝。
- 固定 Module 11 的 `httpx2` 版本為 `2.17.1`，與文件說明的版本相容
  Python 3.13 執行環境，並新增 `aiohttp`，這是非同步 Azure Identity 的必要項目。
- 修正 [C# 用戶端課程中的](./03-GettingStarted/02-client/README.md)
  官方提示與資源範例連結。

## 2026 年 12 月 5 日

### 處理公開發布準備工作的檢查結果

- 更新不可變的 `cross-spawn` 覆寫設定，改用上游 7.1.1 版
  提交，並更新受影響的 npm 鎖定檔，以處理
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  此變更取代先前針對新發布安全公告所採取的 7.1.0 緩解措施；
  有日期的遷移記錄維持不變。
- 轉送提供者請求前，移除未核准的 baggage 屬性，
  並在兩個本機 token 端點拒絕多種用戶端驗證方式。
  Python 和 TypeScript 回歸測試涵蓋這些修正。
- 更新 Microsoft 安全性通報範本，並忽略本機
  環境變體、巢狀建置輸出與 pytest 快取，同時保留
  環境範本。
- 從原始碼控制中移除三個產生的 MCP Apps 檔案。範例的
  指示現在會在啟動前建置 UI 套件；乾淨建置和
  以 SDK 為基礎的資源測試會重新產生必要輸出。
- 修正目前的相容性摘要，並將 README 的範例 CI
  證據更新為最新的 37/次主分支執行結果，並替換兩個失效的 Watch
  與 Star 徽章目標連結。先前有日期的稽核結果維持不變。

### 完成用戶端/伺服器相容性檢查閘門

- 新增僅限 loopback 的 Python SDK 驅動程式，涵蓋所有 32 個必要的上游用戶端
  情境，不設失敗基準，並保留各情境的 wire 記錄。
- 新增一個必須在精確的缺少中繼資料檢查中失敗的負向用戶端。
  執行器測試會拒絕缺少證據、非預期通過及不相關的失敗。
- 修正標準 Python 閘道緩衝訂閱回覆的問題，並新增
  複本身分中繼資料。現在有四項檢查通過，將其基準從
  34 降至 30；其餘差距都有明確列出，並未宣稱完全符合。
- 之後修正 loopback-Origin，將基準降低至 29 項檢查，
  每項都標示為 `not implemented in lesson scope`。獨立的參考
  測試夾具通過 37/個必要的伺服器情境，且不設基準；其
  結果不代表 basket 課程範例已獲認證。
- 更新 [閘門文件](./.github/conformance/README.md)、測試
  課程、功能矩陣與實作報告。這取代了
  先前僅針對伺服器的閘門聲明；歷史結果仍保留在 Git 歷史記錄中。

### 保留有日期的遠端互通性證據

- 新增 [Microsoft Learn wire 觀察記錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  包含一次遭拒的 7 月探索探測，以及另一個明確的舊版連線，
  該連線協商使用 2025-06-18 並列出工具。未呼叫工具，也未使用認證資料。
- 新增選擇性啟用的觀察器與五項離線測試，用來拒絕未提示的降級、
  區分授權失敗，並避免將舊版目錄
  描述為 7 月的證據。若擷取資料變更，範例 CI 也會重新執行這些測試。
- 更新功能矩陣與實作報告，同時保留
  Foundry 託管端點的注意事項，以及 12 月 3 日的觀察記錄。

## 2026 年 12 月 4 日

### 補齊決策簡報中的正式環境缺口

- 新增實作實驗，每項皆含本機測試夾具與負向測試：
  - [耐久性工作](./05-AdvancedTopics/mcp-tasks/README.md)：選擇性啟用、
    持續保存的控制代碼、 `tasks/update` 輸入、取消意圖，以及
    遭拒的不同呼叫者。
  - [閘道政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由，以及 `Mcp-Param-*` 根據本文檢查標頭、範圍升級，
    和 W3C trace context。
  - [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端認證與 EMA ID-JAG 交換，並採用
    三種不同的受眾。
  - [探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證，依階段標示 Beta 擴充功能，並提供
    技能選修課，比較受信任的技能與遭變更的技能。
  - [遷移 November 同儕端](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    舊版與新版追蹤記錄、未提示降級時的失敗，以及各語言的遷移卡
    。Python、TypeScript、C#、Rust 和 Java 解決方案會使用各自的 SDK，驅動相同的凍結同儕端，
    並且都會證明權限
    錯誤不會選用較舊的修訂版。
  - [兩個真實複本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    與 [工具設計](./08-BestPractices/tool-design/README.md).
- 擴充現有課程：
  - 3.18 新增 URL 模式的同意流程。
  - 3.19 新增應用程式層級的去重處理與 wire 記錄器。
  - 5.4 現在以明確引數、資源 URI 與授權為主軸。
  - 5.6 更名為「直接呼叫模型」。
  - 3.2 和 3.13 的生命週期說明不再聲稱第一次
    請求必定如此。
- 將無狀態核心課程移植至 Java 和 Rust，並將多次往返
  課程移植至 Java。五種語言現在都會在範例 CI 中重播同一份共用 wire 逐字稿。
  範例 CI。
- 發現 TypeScript SDK 2.4.0 的 `serveStdio` 在第一次現代請求後便停止檢查協定
  版本。TypeScript 無狀態核心範例新增標示清楚的逐請求檢查，會傳回
  ，而 `-32022`，並由
  [TypeScript 遷移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  說明原因。
- 更新 C# 範例與測試，將版本從 `ModelContextProtocol` 2.4.0 升至 2.4.1。
- 新增固定使用上游版本的相容性工作流程
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。它會執行課程 3.17 的
  伺服器，並與已記錄的已知失敗基準比較；要求測試夾具
  伺服器通過每個必要情境，並要求刻意損壞的
  伺服器無法通過版本檢查。
- 更新 `AGENTS.md`：00–12 範圍、有日期的 SDK 矩陣，以及
  Inspector、套件還原與相容性結果之間的區別。
- 新增 TypeScript 移植版的
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [閘道政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  以及
  [企業驗證選修課的核心合約](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  每項都會在範例 CI 中執行。
- 新增擷取的追蹤記錄至 [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  與 [可靠性輔助功能](./08-BestPractices/reliability-sidecars/README.md):
  「稍後再問」、「目錄變更時通知我」與「告訴我這個
  請求的進度」，並列呈現，各附一筆失敗追蹤記錄。
- 新增 [功能矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  為每個語言欄位列出證據，或說明 UNVERIFIED 的原因。

### 新增訂閱與快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) 於
  Python：包含 `subscriptions/listen` 資源篩選器的串流、
  已確認的篩選器與訂閱 ID、 `ResourceUpdated`,
  伺服器正常關閉時的快取清除，以及重新監聽並重新擷取，因為遺漏的
  事件不會重播。CI 會執行八項 SDK 測試，包括非預期的傳輸
  EOF、新連線、過期快取調和，以及復原後的更新。
- 新增 [快取實驗](./04-PracticalImplementation/caching/README.md) 至
  module 4： `ttlMs` 以及 `cacheScope` 提示、 `use`/`refresh`/`bypass` 快取
  模式、過期游標清除，以及分區的共用儲存區。私有快取
  分區會包含已驗證的認證資料與有效授權
  脈絡，而不只是使用者 ID。回歸測試涵蓋同一主體的範圍縮減、token 輪替、
  政策變更與租用戶變更。
- 更正 Inspector 訊息記錄 (這是先探索的範例，而非
  必要的交握)；用戶端課程中的 `ping` 與探索說明、
  安全性課程中的 `_meta` 要求與 OAuth 強化項目，以及
  2026-07-28 指南中關於訂閱復原與擴充階段的說明。
  最佳實務現在會列出 Tasks 擴充功能的 `task` 結果型別。

### 透過新閘道轉送分塊請求

- 修正課程 3.17 的 TypeScript 閘道將有效分塊請求回傳 HTTP 500 的問題，
  作法是在轉送緩衝後的本文前，移除傳入的 transfer-encoding 標頭。
  跨複本測試現在會直接透過各語言的閘道傳送分塊請求，
  不經過測試記錄器。

### 修補新範例中會啟動程序的相依項目

- 將兩個新 TypeScript 範例的轉遞相依項目 `cross-spawn` 固定至
  已驗證的上游 7.1.0 版提交，與現有範例一致。
  這修正了 [Windows 批次檔命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  與 [Windows 引數注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  問題，且不變更 MCP SDK 的固定版本。

### 新增多次往返的 elicitation 範例

- 新增 [課程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 於
  Python、TypeScript 和 C#：以明確的使用者
  決策選擇非敏感的樣式，並提供受保護的狀態、新的重試 ID，以及精確的狀態回傳。
- 新增功能、接受/拒絕/取消、格式錯誤輸入、竄改、過期、
  呼叫者/引數綁定，以及針對實際 SDK 伺服器與
  用戶端的重播檢查。預覽為唯讀；狀態保護不會強制只能使用一次。
- 從
  [Sampling 替代方案說明](./03-GettingStarted/14-sampling/README.md).
  連結至新的 elicitation 與明確脈絡課程。直接使用提供者的範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) ，使用 Python、
  TypeScript 和 C#：真實探索、獨立的請求中繼資料、明確
  綁定呼叫者的 basket 控制代碼、允許清單中的文件，以及兩個 SDK 監聽器
  位於輪詢式閘道後方。
- 新增 wire 與 SDK 用戶端測試，涵蓋跨複本延續、所有權、
  標頭一致性、版本錯誤與私有快取提示。範例使用
  loopback 教學用身分與行程內共用儲存區，而非正式環境的
  驗證或分散式持久化。

### 修補有漏洞的 dotenv 相依項目

- 將 Python 模型用戶端與範圍驗證解決方案從
  `python-dotenv==1.2.1` 更新至 `1.2.2`，這是
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的第一個已修補版本。此安全公告涉及符號連結追蹤時的 `.env` 覆寫；這些
  範例載入環境檔案，而不會呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示指向移除層中已刪除的課程 3.14 資訊清單。
  GitHub 現在回報警示 1602/和 1603 已在移除內容進入預設分支後修復
  ；這些警示並非手動關閉。

### 移除無效的獨立 MCP 範例

- 移除孤立的 Rust 用戶端清單：其中舊版生命週期與不存在的
  同層路徑已由可執行的
  [現代 Rust 用戶端](./03-GettingStarted/02-client/solution/rust/README.md).
- 取代。
  移除課程 3.14 獨立的 Sampling 程式碼、產品指派及
  重複的直接提供者比較。即使在 MRTR 中，Sampling 仍已棄用； [取代方案](./03-GettingStarted/14-sampling/README.md)
  連結至直接提供者用戶端、直接生成與目前的 elicitation。
- 已更新導覽與範例套件的收錄內容。延續性完整性、
  到期時間、請求/呼叫端繫結與重播檢查仍只在
  僅用於 elicitation 的測試 fixture 中；不需要已棄用的 Sampling payload。
- 保留了 [變更內容說明](./01-CoreConcepts/mcp-2026-07-28.md),
  第 05 模組中明確情境與直接生成的課程，以及下方的歷史
  項目。SDK 版本未變更，也未新增課程範例。
- 未編輯翻譯檔案。確切的移除項目、替換連結、
  驗證限制與重新產生來源均記錄在
  [遷移紀錄](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 範例遷移稽核

針對每個範例依據 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
進行稽核後發現，儲存庫已使用目標 SDK，因此遷移幅度不大。
完整清單與結果請見
[工作檔/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **資料庫實驗課程伺服器 (`11-MCPServerHandsOnLabs/solution`)** 不再呼叫
  SDK 中已棄用的協定記錄輔助程式。報告工具會透過 Python 的
  模組，將經過清理的資料列數記錄到 stderr，因為 Logging `logging` 功能在 2026-07-28 中已棄用。線路測試與英文實驗課程
  文字已同步更新，現在套件在將棄用
  警告視為錯誤的情況下也能通過。
  警告視為錯誤。
- **TypeScript stdio 伺服器 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  套件說明現在改為標示規格 2026-07-28，而非 2025-11-25。
  程式碼原本就已使用新版 `serveStdio` 進入點。
- SDK 版本未變更；現有固定版本已符合目前目標。

## 2026 年 12 月 3 日

此日期的項目依時間由新到舊排列。

### Microsoft Foundry Toolbox 涵蓋範圍 (第 1–3 階段)

於 2026 年 12 月 3 日以三個疊加的 PR 合併：
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (第 1 階段),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (第 2 階段) 以及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (第 3 階段),
每個階段都以之前的階段為基礎。

- **說明 Foundry Toolkit、Toolbox 與 MCP bridge 之間的差異** 內容位於課程 3.7 和
  課程 5.13。新增 Foundry Toolkit、Foundry Toolbox 與 MCP bridge 的交互連結詞彙表項目，使
  詞彙表
  [涵蓋](./00-Introduction/glossary.md) 45 個詞彙 (#1335).
- **新增選修課程 3.16，
  [什麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  標示為 *選修課程－需要雲端資源*. 課程使用 MCP Inspector 與 Python 用戶端列出 toolbox 的工具，
  並說明 `require_approval=always`
  不會在端點阻擋呼叫，且包含清理步驟。離線
  測試位於 `03-GettingStarted/tests/python/test_toolbox.py`；未進行
  連線至實際 toolbox 的測試 (#1336).
- **新增選修課程 5.18，
  [使用 Foundry Toolbox 的託管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  標示為 *選修課程－需要雲端資源*, 僅提供 Python 與 .NET 範例。
  呼叫端會在使用任何需要核准的工具前詢問使用者，若無人
  能回應則予以拒絕。課程也涵蓋版本固定、工具搜尋與
  代表使用者登入，並標示預覽功能，且包含
  清理步驟。CI 會執行離線核准測試 (Python 使用 pytest，另有
  .NET smoke runner)；未進行連線至實際 toolbox 的測試
  (#1337).
- **在兩個課程旁都標示 *選修課程－需要雲端資源*** 並列於根目錄 README、
  學習指南以及第 03 與第 05 模組的課程清單中。每個清單項目
  都說明課程需要 Azure (付費資源)。範例驗證登錄檔
  (`.github/samples.json`) 現在納入課程 3.16 的 Python 範例與
  課程 5.18 的 .NET 專案，且 Dependabot 會檢查
  `05-AdvancedTopics`.
- **主分支驗證:** 在 `main` 提交 `8c13e61`中，
  [範例驗證執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  通過全部 31 個工作 (包括一個選擇工作與 30 個範例專案工作)。其中
  包括涵蓋課程 3.16 的第 03 模組 Python 測試，以及課程 5.18 的
  Python 與 .NET 工作。
  [CodeQL 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  通過全部六種語言分析。較早兩個合併提交的範例驗證執行已取消，
  因為工作流程會在有較新的推送時取消進行中的執行。範例測試皆離線執行，
  沒有使用即時 toolbox、Azure 資源或已部署模型。
  未使用任何即時服務。
- 尚未在本課程中測試 Toolbox 與 MCP 的 `2026-07-28` 相容性。追蹤議題
  、已
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)以後續將與 Toolbox
  團隊跟進驗證的註記結案。此處未記錄任何相容性測試結果。
  未記錄任何相容性測試結果。
- 英文來源變更需要自動重新翻譯，包括新增的
  課程與範例 README。未編輯產生的翻譯與翻譯圖片。
  未編輯產生的翻譯與翻譯圖片。

### 初學者學習路徑與目前狀態

已透過 PR 合併 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
至 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)，每個領域各有一個
PR。這主要是文件變更，但其中四個 PR 也
修改了程式碼、notebook 或測試 (（如下所列）。).

- **重新聚焦根目錄 README** 內容，提供快速入門、學習目標、五階段
  學習路徑、程度與時間估計，以及必要背景知識。
  維護者狀態相關內容已從學習者文件移出，並移至此
  變更記錄與 [修正報告](./REMEDIATION_REPORT.md).
- **新增包含 42 個核心詞彙的詞彙表** ，位於
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) ，並更新
  學習指南 [，加入學習路徑，包括](./study_guide.md) 快速進度路線
  00、01、03.01、03.02、03.13，接著是 02 (並附上時間估計。) 並附上時間估計。
- **為初學者修訂全部 13 個模組 (00-12)** ，讓目標、
  先備條件與後續步驟更清楚。每個模組 PR 都列出已變更的英文
  來源。
- **配合課程變更程式碼與測試:**
  - 所有五種語言的 LLM 用戶端解決方案中，由模型建議的工具呼叫現在都需要核准，且 MCP Apps 課程已標示其控制項
    需要核准。
    (#1332).
  - 簡易驗證 TypeScript 解決方案會在專用模組中處理權杖檔案，
    並包含權杖測試 (#1332).
  - 新增 Python 計算機測試
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 以及
    資料庫實驗課程文件測試
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 修訂兩個第 05 模組 notebook (#1323) 並更新範例驗證
    登錄檔 (`.github/samples.json`) 及其測試 (#1332).
- **主分支驗證:** 在 `main` 提交 `5fea3b7`中，
  [範例驗證執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  通過全部 29 個工作 (包括一個選擇工作與 28 個範例專案工作)，而
  [CodeQL 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  通過全部六種語言分析。這些數字僅涵蓋上述工作流程。
  這不代表每個課程程式碼片段都能執行，也不涵蓋即時
  服務提供者、圖形化工具或輔助科技、Windows 權杖檔案
  隱私，或任何安全性警示是否已結案。
- 英文來源變更需要自動重新翻譯。自 12 月 2 日以來尚未
  合併任何翻譯變更，因此翻譯版本可能尚未反映這些
  更新。未編輯產生的翻譯與翻譯圖片。

### MCP 2026-07-28 遷移、CI 涵蓋範圍與相依性更新

於 2026 年 12 月 3 日透過 PR 合併
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 至
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **將第 00–12 模組中的第一方課程與範例** 遷移至 MCP
  `2026-07-28`：無狀態請求、 `server/discover`、請求中繼資料、
  `resultType`以及修訂後的授權與安全性指引。模組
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)，以及
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- <strong>以可執行的現行範例</strong> (取代過時或不受支援的範例，包括虛構 API、舊式
  後通道，以及缺乏支援的統計與合規性宣稱) ，改用
  可執行的現行範例。
- <strong>合併模組範圍的相依性更新</strong> 涵蓋第 02、03、04 與
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)模組，並
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))合併。第 04 模組的
  完整遷移由 #1301 取代最精簡的 #1282 更新。
- <strong>新增範例驗證與更新涵蓋範圍</strong> 於
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)中：新增
  範例登錄檔、依路徑篩選的原生驗證、資訊清單探索，以及
  Dependabot 涵蓋範圍。另新增 [修正報告](./REMEDIATION_REPORT.md).
  缺少指令、非零結束狀態與未找到測試時都會導致失敗，而非
  略過。
- <strong>合併歷史文件更新</strong> 於
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **合併一般相依性更新:** `@modelcontextprotocol/node` 2.1.0，更新
  CIMD/DCR 驗證範例 (#1304)，Spring Boot starter parent 4.2.0 (#1313),
  以及 pydantic、httpx 與 python-dotenv (#1314 至 #1317).
- 已合併的修補程式不代表 GitHub 安全性警示已結案。
  維護者應使用獲授權的 Security 索引標籤存取權，確認警示狀態、密鑰
  掃描與有效的 CodeQL 設定。詳細資訊不會放在這個
  公開檔案中。

### 歷史基準與修正導覽

- 將 [稽核報告](./AUDIT_REPORT.md) 標記為 12 月 2 日的歷史
  基準，未改寫原始數量或範例結果。
- 連結至 [修正報告](./REMEDIATION_REPORT.md) 以了解後續
  變更、目前的驗證涵蓋範圍與尚待解決的阻礙。這份
  配套文件於
  [PR 中合併。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 已釐清根目錄 README 與學習指南中的主機、用戶端、伺服器和模型職責。
  僅憑 SDK 版本無法證明符合規範。
- 記錄 12 月 3 日初期分頁式 Dependabot 警示快照 (185
  其中包含回傳的記錄，且有一筆已修正) 並將其視為歷史資料，而非目前的
  警示狀態。尚未套用的修補程式不代表警示已即時結案；無法存取的密鑰掃描
  與安全性設定仍未經驗證。

## 2026 年 12 月 2 日

### 驗證稽核與協定說明

- 新增附日期的 [稽核報告](./AUDIT_REPORT.md) 其中包含依據官方來源建立的
  基準、範例清單、觀察到的指令結果、涵蓋缺口，以及
  按優先順序排列的後續工作。這是部分稽核，不代表已通過安全審查，
  也不表示每個範例都能運作。
- 修正 `2026-07-28` MRTR 範例、必要的結果與快取欄位、
  傳輸移除項目、探索需求，以及授權回應的簽發者
  檢查。釐清回傳狀態的完整性保護與呼叫端繫結。
- 區分刻意保留的舊版 SDK 範例與目前 SDK 的
  可用性，並修正學習指南中 Tasks 與 SSE 的標示。
- 已準備好分別限定於各模組的相依套件與計算器修正；其
  驗證與合併狀態記錄於稽核報告中，而針對
  後續遷移，則記錄於 [修正報告](./REMEDIATION_REPORT.md).
- 也於 12 月 2 日合併：Python 用戶端現在會遵循工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  已修正 Advanced Security 資源連結失效問題
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))，Python
  範例已調整為符合支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))，且
  一般相依套件更新已合併 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文來源變更需要自動重新翻譯。未編輯產生的翻譯
  與翻譯後的圖片。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格對齊

將英文課程內容從候選版本與 `2025-11-25`
基準指南更新為最終 MCP `2026-07-28` 規格。

- <strong>更新</strong>: 目前版本參照、規格連結、無狀態
  請求指南 `server/discover`、Streamable HTTP 標頭，以及 Tasks
  擴充功能的生命週期，涵蓋 38 個英文文件檔案。
- <strong>修正</strong>: Elicitation 現在使用 `elicitation/create`，Sampling 使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 使用
  `"input_required"`.
- <strong>取代</strong>: 不準確的 Root Context 對話狀態課程，改為符合協定的 Roots 課程，內容涵蓋資訊性的檔案系統提示、
  目前的多次往返流程、安全界線
  與遷移選項。
- <strong>釐清</strong>: Roots、Sampling、Logging 與 Dynamic Client Registration 已
  棄用，並於 `2026-07-28`記錄建議的替代方案與最早
  移除日期。
- <strong>標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，並保留為舊版
  相容性範例，而非當作目前的實作方式呈現。
- <strong>安全性指南</strong>: 更新獨立的安全性指南，改採
  每個請求的授權方式，以及明確的應用程式狀態控制代碼，而非
  已移除的協定工作階段 ID。Client ID Metadata Documents 現在是
  建議的註冊途徑，DCR 則僅記載為相容性方案。
- <strong>輔助資料</strong>: 更新了 study guide、貢獻者檢查清單、
  Publora 案例研究與 APIM 案例研究。APIM 操作指南現在建議使用
  目前的 Streamable HTTP `/mcp` 端點，而非已棄用的 `/sse`.
- <strong>標準連結</strong>: 將英文
  來源 Markdown 中已停用及草稿規格網址替換為有版本號的 `2026-07-28` 連結，同時保留明確的
  舊版連結，以供仍固定使用舊工具的範例參照。
- <strong>穩定檔名</strong>: 重新命名最終規格指南與兩份安全性
  指南，移除候選版本與年份後綴，接著更新所有英文
  超連結，指向穩定路徑。
- <strong>新增授權範例</strong>: 新增經測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  ，比較優先採用的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 備援方式。範例包含 RFC 9728 探索、JWKS
  驗證、每個工具的範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 僅編輯英文來源檔案；產生的
  翻譯與翻譯後的圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 新增 Module 08 輔助教材：可靠性 Sidecar 與安全重試

新增一堂不綁定特定廠商的輔助課程，介紹會產生實際影響的 MCP 工具，
並與最終 `2026-07-28` 規格保持一致。

- <strong>新增</strong>: 此 [可靠性 sidecar 輔助課程][reliability-sidecar]
  使用一則支援工單案例、兩張 Mermaid 圖表，以及重試決策
  流程，說明穩定的操作金鑰、原子式重複請求准入、
  調解、證據與 Tasks 擴充功能的界線。
- <strong>新增</strong>: 使用標準函式庫的 Python 與 SQLite 故障注入練習
  以分開的操作資料庫與工單資料庫，示範外部效果提交後
  回應遺失的情況。六項確定性測試涵蓋天真的
  重複執行、防護式重新啟動復原、承載資料衝突、快取結果、
  作用中的宣告，以及並行重複請求准入。
- <strong>更新</strong>: Module 08 現在連結至輔助課程，指出
  最終 `2026-07-28` 無狀態請求模型，區分 OpenTelemetry
  可觀測性與已棄用的 MCP logging 功能，並將其
  通用重試範例限定為唯讀操作。
- <strong>選用</strong>: 此課程將可移植的概念對應至一項加上標籤的社群
  實作，但不會將託管服務或網路呼叫列為
  練習的一部分。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新增課程：2026-07-28 MCP 規格候選版本

新增即將推出的 `2026-07-28` MCP 規格候選版本 (於 2026 年 5 月 21 日公布；最終版本預定於 2026 年 7 月 28 日發布)，內容摘要自 [官方公告網誌文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。在新版本發布之前，課程的基準仍為 **MCP Specification 2025-11-25** 因此本課程定位為前瞻性指南，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) —完整課程涵蓋無狀態協定核心 (移除 `initialize` 交握與 `Mcp-Session-Id`)、新的 `Mcp-Method`/`Mcp-Name` 路由標頭、 `ttlMs`/`cacheScope` 快取中繼資料、 `_meta`中的 W3C Trace Context、正式的 Extensions 架構 (MCP Apps 與新的 Tasks 擴充功能)、六項強化授權的 SEP、Roots 的棄用/Sampling/與 Logging，以及工具結構描述全面改用 JSON Schema 2020-12。
- <strong>更新</strong> 並加入前瞻性提示，連結至新課程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本說明、Sampling/Roots/Logging/與 Tasks 章節，以及「下一步」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用與 Tasks 擴充功能提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示
  - [README.md](./README.md)：規格章節中的「展望未來」說明，以及課程模組表中的新 `1.1` 項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽下的前瞻性項目，以及附有日期的補充說明
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：在無狀態請求模型之前加入有關 `mcp-session-id` 傳輸對應圖的提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：模組概覽中有關 Root Context 的提示/Sampling 的棄用與 Tasks 擴充功能
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示

## 2026 年 6 月 24 日

### 新增課程：在 Copilot app 中使用 MCP

- [工具區段](./12-tooling/README.md) 新增工具區段。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格對齊與範例驗證

依據目前的 **MCP Specification 2025-11-25** 及最新的官方 SDK 驗證課程內容，接著修正其餘過時的規格參照，並確認核心範例仍可建置與執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

更新仍宣稱較舊規格修訂版是 *目前/最新版* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 更新「目前標準」橫幅、簡介、核心安全原則標題、強制要求標題、Microsoft Entra ID 區段、「參考資料與資源」連結，以及結尾的安全性通知 (8 處參照) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 更新「其他資源」中的規格連結，以及「目前標準」橫幅，改為 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 將過時的 `2025-03-26` security-and-trust 連結替換為目前 2025-11-25 的安全性最佳做法頁面
- **03-GettingStarted/14-sampling/README.md**: 將官方 Sampling 文件連結更新為 2025-11-25 版本
- **03-GettingStarted/05-stdio-server/README.md**: 將現在式的「目前 MCP 規格」參照與「其他資源」中的規格連結更新為 2025-11-25 (為求準確，保留歷史性的 SSE 棄用說明)

#### 依據目前的 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已成功解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，且沒有型別錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 已在隔離環境中驗證 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 通過，且 `FastMCP.list_tools()` 正確傳回 `add` 與 `subtract` 工具
- 確認所有範例的 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 都能順利解析為目前的 `1.29.0` 且沒有破壞性 API 變更

#### 相依套件版本固定值對齊 (補齊版本差距)

更新過時的 SDK 固定版本，讓每個範例都採用目前的 MCP 版本，並符合全儲存庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 將 `@modelcontextprotocol/sdk` 從 `^1.8.0` → `>=1.26.0` 升級，並更新過時的 `"updated for MCP 2025-06-18"` 套件說明為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 與 **lab4/code/github_mcp_server/pyproject.toml**: 更新精確固定版本 `mcp==1.23.0` → `mcp>=1.26.0`；重新產生兩個 `uv.lock` 檔案 (`uv lock`) ，讓鎖定檔解析為目前的 `mcp 1.27.2` 版本，並與資訊清單保持同步

#### 課程內容差距分析 — 最新規格功能涵蓋情況

已確認課程內容涵蓋 MCP 2025-11-25 新增的所有原語，/因此沒有遺漏任何內容：
- **Sampling**: 課程 03-GettingStarted/14-sampling 與 05-AdvancedTopics/mcp-sampling
- **Elicitation (包含 URL 模式)**: 已記載於 01-CoreConcepts 與 05-AdvancedTopics/mcp-protocol-features
- **Roots**: 已記載於 00-Introduction、01-CoreConcepts 與 05-AdvancedTopics/mcp-root-contexts
- **Tasks (實驗性長時間執行操作)**: 已記載於 01-CoreConcepts 與 05-AdvancedTopics/mcp-protocol-features
- <strong>工具註解</strong> (`readOnlyHint` / `destructiveHint`)：已記載於 01-CoreConcepts 與 05-AdvancedTopics/mcp-protocol-features

### 安全性強化與相依套件弱點修復

對所有相依套件資訊清單與範例原始碼進行完整安全性檢查，接著修復所有回報的 npm 安全公告與一項程式碼層級的問題。修復後， `npm audit` 報告顯示 **0 個弱點** 於每個已稽核的目錄中。

#### npm 相依套件弱點 (傳遞性) —已修復

已稽核所有 15 個已提交的 `package-lock.json` 檔案。弱點僅限於 MCP Inspector 開發工具、OpenAI 用戶端與 MCP SDK 所引入的傳遞性相依套件；目前均已修復，且範例未受影響：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 以及 **lab3/code/weather_mcp/inspector**: 已升級 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，因此清除了隨附的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 與 `ws` 安全性公告。新增 npm `overrides` 項目，強制使用已修補的 `shell-quote@1.8.4` 以消除由 `concurrently`造成的剩餘重大安全性公告；並重新產生兩個鎖定檔 (目前有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 已將間接相依性更新 `qs` (中度) 至已修補的版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 已將間接相依性更新 `hono` (中度) 至已修補的版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 已將間接相依性更新 `form-data` (高風險) 至已修補的版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 產生缺少的 `package-lock.json` ，讓專案可重現且可稽核 (0 個漏洞)

#### 程式碼層級的安全性修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` 此工具中的 `open_in_vscode` 。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會讓資料夾路徑中的 Shell 中繼字元被解讀為 `cmd.exe` (命令注入攻擊途徑)。現在會直接啟動解析後的 `Code.exe` ，並將資料夾做為引數傳入，不使用 Shell；功能相同且安全

#### Python 相依性稽核

- 已使用 `pip-audit`. `05-AdvancedTopics` 並 `03-GettingStarted/samples/python` 稽核所有 Python requirements 檔案組合，回報 <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本範圍解析為目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 發現間接相依性 **`werkzeug` 3.1.1** 有三項 `safe_join` Windows 裝置名稱阻斷服務安全性公告—— `CVE-2025-66221`, `CVE-2026-21860`、以及 `CVE-2026-27199` (皆已在 3.1.6 中修正)。新增明確的安全性版本固定 `werkzeug>=3.1.6` ，確保解析至已修補版本；並確認此限制可透過 `chainlit` / `mcp` / `semantic-kernel` 堆疊順利解析

### 產品名稱重新命名

已更新所有課程內容，以反映 Microsoft 產品品牌更名：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社群連結
- **AGENTS.md**: 已更新 Discord 伺服器說明
- **README.md**: 已更新技術生態系統相關說明
- **study_guide.md**: 已更新案例研究相關說明
- **05-AdvancedTopics/README.md**: 已更新 Module 5.13 的標題與說明
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題與說明
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已更新完整模組標題與內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究相關說明
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章與功能
- **08-BestPractices/README.md**: 已更新 Discord 社群連結
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 頻道說明
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署說明
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服務資料表
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新資源說明

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: 已更新課程主要內容中的相關說明
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模組標題、概觀與所有模組標題
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新標題、學習目標、設定指示與資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新標題、學習目標、MCP 主機資料表與交叉參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新標題、徽章、先決條件與資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 說明與意見反應連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件與擴充功能說明

---

## 2026 年 4 月 11 日

### 新增課程、文件修正與相依性更新

#### 新增課程內容

**Module 05 - Advanced Topics**
- **課程 5.17：使用 MCP 進行對抗式多代理程式推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：全新且完整的指南，介紹多代理程式系統的對抗式辯論模式
  - Mermaid 架構圖：兩個代理程式 → 共用 MCP 伺服器 → 辯論逐字稿 → 裁判 → 判決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 對立的系統提示 (支持 / 反對 / 裁判) 並明確要求使用工具
  - 以 Python、TypeScript 和 C 編寫的辯論協調器# 負責管理回合並轉送論點
  - MCP `ClientSession` 讓協調器連接至實際工具呼叫的串接
  - 使用案例資料表 (幻覺偵測、威脅建模、API 設計審查、事實查證、技術選型)
  - 安全性考量：沙箱執行、工具呼叫驗證、速率限制、稽核記錄
  - 包含三個實作情境的結構化練習 (程式碼審查、架構決策、內容審核)

#### 文件修正

**Module 03 - Getting Started**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸執行個體化程式碼 (`new StdioServerTransport()`) 以及 `server.connect(transport)` 呼叫，使其與同一節中的 Python 和 .NET 範例一致
- **14-sampling/README.md**: 修正拼字錯誤——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主要 README.md**
- 新增項目 5.17 (使用 MCP 進行對抗式多代理程式推理) ，並在課程表中加入直接連至新課程的連結

**05-AdvancedTopics/README.md**
- 在課程表中新增課程 5.17

**study_guide.md**
- 在心智圖與 Advanced Topics 的文字說明中，新增對抗式多代理程式推理主題

#### 程式碼與安全性修正

**Module 05 - Adversarial Agents (`mcp-adversarial-agents`)**
- **安全性修正 — 命令注入**: 將 `execSync` Shell 插值替換為 `execFile` + `promisify` （TypeScript 中的） `run_python` 工具，消除了命令注入攻擊面 (現在會將由 LLM 控制的程式碼做為字面 argv 元素傳遞，不涉及 Shell)
- **MCP 工具迴圈串接**: 更新 Python 辯論協調器，改用 `AsyncAnthropic` 用戶端 (取代會造成阻塞的同步呼叫 `Anthropic`)，傳入即時的 `ClientSession` 至每個代理程式回合，透過 `session.list_tools()` 取得工具定義，並使用 `tool_use` 派送區塊 `session.call_tool()` ，持續迴圈直到模型輸出最終文字回應

#### 相依性更新

- 已升級 `hono` 多個套件中的相依性至 4.12.12 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件中的相依性，從 1.19.11 升至 1.19.13
- 已升級 `cryptography` Python 套件中的相依性，從 46.0.5 升至 46.0.7 (10-StreamliningAIWorkflows 的 labs 3 和 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 中的相依性，從 4.17.23 升至 4.18.1

#### 翻譯

- 已將 48 種以上語言的翻譯與最新原始內容同步 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全儲存庫驗證與導覽改善

#### 新增課程內容

**Module 03 - Getting Started**
- **12-mcp-hosts/README.md**: 新增完整的 MCP 主機設定指南
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題疑難排解
  - 主機設定安全性最佳做法

- **13-mcp-inspector/README.md**: 新增 MCP Inspector 偵錯指南
  - 安裝方式 (npx、全域 npm、從原始碼安裝)
  - 透過 stdio 和 HTTP 連線至伺服器/SSE
  - 測試工具、資源與提示的工作流程
  - VS Code 與 MCP Inspector 整合
  - 常見偵錯情境與解決方案

**Module 04 - Practical Implementation**
- **pagination/README.md**: 新增分頁實作指南
  - Python、TypeScript、Java 中以游標為基礎的分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**Module 05 - Advanced Topics**
- **mcp-protocol-features/README.md**: 新增深入探討通訊協定功能的內容
  - 進度通知的實作
  - 要求取消模式
  - 使用 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 使用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (已更新 24 個以上的檔案)

**主要模組 README**
 現在會同時連結至第一堂課程與下一個模組

**02-Security 子檔案**
- 所有 5 份補充安全性文件現在都已加入「接下來要做什麼」導覽：

**09-CaseStudy 檔案**
- 所有案例研究檔案現在都有連續導覽：

**10-StreamliningAI Labs**
已在 Module 10 概觀和 Module 11 中新增「接下來要做什麼」區段

#### 程式碼與內容修正

**SDK 與相依性更新**
修正 openai 版本欄位空白的問題，更新為 `^4.95.0`
將 SDK 從 `^1.8.0` 更新至 `>=1.26.0`
將 mcp 版本固定更新為 `>=1.26.0`

<strong>程式碼修正</strong>
修正無效的模型 `gpt-4o-mini` 為 `gpt-4.1-mini`

<strong>內容修正</strong>
修正失效連結 `READMEmd` → `README.md`，修正課程標題 `Module 1-3` → `Module 0-3`，修正大小寫有別的路徑
移除重複且內容損毀的案例研究 5 內容

<strong>初學者指引改善</strong>
為初學者新增適當的介紹、學習目標與先決條件

#### 課程更新

**主要 README.md**
- 新增項目 3.12 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (通訊協定功能) 至課程表

**模組 README**
在課程清單中新增課程 12 和 13
新增實作指南區段，並加入分頁連結
新增課程 5.15 (自訂傳輸) 和 5.16 (通訊協定功能)

**study_guide.md**
- 更新心智圖，納入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、通訊協定功能深入探討

## 2026 年 1 月 28 日

### MCP 規格 2025-11-25 相容性檢查

#### 核心概念強化 (01-CoreConcepts/)
- **新增用戶端基本元件 — Roots**: 新增 Roots 用戶端基本元件的完整文件，讓伺服器能夠了解檔案系統界線與存取權限
- <strong>工具註解</strong>: 新增工具行為註解的文件 (`readOnlyHint`, `destructiveHint`) 以利做出更好的工具執行決策
- **Sampling 中的工具呼叫**: 更新 Sampling 文件，納入 `tools` 以及 `toolChoice` 參數，供模型在 Sampling 要求期間驅動工具呼叫
- **URL 模式引出**: 新增以 URL 為基礎的引出功能文件，說明由伺服器發起的外部網頁互動
- **任務 (實驗性)**: 新增章節，說明實驗性 Tasks 功能，涵蓋可持久執行的包裝函式與延後擷取結果
- <strong>圖示支援</strong>: 註明工具、資源、資源範本和提示現在都可包含圖示作為額外中繼資料

#### 文件更新
- **README.md**: 新增 MCP 規格 2025-11-25 版本參照，以及依日期編號版本的說明
- **study_guide.md**: 更新課程地圖，在核心概念中納入 Tasks 和 Tool Annotations；並更新文件時間戳記

#### 規格遵循驗證
- <strong>協定版本</strong>: 確認所有文件均參照最新的 MCP 規格 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件準確性
- <strong>原語文件</strong>: 驗證伺服器原語 (資源、提示、工具) 以及用戶端原語 (Sampling、Elicitation、Logging、Roots)
- <strong>傳輸機制</strong>: 確認 STDIO 和 Streamable HTTP 傳輸文件的準確性
- <strong>安全性指引</strong>: 確認內容符合最新的 MCP 安全最佳實務文件

#### 已記錄的 MCP 2025-11-25 重要功能
- **OpenID Connect 探索**: 透過 OIDC 探索驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級系統**: 正式訂定 SDK 功能支援和維護要求
- <strong>治理架構</strong>: 正式訂定 MCP 治理中的工作小組和興趣小組

### 安全性文件重大更新 (02-Security/)

#### MCP Security Summit Workshop (Sherpa) 整合
- <strong>新增實作訓練資源</strong>: 新增完整整合內容，涵蓋 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) 遍及所有安全性文件
- <strong>探險路線涵蓋範圍</strong>: 記錄從大本營到山頂的完整營地間進程
- **OWASP 一致性**: 所有安全性指引現在均對應至 OWASP MCP Azure Security Guide 中的風險

#### 整合 OWASP MCP Top 10
- <strong>新章節</strong>: 在主要的 Security README 中新增 OWASP MCP Top 10 安全風險表格及 Azure 緩解措施
- <strong>以風險為本的文件</strong>: 更新 mcp-security-controls-2025.md，為各安全領域加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure Security Guide 的參考架構和實作模式

#### 更新的安全性檔案
- **README.md**: 新增 Sherpa Workshop 概覽、探險路線表、OWASP MCP Top 10 風險摘要和實作訓練章節
- **mcp-security-controls-2025.md**: 將標頭更新為 February 2026，新增 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致問題
- **mcp-security-best-practices-2025.md**: 新增 Sherpa 和 OWASP 資源章節，更新時間戳記
- **mcp-best-practices.md**: 新增包含 Sherpa 和 OWASP 連結的實作訓練章節
- **azure-content-safety-implementation.md**: 新增 OWASP MCP06 參照、Sherpa Camp 3 對應內容及其他資源章節

#### 新增資源連結
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 個別 OWASP MCP 風險頁面 (MCP01-MCP10)

### 全課程符合 MCP 規格 2025-11-25

#### 模組 03 - 開始使用
- **SDK 文件**: 將 Go SDK 加入官方 SDK 清單；更新所有 SDK 參照以符合 MCP 規格 2025-11-25
- <strong>傳輸說明</strong>: 更新 STDIO 和 HTTP Streaming 傳輸說明，明確標示規格參照

#### 模組 04 - 實作應用
- **SDK 更新**: 新增 Go SDK；更新 SDK 清單並加入規格版本參照
- <strong>授權規格</strong>: 將 MCP 授權規格連結更新為最新的 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 新增 MCP 規格 2025-11-25 新功能的說明 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>安全性資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa workshop 連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 新增 Swift 和 Rust SDK；將規格連結更新為 2025-11-25
- <strong>規格參照</strong>: 將 MCP 規格連結更新為直接連至規格的網址

#### 模組 07 - 早期採用經驗
- <strong>資源更新</strong>: 在其他資源中新增 MCP 規格 2025-11-25 連結和 OWASP MCP Top 10

#### 模組 08 - 最佳實務
- <strong>規格版本</strong>: 將 MCP 規格參照更新為 2025-11-25
- <strong>安全性資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa workshop

#### 模組 10 - 簡化 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章從 SDK 版本 (1.9.3) 改為規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP 規格連結；新增 OWASP MCP Top 10

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP 規格連結更新為 2025-11-25 版本
- <strong>安全性資源</strong>: 將 OWASP MCP Top 10 加入官方資源

## 2025 年 12 月 18 日

### 安全性文件更新 - MCP 規格 2025-11-25

#### MCP 安全最佳實務 (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>協定版本更新</strong>: 更新為參照最新的 MCP 規格 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照從 2025-06-18 更新為 2025-11-25
  - 將文件日期參照從 2025 年 8 月 18 日更新為 2025 年 12 月 18 日
  - 確認所有規格網址均指向最新文件
- <strong>內容驗證</strong>: 依據最新標準全面驗證安全最佳實務
  - **Microsoft 安全性解決方案**: 確認 Prompt Shields 的最新術語和連結 (先前稱為「越獄風險偵測」)、Azure Content Safety、Microsoft Entra ID 和 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認內容符合最新 OAuth 安全最佳實務
  - **OWASP 標準**: 驗證 OWASP Top 10 for LLMs 參照仍為最新
  - **Azure 服務**: 確認所有 Microsoft Azure 文件連結和最佳實務
- <strong>標準一致性</strong>: 確認所有參照的安全標準均為最新版本
  - NIST AI 風險管理架構
  - ISO 27001:2022
  - OAuth 2.1 安全最佳實務
  - Azure 安全性與合規性架構
- <strong>實作資源</strong>: 驗證所有實作指南連結和資源
  - Azure API Management 驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 秘密管理
  - DevSecOps 管線和監視解決方案

### 文件品質保證
- <strong>規格遵循</strong>: 確保所有強制性 MCP 安全要求 (必須/不得) 均符合最新規格
- <strong>資源時效性</strong>: 確認所有指向 Microsoft 文件、安全標準和實作指南的外部連結
- <strong>最佳實務涵蓋範圍</strong>: 確認已全面涵蓋驗證、授權、AI 特有威脅、供應鏈安全和企業模式

## 2025 年 10 月 6 日

### 擴充開始使用章節 – 進階伺服器用法與簡易驗證

#### 進階伺服器用法 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 新增完整指南，說明 MCP 伺服器的進階用法，涵蓋一般及低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 針對兩種方式提供 Python 和 TypeScript 的詳細比較及程式碼範例。
  - <strong>以處理常式為基礎的設計</strong>: 說明以處理常式為基礎的工具/資源/提示管理，適用於可擴充且彈性的伺服器實作。
  - <strong>實用模式</strong>: 說明低階伺服器模式適用於進階功能和架構的真實情境。

#### 簡易驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步說明如何在 MCP 伺服器中實作簡易驗證。
  - <strong>驗證概念</strong>: 清楚說明驗證與授權的差異，以及憑證處理方式。
  - <strong>基本驗證實作</strong>: 以中介軟體為基礎的驗證模式，適用於 Python (Starlette) 和 TypeScript (Express)，並附上程式碼範例。
  - <strong>進階安全性的學習路徑</strong>: 提供從簡易驗證開始，再進階至 OAuth 2.1 和 RBAC 的指引，並參照進階安全性模組。

這些新增內容提供實用的操作指引，協助打造更穩健、安全且彈性的 MCP 伺服器實作，並銜接基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 完整實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗室學習路徑**: 新增完整實作課程，透過 PostgreSQL 資料庫整合，打造可供正式環境使用的 MCP 伺服器
  - <strong>真實世界實作</strong>: 以 Zava Retail 分析使用案例示範企業級模式
  - <strong>循序漸進的學習架構</strong>:
    - **實驗室 00-03：基礎** - 簡介、核心架構、安全性與多租用戶、環境設定
    - **實驗室 04-06：建置 MCP 伺服器** - 資料庫設計與結構描述、MCP 伺服器實作、工具開發  
    - **實驗室 07-09：進階功能** - 語意搜尋整合、測試與偵錯、VS Code 整合
    - **實驗室 10-12：正式環境與最佳實務** - 部署策略、監視與可觀測性、最佳實務與最佳化
  - <strong>企業級技術</strong>: FastMCP 架構、搭配 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語意搜尋、多租用戶資料存取、向量嵌入、即時監視

#### 術語標準化 - 將模組改稱為實驗室
- <strong>全面更新文件</strong>: 系統性更新 11-MCPServerHandsOnLabs 中的所有 README 檔案，將「Module」術語改為「Lab」
  - <strong>章節標題</strong>: 將所有 13 個實驗室中的「本模組涵蓋內容」更新為「本實驗室涵蓋內容」
  - <strong>內容描述</strong>: 在整份文件中將「本模組提供……」改為「本實驗室提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」 
  - <strong>導覽連結</strong>: 在交互參照和導覽中，將所有「Module XX:」改為「Lab XX:」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」
  - <strong>保留技術參照</strong>: 保留設定檔中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 強化學習指南 (study_guide.md)
- <strong>視覺化課程地圖</strong>: 新增「11. Database Integration Labs」章節，並以視覺化方式呈現完整實驗室架構
- <strong>儲存庫結構</strong>: 從十個主要章節更新為十一個，並詳述 11-MCPServerHandsOnLabs
- <strong>學習路徑指引</strong>: 強化導覽說明，涵蓋第 00 至 11 節
- <strong>技術涵蓋範圍</strong>: 新增 FastMCP、PostgreSQL 和 Azure 服務整合詳情
- <strong>學習成果</strong>: 強調可供正式環境使用的伺服器開發、資料庫整合模式和企業安全性

#### 強化主要 README 結構
- <strong>以實驗室為基礎的術語</strong>: 更新 11-MCPServerHandsOnLabs 中的主要 README.md，一律採用「Lab」架構
- <strong>學習路徑組織方式</strong>: 清楚呈現從基礎概念、進階實作到正式環境部署的學習進程
- <strong>著重真實情境</strong>: 強調結合企業級模式和技術的實作學習

### 文件品質與一致性改善
- <strong>強調實作學習</strong>: 在整份文件中強化以實驗室為基礎的實作方法
- <strong>著重企業模式</strong>: 強調可供正式環境使用的實作和企業安全性考量
- <strong>技術整合</strong>: 全面涵蓋現代 Azure 服務和 AI 整合模式
- <strong>學習進程</strong>: 從基本概念到正式環境部署的清晰、有系統學習路徑

## 2025 年 9 月 26 日

### 強化案例研究 - 整合 GitHub MCP Registry

#### 案例研究 (09-CaseStudy/) - 著重生態系統發展
- **README.md**: 大幅擴充，新增完整的 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增完整案例研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索與部署所面臨的零散化挑戰
    - <strong>解決方案架構</strong>: GitHub 的集中式 Registry 方法，支援一鍵安裝 VS Code
    - <strong>商業影響</strong>: 開發人員入門和生產力的可量化改善
    - <strong>策略價值</strong>: 著重模組化代理程式部署和跨工具互通性
    - <strong>生態系統發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化案例研究結構</strong>: 以一致格式和完整說明更新全部七項案例研究
    - Azure AI Travel Agents：著重多代理程式協調
    - Azure DevOps Integration：著重工作流程自動化
    - Real-Time Documentation Retrieval：Python 主控台用戶端實作
    - Interactive Study Plan Generator：Chainlit 對話式 Web 應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>完整結論</strong>: 重寫結論章節，重點介紹涵蓋多個 MCP 實作面向的七個案例研究
    - 企業整合、多代理協作、開發人員生產力
    - 生態系統發展、教育應用分類
    - 深入探討架構模式、實作策略與最佳實務
    - 強調 MCP 是成熟且可投入正式環境使用的通訊協定

#### 學習指南更新 (study_guide.md)
- <strong>視覺化課程地圖</strong>: 更新心智圖，在案例研究章節加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 從一般性描述擴充為七個完整案例研究的詳細說明
- <strong>存放庫結構</strong>: 更新第 10 節，反映完整的案例研究內容與具體實作細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日項目，記錄 GitHub MCP Registry 的加入及案例研究的增補
- <strong>日期更新</strong>: 更新頁尾時間戳記以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改善
- <strong>一致性提升</strong>: 統一所有七個範例的案例研究格式與結構
- <strong>完整涵蓋</strong>: 案例研究現已涵蓋企業、開發人員生產力及生態系統發展情境
- <strong>策略定位</strong>: 更強調 MCP 是部署代理式系統的基礎平台
- <strong>資源整合</strong>: 更新其他資源，納入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴充 - 自訂傳輸與脈絡工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) - 全新進階實作指南
- **README.md**: 自訂 MCP 傳輸機制的完整實作指南
  - **Azure Event Grid 傳輸**: 完整的無伺服器事件驅動傳輸實作
    - C#、TypeScript 和 Python 範例，並整合 Azure Functions
    - 可擴充 MCP 解決方案的事件驅動架構模式
    - Webhook 接收器與推播式訊息處理
  - **Azure Event Hubs 傳輸**: 高輸送量串流傳輸實作
    - 適用於低延遲情境的即時串流功能
    - 分割策略與檢查點管理
    - 訊息批次處理與效能最佳化
  - <strong>企業整合模式</strong>: 可投入正式環境使用的架構範例
    - 透過多個 Azure Functions 進行分散式 MCP 處理
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性與錯誤處理策略
  - <strong>安全性與監控</strong>: Azure Key Vault 整合與可觀測性模式
    - 受控識別驗證與最低權限存取
    - Application Insights 遙測與效能監控
    - 斷路器與容錯模式
  - <strong>測試架構</strong>: 自訂傳輸的完整測試策略
    - 使用測試替身與模擬架構進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能與負載測試考量

#### 脈絡工程 (05-AdvancedTopics/mcp-contextengineering/) - 新興 AI 領域
- **README.md**: 深入探討脈絡工程這個新興領域
  - <strong>核心原則</strong>: 完整脈絡共享、動作決策感知與脈絡視窗管理
  - **MCP 通訊協定契合度**: MCP 設計如何因應脈絡工程的挑戰
    - 脈絡視窗限制與漸進式載入策略
    - 相關性判定與動態脈絡擷取
    - 多模態脈絡處理與安全性考量
  - <strong>實作方法</strong>: 單執行緒與多代理架構
    - 脈絡分塊與優先順序技術
    - 漸進式脈絡載入與壓縮策略
    - 分層脈絡方法與擷取最佳化
  - <strong>衡量架構</strong>: 評估脈絡成效的新興指標
    - 輸入效率、效能、品質與使用者體驗考量
    - 脈絡最佳化的實驗方法
    - 失敗分析與改善方法

#### 課程導覽更新 (README.md)
- <strong>強化模組結構</strong>: 更新課程表，納入新的進階主題
  - 新增脈絡工程 (5.14) 與自訂傳輸 (5.15) 項目
  - 所有模組採用一致的格式與導覽連結
  - 更新說明以反映目前內容範圍

### 目錄結構改善
- <strong>名稱標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，以符合其他進階主題資料夾的一致命名方式
- <strong>內容組織</strong>: 所有 05-AdvancedTopics 資料夾現在皆遵循一致的命名模式 (mcp-[topic])

### 文件品質提升
- **符合 MCP 規格**: 所有新內容皆參照目前的 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: C#、TypeScript 和 Python 的完整程式碼範例
- <strong>企業焦點</strong>: 全篇採用可投入正式環境的模式與 Azure 雲端整合
- <strong>視覺化文件</strong>: 用於架構與流程視覺化的 Mermaid 圖表

## 2025 年 8 月 18 日

### 文件全面更新 - MCP 2025-06-18 標準

#### MCP 安全性最佳實務 (02-Security/) - 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面改寫，使內容符合 MCP Specification 2025-06-18
  - <strong>強制要求</strong>: 新增明確的 MUST/與 MUST NOT 要求，並依據官方規格提供清楚的視覺標示
  - **12 項核心安全實務**: 從 15 項清單重新整理為完整的安全領域
    - 權杖安全性與驗證，整合外部身分識別提供者
    - 工作階段管理與傳輸安全性，包含密碼編譯要求
    - AI 專屬威脅防護，整合 Microsoft Prompt Shields
    - 存取控制與權限，遵循最低權限原則
    - 內容安全與監控，整合 Azure Content Safety
    - 供應鏈安全性，全面驗證元件
    - OAuth 安全性與混淆代理預防，採用 PKCE 實作
    - 事件回應與復原，具備自動化功能
    - 法規遵循與治理，符合相關法規
    - 進階安全控制，採用零信任架構
    - Microsoft 安全生態系統整合，提供完整解決方案
    - 持續演進的安全性，採用適應性實務
  - **Microsoft 安全性解決方案**: 加強 Prompt Shields、Azure Content Safety、Entra ID 與 GitHub Advanced Security 的整合指引
  - <strong>實作資源</strong>: 依官方 MCP 文件、Microsoft 安全性解決方案、安全性標準及實作指南分類的完整資源連結

#### 進階安全控制 (02-Security/) - 企業級實作
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改版，採用企業級安全架構
  - **9 個完整的安全領域**: 從基本控制擴充為詳細的企業級架構
    - 進階驗證與授權，整合 Microsoft Entra ID
    - 權杖安全性與防止權杖直通控制，採用完整驗證機制
    - 工作階段安全控制，防止工作階段劫持
    - AI 專屬安全控制，防止提示詞注入與工具投毒
    - 防止混淆代理攻擊，確保 OAuth Proxy 安全性
    - 工具執行安全性，採用沙箱與隔離機制
    - 供應鏈安全控制，驗證相依項目
    - 監控與偵測控制，整合 SIEM
    - 事件回應與復原，具備自動化功能
  - <strong>實作範例</strong>: 新增詳細的 YAML 設定區塊與程式碼範例
  - **Microsoft 解決方案整合**: 完整涵蓋 Azure 安全性服務、GitHub Advanced Security 與企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) - 可投入正式環境的實作
- **README.md**: 全面改寫，適用於企業安全性實作
  - <strong>符合目前規格</strong>: 更新至 MCP Specification 2025-06-18，並納入強制安全性要求
  - <strong>強化驗證</strong>: 整合 Microsoft Entra ID，並提供完整的 .NET 與 Java Spring Security 範例
  - **AI 安全性整合**: 實作 Microsoft Prompt Shields 與 Azure Content Safety，並提供詳細的 Python 範例
  - <strong>進階威脅緩解</strong>: 完整的實作範例，涵蓋
    - 使用 PKCE 與使用者同意驗證來防止混淆代理攻擊
    - 透過對象驗證與安全權杖管理，防止權杖直通
    - 透過密碼編譯綁定與行為分析，防止工作階段劫持
  - <strong>企業安全性整合</strong>: Azure Application Insights 監控、威脅偵測管線與供應鏈安全性
  - <strong>實作檢查清單</strong>: 明確區分強制與建議的安全控制，並說明 Microsoft 安全生態系統的優勢

### 文件品質與標準一致性
- <strong>規格參照</strong>: 將所有參照更新為目前的 MCP Specification 2025-06-18
- **Microsoft 安全生態系統**: 強化所有安全性文件中的整合指引
- <strong>實務實作</strong>: 新增 .NET、Java 和 Python 的詳細程式碼範例與企業模式
- <strong>資源組織</strong>: 完整分類官方文件、安全性標準與實作指南
- <strong>視覺標示</strong>: 清楚標示強制要求與建議實務


#### 核心概念 (01-CoreConcepts/) - 全面現代化
- <strong>通訊協定版本更新</strong>: 更新內容，參照目前的 MCP Specification 2025-06-18，並採用日期式版本管理 (YYYY-MM-DD 格式)
- <strong>架構調整</strong>: 強化 Hosts、Clients 與 Servers 的說明，以反映目前的 MCP 架構模式
  - 明確定義 Hosts 為協調多個 MCP client 連線的 AI 應用程式
  - 將 Clients 描述為維持一對一伺服器關係的通訊協定連接器
  - 補充 Servers 的本機與遠端部署情境
- <strong>基本元件重整</strong>: 全面改版伺服器與用戶端的基本元件
  - 伺服器基本元件：Resources (資料來源)、Prompts (範本)、Tools (可執行函式) 並提供詳細說明與範例
  - 用戶端基本元件：Sampling (LLM 補全)、Elicitation (使用者輸入)、Logging (偵錯/監控)
  - 更新內容，納入目前的探索 (`*/list`)、擷取 (`*/get`)與執行 (`*/call`) 方法模式
- <strong>通訊協定架構</strong>: 介紹雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，包含生命週期管理與基本元件
  - 傳輸層：STDIO (本機) 與含 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全性架構</strong>: 全面的安全性原則，包含明確的使用者同意、資料隱私保護、工具執行安全性與傳輸層安全性
- <strong>通訊模式</strong>: 更新通訊協定訊息，呈現初始化、探索、執行與通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映目前的 MCP SDK 模式

#### 安全性 (02-Security/) - 全面安全性改版  
- <strong>標準一致性</strong>: 全面符合 MCP Specification 2025-06-18 的安全性要求
- <strong>驗證機制演進</strong>: 記錄從自訂 OAuth 伺服器演進至委派給外部身分識別提供者的歷程 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 擴大涵蓋現代 AI 攻擊途徑
  - 提供實際案例，詳細說明提示詞注入攻擊情境
  - 工具投毒機制與「誘餌調包」攻擊模式
  - 脈絡視窗投毒與模型混淆攻擊
- **Microsoft AI 安全性解決方案**: 全面涵蓋 Microsoft 安全生態系統
  - AI Prompt Shields，採用進階偵測、聚焦標示與分隔符號技術
  - Azure Content Safety 整合模式
  - 用於供應鏈防護的 GitHub Advanced Security
- <strong>進階威脅緩解</strong>: 詳細的安全控制，涵蓋
  - MCP 專屬攻擊情境中的工作階段劫持，以及密碼編譯工作階段 ID 要求
  - MCP Proxy 情境中的混淆代理問題，以及明確同意要求
  - 權杖直通弱點，以及強制驗證控制
- <strong>供應鏈安全性</strong>: 擴大 AI 供應鏈涵蓋範圍，包含基礎模型、嵌入服務、脈絡提供者與第三方 API
- <strong>基礎安全性</strong>: 加強與企業安全模式的整合，包括零信任架構與 Microsoft 安全生態系統
- <strong>資源組織</strong>: 依類型分類的完整資源連結 (官方文件、標準、研究、Microsoft 解決方案、實作指南)

### 文件品質改善
- <strong>結構化學習目標</strong>: 強化學習目標，列出明確且可執行的成果 
- <strong>交互參照</strong>: 新增相關安全性與核心概念主題之間的連結
- <strong>最新資訊</strong>: 更新所有日期參照與規格連結，以符合目前標準
- <strong>實作指引</strong>: 在兩個章節中新增明確且可執行的實作指引

## 2025 年 7 月 16 日

### README 與導覽改善
- 全面重新設計 README.md 中的課程導覽
- 將 `<details>` 標籤替換為更易於使用的表格格式
- 在新的「alternative_layouts」資料夾中建立替代版面配置選項
- 新增卡片式、分頁式與手風琴式導覽範例
- 更新存放庫結構章節，納入所有最新檔案
- 強化「如何使用本課程」章節，提供明確建議
- 更新 MCP 規格連結，指向正確的 URL
- 新增脈絡工程章節 (5.14) 至課程結構中

### 學習指南更新
- 全面修訂學習指南，使其符合目前的存放庫結構
- 新增 MCP Clients 與 Tools，以及熱門 MCP Servers 章節
- 更新視覺化課程地圖，準確呈現所有主題
- 強化進階主題說明，涵蓋所有專門領域
- 更新案例研究章節，使其符合實際範例
- 新增這份完整的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 新增 MCP 影像生成伺服器的詳細資訊
- 新增在 VSCode 中使用 Claude 的完整章節
- 新增 Cline 終端機用戶端的設定與使用說明
- 更新 MCP 用戶端章節，納入所有熱門用戶端選項
- 強化貢獻範例，提供更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 以一致的命名方式整理所有專門主題資料夾
- 新增脈絡工程教材與範例
- 新增 Foundry 代理整合文件
- 強化 Entra ID 安全性整合文件

## 2025 年 6 月 11 日

### 初次建立
- 發布 MCP 初學者課程的第一個版本
- 建立所有 10 個主要章節的基本架構
- 加入視覺化課程地圖，方便導覽
- 加入以多種程式語言撰寫的初始範例專案

### 開始使用 (03-GettingStarted/)
- 建立第一批伺服器實作範例
- 加入用戶端開發指南
- 加入 LLM 用戶端整合說明
- 加入 VS Code 整合文件
- 實作伺服器傳送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 加入用戶端－伺服器架構的詳細說明
- 建立關於重要通訊協定元件的文件
- 記錄 MCP 中的訊息傳遞模式

## 2025 年 5 月 23 日

### 儲存庫結構
- 以基本資料夾結構初始化儲存庫
- 為每個主要章節建立 README 檔案
- 建置翻譯基礎架構
- 加入圖片素材與圖表

### 文件
- 建立初版 README.md，概述課程內容
- 新增 CODE_OF_CONDUCT.md 與 SECURITY.md
- 建立 SUPPORT.md，提供取得協助的指引
- 建立初步的學習指南架構

## 2025 年 4 月 15 日

### 規劃與架構
- 初步規劃 MCP 初學者課程
- 定義學習目標與目標對象
- 規劃課程的 10 個章節架構
- 為範例與案例研究建立概念架構
- 為重要概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->