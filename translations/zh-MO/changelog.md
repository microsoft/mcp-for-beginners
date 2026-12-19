# 變更記錄：MCP 初學者課程

本文件記錄模型上下文協定 (MCP) 初學者課程的所有重大變更。變更按時間倒序記錄 (最新變更在前).

## 2026年12月10日

### 更新工具、模型範例及依賴項

- 新增可選的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可丟棄的儲存庫，以及 Python stdio 用戶端和伺服器。練習
  說明程序權限、本機快取及模型資料暴露。
- 更新目前的 Inspector 指引和可執行命令，改用已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受以下影響：
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  歷史驗證記錄保留了當時測試的版本。
- 替換 Foundry Toolbox 設定中的已棄用模型範例
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  改為使用 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  工作量，而非 temperature，並說明輸出 token 上限。
- 更新受影響範例中的 OpenAI、httpx2 及 Azure Identity 依賴項。
  模組 10 現在會檢查鎖定檔的一致性，並在 CI 中驗證凍結的 `uv` 以及
  經雜湊值檢查的 `pip` 安裝。
- 將模組 11 的 `httpx2` 固定至 `2.17.1`，與其文件所述的
  Python 3.13 執行環境相容，並新增 `aiohttp`這是非同步 Azure Identity 所需的依賴項。
- 修正了 [C# 用戶端課程中的](./03-GettingStarted/02-client/README.md)
  連結，使其指向官方提示和資源範例。

## 2026年12月5日

### 處理公開發佈準備工作中的問題

- 更新不可變的 `cross-spawn` 覆寫設定，改用上游 7.1.1 版本
  提交，並更新受影響的 npm 鎖定檔，以處理
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  這取代了針對新發布安全公告而採用的較早 7.1.0 緩解措施；
  有日期的遷移記錄維持不變。
- 轉發供應商請求前，先移除未經核准的 baggage 屬性，
  並在兩個本機 token
  端點拒絕多種用戶端驗證方式。Python 和 TypeScript 回歸測試涵蓋了這些修正。
- 更新 Microsoft 安全報告範本，並忽略本機
  環境變體、巢狀建置輸出和 pytest 快取，同時保留
  環境範本。
- 從原始碼控制中移除三個生成的 MCP Apps 檔案。範例的
  指示現在要求在啟動前建置其 UI 套件；乾淨建置和
  以 SDK 為基礎的資源測試會重新生成所需輸出。
- 更正目前的一致性摘要，將 README 中的範例 CI
  證據更新至最新的 37/次主分支執行結果，並替換兩個失效的 Watch
  和 Star 徽章目標網址。較早日期的稽核結果維持不變。

### 完成用戶端/伺服器一致性閘門

- 新增僅限 loopback 的 Python SDK 驅動程式，涵蓋全部 32 個必要的上游用戶端
  情境，不設失敗基準，並保留每個情境的線路記錄。
- 新增一個負向測試用戶端，必須在精確的缺少中繼資料檢查中失敗。
  執行器測試會拒絕缺少證據、意外通過及不相關的失敗。
- 修正了標準 Python 閘道緩衝訂閱回覆的問題，並新增
  副本身分中繼資料。現在有四項檢查通過，將其基準從
  34 項減至 30 項；其餘差距已明確列出，並未宣稱完全符合要求。
- 其後修復 loopback-Origin，將基準減至 29 項檢查，
  每項均標示為 `not implemented in lesson scope`。獨立的參考
  測試裝置通過 37/個必要伺服器情境，且不設基準；其
  結果不代表籃子課程範例已獲認證。
- 更新了 [閘門文件](./.github/conformance/README.md)、測試
  課程、一致性矩陣及實作報告。這取代了
  較早僅針對伺服器的閘門聲明；歷史結果仍保留在 Git 記錄中。

### 保留有日期的遠端互通性證據

- 新增 [Microsoft Learn 線路觀察記錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  記錄了一次遭拒的 7 月探索探測，以及另一次明確的舊版連線，
  其協商日期為 2025-06-18，並列出工具。沒有工具呼叫或憑證。
- 新增可選的觀察器及五項離線測試，以拒絕靜默降級，
  區分授權失敗，並防止將舊版目錄
  描述為 7 月證據。每當擷取記錄變更時，範例 CI 也會重新執行這些測試。
- 更新能力矩陣及實作報告，同時保留
  Foundry 託管端點注意事項及 12 月 3 日的觀察記錄。

## 2026年12月4日

### 補齊決策簡報中的正式環境缺口

- 新增實作實驗，每項均附有本機測試裝置和負向測試：
  - [持久工作](./05-AdvancedTopics/mcp-tasks/README.md)：可選，
    持久化控制代碼、 `tasks/update` 輸入、取消意圖，以及
    遭拒的不同呼叫者。
  - [閘道政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由及 `Mcp-Param-*` 根據本文檢查標頭、範圍升級，
    以及 W3C 追蹤上下文。
  - [企業驗證選修課](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端憑證及 EMA ID-JAG 交換，並涵蓋
    三種不同的受眾。
  - [探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證；Beta 擴充功能會按階段標示，另有一項
    技能選修課，會比較受信任的技能與已變更的技能。
  - [遷移一個 11 月版本的同類實作](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    舊版和新版追蹤記錄、靜默降級時的失敗，以及
    各語言的遷移卡。Python、TypeScript、C#、Rust 和 Java 解決方案使用各自的 SDK，驅動相同的凍結同類實作，
    並各自證明權限
    錯誤絕不會選用較舊版本。
  - [兩個真實副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    及 [工具設計](./08-BestPractices/tool-design/README.md).
- 擴充現有課程：
  - 3.18 新增 URL 模式的同意流程。
  - 3.19 新增應用程式層級的去重處理和線路記錄器。
  - 5.4 現在優先講解明確的引數、資源 URI 和授權。
  - 5.6 重新命名為「直接呼叫模型」。
  - 3.2 和 3.13 中有關生命週期的句子，不再聲稱首個
    請求必定如此。
- 將無狀態核心課程移植至 Java 和 Rust，並將多次往返
  課程移植至 Java。五種語言現在都會在範例 CI 中重播同一份共用線路記錄。
  範例 CI。
- 發現 TypeScript SDK 2.4.0 的 `serveStdio` 在第一個現代請求後便停止檢查協定
  版本。TypeScript 無狀態核心範例新增了標示清楚的逐請求檢查，會傳回
  ，而 `-32022`，而
  [TypeScript 遷移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  則解釋原因。
- 更新了 C# 範例和測試，將版本從 `ModelContextProtocol` 2.4.0 更新至 2.4.1。
- 新增上游一致性工作流程，並固定使用
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。它會對照已記錄的已知失敗基準執行課程 3.17
  伺服器，要求測試裝置伺服器通過所有必要情境，並要求刻意損壞的
  伺服器在版本檢查中失敗。
  伺服器在版本檢查中失敗。
- 更新了 `AGENTS.md`：00–12 的範圍、有日期的 SDK 矩陣，以及
  Inspector、套件還原與一致性結果之間的區別。
- 新增 TypeScript 版本的
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [閘道政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  及
  [企業驗證選修課的核心合約。](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  每項都會在範例 CI 中執行。
- 為以下內容新增擷取的追蹤記錄： [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  及 [可靠性輔助課程](./08-BestPractices/reliability-sidecars/README.md):
  「稍後再問」、「目錄變更時通知我」及「告訴我此
  請求的進度」，並各附一條失敗追蹤記錄，以供並列比較。
- 新增 [能力矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  為每種語言的每個儲存格列出證據，或說明未驗證的原因。

### 新增訂閱和快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) ，內容涵蓋
  Python：使用 `subscriptions/listen` 資源篩選器的串流、
  已確認的篩選器和訂閱 ID、在伺服器正常關閉時清除快取， `ResourceUpdated`,
  以及重新開始監聽並重新擷取資料，因為遺漏的
  事件不會重播。八項 SDK 測試在 CI 中執行，包括非正常傳輸
  EOF、新連線、過時快取調和及復原後更新。
- 新增 [快取實驗](./04-PracticalImplementation/caching/README.md) 至
  模組 4： `ttlMs` 和 `cacheScope` 提示， `use`/`refresh`/`bypass` 快取
  模式、清除過時游標，以及分區共用儲存區。私有快取
  分區會納入已驗證憑證和有效授權
  上下文，而不只是使用者 ID。回歸測試涵蓋範圍縮減、token 輪替、
  同一主體的政策變更及租戶變更。
- 更正 Inspector 訊息記錄 (範例中的「先探索」，而非
  強制交握)、用戶端課程的 `ping` 及探索說明、
  安全課程的 `_meta` 要求和 OAuth 強化項目，以及
  2026-07-28 指引中有關訂閱復原的用語和擴充功能階段。
  最佳實務現在列出 Tasks 擴充功能的 `task` 結果類型。

### 透過新閘道轉發分塊請求

- 修正課程 3.17 的 TypeScript 閘道對有效分塊
  請求傳回 HTTP 500 的問題，方法是在轉發其緩衝本文前移除傳入的 transfer-encoding 標頭。跨副本測試現在會直接透過各語言的閘道傳送分塊請求，
  不經過測試記錄器。
  不經過測試記錄器。

### 修補新範例中會啟動程序的依賴項

- 固定兩個新 TypeScript 範例的傳遞依賴項 `cross-spawn` 至
  已驗證的上游 7.1.0 版本提交，與現有範例一致。
  這修正了 [Windows 批次檔命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  及 [Windows 引數注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  問題，且不變更 MCP SDK 的固定版本。

### 新增多次往返的引導範例

- 新增 [課程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) ，涵蓋
  Python、TypeScript 和 C#：透過明確的使用者決定選擇非敏感的樣式，並包含受保護狀態、全新的重試 ID，以及精確的狀態回傳。
  決定、受保護狀態、全新的重試 ID，以及精確的狀態回傳。
- 新增能力、接受、/拒絕、/取消、格式錯誤的輸入、竄改、到期、
  呼叫者/引數繫結，以及針對實際 SDK 伺服器和
  用戶端的重播檢查。預覽僅供讀取；狀態保護不會強制執行單次使用。
- 從
  [Sampling 替代方案說明](./03-GettingStarted/14-sampling/README.md).
  連結至新的引導課程和明確上下文課程。直接供應商範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) ，涵蓋 Python、
  TypeScript 和 C#：實際探索、獨立的請求中繼資料、明確繫結至呼叫者的
  籃子控制代碼、允許清單中的文件，以及兩個位於輪詢閘道後方的 SDK 監聽器。
  籃子控制代碼、允許清單中的文件，以及兩個位於輪詢閘道後方的 SDK 監聽器。
- 新增線路和 SDK 用戶端測試，涵蓋跨副本延續、擁有權、
  標頭一致性、版本錯誤及私有快取提示。範例使用
  loopback 教學用途身分和程序內共用儲存區，而非正式環境
  驗證或分散式持久化。

### 修補有漏洞的 dotenv 依賴項

- 更新 Python 模型用戶端和限定範圍驗證方案，從
  `python-dotenv==1.2.1` 改為 `1.2.2`，這是針對
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的首個已修補版本。安全公告涉及重寫時 `.env` 跟隨符號連結；這些
  範例會載入環境檔案，而不會呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示涉及移除層中已刪除的課程 3.14 清單。
  移除後，GitHub 現在將警示 1602/及 1603 標示為已修正，
  因為移除內容已合併至預設分支；這些警示並非由人手關閉。

### 移除無效的獨立 MCP 範例

- 移除孤立的 Rust 用戶端清單：以可執行的範例取代其舊版生命週期及不存在的
  同級路徑：
  [現代 Rust 用戶端](./03-GettingStarted/02-client/solution/rust/README.md).
- 移除課程 3.14 的獨立 Sampling 程式碼、產品作業及
  重複的直接供應商比較。即使在 MRTR
  中，Sampling 仍已棄用； [此內容的替代方案](./03-GettingStarted/14-sampling/README.md)
  會連結至直接供應商用戶端、直接生成及目前的引導課程。
- 已更新導覽及 sample-suite 成員資格。延續完整性、
  到期時間、要求/呼叫者綁定及重播檢查仍只在
  僅用於 elicitation 的測試 fixture 中；不需要已棄用的 Sampling payload。
- 保留了 [變更內容課程](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05 的明確情境及直接生成課程，以及下方的歷史
  項目。SDK 版本沒有變更，也沒有新增課程 sample。
- 沒有編輯翻譯檔案。確切的移除項目、替換連結、
  驗證限制及重新生成來源，均記錄於
  [遷移記錄](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 sample 遷移審核

對照 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
審核每個 sample 後，發現存放庫已使用目標 SDK，因此遷移規模不大。
完整清單及結果載於
[工作用/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **資料庫實驗課程伺服器 (`11-MCPServerHandsOnLabs/solution`)** 不再呼叫
  SDK 已棄用的協定記錄 helper。報告工具會以 Python 的
  模組將經過清理的資料列數記錄至 stderr，因為 `logging` Logging
  功能在 2026-07-28 中已棄用。線路測試及英文實驗課程
  文字已相應更新，而測試套件現在可在將棄用
  警告視為錯誤的情況下通過。
- **TypeScript stdio 伺服器 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  套件說明現在列出 specification 2026-07-28，而非 2025-11-25。
  程式碼已使用現代化的 `serveStdio` 入口點。
- SDK 版本沒有變更；現有固定版本已符合目前目標。

## 2026 年 12 月 3 日

此日期的項目按最新優先列出。

### Microsoft Foundry Toolbox 覆蓋範圍 (第 1 至 3 階段)

於 2026 年 12 月 3 日以三個疊加的 PR 合併：
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (第 1 階段),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (第 2 階段) 及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (第 3 階段),
每個階段均以之前的階段為基礎。

- **說明 Foundry Toolkit、Toolbox 與 MCP bridge 之間的分別** 內容位於課程 3.7 及
  課程 5.13。新增互相連結的 Foundry Toolkit、Foundry
  Toolbox 及 MCP bridge 詞彙表項目，使
  [詞彙表](./00-Introduction/glossary.md) 增至 45 個詞條 (#1335).
- **新增選修課程 3.16，
  [甚麼是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  標示為 *選修 — 需要雲端*. 課程會使用 MCP Inspector 及 Python 用戶端列出 toolbox 的工具，
  並解釋 `require_approval=always`
  不會在端點阻止呼叫，亦包含清理步驟。離線
  測試位於 `03-GettingStarted/tests/python/test_toolbox.py`；實際執行
  未有使用真實 toolbox (#1336).
- **新增選修課程 5.18，
  [使用 Foundry Toolbox 的代管代理程式](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  標示為 *選修 — 需要雲端*, 只提供 Python 及 .NET 範例。
  呼叫者會在使用任何需要核准的工具前詢問使用者；若無人
  可以回應，則會拒絕。課程亦涵蓋版本固定、工具搜尋及
  以使用者名義登入，並標示 Preview 功能，亦包含
  清理步驟。CI 會執行離線核准測試： (Python 使用 pytest，
  .NET 使用 smoke runner)；未有使用真實 toolbox 實際執行
  (#1337).
- **在根目錄 README、 *學習指南及 Module 03 和 Module 05 課程清單中，將兩課均列為*** 選修 — 需要雲端
  。每項清單
  均說明課程需要 Azure (付費資源)。sample 驗證登錄檔
  (`.github/samples.json`) 現已包含課程 3.16 的 Python sample，以及
  課程 5.18 的 .NET 專案；Dependabot 亦會檢查
  `05-AdvancedTopics`.
- **主分支驗證:** 在 `main` 提交 `8c13e61`中，
  [Sample validation run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  全部 31 項工作均已通過 (包括一項選擇工作及 30 項 sample 專案工作)。這些工作
  包括 Module 03 Python 測試（涵蓋課程 3.16），以及 5.18 的
  Python 和 .NET 工作。
  [CodeQL run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  六種語言的分析均已通過。較早兩個
  合併提交的 sample 驗證執行已取消，因為工作流程會在有較新的推送時
  取消進行中的執行。sample 測試均為離線執行；沒有使用即時
  toolbox、Azure 資源或已部署模型。
- 尚未測試本課程中 Toolbox 與 MCP 的 `2026-07-28` 相容性。追蹤問題
  為
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)，該問題已
  關閉，並註明正與 Toolbox 團隊跟進驗證。
  此處沒有記錄任何相容性測試結果。
- 英文來源變更需要自動重新翻譯，包括新增的
  課程及 sample README。未有編輯已生成的翻譯及已翻譯圖片。
  已生成的翻譯及已翻譯圖片沒有經過編輯。

### 初學者學習路徑及目前狀態

已在 PR 中合併 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
至 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)，每個範疇各有一個
PR。這主要是文件更新，但其中四個 PR 亦
變更了程式碼、notebook 或測試 (（如下所列）。).

- **重新聚焦根目錄 README** ，內容包括快速入門、學習目標、五階段
  學習路徑、程度及時間估算，以及必要背景知識。
  維護者狀態相關內容已從學習者文字移至本
  變更記錄及 [修正報告](./REMEDIATION_REPORT.md).
- <strong>新增詞彙表</strong> ，列出 42 個核心詞條，位於
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 並更新了
  學習指南 [，加入學習路徑，包括](./study_guide.md) 快速進修路線
  00、01、03.01、03.02、03.13，然後 02 (並附有時間估算。) 所有 13 個模組均已修訂
- **以照顧初學者，並更清楚列出目標、 (00-12)** 先決條件及後續步驟。每個模組的 PR 均列出已變更的英文
  來源。
  隨課程一併變更程式碼及測試
- **所有五種語言的 LLM 用戶端解決方案中，模型建議的工具呼叫現在都需要核准；MCP Apps 課程亦為其控制項加上標籤:**
  - 簡易驗證 TypeScript 解決方案會在專用模組中處理 token 檔案，
    並包含 token 測試
    (#1332).
  - 新增 Python 計算機測試
    以及 (#1332).
  - 資料庫實驗課程文件測試
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 修訂兩個 Module 05 notebook
    並更新 sample 驗證
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 登錄檔 (#1323) 及其測試
    主分支驗證 (`.github/samples.json`) 在 (#1332).
- **提交:** 中， `main` Sample validation run `5fea3b7`全部 29 項工作均已通過
  [包括一項選擇工作及 28 項 sample 專案工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  ，而 (CodeQL run)六種語言的分析均已通過。這些數字只涵蓋上述工作流程。
  [這些結果不能證明每段課程程式碼片段都能執行，也不涵蓋即時](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  供應商、圖形工具或輔助技術、Windows token 檔案
  私隱，亦不代表任何安全警示已關閉。
  英文來源變更需要自動重新翻譯。自 12 月 2 日以來沒有合併翻譯變更，故已翻譯的副本可能未反映這些
  更新。已生成的翻譯及已翻譯圖片沒有經過編輯。
- MCP 2026-07-28 遷移、CI 覆蓋範圍及相依項目更新
  於 2026 年 12 月 3 日在 PR 中合併
  至

### 將 modules 00-12 的第一方課程及 sample 遷移

至 MCP
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) ：無狀態要求、
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **、要求中繼資料、** ，以及修訂後的授權與安全指引。模組
  `2026-07-28`PR： `server/discover`、及
  `resultType`取代過時或不受支援的範例
  虛構 API、舊式 [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)旁路通道，以及不受支援的統計與合規聲稱
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- <strong>改用</strong> (可執行的現行範例。
  合併了按模組分類的相依項目更新) 適用於 modules 02、03、04 及
  ，以及
- **。Module 04 的** 完整遷移在
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)1301 中，取代了精簡的
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))1282 更新。
  新增 sample 驗證及更新覆蓋範圍 #於 #PR
- **：sample 登錄檔、按路徑篩選的原生驗證、manifest 探索及** Dependabot 覆蓋範圍。亦新增了
  [修正報告 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)。缺少指令、非零結束狀態及未發現測試均會導致失敗，而非
  略過。
  合併歷史文件更新 [於](./REMEDIATION_REPORT.md).
  PR
  合併常規相依項目更新
- **CIMD** DCR 驗證範例中的 2.1.0
  [、Spring Boot starter parent 4.2.0 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **以及 pydantic、httpx 和 python-dotenv:** `@modelcontextprotocol/node` 1314 至
  已合併的修補程式並不能證明 GitHub 安全警示已關閉。/維護者應使用獲授權的 Security 分頁存取權，確認警示狀態、秘密掃描及有效的 (#1304)CodeQL 設定。詳情不會公開於此 (#1313),
  檔案。 (#歷史基準及修正導覽 #1317).
- 將
  審核報告
  標記為 12 月 2 日的歷史
  基準，沒有改寫原有數字或 sample 結果。

### 連結至

- 修正報告 [以記錄後續](./AUDIT_REPORT.md) 變更、目前驗證覆蓋範圍及未解決的阻礙。此
  配套文件已在
- PR 中合併 [。在根目錄 README 及學習指南中釐清 host、client、server 和 model 的職責。僅憑 SDK 版本不能證明符合規範。](./REMEDIATION_REPORT.md) 記錄 12 月 3 日初期分頁式 Dependabot 警示快照
  所傳回的記錄中有一項已修復
  ，並標示為歷史資料，而非目前
  [警示狀態。未合併的修補程式不代表警示已即時關閉；無法存取的秘密掃描 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 及安全設定仍未經核實。
  2026 年 12 月 2 日
- 驗證審核及協定釐清 (185
  新增一份有日期標記的) 審核報告
  ，載有官方來源的
  基準、sample 清單、觀察到的指令結果、覆蓋範圍缺口及

## 按優先次序排列的後續工作。這是部分審核，並非安全認證，

### 亦不代表所有 sample 都能正常運作。

- 修正了 [MRTR 範例、必要的結果及快取欄位、](./AUDIT_REPORT.md) 傳輸移除項目、探索要求及授權回應中的 issuer
  檢查。亦釐清了回應狀態的完整性保護及呼叫者綁定。
  區分刻意保留的舊版 SDK 範例與目前 SDK
  的可用性，並修正學習指南中的 Tasks 及 SSE 標籤。
- 已區分刻意保留的舊版 SDK 範例與目前 SDK 的可用性，並修正學習指南中的 Tasks 及 SSE 標籤。 `2026-07-28` 歷史基準及修正導覽
  新增有日期標記的
  審核報告
- ，包含官方來源基準、sample 清單、觀察到的指令結果、覆蓋範圍缺口及優先後續工作。這是部分審核，並非安全認證
  ，亦不代表所有 sample 都能正常運作。
- 已準備好獨立的模組範圍依賴項及計算器修正；其
  驗證及合併狀態已記錄在審核報告中，而較後的遷移亦記錄於
  補救報告 [中](./REMEDIATION_REPORT.md).
- 亦於 12 月 2 日合併：Python 用戶端現在會依照工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  修正了 Advanced Security 資源連結失效的問題
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))；Python
  範例已調整至符合支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))；而且
  常規依賴項更新亦已合併 (#1257 至 #1269 及 #1273 至
  #1276).
- 英文原始碼變更需要自動重新翻譯。沒有編輯產生的翻譯
  及已翻譯圖片。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格對齊

將英文課程內容由候選版本及 `2025-11-25`
基準指引更新至最終 MCP `2026-07-28` 規格。

- <strong>更新內容</strong>: 目前版本參照、規格連結、無狀態
  請求指引 `server/discover`、Streamable HTTP 標頭，以及 Tasks
  擴充功能生命週期，涵蓋 38 個英文文件檔案。
- <strong>修正內容</strong>: Elicitation 現在使用 `elicitation/create`，Sampling 使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 則使用
  `"input_required"`.
- <strong>替換內容</strong>: 不準確的 Root Context 對話狀態課程，改為符合
  協定規格的 Roots 課程，涵蓋資訊性檔案系統提示、
  目前的多輪往返流程、安全邊界及遷移選項。
- <strong>說明</strong>: Roots、Sampling、Logging 及 Dynamic Client Registration 均已
  棄用，於 `2026-07-28`中列出建議的替代方案及最早
  移除日期。
- <strong>標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，並保留為舊版
  相容性範例，而非視作目前的實作。
- <strong>安全指引</strong>: 更新獨立的安全指南，改用
  逐個請求授權及明確的應用程式狀態控制代碼，取代
  已移除的協定工作階段 ID。Client ID Metadata Documents 現為
  首選註冊途徑，而 DCR 僅作相容性用途記錄。
- <strong>支援材料</strong>: 更新學習指南、貢獻者檢查清單、
  Publora 個案研究及 APIM 個案研究。APIM 操作指南現在建議使用
  其目前的 Streamable HTTP `/mcp` 端點，取代已棄用的 `/sse`.
- <strong>標準連結</strong>: 已替換英文原始 Markdown 中過時及草擬中的
  規格網址，改用帶版本的 `2026-07-28` 連結，同時保留明確的
  舊版本連結，以供仍固定使用舊工具的範例參考。
- <strong>穩定檔案名稱</strong>: 重新命名最終規格指南及兩份安全
  指南，移除候選版本及年份後綴，然後更新所有英文
  超連結以指向穩定路徑。
- <strong>新增授權範例</strong>: 新增經測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  比較首選的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 後備方案。範例包括 RFC 9728 探索、JWKS
  驗證、逐工具範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 僅編輯英文原始檔案；產生的
  翻譯及已翻譯圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 全新 Module 08 配套教材：可靠性側車及安全重試

新增一課與供應商無關的配套教材，適用於會產生現實世界
影響的 MCP 工具，並符合最終 `2026-07-28` 規格。

- <strong>新增</strong>: 此 [可靠性側車配套課程][reliability-sidecar]
  以一個支援票務故事、兩幅 Mermaid 圖表及重試決策
  流程，說明穩定的操作金鑰、原子式重複請求准入、
  協調、證據及 Tasks 擴充功能的界線。
- <strong>新增</strong>: 標準程式庫 Python 和 SQLite 故障注入練習
  使用分開的操作和票務儲存區，示範外部效果提交後
  回應遺失的情況。六項確定性測試涵蓋天真的
  重複處理、防護式重新啟動復原、負載衝突、快取結果、
  有效宣告及並行重複請求准入。
- <strong>更新</strong>: Module 08 現在連結至配套課程，指出
  最終 `2026-07-28` 無狀態請求模型，區分 OpenTelemetry
  可觀測性與已棄用的 MCP logging 功能，並將其
  通用重試範例限定為唯讀操作。
- <strong>選用內容</strong>: 本課程將可攜式概念對應至一個已標記版本的社群
  實作，但不會要求練習使用託管服務或進行網絡呼叫。
  作為練習的一部分。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新課程：2026-07-28 MCP 規格候選版本

新增有關即將推出的 `2026-07-28` MCP 規格候選版本 (的內容，該候選版本於 2026 年 5 月 21 日公布；最終版本預定於 2026 年 7 月 28 日推出)，內容摘要自 [官方公告網誌文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。課程的基準仍為 **MCP 規格 2025-11-25** ，直至新版本推出為止，因此本課程屬前瞻性指引，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 完整課程，涵蓋無狀態協定核心 (移除 `initialize` 交握及 `Mcp-Session-Id`)、新增的 `Mcp-Method`/`Mcp-Name` 路由標頭、 `ttlMs`/`cacheScope` 快取中繼資料、其中的 W3C Trace Context `_meta`、正式的 Extensions 架構 (MCP Apps 及新的 Tasks 擴充功能)、六項強化授權的 SEP、Roots 的棄用/Sampling/Logging，以及工具結構描述全面改用 JSON Schema 2020-12。
- <strong>更新</strong> 加入前瞻性提示，連結至新課程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本備註、Sampling/Roots/Logging/Tasks 章節，以及「下一步」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用及 Tasks 擴充功能提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示
  - [README.md](./README.md)：規格部分中的「展望未來」備註，以及新增的 `1.1` 課程模組表項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽中的前瞻性項目及附有日期的補充說明
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：有關 `mcp-session-id` 無狀態請求模型前的傳輸圖的提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：Root Context、/Sampling 棄用及 Tasks 擴充功能的模組概覽提示
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示

## 2026 年 6 月 24 日

### 新課程：在 Copilot app 中使用 MCP

- [工具部分](./12-tooling/README.md) 新增工具部分。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格對齊及範例驗證

已根據目前的 **MCP 規格 2025-11-25** 及最新官方 SDK 驗證課程，修正其餘過時的規格參照，並確認核心範例仍可建置及執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

更新仍聲稱較舊規格修訂版為 *目前/最新* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 更新「目前標準」橫幅、引言、核心安全原則標題、強制要求標題、Microsoft Entra ID 部分、「參考資料及資源」連結，以及結尾的安全提示 (8 個參照) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 將「其他資源」規格連結及「目前標準」橫幅更新至 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 已替換過時的 `2025-03-26` security-and-trust 連結，改為目前的 2025-11-25 安全最佳實踐頁面
- **03-GettingStarted/14-sampling/README.md**: 將官方 Sampling 文件連結更新至 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: 將現在時態的「目前 MCP 規格」參照及「其他資源」規格連結更新至 2025-11-25 (為確保準確，保留歷史 SSE 棄用說明)

#### 根據目前的 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，沒有型別錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 已在隔離環境中驗證 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 通過，並且 `FastMCP.list_tools()` 正確傳回 `add` 及 `subtract` 工具
- 確認所有範例的 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 均可順利解析至目前的 `1.29.0` ，沒有破壞性 API 變更

#### 依賴項固定版本對齊 (縮小版本差距)

更新過時的 SDK 固定版本，讓每個範例都使用目前的 MCP 版本，並符合整個儲存庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 將 `@modelcontextprotocol/sdk` 由 `^1.8.0` → `>=1.26.0` 提升版本，並更新過時的 `"updated for MCP 2025-06-18"` 套件說明為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 及 **lab4/code/github_mcp_server/pyproject.toml**: 將精確固定版本 `mcp==1.23.0` → `mcp>=1.26.0`提升；重新產生兩個 `uv.lock` 檔案 (`uv lock`) ，讓鎖定檔解析至目前的 `mcp 1.27.2` 版本，並與清單保持同步

#### 課程內容差距分析 — 最新規格功能涵蓋情況

已確認課程內容已涵蓋 MCP 2025-11-25 引入的所有基本元素，並/已擴充相關內容，因此沒有遺漏：
- **Sampling**: 課程 03-GettingStarted/14-sampling 及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- **Roots**: 已在 00-Introduction、01-CoreConcepts 及 05-AdvancedTopics/mcp-root-contexts
- **Tasks (實驗性長時間執行操作)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features
- <strong>工具註解</strong> (`readOnlyHint` / `destructiveHint`)：已在 01-CoreConcepts 及 05-AdvancedTopics 記載/mcp-protocol-features

### 安全強化及依賴項漏洞補救

已對每份依賴項清單及範例原始碼進行全面安全檢查，並修補所有已報告的 npm 安全公告及一項程式碼層面的問題。補救後， `npm audit` 報告顯示 **0 個漏洞** 出現在每個已審核的目錄中。

#### npm 依賴項漏洞 (傳遞性) — 已修正

已審核全部 15 個已提交的 `package-lock.json` 檔案。漏洞僅限於 MCP Inspector 開發工具、OpenAI 用戶端及 MCP SDK 引入的傳遞性依賴項；現已全部解決，且不會破壞範例：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 及 **lab3/code/weather_mcp/inspector**: 升級至 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，清除了隨附的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 及 `ws` 安全公告。新增 npm `overrides` 項目，強制使用已修補的 `shell-quote@1.8.4` ，以消除由 `concurrently`所帶來的剩餘嚴重安全公告；並重新產生兩個鎖定檔 (目前有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 將間接依賴項更新至 `qs` (中等嚴重性) 的已修補版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 將間接依賴項更新至 `hono` (中等嚴重性) 的已修補版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 將間接依賴項更新至 `form-data` (高嚴重性) 的已修補版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 產生了缺失的 `package-lock.json` ，令專案可重現且可供審核 (0 個漏洞)

#### 程式碼層級安全修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` 來自 `open_in_vscode` 工具。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會讓資料夾路徑中的 Shell 中繼字元被 `cmd.exe` (解讀，形成命令注入漏洞)。現在會直接啟動已解析的 `Code.exe` ，並將資料夾作為引數傳入——不使用 Shell——功能相同且安全

#### Python 依賴項審核

- 已使用 `pip-audit`. `05-AdvancedTopics` 審核所有 Python requirements 集合，並 `03-GettingStarted/samples/python` 報告 <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本範圍會解析至目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 標示出間接依賴項 **`werkzeug` 3.1.1** 有三項 `safe_join` Windows 裝置名稱 DoS 安全公告—— `CVE-2025-66221`, `CVE-2026-21860`，而 `CVE-2026-27199` (全部已在 3.1.6 中修正)。新增明確的安全性固定版本 `werkzeug>=3.1.6` ，以確保解析至已修補版本；並使用 `chainlit` / `mcp` / `semantic-kernel` 技術堆疊確認此限制可順利解析

### 產品名稱重新品牌化

已更新所有課程內容，以反映 Microsoft 的產品重新品牌化：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社群連結
- **AGENTS.md**: 已更新 Discord 伺服器參照
- **README.md**: 已更新技術生態系統參照
- **study_guide.md**: 已更新個案研究參照
- **05-AdvancedTopics/README.md**: 已更新模組 5.13 的標題及說明
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題及說明
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已完整更新模組標題及內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新個案研究參照
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章及功能
- **08-BestPractices/README.md**: 已更新 Discord 社群連結
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 頻道參照
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署參照
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服務表格
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新資源參照

#### AI Toolkit / AITK → VS Code 的 Microsoft Foundry Toolkit 擴充功能
- **README.md**: 已更新主要課程參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模組標題、概覽及所有模組標題
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新標題、學習目標、設定指示及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新標題、學習目標、MCP 主機表格及交叉參照
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新標題、徽章、先決條件及資源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 參照及意見回饋連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件及擴充功能參照

---

## 2026 年 4 月 11 日

### 新增課程、文件修正及依賴項更新

#### 新增課程內容

**模組 05 - 進階主題**
- **課程 5.17：使用 MCP 進行對抗式多代理推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：全新全面指南，介紹多代理系統的對抗式辯論模式
  - Mermaid 架構圖：兩個代理 → 共用 MCP 伺服器 → 辯論紀錄 → 評審 → 裁決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 相互對立的系統提示 (支持 / 反對 / 評審) 並明確要求使用工具
  - 以 Python、TypeScript 和 C 編寫的辯論協調器# 負責管理回合及傳送論點
  - MCP `ClientSession` 協調器連接至實際工具呼叫的設定
  - 用途案例表 (偵測幻覺、威脅建模、API 設計審查、事實核實、技術選型)
  - 安全考量：沙盒執行、工具呼叫驗證、速率限制、審核記錄
  - 包含三個實用情境的結構化練習 (程式碼審查、架構決策、內容審核)

#### 文件修正

**模組 03 - 入門**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸執行個體化 (`new StdioServerTransport()`) 及 `server.connect(transport)` 呼叫，使其與同一節中的 Python 和 .NET 範例一致
- **14-sampling/README.md**: 修正拼寫錯誤——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主要 README.md**
- 新增 5.17 項目 (使用 MCP 進行對抗式多代理推理) 至課程表，並附上新課程的直接連結

**05-AdvancedTopics/README.md**
- 在課程表中新增課程 5.17

**study_guide.md**
- 在進階主題的心智圖及文字說明中新增對抗式多代理推理主題

#### 程式碼及安全性修正

**模組 05 - 對抗式代理 (`mcp-adversarial-agents`)**
- **安全性修正 — 命令注入**: 已將 `execSync` Shell 插值替換為 `execFile` + `promisify` TypeScript 中的 `run_python` 工具，消除了命令注入風險 (由 LLM 控制的程式碼現在會作為字面值 argv 元素傳入，不涉及 Shell)
- **MCP 工具迴圈連接**: 已更新 Python 辯論協調器，改用 `AsyncAnthropic` 用戶端 (取代阻塞式同步呼叫 `Anthropic`)，並傳入即時的 `ClientSession` 至每個代理回合、透過 `session.list_tools()` 在每個回合取得工具定義，並透過 `tool_use` 派發 `session.call_tool()` 區塊，直至模型輸出最終文字回應

#### 依賴項更新

- 已升級 `hono` 多個套件中的版本至 4.12.12 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件中的版本由 1.19.11 升至 1.19.13
- 已升級 `cryptography` Python 套件中的版本由 46.0.5 升至 46.0.7 (10-StreamliningAIWorkflows 的實驗 3 和 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 中的版本由 4.17.23 升至 4.18.1

#### 翻譯

- 已將 48 種以上語言的翻譯與最新來源變更同步 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全存放庫驗證及導覽改進

#### 新增課程內容

**模組 03 - 入門**
- **12-mcp-hosts/README.md**: 全新全面指南，介紹如何設定 MCP 主機
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題的疑難排解
  - 主機設定的安全最佳做法

- **13-mcp-inspector/README.md**: MCP Inspector 全新除錯指南
  - 安裝方法 (npx、npm 全域安裝、從原始碼安裝)
  - 透過 stdio 和 HTTP 連線至伺服器/SSE
  - 測試工具、資源及提示工作流程
  - VS Code 與 MCP Inspector 整合
  - 常見除錯情境及解決方案

**模組 04 - 實作**
- **pagination/README.md**: 全新分頁實作指南
  - Python、TypeScript、Java 中以游標為基礎的分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**模組 05 - 進階主題**
- **mcp-protocol-features/README.md**: 全新深入探討協定功能的指南
  - 進度通知實作
  - 要求取消模式
  - 具 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 使用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (更新了 24 個以上的檔案)

**主要模組 README**
 現在會連結至第一個課程及下一個模組

**02-Security 子檔案**
- 所有 5 份補充安全文件現在均已加入「接下來」導覽：

**09-CaseStudy 檔案**
- 所有個案研究檔案現在均已加入順序導覽：

**10-StreamliningAI 實驗**
已在模組 10 概覽及模組 11 中新增「接下來」章節

#### 程式碼及內容修正

**SDK 及依賴項更新**
修正 openai 版本欄位為空的問題，並設定為 `^4.95.0`
已將 SDK 由 `^1.8.0` 更新至 `>=1.26.0`
已將 mcp 版本固定為 `>=1.26.0`

<strong>程式碼修正</strong>
修正無效模型 `gpt-4o-mini` 並設為 `gpt-4.1-mini`

<strong>內容修正</strong>
修正失效連結 `READMEmd` → `README.md`、修正課程標題 `Module 1-3` → `Module 0-3`、修正區分大小寫的路徑
移除損毀的重複個案研究 5 內容

<strong>初學者指引改進</strong>
為初學者新增適當的介紹、學習目標及先決條件

#### 課程更新

**主要 README.md**
- 新增項目 3.12 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (協定功能) 至課程表

**模組 README**
在課程清單中新增課程 12 和 13
新增實用指南章節，並加入分頁連結
新增課程 5.15 (自訂傳輸) 及 5.16 (協定功能)

**study_guide.md**
- 更新心智圖，加入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、深入探討協定功能

## 2026 年 1 月 28 日

### MCP 規格 2025-11-25 合規性審查

#### 核心概念強化 (01-CoreConcepts/)
- **全新用戶端原語 — Roots**: 新增有關 Roots 用戶端原語的全面文件，讓伺服器了解檔案系統邊界及存取權限
- <strong>工具註釋</strong>: 新增有關工具行為註釋的文件 (`readOnlyHint`, `destructiveHint`) 以便更妥善地作出工具執行決策
- **Sampling 中的工具呼叫**: 已更新 Sampling 文件，加入 `tools` 及 `toolChoice` 參數，以便在 Sampling 要求期間由模型驅動工具呼叫
- **URL 模式引導**: 新增有關以 URL 為基礎的引導功能的文件，支援伺服器發起的外部網絡互動
- **任務 (實驗性)**: 新增章節，記錄實驗性任務功能，涵蓋可持續執行的包裝器及延後擷取結果
- <strong>圖示支援</strong>: 註明工具、資源、資源範本及提示現可將圖示作為額外中繼資料

#### 文件更新
- **README.md**: 新增 MCP Specification 2025-11-25 版本參照及按日期版本控制的說明
- **study_guide.md**: 更新課程地圖，在核心概念章節加入任務和工具註釋；更新文件時間戳記

#### 規格符合性驗證
- <strong>協定版本</strong>: 確認所有文件參照均指向現行 MCP Specification 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件準確性
- <strong>原語文件</strong>: 驗證伺服器原語 (資源、提示、工具) 及用戶端原語 (取樣、引導、記錄、根目錄)
- <strong>傳輸機制</strong>: 確認 STDIO 和 Streamable HTTP 傳輸文件準確無誤
- <strong>安全指引</strong>: 確認內容符合現行 MCP 安全最佳實務文件

#### 已記錄的 MCP 2025-11-25 主要功能
- **OpenID Connect 探索**: 透過 OIDC 探索驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級制度**: 正式訂明 SDK 功能支援及維護的要求
- <strong>治理架構</strong>: 正式訂明 MCP 治理中的工作小組及興趣小組

### 安全文件重大更新 (02-Security/)

#### MCP 安全峰會工作坊 (Sherpa) 整合
- <strong>新增實作培訓資源</strong>: 新增全面整合內容，涵蓋 [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) 遍及所有安全文件
- <strong>遠征路線涵蓋範圍</strong>: 記錄由大本營至峰頂的完整營地至營地進程
- **OWASP 一致性**: 所有安全指引現已對應 OWASP MCP Azure Security Guide 中的風險

#### OWASP MCP Top 10 整合
- <strong>新增章節</strong>: 在主要 Security README 中新增 OWASP MCP Top 10 安全風險表及 Azure 緩解措施
- <strong>以風險為本的文件</strong>: 更新 mcp-security-controls-2025.md，為各安全領域加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure Security Guide 參考架構及實作模式

#### 已更新的安全檔案
- **README.md**: 新增 Sherpa 工作坊概覽、遠征路線表、OWASP MCP Top 10 風險摘要及實作培訓章節
- **mcp-security-controls-2025.md**: 將標題更新至 2026 年 2 月，加入 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致的問題
- **mcp-security-best-practices-2025.md**: 新增 Sherpa 和 OWASP 資源章節，更新時間戳記
- **mcp-best-practices.md**: 新增包含 Sherpa 和 OWASP 連結的實作培訓章節
- **azure-content-safety-implementation.md**: 新增 OWASP MCP06 參照、Sherpa Camp 3 一致性內容及其他資源章節

#### 新增資源連結
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCP 個別風險頁面 (MCP01-MCP10)

### 全課程與 MCP Specification 2025-11-25 保持一致

#### 模組 03 - 入門
- **SDK 文件**: 將 Go SDK 加入官方 SDK 清單；更新所有 SDK 參照，使其符合 MCP Specification 2025-11-25
- <strong>傳輸說明</strong>: 更新 STDIO 和 HTTP Streaming 傳輸說明，並明確列出規格參照

#### 模組 04 - 實作應用
- **SDK 更新**: 新增 Go SDK；更新 SDK 清單並加入規格版本參照
- <strong>授權規格</strong>: 將 MCP Authorization 規格連結更新至現行 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 新增有關 MCP Specification 2025-11-25 新功能的說明 (任務、工具註釋、URL 模式引導、根目錄)
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 新增 Swift 和 Rust SDK；將規格連結更新至 2025-11-25 版本
- <strong>規格參照</strong>: 將 MCP Specification 連結更新為直接連至規格的 URL

#### 模組 07 - 早期採用經驗
- <strong>資源更新</strong>: 在其他資源中新增 MCP Specification 2025-11-25 連結及 OWASP MCP Top 10

#### 模組 08 - 最佳實務
- <strong>規格版本</strong>: 將 MCP Specification 參照更新至 2025-11-25 版本
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊

#### 模組 10 - 簡化 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章由 SDK 版本 (1.9.3) 改為規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP Specification 連結；新增 OWASP MCP Top 10

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP Specification 連結更新至 2025-11-25 版本
- <strong>安全資源</strong>: 在官方資源中新增 OWASP MCP Top 10

## 2025 年 12 月 18 日

### 安全文件更新 - MCP Specification 2025-11-25

#### MCP 安全最佳實務 (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>協定版本更新</strong>: 更新為參照最新的 MCP Specification 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照由 2025-06-18 更新至 2025-11-25
  - 將文件日期參照由 2025 年 8 月 18 日更新至 2025 年 12 月 18 日
  - 確認所有規格 URL 均指向現行文件
- <strong>內容驗證</strong>: 根據最新標準全面驗證安全最佳實務
  - **Microsoft 安全性解決方案**: 確認 Prompt Shields 的現行術語及連結 (先前稱為「越獄風險偵測」)、Azure Content Safety、Microsoft Entra ID 及 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認內容符合最新 OAuth 安全最佳實務
  - **OWASP 標準**: 驗證 OWASP Top 10 for LLMs 參照仍為現行版本
  - **Azure 服務**: 確認所有 Microsoft Azure 文件連結及最佳實務
- <strong>標準一致性</strong>: 確認所有引用的安全標準均為現行版本
  - NIST AI 風險管理框架
  - ISO 27001:2022
  - OAuth 2.1 安全最佳實務
  - Azure 安全及合規框架
- <strong>實作資源</strong>: 驗證所有實作指南連結及資源
  - Azure API Management 驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 密碼管理
  - DevSecOps 管道及監察解決方案

### 文件品質保證
- <strong>規格符合性</strong>: 確保所有 MCP 強制安全要求 (必須/不得) 均符合最新規格
- <strong>資源時效性</strong>: 確認所有指向 Microsoft 文件、安全標準及實作指南的外部連結
- <strong>最佳實務涵蓋範圍</strong>: 確認全面涵蓋驗證、授權、AI 特定威脅、供應鏈安全及企業模式

## 2025 年 10 月 6 日

### 擴展入門章節 – 進階伺服器用法及簡易驗證

#### 進階伺服器用法 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 新增全面指南，介紹 MCP 伺服器的進階用法，涵蓋一般及低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 詳細比較兩種方法，並提供 Python 和 TypeScript 程式碼範例。
  - <strong>以處理常式為本的設計</strong>: 說明以處理常式為本的工具/資源/及提示管理方式，讓伺服器實作更具擴展性和靈活性。
  - <strong>實用模式</strong>: 介紹低階伺服器模式在進階功能及架構方面的實際應用情境。

#### 簡易驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步指南，說明如何在 MCP 伺服器中實作簡易驗證。
  - <strong>驗證概念</strong>: 清楚說明驗證與授權的分別，以及憑證處理方式。
  - <strong>基本驗證實作</strong>: 以中介軟件為本的 Python 驗證模式 (Starlette) 及 TypeScript (Express)，並附有程式碼範例。
  - <strong>進階安全性的進階路徑</strong>: 指引如何從簡易驗證開始，進一步採用 OAuth 2.1 和 RBAC，並參照進階安全模組。

這些新增內容提供實用的操作指引，協助建構更穩健、安全且靈活的 MCP 伺服器實作，連繫基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 全面的實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗室學習路徑**: 新增全面的實作課程，教授如何建構整合 PostgreSQL 資料庫、可供正式環境使用的 MCP 伺服器
  - <strong>真實世界實作</strong>: 以 Zava Retail 分析應用案例展示企業級模式
  - <strong>循序漸進的學習安排</strong>:
    - **實驗室 00-03：基礎** - 簡介、核心架構、安全及多租戶、環境設定
    - **實驗室 04-06：建構 MCP 伺服器** - 資料庫設計及結構描述、MCP 伺服器實作、工具開發  
    - **實驗室 07-09：進階功能** - 語意搜尋整合、測試及偵錯、VS Code 整合
    - **實驗室 10-12：正式環境及最佳實務** - 部署策略、監察及可觀測性、最佳實務及最佳化
  - <strong>企業技術</strong>: FastMCP 架構、搭配 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語意搜尋、多租戶資料存取、向量嵌入、即時監察

#### 術語標準化 - 將模組改稱為實驗室
- <strong>全面文件更新</strong>: 有系統地更新 11-MCPServerHandsOnLabs 中所有 README 檔案，將「Module」術語改為「Lab」
  - <strong>章節標題</strong>: 將全部 13 個實驗室中的「本模組涵蓋內容」更新為「本實驗室涵蓋內容」
  - <strong>內容描述</strong>: 將文件中的「本模組提供……」改為「本實驗室提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」 
  - <strong>導覽連結</strong>: 在交叉參照及導覽中，將所有「Module XX:」改為「Lab XX:」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗室後……」
  - <strong>保留技術參照</strong>: 保留設定檔中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 學習指南強化 (study_guide.md)
- <strong>課程視覺地圖</strong>: 新增「11. 資料庫整合實驗室」章節，以全面視覺化方式展示實驗室結構
- <strong>儲存庫結構</strong>: 由十個主要章節更新為十一個，並加入 11-MCPServerHandsOnLabs 的詳細說明
- <strong>學習路徑指引</strong>: 強化導覽指示，涵蓋第 00 至 11 節
- <strong>技術涵蓋範圍</strong>: 新增 FastMCP、PostgreSQL 及 Azure 服務整合詳情
- <strong>學習成果</strong>: 強調可供正式環境使用的伺服器開發、資料庫整合模式及企業安全

#### 主 README 結構強化
- <strong>以實驗室為本的術語</strong>: 更新 11-MCPServerHandsOnLabs 中的主 README.md，統一採用「Lab」結構
- <strong>學習路徑編排</strong>: 清楚呈現由基礎概念、進階實作至正式環境部署的進程
- <strong>聚焦真實世界應用</strong>: 強調結合企業級模式及技術的實作學習

### 文件品質及一致性改善
- <strong>強調實作學習</strong>: 在整份文件中加強以實驗室為本的實踐方式
- <strong>聚焦企業模式</strong>: 突顯可供正式環境使用的實作及企業安全考量
- <strong>技術整合</strong>: 全面涵蓋現代 Azure 服務及 AI 整合模式
- <strong>學習進程</strong>: 提供由基本概念至正式環境部署的清晰、有條理路徑

## 2025 年 9 月 26 日

### 案例研究強化 - GitHub MCP Registry 整合

#### 案例研究 (09-CaseStudy/) - 聚焦生態系統發展
- **README.md**: 大幅擴充，加入全面的 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增全面案例研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索及部署方面的零散挑戰
    - <strong>解決方案架構</strong>: GitHub 的集中式登錄檔方案，支援一鍵安裝 VS Code
    - <strong>業務影響</strong>: 開發人員入門及生產力方面的可量度改善
    - <strong>策略價值</strong>: 聚焦模組化代理程式部署及跨工具互通性
    - <strong>生態系統發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化案例研究結構</strong>: 以一致格式及全面描述更新全部七個案例研究
    - Azure AI Travel Agents：強調多代理程式協調
    - Azure DevOps 整合：聚焦工作流程自動化
    - 即時文件檢索：Python 主控台用戶端實作
    - 互動式學習計劃產生器：Chainlit 對話式網頁應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>全面總結</strong>: 重寫總結部分，重點介紹涵蓋多個 MCP 實施範疇的七個案例研究
    - 企業整合、多代理協調、開發人員生產力
    - 生態系統發展、教育應用分類
    - 深入探討架構模式、實施策略及最佳實務
    - 強調 MCP 是成熟且可用於正式環境的協定

#### 學習指南更新 (study_guide.md)
- <strong>課程視覺地圖</strong>: 更新心智圖，在案例研究部分加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 由一般描述擴充為七個全面案例研究的詳細分析
- <strong>儲存庫結構</strong>: 更新第 10 節，以反映全面的案例研究範圍及具體實施細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日的項目，記錄 GitHub MCP Registry 的加入及案例研究的改善
- <strong>日期更新</strong>: 更新頁尾時間戳記，以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改善
- <strong>一致性改善</strong>: 統一全部七個範例中的案例研究格式及結構
- <strong>全面涵蓋</strong>: 案例研究現涵蓋企業、開發人員生產力及生態系統發展情境
- <strong>策略定位</strong>: 加強聚焦 MCP 作為代理式系統部署的基礎平台
- <strong>資源整合</strong>: 更新其他資源，加入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴充——自訂傳輸與上下文工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) - 全新進階實施指南
- **README.md**: 自訂 MCP 傳輸機制的完整實施指南
  - **Azure Event Grid 傳輸**: 全面的無伺服器事件驅動傳輸實施方案
    - C#、TypeScript 及 Python 範例，並整合 Azure Functions
    - 適用於可擴展 MCP 解決方案的事件驅動架構模式
    - Webhook 接收器及推送式訊息處理
  - **Azure Event Hubs 傳輸**: 高吞吐量串流傳輸實施方案
    - 適用於低延遲情境的即時串流功能
    - 分區策略及檢查點管理
    - 訊息批次處理及效能最佳化
  - <strong>企業整合模式</strong>: 可供正式環境使用的架構範例
    - 透過多個 Azure Functions 分散式處理 MCP
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性及錯誤處理策略
  - <strong>安全性與監察</strong>: Azure Key Vault 整合及可觀測性模式
    - 受控識別驗證及最低權限存取
    - Application Insights 遙測及效能監察
    - 斷路器及容錯模式
  - <strong>測試框架</strong>: 自訂傳輸的全面測試策略
    - 使用測試替身及模擬框架進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能及負載測試考量

#### 上下文工程 (05-AdvancedTopics/mcp-contextengineering/) - 新興 AI 學科
- **README.md**: 全面探討上下文工程這一新興領域
  - <strong>核心原則</strong>: 完整的上下文共享、動作決策意識及上下文視窗管理
  - **MCP 協定的配合**: MCP 設計如何應對上下文工程挑戰
    - 上下文視窗限制及漸進式載入策略
    - 相關性判定及動態上下文檢索
    - 多模態上下文處理及安全考量
  - <strong>實施方式</strong>: 單執行緒與多代理架構
    - 上下文分塊及優先排序技巧
    - 漸進式上下文載入及壓縮策略
    - 分層上下文方法及檢索最佳化
  - <strong>評估框架</strong>: 用於評估上下文成效的新興指標
    - 輸入效率、效能、品質及使用者體驗考量
    - 上下文最佳化的實驗方法
    - 失效分析及改善方法

#### 課程導覽更新 (README.md)
- <strong>改善模組結構</strong>: 更新課程表，加入新的進階主題
  - 新增上下文工程 (5.14) 及自訂傳輸 (5.15) 項目
  - 所有模組的格式及導覽連結均保持一致
  - 更新描述，以反映目前內容範圍

### 目錄結構改善
- <strong>命名標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，以與其他進階主題資料夾保持一致
- <strong>內容整理</strong>: 所有 05-AdvancedTopics 資料夾現均採用一致的命名模式 (mcp-[topic])

### 文件品質提升
- **與 MCP 規格保持一致**: 所有新內容均引用現行 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: 提供完整的 C#、TypeScript 及 Python 程式碼範例
- <strong>聚焦企業應用</strong>: 全篇採用可供正式環境使用的模式及 Azure 雲端整合
- <strong>視覺化文件</strong>: 使用 Mermaid 圖表呈現架構及流程

## 2025 年 8 月 18 日

### 文件全面更新——MCP 2025-06-18 標準

#### MCP 安全最佳實務 (02-Security/) - 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面重寫，使其符合 MCP Specification 2025-06-18
  - <strong>強制性要求</strong>: 加入明確的 MUST/及 MUST NOT 要求，並依據官方規格提供清晰的視覺標示
  - **12 項核心安全實務**: 由 15 項清單重新整理為全面的安全範疇
    - 令牌安全與驗證，並整合外部身分識別提供者
    - 工作階段管理與傳輸安全，並符合密碼編譯要求
    - AI 專屬威脅防護，並整合 Microsoft Prompt Shields
    - 存取控制與權限，並遵循最低權限原則
    - 內容安全與監察，並整合 Azure Content Safety
    - 供應鏈安全及全面的元件驗證
    - OAuth 安全與混淆代理防範，並實施 PKCE
    - 具備自動化功能的事件回應與復原
    - 符合監管要求的合規與管治
    - 採用零信任架構的進階安全控制
    - 全面整合 Microsoft 安全生態系統解決方案
    - 透過適應性實務持續演進安全措施
  - **Microsoft 安全解決方案**: 加強 Prompt Shields、Azure Content Safety、Entra ID 及 GitHub Advanced Security 的整合指引
  - <strong>實施資源</strong>: 按官方 MCP 文件、Microsoft 安全解決方案、安全標準及實施指南分類的全面資源連結

#### 進階安全控制 (02-Security/) - 企業級實施
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改版，採用企業級安全框架
  - **9 個全面的安全範疇**: 由基本控制措施擴展為詳細的企業級框架
    - 進階驗證與授權，並整合 Microsoft Entra ID
    - 令牌安全與反直通控制，並進行全面驗證
    - 防止工作階段劫持的工作階段安全控制
    - AI 專屬安全控制，防範提示注入及工具投毒
    - 透過 OAuth 代理安全防範混淆代理攻擊
    - 透過沙盒及隔離確保工具執行安全
    - 透過相依項目驗證實施供應鏈安全控制
    - 整合 SIEM 的監察與偵測控制
    - 具備自動化功能的事件回應與復原
  - <strong>實施範例</strong>: 新增詳細的 YAML 設定區塊及程式碼範例
  - **Microsoft 解決方案整合**: 全面涵蓋 Azure 安全服務、GitHub Advanced Security 及企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) - 可供正式環境使用的實施方案
- **README.md**: 全面重寫，適用於企業安全實施
  - <strong>符合現行規格</strong>: 更新至 MCP Specification 2025-06-18，並納入強制性安全要求
  - <strong>強化驗證</strong>: 整合 Microsoft Entra ID，並提供全面的 .NET 及 Java Spring Security 範例
  - **AI 安全整合**: 實施 Microsoft Prompt Shields 及 Azure Content Safety，並提供詳細的 Python 範例
  - <strong>進階威脅緩解</strong>: 提供全面的實施範例，以應對
    - 透過 PKCE 及使用者同意驗證防範混淆代理攻擊
    - 透過目標對象驗證及安全令牌管理防止令牌直通
    - 透過密碼編譯綁定及行為分析防止工作階段劫持
  - <strong>企業安全整合</strong>: Azure Application Insights 監察、威脅偵測管道及供應鏈安全
  - <strong>實施檢查清單</strong>: 清晰區分強制性與建議的安全控制，並說明 Microsoft 安全生態系統的優勢

### 文件品質與標準一致性
- <strong>規格參考</strong>: 將所有參考更新為現行 MCP Specification 2025-06-18
- **Microsoft 安全生態系統**: 在所有安全文件中加強整合指引
- <strong>實用實施方案</strong>: 加入採用企業模式的 .NET、Java 及 Python 詳細程式碼範例
- <strong>資源整理</strong>: 全面分類官方文件、安全標準及實施指南
- <strong>視覺標示</strong>: 清晰標示強制性要求與建議做法


#### 核心概念 (01-CoreConcepts/) - 全面現代化
- <strong>協定版本更新</strong>: 更新為引用現行 MCP Specification 2025-06-18，並採用日期式版本編號 (YYYY-MM-DD 格式)
- <strong>架構改進</strong>: 加強對 Hosts、Clients 及 Servers 的說明，以反映現行 MCP 架構模式
  - 明確界定 Hosts 為可協調多個 MCP client 連線的 AI 應用程式
  - 說明 Clients 是維持一對一伺服器關係的協定連接器
  - 補充 Servers 在本機與遠端部署情境下的說明
- <strong>基本元素重整</strong>: 全面改版伺服器及用戶端基本元素
  - 伺服器基本元素：Resources (資料來源)、Prompts (範本)、Tools (可執行函式) ，並提供詳細說明及範例
  - 用戶端基本元素：Sampling (LLM 完成內容)、Elicitation (使用者輸入)、Logging (偵錯/監察)
  - 更新內容，納入現行的探索 (`*/list`)、檢索 (`*/get`)及執行 (`*/call`) 方法模式
- <strong>協定架構</strong>: 引入雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，並具備生命週期管理及基本元素
  - 傳輸層：STDIO (本機) 及帶有 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全框架</strong>: 全面的安全原則，包括明確的使用者同意、資料私隱保護、工具執行安全及傳輸層安全
- <strong>通訊模式</strong>: 更新協定訊息，以呈現初始化、探索、執行及通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映現行 MCP SDK 模式

#### 安全性 (02-Security/) - 全面安全性改革  
- <strong>符合標準</strong>: 全面符合 MCP Specification 2025-06-18 的安全要求
- <strong>驗證演進</strong>: 記錄從自訂 OAuth 伺服器轉向委派予外部身分識別提供者的演進 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 加強涵蓋現代 AI 攻擊向量
  - 提供真實案例，詳細說明提示注入攻擊情境
  - 工具投毒機制及「抽地毯」攻擊模式
  - 上下文視窗投毒及模型混淆攻擊
- **Microsoft AI 安全解決方案**: 全面涵蓋 Microsoft 安全生態系統
  - AI Prompt Shields 的進階偵測、聚焦標示及分隔符技巧
  - Azure Content Safety 整合模式
  - 用於供應鏈防護的 GitHub Advanced Security
- <strong>進階威脅緩解</strong>: 詳細的安全控制措施，涵蓋
  - MCP 專屬攻擊情境及密碼編譯工作階段 ID 要求下的工作階段劫持
  - MCP 代理情境中的混淆代理問題，以及明確的同意要求
  - 令牌直通漏洞及強制驗證控制
- <strong>供應鏈安全</strong>: 擴大 AI 供應鏈涵蓋範圍，包括基礎模型、嵌入服務、上下文提供者及第三方 API
- <strong>基礎安全</strong>: 加強與企業安全模式的整合，包括零信任架構及 Microsoft 安全生態系統
- <strong>資源整理</strong>: 按類型分類的全面資源連結 (官方文件、標準、研究、Microsoft 解決方案、實施指南)

### 文件品質改善
- <strong>結構化學習目標</strong>: 加強學習目標，訂明具體且可執行的成果 
- <strong>交叉參照</strong>: 新增相關安全及核心概念主題之間的連結
- <strong>最新資訊</strong>: 將所有日期參考及規格連結更新至現行標準
- <strong>實施指引</strong>: 在兩個部分中加入具體且可執行的實施指引

## 2025 年 7 月 16 日

### README 及導覽改善
- 全面重新設計 README.md 中的課程導覽
- 以更易於瀏覽的表格格式取代 `<details>` 標籤
- 在新的「alternative_layouts」資料夾中建立替代版面選項
- 新增卡片式、分頁式及手風琴式導覽範例
- 更新儲存庫結構部分，納入所有最新檔案
- 改善「如何使用本課程」部分，提供清晰建議
- 更新 MCP 規格連結，使其指向正確網址
- 新增上下文工程部分 (5.14) 至課程結構

### 學習指南更新
- 全面修訂學習指南，使其符合目前儲存庫結構
- 新增 MCP Clients 和 Tools，以及 Popular MCP Servers 部分
- 更新課程視覺地圖，準確反映所有主題
- 加強進階主題的描述，涵蓋所有專門範疇
- 更新案例研究部分，以反映實際範例
- 新增此全面的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 新增 MCP 圖像生成伺服器的詳細資訊
- 新增關於在 VSCode 中使用 Claude 的完整部分
- 新增 Cline 終端用戶端的設定及使用說明
- 更新 MCP 用戶端部分，納入所有熱門用戶端選項
- 改善貢獻範例，採用更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 整理所有專門主題資料夾，統一命名方式
- 新增上下文工程資料及範例
- 新增 Foundry 代理整合文件
- 加強 Entra ID 安全性整合文件

## 2025 年 6 月 11 日

### 初始建立
- 發布 MCP 初學者課程的首個版本
- 為全部 10 個主要章節建立基本架構
- 加入視覺化課程地圖以便導覽
- 加入以多種程式語言編寫的初始範例專案

### 入門 (03-GettingStarted/)
- 建立首個伺服器實作範例
- 加入用戶端開發指引
- 加入 LLM 用戶端整合指示
- 加入 VS Code 整合文件
- 實作伺服器傳送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 加入用戶端－伺服器架構的詳細說明
- 建立有關主要協定元件的文件
- 記錄 MCP 中的訊息模式

## 2025年5月23日

### 存放庫結構
- 以基本資料夾結構初始化存放庫
- 為每個主要章節建立 README 檔案
- 設定翻譯基礎架構
- 加入圖片素材和圖表

### 文件
- 建立初始 README.md，概述課程內容
- 加入 CODE_OF_CONDUCT.md 和 SECURITY.md
- 建立 SUPPORT.md，提供尋求協助的指引
- 建立初步的學習指南架構

## 2025年4月15日

### 規劃與框架
- 初步規劃 MCP 初學者課程
- 訂定學習目標和目標受眾
- 概述課程的 10 個章節架構
- 為範例和案例研究制定概念框架
- 為關鍵概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->