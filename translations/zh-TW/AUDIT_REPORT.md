# MCP 課程驗證稽核

> **歷史基準，2026 年 12 月 2 日:** 這份部分報告保留了
> 原始稽核快照與範例結果；這不是目前的遷移
> 狀態報告或安全許可。請參閱
> [修正報告](./REMEDIATION_REPORT.md) 以了解後續變更、目前的
> 驗證涵蓋範圍及尚待排除的阻礙。該配套報告將
> 另行透過 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 提供；其相對連結必須等該 PR 合併後才能使用。
>
> **更正，2026 年 12 月 3 日:** 協調稽核對
> 每筆記錄實際狀態的檢查發現，兩份含 185 筆記錄的匯出資料都包含
> **184 個未結警示** (21 個重大、45 個高、96 個中、22 個低) 以及一個中等
> 警示，該警示已於 10 月 23 日、也就是本次稽核前修復。獨立的
> 分頁查詢確認了這些狀態。推播橫幅顯示的 184 筆數量是
> 正確的；傳回 185 筆記錄不代表有 185 個未結警示。提議中的修補程式
> 未被計為任何即時結案。下方保留原始數量
> 作為歷史報告，而非更正後的目前狀態總數；請參閱
> [修正報告](./REMEDIATION_REPORT.md) 以了解最終核對結果。
> 已關閉的 Dependabot
> 警示、未結的程式碼掃描警示及儲存庫公告均回傳
> 零筆；這些數量並不能證明掃描器涵蓋範圍。機密掃描
> 回傳 HTTP 404，而安全性設定回傳 HTTP 403/404，因此這些項目
> 仍 <strong>未驗證</strong>. 未結 PR 中的修補程式不代表即時警示已結案。

## 執行摘要

**狀態：部分完成；非安全許可.** 本次稽核以
`main` 於 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026 年 12 月 2 日為起點，
2026. 不包含產生的翻譯與已翻譯的圖片。
修正說明指的是已準備好的提取要求，而非已
合併至 `main`.

目前的規格仍是 **2026-07-28**. 數個受測範例
使用該版本；八個受測 JavaScript/／TypeScript 伺服器仍協商
2025-11-25。這些是舊版相容性範例，不是目前協定的
實作。

兩份分頁式 GitHub 快照均包含 **185 個未結 Dependabot 警示**.
沒有警示被關閉、沒有提取要求被合併，也沒有機密遭輪替。
無法存取機密掃描；程式碼掃描警示的空白回應
不能證明 CodeQL 涵蓋此儲存庫。

| 嚴重性 | 即時：先前 | 即時：之後 | 在本機已脫離原始受影響範圍 | 在受稽核的主要分支中已無問題 | 在本機仍受影響或尚未升級 |
|---|---:|---:|---:|---:|---:|
| 重大 | 21 | 21 | 4 | 2 | 15 |
| 高 | 45 | 45 | 36 | 0 | 9 |
| 中 | 97 | 97 | 89 | 1 | 7 |
| 低 | 22 | 22 | 20 | 0 | 2 |
| 總計 | 185 | 185 | 149 | 3 | 33 |

這些是 <strong>警示執行個體數</strong>, 而非不重複的漏洞。受影響範圍的本機
比對並不等於 GitHub 已解決、重新執行完整公告掃描，
或已證明可被利用。除非
維護者合併適用的變更，且 GitHub 重新計算警示，否則 GitHub 的數量不會改變。

限制存取的配套報告包含 185 列的警示登錄表、原始
與最終版本比對、公告識別碼、修正群組、個別
阻礙事項及完整清冊。原始的已驗證警示匯出資料與
經遮蔽的機密掃描候選項目，刻意不 **提交至此
公開儲存庫**, 以遵守 [SECURITY.md](./SECURITY.md).
配套報告與命令執行證據會隨稽核工作階段一併保留。

## 基準

已於以下日期查核官方來源： **2026-12-02 UTC**. 套件版本不等於
協定版本，發布公告也不能證明範例能成功建置。

| 元件 | 觀察到的最新穩定版本 | 來源與資格說明 |
|---|---|---|
| MCP 規格 | 2026-07-28 | [規格](https://modelcontextprotocol.io/specification), [發布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。完整的分頁發布歷史中沒有更新的發布版本或 RC；2026-07-28-RC 早於正式發布版本。 |
| Python `mcp` | 2.3.0 | [官方發布版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)；Python 3.10 或更新版本。 |
| TypeScript 分拆式 SDK | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)；client、server、core 與 server-legacy 是個別套件。Node adapter 發布版本為 2.1.2。 |
| TypeScript 單體式 `@modelcontextprotocol/sdk` | 1.32.2 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。請勿安裝不存在的單體式 SDK 2.4.0。 |
| C# `ModelContextProtocol` | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。此處仍未驗證執行階段的執行情況。 |
| Java SDK | 2.2.0 | [官方發布版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [官方發布版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AI 與底層 Java SDK 的版本號不同。 |
| Rust `rmcp` | 3.12.1 | [官方發布版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 不存在 | 在受稽核的英文模組中，未找到受追蹤的 Go 相依性資訊清單。 |
| MCP Inspector | 2.17.0 發布版本 | [官方發布版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。設定的 npm mirror 回報 2.16.0；發布版本是否一致，以及 Inspector 2.17.0 的執行情況均 <strong>未驗證</strong>. |
| 授權 | 2026-07-28 | [官方授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 安全最佳實務 | 2026-07-28 | [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 警示登錄表

限制存取的登錄表為每個即時警示各列一筆，包含來源、
編號、GHSA/CVE、嚴重性及提供的 CVSS 分數、套件、生態系統、資訊清單、
模組、受影響範圍、已修補版本、相依關係與範圍、
Dependabot PR、以 UTC 天數計算的存續時間、基準版本、最終版本及處置方式。
缺漏欄位會標示為 <strong>未驗證</strong>, 而非推測填寫。

匯出資料包含所有頁面的未結與已關閉 Dependabot 警示、未結的
程式碼掃描警示，以及儲存庫公告。兩份快照均回傳：

| 來源 | 觀察結果 |
|---|---|
| 未結 Dependabot 警示 | 185：179 個 npm、2 個 pip、4 個 Rust |
| 已關閉 Dependabot 警示 | 0 |
| 未結程式碼掃描警示 | 0；掃描器是否啟用及語言涵蓋範圍未驗證 |
| 未結機密掃描警示 | **未驗證：HTTP 404**, 已停用或無法存取 |
| 儲存庫安全公告 | 0 |
| 未結 Dependabot PR | 0；沒有可供審查或合併的 Dependabot PR |

相較於受稽核的 lockfiles，有三個即時警示已過時。 `main` 限制存取的附錄記錄了
確切證據，並建議在考慮
關閉警示前重新計算。這些項目不計入本次修正。 `inaccurate` 這些項目不計入本次修正。
其他尚未解決的群組均指定了負責角色、明確的阻礙事項及
暫行緩解措施；儲存庫尚未指派任何個人負責。

### 已準備的提取要求

| 範圍 | 提取要求 | 原始警示中新增處理的執行個體數 | 限制 |
|---|---|---:|---|
| 模組 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 全部 12 項 auth 測試皆通過；這不代表 npm-audit 結果乾淨。 |
| 模組 03 npm 與計算器 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 兩個佔位測試命令失敗；basic-host 無法乾淨安裝；舊版 SDK 遷移尚未完成。 |
| 模組 10 實驗室鎖定檔 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 另外也移除了兩筆已修補但孤立的鎖定檔項目；並未執行外部 Git/desktop 操作。 |

使用原生套件管理程式解析相依性。未變更的 npm 成品保留了既有 SHA512 完整性
值。Python 鎖定檔保留原始
公開成品 URL 與雜湊；其相依性圖與原生 `uv`
重新產生的結果相符。刻意未加入任何 mirror 專用的登錄檔 URL。
模組 04 的相依性沒有淨變更：嘗試更新並未解決
其餘警示。

## 清冊

靜態清冊包含 **77 個候選範例/實驗室根目錄** 以及 **46
相依性資訊清單** 涵蓋模組 00 至 12。部分根目錄是上層
課程或內嵌程式碼實驗室；這並不表示有 77 個可獨立執行的
應用程式，也不代表已詳盡列出每個程式碼區塊。

<!-- audit:inventory-summary -->

| 偵測到的類型 | 候選根目錄 |
|---|---|
| C# | 10 |
| C#、Java、Python、Rust、TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/內嵌程式碼片段 | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

限制存取的清冊提供所要求的逐根目錄欄位：模組、路徑、
語言、宣告的執行階段、MCP SDK 宣告及可取得時的解析版本、
提及與觀察到的協定版本、傳輸方式訊號、授權
審查狀態、測試偵測結果、README/執行步驟審查狀態，以及各嚴重性警示數量
。關鍵字比對明確不代表已證明授權或傳輸
行為正確。

### 版本固定與相容性決策

- auth 範例中的目前模組化 TypeScript 套件解析為 SDK 2.4.0；
  其資訊清單範圍與該穩定版本系列相容。
- 受測的單體式 SDK 1.x 範例仍屬舊版。應保留其標籤，直到
  匯入、API、資訊清單、用戶端及協定檢查一併遷移；單靠
  TypeScript 建置通過並不足夠。
- 案例研究中的 Python `<2` 上限保護 Chainlit/與 Semantic Kernel
  的相容性。新近的受限解析已通過 `pip-audit`。移除
  上限但未實際測試整合屬於 <strong>未驗證</strong>.
- Rust `rmcp` 2.1.0 宣告落後於穩定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性與修正
  需要目前缺少的工具鏈；未套用未經測試的主要版本升級。
- C# 宣告的 2.4.0 與觀察到的 SDK 基準相符，但套件還原、
  建置、測試與協定執行仍 <strong>未驗證</strong>.
- Inspector 相依項目包含較舊及預發布版的 SDK 元件。
  mirror 差異使我們無法聲稱已安裝最新的 Inspector。

限制存取的附錄包含來源行版本固定索引與相關決策。
文件中的敘述不會自動視為已強制執行的相依性上限。

## 規格符合性

以下狀態適用於 <strong>引用的證據</strong>, 而非儲存庫中的
每一處。文件正確不等於執行階段符合規範。

<!-- audit:conformance -->

| 要求 | 評估 | 檔案/行號證據 | 資格說明 |
|---|---|---|---|
| 無狀態核心與請求中繼資料 | 指南正確；舊版程式碼仍存在 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七項現代 Python 探索檢查通過；八個受測 JS/TS 目標仍使用舊版交握流程。 |
| 探索與版本錯誤 | 指南與受測的現代子集皆正確 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七個目標均以 -32022 拒絕不支援的版本。 |
| 路由標頭與已移除的 GET/可恢復性 | 指南正確；其他 HTTP 範例未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP 測試通過；沒有全儲存庫層級的 HTTP 符合性判定。 |
| MRTR 輸入請求與回應 | 已更正錯誤範例 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 範例現在使用 method/params 和物件結構描述；已根據 MCP 2.3.0 型別驗證 InputRequiredResult。 |
| 必要的 resultType | 已補上缺少的說明；受測子集正確 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 所有觀察到的成功現代 smoke 回應均帶有 complete。 |
| 已移除的 ping 與 logging/setLevel | 已補上缺少的說明 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 已記錄每個請求的記錄層級；未完整測試這些方法是否不存在。 |
| 工作與擴充功能 | 指南正確；已更正學習指南標籤 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 未完整執行實驗性 Tasks 整合。 |
| 快取欄位與確定性清單 | 已更正不完整的說明；觀察到受測子集符合預期 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 已檢查現代可快取 smoke 回應；同一程序內重複的工具清單維持順序。 |
| 缺少資源錯誤 -32602 | 指南正確；執行階段錯誤涵蓋範圍未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 並未聲稱已測試每個伺服器的缺少資源分支。 |
| 3.14 取樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由提供者支援的替代呼叫在未提供認證資訊時，狀態為 UNVERIFIED。 |
| 5.4 根目錄 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明確指出根目錄不是存取控制機制。 |
| 5.6 取樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調校/提供者範例未全部執行。 |
| 明確的跨呼叫控制代碼 | 指南中的內容正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記載呼叫端綁定、逐項操作授權、到期及撤銷。 |
| Host/client/server/model 術語 | 抽樣的核心定義正確；整體審查狀態為 UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host 會建立 client 元件；model 意圖本身並不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標於 2026-07-28 接受了探索，並拒絕了不支援的
版本，使用 `-32022`；八個 JavaScript/TypeScript 目標則協商使用舊版
等效方案。重複 `tools/list` 請求在各自受測程序內的順序一致。這並不能證明跨執行個體的順序，也不能涵蓋所有
相容性測試套件情境。
相容性測試套件情境。

## 抽樣結果

**PASS** 以下表示指定檢查已通過，不代表所有要求的
端對端情境都已通過。 **FIXED** 表示已重現並修正的
缺陷。 **FAIL** 表示已執行的檢查未通過。 **BLOCKED** 表示必要的
測試涵蓋範圍尚未完整。以下列出完整的逐根目錄矩陣。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/java` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/server` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件 FAIL | FAIL | 建置通過；宣告的測試是會失敗的佔位項目 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件 FAIL | FAIL | 建置通過；宣告的測試是會失敗的佔位項目 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件 FAIL | BLOCKED | 因必要的鏡像產物無法取得，乾淨安裝受阻 |
| `03-GettingStarted/samples/csharp/src` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/samples/java/calculator` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/samples/javascript` | npm 套件 PASS；stdio PASS (2025-11-25) | FIXED | 已修正重現的 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28)；2 項 pytest 測試及直接通訊協定/函式檢查 PASS | PASS | Calculator 的 stdio 檢查通過；不代表一般性的相容性認證 |
| `03-GettingStarted/samples/rust` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `03-GettingStarted/samples/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | FIXED | 已修正重現的 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件 PASS；stdio PASS (2025-11-25) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 項 unittest 案例 PASS | PASS | 已測試文件所述的本機可靠性演練；未宣稱整合託管服務 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | stdio 冒煙測試通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | 探索/模擬天氣測試通過；刻意未呼叫外部 Git 和 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件 PASS | BLOCKED | 建置/安裝檢查通過；完整範例/整合涵蓋範圍仍不完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行階段未驗證；僅完成靜態盤點 | BLOCKED | 必要的僅依 README 進行的全新設定、執行階段/工具呼叫或整合尚未完整測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/08-Testing` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 執行階段未驗證；僅進行靜態盤點 | 受阻 | 未完整執行必要的乾淨 README-only 設定、執行階段/工具呼叫或整合測試 |

<!-- /audit:sample-results -->

### 命令與觀察到的輸出

| 檢查項目 | 命令 | 觀察到的證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中各自執行： `npm ci --ignore-scripts --no-audit --no-fund`、已宣告的建置，以及有測試時執行已宣告的測試 | 14 組命令通過，3 組失敗。大多數專案沒有測試。刻意停用了生命週期指令碼，因此並未逐一實際執行每項 README 設定程序。 |
| 計算機迴歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者皆通過。修正前，stdout 中的啟動文字會導致 JSON 剖析失敗。已檢查全部四個算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 與 `npm test` | 建置及 12 項測試通過。未測試外部授權提供者的登入。 |
| Python 計算機 | `python -m pytest -q`；現有的 `test_calculator.py` | 兩項 pytest 測試及直接的協定/函式檢查皆通過。 |
| 可靠性 sidecar | `python -m unittest discover` 在其範例目錄中 | 六項測試通過，包括失敗/重新啟動/及並行處理案例。 |
| Stdio 協定冒煙測試 | 工作階段本機 `smoke-stdio.py` 啟動每部伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審查的安全工具呼叫、公開的資源/範本與提示。已檢查必要的新式 `resultType` 及快取欄位。 |
| Python 語法 | 使用以下方式剖析所有已追蹤的英文 Python 檔案： `ast.parse` | 已剖析 39 個檔案。這不能證明執行階段正確性。 |
| 實驗室鎖定檔還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 已還原兩個最終標準鎖定檔；各有 38 個套件。冒煙測試使用這些確切的實驗室環境。 |

進階 TypeScript 與 MCP Apps my-app 專案可建置，但其已宣告的
測試指令碼是失敗的佔位項目。basic-host 無法完成乾淨
安裝，因為設定的鏡像對必要成品回傳 404。
請勿悄悄移除這些失敗項目，或聲稱範例已完成測試。

隔離的稽核工具使用了 Node 24.23.0 與 Python 3.13.14。主機
有 .NET 執行階段，但沒有 .NET SDK，也沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器及即時協定檢查均 <strong>未驗證</strong>.
未在共用機器上變更全域執行階段。

仰賴雲端的程式碼、模型淘汰/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為仍 <strong>未驗證</strong>.
未提供任何憑證。不得假定部署別名就是
標準模型 ID。並未編譯或比對每一段 README 程式碼片段與其
實作，也未在所有實驗室中補上缺少的冒煙測試。

## 安全性發現

### 內容審查

這份 [來源安全性指南](./02-Security/mcp-security-best-practices.md)
已涵蓋權杖受眾驗證、禁止直接轉送、綁定呼叫者的控制代碼、
最低權限、輸入邊界、工具定義變更及代理同意。
這份 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與用戶端/授權伺服器的職責，
優先採用 CIMD，記載 PKCE 與 SSRF 控制，並已執行 JWT 與
範圍測試。這些觀察並非對所有安全性程式碼片段的完整審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 驗證設定中有提及；即時提供者流程未驗證 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料與資源指示器 | 驗證指引中有提及；跨提供者互通性未驗證 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受眾驗證 / 禁止直接轉送 | 已涵蓋；JWT/驗證範例中的範圍測試通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 簽發者驗證 | 已修正有條件的簽發者缺失規則；用戶端瀏覽器流程未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已涵蓋；已測試機制分類 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理 | 已涵蓋；完整代理實作未驗證 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 記載為授權伺服器的職責；實作涵蓋範圍未驗證 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段與控制代碼劫持 | 控制代碼部分已涵蓋；所有保留的舊版工作階段未驗證 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒與 rug pull | 邊界/已有中繼資料變更控制；其有效性未驗證 | `02-Security/mcp-security-best-practices.md:76` |
| 最低權限與輸入驗證 | 已有涵蓋；但不能證明每個內嵌範例都落實這些要求 | `02-Security/mcp-security-best-practices.md:83` |
| 迴路位址 / Origin / DNS 重新繫結 | 所有 HTTP 範例均未驗證 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 秘密處理與權杖/PII 記錄 | 掃描器涵蓋範圍有限；歷史記錄與所有記錄路徑未驗證 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 與資料庫 RLS | 已檢視選定文字；租戶隔離與即時身分流程未驗證 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已修正的教學文字說明有條件的缺少`iss` 拒絕、
受完整性保護的 MRTR 狀態，以及每次控制代碼操作都要進行授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需要執行階段與逐行語意審查。此處並未聲稱
所有授權、shell、SQL、檔案路徑、Origin、權杖記錄或 PII 處理
都是安全的。

### 程式碼審查涵蓋範圍

此環境中的安全性審查輔助工具僅接受變更檔案，且在初始差異為空時
拒絕進行基線審查。因此，
其空差異回應 <strong>並非</strong> 基線弱點評估。
此處未聲稱已獨立確認任何新的基線來源弱點。

| # | 嚴重性 | 檔案 | 行號 | 弱點 | 可信度 |
|---|----------|------|-------|---------------|------------|

空白表格表示 **基線審查不完整，**, 不代表儲存庫沒有風險。
已知相依性警示已完整列於受限的警示登錄表中。
可能敏感的原始碼發現應循 MSRC 管道處理，而非提交至公開議題。

### 相依性與秘密掃描器

| 掃描器 | 結果 | 涵蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試掃描全部 17 個 npm 資訊清單；設定的稽核服務大多因 HTTP 429 而受阻 | 之後成功完成的 auth 專案稽核仍回報一項尚未解決的已知公告。直接存取登錄檔時 TLS 失敗。失敗不代表零弱點；新公告的涵蓋範圍仍未驗證。 |
| `pip-audit` | 檢查的五個 Python 資訊清單/解析目標中均未發現已知弱點 | 計算機環境、進階 requirements、受限的案例研究 requirements，以及兩個精確凍結的實驗室環境。工具環境中原先過時的 pip 已在隔離環境內升級並重新稽核。這些是新解析或精確環境檢查，依前述標示，並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未驗證</strong> | `dotnet list package --vulnerable --include-transitive` 需要缺少的 SDK。 |
| OWASP dependency-check | <strong>未驗證</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未驗證</strong> | Rust/缺少 Cargo 工具。仍有四項 Rust 警示記錄在案。 |
| `govulncheck` | 不適用 | 未偵測到 Go 資訊清單。 |
| Gitleaks 8.30.1 | 三項已遮蔽的工作樹候選項目 | 私人分流審查判定，其中一項是非秘密的 shell 替代字串，另兩項是已過期的文件 JWT。簽章有效性及這些權杖目前是否仍被接受，均未驗證；沒有任何一項確認為有效憑證。排除產生的翻譯、相依性與建置內容。未掃描 Git 歷史記錄。 |

完成的補充掃描未發現除即時登錄表所列項目之外，已確認的新應用程式公告
。原生掃描未完成，因此不能
證明 GitHub 已找出所有問題。如果候選項目是真正的憑證，請視為已遭洩漏：
所有者必須立即輪替憑證，並決定是否重寫歷史記錄。
請勿將權杖值複製到議題、PR 或本報告中。

### 儲存庫安全性設定

僅檢查設定；未變更任何設定。

| 設定項目 | 觀察結果 | 建議行動 |
|---|---|---|
| Dependabot 警示 | 可讀取 185 項即時警示；設定端點回傳 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未驗證：HTTP 404** | 需要管理員驗證；沒有開啟的 Dependabot PR，並不能證明更新已停用。 |
| 版本更新 | 沒有追蹤到 `.github/dependabot.yml` 或 `.yaml` 已找到 | 維護者審查後，應為每個資訊清單目錄與生態系統新增涵蓋範圍。 |
| CodeQL 預設設定/語言 | **未驗證：HTTP 403**, 需要管理員授權；未找到追蹤中的 CodeQL 工作流程 | 確認現行設定，以及對已使用語言的涵蓋範圍。 |
| 秘密掃描/推送保護 | <strong>未驗證</strong>: 警示端點回傳 404，回應中未包含儲存庫安全性設定 | 管理員必須區分功能已停用與存取權不足。 |
| 私人弱點回報 | API 明確回傳 `enabled: false` | 請與維護者確認政策；文件記載的回報管道是 MSRC。未經核准，請勿啟用相互競爭的回報管道。 |

## 文件問題

連結檢查器剖析了 **158 個英文 Markdown 檔案，**, 找到 **599 個本機
連結出現次數<strong> 以及 </strong>601 個不重複的外部目標** （在新增報告之前）。
檢查器找到 583 個既有本機路徑及 16 次缺少路徑的情況。外部
結果為 530 個可連線、34 個 HTTP 404/以及以 GET 確認的 410 個候選項目、
27 個未驗證的 HTTP 回應、9 個網路錯誤，以及 1 個略過的範例/本機 URL。
需要驗證或依情境而定的 404，不一定表示資源已停用。

<!-- audit:links -->

| 來源 | 目標 | 發現 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路徑不存在 (4 次出現) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路徑不存在 (2 次出現) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路徑不存在 (2 次出現) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路徑不存在 (4 次出現) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路徑不存在 (2 次出現) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路徑不存在 (2 次出現) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 回傳 404；替代項目未驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 回傳 404；替代項目未驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 回傳 404；替代項目未驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 回傳 404；替代項目未驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 回傳 404；替代項目未驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 回傳 404；替代項目未驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 回傳 404；替代項目未驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 回傳 404；替代項目未驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 回傳 404；替代項目未驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 回傳 404；替代項目未驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 回傳 404；替代項目未驗證 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 回傳 404；替代項目未驗證 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 回傳 404；替代項目未驗證 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 回傳 404；替代項目未驗證 |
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
圍欄程式碼範例中的 URL，均未經完整檢查。受限證據保留了
所有 URL/來源對照。沒有為了讓
檢查通過而猜測替代 URL。

根目錄 README 和學習指南現在會連結至此稽核，並區分舊版
範例與目前 SDK 的可用性。變更記錄記載了這些修正。
兩份計算器 README 說明了其實際舊版通訊協定、測試及
stderr 要求。其他程式碼片段和完整課程表尚未
逐一比對所有變更過的相依項目。

PR #1279 將第一伺服器、用戶端及 LLM 用戶端 TypeScript README
所要求的最低 Node.js 版本提高至 20，以符合鎖定的 Hono 配接器，而非宣稱
相容於 Node.js 18。這些專案中所有鎖定的 Node 引擎版本範圍
都接受 20.0.0；這是中繼資料檢查，不是在 Node.js 20 上執行。

## 優先修正事項

| 優先順序 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 重大 | 審查並合併這三個範圍明確的 PR，然後再次查詢警示；不要假設警示會自動關閉 | 模組 02、03、10 維護者 | M |
| 重大 | 處理剩餘的建議群組，並驗證每條受影響路徑；阻礙項目列於受限登記冊 | 模組 03、04、10 及 Rust 範例維護者 | L |
| 高 | 私下篩查疑似密碼的項目及無法存取的密碼掃描警示；只有確認是真實憑證時才輪替 | 儲存庫安全負責人、憑證負責人 | M |
| 高 | 完成基準原始碼安全性審查、原生生態系統掃描、HTTP 檢查、雲端/資料庫檢查，以及僅依 README 指示進行的全新安裝 | 所有範例負責人 | L |
| 高 | 以通訊協定層級的迴歸測試遷移舊版 SDK 範例；驗證完成前保留明確的舊版標示 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並新增缺少的冒煙測試；完成每個範例的執行證據 | 模組 03 和其餘實驗課程 | L |
| 中 | 在有正當理由要解除警示之前，先依預設分支的相依性圖核對三個過期警示 | 儲存庫安全管理員 | S |
| 中 | 確認安全性設定，並在維護者審查下補上版本更新涵蓋範圍 | 儲存庫管理員 | M |
| 低 | 修復已確認的本機連結，並驗證外部 404 候選連結的替代項目 | 模組 02 至 12 及根目錄導覽 | M |
| 低 | 核准的英文原始內容變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需由人工決策的事項

- 為尚未解決的警示群組及未完成的範例
  執行工作指派負責人；本報告中的負責人角色並非指定給特定人員。
- 決定是否保留舊版課程，或投入資源進行完整驗證的 SDK 遷移。
- 恢復對無法取得的已修補成品的存取權，或在相容性審查後選擇
  受支援的替代項目。請勿略過憑證檢查。
- 只有檢視受限的適用性
  證據後，才能決定是否解除警示；本次未解除任何警示。
- 如果任何疑似密碼的項目是真實憑證，請輪替該憑證，並決定是否需要
  重寫歷史記錄。本次未嘗試輪替憑證或執行破壞性歷史記錄操作。
- 請管理員驗證無法存取的掃描器設定，並決定
  依 MSRC 政策停用私人回報是否為刻意設定。
- 請提供經核准的雲端/資料庫測試環境和憑證，並透過
  安全管道提供，以完成剩餘的即時驗證。

## 證據與結論

稽核工作階段保留了附時間戳記的警示匯出資料（前）/與（後）、API 錯誤、
官方版本中繼資料、清單與固定版本 JSON、npm 命令記錄、
`pip-audit` 輸出、精確的 stdio 請求檢查結果、連結結果，以及一份
已遮蔽的 Gitleaks 報告。受限的配套資料引用這些成品，
但不會提交憑證或原始的已驗證安全性記錄。

**符合最新 MCP 規格：部分符合。所有範例皆可運作：
尚未證實。安全性：尚未證實.** 基準內容已更新，且
特定教學內容和計算器缺陷已修正，但觀察到的八個
伺服器仍使用舊版通訊協定，且大量執行/安全性涵蓋範圍
尚未驗證。最近一次即時查詢仍有 **185 個未解決的 Dependabot 警示：
21 個重大、45 個高、97 個中，以及 22 個低**. 三個 PR 新增使原先 149 個
警示項目在本機超出其回報的版本範圍；另外三個即時警示
在稽核過的 main 中原已排除，而本機仍有 33 個受影響或尚未修正的項目
。密碼掃描數量未知，而非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->