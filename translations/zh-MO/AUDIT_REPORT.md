# MCP 課程驗證審核

> **歷史基準資料，2026 年 12 月 2 日:** 本部分報告保留了
> 原始審核快照及樣本結果；這並非目前的遷移
> 狀態報告或安全審查結論。請參閱
> [修復報告](./REMEDIATION_REPORT.md) 以了解其後的變更、目前的
> 驗證覆蓋範圍及剩餘阻礙項目。該配套報告正
> 另行隨 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 其相對連結須待該 PR 合併後才能使用。
>
> **更正，2026 年 12 月 3 日:** 統籌審核對
> 每項記錄實際狀態的檢查發現，兩份包含 185 項記錄的匯出資料均有
> **184 個未結警示** (21 個嚴重、45 個高危、96 個中危、22 個低危) 以及一個中危
> 警示已於 10 月 23 日、即本次審核前修復。獨立的
> 分頁查詢確認了這些狀態。推送橫幅上的 184 項計數是
> 正確的；返回 185 項記錄並不代表有 185 個未結警示。沒有將任何
> 即時關閉計入擬議的修補程式。以下保留原始計數
> 作為歷史報告，而非更正後的目前狀態總數；請參閱
> [修復報告](./REMEDIATION_REPORT.md) 以了解最終核對結果。
> 已撤銷的 Dependabot
> 警示、未結的程式碼掃描警示及儲存庫公告的回傳結果均為
> 零；這些計數並不能證明掃描器覆蓋範圍。秘密掃描
> 回傳 HTTP 404，而安全設定回傳 HTTP 403/及 404，因此這些項目
> 仍然 <strong>未驗證</strong>. 未結 PR 中的修補程式並不代表即時警示已關閉。

## 概要

**狀態：部分完成；並非安全審查結論.** 本次審核以
`main` 於 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 為起點，日期為 12 月 2 日，
2026. 不包括產生的翻譯及已翻譯圖像。
修復說明指的是已準備的拉取要求，而非已經
合併至 `main`.

目前的規格仍然是 **2026-07-28**. 數個經測試的範例
使用該修訂版本；八個經測試的 JavaScript/及 TypeScript 伺服器仍會協商使用
2025-11-25。這些是舊版相容性範例，並非目前協定的
實作。

兩份分頁式 GitHub 快照均包含 **185 個未結 Dependabot 警示**.
沒有撤銷任何警示、合併任何拉取要求，亦沒有輪替任何秘密。
無法存取秘密掃描；空白的程式碼掃描警示
回應並不能證明 CodeQL 涵蓋該儲存庫。

| 嚴重程度 | 變更前即時數目 | 變更後即時數目 | 本地已超出原始範圍的新項目 | 經審核的主分支中原已清除 | 本地仍受影響或尚未升級 |
|---|---:|---:|---:|---:|---:|
| 嚴重 | 21 | 21 | 4 | 2 | 15 |
| 高危 | 45 | 45 | 36 | 0 | 9 |
| 中危 | 97 | 97 | 89 | 1 | 7 |
| 低危 | 22 | 22 | 20 | 0 | 2 |
| 總計 | 185 | 185 | 149 | 3 | 33 |

這些是 <strong>警示項目數目</strong>, 而非獨立漏洞數目。本地
範圍比較並不等同 GitHub 的解決結果、新一輪全面公告
掃描，亦不能證明漏洞可被利用。維護者合併適用的變更並由
GitHub 重新計算警示前，GitHub 的計數不會改變。

受限制的配套報告包含 185 行的警示登記冊、原始
及最終版本比較、公告識別碼、修復群組、個別
阻礙項目及完整清單。已驗證身分的原始警示匯出資料及
已編輯敏感資料的秘密掃描候選項目，均刻意不會 **提交至此
公開儲存庫**, 以符合 [SECURITY.md](./SECURITY.md).
配套報告及命令執行證據會保留在審核工作階段中。

## 基準資料

已於以下時間查核官方來源： **2026-12-02 UTC**. 套件版本並非
協定版本，而發佈公告亦不能證明範例可以建置。

| 元件 | 觀察到的最新穩定版本 | 來源及資格說明 |
|---|---|---|
| MCP 規格 | 2026-07-28 | [規格](https://modelcontextprotocol.io/specification), [發佈版本](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [變更紀錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。完整的分頁發佈歷史中沒有較新的版本或 RC；2026-07-28-RC 早於正式發佈版本。 |
| Python `mcp` | 2.3.0 | [官方發佈版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)；Python 3.10 或更新版本。 |
| TypeScript 拆分式 SDK | 2.4.0 | [官方發佈版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)；client、server、core 及 server-legacy 為不同套件。Node adapter 的發佈版本為 2.1.2。 |
| TypeScript 單體式 SDK `@modelcontextprotocol/sdk` | 1.32.2 | [官方發佈版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。請勿安裝不存在的單體式 SDK 2.4.0。 |
| C# `ModelContextProtocol` | 2.4.0 | [官方發佈版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。此處仍未驗證執行階段。 |
| Java SDK | 2.2.0 | [官方發佈版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [官方發佈版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AI 與底層 Java SDK 的版本號不同。 |
| Rust `rmcp` | 3.12.1 | [官方發佈版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 不存在 | 在經審核的英文模組中，沒有找到受追蹤的 Go 依賴項清單。 |
| MCP Inspector | 2.17.0 發佈版本 | [官方發佈版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。已設定的 npm 鏡像回報 2.16.0；發佈同步情況及 Inspector 2.17.0 的執行均 <strong>未驗證</strong>. |
| 授權 | 2026-07-28 | [官方授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 安全最佳實務 | 2026-07-28 | [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 警示登記冊

受限制的登記冊為每項即時警示各設一行，包括來源、
編號、GHSA/CVE、嚴重程度及提供的 CVSS 分數、套件、生態系統、清單、
模組、受影響範圍、已修補版本、依賴關係及範圍、
Dependabot PR、UTC 天數、基準版本、最終版本及處置方式。
缺失欄位會標示為 <strong>未驗證</strong>, 而非推斷得出。

匯出資料涵蓋所有頁面的未結及已撤銷 Dependabot 警示、未結
程式碼掃描警示及儲存庫公告。兩份快照的回傳結果如下：

| 來源 | 觀察結果 |
|---|---|
| 未結 Dependabot 警示 | 185：179 個 npm、2 個 pip、4 個 Rust |
| 已撤銷的 Dependabot 警示 | 0 |
| 未結的程式碼掃描警示 | 0；掃描器是否啟用及語言覆蓋範圍未經驗證 |
| 未結的秘密掃描警示 | **未驗證：HTTP 404**, 已停用或無法存取 |
| 儲存庫安全公告 | 0 |
| 未結 Dependabot PR | 0；沒有可供審閱或合併的 Dependabot PR |

有三個即時警示相對於經審核的 `main` 鎖定檔已過時。
受限制的附錄記錄了確切證據，並建議在考慮
撤銷警示 `inaccurate` 前重新計算。這些警示不計入本次修復成果。
其他尚未解決的群組均有指定的負責角色、明確的阻礙項目及
臨時緩解措施；儲存庫並未指派任何個別負責人。

### 已準備的拉取要求

| 範圍 | 拉取要求 | 新處理的原始警示項目數 | 限制 |
|---|---|---:|---|
| 模組 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 全部 12 項驗證測試均通過；這不代表 npm audit 結果乾淨。 |
| 模組 03 npm 及計算器 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 兩個佔位測試命令失敗；basic-host 無法乾淨安裝；舊版 SDK 遷移尚未完成。 |
| 模組 10 實驗鎖定檔 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 亦移除了兩個已修補但孤立的鎖定檔項目；沒有執行外部 Git/desktop 操作。 |

使用原生套件管理器進行解析。未變更 npm 成品的現有 SHA512 完整性值
予以保留。Python 鎖定檔保留其原有的
公開成品網址及雜湊值；其依賴項圖與原生方式 `uv`
重新產生的結果一致。沒有刻意引入依賴鏡像的登錄檔網址。
模組 04 的依賴項沒有淨變更：嘗試更新並未解決
其餘警示。

## 清單

靜態清單包含 **77 個候選樣本/實驗根目錄** 及 **46
依賴項清單** 分佈於模組 00 至 12。部分根目錄是綜合
課程或嵌入程式碼的實驗；這並不表示有 77 個可獨立執行的
應用程式，也不表示已詳盡列出每段程式碼區塊。

<!-- audit:inventory-summary -->

| 偵測到的類型 | 候選根目錄數目 |
|---|---|
| C# | 10 |
| C#、Java、Python、Rust、TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/嵌入式程式碼片段 | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

受限制的清單包含所要求的逐根目錄欄位：模組、路徑、
語言、聲明的執行階段、MCP SDK 聲明，以及在
可用時的解析版本、提及及觀察到的協定版本、傳輸訊號、授權
審閱狀態、測試偵測結果、README/執行步驟審閱狀態，以及按嚴重程度劃分的警示數目
。關鍵字比對明確不代表授權或傳輸行為正確，
亦不能證明其正確性。

### 版本鎖定及相容性決策

- 授權範例中的現行 TypeScript 模組化套件解析至 SDK 2.4.0；
  其清單版本範圍與該穩定版本系列相容。
- 經測試的單體式 SDK 1.x 範例仍屬舊版。應保留其標籤，直至
  匯入、API、清單、用戶端及協定檢查一併遷移；僅僅通過
  TypeScript 建置並不足夠。
- 案例研究中的 Python `<2` 上限可保障 Chainlit/與 Semantic Kernel
  的相容性。新的受限解析已通過 `pip-audit`。移除
  上限而不測試整合屬於 <strong>未驗證</strong>.
- Rust `rmcp` 2.1.0 聲明落後於穩定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性及修復
  需要目前缺少的工具鏈；沒有套用未經測試的主要版本升級。
- C# 2.4.0 聲明與觀察到的 SDK 基準版本一致，但套件還原、
  建置、測試及協定執行仍屬 <strong>未驗證</strong>.
- Inspector 依賴項包括較舊及預發佈版本的 SDK 元件。
  鏡像差異使我們無法斷言已安裝最新的 Inspector。

受限制的附錄包含來源行版本鎖定索引及相關決策。
文稿中的提及不會自動視為已強制執行的依賴項上限。

## 規格符合性

以下狀態適用於 <strong>所引用的證據</strong>, 而非儲存庫中的每一處相關內容。
文件正確並不等同執行階段符合規格。

<!-- audit:conformance -->

| 要求 | 評估 | 檔案/行號證據 | 資格說明 |
|---|---|---|---|
| 無狀態核心及請求中繼資料 | 指南中正確；舊版程式碼仍存在 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七項現代 Python 探索檢查均已通過；八個經測試的 JS/及 TS 目標仍使用舊版交握方式。 |
| 探索及版本錯誤 | 指南及經測試的現代子集均正確 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七個目標均以 -32022 拒絕不受支援的版本。 |
| 路由標頭及已移除的 GET/可恢復性 | 指南中正確；其他 HTTP 範例未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 授權 HTTP 測試已通過；沒有全儲存庫範圍的 HTTP 符合性斷言。 |
| MRTR 輸入請求及回應 | 已更正錯誤範例 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 範例現已使用 method/params 及物件結構描述；已根據 MCP 2.3.0 類型驗證 InputRequiredResult。 |
| 必要的 resultType | 已補充缺少的說明；經測試子集正確 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 所有觀察到的成功現代煙霧測試回應均帶有完整的 complete 欄位。 |
| 已移除的 ping 及 logging/setLevel | 已補充缺少的說明 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 已說明每個請求的記錄層級；未有詳盡測試這些方法是否不存在。 |
| Tasks 及擴充功能 | 指南中正確；已更正學習指南標籤 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 未有完整執行實驗性 Tasks 整合。 |
| 快取欄位及確定性清單 | 已更正不完整的說明；觀察到經測試的子集正確 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 已檢查現代可快取煙霧測試回應；同一程序內重複的工具清單均維持原有順序。 |
| 缺少資源錯誤 -32602 | 指南中正確；執行階段錯誤覆蓋範圍未驗證 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 並未聲稱已測試每個伺服器的缺少資源分支。 |
| 3.14 抽樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由供應商提供的替代呼叫，在沒有憑證時未經驗證。 |
| 5.4 根目錄 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 根目錄明確說明其並非存取控制機制。 |
| 5.6 抽樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調整/未有全面執行供應商範例。 |
| 明確的跨呼叫控制代碼 | 指南中正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記錄呼叫者綁定、逐項操作授權、有效期及撤銷。 |
| 主機/用戶端/伺服器/模型術語 | 抽樣核心定義正確；整體審查未經驗證 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主機會建立用戶端元件；模型意圖本身並不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標接受了 2026-07-28 的探索，並拒絕不受支援的
版本，並使用 `-32022`；八個 JavaScript/TypeScript 目標則協商使用舊版
等效項目。重複 `tools/list` 請求在每個受測程序內的排序保持穩定。
這並不能證明跨執行個體的排序，亦不能涵蓋所有
符合性測試套件情境。

## 抽樣結果

<strong>通過</strong> 以下表示指定檢查已通過，並不表示每個要求的
端對端情境均已通過。 <strong>已修正</strong> 表示已重現並修正
缺陷。 <strong>失敗</strong> 表示已執行的檢查未能通過。 <strong>受阻</strong> 表示所需
涵蓋範圍並不完整。以下為完整的逐根目錄矩陣。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/java` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/server` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件失敗 | 失敗 | 建置已通過；已宣告的測試只是會失敗的佔位項目 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件失敗 | 失敗 | 建置已通過；已宣告的測試只是會失敗的佔位項目 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件失敗 | 受阻 | 因所需的鏡像項目無法取得，無法進行全新安裝 |
| `03-GettingStarted/samples/csharp/src` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/samples/java/calculator` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 協定故障；算術及除以零回歸測試通過 |
| `03-GettingStarted/samples/python` | stdio 通過 (2026-07-28)；2 項 pytest 測試及直接協定/函式檢查通過 | 通過 | Calculator stdio 檢查已通過；並非一般符合性認證 |
| `03-GettingStarted/samples/rust` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `03-GettingStarted/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 協定故障；算術及除以零回歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 項 unittest 案例通過 | 通過 | 已測試文件所述的本機可靠性演練；未聲稱整合託管服務 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 受阻 (2026-07-28) | 受阻 | 探索/模擬天氣測試已通過；刻意沒有呼叫外部 Git 及 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試涵蓋範圍仍不完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行階段未經驗證；僅作靜態盤點 | 受阻 | 未有完整執行所需的 README-only 全新設定、執行階段/工具呼叫或整合測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/08-Testing` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 所需的純 README 設置、執行階段/工具呼叫或整合未有完整測試 |

<!-- /audit:sample-results -->

### 命令及觀察所得輸出

| 檢查項目 | 命令 | 觀察所得證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中逐一： `npm ci --ignore-scripts --no-audit --no-fund`，執行已宣告的建置，以及已宣告的測試（如有） | 14 組命令通過，3 組失敗。大部分專案沒有測試。刻意停用了生命週期指令碼，因此這並非逐字執行每項 README 設置程序。 |
| 計算機迴歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者均通過。修正前，標準輸出中的啟動文字會導致 JSON 剖析失敗。已測試全部四個算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 及 `npm test` | 建置及 12 項測試通過。未有測試外部授權提供者的登入流程。 |
| Python 計算機 | `python -m pytest -q`；現有 `test_calculator.py` | 兩項 pytest 測試及直接協定/函數檢查均通過。 |
| 可靠性輔助模組 | `python -m unittest discover` 在其範例目錄中 | 六項測試通過，包括故障/重新啟動/及並行處理情況。 |
| Stdio 協定冒煙測試 | 每個工作階段獨立 `smoke-stdio.py` 啟動每個伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審查的安全工具呼叫、公開的資源/範本及提示。亦檢查了所需的新版 `resultType` 及快取欄位。 |
| Python 語法 | 剖析所有已追蹤的英文 Python 檔案，共 `ast.parse` | 已剖析 39 個檔案。這並不能證明執行階段正確性。 |
| 實驗環境鎖定檔還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 兩個最終標準鎖定檔均已還原；各有 38 個套件。冒煙檢查使用了這些確切的實驗環境。 |

進階 TypeScript 和 MCP Apps my-app 專案可成功建置，但其已宣告的
測試指令碼只是失敗佔位項目。basic-host 無法完成乾淨的
安裝，因為所設定的鏡像對所需的產物回傳 404。
不要悄悄移除這些失敗項目，亦不要稱這些範例已全面測試。

隔離的審核工具使用了 Node 24.23.0 及 Python 3.13.14。主機
有 .NET 執行階段，但沒有 .NET SDK，亦沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器及即時協定檢查均 <strong>未經核實</strong>.
沒有在共用機器上作出任何全域執行階段變更。

雲端支援的程式碼、模型淘汰/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為仍然 <strong>未經核實</strong>.
未有提供憑證。不得假設部署別名就是
標準模型 ID。並非每段 README 程式碼範例均經編譯或與
其實作比對，亦未有為所有實驗室補上缺少的冒煙測試。

## 安全性調查結果

### 內容審查

該 [來源安全指南](./02-Security/mcp-security-best-practices.md)
已涵蓋 Token 受眾驗證、禁止直通、與呼叫者綁定的控制代碼、
最低權限、輸入邊界、工具定義變更及代理同意。
該 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與用戶端/授權伺服器的職責，
優先採用 CIMD，說明 PKCE 及 SSRF 控制，並已測試 JWT 及
範圍測試。這些觀察並非對所有安全性程式碼範例作出的完整審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 已列於驗證設置中；即時提供者流程未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料及資源指示符 | 已列於驗證指引中；跨提供者互通性未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受眾驗證 / 禁止直通 | 已具備；JWT/驗證範例中的範圍測試已通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 發行者驗證 | 已修正有條件的發行者缺失規則；用戶端瀏覽器流程未經核實 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已具備；已測試機制分類 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理 | 已具備；完整代理實作未經核實 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 記載為授權伺服器的職責；實作範圍未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段及控制代碼劫持 | 控制代碼已有相關保護；所有保留的舊版工作階段未經核實 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒及暗中更改 | 邊界/已具備中繼資料變更控制；效用未經核實 | `02-Security/mcp-security-best-practices.md:76` |
| 最低權限及輸入驗證 | 已具備；但不代表每個內嵌範例均有落實 | `02-Security/mcp-security-best-practices.md:83` |
| 回送位址 / Origin / DNS 重新綁定 | 所有 HTTP 範例均未經核實 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 機密處理及 Token/PII 記錄 | 掃描器覆蓋範圍有限；歷史紀錄及所有記錄路徑未經核實 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 及資料庫 RLS | 已檢查選定文字；租戶隔離及即時身分流程未經核實 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已修正的教學文字說明有條件地在缺少`iss` 時拒絕，
具完整性保護的 MRTR 狀態，以及每次控制代碼操作均須授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需進行執行階段及逐行語義審查。本文不聲稱
所有授權、Shell、SQL、檔案路徑、Origin、Token 記錄或 PII 處理
均安全。

### 程式碼審查覆蓋範圍

此環境可用的安全性審查輔助工具只接受有變更的
檔案；初始差異為空時，亦拒絕審查基準版本。因此
其空差異回應 <strong>並非</strong> 基準版本的漏洞評估。
本文不聲稱曾獨立確認任何新的基準來源漏洞。

| # | 嚴重程度 | 檔案 | 行號 | 漏洞 | 信心程度 |
|---|----------|------|-------|---------------|------------|

表格為空，表示基準審查 **尚未完成，**, 並不代表儲存庫沒有風險。
已知相依套件警示已在受限制的警示登記冊中完整列出。
潛在敏感的來源調查結果須按 MSRC 流程處理，不應提交至公開議題。

### 相依套件及機密掃描器

| 掃描器 | 結果 | 覆蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試掃描全部 17 份 npm 清單；設定的審核服務廣泛回傳 HTTP 429，導致受阻 | 其後成功完成的 auth 專案審核仍回報一項未解決的已知警示。直接存取登記處時 TLS 失敗。失敗並不代表漏洞數目為零；新警示的覆蓋情況仍未經核實。 |
| `pip-audit` | 所有五份 Python 清單中均沒有已知漏洞；/已審查解析目標 | 計算機環境、進階需求、受限制的個案研究需求，以及兩個完全凍結的實驗環境。工具中的 pip 起初版本過舊，已在隔離環境內升級並重新審核。這些是新解析的依賴或精確環境檢查（按所述分類），並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未經核實</strong> | `dotnet list package --vulnerable --include-transitive` 需要目前缺少的 SDK。 |
| OWASP dependency-check | <strong>未經核實</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未經核實</strong> | Rust/缺少 Cargo 工具。仍有四項 Rust 警示已記錄。 |
| `govulncheck` | 不適用 | 未有偵測到 Go 清單。 |
| Gitleaks 8.30.1 | 工作樹中有三項已遮蓋的候選項目 | 私人分流審查確認，其中一項是非機密的 Shell 替換內容，另兩項是已過期的文件 JWT。其簽署有效性及這些 Token 目前是否仍獲接受，均未經核實；沒有任何一項被確認為有效憑證。已排除產生的翻譯、相依套件及建置產物。未有掃描 Git 歷史紀錄。 |

已完成的補充掃描未能在現行登記冊以外確認任何新的應用程式安全公告。
原生掃描未完成，因此這並不
證明 GitHub 已找出所有問題。如候選項目是真正的憑證，應視作已洩露：
持有人必須立即輪替該憑證，並決定是否重寫歷史紀錄。
不要將 Token 值複製到議題、PR 或本報告中。

### 儲存庫安全設定

僅檢視設定；未有作出任何變更。

| 設定 | 觀察結果 | 建議採取的行動 |
|---|---|---|
| Dependabot 警示 | 可讀取 185 項現行警示；設定端點回傳 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未經核實：HTTP 404** | 需要管理員核實；沒有開啟的 Dependabot PR 並不代表更新功能已停用。 |
| 版本更新 | 沒有已追蹤的 `.github/dependabot.yml` 或 `.yaml` 找到 | 在維護人員審查後，為每個清單目錄及生態系統加入覆蓋。 |
| CodeQL 預設設置/語言 | **未經核實：HTTP 403**, 需要管理員授權；未找到已追蹤的 CodeQL 工作流程 | 確認目前設定及所含語言的覆蓋範圍。 |
| 機密掃描/推送保護 | <strong>未經核實</strong>: 警示端點回傳 404；回應中沒有儲存庫安全設定 | 管理員必須分辨功能已停用與存取權不足兩種情況。 |
| 私人漏洞回報 | API 明確回傳 `enabled: false` | 與維護人員確認政策；文件所載的回報途徑為 MSRC。未獲批准前，不要啟用互相競爭的回報途徑。 |

## 文件問題

連結檢查器已剖析 **158 份英文 Markdown 檔案**, 並找到 **599 個本地
連結出現位置<strong> 及 </strong>601 個不重複的外部目標** （在新增報告之前）。
檢查器找到 583 個現有本地路徑及 16 個缺失路徑出現位置。外部
結果包括 530 個可連線項目、34 個 HTTP 404/個經 GET 確認的 410 候選項目、
27 個未經核實的 HTTP 回應、9 次網絡失敗，以及 1 個已略過的範例/本地 URL。
需要驗證或視乎情境而定的 404，未必表示資源已撤下。

<!-- audit:links -->

| 來源 | 目標 | 調查結果 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 缺失路徑 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 缺失路徑 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 缺失路徑 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 缺失路徑 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 缺失路徑 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 缺失路徑 (出現 2 次) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 回傳 404；替代項目未經核實 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 回傳 404；替代項目未經核實 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 回傳 404；替代項目未經核實 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 回傳 404；替代項目未經核實 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 回傳 404；替代項目未經核實 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 回傳 404；替代項目未經核實 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 回傳 404；替代項目未經核實 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 回傳 404；替代項目未經核實 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 回傳 404；替代項目未經核實 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 回傳 404；替代項目未經核實 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 回傳 404；替代項目未經核實 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 回傳 404；替代項目未經核實 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 回傳 404；替代項目未經核實 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 回傳 404；替代項目未經核實 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；替代項未核實 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；替代項未核實 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；替代項未核實 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；替代項未核實 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；替代項未核實 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；替代項未核實 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；替代項未核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；替代項未核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；替代項未核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；替代項未核實 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；替代項未核實 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；替代項未核實 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；替代項未核實 |

<!-- /audit:links -->

未有全面檢查原始 HTML 連結、標題錨點、動態產生的 URL，以及
圍欄式範例中的 URL。受限證據保留了
所有 URL/來源對應關係。沒有僅為了通過檢查而猜測替代 URL
。

根目錄 README 和學習指南現已連結至此審核，並區分舊版
範例與目前 SDK 的可用性。變更紀錄記錄了這些修正。
兩份計算器 README 說明了其實際的舊版通訊協定、測試及
stderr 要求。其他程式碼片段及完整課程表尚未
與每項變更的相依性逐一全面核對。

PR #1279 將 first-server、client 和 LLM-client TypeScript README 中的
最低版本要求提升至 Node.js 20，與鎖定的 Hono adapter 相符，而非聲稱
相容 Node.js 18。這些專案中所有已鎖定的 Node 引擎版本範圍
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上執行。

## 優先處理的修復工作

| 優先級 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 嚴重 | 審查並合併三個範圍明確的 PR，然後再次查詢警示；不要假設警示會自動關閉 | 模組 02、03、10 的維護者 | M |
| 嚴重 | 處理其餘警示組別並驗證所有受影響路徑；阻礙事項列於受限登記表 | 模組 03、04、10 及 Rust 範例維護者 | L |
| 高 | 私下分類機密候選項及無法存取的機密掃描警示；只有確認是真實憑證時才輪替 | 儲存庫安全負責人、憑證持有人 | M |
| 高 | 完成基線來源安全審查、原生生態系掃描、HTTP 檢查、雲端/資料庫檢查，以及僅依 README 進行的乾淨安裝 | 所有範例負責人 | L |
| 高 | 為舊版 SDK 範例遷移加入通訊協定層級的回歸測試；在驗證前保留明確的舊版標籤 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並補上缺少的冒煙測試；完成各範例的執行證據 | 模組 03 及其餘實驗 | L |
| 中 | 在作出任何有理據的駁回前，先根據預設分支的相依性圖核對三項過時警示 | 儲存庫安全管理員 | S |
| 中 | 確認安全設定，並在維護者審查下加入版本更新涵蓋範圍 | 儲存庫管理員 | M |
| 低 | 修復已確認的本機連結，並核實外部 404 候選連結的替代項 | 模組 02 至 12 及根目錄導覽 | M |
| 低 | 已核准的英文來源變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需由人員決定的事項

- 為尚未解決的警示組別及尚未完成的範例執行工作
  指定負責人；本報告中的負責角色並非指定到具名人員。
- 決定是否保留舊版課程，或投入資源進行經全面驗證的 SDK 遷移。
- 恢復對無法取得的已修補成品的存取權，或在相容性審查後選擇受支援的
  替代項。不得略過憑證檢查。
- 檢視受限的適用性證據後，才決定是否駁回警示；此處沒有進行任何駁回
  操作。
- 如確認任何機密候選項是真實資料，請輪替該資料，並決定是否需要
  重寫歷史記錄。此處未嘗試輪替憑證或執行破壞性歷史記錄操作。
- 請管理員核實無法存取的掃描器設定，並決定是否有意按照 MSRC 政策
  停用私人報告功能。
- 請透過安全/渠道提供已核准的雲端
  資料庫測試環境及憑證，以完成其餘即時驗證。

## 證據與結論

審核工作階段保留了帶時間戳記的警示匯出資料前後版本、/API 錯誤、
官方發佈中繼資料、清單及固定版本 JSON、npm 指令記錄、
`pip-audit` 輸出結果、精確的 stdio 請求檢查結果、連結檢查結果，以及一份
已遮蓋資料的 Gitleaks 報告。受限的配套文件引用這些成品，
但不會提交憑證或原始的已驗證安全記錄。

**符合最新 MCP 規格：部分符合。所有範例均可運作：
尚未確認。安全：尚未確認.** 基線已更新，且
特定教學及計算器缺陷已修正，但觀察到的八個
伺服器仍使用舊版通訊協定，而大量執行及/安全涵蓋範圍
尚未驗證。最近一次即時查詢仍顯示有 **185 項未關閉的 Dependabot 警示：
21 項嚴重、45 項高、97 項中，以及 22 項低**. 三個 PR 令 149 項原始警示實例的本機狀態移出其所報告的
版本範圍；另有三項即時警示在已審核的 main 中原已消除，而本機仍有 33 項
受影響或尚未修復。
機密掃描數量未知，並非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->