# MCP 課程驗證稽核

> **歷史基準，2026 年 12 月 2 日:** 本部分報告保留了
> 原始稽核快照與範例結果；這不是目前的遷移
> 狀態報告或安全認證。請參閱
> [修正報告](./REMEDIATION_REPORT.md) 了解後續變更、目前的
> 驗證涵蓋範圍及尚待解決的阻礙。該配套報告將
> 另行透過 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 交付；其相對連結必須等該 PR 整合後才能使用。
>
> **更正，2026 年 12 月 3 日:** 協調稽核對
> 每筆記錄實際狀態的檢查發現，兩份含 185 筆記錄的匯出資料都包含
> **184 個未解決警示** (21 個嚴重、45 個高、96 個中、22 個低) 以及一個中度
> 警示，該警示已於 10 月 23 日、也就是本次稽核之前修正。獨立的
> 分頁查詢確認了這些狀態。推播橫幅顯示 184 個警示是
> 正確的；回傳 185 筆記錄不代表有 185 個未解決警示。擬議修補程式沒有任何
> 被計為已即時關閉的警示。以下保留原始數量，作為
> 歷史報告，而非更正後的目前狀態總數；請參閱
> [修正報告](./REMEDIATION_REPORT.md) 查看最終核對結果。
> 已忽略的 Dependabot
> 警示、未解決的程式碼掃描警示及儲存庫公告皆回傳
> 零；這些數量無法證明掃描器涵蓋範圍。秘密掃描
> 回傳 HTTP 404，安全性設定則回傳 HTTP 403/與 404，因此這些項目
> 仍屬 <strong>未驗證</strong>. 未解決 PR 中的修補程式尚未即時關閉警示。

## 執行摘要

**狀態：部分完成；非安全認證.** 本次稽核以
`main` 的版本 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 為起點，日期為 12 月 2 日，
2026. 未納入自動產生的翻譯內容與翻譯後的圖片。
修正說明指的是已準備好的拉取要求，而非已
合併至 `main`.

目前規格仍為 **2026-07-28**. 數個受測範例
使用該修訂版；八個受測 JavaScript/TypeScript 伺服器仍協商使用
2025-11-25。這些是舊版相容性範例，並非目前協定的
實作。

GitHub 的兩份分頁快照都包含 **185 個未解決的 Dependabot 警示**.
沒有忽略任何警示、沒有合併任何拉取要求，也沒有
輪替任何秘密。秘密掃描無法存取；程式碼掃描警示
回應為空，並不能證明 CodeQL 涵蓋此儲存庫。

| 嚴重性 | 即時：之前 | 即時：之後 | 在本機超出原始範圍的新項目 | 稽核主分支中已無問題 | 本機仍受影響或尚未升級 |
|---|---:|---:|---:|---:|---:|
| 嚴重 | 21 | 21 | 4 | 2 | 15 |
| 高 | 45 | 45 | 36 | 0 | 9 |
| 中 | 97 | 97 | 89 | 1 | 7 |
| 低 | 22 | 22 | 20 | 0 | 2 |
| 總計 | 185 | 185 | 149 | 3 | 33 |

這些是 <strong>警示執行個體數量</strong>, 而非不重複的弱點。本機
範圍比對不等同於 GitHub 解決警示、全新且完整的公告
掃描或可利用性的證明。維護者合併適用的變更並由 GitHub
重新計算警示之前，GitHub 數量不會變動。

受限的配套報告包含 185 列的警示登錄表、原始
與最終版本比較、公告識別碼、修正群組、個別
阻礙事項及完整清單。原始的已驗證警示匯出資料與
經遮蔽的秘密掃描候選項目，刻意不 **提交至此
公開儲存庫**, 以符合 [SECURITY.md](./SECURITY.md).
配套報告及命令執行證據保存在稽核工作階段中。

## 基準

已於 **2026-12-02 UTC**. 查核官方來源。套件版本不等於
協定版本，發布公告也不能證明範例可以建置。

| 元件 | 觀察到的最新穩定版本 | 來源與資格說明 |
|---|---|---|
| MCP 規格 | 2026-07-28 | [規格](https://modelcontextprotocol.io/specification), [發布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。完整的分頁發布歷史中沒有更新的正式版或 RC；2026-07-28-RC 早於正式版。 |
| Python `mcp` | 2.3.0 | [官方發布版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)；Python 3.10 或更新版本。 |
| TypeScript 分拆式 SDK | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)；client、server、core 和 server-legacy 是不同的套件。Node adapter 版本為 2.1.2。 |
| TypeScript 單體式 SDK `@modelcontextprotocol/sdk` | 1.32.2 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。請勿安裝不存在的單體式 SDK 2.4.0。 |
| C# `ModelContextProtocol` | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。此處仍未驗證執行階段。 |
| Java SDK | 2.2.0 | [官方發布版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [官方發布版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AI 與底層 Java SDK 的版本號不同。 |
| Rust `rmcp` | 3.12.1 | [官方發布版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 不存在 | 在受稽核的英文模組中找不到受追蹤的 Go 相依性資訊清單。 |
| MCP Inspector | 2.17.0 版發布 | [官方發布版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。設定的 npm 鏡像回報 2.16.0；發布同步狀況及 Inspector 2.17.0 的執行狀態為 <strong>未驗證</strong>. |
| 授權 | 2026-07-28 | [官方授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 安全性最佳實務 | 2026-07-28 | [官方安全性指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 警示登錄表

受限的登錄表為每個即時警示各列一筆，包含來源、
數量、GHSA/CVE、嚴重性與提供的 CVSS 分數、套件、生態系統、資訊清單、
模組、受影響範圍、已修補版本、相依關係與範圍、
Dependabot PR、UTC 天數計算的警示存續時間、基準版本、最終版本及處置方式。
缺少的欄位會標示為 <strong>未驗證</strong>, 不會推測填入。

匯出資料包含所有頁面的未解決與已忽略 Dependabot 警示、未解決的
程式碼掃描警示及儲存庫公告。兩份快照的結果如下：

| 來源 | 觀察結果 |
|---|---|
| 未解決的 Dependabot 警示 | 185：179 個 npm、2 個 pip、4 個 Rust |
| 已忽略的 Dependabot 警示 | 0 |
| 未解決的程式碼掃描警示 | 0；掃描器是否啟用及語言涵蓋範圍未經驗證 |
| 未解決的秘密掃描警示 | **未驗證：HTTP 404**, 已停用或無法存取 |
| 儲存庫安全性公告 | 0 |
| 未解決的 Dependabot PR | 0；沒有可供檢查或合併的 Dependabot PR |

有三個即時警示，相較於受稽核的 `main` 鎖定檔已過時。
受限附錄記錄了確切證據，並建議在考慮
忽略警示 `inaccurate` 之前先重新計算。這些警示不計入本次修正成果。
其他尚未解決的群組都有指定的負責角色、明確的阻礙事項及
暫行緩解措施；儲存庫尚未指派任何個人負責人。

### 已準備的拉取要求

| 範圍 | 拉取要求 | 新增修正的原始警示執行個體數 | 限制 |
|---|---|---:|---|
| 模組 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 全部 12 項驗證測試皆通過；這不代表 npm audit 結果乾淨。 |
| 模組 03 npm 與計算器 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 兩個佔位測試命令失敗；basic-host 無法乾淨安裝；舊版 SDK 遷移尚未完成。 |
| 模組 10 實驗室鎖定檔 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 也移除了兩筆已修補的孤立鎖定項目；未執行外部 Git/桌面用戶端動作。 |

使用原生套件管理程式解析相依性。未變更的 npm 成品保留了既有的 SHA512 完整性值。
Python 鎖定檔保留原始的
公開成品 URL 與雜湊；其相依性圖與原生 `uv`
重新產生的結果相符。未刻意加入僅適用於鏡像的登錄檔 URL。
模組 04 的相依性沒有淨變化：嘗試更新未能解決
其餘警示。

## 清單

靜態清單包含 **77 個候選範例/實驗室根目錄** 以及 **46
相依性資訊清單** 涵蓋模組 00 至 12。部分根目錄屬於總覽
課程或內嵌程式碼實驗室；這不代表有 77 個可獨立執行的
應用程式，也不代表已詳盡列出所有程式碼區塊。

<!-- audit:inventory-summary -->

| 偵測到的類型 | 候選根目錄數 |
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

受限清單提供所要求的逐根目錄欄位：模組、路徑、
語言、宣告的執行階段、MCP SDK 宣告及可用時的
解析版本、提及與觀察到的協定版本、傳輸訊號、授權
審查狀態、測試偵測結果、README/執行步驟審查狀態，以及依嚴重性分類的警示數量。
關鍵字比對明確不代表授權或傳輸行為正確，
也不能作為其正確性的證明。

### 版本固定與相容性決策

- 驗證範例中目前的模組化 TypeScript 套件解析為 SDK 2.4.0；
  其資訊清單的版本範圍與該穩定版本系列相容。
- 受測的單體式 SDK 1.x 範例仍屬舊版。遷移時應保留其標籤，直到
  匯入項目、API、資訊清單、用戶端及協定檢查一併完成遷移；
  僅通過 TypeScript 建置並不足夠。
- 案例研究的 Python `<2` 版本上限可維持 Chainlit/與 Semantic Kernel
  的相容性。全新且受限的相依性解析已通過 `pip-audit`。若未測試整合就移除
  此版本上限，則其結果屬於 <strong>未驗證</strong>.
- Rust `rmcp` 2.1.0 宣告落後於穩定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性與修正
  需要尚未具備的工具鏈；未套用任何未經測試的主要版本升級。
- C# 宣告版本 2.4.0 符合觀察到的 SDK 基準，但套件還原、
  建置、測試及協定執行仍 <strong>未驗證</strong>.
- Inspector 相依元件包含較舊及預發布的 SDK 元件。
  鏡像版本差異使我們無法聲稱已安裝最新的 Inspector。

受限附錄包含來源程式碼中的版本固定索引及相關決策。
不會自動將文字提及內容視為強制執行的相依性上限。

## 規格符合性

以下狀態適用於 <strong>所引用的證據</strong>, 而非儲存庫中的
每個出現位置。文件正確與執行階段符合規格是兩回事。

<!-- audit:conformance -->

| 要求 | 評估 | 檔案/行號證據 | 資格說明 |
|---|---|---|---|
| 無狀態核心與請求中繼資料 | 指南正確；舊版程式碼仍存在 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七項新版 Python 探索檢查均通過；八個受測 JS/TS 目標仍使用舊版交握方式。 |
| 探索與版本錯誤 | 指南與受測的新版子集合皆正確 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七個目標在收到不支援的版本時均回傳 -32022。 |
| 路由標頭與已移除的 GET/可恢復性 | 指南正確；其他 HTTP 範例未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 授權 HTTP 測試通過；未針對整個儲存庫執行 HTTP 符合性檢查。 |
| MRTR 輸入請求與回應 | 錯誤範例已更正 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 範例現在使用方法/params 和物件結構描述；已根據 MCP 2.3.0 型別驗證 InputRequiredResult。 |
| 必要的 resultType | 已補上缺少的說明；受測子集合正確 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 所有觀察到的新版成功煙霧測試回應皆包含 complete。 |
| 已移除的 ping 與記錄/setLevel | 已補上缺少的說明 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 已說明每個請求的記錄層級；未完整測試這些方法是否不存在。 |
| Tasks 與擴充功能 | 指南正確；已更正學習指南中的標籤 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 未完整執行實驗性的 Tasks 整合。 |
| 快取欄位與確定性清單 | 已更正不完整的說明；觀察到受測子集合 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 已檢查新版可快取的煙霧測試回應；同一程序內重複取得的工具清單順序一致。 |
| 缺少資源錯誤 -32602 | 指南正確；執行階段錯誤涵蓋範圍未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 未聲稱已測試每個伺服器的缺少資源分支。 |
| 3.14 取樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由提供者支援的替代呼叫在未提供認證資訊時為未驗證。 |
| 5.4 Roots | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明確指出 Roots 並非存取控制機制。 |
| 5.6 取樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調整/未詳盡執行提供者範例。 |
| 明確的跨呼叫控制代碼 | 指南中的內容正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記錄呼叫端綁定、每項作業授權、到期及撤銷。 |
| 主機/用戶端/伺服器/模型術語 | 抽樣的核心定義正確；全域檢視未驗證 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主機會建立用戶端元件；模型意圖本身不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標接受了 2026-07-28 的探索結果，並拒絕不支援的
版本，且使用 `-32022`；八個 JavaScript/TypeScript 目標則協商使用舊版
等效方案。重複 `tools/list` 請求在各個受測程序中順序穩定。這無法證明跨執行個體的順序，也無法涵蓋所有
符合性測試套件情境。
以下為

## 取樣結果

<strong>通過</strong> 以下表示指定檢查已通過，並不代表每個要求的
端對端情境都已通過。 <strong>已修正</strong> 表示已重現並修正
的缺陷。 <strong>失敗</strong> 表示已執行的檢查失敗。 <strong>受阻</strong> 表示必要的
涵蓋範圍不完整。以下列出完整的各根目錄對照表。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/java` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/server` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件建置失敗 | 失敗 | 建置已通過；宣告的測試是失敗的佔位測試 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件建置失敗 | 失敗 | 建置已通過；宣告的測試是失敗的佔位測試 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件建置失敗 | 受阻 | 必要的鏡像成品無法取得，導致全新安裝受阻 |
| `03-GettingStarted/samples/csharp/src` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/samples/java/calculator` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/samples/javascript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 通訊協定失敗；算術及除以零迴歸測試通過 |
| `03-GettingStarted/samples/python` | stdio 通過 (2026-07-28)；2 個 pytest 測試及直接通訊協定/函式檢查通過 | 通過 | Calculator stdio 檢查已通過；並非一般性的符合性認證 |
| `03-GettingStarted/samples/rust` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `03-GettingStarted/samples/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 通訊協定失敗；算術及除以零迴歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件建置通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 個 unittest 案例通過 | 通過 | 已測試文件所述的本機可靠性演練；未宣稱整合託管服務 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 受阻 (2026-07-28) | 受阻 | 探索/模擬天氣測試已通過；刻意未呼叫外部 Git 和 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件建置通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行階段未驗證；僅有靜態清單 | 受阻 | 必要的全新 README 專用設定、執行階段/工具呼叫或整合未完整測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/08-Testing` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 執行階段未經驗證；僅有靜態盤點 | 受阻 | 所需的僅依 README 進行乾淨設定、執行階段/工具呼叫或整合並未完整測試 |

<!-- /audit:sample-results -->

### 命令與觀察到的輸出

| 檢查項目 | 命令 | 觀察到的證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中各自執行： `npm ci --ignore-scripts --no-audit --no-fund`已宣告的建置，以及有測試時執行已宣告的測試 | 14 組命令通過，3 組失敗。大多數專案沒有測試。刻意停用生命週期指令碼，因此這不等同於實際執行每個 README 設定程序。 |
| 計算機回歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者皆通過。修正前，啟動時輸出到 stdout 的文字會導致 JSON 剖析失敗。已檢查全部四個算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 以及 `npm test` | 建置與 12 項測試皆通過。未測試外部授權提供者的登入流程。 |
| Python 計算機 | `python -m pytest -q`；現有的 `test_calculator.py` | 兩項 pytest 測試及直接協定/函式檢查皆通過。 |
| 可靠性輔助程式 | `python -m unittest discover` 在其範例目錄中 | 六項測試通過，包括失敗後/重新啟動/並行處理案例。 |
| Stdio 協定冒煙測試 | 工作階段本機的 `smoke-stdio.py` 啟動每部伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審查的安全工具呼叫、公開的資源/範本與提示。也檢查了必要的新式 `resultType` 與快取欄位。 |
| Python 語法 | 剖析所有受追蹤的英文 Python 檔案， `ast.parse` | 已剖析 39 個檔案。這無法證明執行階段正確性。 |
| 實驗環境鎖定檔還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 兩份最終標準鎖定檔皆已還原；各有 38 個套件。冒煙檢查使用的正是這些實驗環境。 |

進階 TypeScript 與 MCP Apps my-app 專案可以建置，但其已宣告的
測試指令碼是失敗的佔位項目。basic-host 無法完成乾淨
安裝，因為已設定的鏡像站對必要的成品回應 404。
請勿悄悄移除這些失敗項目，或宣稱範例已完整測試。

隔離的稽核工具使用 Node 24.23.0 與 Python 3.13.14。主機
有 .NET 執行階段，但沒有 .NET SDK，也沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器與即時協定檢查均 <strong>未經驗證</strong>.
未在共用機器上變更全域執行環境。

雲端支援的程式碼、模型退役/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為仍 <strong>未經驗證</strong>.
未提供任何憑證。不得假設部署別名就是
標準模型 ID。並非每段 README 程式碼片段都已編譯或與
其實作比對，也未在所有實驗項目中補上缺漏的冒煙測試。

## 安全性發現

### 內容審查

這份 [來源安全指南](./02-Security/mcp-security-best-practices.md)
已涵蓋權杖受眾驗證、不允許直接轉送、綁定呼叫端的控制代碼、
最小權限、輸入邊界、工具定義變更及代理同意。
這個 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與用戶端/授權伺服器的職責，
優先採用 CIMD，記錄 PKCE 與 SSRF 控制，並已執行 JWT 與
範圍測試。這些觀察並非對所有安全性程式碼片段的完整審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 驗證設定中已提供；即時提供者流程未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料與資源指標 | 驗證指引中已提供；跨提供者互通性未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受眾驗證 / 不允許直接轉送 | 已提供；JWT/範圍測試於驗證範例中通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 簽發者驗證 | 已修正有條件的缺少簽發者規則；用戶端瀏覽器流程未經驗證 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已提供；已測試機制分類 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理 | 已提供；完整代理實作未經驗證 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 文件說明這是授權伺服器的責任；實作涵蓋範圍未經驗證 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段與控制代碼劫持 | 已涵蓋控制代碼；所有保留的舊版工作階段未經驗證 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒與暗中更換 | 界線/已提供中繼資料變更控制；成效未經驗證 | `02-Security/mcp-security-best-practices.md:76` |
| 最小權限與輸入驗證 | 已提供；不代表每個內嵌範例都會強制執行 | `02-Security/mcp-security-best-practices.md:83` |
| 迴圈回送 / 來源 / DNS 重新繫結 | 所有 HTTP 範例均未經驗證 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 機密處理與權杖/個人識別資訊記錄 | 掃描器涵蓋範圍有限；歷史紀錄與所有記錄路徑均未經驗證 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 與資料庫 RLS | 已檢查部分文字；租用戶隔離與即時身分流程未經驗證 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已修正的教學文字說明有條件的缺少簽發者`iss` 拒絕規則、
受完整性保護的 MRTR 狀態，以及每次控制代碼操作都必須進行授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需進行執行階段與逐行語意審查。本文不宣稱
所有授權、Shell、SQL、檔案路徑、Origin、權杖記錄或個人識別資訊處理
均安全。

### 程式碼審查涵蓋範圍

此環境中可用的安全性審查輔助工具只接受變更的
檔案，且初始差異為空時拒絕審查基準版本。因此
其空差異回應 <strong>並非</strong> 基準版本的弱點評估。
本文未宣稱已獨立確認任何新的基準版本原始碼弱點。

| # | 嚴重性 | 檔案 | 行號 | 弱點 | 信心程度 |
|---|----------|------|-------|---------------|------------|

空白表格表示 **基準審查尚未完成，**, 而非儲存庫沒有風險。
已知相依性警示已完整列於受限的警示登錄表。
可能敏感的原始碼發現應依循 MSRC 流程，而非公開議題。

### 相依性與機密掃描器

| 掃描器 | 結果 | 涵蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試掃描全部 17 份 npm 清單；由於已設定的稽核服務回應 HTTP 429，作業大致受阻 | 之後成功完成的 auth 專案稽核仍回報一項尚未解決的已知公告。直接連線登錄服務時 TLS 失敗。失敗不代表沒有弱點；新公告涵蓋情形仍未經驗證。 |
| `pip-audit` | 檢視的全部五個 Python 清單/解析目標中均未發現已知弱點 | 計算機環境、進階需求、受限案例研究需求，以及兩個完全凍結的實驗環境。工具中的 pip 起初版本過舊，已在隔離環境內升級並重新稽核。這些是新解析結果或特定環境的精確檢查，並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未經驗證</strong> | `dotnet list package --vulnerable --include-transitive` 需要目前缺少的 SDK。 |
| OWASP dependency-check | <strong>未經驗證</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未經驗證</strong> | Rust/缺少 Cargo 工具。四項 Rust 警示仍有文件記錄。 |
| `govulncheck` | 不適用 | 未偵測到 Go 清單。 |
| Gitleaks 8.30.1 | 三項已遮蔽的工作目錄候選項目 | 私下分流確認其中一項是非機密的 Shell 替換，另兩項是已過期的文件 JWT。其簽章有效性及這些權杖目前是否仍被接受，均未經驗證；沒有任何一項確認為有效憑證。已排除產生的翻譯、相依性與建置檔。未掃描 Git 歷史紀錄。 |

已完成的補充掃描未確認除現行登錄表以外的新增應用程式公告
原生掃描尚未完成，因此這不
代表 GitHub 已找出所有問題。若候選項目是真正的憑證，應視為已遭洩漏：
負責人必須立即輪替，並決定是否重寫歷史紀錄。
請勿將權杖值複製到議題、PR 或本報告中。

### 儲存庫安全性設定

僅檢查設定；未變更任何設定。

| 設定 | 觀察結果 | 建議採取的行動 |
|---|---|---|
| Dependabot 警示 | 可讀取 185 項現行警示；設定端點回應 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未經驗證：HTTP 404** | 需要管理員驗證；沒有待處理的 Dependabot PR 並不能證明更新已停用。 |
| 版本更新 | 未追蹤到 `.github/dependabot.yml` 或 `.yaml` 找到 | 維護者審查後，為每個清單目錄與生態系統加入涵蓋範圍。 |
| CodeQL 預設設定/語言 | **未經驗證：HTTP 403**, 需要管理員授權；未找到受追蹤的 CodeQL 工作流程 | 確認現有設定及對已使用語言的涵蓋範圍。 |
| 機密掃描/推送保護 | <strong>未經驗證</strong>: 警示端點回應 404，回應中沒有儲存庫安全性設定 | 管理員必須區分功能已停用與權限不足。 |
| 私下回報弱點 | API 明確回傳 `enabled: false` | 請與維護者確認政策；文件指定 MSRC 為回報管道。未經核准前，請勿啟用相互競爭的回報管道。 |

## 文件問題

連結檢查器剖析了 **158 個英文 Markdown 檔案，**, 找到 **599 個本機
連結出現位置<strong> 以及 </strong>601 個不重複的外部目標，** 包含新增報告。
找到 583 個現有本機路徑及 16 個缺少路徑的出現位置。外部
結果包括 530 個可連線目標、34 個 HTTP 404，以及/經 GET 確認的 410 候選項目、
27 個未驗證的 HTTP 回應、9 個網路失敗，以及 1 個略過的範例/本機 URL。
需要驗證或取決於情境的 404，不一定代表資源已退役。

<!-- audit:links -->

| 來源 | 目標 | 發現 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 回應 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 回應 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 回應 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 回應 404；替代項目未經驗證 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 回應 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 回應 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 回應 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 回應 404；替代項目未經驗證 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 回應 404；替代項目未經驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 回應 404；替代項目未經驗證 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 回應 404；替代項目未經驗證 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 回應 404；替代項目未經驗證 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 回應 404；替代項目未經驗證 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 回應 404；替代項目未經驗證 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；替代項未驗證 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；替代項未驗證 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；替代項未驗證 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；替代項未驗證 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；替代項未驗證 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；替代項未驗證 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；替代項未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；替代項未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；替代項未驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；替代項未驗證 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；替代項未驗證 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；替代項未驗證 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；替代項未驗證 |

<!-- /audit:links -->

未詳盡檢查原始 HTML 連結、標題錨點、動態產生的網址，以及位於
圍欄程式碼範例中的網址。受限證據保留了
所有網址/來源對應關係。未曾僅為了消除檢查結果而猜測替代網址
。

根目錄 README 和學習指南現在已連結至此稽核，並區分舊版
範例與目前 SDK 的可用性。變更記錄記載了這些修正。
兩份計算器 README 說明了其實際的舊版通訊協定、測試和
stderr 要求。其他程式碼片段和完整課程表尚未
逐一與每項變更的相依性詳盡核對。

PR #1279 將第一伺服器、用戶端和 LLM 用戶端 TypeScript README
的最低版本要求提高至 Node.js 20，與鎖定的 Hono 配接器一致，而非宣稱
相容於 Node.js 18。這些專案中所有已鎖定的 Node 引擎版本範圍
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上執行。

## 優先處理事項

| 優先級 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 重大 | 檢視並合併這三個範圍明確的 PR，然後再次查詢警示；不要假設警示會自動關閉 | 模組 02、03、10 維護者 | M |
| 重大 | 處理其餘警示群組並驗證每條受影響路徑；阻礙事項列於受限登錄表 | 模組 03、04、10 及 Rust 範例維護者 | L |
| 高 | 私下分類秘密資訊候選項目及無法存取的秘密掃描警示；只有確認是真實憑證時才輪替 | 儲存庫安全負責人、憑證負責人 | M |
| 高 | 完成基準原始碼安全檢視、原生生態系掃描、HTTP 檢查、雲端/資料庫檢查，以及僅依 README 指示進行的全新安裝 | 所有範例負責人 | L |
| 高 | 將舊版 SDK 範例遷移至新版本，並進行通訊協定層級的迴歸測試；驗證完成前保留明確的舊版標示 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並補上缺少的冒煙測試；完成每個範例的執行證據 | 模組 03 和其餘實驗課程 | L |
| 中 | 在做出任何合理的排除決定前，先對照預設分支的相依性圖，核對三項過時警示 | 儲存庫安全管理員 | S |
| 中 | 確認安全性設定，並在維護者檢視下補上版本更新涵蓋範圍 | 儲存庫管理員 | M |
| 低 | 修復已確認的本機連結，並驗證外部 404 候選連結的替代網址 | 模組 02 至 12 和根目錄導覽 | M |
| 低 | 核准的英文原始內容變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需由人工決定的事項

- 為尚未解決的警示群組和未完成的範例指定負責人
  執行工作；本報告中的負責人角色並非指定給具名人員。
- 決定保留舊版課程，或投入資源進行完整驗證的 SDK 遷移。
- 恢復對無法取得之已修補成品的存取權，或在相容性檢視後選擇受支援的
  替代項目。請勿略過憑證檢查。
- 只有在檢視受限的適用性
  證據後，才決定是否排除警示；本次未排除任何警示。
- 如果任何秘密資訊候選項目確實是真實資訊，請輪替該資訊，並決定是否需要
  改寫歷史記錄。本次未嘗試輪替任何憑證，也未執行破壞性歷史記錄操作。
- 請管理員驗證無法存取的掃描器設定，並決定
  依據 MSRC 政策，停用私人回報是否為刻意設定。
- 透過安全/管道提供核准的雲端
  資料庫測試環境和憑證，以完成其餘即時驗證。

## 證據與結論

稽核工作階段保留了具時間戳記的前後/警示匯出資料、API 錯誤、
官方版本中繼資料、清單與 pin JSON、npm 命令記錄、
`pip-audit` 輸出、精確的 stdio 請求檢查結果、連結檢查結果，以及
經編輯的 Gitleaks 報告。受限的隨附資料參照了這些成品，
但未提交憑證或原始的已驗證安全記錄。

**符合最新 MCP 規格：部分符合。所有範例皆可運作：
尚未證實。安全：尚未證實.** 基準資料為最新，且
已修正特定的教學內容和計算器缺陷，但觀察到的八個
伺服器仍使用舊版通訊協定，且大量執行與/安全性涵蓋範圍
尚未驗證。最後一次即時查詢仍有 **185 項未解決的 Dependabot 警示：
21 項重大、45 項高、97 項中，以及 22 項低**. 三個 PR 讓 149 個原始
警示項目在本機已不再落於其回報範圍內；另外三項即時警示
在稽核的 main 中早已解除，而本機仍有 33 項受到影響或尚未修復
秘密掃描的數量未知，並非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->