# MCP 課程驗證審核

> **歷史基線，2026 年 12 月 2 日:** 這份部分報告保留了
> 原有審核快照及樣本結果；這並非目前的遷移
> 狀態報告或安全認證。請參閱
> [修復報告](./REMEDIATION_REPORT.md) 以了解後續變更、目前的
> 驗證覆蓋範圍及剩餘阻礙。該配套報告將會
> 另外透過 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 其相對連結須待該 PR 整合後才會生效。
>
> **更正，2026 年 12 月 3 日:** 協調審核對
> 每筆記錄實際狀態的檢查發現，兩份包含 185 筆記錄的匯出資料均有
> **184 個未解決警示** (21 個嚴重、45 個高、96 個中、22 個低) 以及一個中等
> 警示已於 10 月 23 日、即本次審核前修復。獨立的
> 分頁查詢確認了這些狀態。184 個的推送橫幅數字是
> 正確的；返回 185 筆記錄並不代表有 185 個未解決警示。擬議修補程式不會被計作任何即時關閉的警示。
> 以下保留原始數字
> 作為歷史報告數據，而非修正後的目前狀態總數；請參閱
> [修復報告](./REMEDIATION_REPORT.md) 以查看最終核對結果。
> 已關閉的 Dependabot
> 警示、未解決的程式碼掃描警示及儲存庫公告均為零；這些數字並不能證明掃描器的覆蓋範圍。秘密掃描
> 返回 HTTP 404，而安全設定返回 HTTP 403
> 404，因此這些項目/仍屬
> 未經驗證 <strong>未經驗證</strong>. 未解決 PR 中的修補程式並非已即時關閉的警示。

## 執行摘要

**狀態：部分完成；並非安全認證.** 本次審核以
`main` 為起點，時間為 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` ，日期為 2026 年 12 月 2 日。
2026. 已排除產生的翻譯內容及已翻譯圖片。
修正說明指的是已準備好的提取要求，而非已
合併至 `main`.

目前的規格仍為 **2026-07-28**. 數個經測試的範例
使用該版本；八個經測試的 JavaScript/／TypeScript 伺服器仍協商使用
2025-11-25。這些是舊版相容性範例，並非目前協定的
實作。

兩份分頁 GitHub 快照均包含 **185 個未解決 Dependabot 警示**.
沒有關閉任何警示、合併任何提取要求或輪替任何秘密。由於無法存取秘密掃描；程式碼掃描警示的空白
回應並不能證明 CodeQL 涵蓋該儲存庫。
嚴重程度

| 之前的即時數量 | 之後的即時數量 | 本機已超出原有範圍的新項目 | 已在已審核的 main 中修復 | 本機仍受影響或尚未升級 | 嚴重 |
|---|---:|---:|---:|---:|---:|
| 高 | 21 | 21 | 4 | 2 | 15 |
| 中 | 45 | 45 | 36 | 0 | 9 |
| 低 | 97 | 97 | 89 | 1 | 7 |
| 總計 | 22 | 22 | 20 | 0 | 2 |
| 這些是 | 185 | 185 | 149 | 3 | 33 |

警示個體數 **而非獨特漏洞數。本機**, 範圍比較並不等同於 GitHub 解決警示、重新進行全面公告掃描，亦不能證明漏洞可被利用。GitHub 數字維持不變，直至
維護者合併適用變更並由 GitHub 重新計算警示為止。
受限制的配套報告包含 185 列的警示登記冊、原始
及最終版本比較、公告識別碼、修復群組、個別

阻礙及完整清單。原始已驗證警示匯出資料及
已刪減的秘密掃描候選結果不會提交至
這個公開儲存庫，這是刻意安排，
並且符合 **SECURITY.md
配套報告及指令證據會與審核工作階段一同保留。**, 基線 [已於](./SECURITY.md).
2026-12-02 UTC

## 查核官方來源

套件版本並非 **協定版本，而發佈公告亦不能證明範例可以建置。**. 元件
觀察到的最新穩定版本

| 來源及資格說明 | MCP 規格 | 規格 |
|---|---|---|
| 發佈 | 2026-07-28 | [變更記錄](https://modelcontextprotocol.io/specification), [。完整的分頁發佈歷史中沒有較新的發佈版本或 RC；2026-07-28-RC 早於正式發佈版本。](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [Python](https://modelcontextprotocol.io/specification/2026-07-28/changelog)官方發佈版本 |
| ；Python 3.10 或以上。 `mcp` | 2.3.0 | [TypeScript 分拆式 SDK](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)官方發佈版本 |
| ；client、server、core 及 server-legacy 是獨立套件。Node adapter 發佈版本為 2.1.2。 | 2.4.0 | [TypeScript 單體式 SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)官方發佈版本 |
| 。請勿安裝不存在的單體式 SDK 2.4.0。 `@modelcontextprotocol/sdk` | 1.32.2 | [C](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)官方發佈版本 |
| 。此處仍未驗證執行階段。# `ModelContextProtocol` | 2.4.0 | [Java SDK](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)官方發佈版本 |
| Spring AI | 2.2.0 | [官方發佈版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| 。Spring AI 與底層 Java SDK 的版本號不同。 | 2.1.0 | [Rust](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)官方發佈版本 |
| Go `rmcp` | 3.12.1 | [不存在](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| 在已審核的英文模組中找不到受追蹤的 Go 相依性清單。 | MCP Inspector | 2.17.0 發佈版本 |
| 官方發佈版本 | 。已設定的 npm 鏡像回報版本為 2.16.0；發佈同步情況及 Inspector 2.17.0 的執行均 | [未經驗證](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)授權 <strong>官方授權要求</strong>. |
| 安全最佳做法 | 2026-07-28 | [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 警示登記冊 | 2026-07-28 | [受限制的登記冊為每個即時警示列出一行，包括來源、](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 編號、GHSA

CVE、嚴重程度及所提供的 CVSS 分數、套件、生態系統、清單、
模組、受影響範圍、已修補版本、相依關係及範圍、/Dependabot PR、以 UTC 天數計的存續時間、基線版本、最終版本及處理結果。
缺失欄位會標示為
未經驗證
不作推斷。 **匯出資料包括所有頁面的未解決及已關閉 Dependabot 警示、未解決的**, 程式碼掃描警示及儲存庫公告。兩份快照均返回：

來源
觀察結果

| 未解決的 Dependabot 警示 | 185：179 個 npm、2 個 pip、4 個 Rust |
|---|---|
| 已關閉的 Dependabot 警示 | 未解決的程式碼掃描警示 |
| 0；掃描器是否啟用及語言覆蓋範圍未經驗證 | 0 |
| 未解決的秘密掃描警示 | 未經驗證：HTTP 404 |
| 已停用或無法存取 | <strong>儲存庫安全公告</strong>, 未解決的 Dependabot PR |
| 0；沒有可供審查或合併的 Dependabot PR | 0 |
| 相對於已審核的鎖定檔，三個即時警示已過時。 | 受限制的附錄記錄了確切證據，並建議先重新計算， |

再考慮 `main` 關閉警示。這些警示不會計入本次修復。
其他未解決群組均列明負責角色、明確阻礙及
臨時緩解措施；儲存庫並未指派任何個別負責人。 `inaccurate` 已準備的提取要求
範圍
提取要求

### 新近處理的原有警示個體數

| 限制 | 模組 02 npm | 全部 12 項 auth 測試均通過；這並不代表 npm audit 結果無問題。 | 模組 03 npm 及計算器 |
|---|---|---:|---|
| 兩個佔位測試指令失敗；basic-host 無法乾淨安裝；舊版 SDK 遷移尚未完成。 | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 模組 10 實驗室鎖定檔 |
| 亦移除了兩個已修補的孤立鎖定項目；並未執行外部 Git | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 桌面操作。 |
| 使用原生套件管理器進行解析。未變更的 npm 成品保留原有 SHA512 完整性值。 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Python 鎖定檔保留其原始公開成品 URL 及雜湊；其相依性圖與原生方式/重新產生的結果一致。沒有刻意加入依賴鏡像的登錄 URL。 |

模組 04 的相依性沒有淨變更：嘗試更新並未解決
其餘警示。
清單 `uv`
靜態清單包含
77 個候選樣本
實驗室根目錄

## 及相依性清單

，涵蓋模組 00 至 12。部分根目錄是總括式 **課程或內嵌程式碼實驗室；這並不表示有 77 個可獨立執行的/應用程式，亦不代表已窮盡列出每個程式碼圍欄中的片段。** 已偵測類型 **46
候選根目錄數** C
C
、Java、Python、Rust、TypeScript

<!-- audit:inventory-summary -->

| Java | JavaScript |
|---|---|
| Markdown# | 10 |
| 內嵌程式碼片段#Notebook | 1 |
| Python | 8 |
| Rust | 2 |
| TypeScript/受限制的清單提供所要求的每個根目錄欄位：模組、路徑、 | 16 |
| 語言、宣告的執行環境、MCP SDK 宣告及可用時的已解析版本、 | 1 |
| 提及及觀察到的協定版本、傳輸訊號、授權 | 19 |
| 審查狀態、測試偵測、README | 6 |
| 執行步驟審查狀態，以及按嚴重程度劃分的警示數量。 | 14 |

<!-- /audit:inventory-summary -->

關鍵字比對會明確標示為並非正確授權
或傳輸行為的證明。
固定版本及相容性決定
auth 範例中的目前 TypeScript 模組化套件解析為 SDK 2.4.0；/其清單版本範圍與該穩定版本系列相容。
經測試的單體式 SDK 1.x 範例仍屬舊版。遷移 imports、API、清單、用戶端及協定檢查前，請保留其標籤；
單靠 TypeScript 建置通過並不足夠。

### 個案研究中的 Python

- 限制可維持 Chainlit
  與 Semantic Kernel
- 的相容性。新近進行的受限解析已通過
  。如未測試整合便移除
  此限制，則屬
- 未經驗證 `<2` Rust/2.1.0 宣告落後於穩定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性及修復 `pip-audit`需要目前缺少的工具鏈；未套用未經測試的大版本升級。
  C **2.4.0 的宣告與觀察到的 SDK 基線相符，但套件還原、**.
- 建置、測試及協定執行仍 `rmcp` 未經驗證
  Inspector 相依項目包括較舊及預發佈的 SDK 元件。由於鏡像有差異，無法聲稱已安裝最新的 Inspector。
  受限制的附錄包含來源程式碼行的固定版本索引及相關決定。
- 文案提及的版本不會自動視為強制相依性限制。# 規格符合性
  以下狀態適用於 <strong>所引用的證據</strong>.
- 而非儲存庫中的每次出現。正確的文件說明與執行階段符合性是兩回事。
  要求

評估
檔案

## 行數證據

資格說明 <strong>無狀態核心及要求中繼資料</strong>, 指南說明正確；舊版程式碼仍然存在
七項現代 Python 探索檢查均已通過；八個經測試的 JS

<!-- audit:conformance -->

| TS 目標仍使用舊版握手。 | 探索及版本錯誤 | 指南說明正確，現代子集已測試/七個目標均以 -32022 拒絕不支援的版本。 | 路由標頭及已移除的 GET |
|---|---|---|---|
| 可恢復性 | 指南說明正確；其他 HTTP 範例未經驗證 | `01-CoreConcepts/mcp-2026-07-28.md:73` | Auth HTTP 測試已通過；未有儲存庫範圍的 HTTP 符合性聲明。/MRTR 輸入要求及回應 |
| 已修正錯誤範例 | 範例現使用 method | `01-CoreConcepts/mcp-2026-07-28.md:73` | params 及物件結構描述；已根據 MCP 2.3.0 類型驗證 InputRequiredResult。 |
| 必需的 resultType/已補充缺失說明；已測試子集正確 | 所有觀察到的現代 smoke 回應均包含 complete。 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 已移除的 ping 及 logging |
| setLevel | 已補充缺失說明 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 已記錄每個要求的日誌級別；未有全面測試這些方法是否不存在。/Tasks 及擴充功能 |
| 指南說明正確；已修正 study-guide 標籤 | 未有完整執行實驗性的 Tasks 整合。 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 快取欄位及確定性清單 |
| 已修正不完整的說明；已觀察到經測試子集/已檢查現代可快取的 smoke 回應；同一程序中的重複工具清單均保留原有次序。 | 缺少資源錯誤 -32602 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 指南說明正確；執行階段錯誤覆蓋範圍未經驗證 |
| 並未聲稱已測試每個伺服器的缺少資源分支。 | 需求 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 評估 |
| 檔案 | 行數證據 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 資格說明 |
| 無狀態核心及要求中繼資料 | 指南說明正確；舊版程式碼仍然存在 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 七項現代 Python 探索檢查均已通過；八個經測試的 JS TS 目標仍使用舊版握手。 |
| 3.14 抽樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由提供者支援的替代呼叫在沒有憑證時未經驗證。 |
| 5.4 根目錄 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明確指出根目錄並非存取控制機制。 |
| 5.6 抽樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調整/未有窮盡執行提供者範例。 |
| 明確的跨呼叫控制代碼 | 指南中正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記錄呼叫者繫結、每項操作授權、到期及撤銷。 |
| 主機/用戶端/伺服器/模型術語 | 抽查核心定義正確；整體審查未經驗證 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主機會建立用戶端元件；模型意圖本身並不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標在 2026-07-28 接受了探索，並拒絕不受支援的
版本，該版本帶有 `-32022`；八個 JavaScript/TypeScript 目標則協商採用舊有的
等效版本。此外，重複 `tools/list` 要求在各個受測程序內的排序穩定。
這並不能證明不同實例之間的排序，亦不能證明所有
一致性測試套件情境均符合要求。

## 抽樣結果

<strong>通過</strong> 以下表示指定檢查已通過，並不代表所有要求的
端對端情境都已通過。 <strong>已修正</strong> 表示已重現並修正
缺陷。 <strong>失敗</strong> 表示已執行的檢查未通過。 <strong>受阻</strong> 表示所需
測試範圍尚未完整。以下是完整的逐根目錄對照表。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件失敗 | 失敗 | 建置已通過；所宣告的測試只是失敗的佔位測試 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件失敗 | 失敗 | 建置已通過；所宣告的測試只是失敗的佔位測試 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件失敗 | 受阻 | 由於所需的鏡像成品無法取得，乾淨安裝受阻 |
| `03-GettingStarted/samples/csharp/src` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/java/calculator` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已重現並修正 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `03-GettingStarted/samples/python` | stdio 通過 (2026-07-28)；2 項 pytest 測試及直接通訊協定/函式檢查通過 | 通過 | Calculator stdio 檢查已通過；並非一般性一致性認證 |
| `03-GettingStarted/samples/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已重現並修正 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 項 unittest 測試通過 | 通過 | 已測試文件所述的本機可靠性演練；不聲稱已整合託管服務 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 受阻 (2026-07-28) | 受阻 | 探索/模擬天氣測試已通過；刻意沒有呼叫外部 Git 和 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅 README 乾淨設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/08-Testing` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 未經驗證的執行階段；僅有靜態清單 | 受阻 | 未完整執行所需的乾淨 README 專用設定、執行階段/工具呼叫或整合測試 |

<!-- /audit:sample-results -->

### 指令及觀察到的輸出

| 檢查項目 | 指令 | 觀察到的證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中逐一執行： `npm ci --ignore-scripts --no-audit --no-fund`；已宣告的建置，以及有提供時已宣告的測試 | 14 組指令通過，3 組失敗。大部分專案沒有測試。刻意停用了生命週期指令碼，因此並非逐一實際執行所有 README 設定程序。 |
| 計算機回歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者均通過。修正前，標準輸出中的啟動文字導致 JSON 解析失敗。已檢查全部四個算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 及 `npm test` | 建置及 12 項測試通過。未測試外部授權提供者的登入。 |
| Python 計算機 | `python -m pytest -q`；現有 `test_calculator.py` | 兩項 pytest 測試及直接協定/函式檢查均通過。 |
| 可靠性 sidecar | `python -m unittest discover` 位於其範例目錄內 | 六項測試通過，包括失敗後/重新啟動/及並行處理案例。 |
| Stdio 協定冒煙測試 | 工作階段本機 `smoke-stdio.py` 啟動每部伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審核的安全工具呼叫、公開的資源/範本及提示。亦檢查了所需的新版 `resultType` 及快取欄位。 |
| Python 語法 | 以解析方式檢查所有受追蹤的英文 Python 檔案 `ast.parse` | 已解析 39 個檔案。這並不能證明執行階段正確。 |
| 實驗室鎖定檔還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 已還原兩份最終標準鎖定檔；每份各有 38 個套件。冒煙檢查使用的正是這些實驗室環境。 |

進階 TypeScript 及 MCP Apps my-app 專案可成功建置，但其已宣告的
測試指令碼是失敗的佔位內容。Basic-host 無法完成乾淨
安裝，因為已設定的鏡像對所需成品回傳 404。
不要悄悄移除這些失敗項目，亦不要聲稱這些範例已全面測試。

隔離的審核工具使用了 Node 24.23.0 及 Python 3.13.14。主機
有 .NET 執行階段，但沒有 .NET SDK；亦沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器及即時協定檢查均 <strong>未經驗證</strong>.
沒有在共用機器上作出全域執行階段變更。

依賴雲端的程式碼、模型退役/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為仍然 <strong>未經驗證</strong>.
沒有提供任何憑證。不得假設部署別名就是
標準模型 ID。並非所有 README 程式碼片段都已編譯或與
實作比對，亦未有為所有實驗室補上缺少的冒煙測試。

## 安全性調查結果

### 內容審查

該 [來源安全指南](./02-Security/mcp-security-best-practices.md)
已涵蓋權杖受眾驗證、不轉送、與呼叫者綁定的控制代碼、
最低權限、輸入邊界、工具定義變更及代理同意。
該 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與用戶端/授權伺服器的職責，
優先採用 CIMD、記錄 PKCE 及 SSRF 控制措施，並已測試 JWT 和
範圍測試。這些觀察並非對所有安全性程式碼片段的全面審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 已在驗證設定中提供；即時提供者流程未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料及資源指示器 | 驗證指引中已提供；跨提供者互通性未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受眾驗證 / 不轉送 | 已提供；JWT/驗證範例中的範圍測試通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 簽發者驗證 | 已修正有條件的缺少簽發者規則；用戶端瀏覽器流程未經驗證 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已提供；機制分類已測試 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理人 | 已提供；完整代理實作未經驗證 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 已記錄為授權伺服器的職責；實作涵蓋範圍未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段及控制代碼劫持 | 已涵蓋控制代碼；所有保留的舊版工作階段未經驗證 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒及 rug pull | 邊界/已提供中繼資料變更控制；成效未經驗證 | `02-Security/mcp-security-best-practices.md:76` |
| 最低權限及輸入驗證 | 已提供；並不代表所有內嵌範例都已強制執行這些措施 | `02-Security/mcp-security-best-practices.md:83` |
| 迴圈本機 / 來源 / DNS 重新繫結 | 所有 HTTP 範例均未經驗證 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 秘密處理及權杖/PII 記錄 | 掃描器涵蓋範圍有限；歷史記錄及所有記錄路徑均未經驗證 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 及資料庫 RLS | 已檢查選取的文字；租戶隔離及即時身分流程未經驗證 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已修正的教學文字說明了有條件的缺少`iss` 簽發者拒絕規則、
受完整性保護的 MRTR 狀態，以及每次控制代碼操作都要進行授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需進行執行階段及逐行語義審查。本文不聲稱
所有授權、shell、SQL、檔案路徑、Origin、權杖記錄或 PII 處理
都是安全的。

### 程式碼審查涵蓋範圍

此環境可用的安全性審查輔助工具只接受已變更的
檔案，並在初始差異為空時拒絕審查基線。因此
其空差異回應 <strong>並非</strong> 基線漏洞評估。
本文沒有聲稱已獨立確認任何新的基線原始碼漏洞。

| # | 嚴重程度 | 檔案 | 行號 | 漏洞 | 信心程度 |
|---|----------|------|-------|---------------|------------|

空白表格表示 **基線審查未完成，**, 並不代表儲存庫沒有風險。
已在受限制的警示登記冊中完整列出已知依賴項警示。
可能敏感的原始碼調查結果必須依循 MSRC 流程處理，而非提交公開議題。

### 依賴項及秘密掃描器

| 掃描器 | 結果 | 涵蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試檢查全部 17 份 npm 清單；設定的審核服務廣泛回傳 HTTP 429，因而受阻 | 其後成功執行的 auth 專案審核仍回報一項尚未解決的已知公告。直接連接 registry 時 TLS 失敗。失敗不代表沒有漏洞；新公告的涵蓋情況仍未經驗證。 |
| `pip-audit` | 全部五份 Python 清單中均沒有已知漏洞；/已審查各項解析目標 | 計算機環境、進階 requirements、受限制的案例研究 requirements，以及兩個完全凍結的實驗室環境。工具環境中原本過時的 pip 已在隔離環境內升級，並重新審核。這些是新解析的依賴項或指定的精確環境檢查，並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未經驗證</strong> | `dotnet list package --vulnerable --include-transitive` 需要目前缺少的 SDK。 |
| OWASP dependency-check | <strong>未經驗證</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未經驗證</strong> | Rust/缺少 Cargo 工具。仍有四項 Rust 警示已記錄。 |
| `govulncheck` | 不適用 | 未偵測到 Go 清單。 |
| Gitleaks 8.30.1 | 工作樹中有三項已遮蓋資料的候選項目 | 私人分流審查發現一項非秘密的 shell 替換，以及兩個已過期的文件 JWT。簽章有效性及這些權杖目前是否仍會獲接受，均未經驗證；沒有任何一項確認為有效憑證。已排除產生的翻譯、依賴項及建置產物。未掃描 Git 歷史記錄。 |

已完成的補充掃描未確認除即時登記冊以外的新增應用程式公告。
原生掃描未完成，因此這並不能
證明 GitHub 已找出所有問題。如果候選項目是真實憑證，請視之為已遭洩露：
擁有人必須立即輪替憑證，並決定是否重寫歷史記錄。
不要將權杖值複製到議題、PR 或本報告中。

### 儲存庫安全設定

僅檢查設定；沒有更改任何設定。

| 設定 | 觀察結果 | 建議採取的行動 |
|---|---|---|
| Dependabot 警示 | 可正常讀取 185 項即時警示；設定端點回傳 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未經驗證：HTTP 404** | 需要管理員驗證；沒有開啟中的 Dependabot PR 並不能證明已停用更新。 |
| 版本更新 | 沒有追蹤到 `.github/dependabot.yml` 或 `.yaml` 發現 | 維護者審查後，為每個清單目錄及生態系統加入涵蓋範圍。 |
| CodeQL 預設設定/語言 | **未經驗證：HTTP 403**, 需要管理員授權；未找到受追蹤的 CodeQL 工作流程 | 確認目前設定，以及涵蓋現有語言的範圍。 |
| 秘密掃描/推送保護 | <strong>未經驗證</strong>: 警示端點回傳 404；回應中沒有儲存庫安全設定 | 管理員必須區分功能已停用與存取權不足。 |
| 私人漏洞回報 | API 明確回傳 `enabled: false` | 與維護者確認政策；文件列明的回報途徑為 MSRC。未經批准，不要啟用與之競爭的回報途徑。 |

## 文件問題

連結檢查器解析了 **158 份英文 Markdown 檔案，**, 並找出 **599 個本機
連結出現位置，** 以及 **601 個不重複的外部目標，** 以上均在新增報告之前。
檢查器找到 583 個現有本機路徑及 16 個缺失路徑出現位置。外部
結果包括 530 個可連線目標、34 個 HTTP 404/（經 GET 確認）及 410 個候選項目、
27 個未經驗證的 HTTP 回應、9 個網絡故障，以及 1 個略過的範例/本機 URL。
需要驗證或視乎情境而定的 404，未必代表資源已退役。

<!-- audit:links -->

| 來源 | 目標 | 調查結果 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 回傳 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 回傳 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 回傳 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 回傳 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 回傳 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 回傳 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 回傳 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 回傳 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 回傳 404；替代項目未經驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 回傳 404；替代項目未經驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 回傳 404；替代項目未經驗證 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 回傳 404；替代項目未經驗證 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 回傳 404；替代項目未經驗證 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 回傳 404；替代項目未經驗證 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；替代項目未驗證 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；替代項目未驗證 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；替代項目未驗證 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；替代項目未驗證 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；替代項目未驗證 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；替代項目未驗證 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；替代項目未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；替代項目未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；替代項目未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；替代項目未驗證 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；替代項目未驗證 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；替代項目未驗證 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；替代項目未驗證 |

<!-- /audit:links -->

原始 HTML 連結、標題錨點、動態產生的 URL，以及位於
圍欄程式碼範例內的 URL，均未經全面檢查。受限制的證據保留了
所有 URL/來源對應關係。沒有單純為了消除檢查結果而猜測替代 URL
。

根目錄 README 和學習指南現已連結至此審核，並區分舊版範例與目前的 SDK 支援情況。變更記錄記載了這些修正。
變更記錄記載了這些修正。
兩份計算器 README 說明了其實際的舊版通訊協定、測試及 stderr 要求。其他程式碼片段和完整課程表
尚未逐一對照所有已變更的相依項目進行全面核對。
尚未逐一對照所有已變更的相依項目進行全面核對。

PR #1279 將 first-server、client 和 LLM-client TypeScript README 中的最低 Node.js 版本
提升至 Node.js 20，以配合已鎖定版本的 Hono adapter，而非承諾支援 Node.js 18。這些專案中所有已鎖定的 Node 引擎版本範圍
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上實際執行。
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上實際執行。

## 優先處理的補救措施

| 優先級 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 嚴重 | 審閱並合併三個範圍明確的 PR，然後再次查詢警示；不要假設警示會自動關閉 | 模組 02、03、10 維護者 | M |
| 嚴重 | 處理其餘警示群組並驗證每條受影響路徑；受限制的登記冊列出了阻礙因素 | 模組 03、04、10 及 Rust 範例維護者 | L |
| 高 | 私下分流可能的秘密資料，以及無法存取的秘密掃描警示；只有確認是真實憑證時才輪換 | 程式碼庫安全負責人、憑證負責人 | M |
| 高 | 完成基準原始碼安全審查、原生生態系統掃描、HTTP 檢查、雲端/資料庫檢查，以及僅根據 README 進行的全新安裝 | 所有範例負責人 | L |
| 高 | 以通訊協定層級的回歸測試遷移舊版 SDK 範例；在驗證完成前保留明確的舊版標籤 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並補上缺少的冒煙測試；完成每個範例的執行證據 | 模組 03 及其餘實驗課 | L |
| 中 | 在有理據地解除警示前，先根據預設分支的相依項目圖核對三個過時警示 | 程式碼庫安全管理員 | S |
| 中 | 確認安全設定，並在維護者審閱下加入版本更新覆蓋範圍 | 程式碼庫管理員 | M |
| 低 | 修復已確認的本機連結，並核實外部 404 候選連結的替代項目 | 模組 02 至 12 及根目錄導覽 | M |
| 低 | 已批准的英文原始內容變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需要人工決定的事項

- 為尚未解決的警示群組及未完成的範例執行工作
  指定負責人；本報告中的角色並非指派給具名人士。
- 決定是否保留舊版課程，或投入資源完成經全面驗證的 SDK 遷移。
- 恢復對無法取得的已修補成品的存取權，或在相容性審查後選擇受支援的
  替代項目。切勿略過憑證檢查。
- 只有在檢視受限制的適用性
  證據後，才決定是否解除警示；本次並未解除任何警示。
- 如確認任何可能的秘密資料屬實，請輪換該資料，並決定是否需要
  重寫歷史紀錄。本次沒有嘗試輪換憑證或執行破壞性的歷史紀錄操作。
- 請管理員核實無法存取的掃描器設定，並決定
  根據 MSRC 政策停用私人報告是否屬有意安排。
- 透過安全渠道提供已批准的雲端/資料庫測試環境及憑證，以便完成
  其餘即時驗證。

## 證據與結論

審核工作階段保留了附有時間戳記的警示匯出資料，包括變更前/後的資料、API 錯誤、
官方版本中繼資料、清單和 pin JSON、npm 指令記錄、
`pip-audit` 輸出、精確的 stdio 請求檢查結果、連結檢查結果，以及一份
已編輯的 Gitleaks 報告。受限制的附屬文件引用了這些資料
而沒有提交憑證或原始的已驗證安全紀錄。

**符合最新 MCP 規格：部分符合。所有範例均可正常運作：
尚未證實。安全性：尚未證實.** 基準狀況已更新，並已修正
特定教學及計算器缺陷，但觀察到的八個
伺服器仍使用舊版通訊協定，而大量執行及/安全性覆蓋範圍
仍未驗證。最後一次即時查詢仍有 **185 項未解決的 Dependabot 警示：
21 項嚴重、45 項高、97 項中，以及 22 項低**. 三個 PR 在本機將 149 個原有
警示項目移出其回報的版本範圍；另外三項即時警示
在經審核的 main 中早已解除，而本機仍有 33 項受影響或尚未補救
。秘密掃描的數量未知，並非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->