<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP 課程補救報告

## 結論與範圍

**狀態已於 2026 年 12 月 3 日更新，根據 `main` 的
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** 下文所述的遷移 PR
(#1277 至 #1302) 以及新手流程 PR (#1318 至 #1332) 均已
合併至 `main`；核對此狀態時沒有其他 PR 尚未處理。第一方
範例以 MCP `2026-07-28`為目標，並為以下
範圍提供原生離線執行證據。這 **並非安全審查許可，也不代表已認證每個
SDK、部署、外部整合或文件程式碼片段**.

原始審核由 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`開始。
合併的來源驗證修訂版本為
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`。以下各模組的證據
均根據這些合併前修訂版本記錄，屬於 <strong>歷史資料</strong>; 目前的
託管證據請參閱 [CI、更新覆蓋範圍及
重現](#ci-update-coverage-and-reproduction)。本報告取代已註明日期的
歷史審核中有關遷移狀態的說法 [；本報告](AUDIT_REPORT.md)不會改寫該審核的原始結果。
。

模組 **00 至 12** 均已涵蓋。已產生的 `translations/` 及
`translated_images/` 既沒有編輯，也沒有計作第一方程式。
原始的已驗證安全匯出資料、完整警示登記冊、來源安全
證據及詳細指令記錄，仍保存在受限制的工作階段檔案中，而非
此公開儲存庫內。

## 官方基準

官方版本/規格來源已於 2026 年 12 月 2 至 3 日核對。
完整的規格版本歷史中沒有更新的穩定修訂版本或
更新的 RC。較舊的 `2026-07-28-RC` 並非最終修訂版本。

| 元件                            | 觀察到的目標                                          | 官方證據                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`，最終版本                                      | [規格][spec], [版本][spec-release], [變更記錄][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [版本][python-release]                                                                  |
| TypeScript SDK                       | 模組化用戶端/伺服器/核心 `2.4.0`；Node 配接器 `2.1.2` | [版本][typescript-release]                                                              |
| 舊版單體式 TypeScript 套件 | `@modelcontextprotocol/sdk` 版本 `1.32.2`             | [版本][legacy-typescript-release]；並非單體式 SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [版本][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [版本][rust-release]                                                                    |
| Go                                   | 不適用                                           | 範圍內沒有受追蹤的 Go 原始碼或 `go.mod` 。                                                  |
| MCP Inspector                        | 官方來源版本 `2.17.0`                         | [版本][inspector-release]；執行來源程式碼，不代表成功安裝 npm 成品 |
| 安全 / 授權             | 修訂版本 `2026-07-28`                                    | [安全指引][security-spec], [授權][authorization-spec]                    |

經測試的工具鏈包括 Node `26.14.0`、CPython `3.13.17`、.NET SDK `10.0.404` /
執行階段 `10.0.15`、Temurin `25.0.5.1+2`、Maven `3.9.16`及 Rust `1.100.1`.
這些是 <strong>經測試的版本</strong>, ，並不代表每個已聲明的最低執行階段
均可運作。工具和環境均彼此隔離；沒有更改全域執行階段、憑證、
安全設定或憑證驗證。

## 歷史安全警示快照及本機適用性

> **歷史快照，並非目前警示狀態.** 本節所有資料
> 均於 2026 年 12 月 3 日約 02:00 至 02:32 UTC 收集，當時
> 遷移 PR 尚未合併。本報告沒有重新查詢目前的警示狀態，亦不會在此
> 作出相關聲稱。已合併的變更並不能證明任何
> GitHub 警示已關閉。獲授權的維護者應檢查 Security
> 分頁並重新執行分頁查詢 (請參閱 [尚待操作人員處理的
> 工作](#documentation-and-remaining-operator-work)).

於 **2026 年 12 月 3 日約 02:00
UTC<strong>, 進行的最後一次分頁 API 收集， </strong>最初傳回的記錄 ID 數目與原始收集相同，為 185 個** 。
所有頁面均已收集。重要的是，以
`state=open` 查詢的端點 **包含一筆已於 10 月 23 日標記為已修復的記錄**. 。
獨立重複查詢確認了此差異。按實際記錄
狀態計算後，結果為 **184 個未解決警示**, 而非 185 個。歷史匯出資料已保留，
沒有暗中刪除已修復的記錄。於 **02:32 UTC**
進行的最後一次查詢 **傳回 182 筆未解決記錄，以及該筆已修復的記錄**. 。直接個別讀取
API 後確認，另外兩筆在基準資料中仍過時的嚴重記錄已於
02:28 UTC 修復。這些修復並非由遷移 PR 所致，因為當時它們仍
未合併。

| 嚴重程度  | 之前未解決 | 最後未解決 | 本機範圍內新增已處理 | 審核期間基準資料中過時且已修復 | 本機仍在原始範圍內 |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| 嚴重  |           21 |         19 |                                   19 |                                 2 |                               0 |
| 高      |           45 |         45 |                                   45 |                                 0 |                               0 |
| 中    |           96 |         96 |                                   96 |                                 0 |                               0 |
| 低       |           22 |         22 |                                   22 |                                 0 |                               0 |
| <strong>總計</strong> |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

這些是 <strong>警示個體數目</strong>, 並非唯一公告數目，亦非已證實的漏洞利用
途徑。範圍核對會比較每項公告所提供的範圍，以及原始
和已提交的整合鎖定檔：

- **75** 個個體仍包含超出原始範圍的套件。
- **98** 個個體所包含的套件並不存在於重新產生的依賴樹中。
- **9** 個個體涉及已移除的過時內置依賴清單。
- <strong>筆最初未解決的記錄</strong> 在基準資料中已沒有問題，並已由 GitHub
  在快照期間標記為已修復。
- **另有 1 筆已修復記錄** 在基準資料中亦已沒有問題。

不存在並非測試結果：替代程式的證據另行記錄
。本機範圍比較並非重新掃描所有公告、解除警示
或由 GitHub 關閉警示。推送橫幅上的數目與相應的
實際未解決狀態一致，而非未經篩選的傳回列數。

| 來源或設定                  | 觀察結果 (（快照）)                   | 尚待處理事項                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot 未解決 / 已解除        | `182` / `0`；另傳回一筆已修復記錄 | 在 PR 合併後重新執行分頁查詢並檢查目前狀態                  |
| 程式碼掃描未解決警示          | `0`                                          | 不要根據清單為空推斷掃描器設定完整                            |
| 儲存庫公告              | `0`                                          | 並不能證明沒有未披露缺陷                                               |
| 密碼掃描警示             | <strong>未經驗證</strong>, HTTP `404`                   | 管理員必須分辨存取權不可用與掃描功能已停用                  |
| 由 Dependabot 建立的未合併 PR       | `0`                                          | 補救 PR 由人手準備，並非機械人 PR                                   |
| CodeQL 預設設定 | <strong>未經驗證</strong>, HTTP `403`                   | 管理員必須檢查實際生效的設定                                             |
| 安全更新 / 警示設定 | <strong>未經驗證</strong>, HTTP `404`                   | 沒有更改任何設定                                                                  |
| 私人舉報                  | API 傳回 `enabled: false`                | 請依照 [SECURITY.md](SECURITY.md) 及 MSRC 的指引；未經批准不得啟用替代方案 |

私人 **185 列警示登記冊** 保留了快照時仍未解決的 182 筆記錄，
以及三筆在基準資料中已修復的過時記錄。當中包括來源/ID、
GHSA/CVE、CVSS、套件/生態系統、清單及基準資料行、範例、受影響的
範圍、首個已修補版本、依賴關係、機械人 PR 狀態、UTC 時長、
基準資料及/目前版本、GitHub 狀態、修復群組及處置方式。缺失的 API
資料會明確標示為 <strong>未經驗證</strong>. 這三筆在基準資料中已過時的記錄，不會歸功於這些變更，
亦沒有被解除。這項工作不會將任何即時警示關閉
計作成果。

### 依賴項補救群組

以下全部八個 PR 均已於 2026 年 12 月 3 日 `main` 合併至

| 範圍                     | 原始個體中新增已處理數目 | 安全 PR     | 目前遷移 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| 模組 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| 模組 03，包括 Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| 模組 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| 模組 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

模組 04 的完整遷移 (#1301) 取代了精簡的舊版依賴項
更新 (#1282)；兩者均已合併。個體數目是快照中記錄的原始範圍
核對結果，並非目前警示數目。

## 遷移及原生執行追蹤表

此表中的所有 PR 均已 `main` (於 2026 年 12 月 3 日合併)。本機
證據是在各 PR 合併前的來源上記錄，而非在 `main`上記錄；之後的
託管執行結果於 `main` 的「 [CI、更新覆蓋範圍及
重現」一節中說明](#ci-update-coverage-and-reproduction). <strong>通過</strong> 表示指定的
本機檢查已在所記錄的來源上通過。供應商模擬物可測試 SDK
整合，但不能證明可連線至實際供應商。共用測試套件及重疊的
原生/Inspector 檢查不得合併計算為互相獨立的應用程式
數目。

| 模組 | 操作及證據                                                                                                                                                                                                                   | 已合併 PR       | 明確界限                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | 已修正主機端/用戶端/模型角色、探索、MRTR、聯邦及資料控制聲稱；四個本機參考及限定範圍的 Markdown lint 檢查均通過                                                                                           | [#1293][pr1293] | 三幅圖表已作來源審閱，但未有渲染                                                                                  |
| 01     | 已取代虛構的/過時四語言 API；C#/Java 編譯、Python/JS 載入/語法檢查通過；36 次有界限的真實線路交換；最終 JSON schema 檢查                                                                                | [#1302][pr1302] | 內嵌範例已分開測試；不代表已通過完整上游一致性認證                                                    |
| 02     | 目前 OAuth/安全經驗及受保護的官方 SDK 範例；乾淨的 npm 安裝/建置、21 項測試、分開受保護的 Inspector 清單/兩次呼叫                                                                                      | [#1284][pr1284] | 瀏覽器/供應商/CIMD/雲端整合及最後一次公告重新整理仍未經驗證                                          |
| 03     | 全部 14 個 npm 根目錄均已還原；13 次建置及 JS 語法檢查、六個針對性測試套件及 14 項核心協定檢查；七次 .NET 建置/共用冒煙測試；六個 Java 根目錄/19 項測試；六組 Rust 原生測試；46 項 Python 檢查                              | [#1289][pr1289] | 曾發生一次 Python 子程序啟動逾時；未作更改的完整重跑已通過；即時模型/身分/編輯器/部署未經驗證 |
| 04     | JS/TS 四項真實協定測試；Python/分頁五項測試及兩個有文件記載的用戶端；.NET 獨立及 Aspire 管理的 HTTP 冒煙測試；Java 三項測試及乾淨的 verify；八項 Inspector 操作                                | [#1301][pr1301] | 完成資料明確為模擬資料；雲端部署及最後一次 npm audit 重新整理未經驗證                              |
| 05     | 以明確的目前流程、由供應商管理的呼叫及可執行範例取代舊有的後門流程；31 項 Python 檢查、四項 Java 測試、筆記本離線檢查及五項 Inspector 操作                                      | [#1285][pr1285] | 即時 Azure/Foundry/搜尋/代理/品質及 NVD 掃描未經驗證                                                             |
| 06     | 已取代虛構的標準程式庫/貢獻 API，改用有界限的真實 CSV 伺服器；六項測試、有文件記載的用戶端及 Inspector 清單/篩選呼叫通過                                                                                   | [#1296][pr1296] | 沒有 URL/檔案存取；發布及其他平台未經驗證                                                                 |
| 07     | 已取代不受支援的 API/統計數據/合規聲稱，改為三個以來源為依據的合成情境；九項測試、client 和 Inspector 清單/decimal-loss 呼叫通過                                                                  | [#1298][pr1298] | 沒有臨床效度或即時 EHR/財務/供應商聲稱；外部伺服器修訂支援未經驗證                          |
| 08     | 以目前的文件查詢和 client 工作流程取代不完整的偽程式碼；新增七項測試、保留六項 SQLite-sidecar 測試及 Inspector 清單/lookup 呼叫通過                                                               | [#1297][pr1297] | Sidecar 是一般 Python helper，並非 MCP endpoint                                                                     |
| 09     | 已移除 Chainlit/Semantic Kernel `mcp<2` 障礙；目前預設使用本機 stdio/HTTP 及有界 study-plan CLI；11 項 unittest 檢查、編譯和文件所述指令均通過                                                           | [#1286][pr1286] | 公開 Learn endpoint 拒絕現代 discovery；可選的明確舊版互通功能另行處理                        |
| 10     | 統一目前的 SDK labs，並移除過時的隨附 Inspector 樹狀目錄；在 hash-lock pip 和 frozen uv 環境中通過 17 項測試；實際 listeners、Chromium、臨時 Git 和擷取的 editor 啟動；CLI 和實際 Inspector GUI 證據 | [#1290][pr1290] | 即時推論、經驗證的 Toolkit/Copilot UI、外部 clone 和實際 editor GUI 未經驗證                             |
| 11     | 新增一個標準資料庫/供 13 個課程使用的 RAG app；39 項測試通過，一項即時資料庫測試略過；實際 discovery 回歸測試和 Inspector 工具檢查                                                                                 | [#1283][pr1283] | 即時 PostgreSQL/RLS、身分、embeddings、部署和負載未經驗證                                                     |
| 12     | 已修正工具設定和相容性/安全邊界；本機和外部目的地均通過；現有 calculator 和 raw modern 檢查均通過                                                                                   | [#1288][pr1288] | 目前 app UI/OAuth/雲端步驟未執行                                                                                 |

受限制的目前清單補充了原有 77 個候選根目錄
並加入新引入的共用套件和替代範例。清單會分別記錄
已聲明的依賴項、已測試的 runtime 和觀察到的 wire
行為。文件課程、彙總根目錄、notebook、helper、client 和
已移除的啟動套件，不會被列作獨立運作的伺服器。
保留目前的 SDK 聲明和 lockfile，以便根據已記錄的原生證據重現，
而非視為永久相容保證。已移除 Module 09 預設值中的舊有
限制。沒有保留的聲明 `mcp<2` 會妨礙修正原有警示範圍；這項結論並不取代
受阻的新 advisory 掃描。私有的 pin 決策清單
會區分實際 SDK 聲明與廣泛搜尋所得的專案名稱或屬性
命中結果。
性質。

## 協定和安全指引變更

| 要求             | 已實作或已測試                                                                                                             | 限制                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| 無狀態核心          | 實際 discovery；request `_meta`、伺服器身分、完整結果；沒有舊版握手/在已測試的現代路徑中使用 session header        | 並非完整的上游 SDK 一致性測試套件                                                            |
| 傳輸               | 原生 stdio 和 Streamable HTTP client/伺服器；現代 HTTP 路由/結果檢查                                                  | 正式環境 proxy、browser、部署和 origin 政策須按環境驗證              |
| MRTR                    | 實際由 client 負責的輸入解析/適用範例中的 provider 整合、型別化回應和受保護狀態                 | 完整性不等於單次使用消耗或效果冪等；完全相同且獲授權的重播可能重複執行效果 |
| Discovery 證據      | Python client 會明確發送 discovery、驗證 `DiscoverResult`，然後採用該設定                                                   | 強制模式 `discover()` 本身可能回傳合成快取資料，並非 wire 證據                       |
| 結果/快取行為   | Raw 檢查涵蓋 `resultType`、快取欄位、伺服器身分、確定性清單和無效/具名套件中缺少的輸入       | Inspector 正規化並不能證明每個 raw 欄位均正確                                                 |
| 分頁              | 不可變的 12 項資源目錄、每頁四項、游標驗證、可讀項目，以及過期/無效游標錯誤                  | 不聲稱具備正式環境的多寫入者快照語義                                                      |
| 已棄用功能     | Sampling/Roots/Logging 區分、目前替代方案、選擇加入的訂閱/進度和 Tasks 擴充功能標示                | 不聲稱已部署或測試所有可選擴充功能                                            |
| OAuth 和授權 | 資源伺服器與 client/provider 職責、audience/issuer/scope 檢查、不傳遞 token、CIMD/PKCE/SSRF 指引 | 互動式 issuer 整合和正式環境多租戶控制未經驗證                              |
| 信任和副作用  | 綁定呼叫者的授權、有界輸入、最小權限、不受信任的工具內容和調解指引                      | 不會籠統聲稱 handles、annotations 或內容篩選器可執行授權                         |

對受追蹤來源進行過時模式搜尋，得到 **19** 個命中，並按類別分類，而非盲目移除：四個有效的 C
stdio-builder 呼叫、六項確認# 不存在 session header 的斷言、一項內嵌 MRTR sampling-method 斷言、一項 RSA
key-generator 初始化，以及七處使用 SDK
類別的地方。這些並不能證明舊版 wire 行為。歷史比較、/明確的外部相容模式、CLI 別名，以及已棄用功能的 `ClientSession`
說明均刻意保留標示。
說明均刻意保留標示。
說明均刻意保留標示。

針對變更後的正式環境信任邊界進行獨立而聚焦的靜態審查，
報告指出 **在其審查範圍內沒有新的高信心來源漏洞
。**. 這並非全面基線、runtime、依賴項、部署或正式
安全評估。受限制的證據仍有 SDK 邊界情況限制；沒有
將敏感發現公開為 public advisory。

## 掃描證據和缺口

| 檢查                           | 目前證據                                                                                                              | 限定說明                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 原有 GitHub 警示範圍    | 截至 12 月 3 日的快照已核對全部 185 個原有 ID：182 個仍開啟，三個基線過時項目已修正；本機確認 182 個已清除       | 屬於歷史資料，並非目前警示狀態；不代表涵蓋新 advisory，亦不計作本工作即時關閉警示         |
| npm audits                      | 多項限定範圍的 audit 通過；多次最終更新均回傳 HTTP `429`；已保留直接 endpoint 的 TLS 失敗記錄            | <strong>未經驗證</strong> 失敗之處；較早的僅限安全性圖表並非現代遷移 audit 結果             |
| NuGet                           | 十二項專案掃描在已編譯擁有者檢查中均未發現已知漏洞                                           | 不代表所有應用程式安全性均已獲證明                                                                        |
| Cargo                           | 六項原生 audit 在修正後通過；保留資訊性維護警告                                       | Advisory 命中數與 GitHub 警示個體數是不同的衡量指標                                     |
| Java dependency-check           | NVD 資料庫/API 存取不完整                                                                                            | <strong>未經驗證</strong>, 並非乾淨掃描                                                                             |
| Python                          | 保留較早的原生 audit 證據；新的固定版本環境已還原並通過 `pip check`                                  | 依賴一致性並非漏洞掃描；較早的結果不能認證每個最終環境 |
| Inspector 可選來源建置 | Module 10 的明確覆寫：root、web 和 launcher audit 均回傳零；獨立 CLI 子專案更新失敗 `429`/TLS | 來源版本、npm 發佈、CLI、GUI 和整棵樹的 audit 是不同的聲稱                           |
| CodeQL                          | Module 03 PR 檢查通過五種語言分析； [`main` 在 `5fea3b7`][main-codeql] 的執行中六項全數通過 (新增 Actions)   | 已觀察到的執行結果並不能證明整個 repo 的設定；預設設定的 <strong>未經驗證</strong>       |
| 機密資料                         | 最終的工作樹遮蔽掃描發現一個未變更且已過期的 lab JWT；沒有確認到有效憑證；API 無法存取         | 並非即時憑證有效性檢查或完整歷史掃描；沒有輪替憑證或改寫歷史                      |

Inspector CLI 檢查使用官方來源 commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`。版本 `2.17.0` 執行是
根據該來源確認。npm 發佈版本一致性仍無法取得。
Module 10 記錄了範圍有限、可重現的可選工具覆寫，以及獨立的
GUI 證據；這些結果不能認證其他地方使用的原始 CLI 樹狀目錄。

## CI、更新涵蓋範圍和重現

[PR #1281][pr1281] 新增按路徑篩選的原生驗證、manifest 探索、
共用套件依賴邊，以及 Dependabot 涵蓋範圍。該 PR 已合併至
`main`.

### 目前的 hosted 證據，於 `main`

在 `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`上，當中包含所有
遷移和初學者流程 PR：

- 該次 [範例驗證執行][main-ci] (push 事件； [workflow
  定義](.github/workflows/samples-ci.yml)) **成功：29 項工作中有 29 項
  通過<strong>. 當中包括選擇工作，以及 </strong>28 個原生執行單位**
  (6 個 Cargo、8 個 Maven、3 個 npm、2 個 NuGet 和 9 個 pip)沒有任何一項被略過。
- 該次 [CodeQL 執行][main-codeql] 全部通過 <strong>六個</strong> 分析工作：Rust、
  Actions、Python、JavaScript/TypeScript、Java/Kotlin 和 C#。GitHub 報告
  其事件為 `dynamic`；有效的預設設定仍然
  <strong>未經驗證</strong> (請參閱 [設定表](#historical-security-alert-snapshot-and-local-applicability)).
- 在相同 commit 上進行的本機重跑，通過了 **50** 基建回歸測試
  (下方較早的快照記錄了 49 項)。完整選擇報告再次
  發現 **71** 個生態系統/目錄項目，涵蓋 **99** 已追蹤的
  manifest 和 lockfile、 **28** 可執行單位，以及 **43** 由共用套件涵蓋的成員
  。

較後期的初學者流程 PR 大多涉及文件，但其中四個
(#1323, #1325, #1329 和 #1332) 亦變更了 notebook、程式碼或測試，而
PR #1332 則變更了範例登記。這些變更晚於模組
追蹤器的合併前證據；於 `main` 進行的 hosted 執行已涵蓋這些變更。
該次執行不能證明可即時存取 provider、圖像工具或
輔助科技的行為、Windows token-file 私隱，或每個內嵌
文件範例。
Module 00、01 和 12 沒有 hosted 執行單位；其證據是上文記錄的較早本機和內嵌檢查，並非 hosted 矩陣。
較早本機和內嵌檢查，而非 hosted 矩陣。

### 合併前的歷史證據

在較早的整合來源快照中 (`a76d99d1…`):

- **77** 原有 audit 候選項目均有明確分類。
- **71** 個生態系統/目錄項目涵蓋 **99** 已追蹤的 manifest
  和 lockfile。
- **28** 個原生執行單位涵蓋自身及 **43** 共用套件
  成員；上述 71 個項目沒有一項被暗中丟棄。
- **49** 基建回歸測試均通過，包括實際的 Dependabot-YAML
  涵蓋範圍、獨立 client 的/分頁/helper 路由和已追蹤的 solution
  路徑。
- 重新產生的靜態清單找出 **72** 個依賴聲明和
  個已解析的 **96** Python 檔案。語法解析並非程式執行。

這些數字採用不同且明確的分母。共用套件不會按每個正式環境專案重複計算。
workflow 不會執行所有內嵌 Markdown 範例；不得把 Module 01 獨立的四種語言證據
描述為 hosted 矩陣涵蓋範圍。
描述為 hosted 矩陣涵蓋範圍。

每個單位的精確安裝/建置/測試引數陣列均記錄於
[範例登記](../../.github/samples.json) 並在
[執行器文件](.github/scripts/README.md)中說明。缺少指令、非零
結束代碼和沒有發現測試均會令流程失敗，而非變成略過。

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

上述指令會建立本機選擇報告；請勿提交產生的記錄
或經驗證的匯出資料。Python 語法編譯並非套件建置，
而成功的選擇器亦不代表應用程式矩陣成功。

該次 [首次整合執行][initial-ci] 因 Module 04 solution 路徑錯誤而失敗
，亦因較早的 Module 08 缺少/10 個 manifest。後者由
各自的遷移補上。第二次執行確認 solution 路徑缺陷。之後已在
PR #1281 中修正，並加入會在修正前失敗的回歸測試。該次
第二次執行的其餘 28 項工作均通過，包括 Module 08/10 個替代項目。
經 [修正的合併來源執行][final-ci] 驗證了合併前的修訂版
`a76d99d1…`: **成功，29 項工作中有 29 項通過**. 這些工作包括探索
和基建工作，以及全部 **28 個原生執行單位**. 讀取最終結果時，沒有工作處於
待處理、已取消、失敗或略過狀態。仍適用文件所述的測試個案略過情況，例如即時資料庫個案；工作成功並不代表涵蓋即時整合或每個內嵌文件範例。
待處理、已取消、失敗或略過狀態。仍適用文件所述的測試個案略過情況，例如即時資料庫個案；工作成功並不代表涵蓋即時整合或每個內嵌文件範例。
待處理、已取消、失敗或略過狀態。仍適用文件所述的測試個案略過情況，例如即時資料庫個案；工作成功並不代表涵蓋即時整合或每個內嵌文件範例。

### 整合歷程

模組 PR 以原生堆疊和獨立 PR 準備，然後合併
至 `main` （2026 年 12 月 3 日）。此處保留原有審查次序以供
參考：

- 原生堆疊 **1287**: [#1278][pr1278] 然後 [#1284][pr1284].
- 原生堆疊 **1299**: [#1279][pr1279], [#1289][pr1289]，然後 [#1301][pr1301];
  Module 04 的 .NET 套件使用 Module 03 的 helper。
- 原生堆疊 **1300**: [#1277][pr1277] 然後 [#1290][pr1290].
- 其餘模組 PR 均為獨立項目。根目錄的歷史文件更新位於
  ；本報告和 CI 基建位於 [#1280][pr1280]。
  [#1281][pr1281].

堆疊基礎/次序/head/已在登記前檢查佇列防護，並在登記後驗證精確的
後置條件。堆疊登記 <strong>不會</strong> 自行合併
PR、啟用自動合併、撤銷警示、rebase 其他擁有者的分支，或變更
設定。其後的合併記錄於 PR 歷史中。

## 文件及尚餘的維護者工作

原有報告確認的本機引用缺失及已停用目的地，已
透過其所屬模組的 PR 修復或移除。替代連結已
核實，並非臆測。受存取限制的/條件式目的地仍
明確標示為未經驗證。範圍限定的 lint 證據並不代表整個程式碼庫已乾淨
：保留的格式問題，尤其是 Modules 01/02/04 及
部分進階內容中的長行，均已在個別 PR 中披露。合併前完整的
Markdown 連結檢查已解決 **818 個本機引用** （位於 **174
份文件<strong>. 之中）。在 </strong>449 個外部目標中，**, **441** 有 441 個成功；八個仍
未經驗證，原因是遭拒的/條件式回應、網絡逾時，或有兩個
GitHub 社交導覽頁面向匿名使用者回傳 HTTP 404。錨點、原始 HTML、
執行階段 URL 及登入後的 UI 行為均未獲認證。另有一輪僅限本機的
英文文件檢查於本次更新時 (在 `translations/` 及
`translated_images/`) 發現 **1,520 個本機檔案引用** （位於 **175 份文件**
之中），並沒有真正缺失的目標；唯一被標記的項目是程式碼圍欄中的
誤報，位於 `03-GettingStarted/10-advanced/README.md`。該檢查採用不同的
計算方法，與上述歷史數字並不
可比較，而且沒有重新檢查外部連結；這些連結仍 <strong>未經驗證</strong>
（就已合併的狀態而言）。

每份有改動的英文 Markdown 原始檔，審閱後都需要重新翻譯。每個
模組及初學者學習旅程的 PR 均列出確切的原始檔路徑；受限制的
最終版本 `retranslation-paths.json` 列出遷移 PR 的路徑總集。此
次更新亦修改了 `README.md`, `changelog.md` 及 `REMEDIATION_REPORT.md`.
請勿手動編輯產生的翻譯。在 `main` 提交 `5fea3b7`時，沒有任何提交
曾修改 `translations/` 自 2026 年 12 月 2 日起，因此已翻譯的副本落後於
已合併的英文變更。只有 `samples-ci.yml` 在
`.github/workflows/`中受到追蹤；翻譯工作流程 `AGENTS.md` 所引用的內容
在此檢出版本中並不存在。維護者必須確認所維護的
Co-op Translator 流程，而非假設已執行重新產生。

尚餘工作須由獲授權的維護者或在獲批准的環境中完成：

1. 現在 PR 已合併，請重新匯出所有分頁警示，並執行最新的
   原生安全公告掃描，再與上文的歷史快照比較。
   不要把已合併的修補程式當作已關閉的警示。撤銷任何警示前，請先核對三項
   基準資料中仍未解決的記錄。
2. 確認秘密掃描、推送保護、安全性更新設定，以及
   CodeQL 的實際涵蓋範圍。敏感資料的報告請依循 MSRC 流程。
3. 使用獲批准的資源及憑證，完成即時/PKCE/CIMD、資料庫/RLS、模型、雲端/代理、UI 及
   部署檢查。不要把模擬或迴環測試裝置
   當作這些整合。
4. 檢查上游 SDK 的限制及受阻的掃描器證據，並在聲稱完全符合規範前，
   核實完整的符合性測試套件。
5. 透過所維護的流程重新產生翻譯，並確認流程確實
   已執行，因為已合併的英文變更尚未反映在翻譯中。

**總結:** 遷移及初學者學習旅程的變更已合併至
`main`。在 `5fea3b7`，代管的 Sample 驗證中 (29 項工作全部通過，) 而 CodeQL 的
(六項分析) 執行均成功；第一方教學範例現已具備可正常運作的離線替代方案，
而尚餘的缺口亦已記錄。目前
本報告並未重新查詢 Security 分頁的狀態：歷史快照中的 182 項未解決警示
早於這些合併，並非目前的數目。
部署、掃描器及協定認證均 <strong>尚未確立</strong>.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->