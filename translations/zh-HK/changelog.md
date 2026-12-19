# 變更記錄：MCP 初學者課程

本文件記錄模型情境協定 (MCP) 初學者課程的所有重大變更。變更按倒序記錄 (最新的變更列於最前).

## 2026 年 12 月 10 日

### 更新工具、模型範例及相依項目

- 新增可選的 [本機程式碼查找練習](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用可棄置的儲存庫，以及 Python stdio 用戶端和伺服器。內容
  說明程序權限、本機快取及模型資料暴露。
- 更新現時 Inspector 指引及可執行命令至已修補的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  較早的 2.17.0 版本受一項
  [上游公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  影響。歷史驗證記錄會保留當時測試的版本。
- 在 Foundry Toolbox 設定中取代已棄用模型範例
  以及 [直接生成課程](./05-AdvancedTopics/mcp-sampling/README.md)
  ，改用 `gpt-5.6-sol`。生成範例使用 Responses API 的推理
  effort，而非 temperature，並說明輸出 token 限制。
- 更新受影響範例中的 OpenAI、httpx2 和 Azure Identity 相依項目。
  Module 10 現在會檢查鎖定檔一致性，並驗證凍結 `uv` 及
  雜湊檢查 `pip` 安裝在 CI 中的結果。
- 鎖定 Module 11 的 `httpx2` 至 `2.17.1`，與其文件所述的
  Python 3.13 執行環境相容，並新增 `aiohttp`，這是非同步 Azure Identity 所需的項目。
- 修正 [C# 用戶端課程的](./03-GettingStarted/02-client/README.md)
  官方提示和資源範例連結。

## 2026 年 12 月 5 日

### 處理公開發布準備度調查結果

- 將不可變的 `cross-spawn` 覆寫更新至上游 7.1.1 發布版本
  提交，並更新受影響的 npm 鎖定檔以修正
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  這取代了針對新發布公告而採用的較早 7.1.0 緩解措施；
  有日期的遷移記錄維持不變。
- 在轉發供應商請求前移除未獲批准的 baggage 屬性，
  並在兩個本機 token
  端點拒絕多種用戶端驗證方法。Python 和 TypeScript 回歸測試涵蓋了這些修正。
- 更新 Microsoft 安全性報告範本，並忽略本機
  環境變體、巢狀建置輸出及 pytest 快取，同時保留
  環境範本。
- 從原始碼控制移除三個產生的 MCP Apps 檔案。範例的
  指示現在會在啟動前建置其 UI 套件；乾淨建置及
  以 SDK 為基礎的資源測試會重新產生所需輸出。
- 修正現時一致性摘要，並將 README 中的範例 CI
  證據更新至最新的 37/次 37 main 分支執行結果，並取代兩個失效的 Watch
  及 Star 徽章連結。較早的有日期審核結果維持不變。

### 完成用戶端/伺服器一致性閘道

- 新增僅限迴路位址的 Python SDK 驅動程式，涵蓋所有 32 個上游必要用戶端
  情境，不設失敗基準，並保留每個情境的線路記錄。
- 新增一個負向測試用戶端，必須在精確的缺少中繼資料檢查中失敗。
  執行器測試會拒絕缺少證據、意外通過及不相關失敗。
- 修正標準 Python 閘道緩衝訂閱回覆，並新增
  複本識別中繼資料。現有四項檢查通過，將其基準由
  34 降至 30；其餘差距均有明確說明，並非宣稱完全符合要求。
- 其後修復迴路位址 Origin，令基準降至 29 項檢查，
  每項均標示為 `not implemented in lesson scope`。另一個參考
  測試裝置通過 37/項伺服器必要情境，沒有基準；其
  結果並不代表籃子課程範例已獲認證。
- 更新了 [閘道文件](./.github/conformance/README.md)、測試
  課程、一致性矩陣及實作報告。這取代了
  較早只涵蓋伺服器的閘道聲明；歷史結果仍保留在 Git 記錄中。

### 保留有日期的遠端互通性證據

- 新增 [Microsoft Learn 線路觀察記錄](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  一次遭拒的 7 月探索探測，以及另一次明確的舊版連線
  ；該連線協商使用 2025-06-18，並列出工具。沒有工具呼叫或憑證。
- 新增選擇性觀察器及五項離線測試，以拒絕靜默降級、
  區分授權失敗，並防止將舊版目錄
  描述為 7 月證據。當擷取記錄有變更時，範例 CI 亦會重新執行這些測試。
- 更新能力矩陣及實作報告，同時保留
  Foundry 託管端點的注意事項及 12 月 3 日的觀察記錄。

## 2026 年 12 月 4 日

### 補齊決策簡報中的生產環境缺口

- 新增實作實驗，每項均附有本機測試裝置及負向測試：
  - [持久工作](./05-AdvancedTopics/mcp-tasks/README.md)：選擇加入，
    持久化控制代碼、 `tasks/update` 輸入、取消意圖，以及
    拒絕不同呼叫者。
  - [閘道政策](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由及 `Mcp-Param-*` 根據本文檢查標頭、範圍升級，
    以及 W3C 追蹤情境。
  - [企業驗證選修單元](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    使用者委派、用戶端憑證及 EMA ID-JAG 交換，並使用
    三個不同的受眾。
  - [探索不等於信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本機 `server.json` 驗證、按階段標示的 Beta 擴充功能，以及一個
    比較受信任技能與遭修改技能的 Skills 選修單元。
  - [遷移 11 月的對等端](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    舊、新追蹤記錄、靜默降級時的失敗，以及
    每種語言各一張遷移卡。Python、TypeScript、C#、Rust 及 Java 解決方案會以各自的 SDK 驅動
    相同的凍結對等端，並各自證明權限
    錯誤絕不會選用較舊版本。
  - [兩個真實複本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    及 [工具設計](./08-BestPractices/tool-design/README.md).
- 擴充現有課程：
  - 3.18 新增 URL 模式同意流程。
  - 3.19 新增應用程式層級的去重及線路記錄器。
  - 5.4 現在以明確引數、資源 URI 及授權為重點。
  - 5.6 更名為「直接呼叫模型」。
  - 3.2 和 3.13 中有關生命週期的句子不再聲稱每個情況都會有第一個
    請求。
- 將無狀態核心課程移植至 Java 和 Rust，並將多輪往返
  課程移植至 Java。現時五種語言都會在
  範例 CI 中重播同一份共用線路文字記錄。
- 發現 TypeScript SDK 2.4.0 的 `serveStdio` 在第一個新式請求後便停止檢查協定
  版本。TypeScript 無狀態核心範例新增有標籤的逐請求檢查，會傳回
  ，而 `-32022`；
  [TypeScript 遷移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  則說明原因。
- 更新 C# 範例和測試，將版本由 `ModelContextProtocol` 2.4.0 升至 2.4.1。
- 新增上游一致性工作流程，並固定使用
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。此流程會對課程 3.17 的
  伺服器執行測試，以已知失敗項目的記錄基準為依據，要求測試裝置
  伺服器通過所有必要情境，並要求刻意破壞的
  伺服器無法通過版本檢查。
- 更新 `AGENTS.md`：00–12 範圍、有日期的 SDK 矩陣，以及
  Inspector、套件還原與一致性結果之間的區別。
- 新增 TypeScript 移植版本，涵蓋
  [快取實驗](./04-PracticalImplementation/caching/typescript/README.md),
  、 [閘道政策實驗](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  及
  [企業驗證選修單元的核心合約。](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  每項都會在範例 CI 中執行。
- 為以下項目新增擷取的追蹤記錄： [即時串流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  及 [可靠性輔助服務](./08-BestPractices/reliability-sidecars/README.md):
  「稍後再問」、「目錄變更時通知我」及「告訴我這個
  請求的進度」，並列展示，每種各附一項失敗追蹤記錄。
- 新增 [能力矩陣](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  為每個語言欄位列明證據，或說明未驗證的原因。

### 新增訂閱及快取實驗

- 新增 [課程 3.19](./03-GettingStarted/19-subscriptions/README.md) 至
  Python：一個 `subscriptions/listen` 串流，附有資源篩選器、
  已確認的篩選器和訂閱 ID、在伺服器正常關閉時 `ResourceUpdated`,
  淘汰快取，以及因為遺漏的事件不會重播，所以重新監聽並重新擷取。
  八項 SDK 測試會在 CI 中執行，包括傳輸突然 EOF、
  新連線、過期快取調整，以及復原後的更新。
- 新增 [快取實驗](./04-PracticalImplementation/caching/README.md) 至
  module 4： `ttlMs` 和 `cacheScope` 提示、 `use`/`refresh`/`bypass` 快取
  模式、過期游標淘汰，以及分區式共用儲存區。私人快取
  分區會納入已驗證的憑證及有效授權
  情境，而不只是使用者 ID。回歸測試涵蓋相同主體的範圍縮減、token 輪替、
  政策變更及租戶變更。
- 修正 Inspector 訊息記錄 (這是先探索的範例，而非
  必要的交握)；亦更新用戶端課程的 `ping` 及探索說明、安全性
  課程的 `_meta` 要求及 OAuth 強化項目，以及
  2026-07-28 指南中有關訂閱復原的措辭和擴充階段的說明。
  最佳做法現已列出 Tasks 擴充功能的 `task` 結果類型。

### 透過新閘道轉發分塊請求

- 修正課程 3.17 的 TypeScript 閘道對有效分塊
  請求傳回 HTTP 500 的問題：轉發已緩衝的本文前，先移除傳入的 transfer-encoding 標頭。
  跨複本測試現在會直接透過各種語言的閘道傳送分塊請求，
  不使用測試記錄器。

### 修補新範例產生程序的相依項目

- 將兩個新 TypeScript 範例的傳遞 `cross-spawn` 相依項目固定至
  已驗證的上游 7.1.0 發布提交，與現有範例一致。
  這修正了 [Windows 批次檔命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  及 [Windows 引數注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  問題，而不變更 MCP SDK 的固定版本。

### 新增多輪往返徵詢範例

- 新增 [課程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 至
  Python、TypeScript 和 C#：選擇非敏感的風格，並明確記錄使用者
  決定、受保護的狀態、新的重試 ID，以及精確的狀態回應。
- 新增能力、接受/拒絕/取消、格式錯誤輸入、竄改、到期、
  呼叫者/引數綁定及重播檢查，並以實際 SDK 伺服器和
  用戶端進行測試。預覽為唯讀；狀態保護並非一次性使用強制措施。
- 從
  [Sampling 取代說明](./03-GettingStarted/14-sampling/README.md).
  連結至新的徵詢及明確情境課程。直接供應商範例仍是建議的生成替代方案。

### 新增現代無狀態範例

- 新增 [課程 3.17](./03-GettingStarted/17-stateless-core/README.md) 至 Python，
  TypeScript 和 C#：真實探索、獨立請求中繼資料、明確綁定呼叫者的籃子
  控制代碼、允許清單中的文件，以及輪流分配流量的閘道背後兩個 SDK 監聽器。
  。
- 新增線路及 SDK 用戶端測試，涵蓋跨複本延續、擁有權、
  標頭一致性、版本錯誤及私人快取提示。此範例使用
  迴路位址教學用識別資料和程序內共用儲存區，並非生產環境的
  驗證或分散式持久化。

### 修補有漏洞的 dotenv 相依項目

- 將 Python 模型用戶端及範圍驗證解決方案由
  `python-dotenv==1.2.1` 更新至 `1.2.2`，這是
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  的首個已修補版本。該安全公告涉及在 `.env` 重寫期間跟隨符號連結；這些
  範例會載入環境檔案，而不會呼叫受影響的寫入 API。
- 另外兩項 dotenv 警示提及的，是移除層中已刪除的課程 3.14 資訊清單。
  移除內容到達預設分支後，GitHub 現時會將警示 1602/及 1603 標示為已修正；這些警示並非手動關閉。
  。

### 移除無效的獨立 MCP 範例

- 移除孤立的 Rust 用戶端清單：其舊版生命週期及不存在的
  同級路徑已由可執行的
  [現代 Rust 用戶端取代](./03-GettingStarted/02-client/solution/rust/README.md).
- 移除課程 3.14 的獨立 Sampling 程式碼、產品指派及
  重複的直接供應商比較。即使在 MRTR 中，Sampling 仍已棄用；
  ； [取代內容](./03-GettingStarted/14-sampling/README.md)
  會連結至直接供應商用戶端、直接生成及現時的徵詢課程。
- 已更新導覽及 sample-suite 成員。延續完整性、
  到期時間、請求/呼叫方綁定及重播檢查仍只用於 elicitation 測試 fixture；毋須使用已棄用的 Sampling payload。
  保留了
- 「變更內容」課程 [Module 05 中明確情境及直接生成的課程，以及下方的歷史項目。SDK 版本沒有變更，亦沒有新增課程 sample。](./01-CoreConcepts/mcp-2026-07-28.md),
  未有編輯翻譯檔案。確切的移除項目、替換連結、
  驗證限制及重新生成來源均記錄於
- 遷移紀錄
  MCP 2026-07-28 sample 遷移審核
  [審核每個 sample 是否符合](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 規格 2026-07-28

後發現，儲存庫已使用目標 SDK，因此遷移規模不大。 [完整清單及結果載於](https://modelcontextprotocol.io/specification/2026-07-28)
工作文件
mcp-2026-07-28-migration.md
[資料庫實驗室伺服器/不再呼叫](./working/mcp-2026-07-28-migration.md).

- **SDK 已棄用的協定記錄 helper。報告工具會透過 Python 的 (`11-MCPServerHandsOnLabs/solution`)** 模組，將已清理的列數記錄至 stderr；因為 Logging
  功能在 2026-07-28 已棄用。線上測試及英文實驗室
  文字已相應更新，而測試套件現時在將棄用 `logging` 警告視為錯誤時仍能通過。
  TypeScript stdio 伺服器
  套件描述現時列明規格 2026-07-28，而非 2025-11-25。
  程式碼已使用現代化的
- **進入點。 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  SDK 版本沒有變更；現有固定版本已符合目前目標。
  2026 年 12 月 3 日 `serveStdio` 此日期的項目按由新至舊排列。
- Microsoft Foundry Toolbox 涵蓋範圍

## 階段 1–3

於 2026 年 12 月 3 日合併，分為三個依序疊加的 PR：

### 階段 1 (階段 2)

及
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (階段 3),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (每個階段均建基於之前的階段。) 在 lesson 3.7 及
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (lesson 5.13 中說明 Foundry Toolkit、Toolbox 與 MCP bridge 的分別。新增 Foundry Toolkit、Foundry),
Toolbox 及 MCP bridge 的互相連結詞彙表項目，令

- <strong>詞彙表</strong> 增至 45 個詞條
  新增可選課程 3.16，
  甚麼是 Foundry Toolbox？
  [標示為](./00-Introduction/glossary.md) 可選－需要雲端 (#1335).
- **課程會使用 MCP Inspector 及 Python 用戶端列出 toolbox 的工具，並說明
  [不會在端點阻止呼叫，亦包括清理步驟。離線](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  測試載於 *；未有對實際 toolbox 進行即時測試*. 新增可選課程 5.18，
  使用 Foundry Toolbox 的託管代理程式 `require_approval=always`
  標示為
  可選－需要雲端 `03-GettingStarted/tests/python/test_toolbox.py`只提供 Python 及 .NET sample。呼叫方會在使用任何需要核准的工具前詢問使用者；若無人可以回覆，則會拒絕。課程亦涵蓋版本固定、工具搜尋及
  代表使用者登入，標示 Preview 功能，並包括 (#1336).
- **清理步驟。CI 會執行離線核准測試：Python 使用
  [pytest，.NET 使用](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  smoke runner *；未有對實際 toolbox 進行即時測試*, 在根目錄 README、
  study guide 以及 Module 03 和 Module 05 課程清單中，將兩個課程均列為
  可選－需要雲端
  。每項清單均指出課程需要 Azure
  付費資源 (。sample 驗證登記表
  現時包括 lesson 3.16 的 Python sample 及)lesson 5.18 的 .NET 專案，而 Dependabot 會檢查
  (#1337).
- **Main branch 驗證 *在*** commit
  上，
  Sample validation 執行 (全部 31 個工作均通過)包括一個選取工作及 30 個 sample 專案工作
  (`.github/samples.json`) 。這些工作
  包括涵蓋 lesson 3.16 的 Module 03 Python 測試，以及 lesson 5.18 的
  `05-AdvancedTopics`.
- **Python 和 .NET 工作。:** CodeQL 執行 `main` 六種語言分析全部通過。較早兩個合併 commit 的 sample 驗證執行已取消，因為有新推送時，工作流程會取消正在執行的工作。sample 測試均離線執行；沒有使用即時 `8c13e61`toolbox、Azure 資源或已部署模型。
  [本課程尚未測試 Toolbox 與 MCP 的相容性。追蹤問題](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  已 (關閉，並附註表示正與 Toolbox 團隊跟進驗證。此處沒有記錄任何相容性測試結果。)英文來源變更需要自動重新翻譯，包括新課程及 sample README。
  未有編輯已生成的翻譯及翻譯圖片。
  初學者學習旅程及目前狀態
  [於 PR](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  至
  合併，每個範疇各有一個 PR。這主要是文件變更，但其中四個 PR 亦
  變更了程式碼、notebook 或測試，
  如下所列
- 調整根目錄 README 的重點 `2026-07-28` 包括快速入門、學習目標、五階段
  學習旅程、程度及時間估算，以及必要背景知識。維護者狀態相關內容已從學員文件移至本
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)變更記錄及
  修正報告
  新增包含 42 個核心詞條的詞彙表，載於
- 並更新了
  study guide
  加入學習路徑，包括

### 快速進度路線

00、01、03.01、03.02、03.13，然後 02 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
以及時間估算。 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)為初學者修訂全部 13 個模組，令目標
更清晰，亦列明先決條件及後續步驟。每個模組 PR 均列出已變更的英文
來源。 (配合課程一併變更程式碼及測試).

- **五種語言的 LLM 用戶端解決方案，現時均要求核准由模型建議的工具呼叫；而 MCP Apps 課程則為其控制項加上標籤** 簡易驗證 TypeScript 解決方案會在專用模組中處理 token 檔案，並設有 token 測試
  新增 Python 計算機測試
  及
  資料庫實驗室文件測試 [修訂兩個 Module 05 notebook](./REMEDIATION_REPORT.md).
- **並更新 sample 驗證** 登記表
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 及其測試
  Main branch 驗證 [在](./study_guide.md) commit
  上， (Sample validation 執行) 全部 29 個工作均通過
- **包括一個選取工作及 28 個 sample 專案工作 (00-12)** ，而
  CodeQL 執行
  六種語言分析全部通過。這些數字只涵蓋上述工作流程。
- **這並不代表每段課程程式碼片段都能執行，亦不涵蓋即時:**
  - 服務供應商、圖像化工具或輔助技術、Windows token 檔案私隱，亦不代表任何安全警示已關閉。
    英文來源變更需要自動重新翻譯。自 12 月 2 日起尚未合併翻譯變更，因此已翻譯副本可能未反映這些
    (#1332).
  - 更新。未有編輯已生成的翻譯及翻譯圖片。
    MCP 2026-07-28 遷移、CI 涵蓋範圍及相依性更新 (#1332).
  - 於 2026 年 12 月 3 日在 PR
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 至
    合併
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 將 modules 00-12 的第一方課程及 sample (#1323) 遷移至 MCP
    ：無狀態請求、 (`.github/samples.json`) 、請求中繼資料、 (#1332).
- **，以及修訂後的授權與安全指引。模組:** PR： `main` 、及 `5fea3b7`以可執行的現行範例
  [取代過時或不受支援的範例](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  虛構 API、舊式 (後通道，以及不受支援的統計數據與合規聲稱)。
  [合併各模組範圍的相依性更新](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  涵蓋 modules 02、03、04 及
  ，以及
  。Module 04 在
  1301 中的完整遷移取代了精簡的
- 1282 更新。
  新增 sample 驗證及更新涵蓋範圍
  於

### PR

：sample 登記表、按路徑篩選的原生驗證、manifest 探索，以及
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) Dependabot 涵蓋範圍。亦新增了
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- <strong>修正報告</strong> 缺少指令、非零結束狀態及未找到測試均會導致失敗，而非略過。
  `2026-07-28`合併歷史文件更新 `server/discover`於
  `resultType`PR
  合併例行相依性更新 [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)CIMD DCR 驗證 sample 中的 2.1.0
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **、Spring Boot starter parent 4.2.0** (以及 pydantic、httpx 和 python-dotenv
  1314 至) 已合併的修補程式並不代表 GitHub 安全警示已關閉。
  維護者應使用獲授權的 Security 分頁存取權，確認警示狀態、secret scanning 及實際生效的
- **CodeQL 設定。詳細資料不會列於本公開檔案。** 歷史基準及修正導覽
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)將
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))審核報告
  標示為 12 月 2 日的歷史 #基準，不改寫原有數字或 sample 結果。 #連結至
- <strong>修正報告</strong> 以了解後續
  [變更、目前驗證涵蓋範圍及尚待解決的阻礙。此配套文件於 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)PR
  合併
  在根目錄 README 及 study guide 中釐清 host、client、server 和 model 的責任。僅憑 SDK 版本無法證明符合規範。 [記錄了 12 月 3 日初期分頁式 Dependabot 警示快照](./REMEDIATION_REPORT.md).
  當時傳回的記錄，其中一項已修正
  並將其標示為歷史資料，而非目前的
- **警示狀態。尚未套用的修補程式並不代表即時關閉；無法存取的 secret-scanning** 及安全設定仍未經驗證。
  [2026 年 12 月 2 日 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **驗證審核及協定釐清:** `@modelcontextprotocol/node` 新增附有日期的
  審核報告/內含以官方來源為依據的 (#1304)基準、sample 清單、觀察到的指令結果、涵蓋範圍缺口，以及 (#1313),
  按優先次序排列的後續工作。這是部分審核，並非安全認證， (#亦不代表每個 sample 均可運作。 #1317).
- 修正了
  MRTR 範例、必要的結果及快取欄位、
  傳輸方式移除、探索要求，以及授權回應的 issuer
  檢查。並釐清回傳狀態的完整性保護及呼叫方綁定。

### 區分刻意保留的舊版 SDK 範例與目前 SDK 的可用性，並修正 study guide 中的 Tasks 和 SSE 標籤。

- 新增日期標示的 [審核報告](./AUDIT_REPORT.md) 作為歷史基準，記錄截至 12 月 2 日的狀況，
  沒有改寫原有的數字或 sample 結果。
- 連結至 [修正報告](./REMEDIATION_REPORT.md) 以了解其後的
  變更、目前驗證涵蓋範圍及尚待解決的阻礙。此配套文件於
  PR
  [合併。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 在根目錄 README 及 study guide 中釐清 host、client、server 和 model 的責任。
  僅憑 SDK 版本無法證明符合規範。
- 記錄 12 月 3 日初期分頁式 Dependabot 警示快照 (185
  傳回的記錄，其中一項已修正) 並將其標示為歷史資料，而非目前的
  警示狀態。尚未套用的修補程式並不代表即時關閉；無法存取的 secret-scanning
  及安全設定仍未經驗證。

## 2026 年 12 月 2 日

### 驗證審核及協定釐清

- 新增附有日期的 [審核報告](./AUDIT_REPORT.md) 內含以官方來源為依據的
  基準、sample 清單、觀察到的指令結果、涵蓋範圍缺口，以及
  按優先次序排列的後續工作。這是部分審核，並非安全認證，
  亦不代表每個 sample 均可運作。
- 修正了 `2026-07-28` MRTR 範例、必要的結果及快取欄位、
  傳輸方式移除、探索要求，以及授權回應的 issuer
  檢查。並釐清回傳狀態的完整性保護及呼叫方綁定。
- 區分刻意保留的舊版 SDK 範例與目前 SDK 的可用性，
  並修正 study guide 中的 Tasks 和 SSE 標籤。
- 已分別準備按模組範圍處理的相依項目及計算器修正；其
  驗證及合併狀態已記錄在審核報告中，而就較後期的遷移而言，亦記錄在
  修復報告中 [修復報告](./REMEDIATION_REPORT.md).
- 亦於 12 月 2 日合併：Python 用戶端現會依照工具目錄
  分頁 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  已修正失效的進階安全性資源連結
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))；Python
  範例已配合支援的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))；而且
  常規相依項目更新亦已合併 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文原始內容變更需要自動重新翻譯。沒有修改生成的翻譯
  及已翻譯圖片。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最終規格對齊

將英文課程內容由候選版本及 `2025-11-25`
基準指引更新至最終 MCP `2026-07-28` 規格。

- <strong>已更新</strong>: 目前版本參考、規格連結、無狀態
  請求指引 `server/discover`、Streamable HTTP 標頭，以及 Tasks
  擴充功能生命週期，涵蓋 38 個英文文件檔案。
- <strong>已更正</strong>: Elicitation 現使用 `elicitation/create`，Sampling 現使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 則使用
  `"input_required"`.
- <strong>已取代</strong>: 不準確的 Root Context 對話狀態課程，改為符合
  協定規範的 Roots 課程，內容涵蓋資訊性檔案系統提示、
  目前的多輪流程、安全界線及遷移選項。
- <strong>已釐清</strong>: Roots、Sampling、Logging 和 Dynamic Client Registration 均已
  棄用，並記錄其建議替代方案及 `2026-07-28`最早
  移除日期。
- <strong>已標示</strong>: 仍依賴 MCP `2025-11-25`、HTTP+SSE、
  初始化交握或協定工作階段的範例，將其保留為舊版
  相容性範例，而非當作目前的實作方式。
- <strong>安全指引</strong>: 已更新獨立的安全指南，改用
  每個請求的授權，以及明確的應用程式狀態控制代碼，取代
  已移除的協定工作階段 ID。Client ID Metadata Documents 現為
  首選註冊方式，而 DCR 僅記錄為相容性選項。
- <strong>輔助教材</strong>: 已更新學習指南、貢獻者清單、
  Publora 個案研究及 APIM 個案研究。APIM 操作指南現建議使用
  目前的 Streamable HTTP `/mcp` 端點，而非已棄用的 `/sse`.
- <strong>標準連結</strong>: 已將英文
  原始 Markdown 中已停用及草擬中的規格網址，替換為帶版本的 `2026-07-28` 連結，同時保留明確的
  舊版連結，供仍固定使用較舊工具的範例參考。
- <strong>穩定檔名</strong>: 已重新命名最終規格指南及兩份安全指南，移除候選版本及年份後綴，然後更新所有英文
  超連結，指向其穩定路徑。
  超連結，指向其穩定路徑。
- <strong>新增授權範例</strong>: 新增經測試的
  [TypeScript MCP `2026-07-28` 資源伺服器](./02-Security/samples/cimd-dcr-auth/README.md)
  ，比較首選的 Client ID Metadata Documents 與已棄用的 Dynamic
  Client Registration 後備機制。此範例包括 RFC 9728 探索、JWKS
  驗證、每項工具的範圍、十二項測試，以及 Auth0 設定操作指南。
- <strong>翻譯範圍</strong>: 只修改了英文原始檔案；生成的
  翻譯及已翻譯圖片維持不變，因為這些內容會自動翻譯。

## 2026 年 7 月 29 日

### 新增 Module 08 配套教材：可靠性 Sidecar 與安全重試

新增一課不受廠商限制的配套教材，適用於會產生現實世界
效果的 MCP 工具，並配合最終 `2026-07-28` 規格。

- <strong>新增</strong>: 這份 [可靠性 sidecar 配套課程][reliability-sidecar]
  以一個支援票據故事、兩個 Mermaid 圖表，以及重試決策
  流程，說明穩定的操作金鑰、原子式重複請求准入、
  協調、證據及 Tasks 擴充功能的界線。
- <strong>新增</strong>: 一項使用 Python 標準程式庫及 SQLite 的故障注入練習
  使用分開的操作和票據儲存區，示範外部效果提交後回應遺失的情況。六項確定性測試涵蓋天真
  重複操作、防護式重新啟動復原、承載資料衝突、快取結果、
  作用中的請求權，以及並行重複請求准入。
  作用中的請求權，以及並行重複請求准入。
- <strong>已更新</strong>: Module 08 現已連結配套課程，並指出
  最終 `2026-07-28` 無狀態請求模型，區分 OpenTelemetry
  可觀測性與已棄用的 MCP logging 功能，並將其
  通用重試範例限制為唯讀操作。
- <strong>選擇性</strong>: 課程將其可移植概念對應至一個有標籤的社群
  實作，但不會將託管服務或網絡呼叫納入
  練習。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新增課程：2026-07-28 MCP 規格候選版本

新增對即將推出的 `2026-07-28` MCP 規格候選版本的介紹 (該候選版本於 2026 年 5 月 21 日公布；最終版本定於 2026 年 7 月 28 日發布)，內容摘要取自 [官方公告網誌文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。在新版本發布前，課程仍以 **MCP Specification 2025-11-25** 為基準，因此這裡將其作為前瞻指引，而非改寫現有課程。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 完整課程，介紹無狀態協定核心 (移除 `initialize` 交握，以及新增的 `Mcp-Session-Id`)；新設的 `Mcp-Method`/`Mcp-Name` 路由標頭、 `ttlMs`/`cacheScope` 快取中繼資料、中的 W3C Trace Context `_meta`、正式的 Extensions 架構 (MCP Apps 和新增的 Tasks 擴充功能)、六項強化授權的 SEP、Roots 的棄用/Sampling/Logging，以及工具結構描述全面改用 JSON Schema 2020-12。
- <strong>已更新</strong> 並加入前瞻提示，連結至新課程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：協定版本備註、Sampling/Roots/Logging/Tasks 章節，以及「下一步」
  - [02-Security/README.md](./02-Security/README.md)：授權強化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：無狀態傳輸提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 棄用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 棄用及 Tasks 擴充功能提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：無狀態/工作階段路由提示
  - [README.md](./README.md)：規格章節中的「展望未來」備註，以及新增的 `1.1` 課程模組表項目
  - [study_guide.md](./study_guide.md)：Core Concepts 概覽中的前瞻項目，以及附有日期的補充備註
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：在無狀態請求模型之前，加入傳輸方式圖 `mcp-session-id` 的提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：模組概覽中有關 Root Context 的提示/Sampling 棄用及 Tasks 擴充功能
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授權強化提示

## 2026 年 6 月 24 日

### 新增課程：在 Copilot app 中使用 MCP

- [工具部分](./12-tooling/README.md) 新增了工具部分。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 規格對齊及範例驗證

已根據目前的 **MCP Specification 2025-11-25** 及最新官方 SDK 驗證課程，然後修正其餘過時的規格參考，並確認核心範例仍可建置及執行。

#### 規格版本修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

已更新仍聲稱較舊規格版本為 *目前/最新* 標準的英文內容，並將連結重新指向標準的 `modelcontextprotocol.io` 規格路徑：
- **05-AdvancedTopics/mcp-security/README.md**: 已更新「目前標準」橫幅、引言、核心安全原則標題、強制要求標題、Microsoft Entra ID 章節、「參考資料及資源」連結，以及結尾的安全提示 (處參考) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 已將其他資源的規格連結及「目前標準」橫幅更新至 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 已將過時的 `2025-03-26` security-and-trust 連結，替換為目前 2025-11-25 的安全最佳實務頁面
- **03-GettingStarted/14-sampling/README.md**: 已將官方 sampling 文件連結更新至 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: 已更新現在時態的「目前 MCP 規格」參考，以及「其他資源」中的規格連結至 2025-11-25 (為求準確，保留了有關 SSE 棄用的歷史備註)

#### 根據目前 SDK 驗證範例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通過，沒有型別錯誤 — 現有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 已在隔離環境中驗證 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 已通過，並 `FastMCP.list_tools()` 正確傳回 `add` 及 `subtract` 工具
- 已確認所有範例的 `@modelcontextprotocol/sdk` 版本範圍 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 均可順利解析為目前的 `1.29.0` ，且沒有破壞性 API 變更

#### 相依項目固定版本對齊 (填補版本差距)

已更新過時的 SDK 固定版本，令每個範例均使用目前的 MCP 版本，並符合整個程式碼庫的慣例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 已將 `@modelcontextprotocol/sdk` 從 `^1.8.0` → `>=1.26.0` 更新，並將過時的 `"updated for MCP 2025-06-18"` 套件說明更新為 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 及 **lab4/code/github_mcp_server/pyproject.toml**: 已更新精確固定版本 `mcp==1.23.0` → `mcp>=1.26.0`；重新生成兩個 `uv.lock` 檔案 (`uv lock`) ，令鎖定檔解析至目前的 `mcp 1.27.2` 版本，並與清單保持同步

#### 課程內容差距分析 — 最新規格功能涵蓋範圍

已確認課程內容涵蓋 MCP 2025-11-25 引入的所有原語，並已/擴充，因此沒有遺漏內容：
- **Sampling**: 課程 03-GettingStarted/14-sampling 及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features 中記錄
- **Roots**: 已在 00-Introduction、01-CoreConcepts 及 05-AdvancedTopics/mcp-root-contexts 中記錄
- **Tasks (實驗性長時間執行操作)**: 已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features 中記錄
- <strong>工具註釋</strong> (`readOnlyHint` / `destructiveHint`)：已在 01-CoreConcepts 及 05-AdvancedTopics/mcp-protocol-features 中記錄

### 安全強化及相依項目漏洞修復

已全面檢查所有相依項目清單及範例原始碼，然後修復所有已回報的 npm 安全公告及一項程式碼層級問題。修復後， `npm audit` 報告顯示 <strong>零個漏洞</strong> 出現在每個已審核的目錄中。

#### npm 相依項目漏洞 (傳遞) — 已修復

已審核全部 15 個已提交的 `package-lock.json` 檔案。漏洞僅限於 MCP Inspector 開發工具、OpenAI 用戶端及 MCP SDK 引入的傳遞相依項目；現已全部修復，且範例並無因此損壞：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 及 **lab3/code/weather_mcp/inspector**: 已升級 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，從而清除了隨附的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 及 `ws` npm `overrides` 的修補版本，加入 npm `shell-quote@1.8.4` 以消除由 `concurrently`帶來的剩餘嚴重安全警示；並重新產生兩個鎖定檔 (現時有 0 個漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 已將傳遞依賴項更新至 `qs` (中等嚴重程度) 的修補版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 已將傳遞依賴項更新至 `hono` (中等嚴重程度) 的修補版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 已將傳遞依賴項更新至 `form-data` (高嚴重程度) 的修補版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 已產生缺少的 `package-lock.json` ，令專案可重現並可供審核 (0 個漏洞)

#### 程式碼層級安全修正 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` 自該 `open_in_vscode` 工具。先前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 會讓資料夾路徑中的 Shell 中繼字元被解讀為 `cmd.exe` (命令注入攻擊途徑)。現在會直接啟動已解析的 `Code.exe` ，並將資料夾作為引數傳入——不使用 Shell——功能相同而且安全

#### Python 依賴項審核

- 已使用 `pip-audit`. `05-AdvancedTopics` 及 `03-GettingStarted/samples/python` 審核所有 Python requirements 清單，並得出結果： <strong>沒有已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本範圍會解析至目前已修補的版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 標示了傳遞依賴項 **`werkzeug` 3.1.1** 項 `safe_join` Windows 裝置名稱阻斷服務安全警示—— `CVE-2025-66221`, `CVE-2026-21860`，以及 `CVE-2026-27199` (均已在 3.1.6 修正)。新增明確的安全性固定版本 `werkzeug>=3.1.6` ，確保會解析至已修補版本；並已驗證此限制可與 `chainlit` / `mcp` / `semantic-kernel` 堆疊順利解析

### 產品名稱品牌重塑

已更新所有課程內容，以反映 Microsoft 的產品品牌重塑：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社群連結
- **AGENTS.md**: 已更新 Discord 伺服器參照
- **README.md**: 已更新技術生態系統參照
- **study_guide.md**: 已更新案例研究參照
- **05-AdvancedTopics/README.md**: 已更新模組 5.13 的標題和描述
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章節標題和描述
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已全面更新模組標題和內容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉參照連結
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究參照
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 節標題、徽章和功能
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
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 參照和意見連結
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先決條件和擴充功能參照

---

## 2026 年 4 月 11 日

### 新增課程、文件修正及依賴項更新

#### 新增課程內容

**模組 05 - 進階主題**
- **課程 5.17：使用 MCP 進行對抗式多智能體推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：全新詳盡指南，涵蓋多智能體系統的對抗式辯論模式
  - Mermaid 架構圖：兩個智能體 → 共用 MCP 伺服器 → 辯論記錄 → 評審 → 判決
  - 共用 MCP 工具伺服器 (`web_search` + `run_python`) 以 Python 和 TypeScript 實作
  - 對立的系統提示 (支持 / 反對 / 評審) 並明確規定工具使用要求
  - 以 Python、TypeScript 和 C 編寫的辯論協調器# 負責管理回合及傳送論據
  - MCP `ClientSession` 讓協調器連接至實際工具呼叫的接線
  - 用途表格 (幻覺偵測、威脅建模、API 設計審查、事實核實、技術選型)
  - 安全考慮事項：沙盒執行、工具呼叫驗證、速率限制、審核記錄
  - 包含三個實用情境的結構化練習 (程式碼審查、架構決策、內容審核)

#### 文件修正

**模組 03 - 入門**
- **05-stdio-server/README.md**: 修正不完整的 TypeScript stdio 伺服器範例——補上缺少的傳輸實例化 (`new StdioServerTransport()`) 以及 `server.connect(transport)` 呼叫，使其與同一節中的 Python 和 .NET 範例一致
- **14-sampling/README.md**: 修正錯字——更正 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 課程更新

**主 README.md**
- 新增項目 5.17 (使用 MCP 進行對抗式多智能體推理) 至課程表，並直接連結至新課程

**05-AdvancedTopics/README.md**
- 在課程表中新增課程 5.17 一列

**study_guide.md**
- 在心智圖及進階主題的文字描述中，加入對抗式多智能體推理主題

#### 程式碼和安全修正

**模組 05 - 對抗式智能體 (`mcp-adversarial-agents`)**
- **安全修正 — 命令注入**: 已將 `execSync` Shell 插值替換為 `execFile` + `promisify` TypeScript 中的 `run_python` 工具，消除了命令注入攻擊面 (現在會將由 LLM 控制的程式碼作為字面 argv 元素傳入，不涉及 Shell)
- **MCP 工具迴圈接線**: 已更新 Python 辯論協調器，改用 `AsyncAnthropic` 用戶端 (取代會阻塞的同步呼叫 `Anthropic`)，並將即時 `ClientSession` 直接傳入每個智能體回合，透過 `session.list_tools()` 在每個回合擷取工具定義，並透過 `tool_use` 區塊派發 `session.call_tool()` ，持續迴圈直至模型輸出最終文字回應

#### 依賴項更新

- 已升級 `hono` 至 4.12.12，套用至多個套件 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升級 `@hono/node-server` TypeScript 套件由 1.19.11 升級至 1.19.13
- 已升級 `cryptography` Python 套件由 46.0.5 升級至 46.0.7 (10-StreamliningAIWorkflows 的 lab 3 和 lab 4)
- 已升級 `lodash` 10-StreamliningAIWorkflows inspector 中的版本由 4.17.23 升級至 4.18.1

#### 翻譯

- 已同步 48 種以上語言的翻譯，以配合最新來源變更 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全儲存庫驗證及導覽改善

#### 新增課程內容

**模組 03 - 入門**
- **12-mcp-hosts/README.md**: 全新詳盡指南，介紹如何設定 MCP 主機
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 設定範例
  - 適用於所有主要主機的 JSON 設定範本
  - 傳輸類型比較表 (stdio、SSE/HTTP、WebSocket)
  - 常見連線問題的疑難排解
  - 主機設定的安全最佳做法

- **13-mcp-inspector/README.md**: MCP Inspector 全新除錯指南
  - 安裝方法 (npx、全域 npm、從原始碼安裝)
  - 透過 stdio 和 HTTP 連線至伺服器/SSE
  - 測試工具、資源及提示的工作流程
  - VS Code 與 MCP Inspector 整合
  - 常見除錯情境及解決方法

**模組 04 - 實作**
- **pagination/README.md**: 全新分頁實作指南
  - Python、TypeScript、Java 的游標式分頁模式
  - 用戶端分頁處理
  - 游標設計策略 (不透明與結構化)
  - 效能最佳化建議

**模組 05 - 進階主題**
- **mcp-protocol-features/README.md**: 深入介紹全新通訊協定功能
  - 進度通知實作
  - 請求取消模式
  - 採用 URI 模式的資源範本
  - 伺服器生命週期管理
  - 記錄層級控制
  - 使用 JSON-RPC 代碼的錯誤處理模式

#### 導覽修正 (已更新 24 個以上檔案)

**主要模組 README**
 現在會連結至第一課及下一個模組

**02-Security 子檔案**
- 全部 5 份補充安全文件現已加入「下一步」導覽：

**09-CaseStudy 檔案**
- 所有案例研究檔案現已加入順序導覽：

**10-StreamliningAI Labs**
已在模組 10 概覽及模組 11 加入「下一步」章節

#### 程式碼和內容修正

**SDK 和依賴項更新**
修正空白的 openai 版本，將其設為 `^4.95.0`
已將 SDK 由 `^1.8.0` 更新至 `>=1.26.0`
已將 mcp 版本固定至 `>=1.26.0`

<strong>程式碼修正</strong>
修正無效的模型 `gpt-4o-mini` 並更新至 `gpt-4.1-mini`

<strong>內容修正</strong>
修正失效連結 `READMEmd` → `README.md`，修正課程標題 `Module 1-3` → `Module 0-3`，修正區分大小寫的路徑
移除重複且內容損壞的案例研究 5 內容

<strong>改善初學者指引</strong>
為初學者加入適當的引言、學習目標及先決條件

#### 課程更新

**主 README.md**
- 新增項目 3.12 (MCP 主機), 3.13 (MCP Inspector), 4.1 (分頁), 5.16 (通訊協定功能) 至課程表

**模組 README**
在課程清單中新增課程 12 和 13
新增實用指南一節，並加入分頁連結
新增課程 5.15 (自訂傳輸) 和 5.16 (通訊協定功能)

**study_guide.md**
- 已更新心智圖，加入所有新主題：MCP 主機設定、MCP Inspector、分頁策略、通訊協定功能深入介紹

## 2026 年 1 月 28 日

### MCP 規格 2025-11-25 合規審查

#### 核心概念強化 (01-CoreConcepts/)
- **全新用戶端原語 - Roots**: 新增有關 Roots 用戶端原語的詳盡文件，讓伺服器能了解檔案系統邊界及存取權限
- <strong>工具註解</strong>: 新增有關工具行為註解的文件 (`readOnlyHint`, `destructiveHint`) 以便更好地決定工具執行方式
- **Sampling 中的工具呼叫**: 已更新 Sampling 文件，加入 `tools` 和 `toolChoice` 參數，以便在 Sampling 請求期間由模型驅動工具呼叫
- **URL 模式引導**: 新增有關以 URL 為本的引導功能的文件，供伺服器發起外部網絡互動使用
- **工作 (實驗性)**: 新增章節，介紹實驗性 Tasks 功能，涵蓋用於持久執行的包裝器及延後擷取結果
- <strong>圖示支援</strong>: 註明工具、資源、資源範本及提示現在可加入圖示作為額外中繼資料

#### 文件更新
- **README.md**: 新增 MCP Specification 2025-11-25 版本參照及按日期編號版本的說明
- **study_guide.md**: 更新課程地圖，在核心概念章節加入 Tasks 和 Tool Annotations；更新文件時間戳記

#### 規格符合性驗證
- <strong>通訊協定版本</strong>: 確認所有文件中的參照均指向現行 MCP Specification 2025-11-25
- <strong>架構一致性</strong>: 確認雙層架構 (資料層 + 傳輸層) 文件準確性
- <strong>基本元素文件</strong>: 驗證伺服器基本元素 (資源、提示、工具) 及用戶端基本元素 (抽樣、引導、記錄、根目錄)
- <strong>傳輸機制</strong>: 確認 STDIO 和 Streamable HTTP 傳輸文件準確無誤
- <strong>安全指引</strong>: 確認內容符合現行 MCP Security Best Practices 文件

#### 已記錄的 MCP 2025-11-25 主要功能
- **OpenID Connect 探索**: 透過 OIDC 探索驗證伺服器
- **OAuth 用戶端 ID 中繼資料文件**: 建議的用戶端註冊機制
- **JSON Schema 2020-12**: MCP 結構描述定義的預設方言
- **SDK 分級系統**: 正式制定 SDK 功能支援及維護要求
- <strong>管治架構</strong>: 正式納入 MCP 管治架構中的工作組及興趣組

### 安全文件重大更新 (02-Security/)

#### MCP Security Summit 工作坊 (Sherpa) 整合
- <strong>新增實作培訓資源</strong>: 新增全面整合內容，涵蓋 [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) 遍及所有安全文件
- <strong>探險路線涵蓋範圍</strong>: 記錄從大本營到峰頂的完整營地之間進程
- **OWASP 一致性**: 所有安全指引現均對應 OWASP MCP Azure Security Guide 中的風險

#### 整合 OWASP MCP Top 10
- <strong>新章節</strong>: 在主要 Security README 中新增 OWASP MCP Top 10 安全風險表及 Azure 緩解措施
- <strong>以風險為本的文件</strong>: 更新 mcp-security-controls-2025.md，為每個安全範疇加入 OWASP MCP 風險參照
- <strong>參考架構</strong>: 連結至 OWASP MCP Azure Security Guide 參考架構及實作模式

#### 已更新的安全檔案
- **README.md**: 新增 Sherpa 工作坊概覽、探險路線表、OWASP MCP Top 10 風險摘要及實作培訓章節
- **mcp-security-controls-2025.md**: 將標題更新至 2026 年 2 月，並新增 OWASP 風險參照 (MCP01-MCP08)，修正規格版本不一致問題
- **mcp-security-best-practices-2025.md**: 新增 Sherpa 和 OWASP 資源章節，並更新時間戳記
- **mcp-best-practices.md**: 新增包含 Sherpa 和 OWASP 連結的實作培訓章節
- **azure-content-safety-implementation.md**: 新增 OWASP MCP06 參照、Sherpa 營地 3 一致性內容及額外資源章節

#### 新增資源連結
- [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 個別 OWASP MCP 風險頁面 (MCP01-MCP10)

### 全課程與 MCP Specification 2025-11-25 保持一致

#### 模組 03 - 開始使用
- **SDK 文件**: 將 Go SDK 加入官方 SDK 清單；更新所有 SDK 參照，以符合 MCP Specification 2025-11-25
- <strong>傳輸說明</strong>: 更新 STDIO 和 HTTP Streaming 傳輸說明，並明確標示規格參照

#### 模組 04 - 實作應用
- **SDK 更新**: 新增 Go SDK；更新 SDK 清單並加入規格版本參照
- <strong>授權規格</strong>: 將 MCP Authorization 規格連結更新至現行 2025-11-25 版本

#### 模組 05 - 進階主題
- <strong>新功能</strong>: 新增有關 MCP Specification 2025-11-25 新功能的說明 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊連結

#### 模組 06 - 社群貢獻
- **SDK 清單**: 新增 Swift 和 Rust SDK；將規格連結更新至 2025-11-25
- <strong>規格參照</strong>: 將 MCP Specification 連結更新至直接連往規格的網址

#### 模組 07 - 早期採用經驗
- <strong>資源更新</strong>: 在其他資源中新增 MCP Specification 2025-11-25 連結及 OWASP MCP Top 10

#### 模組 08 - 最佳實務
- <strong>規格版本</strong>: 將 MCP Specification 參照更新至 2025-11-25
- <strong>安全資源</strong>: 在其他參考資料中新增 OWASP MCP Top 10 和 Sherpa 工作坊

#### 模組 10 - 精簡 AI 工作流程
- <strong>徽章更新</strong>: 將 MCP 版本徽章由 SDK 版本改為 (1.9.3) 規格版本 (2025-11-25)
- <strong>資源連結</strong>: 更新 MCP Specification 連結；新增 OWASP MCP Top 10

#### 模組 11 - MCP 伺服器實作實驗室
- <strong>規格參照</strong>: 將 MCP Specification 連結更新至 2025-11-25 版本
- <strong>安全資源</strong>: 將 OWASP MCP Top 10 加入官方資源

## 2025 年 12 月 18 日

### 安全文件更新 - MCP Specification 2025-11-25

#### MCP 安全最佳實務 (02-Security/mcp-best-practices.md) - 規格版本更新
- <strong>通訊協定版本更新</strong>: 更新至參照最新 MCP Specification 2025-11-25 (於 2025 年 11 月 25 日發布)
  - 將所有規格版本參照由 2025-06-18 更新至 2025-11-25
  - 將文件日期參照由 2025 年 8 月 18 日更新至 2025 年 12 月 18 日
  - 確認所有規格網址均指向現行文件
- <strong>內容驗證</strong>: 根據最新標準全面驗證安全最佳實務
  - **Microsoft 安全性解決方案**: 確認 Prompt Shields 的現行術語及連結 (之前稱為「越獄風險偵測」)、Azure Content Safety、Microsoft Entra ID 及 Azure Key Vault
  - **OAuth 2.1 安全性**: 確認內容符合最新 OAuth 安全最佳實務
  - **OWASP 標準**: 驗證 OWASP Top 10 for LLMs 參照仍然有效
  - **Azure 服務**: 確認所有 Microsoft Azure 文件連結及最佳實務
- <strong>標準一致性</strong>: 確認所有參照的安全標準均為現行版本
  - NIST AI 風險管理框架
  - ISO 27001:2022
  - OAuth 2.1 安全最佳實務
  - Azure 安全及合規框架
- <strong>實作資源</strong>: 驗證所有實作指南連結及資源
  - Azure API Management 驗證模式
  - Microsoft Entra ID 整合指南
  - Azure Key Vault 機密管理
  - DevSecOps 管道及監察解決方案

### 文件品質保證
- <strong>規格符合性</strong>: 確保所有強制性 MCP 安全要求 (必須/不得) 符合最新規格
- <strong>資源時效性</strong>: 確認所有連往 Microsoft 文件、安全標準及實作指南的外部連結
- <strong>最佳實務涵蓋範圍</strong>: 確認全面涵蓋驗證、授權、AI 特有威脅、供應鏈安全及企業模式

## 2025 年 10 月 6 日

### 擴展開始使用章節 – 進階伺服器用法及簡易驗證

#### 進階伺服器用法 (03-GettingStarted/10-advanced)
- <strong>新增章節</strong>: 新增全面指南，介紹 MCP 伺服器的進階用法，涵蓋一般及低階伺服器架構。
  - <strong>一般伺服器與低階伺服器</strong>: 詳細比較兩種方法，並提供 Python 和 TypeScript 程式碼範例。
  - <strong>以處理常式為本的設計</strong>: 說明以處理常式為本的工具/資源/和提示管理方式，適用於可擴展而靈活的伺服器實作。
  - <strong>實用模式</strong>: 說明低階伺服器模式在進階功能及架構中適用的真實情境。

#### 簡易驗證 (03-GettingStarted/11-simple-auth)
- <strong>新增章節</strong>: 逐步介紹如何在 MCP 伺服器中實作簡易驗證。
  - <strong>驗證概念</strong>: 清楚解釋驗證與授權的分別，以及憑證處理方式。
  - <strong>基本驗證實作</strong>: 以中介軟件為本的 Python 驗證模式，使用 (Starlette) 及 TypeScript，使用 (Express)並附有程式碼範例。
  - <strong>邁向進階安全性</strong>: 指引如何從簡易驗證開始，逐步進階至 OAuth 2.1 和 RBAC，並參照進階安全模組。

這些新增內容提供實用的動手指引，協助建置更穩健、安全而靈活的 MCP 伺服器實作，並連繫基礎概念與進階的正式環境模式。

## 2025 年 9 月 29 日

### MCP 伺服器資料庫整合實驗室 - 全面的實作學習路徑

#### 11-MCPServerHandsOnLabs - 全新完整資料庫整合課程
- **完整的 13 個實驗學習路徑**: 新增全面的實作課程，教授如何建置整合 PostgreSQL 資料庫、可供正式環境使用的 MCP 伺服器
  - <strong>真實應用實作</strong>: 以 Zava Retail 分析用例示範企業級模式
  - <strong>循序漸進的學習安排</strong>:
    - **實驗 00-03：基礎** - 簡介、核心架構、安全性及多租戶、環境設定
    - **實驗 04-06：建置 MCP 伺服器** - 資料庫設計及結構描述、MCP 伺服器實作、工具開發  
    - **實驗 07-09：進階功能** - 語意搜尋整合、測試及偵錯、VS Code 整合
    - **實驗 10-12：正式環境及最佳實務** - 部署策略、監察及可觀測性、最佳實務及最佳化
  - <strong>企業級技術</strong>: FastMCP 框架、採用 pgvector 的 PostgreSQL、Azure OpenAI 嵌入向量、Azure Container Apps、Application Insights
  - <strong>進階功能</strong>: 資料列層級安全性 (RLS)、語意搜尋、多租戶資料存取、向量嵌入、即時監察

#### 術語標準化 - 將模組改稱實驗
- <strong>全面更新文件</strong>: 有系統地更新 11-MCPServerHandsOnLabs 中的所有 README 檔案，將「模組」術語改為「實驗」
  - <strong>章節標題</strong>: 在全部 13 個實驗中，將「本模組涵蓋內容」更新為「本實驗涵蓋內容」
  - <strong>內容描述</strong>: 在整份文件中將「本模組提供……」改為「本實驗提供……」
  - <strong>學習目標</strong>: 將「完成本模組後……」更新為「完成本實驗後……」 
  - <strong>導覽連結</strong>: 在交叉參照及導覽中，將所有「模組 XX：」改為「實驗 XX：」
  - <strong>完成進度追蹤</strong>: 將「完成本模組後……」更新為「完成本實驗後……」
  - <strong>保留技術參照</strong>: 保留設定檔中的 Python 模組參照 (例如 `"module": "mcp_server.main"`)

#### 強化學習指南 (study_guide.md)
- <strong>課程視覺地圖</strong>: 新增「11. 資料庫整合實驗室」章節，並以視覺方式全面展示實驗架構
- <strong>儲存庫結構</strong>: 將主要章節由十個增至十一個，並詳細介紹 11-MCPServerHandsOnLabs
- <strong>學習路徑指引</strong>: 加強導覽指示，涵蓋 00-11 節
- <strong>技術涵蓋範圍</strong>: 新增 FastMCP、PostgreSQL 及 Azure 服務整合詳情
- <strong>學習成果</strong>: 著重可供正式環境使用的伺服器開發、資料庫整合模式及企業安全性

#### 強化主要 README 結構
- <strong>以實驗為本的術語</strong>: 更新 11-MCPServerHandsOnLabs 中的主要 README.md，統一採用「實驗」架構
- <strong>學習路徑編排</strong>: 清楚循序漸進，從基礎概念到進階實作，再到正式環境部署
- <strong>聚焦真實應用</strong>: 著重以企業級模式及技術進行實用的動手學習

### 改善文件品質及一致性
- <strong>強調動手學習</strong>: 在整份文件中加強以實驗為本的實作方式
- <strong>聚焦企業模式</strong>: 強調可供正式環境使用的實作及企業安全考量
- <strong>技術整合</strong>: 全面涵蓋新式 Azure 服務及 AI 整合模式
- <strong>學習進程</strong>: 從基礎概念到正式環境部署的清晰、有條理路徑

## 2025 年 9 月 26 日

### 強化案例研究 - 整合 GitHub MCP Registry

#### 案例研究 (09-CaseStudy/) - 聚焦生態系統發展
- **README.md**: 大幅擴充，全面介紹 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增全面案例研究，探討 GitHub 於 2025 年 9 月推出 MCP Registry
    - <strong>問題分析</strong>: 詳細探討 MCP 伺服器探索及部署零散所帶來的挑戰
    - <strong>解決方案架構</strong>: GitHub 的集中式登錄檔方案，支援一鍵安裝 VS Code
    - <strong>業務影響</strong>: 開發人員入職及生產力方面的可衡量改善
    - <strong>策略價值</strong>: 聚焦模組化代理程式部署及跨工具互通性
    - <strong>生態系統發展</strong>: 定位為代理式整合的基礎平台
  - <strong>強化案例研究結構</strong>: 以一致格式及全面描述更新全部七個案例研究
    - Azure AI 旅遊代理程式：著重多代理程式協調
    - Azure DevOps 整合：聚焦工作流程自動化
    - 即時文件擷取：Python 主控台用戶端實作
    - 互動式學習計劃產生器：Chainlit 對話式網頁應用程式
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>全面總結</strong>: 重寫總結部分，重點介紹涵蓋多個 MCP 實作範疇的七個案例研究
    - 企業整合、多代理協調、開發者生產力
    - 生態系統發展、教育應用分類
    - 深入剖析架構模式、實作策略及最佳做法
    - 強調 MCP 是成熟、適用於正式環境的協定

#### 學習指南更新 (study_guide.md)
- <strong>課程視覺化地圖</strong>: 更新心智圖，在案例研究部分加入 GitHub MCP Registry
- <strong>案例研究說明</strong>: 由一般描述提升為七個全面案例研究的詳細分類
- <strong>儲存庫結構</strong>: 更新第 10 節，反映全面的案例研究涵蓋範圍及具體實作細節
- <strong>變更記錄整合</strong>: 新增 2025 年 9 月 26 日的記錄，說明加入 GitHub MCP Registry 及強化案例研究
- <strong>日期更新</strong>: 更新頁尾時間戳記，以反映最新修訂 (2025 年 9 月 26 日)

### 文件品質改進
- <strong>一致性提升</strong>: 統一全部七個範例的案例研究格式及結構
- <strong>全面涵蓋</strong>: 案例研究現已涵蓋企業、開發者生產力及生態系統發展情境
- <strong>策略定位</strong>: 加強以 MCP 作為部署智能代理系統基礎平台的定位
- <strong>資源整合</strong>: 更新其他資源，加入 GitHub MCP Registry 連結

## 2025 年 9 月 15 日

### 進階主題擴展 - 自訂傳輸與上下文工程

#### MCP 自訂傳輸 (05-AdvancedTopics/mcp-transport/) - 全新進階實作指南
- **README.md**: 自訂 MCP 傳輸機制的完整實作指南
  - **Azure Event Grid 傳輸**: 全面的無伺服器事件驅動傳輸實作
    - C#、TypeScript 及 Python 範例，並整合 Azure Functions
    - 適用於可擴展 MCP 解決方案的事件驅動架構模式
    - Webhook 接收器及推送式訊息處理
  - **Azure Event Hubs 傳輸**: 高吞吐量串流傳輸實作
    - 適用於低延遲情境的即時串流功能
    - 分區策略及檢查點管理
    - 訊息批次處理及效能最佳化
  - <strong>企業整合模式</strong>: 適用於正式環境的架構範例
    - 透過多個 Azure Functions 分散式處理 MCP
    - 結合多種傳輸類型的混合式傳輸架構
    - 訊息持久性、可靠性及錯誤處理策略
  - <strong>安全性與監察</strong>: Azure Key Vault 整合及可觀測性模式
    - 受管理的身分識別驗證及最低權限存取
    - Application Insights 遙測及效能監察
    - 斷路器及容錯模式
  - <strong>測試框架</strong>: 自訂傳輸的全面測試策略
    - 使用測試替身及模擬框架進行單元測試
    - 使用 Azure Test Containers 進行整合測試
    - 效能及負載測試注意事項

#### 上下文工程 (05-AdvancedTopics/mcp-contextengineering/) - 新興 AI 領域
- **README.md**: 全面探討作為新興領域的上下文工程
  - <strong>核心原則</strong>: 完整的上下文共享、動作決策認知及上下文視窗管理
  - **與 MCP 協定的配合**: MCP 設計如何應對上下文工程挑戰
    - 上下文視窗限制及漸進式載入策略
    - 相關性判定及動態上下文擷取
    - 多模態上下文處理及安全考量
  - <strong>實作方式</strong>: 單執行緒與多代理架構
    - 上下文分塊及優先次序安排技巧
    - 漸進式上下文載入及壓縮策略
    - 分層上下文方法及擷取最佳化
  - <strong>評估框架</strong>: 評估上下文成效的新興指標
    - 輸入效率、效能、品質及用戶體驗考量
    - 上下文最佳化的實驗方法
    - 故障分析及改進方法

#### 課程導覽更新 (README.md)
- <strong>強化模組結構</strong>: 更新課程表，加入新的進階主題
  - 加入上下文工程 (5.14) 及自訂傳輸 (5.15) 項目
  - 所有模組均採用一致的格式及導覽連結
  - 更新描述，以反映目前內容範圍

### 目錄結構改進
- <strong>命名標準化</strong>: 將「mcp transport」重新命名為「mcp-transport」，與其他進階主題資料夾保持一致
- <strong>內容整理</strong>: 所有 05-AdvancedTopics 資料夾現均採用一致的命名模式 (mcp-[topic])

### 文件品質提升
- **符合 MCP 規格**: 所有新內容均參照現行 MCP Specification 2025-06-18
- <strong>多語言範例</strong>: 全面的程式碼範例，涵蓋 C#、TypeScript 及 Python
- <strong>聚焦企業應用</strong>: 全面採用適用於正式環境的模式及 Azure 雲端整合
- <strong>視覺化文件</strong>: 使用 Mermaid 圖表呈現架構及流程

## 2025 年 8 月 18 日

### 全面更新文件 - MCP 2025-06-18 標準

#### MCP 安全最佳做法 (02-Security/) - 全面現代化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面重寫，符合 MCP Specification 2025-06-18
  - <strong>強制要求</strong>: 加入官方規格中明確列出的 MUST/及 MUST NOT 要求，並以清晰的視覺標示呈現
  - **12 項核心安全做法**: 由 15 項清單重新整理為全面的安全範疇
    - 權杖安全與驗證，並整合外部身分識別提供者
    - 工作階段管理與傳輸安全，並加入加密要求
    - AI 專屬威脅防護，並整合 Microsoft Prompt Shields
    - 存取控制與權限，遵循最低權限原則
    - 內容安全與監察，並整合 Azure Content Safety
    - 供應鏈安全及全面的元件驗證
    - OAuth 安全與混淆代理人防範，採用 PKCE 實作
    - 事件回應與復原，並具備自動化功能
    - 合規與管治，配合監管要求
    - 進階安全控制及零信任架構
    - 全面整合 Microsoft 安全生態系統解決方案
    - 透過適應性做法持續提升安全性
  - **Microsoft 安全解決方案**: 加強 Prompt Shields、Azure Content Safety、Entra ID 及 GitHub Advanced Security 的整合指引
  - <strong>實作資源</strong>: 按官方 MCP 文件、Microsoft 安全解決方案、安全標準及實作指南分類的全面資源連結

#### 進階安全控制 (02-Security/) - 企業級實作
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改版，加入企業級安全框架
  - **9 個全面安全範疇**: 由基本控制措施擴展為詳細的企業級框架
    - 進階驗證與授權，並整合 Microsoft Entra ID
    - 權杖安全與防止權杖直通控制，並提供全面驗證
    - 工作階段安全控制及劫持防範
    - AI 專屬安全控制，防範提示注入及工具投毒
    - 防範混淆代理人攻擊，並確保 OAuth Proxy 安全
    - 工具執行安全，採用沙箱及隔離措施
    - 供應鏈安全控制及相依性驗證
    - 監察與偵測控制，並整合 SIEM
    - 事件回應與復原，並具備自動化功能
  - <strong>實作範例</strong>: 新增詳細的 YAML 組態區塊及程式碼範例
  - **Microsoft 解決方案整合**: 全面涵蓋 Azure 安全服務、GitHub Advanced Security 及企業身分識別管理

#### 進階主題安全性 (05-AdvancedTopics/mcp-security/) - 適用於正式環境的實作
- **README.md**: 全面重寫，提供企業安全實作內容
  - <strong>符合現行規格</strong>: 更新至 MCP Specification 2025-06-18，並納入強制安全要求
  - <strong>強化驗證</strong>: 整合 Microsoft Entra ID，並提供全面的 .NET 及 Java Spring Security 範例
  - **AI 安全整合**: 實作 Microsoft Prompt Shields 及 Azure Content Safety，並提供詳細 Python 範例
  - <strong>進階威脅緩解</strong>: 以下項目的全面實作範例
    - 透過 PKCE 及用戶同意驗證防範混淆代理人攻擊
    - 透過受眾驗證及安全權杖管理防止權杖直通
    - 透過加密繫結及行為分析防止工作階段劫持
  - <strong>企業安全整合</strong>: Azure Application Insights 監察、威脅偵測管道及供應鏈安全
  - <strong>實作檢查清單</strong>: 清楚區分強制與建議安全控制措施，並說明 Microsoft 安全生態系統的優勢

### 文件品質與標準一致性
- <strong>規格參考</strong>: 更新所有參考資料，指向現行 MCP Specification 2025-06-18
- **Microsoft 安全生態系統**: 全面加強所有安全文件中的整合指引
- <strong>實務實作</strong>: 新增 .NET、Java 及 Python 的詳細程式碼範例，並採用企業級模式
- <strong>資源整理</strong>: 全面分類官方文件、安全標準及實作指南
- <strong>視覺標示</strong>: 清楚標示強制要求與建議做法


#### 核心概念 (01-CoreConcepts/) - 全面現代化
- <strong>協定版本更新</strong>: 更新內容，參照現行 MCP Specification 2025-06-18，並採用以日期為基礎的版本編號 (YYYY-MM-DD 格式)
- <strong>架構修訂</strong>: 加強 Host、Client 及 Server 的描述，以反映現行 MCP 架構模式
  - 清楚界定 Host 為協調多個 MCP Client 連線的 AI 應用程式
  - 將 Client 描述為維持與 Server 一對一關係的協定連接器
  - 補充 Server 的本機與遠端部署情境
- <strong>原語重整</strong>: 全面改寫 Server 及 Client 原語
  - Server 原語：Resources (資料來源)、Prompts (範本)、Tools (可執行函式) ，並提供詳細說明及範例
  - Client 原語：Sampling (LLM 生成結果)、Elicitation (用戶輸入)、Logging (偵錯/監察)
  - 更新內容，納入現行的探索 (`*/list`)、擷取 (`*/get`)及執行 (`*/call`) 方法模式
- <strong>協定架構</strong>: 引入雙層架構模型
  - 資料層：以 JSON-RPC 2.0 為基礎，並具備生命週期管理及原語
  - 傳輸層：STDIO (本機) 及採用 SSE 的 Streamable HTTP (遠端) 傳輸機制
- <strong>安全框架</strong>: 全面的安全原則，包括明確的用戶同意、資料私隱保障、工具執行安全及傳輸層安全
- <strong>通訊模式</strong>: 更新協定訊息，展示初始化、探索、執行及通知流程
- <strong>程式碼範例</strong>: 更新多語言範例 (.NET、Java、Python、JavaScript) 以反映現行 MCP SDK 模式

#### 安全性 (02-Security/) - 全面安全性改版  
- <strong>標準一致性</strong>: 全面符合 MCP Specification 2025-06-18 的安全要求
- <strong>驗證演進</strong>: 記錄由自訂 OAuth Server 演進至委派予外部身分識別提供者的歷程 (Microsoft Entra ID)
- **AI 專屬威脅分析**: 加強涵蓋現代 AI 攻擊手法
  - 提供附有真實案例的詳細提示注入攻擊情境
  - 工具投毒機制及「rug pull」攻擊模式
  - 上下文視窗投毒及模型混淆攻擊
- **Microsoft AI 安全解決方案**: 全面涵蓋 Microsoft 安全生態系統
  - AI Prompt Shields 的進階偵測、重點標示及分隔符技巧
  - Azure Content Safety 整合模式
  - 使用 GitHub Advanced Security 保護供應鏈
- <strong>進階威脅緩解</strong>: 以下項目的詳細安全控制措施
  - MCP 專屬攻擊情境及加密工作階段 ID 要求，以防止工作階段劫持
  - MCP Proxy 情境中的混淆代理人問題及明確同意要求
  - 權杖直通漏洞及強制驗證控制措施
- <strong>供應鏈安全</strong>: 擴大 AI 供應鏈涵蓋範圍，包括基礎模型、嵌入服務、上下文提供者及第三方 API
- <strong>基礎安全性</strong>: 加強與企業安全模式的整合，包括零信任架構及 Microsoft 安全生態系統
- <strong>資源整理</strong>: 按類型分類的全面資源連結 (官方文件、標準、研究、Microsoft 解決方案、實作指南)

### 文件品質改進
- <strong>結構化學習目標</strong>: 加強學習目標，訂明具體且可執行的成果 
- <strong>交叉參照</strong>: 新增相關安全及核心概念主題之間的連結
- <strong>最新資訊</strong>: 更新所有日期參考資料及規格連結，以符合現行標準
- <strong>實作指引</strong>: 在兩個章節中加入具體且可執行的實作指引

## 2025 年 7 月 16 日

### README 及導覽改進
- 全面重新設計 README.md 中的課程導覽
- 以更易於使用的表格格式取代 `<details>` 標籤
- 在新的「alternative_layouts」資料夾中建立替代版面選項
- 新增卡片式、分頁式及手風琴式導覽範例
- 更新儲存庫結構部分，納入所有最新檔案
- 改進「如何使用本課程」部分，提供清晰建議
- 更新 MCP 規格連結，指向正確網址
- 加入上下文工程部分 (5.14) 至課程結構

### 學習指南更新
- 全面修訂學習指南，使其符合目前儲存庫結構
- 新增 MCP Client 與 Tools 及熱門 MCP Server 的章節
- 更新課程視覺化地圖，準確呈現所有主題
- 加強進階主題的描述，涵蓋所有專門範疇
- 更新案例研究部分，以反映實際範例
- 新增這份全面的變更記錄

### 社群貢獻 (06-CommunityContributions/)
- 新增有關圖像生成 MCP Server 的詳細資訊
- 新增使用 Claude in VSCode 的全面章節
- 新增 Cline 終端機 Client 的設定及使用說明
- 更新 MCP Client 部分，納入所有熱門 Client 選項
- 改進貢獻範例，採用更準確的程式碼範例

### 進階主題 (05-AdvancedTopics/)
- 整理所有專門主題資料夾，統一命名方式
- 新增上下文工程教材及範例
- 新增 Foundry Agent 整合文件
- 加強 Entra ID 安全性整合文件

## 2025 年 6 月 11 日

### 初始建立
- 發佈 MCP for Beginners 課程的首個版本
- 建立全部 10 個主要章節的基本架構
- 加入 Visual Curriculum Map，方便瀏覽
- 加入以多種程式語言編寫的初始範例專案

### 快速入門 (03-GettingStarted/)
- 建立首批伺服器實作範例
- 加入用戶端開發指引
- 加入 LLM 用戶端整合指示
- 加入 VS Code 整合文件
- 實作伺服器傳送事件 (SSE) 伺服器範例

### 核心概念 (01-CoreConcepts/)
- 詳細解釋用戶端—伺服器架構
- 建立有關主要協定元件的文件
- 記錄 MCP 中的訊息模式

## 2025 年 5 月 23 日

### 儲存庫結構
- 以基本資料夾結構初始化儲存庫
- 為各個主要章節建立 README 檔案
- 設定翻譯基礎架構
- 加入圖片素材和示意圖

### 文件
- 建立概述課程內容的初始 README.md
- 新增 CODE_OF_CONDUCT.md 及 SECURITY.md
- 建立 SUPPORT.md，提供尋求協助的指引
- 建立初步的學習指南架構

## 2025 年 4 月 15 日

### 規劃與框架
- 初步規劃 MCP for Beginners 課程
- 訂定學習目標和目標受眾
- 規劃課程的 10 個章節架構
- 為範例和個案研究制定概念框架
- 為主要概念建立初始原型範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->