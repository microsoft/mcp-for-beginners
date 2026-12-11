<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP 課程補救報告

## 判斷及範圍

**狀態於 2026 年 12 月 3 日更新，對照 `main` 的
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** 下文所述的遷移 PR
(#1277 至 #1302) 及入門旅程 PR (#1318 至 #1332) 已
合併至 `main`；檢查此狀態時沒有其他 PR 尚未處理。第一方
範例以 MCP `2026-07-28`為目標，並為下列
範圍提供原生離線執行證據。此報告 **並非安全認證，也不代表每個
SDK、部署、外部整合或文件程式碼片段均獲認證**.

原始審核由 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`開始。
合併來源驗證修訂版本為
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`。以下各模組的證據
均以合併前的修訂版本為準，屬於 <strong>歷史記錄</strong>; 目前的
託管證據見於 [CI、更新覆蓋範圍及
重現](#ci-update-coverage-and-reproduction)。本報告取代了
有日期的 [歷史審核中的遷移狀態聲明](AUDIT_REPORT.md)；但
不會改寫該審核的原始結果。

模組 **00 至 12** 均已涵蓋。產生的 `translations/` 及
`translated_images/` 既未編輯，也未計作第一方程式。
原始已驗證的安全匯出資料、完整警示登記冊、來源安全
證據及詳細命令記錄均保留在受限制的工作階段產物中，而非
此公開儲存庫。

## 官方基準

官方版本/規格來源已於 2026 年 12 月 2 至 3 日核查。
完整的規格版本歷史中沒有更新的穩定版本或
更新的 RC。較舊的 `2026-07-28-RC` 並非最終修訂版本。

| 元件                            | 觀察到的目標                                          | 官方證據                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`，最終版                                      | [規格][spec], [版本][spec-release], [變更記錄][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [版本][python-release]                                                                  |
| TypeScript SDK                       | 模組化用戶端/伺服器/核心 `2.4.0`；Node 配接器 `2.1.2` | [版本][typescript-release]                                                              |
| 舊版單體 TypeScript 套件 | `@modelcontextprotocol/sdk` 版本 `1.32.2`             | [版本][legacy-typescript-release]；並非單體 SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [版本][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [版本][rust-release]                                                                    |
| Go                                   | 不適用                                           | 沒有受追蹤的 Go 原始碼或 `go.mod` 屬於範圍                                                  |
| MCP Inspector                        | 官方原始碼版本 `2.17.0`                         | [版本][inspector-release]；執行來源碼，而非成功安裝 npm 成品 |
| 安全 / 授權             | 修訂版本 `2026-07-28`                                    | [安全指引][security-spec], [授權][authorization-spec]                    |

已測試的工具鏈包括 Node `26.14.0`、CPython `3.13.17`、.NET SDK `10.0.404` /
執行階段 `10.0.15`、Temurin `25.0.5.1+2`、Maven `3.9.16`及 Rust `1.100.1`.
這些是 <strong>已測試的版本</strong>, 並不能證明每個聲明的最低執行階段
均可運作。工具及環境均已隔離；沒有更改全域執行階段、憑證、
安全設定或憑證驗證。

## 歷史安全警示快照及本機適用性

> **歷史快照，並非目前警示狀態.** 本節所有資料
> 均於 2026 年 12 月 3 日約 02:00 至 02:32 UTC 收集，當時
> 遷移 PR 尚未合併。本報告沒有重新查詢目前警示狀態，
> 亦不會在此作出相關聲明。已合併的變更並不能證明任何
> GitHub 警示已關閉。獲授權的維護者應檢查 Security
> 分頁並重新執行分頁查詢 (請參閱 [尚待操作人員處理的
> 工作](#documentation-and-remaining-operator-work)).

2026 年 12 月 3 日最終分頁 API 收集結果，時間約為 **02:00
UTC<strong>, 最初回傳的記錄 ID 數目與原始 </strong>收集結果相同，均為 185 個** 。已收集所有頁面。重要的是，以
查詢的端點
`state=open` 包括了 **一筆已於 10 月 23 日標記為已修復的記錄**. 。一項
獨立的重複查詢亦確認此差異。按記錄實際狀態計算，
結果為 **184 個未關閉警示**, 而非 185 個。歷史匯出資料予以保留，
沒有暗中刪除已修復的記錄。於 **UTC 02:32**
進行的最終查詢 **回傳 182 筆未關閉記錄，另有一筆已修復記錄**. 。直接個別讀取
API 確認，另外兩筆基準中過時的重大記錄於 02:28 UTC 變為已修復
。在該時間，遷移 PR 尚未合併，因此不會將任何關閉記錄歸因於
這些 PR。

| 嚴重程度  | 先前未關閉 | 最終未關閉 | 本機確認已不在原始範圍內 | 審核期間按基準已過時並修復 | 本機確認仍在原始範圍內 |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| 重大  |           21 |         19 |                                   19 |                                 2 |                               0 |
| 高      |           45 |         45 |                                   45 |                                 0 |                               0 |
| 中    |           96 |         96 |                                   96 |                                 0 |                               0 |
| 低       |           22 |         22 |                                   22 |                                 0 |                               0 |
| <strong>總計</strong> |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

以上是 <strong>警示實例數目</strong>, 而非獨立公告數目或已證實的漏洞
利用途徑。對帳時將每項公告提供的範圍與原始
及已提交的整合鎖定檔進行比較：

- **75** 個實例所保留的套件版本不在原始範圍內。
- **98** 個實例的套件不在重新產生的相依性樹中。
- **9** 個實例涉及已移除的過時內置相依性清單。
- <strong>筆最初未關閉的記錄</strong> 在基準中已不構成問題，並由
  GitHub 在快照期間標記為已修復。
- **另有 1 筆已修復記錄** 在基準中亦已不構成問題。

沒有記錄不代表測試結果：替代程式的證據另行記錄。
本機範圍比較並非重新掃描所有公告、關閉警示，或代表 GitHub 已關閉警示。推送橫幅上的數目與相應的
實際未關閉狀態一致，而非未篩選的回傳資料列數目。
。

| 來源或設定                  | 觀察結果 (（快照）)                   | 尚待處理的工作                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot 未關閉 / 已忽略        | `182` / `0`；另回傳一筆已修復記錄 | 在 PR 合併後重新執行分頁查詢並檢查目前狀態                  |
| 程式碼掃描未關閉警示          | `0`                                          | 不要根據清單為空而推斷掃描器設定完整                            |
| 儲存庫公告              | `0`                                          | 不能證明不存在未披露的缺陷                                               |
| 秘密掃描警示             | <strong>未驗證</strong>, HTTP `404`                   | 管理員必須判斷是無法取得存取權限，還是已停用掃描                  |
| Dependabot 建立的未關閉 PR       | `0`                                          | 補救 PR 是手動準備，而非機械人 PR                                   |
| CodeQL 預設設定 | <strong>未驗證</strong>, HTTP `403`                   | 管理員必須檢查實際生效的設定                                             |
| 安全更新 / 警示設定 | <strong>未驗證</strong>, HTTP `404`                   | 沒有更改任何設定                                                                  |
| 私人報告                  | API 回傳 `enabled: false`                | 請遵循 [SECURITY.md](SECURITY.md) 及 MSRC 的指引；未經批准，不要啟用替代方案 |

私人 **185 列警示登記冊** 保留了快照時 182 筆未關閉記錄
及三筆在基準中已過時並已修復的記錄。登記冊包括來源/ID、
GHSA/CVE、CVSS、套件/生態系統、清單及基準行、範例、受影響
範圍、首個已修補版本、相依關係、機械人 PR 狀態、UTC 時長、
基準及/目前版本、GitHub 狀態、修復組別及處置方式。缺失的 API
資料會明確標示為 <strong>未驗證</strong>. 這三筆在基準中已過時的記錄不會
歸功於這些變更，亦未被忽略。本項工作不會宣稱任何即時警示已關閉。
。

### 相依性補救組別

以下八個 PR 均已於 2026 年 12 月 3 日合併至 `main` 。

| 範圍                     | 新處理的原始實例數目 | 安全 PR     | 目前遷移 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| 模組 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| 模組 03，包括 Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| 模組 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| 模組 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

模組 04 的完整遷移 (#1301) 取代了最低限度的舊版相依性
更新 (#1282)；兩者均已合併。實例數目是
上述快照中記錄的原始範圍對帳結果，並非目前的警示數目。

## 遷移及原生執行追蹤表

此表中的所有 PR 均已合併至 `main` (（2026 年 12 月 3 日）)。本機
證據是在各 PR 合併前的原始碼上記錄，而非在 `main`上記錄；後續的
託管執行結果於 `main` 「CI、更新覆蓋範圍及 [重現」一節說明
。](#ci-update-coverage-and-reproduction). <strong>通過</strong> 表示指定的
本機檢查已在所記錄的來源上通過。供應商模擬程式可測試 SDK
整合，但不能證明可存取即時供應商。共用測試套件及重疊的
原生/Inspector 檢查不得合計為互相獨立的應用程式
數目。

| 模組 | 行動及證據                                                                                                                                                                                                                   | 已合併 PR       | 明確界限                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | 修正主機/用戶端/模型角色、探索、MRTR、聯邦及資料控制聲明；四項本機參考及指定範圍的 Markdown lint 通過                                                                                           | [#1293][pr1293] | 三幅圖表已審閱來源碼，但未經算繪                                                                                  |
| 01     | 已取代捏造的/過時四種語言 API；C#/Java 編譯、Python/JS 載入/語法檢查通過；36 次有界限的真實線路交換；最終 JSON 結構描述檢查                                                                                | [#1302][pr1302] | 內嵌範例另行測試；未認證完整上游相容性                                                    |
| 02     | 目前的 OAuth/安全說明及受保護的官方 SDK 範例；乾淨的 npm 安裝/建置、21 項測試、另外受保護的 Inspector 清單/兩次呼叫                                                                                      | [#1284][pr1284] | 瀏覽器/供應商/CIMD/雲端整合及最終公告更新仍未驗證                                          |
| 03     | 全部 14 個 npm 根目錄均還原；13 次建置及 JS 語法檢查、六個重點測試套件及 14 項核心通訊協定檢查；七次 .NET 建置/共用冒煙測試；六個 Java 根目錄/19 項測試；六組 Rust 原生測試；46 項 Python 檢查                              | [#1289][pr1289] | 曾發生一次 Python 子程序啟動逾時；未作更改的完整重跑已通過；即時模型/身分/編輯器/部署未經驗證 |
| 04     | JS/TS 四項真實通訊協定測試；Python/分頁的五項測試及兩個有文件記錄的用戶端；.NET 獨立及 Aspire 管理的 HTTP 冒煙測試；Java 三項測試及乾淨的 verify；八項 Inspector 操作                                | [#1301][pr1301] | 完成資料明確為模擬；雲端部署及最終 npm-audit 更新未經驗證                              |
| 05     | 以明確的目前流程、由供應商負責的呼叫及可執行範例取代舊有後門；31 項 Python 檢查、四項 Java 測試、筆記本離線檢查及五項 Inspector 操作                                      | [#1285][pr1285] | 即時 Azure/Foundry/搜尋/代理程式/品質及 NVD 掃描未經驗證                                                             |
| 06     | 已取代虛構的標準函式庫/貢獻 API，改用有界限的真實 CSV 伺服器；六項測試、有文件記錄的用戶端及 Inspector 清單/篩選呼叫通過                                                                                   | [#1296][pr1296] | 沒有 URL/檔案存取；發佈及其他平台未經驗證                                                                 |
| 07     | 已取代不受支援的 API/統計數據/合規聲稱，改為三個以來源為依據的合成情境；九項測試、用戶端及 Inspector 清單/十進制精度損失呼叫通過                                                                  | [#1298][pr1298] | 不代表具臨床效度，亦未連接即時 EHR/財務/提供者聲稱；外部伺服器的版本支援未經驗證                          |
| 08     | 以目前的文件查找及用戶端工作流程，取代不完整的偽程式碼；新增七項測試，保留六項 SQLite-sidecar 測試及 Inspector 清單/查找呼叫通過                                                               | [#1297][pr1297] | Sidecar 是一般 Python 輔助程式，並非 MCP 端點                                                                     |
| 09     | 移除 Chainlit/Semantic Kernel `mcp<2` 阻礙；目前的本機 stdio/HTTP 預設值及有界的 study-plan CLI；11 項 unittest 檢查、編譯及文件所載命令均通過                                                           | [#1286][pr1286] | 公開 Learn 端點拒絕現代探索；可選的明確舊版互通功能另行處理                        |
| 10     | 統一目前的 SDK labs，並移除過時的隨附 Inspector 樹；在 hash-lock 的 pip 及凍結的 uv 環境中通過 17 項測試；測試實際監聽器、Chromium、臨時 Git 及擷取的編輯器啟動；CLI 及實際 Inspector GUI 的證據 | [#1290][pr1290] | 即時推論、經驗證的 Toolkit/Copilot UI、外部複製及實際編輯器 GUI 未經驗證                             |
| 11     | 新增一個標準資料庫/供 13 個課程使用的 RAG 應用程式；39 項測試通過，一項即時資料庫測試略過；實際探索回歸測試及 Inspector 工具檢查                                                                                 | [#1283][pr1283] | 即時 PostgreSQL/RLS、身份識別、嵌入、部署及負載均未經驗證                                                     |
| 12     | 修正工具設定及相容性/安全邊界；本機及外部目的地均通過；現有計算器及原始現代檢查均通過                                                                                   | [#1288][pr1288] | 目前的應用程式 UI/OAuth/未執行雲端步驟                                                                                 |

受限的目前清單補充原有 77 個候選根目錄
新增引入的共用套件及替代範例。清單會
將已聲明的相依項目，與經測試的執行環境及觀察到的線上傳輸
行為分開記錄。文件課程、彙總根目錄、notebook、輔助程式、用戶端及
已移除的啟動套件不會被列作獨立運行的伺服器。
保留目前的 SDK 聲明及 lockfile，以便重現
所記錄的原生證據；這些並非永久的相容性保證。已移除 Module 09
預設值的舊有 `mcp<2` 限制。沒有保留的聲明
會阻礙修正原有警示範圍；此結論不能取代被阻止的新一輪公告掃描。私有的固定版本決策清單
會區分實際的 SDK 聲明，與搜尋專案名稱或
屬性時出現的廣泛搜尋結果。
屬性。

## 協定及安全指引變更

| 要求             | 已實作或已測試                                                                                                             | 限制                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| 無狀態核心          | 實際探索；請求 `_meta`、伺服器身份、完整結果；沒有舊版交握/在已測試的現代路徑中使用工作階段標頭        | 並非完整的上游 SDK 一致性測試套件                                                            |
| 傳輸               | 原生 stdio 及 Streamable HTTP 用戶端/伺服器；現代 HTTP 路由/結果檢查                                                  | 生產環境的代理伺服器、瀏覽器、部署及來源政策，均須按環境驗證              |
| MRTR                    | 實際由用戶端負責的輸入解析/提供者整合、型別化回應及適用範例中的受保護狀態                 | 完整性不代表僅使用一次，也不代表效果具冪等性；完全相同且獲授權的重播可能重複執行效果 |
| 探索證據      | Python 用戶端會明確發送探索請求，驗證 `DiscoverResult`，然後採用探索結果                                                   | 僅強制模式 `discover()` 本身可能傳回合成的快取資料，並非線上傳輸證據                       |
| 結果/快取行為   | 原始檢查涵蓋 `resultType`、快取欄位、伺服器身份、確定性清單及無效/具名測試套件中的缺失輸入       | Inspector 正規化並不能證明每個原始欄位均正確                                                 |
| 分頁              | 不可變的 12 項資源目錄、每頁四項、游標驗證、可讀取項目及過時/無效游標錯誤                  | 不聲稱具備生產環境多寫入者快照語義                                                      |
| 已棄用功能     | Sampling/Roots/記錄差異、目前的替代方案、自選訂閱/進度及 Tasks-extension 標示                | 不聲稱已部署或測試每個可選擴充功能                                            |
| OAuth 及授權 | 資源伺服器與用戶端/提供者責任、audience/issuer/scope 檢查、不轉送 token、CIMD/PKCE/SSRF 指引 | 互動式 issuer 整合及生產環境多租戶控制未經驗證                              |
| 信任及副作用  | 綁定呼叫者的授權、受限輸入、最小權限、不受信任的工具內容及協調指引                      | 不籠統聲稱 handles、註解或內容篩選器會強制執行授權                         |

對受追蹤來源進行的過時模式搜尋，找到 **19** 項結果；這些結果經分類，並非盲目移除：四項有效的 C
stdio-builder 呼叫、六項確認# 不存在工作階段標頭的斷言、一項內嵌 MRTR sampling-method 斷言、一項 RSA
金鑰產生器初始化，以及七處使用 SDK
class 的位置。這些並不能證明舊版線上傳輸行為。歷史比較、/SDK class 的測試 `ClientSession`
明確的外部相容模式、CLI 別名及已棄用功能
說明仍會刻意清楚標示。
說明仍會刻意清楚標示。

針對變更後的生產環境信任邊界進行的獨立靜態審查
報告指出 **在審查範圍內，沒有新增高信心度的來源程式碼漏洞
。這並非全面基線、執行階段、相依項目、部署或正式**. 安全評估。受限證據仍包含 SDK 邊緣案例的限制；沒有將敏感發現
公開為公開安全公告。
掃描器證據及缺口

## 掃描器證據及缺口

| 檢查                           | 目前證據                                                                                                              | 限定說明                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 原有 GitHub 警示範圍    | 截至 12 月 3 日的快照已核對全部 185 個原有 ID：182 個仍開啟，三個基線過時項目已修正；本機有 182 個新近清除       | 屬歷史資料，並非目前警示狀態；不代表涵蓋新公告，也不將即時關閉警示歸功於本次工作         |
| npm audits                      | 數項指定範圍的 audit 通過；多次最終更新均傳回 HTTP `429`；直接端點的 TLS 失敗已保留記錄            | <strong>未經驗證</strong> 失敗項目；較早的純安全性依賴圖並非現代化遷移的 audit 結果             |
| NuGet                           | 十二個專案掃描在已編譯擁有者檢查中未發現已知漏洞                                           | 不代表涵蓋所有應用程式安全性                                                                        |
| Cargo                           | 修復後六項原生 audit 均通過；保留資訊性維護警告                                       | 公告匹配數與 GitHub 警示實例數是不同的量度                                     |
| Java dependency-check           | NVD 資料庫/API 存取不完整                                                                                            | <strong>未經驗證</strong>, 並非乾淨的掃描結果                                                                             |
| Python                          | 保留較早的原生 audit 證據；新的固定版本環境已還原並通過 `pip check`                                  | 相依項目一致性並非漏洞掃描；較早的結果不能為每個最終環境作出認證 |
| Inspector 可選來源建置 | Module 10 的明確覆寫：root、web 及 launcher audit 均回報零；獨立 CLI 子專案更新失敗 `429`/TLS | 來源版本、npm 發佈、CLI、GUI 及整個目錄樹的 audit 是不同的聲稱                           |
| CodeQL                          | Module 03 PR 檢查通過五種語言分析；在 [`main` 進行的 `5fea3b7`][main-codeql] 執行通過全部六項 (包含 Actions)   | 已觀察到的執行結果不能證明整個儲存庫的設定；預設設定的設定狀態 <strong>未經驗證</strong>       |
| Secrets                         | 最終遮蔽後的工作樹掃描發現一個未變更且已過期的 lab JWT；未確認有仍有效的憑證；API 無法存取         | 並非即時憑證有效性檢查，亦非完整歷史掃描；沒有輪換憑證或重寫歷史記錄                      |

Inspector CLI 檢查使用官方來源提交
`2069a1a4d8c777360621f4c90c04017012bd5fae`。版本 `2.17.0` 執行已根據該來源
確立。npm 發佈的一致性仍無法取得證據。
Module 10 記錄了範圍有限、可重現的可選工具覆寫及獨立
GUI 證據；這些結果不能為其他地方使用的原始 CLI 樹作出認證。

## CI、更新覆蓋範圍及重現

[PR #1281][pr1281] 新增按路徑篩選的原生驗證、資訊清單探索、
共用套件相依關係，以及 Dependabot 覆蓋範圍。此 PR 已合併至
`main`.

### 目前的託管證據： `main`

在 `main` 提交 `5fea3b7f8d0919dd089a52c916daa0c89d44602c`上，當中包括所有
遷移及初學者流程 PR：

- 此 [範例驗證執行][main-ci] (推送事件； [工作流程
  定義](.github/workflows/samples-ci.yml)) **成功：29 項工作中有 29 項
  通過<strong>. 包括選擇工作，以及 </strong>28 個原生執行單位**
  (6 個 Cargo、8 個 Maven、3 個 npm、2 個 NuGet 及 9 個 pip)。沒有項目被略過。
- 此 [CodeQL 執行][main-codeql] 通過全部 <strong>六項</strong> 分析工作：Rust、
  Actions、Python、JavaScript、/TypeScript、Java、/Kotlin 及 C#。GitHub 回報
  其事件為 `dynamic`；有效的預設設定配置仍然
  <strong>未經驗證</strong> (請參閱 [設定表格](#historical-security-alert-snapshot-and-local-applicability)).
- 在同一提交上重新本機執行，通過了 **50** 基礎設施回歸測試
  (下方較早的快照記錄了 49 項)。完整選取報告再次
  發現 **71** 個生態系統/目錄項目，涵蓋 **99** 受追蹤的
  資訊清單及 lockfile、 **28** 可執行單位，以及 **43** 由共用套件涵蓋的成員。
  由共用套件涵蓋的成員。

其後的初學者流程 PR 大多是文件更新，但其中四個
(#1323, #1325, #1329 及 #1332) 亦變更了 notebook、程式碼或測試，而
PR #1332 則變更了範例登錄檔。這些變更晚於模組
追蹤器的合併前證據；於 `main` 進行的成功託管執行已涵蓋這些變更。
該次執行不能證明提供者可即時存取、圖形工具或
輔助技術的行為、Windows token-file 私隱，或每個內嵌
文件範例。
Module 00、01 及 12 沒有託管執行單位；其證據是
上文記錄的較早本機及內嵌檢查，而非託管矩陣。

### 合併前的歷史證據

在較早的整合來源快照中， (`a76d99d1…`):

- **77** 原有 audit 候選項均有明確分類。
- **71** 發現的生態系統/目錄項目涵蓋 **99** 受追蹤的資訊清單
  及 lockfile。
- **28** 原生執行單位涵蓋自身及 **43** 共用套件
  成員；71 個項目沒有任何一個被悄然丟棄。
- **49** 基礎設施回歸測試均通過，包括實際的 Dependabot-YAML
  覆蓋範圍、獨立用戶端/分頁/輔助程式路由及受追蹤的 solution
  路徑。
- 重新產生的靜態清單找出 **72** 個相依項目聲明及
  個已解析的 **96** Python 檔案。語法解析並不等同執行程式。

這些數量採用不同且明確的分母。共用套件不會按每個生產專案重複計算。
工作流程不會執行所有內嵌 Markdown 範例；不得將 Module 01 獨立的四種語言證據
錯誤描述為託管矩陣覆蓋範圍。
錯誤描述為託管矩陣覆蓋範圍。

每個單位確切的安裝/建置/測試引數陣列均保存在
[範例登錄檔](../../.github/samples.json) 並在
[執行器文件](.github/scripts/README.md)中說明。缺少命令、非零
結束狀態及沒有發現測試，均會導致失敗，而非變成略過。

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

上述命令會建立本機選取報告；不要提交產生的記錄
或已驗證的匯出資料。Python 語法編譯並非套件建置，
而選取器成功亦不代表應用程式矩陣成功。

該 [首次整合執行][initial-ci] 因 Module 04 solution
路徑有誤，以及 Module 08 早期/缺少 10 個資訊清單而失敗。後者由
其遷移補上。第二次執行確認 solution 路徑有缺陷，並在 PR
1281 中修正，另加入在修正前便會失敗的回歸測試。 #1281 中修正，另加入在修正前便會失敗的回歸測試。
第二次執行的其他 28 項工作均通過，包括 Module 08 的/10 個替代項目。
該 [修正後的合併來源執行][final-ci] 驗證了合併前版本：
`a76d99d1…`: **成功，29 項工作中有 29 項通過**. 包括探索
及基礎設施工作，以及全部 **28 個原生執行單位**. 沒有任何工作處於
待處理、已取消、失敗或略過狀態，這是讀取最終結果時的情況。文件所述的
測試個案略過情況（例如即時資料庫個案）仍然適用；工作成功
並不代表具備即時整合覆蓋範圍，也不代表執行了每個內嵌文件範例。

### 整合歷程

各模組 PR 先以原生堆疊及獨立 PR 準備，然後合併
至 `main` ，日期為 2026 年 12 月 3 日。原有審查次序保留作
參考：

- 原生堆疊 **1287**: [#1278][pr1278] 然後 [#1284][pr1284].
- 原生堆疊 **1299**: [#1279][pr1279], [#1289][pr1289]，然後 [#1301][pr1301];
  Module 04 的 .NET 套件使用 Module 03 的輔助程式。
- 原生堆疊 **1300**: [#1277][pr1277] 然後 [#1290][pr1290].
- 其餘模組 PR 均為獨立項目。根目錄歷史文件的更新位於
  中 [#1280][pr1280]；本報告及 CI 基礎設施則位於
  [#1281][pr1281].

堆疊基礎/次序/head/佇列防護措施在註冊前已檢查，並在其後驗證精確的
後置條件。堆疊註冊本身 <strong>並沒有</strong> 自行合併
PR、啟用自動合併、撤銷警示、rebase 其他擁有者的分支，或更改
設定。後續合併記錄於 PR 歷史中。

## 文件及剩餘的操作人員工作

最初確認缺失的本機參照及已停用的目的地已
透過其所屬模組的 PR 修復或移除。替代連結已
核查，而非猜測。受存取限制的/條件式目的地仍然
明確標示為未經驗證。範圍限定的 lint 證據並不代表整個程式碼庫均無問題；
保留的格式問題（尤其是模組 01/02/至 04 及
部分進階內容中的長行）已在個別 PR 中披露。合併前完整的
Markdown 連結檢查已解決 **818 個本機參照** 於 **174
份文件中<strong>. 在 </strong>449 個外部目標中<strong>, </strong>441** 有 441 個成功；八個仍然
未經驗證，原因是遭拒的/條件式回應、網絡逾時，或兩個
GitHub 社交導覽頁面以匿名方式回傳 HTTP 404。錨點、原始 HTML、
執行階段 URL 及登入後的 UI 行為均未獲認證。另有一項僅限本機的檢查
在本次更新中對英文文件進行 (檢查 `translations/` 及
`translated_images/`) 找到 **1,520 個本機檔案參照** 於 **175 份文件中**
且沒有真正缺失的目標；唯一被標記的項目是程式碼圍欄的
誤報，位於 `03-GettingStarted/10-advanced/README.md`。該檢查採用不同的
計數方法，與上述歷史數字並不
可比較，而且沒有重新檢查外部連結；這些連結仍然 <strong>未經驗證</strong>
（以合併後狀態而言）。

每份經審閱後有所更改的英文 Markdown 原始檔均須重新翻譯。每個
模組及初學者旅程 PR 均列出確切的來源路徑；受限制的
最終 `retranslation-paths.json` 提供各個遷移 PR 的路徑總集。本次
更新亦更改了 `README.md`, `changelog.md` 及 `REMEDIATION_REPORT.md`.
請勿手動編輯產生的翻譯。在 `main` 提交 `5fea3b7`時，沒有提交
改動過 `translations/` 自 2026 年 12 月 2 日起，因此已翻譯的副本落後於
已合併的英文更改。只有 `samples-ci.yml` 在
`.github/workflows/`下受追蹤；翻譯工作流程所 `AGENTS.md` 參照的
並不存在於此 checkout 中。維護人員必須確認目前維護中的
Co-op Translator 流程，而不是假設已執行重新產生。

以下剩餘工作須由獲授權的維護人員或在獲批准的環境中完成：

1. PR 合併後，重新匯出所有分頁的警示資料，並執行新的
   原生安全公告掃描，再與上述歷史快照比較。
   不要把已合併的修補程式視為已關閉的警示。處理任何駁回操作前，
   先核對三項基準過時紀錄。
2. 確認 secret scanning、push protection、安全更新設定及
   實際 CodeQL 覆蓋範圍。敏感資料的報告請遵循 MSRC 流程。
3. 使用獲批准的資源及憑證完成即時 issuer/PKCE/CIMD、資料庫/RLS、模型、雲端/proxy、UI 及
   部署檢查。不要把 mock 或 loopback fixture
   視為上述整合。
4. 檢視上游 SDK 的限制及遭阻止的掃描器證據，並在作出
   全面符合規範的聲明前，核實完整的一致性測試套件。
5. 透過目前維護中的流程重新產生翻譯，並確認流程確實
   已執行，因為已合併的英文更改尚未反映在翻譯中。

**總結:** 遷移及初學者旅程的更改已合併至
`main`。在 `5fea3b7`時，託管的 Sample 驗證中有 (29 項工作中的 29 項) 及 CodeQL 的
(六項分析中的六項) 均成功；第一方教學範例已有目前可用的離線替代方案，
而剩餘差距亦有記錄。本報告並未重新查詢目前的
Security 分頁狀態：歷史快照中的 182 項未結警示早於合併，並非目前數目。
部署、掃描器及協定認證尚未
完成，亦未能 **確立。**.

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->