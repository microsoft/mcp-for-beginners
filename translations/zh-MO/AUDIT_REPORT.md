# MCP 課程驗證審核

> **歷史基準，2026年12月2日:** 本部分報告保留了
> 原有審核快照及樣本結果；這並非目前的遷移
> 狀況報告或安全認證。請參閱
> [修正報告](./REMEDIATION_REPORT.md) 以了解後續變更、目前的
> 驗證覆蓋範圍及尚待解決的阻礙。該配套報告正
> 另行透過 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 提交；其相對連結須待該 PR 整合後才可使用。
>
> **更正，2026年12月3日:** 協調審核對
> 每項記錄的實際狀態進行檢查後發現，兩份包含185項記錄的匯出資料均有
> **184項未解決警示** (21項嚴重、45項高危、96項中等、22項低危) 以及一項中等
> 警示已於10月23日、即本次審核之前修正。獨立
> 分頁查詢確認了這些狀態。推送橫幅所示的184項數量
> 正確；返回185項記錄並不代表有185項未解決警示。建議的修補程式不計作任何即時關閉
> 項目。以下保留原有數字，作為歷史報告數據，而非已更正的目前狀態總數；請參閱
> 修正報告
> [以了解最終核對結果。](./REMEDIATION_REPORT.md) 已忽略的 Dependabot
> 警示、未解決的程式碼掃描警示及存放庫公告均返回
> 零項；這些數字並不能證明掃描器的覆蓋範圍。秘密掃描
> 返回 HTTP 404，而安全設定返回 HTTP 403
> 404，因此這些項目/仍屬
> 未驗證 **修補程式仍在未合併的 PR 中，並不代表即時關閉了警示。**. 未合併的 PR 中的修補程式並非即時關閉警示。

## 執行摘要

**狀態：部分完成；並非安全認證.** 本次審核以
`main` 於 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026年12月2日的狀態開始，
2026. 不包括自動產生的翻譯及已翻譯的圖片。
修正說明是指已準備好的提取要求，並非已
合併至 `main`.

目前規格仍為 **2026-07-28**. 數個已測試的範例
使用該修訂版本；八個已測試的 JavaScript/TypeScript 伺服器仍協商使用
2025-11-25。這些是舊版相容性範例，並非目前協定的
實作。

兩份分頁式 GitHub 快照均包含 **185項未解決的 Dependabot 警示**.
沒有忽略任何警示、沒有合併任何提取要求，也沒有輪換任何秘密。秘密
掃描無法存取；程式碼掃描警示的空白回應並不能證明 CodeQL 涵蓋了該存放庫。
嚴重程度

| 開始時的即時數量 | 結束時的即時數量 | 本地已超出原有範圍的新項目 | 已在受審核的 main 中清除 | 本地仍受影響或尚未升級 | 嚴重 |
|---|---:|---:|---:|---:|---:|
| 高危 | 21 | 21 | 4 | 2 | 15 |
| 中等 | 45 | 45 | 36 | 0 | 9 |
| 低危 | 97 | 97 | 89 | 1 | 7 |
| 總計 | 22 | 22 | 20 | 0 | 2 |
| 這些是 | 185 | 185 | 149 | 3 | 33 |

警示實例數量 **而非獨立漏洞數量。本地**, 範圍比對並不等同於 GitHub 解決警示、重新進行全面公告掃描，
亦不能證明漏洞可被利用。GitHub 數量在
維護者合併適用變更並由 GitHub 重新計算警示之前，不會改變。
受限制的配套報告包含185列的警示登記冊、原始

及最終版本比較、公告識別碼、修正群組、個別
阻礙及完整清單。原始的已驗證警示匯出資料及
經遮蔽的秘密掃描候選項目，刻意不會提交至這個
公開存放庫 **以符合
SECURITY.md**, 配套報告及命令證據會與審核工作階段一併保留。 [基準](./SECURITY.md).
已於以下日期查核官方來源：

## 2026-12-02 UTC

套件版本並非 **協定版本，而發佈公告亦不能證明樣本可成功建置。**. 元件
觀察到的最新穩定版本

| 來源及資格說明 | MCP 規格 | 規格 |
|---|---|---|
| 發佈 | 2026-07-28 | [變更記錄](https://modelcontextprotocol.io/specification), [. 完整的分頁發佈歷史中沒有較新的發佈版本或候選版本；2026-07-28-RC 早於正式發佈版本。](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [Python](https://modelcontextprotocol.io/specification/2026-07-28/changelog)官方發佈版本 |
| ；Python 3.10 或更新版本。 `mcp` | 2.3.0 | [TypeScript 拆分式 SDK](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)官方發佈版本 |
| ；client、server、core 及 server-legacy 是不同的套件。Node adapter 發佈版本為 2.1.2。 | 2.4.0 | [TypeScript 單體式](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)官方發佈版本 |
| 。請勿安裝不存在的單體式 SDK 2.4.0。 `@modelcontextprotocol/sdk` | 1.32.2 | [C](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)官方發佈版本 |
| 。此處仍未驗證執行時的運作情況。# `ModelContextProtocol` | 2.4.0 | [Java SDK](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)官方發佈版本 |
| Spring AI | 2.2.0 | [官方發佈版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| 。Spring AI 與底層 Java SDK 的版本號不同。 | 2.1.0 | [Rust](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)官方發佈版本 |
| Go `rmcp` | 3.12.1 | [未發現](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| 在受審核的英文模組中，找不到受追蹤的 Go 相依性清單。 | MCP Inspector | 2.17.0 發佈版本 |
| 官方發佈版本 | . 已設定的 npm 鏡像回報 2.16.0；發佈版本是否一致及 Inspector 2.17.0 的執行情況均 | [未驗證](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)授權 <strong>官方授權要求</strong>. |
| 安全最佳做法 | 2026-07-28 | [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 警示登記冊 | 2026-07-28 | [受限制的登記冊為每項即時警示各設一列，包括來源、](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 編號、GHSA

CVE、嚴重程度及所提供的 CVSS 分數、套件、生態系統、清單、
模組、受影響範圍、已修補版本、相依關係及範圍、/Dependabot PR、以 UTC 天數計算的存續時間、基準版本、最終版本及處置方式。
缺失欄位會標示為
未驗證
而非推測補全。 **匯出資料包括所有頁面的未解決及已忽略 Dependabot 警示、未解決的**, 程式碼掃描警示及存放庫公告。兩份快照均返回：

來源
觀察結果

| 未解決的 Dependabot 警示 | 185項：179項 npm、2項 pip、4項 Rust |
|---|---|
| 已忽略的 Dependabot 警示 | 未解決的程式碼掃描警示 |
| 0項；掃描器是否啟用及語言覆蓋範圍未經驗證 | 0 |
| 未解決的秘密掃描警示 | 未驗證：HTTP 404 |
| 已停用或無法存取 | <strong>存放庫安全公告</strong>, 未解決的 Dependabot PR |
| 0項；沒有可供審閱或合併的 Dependabot PR | 0 |
| 相對於受審核的鎖定檔，三項即時警示已過時。 | 受限制的附錄記錄了確切證據，並建議在考慮 |

忽略警示前先重新計算。這些警示不計作本次修正的成果。 `main` 其他尚未解決的群組均列有負責職能、明確阻礙及臨時緩解措施；存放庫尚未指派任何個人負責人。
已準備的提取要求
範圍 `inaccurate` 提取要求
新近處理的原有警示實例數量
限制

### 模組 02 npm

| 全部12項 auth 測試均通過；這並不代表 npm audit 結果毫無問題。 | 模組 03 npm 及計算器 | 兩個佔位測試命令失敗；basic-host 無法乾淨安裝；舊版 SDK 遷移尚未完成。 | 模組 10 實驗鎖定檔 |
|---|---|---:|---|
| 另外也移除了兩個已修補但無依附關係的鎖定項目；並未執行外部 Git | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | desktop 操作。 |
| 使用原生套件管理器解析相依性。未變更的 npm 成品保留其既有 SHA512 完整性 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 值。Python 鎖定檔保留原有 |
| 公開成品 URL 及雜湊值；其相依性圖與原生 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 重新產生的結果一致。沒有刻意加入依鏡像而異的登錄 URL。/模組 04 的相依性沒有淨變更：嘗試更新並未解決 |

其餘警示。
清單
靜態清單包含 `uv`
77個候選樣本
實驗根目錄
及相依性清單

## ，涵蓋模組 00 至 12。部分根目錄是綜合

課程或嵌入程式碼的實驗；這並不表示有77個可獨立執行的 **應用程式，亦不代表已完整列出每個程式碼區塊。/偵測到的類型** 候選根目錄數量 **46
C** C
、Java、Python、Rust、TypeScript
Java

<!-- audit:inventory-summary -->

| JavaScript | Markdown |
|---|---|
| 嵌入的程式碼片段# | 10 |
| Notebook#Python | 1 |
| Rust | 8 |
| TypeScript | 2 |
| 受限制的清單提供所要求的逐根目錄欄位：模組、路徑、/語言、宣告的執行時環境、MCP SDK 宣告及可用時的已解析版本、 | 16 |
| 提及及觀察到的協定版本、傳輸訊號、授權 | 1 |
| 審查狀態、測試偵測、README | 19 |
| 執行步驟審查狀態，以及按嚴重程度分類的警示數量 | 6 |
| 。關鍵字比對明確不代表已證明授權或傳輸行為正確。 | 14 |

<!-- /audit:inventory-summary -->

版本鎖定及相容性決策
auth 樣本中的目前模組化 TypeScript 套件已解析至 SDK 2.4.0；
其清單範圍與該穩定版本系列相容。
已測試的單體式 SDK 1.x 範例仍屬舊版。應保留其標籤，直至/匯入項目、API、清單、用戶端及協定檢查一併遷移；僅 TypeScript
建置通過並不足夠。
案例研究中的 Python

### 版本上限保障 Chainlit

- Semantic Kernel
  相容性。新的受限解析已通過
- 。若未測試整合便移除
  版本上限，則屬
  未驗證
- Rust `<2` 2.1.0 宣告落後於穩定版 3.12.1。使用 Spring/AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性及修正
  須依賴目前缺少的工具鏈；沒有套用未經測試的主要版本升級。 `pip-audit`C
  2.4.0 的宣告與觀察到的 SDK 基準相符，但套件還原、 **建置、測試及協定執行情況仍**.
- 未驗證 `rmcp` Inspector 相依性包含較舊及預發佈的 SDK 元件。
  鏡像差異令我們無法聲稱已安裝最新的 Inspector。
  受限制的附錄包括來源行版本鎖定索引及相關決策。
- 正文提及的版本不會自動視為強制相依性上限。# 規格符合性
  以下狀態適用於 <strong>所引用的證據</strong>.
- 而非存放庫中的
  每一處。文件內容正確不等於執行時符合規格。

要求
評估

## 檔案

行號證據 <strong>資格說明</strong>, 無狀態核心及請求中繼資料
指南中的內容正確；舊版程式碼仍存在

<!-- audit:conformance -->

| 七項現代 Python 探索檢查均通過；八個已測試的 JS | TS 目標仍使用舊版交握程序。 | 探索及版本錯誤/指南及已測試的現代子集中的內容正確 | 七個目標均以 -32022 拒絕不支援的版本。 |
|---|---|---|---|
| 路由標頭及已移除的 GET | 可恢復性 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 指南中的內容正確；其他 HTTP 範例未驗證/Auth HTTP 測試通過；沒有全存放庫範圍的 HTTP 符合性聲明。 |
| MRTR 輸入請求及回應 | 已更正錯誤範例 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 範例現使用方法 |
| params 及物件結構描述；已根據 MCP 2.3.0 型別驗證 InputRequiredResult。/必要的 resultType | 已補上說明；已測試子集正確 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 所有觀察到的成功現代冒煙測試回應均包含 complete。 |
| 已移除的 ping 及 logging | setLevel | `01-CoreConcepts/mcp-2026-07-28.md:106` | 已補上說明/已記錄每個請求的記錄層級；未全面測試這些方法是否不存在。 |
| Tasks 及擴充功能 | 指南中的內容正確；已更正學習指南標籤 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 未全面執行實驗性的 Tasks 整合。 |
| 快取欄位及確定性清單/已更正不完整的說明；已觀察已測試子集 | 已檢查現代可快取的冒煙測試回應；在每個程序內重複取得的工具清單均維持原有次序。 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 缺少資源時的錯誤 -32602 |
| 指南中的內容正確；執行時錯誤覆蓋未驗證 | 並未聲稱已測試每個伺服器的缺少資源分支。 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 規格符合性 |
| 以下狀態適用於 | 所引用的證據 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 而非存放庫中的 |
| 每一處。文件內容正確有別於執行時符合規格。 | 要求 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 評估 |
| 3.14 抽樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由供應商支援的替代呼叫在沒有憑證時未經驗證。 |
| 5.4 根目錄 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明確指出根目錄並非存取控制機制。 |
| 5.6 抽樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調整/未有全面執行供應商範例。 |
| 明確的跨呼叫控制代碼 | 指南正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記錄呼叫者綁定、逐項操作授權、到期及撤銷。 |
| 主機/用戶端/伺服器/模型術語 | 抽樣的核心定義正確；整體審閱未經驗證 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主機會建立用戶端元件；模型意圖本身並不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標於 2026-07-28 接受了探索要求，並拒絕不受支援的
版本，並使用 `-32022`；八個 JavaScript/TypeScript 目標則協商使用舊版
等效版本。重複 `tools/list` 要求在
每個受測程序內的排序均穩定。這並不能證明不同實例之間的排序，亦不能證明所有
符合性測試套件情境。

## 抽樣結果

<strong>通過</strong> 以下表示指定檢查已通過，並不代表所有要求的
端對端情境均已通過。 <strong>已修正</strong> 表示已重現並修正
缺陷。 <strong>失敗</strong> 表示已執行的檢查未通過。 <strong>受阻</strong> 表示所需
測試範圍尚未完整。以下為各根目錄的完整矩陣。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/java` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/server` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件失敗 | 失敗 | 建置已通過；已宣告的測試只是會失敗的佔位項目 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件失敗 | 失敗 | 建置已通過；已宣告的測試只是會失敗的佔位項目 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件失敗 | 受阻 | 由於無法取得所需的鏡像產物，全新安裝受阻 |
| `03-GettingStarted/samples/csharp/src` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/java/calculator` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `03-GettingStarted/samples/python` | stdio 通過 (2026-07-28)；2 項 pytest 測試及直接通訊協定/函式檢查通過 | 通過 | Calculator stdio 檢查已通過；並非一般性符合性認證 |
| `03-GettingStarted/samples/rust` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `03-GettingStarted/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 已修正 | 已修正重現的 stdout 通訊協定失敗；算術及除以零回歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 項 unittest 案例通過 | 通過 | 已測試文件所述的本機可靠性演練；未聲稱整合託管服務 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 受阻 (2026-07-28) | 受阻 | 探索/模擬天氣檢查已通過；刻意沒有呼叫外部 Git 及 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件通過 | 受阻 | 建置/安裝檢查已通過；完整範例/整合測試範圍仍未完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行時未經驗證；僅有靜態清單 | 受阻 | 所需的僅依 README 進行的全新設定、執行時/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/08-Testing` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 執行階段未經核實；僅作靜態清點 | 受阻 | 所需的純 README 設定、執行階段/工具呼叫或整合未有全面測試 |

<!-- /audit:sample-results -->

### 指令及觀察到的輸出

| 檢查項目 | 指令 | 觀察到的證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中逐一執行： `npm ci --ignore-scripts --no-audit --no-fund`；已宣告的建置，以及有提供時已宣告的測試 | 14 組指令通過，3 組失敗。大部分專案沒有測試。刻意停用了生命週期指令碼，因此這並非實際執行每項 README 設定程序。 |
| 計算機回歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者均通過。修正前，標準輸出的啟動文字會導致 JSON 剖析失敗。已檢查全部四項算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 及 `npm test` | 建置及 12 項測試均通過。未有測試外部授權提供者登入。 |
| Python 計算機 | `python -m pytest -q`；現有 `test_calculator.py` | 兩項 pytest 測試及直接協定/功能檢查均已通過。 |
| 可靠性 sidecar | `python -m unittest discover` 在其範例目錄中 | 六項測試均已通過，包括失敗/後重新啟動/及並行處理情況。 |
| Stdio 協定冒煙測試 | 每個工作階段獨立的 `smoke-stdio.py` 啟動每部伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審核的安全工具呼叫、公開的資源/範本及提示。亦已檢查所需的現代 `resultType` 及快取欄位。 |
| Python 語法 | 使用以下工具剖析所有已追蹤的英文 Python 檔案： `ast.parse` | 已剖析 39 個檔案。這並不能證明執行階段正確無誤。 |
| 實驗室鎖定檔還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 兩個最終標準鎖定檔均已還原；各有 38 個套件。冒煙檢查使用了這些確切的實驗室環境。 |

進階 TypeScript 及 MCP Apps my-app 專案可成功建置，但其已宣告的
測試指令碼只是失敗佔位項目。Basic-host 無法完成純淨
安裝，因為已設定的鏡像站對所需成品回傳 404。
切勿默默移除這些失敗項目，或稱這些範例已全面測試。

隔離的審核工具使用了 Node 24.23.0 及 Python 3.13.14。主機
具備 .NET 執行階段，但沒有 .NET SDK，也沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器及即時協定檢查均 <strong>未經核實</strong>.
沒有在共用機器上作出任何全域執行階段變更。

雲端支援的程式碼、模型退役/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為仍 <strong>未經核實</strong>.
未有提供任何憑證。不可假設部署別名是
標準模型 ID。並非每段 README 範例均經編譯或與
其實作比對，而且沒有為所有實驗室補上缺少的冒煙測試。

## 安全性調查結果

### 內容審閱

該 [來源安全指南](./02-Security/mcp-security-best-practices.md)
已涵蓋權杖受眾驗證、禁止直接轉送、綁定呼叫者的控制代碼、
最小權限、輸入邊界、工具定義變更及代理同意。
該 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與用戶端/授權伺服器的職責，
優先採用 CIMD，記錄 PKCE 及 SSRF 控制，並已測試 JWT 及
範圍測試。這些觀察並非對每段安全性範例的全面審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 已包含於驗證設定；即時提供者流程未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料及資源指示符 | 已包含於驗證指引；跨提供者互通性未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受眾驗證 / 禁止直接轉送 | 已包含；JWT/驗證範例中的範圍測試已通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 簽發者驗證 | 已修正有條件的缺少簽發者規則；用戶端瀏覽器流程未經核實 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已包含；機制分類已測試 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理 | 已包含；完整代理實作未經核實 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 記錄為授權伺服器的職責；實作涵蓋範圍未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段及控制代碼劫持 | 已針對控制代碼涵蓋；所有保留的舊版工作階段未經核實 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒及 rug pull | 邊界/已包含中繼資料變更控制；成效未經核實 | `02-Security/mcp-security-best-practices.md:76` |
| 最小權限及輸入驗證 | 已包含；不代表每個內嵌範例均有執行這些措施 | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS 重新綁定 | 所有 HTTP 範例均未經核實 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 機密處理及權杖/PII 記錄 | 掃描器覆蓋範圍有限；歷史記錄及所有記錄路徑未經核實 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 及資料庫 RLS | 已檢查選定文字；租戶隔離及即時身分流程未經核實 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已修正的教學文字說明有條件的缺少簽發者時拒絕`iss` 、
具完整性保護的 MRTR 狀態，以及對每項控制代碼操作進行授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需進行執行階段及逐行語義審查。本文並未聲稱
所有授權、shell、SQL、檔案路徑、Origin、權杖記錄或 PII 處理
均安全。

### 程式碼審查覆蓋範圍

此環境可用的安全審查輔助工具只接受已變更
的檔案；初始差異為空時，拒絕審查基線。因此
其空差異回應 <strong>並非</strong> 基線漏洞評估。
本文不宣稱已獨立確認任何新的基線原始碼漏洞。

| # | 嚴重程度 | 檔案 | 行號 | 漏洞 | 可信度 |
|---|----------|------|-------|---------------|------------|

空白表格記錄的是 **基線審查未完成，**, 而非儲存庫風險為零。
受限制的警示登記冊已完整列出已知的依賴項警示。
可能敏感的來源發現必須遵循 MSRC 流程，而非公開議題。

### 依賴項及機密掃描器

| 掃描器 | 結果 | 覆蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試掃描全部 17 個 npm manifest；由於已設定的審核服務回傳 HTTP 429，掃描大致受阻 | 其後成功對 auth 專案執行的審核仍回報一項未解決的已知警示。直接存取 registry 時 TLS 連線失敗。失敗不代表零漏洞；新警示的覆蓋範圍仍未經核實。 |
| `pip-audit` | 在所有五個 Python manifest/解析目標中均未發現已知漏洞 | 計算機環境、進階 requirements、受限制的案例研究 requirements，以及兩個確切凍結的實驗室環境。工具的 pip 起初版本過舊，已在隔離環境中升級並重新審核。這些是按所述新解析的依賴項或確切環境檢查，並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未經核實</strong> | `dotnet list package --vulnerable --include-transitive` 需要目前缺少的 SDK。 |
| OWASP dependency-check | <strong>未經核實</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未經核實</strong> | Rust/缺少 Cargo 工具。四項 Rust 警示仍有記錄。 |
| `govulncheck` | 不適用 | 未發現 Go manifest。 |
| Gitleaks 8.30.1 | 三項已遮蓋的工作樹候選項目 | 私下分流後確認，其中一項是非機密的 shell 替換內容，另兩項是已過期的文件 JWT。其簽章有效性及目前是否仍接受這些權杖均未經核實；沒有任何一項確認為有效憑證。已排除產生的翻譯、依賴項及建置內容。未掃描 Git 歷史記錄。 |

已完成的補充掃描未確認任何新的應用程式警示
超出即時登記冊所列範圍。由於原生掃描未完成，這並不
證明 GitHub 已找出所有問題。若某候選項目是真正的憑證，請視為
已遭洩露：擁有人必須立即輪換，並決定是否改寫
歷史記錄。切勿在議題、PR 或本報告中複製權杖值。

### 儲存庫安全性設定

僅檢查設定；沒有作出任何變更。

| 設定 | 觀察結果 | 建議採取的行動 |
|---|---|---|
| Dependabot 警示 | 可正常讀取 185 項即時警示；設定端點回傳 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未經核實：HTTP 404** | 需要管理員驗證；沒有開啟中的 Dependabot PR，並不代表更新已停用。 |
| 版本更新 | 沒有已追蹤的 `.github/dependabot.yml` 或 `.yaml` 找到 | 維護者審閱後，應為每個 manifest 目錄及生態系統加入覆蓋。 |
| CodeQL 預設設定/語言 | **未經核實：HTTP 403**, 需要管理員授權；未發現已追蹤的 CodeQL 工作流程 | 確認實際設定及對現有語言的覆蓋範圍。 |
| 機密掃描/推送保護 | <strong>未經核實</strong>: 警示端點回傳 404，回應中沒有儲存庫安全性設定 | 管理員必須分辨功能已停用，還是存取權限不足。 |
| 私下回報漏洞 | API 明確回傳 `enabled: false` | 請與維護者確認政策；已記錄的回報途徑為 MSRC。未經批准，切勿啟用與之競爭的回報途徑。 |

## 文件問題

連結檢查工具剖析了 **158 個英文 Markdown 檔案，**, 找到 **599 個本機
連結出現位置<strong> 及 </strong>601 個不同的外部目標** （不包括新報告）。
工具找到 583 個現有本機路徑及 16 個缺失路徑出現位置。外部
結果為 530 個可連線目標、34 個 HTTP 404/個經 GET 確認的 410 候選項目、
27 個未經核實的 HTTP 回應、9 個網絡失敗，以及 1 個略過的範例/本機 URL。
需要驗證或取決於內容的 404，未必表示資源已退役。

<!-- audit:links -->

| 來源 | 目標 | 調查結果 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路徑不存在 (出現 4 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路徑不存在 (出現 2 次) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路徑不存在 (出現 2 次) |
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
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；替代項未經核實 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；替代項未經核實 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；替代項未經核實 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；替代項未經核實 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；替代項未經核實 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；替代項未經核實 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；替代項未經核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；替代項未經核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；替代項未經核實 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；替代項未經核實 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；替代項未經核實 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；替代項未經核實 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；替代項未經核實 |

<!-- /audit:links -->

原始 HTML 連結、標題錨點、動態產生的 URL，以及位於
圍欄式範例內的 URL 均未經全面檢查。受限制的證據保留了
所有 URL/來源對應關係。沒有為了單純通過
檢查而猜測替代 URL。

根目錄 README 和學習指南現已連結至本審計，並區分舊版
範例與目前 SDK 的可用情況。變更日誌記錄了這些修正。
兩份計算器 README 說明了其實際的舊版通訊協定、測試及
stderr 要求。其他程式碼片段及完整課程表尚未
與每項已變更依賴項逐一全面核對。

PR #1279 將 first-server、client 及 LLM-client TypeScript README
中的最低版本要求提高至 Node.js 20，與已鎖定的 Hono adapter 相符，而非承諾
兼容 Node.js 18。這些專案中所有已鎖定的 Node 引擎版本範圍
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上執行。

## 優先處理事項

| 優先級 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 關鍵 | 審查並合併三個範圍明確的 PR，然後再次查詢警示；不要假設警示會自動關閉 | 模組 02、03、10 的維護人員 | M |
| 關鍵 | 處理餘下的警示組別，並驗證每條受影響路徑；阻礙事項列於受限制的登記冊 | 模組 03、04、10 及 Rust 範例的維護人員 | L |
| 高 | 私下分流疑似機密資料，以及無法存取的機密資料掃描警示；只有確認存在真實憑證後才輪替 | 儲存庫安全負責人、憑證負責人 | M |
| 高 | 完成基線原始碼安全審查、原生生態系統掃描、HTTP 檢查、雲端/資料庫檢查，以及僅根據 README 進行的全新安裝 | 所有範例負責人 | L |
| 高 | 為舊版 SDK 範例遷移，並加入通訊協定層級的回歸測試；在驗證完成前保留明確的舊版標籤 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並補上缺少的冒煙測試；完成各範例的執行證據 | 模組 03 及其餘實驗 | L |
| 中 | 在有理據地忽略任何警示前，先根據預設分支的依賴圖核對三項過時警示 | 儲存庫安全管理員 | S |
| 中 | 確認安全設定，並在維護人員審查下加入版本更新覆蓋範圍 | 儲存庫管理員 | M |
| 低 | 修復已確認的本地連結，並驗證外部 404 候選項的替代連結 | 模組 02 至 12 及根目錄導覽 | M |
| 低 | 獲批准的英文來源變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需由人工作出的決定

- 為尚未解決的警示組別及未完成的範例
  執行工作指定問責負責人；本報告中的負責人角色並非指派給具名人士。
- 決定保留舊版課程，還是投入資源完成經充分驗證的 SDK 遷移。
- 恢復對無法取得的已修補成品的存取權，或在兼容性審查後
  選擇受支援的替代項。切勿略過憑證檢查。
- 只有在檢視受限制的適用性
  證據後，才決定是否忽略警示；本次未有忽略任何警示。
- 如任何疑似機密資料屬實，請輪替相關憑證，並決定是否需要
  重寫歷史記錄。本次未有嘗試輪替憑證或進行破壞性歷史記錄操作。
- 請管理員核實無法存取的掃描器設定，並決定
  根據 MSRC 政策停用私人報告是否屬有意安排。
- 透過安全渠道提供經批准的雲端/資料庫測試環境及憑證，
  以完成餘下的即時驗證。

## 證據及結論

審計工作階段保留了具時間戳記的警示前後/匯出資料、API 錯誤、
官方版本中繼資料、庫存及固定版本 JSON、npm 命令記錄、
`pip-audit` 輸出、精確的標準輸入／輸出請求檢查結果、連結結果，以及一份
已遮蓋資料的 Gitleaks 報告。受限制的附屬文件參照這些成品，
而不會提交憑證或原始的已驗證安全記錄。

**符合最新 MCP 規格：部分符合。所有範例均能正常運作：
未能確立。安全：未能確立.** 基線資料是最新的，且已修正特定的教學及計算器缺陷，
但觀察到的八個伺服器仍使用舊版通訊協定，並且有大量執行
安全覆蓋範圍/尚未經核實。
最近一次即時查詢仍顯示有 **185 項未解決的 Dependabot 警示：
21 項嚴重、45 項高危、97 項中危及 22 項低危**. 三個 PR 在本地將原有的 149 個警示個案移出其所報告的範圍；另外三項即時警示
在已審計的 main 中已經解除，而本地仍有 33 項受影響或尚未修復
的個案。機密資料掃描的數量未知，並非零。
未知，並非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->