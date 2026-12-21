# MCP 課程驗證審核

> **歷史基準，2026 年 12 月 2 日:** 本份部分報告保留了
> 原有審核快照及樣本結果；這不是目前的遷移
> 狀態報告或安全認證。請參閱
> [修復報告](./REMEDIATION_REPORT.md) 了解其後的變更、目前的
> 驗證覆蓋範圍及尚待解決的阻礙。該補充報告將
> 另行透過 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 交付；必須先整合該 PR，其相對連結才會生效。
>
> **更正，2026 年 12 月 3 日:** 協調審核對
> 每筆記錄實際狀態的檢查發現，兩份含 185 筆記錄的匯出資料均包含
> **184 個未解決警示** (21 個嚴重、45 個高、96 個中、22 個低) 以及一個中等
> 警示，該警示已於 10 月 23 日、即本次審核之前修復。獨立的
> 分頁查詢確認了這些狀態。推送橫額顯示 184 個的數字是
> 正確的；回傳 185 筆記錄並不代表有 185 個未解決警示。建議中的修補程式
> 不會獲計作已即時關閉的警示。以下保留原有數字
> 作為歷史報告數據，而非更正後的目前狀態總數；請參閱
> [修復報告](./REMEDIATION_REPORT.md) 查看最終核對結果。
> 已解除的 Dependabot
> 警示、未解決的程式碼掃描警示及儲存庫公告均回傳
> 零；這些數字並不能證明掃描器的覆蓋範圍。秘密掃描
> 回傳 HTTP 404，而安全設定回傳 HTTP 403/404，因此這些項目
> 仍然 <strong>未經驗證</strong>. 未解決 PR 中的修補程式不代表警示已即時關閉。

## 執行摘要

**狀態：部分完成；並非安全認證.** 本次審核從
`main` 開始，時間為 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026 年 12 月 2 日。
2026. 已排除產生的翻譯及已翻譯圖片。
修正說明指的是已準備好的提取要求，而非已
合併至 `main`.

目前的規格仍是 **2026-07-28**. 若干已測試範例
使用該修訂版；八個已測試的 JavaScript/／TypeScript 伺服器仍協商使用
2025-11-25。這些是舊版相容性範例，並非目前協定的
實作。

兩份分頁式 GitHub 快照均包含 **185 個未解決 Dependabot 警示**.
沒有解除任何警示、合併任何提取要求，亦沒有輪替任何秘密。
無法存取秘密掃描；程式碼掃描警示的空白
回應並不能證明 CodeQL 涵蓋此儲存庫。

| 嚴重程度 | 之前的即時數量 | 之後的即時數量 | 本地已超出原有範圍的新數量 | 已在受審核的主分支中清除 | 本地仍受影響或未升級 |
|---|---:|---:|---:|---:|---:|
| 嚴重 | 21 | 21 | 4 | 2 | 15 |
| 高 | 45 | 45 | 36 | 0 | 9 |
| 中 | 97 | 97 | 89 | 1 | 7 |
| 低 | 22 | 22 | 20 | 0 | 2 |
| 總計 | 185 | 185 | 149 | 3 | 33 |

這些是 <strong>警示實例數量</strong>, 而非獨有漏洞數量。本地
範圍比較並不等同於 GitHub 的解決狀態、新一輪全面公告
掃描或可被利用的證明。維護者合併適用的變更並由 GitHub
重新計算警示之前，GitHub 的數量會維持不變。

受限制的補充報告包含 185 行的警示登記冊、原有
及最終版本比較、公告識別碼、修復群組、個別
阻礙及完整清單。原始的已驗證警示匯出資料及
經編輯的秘密掃描候選項目不會 **提交至此
公開儲存庫**, 這符合 [SECURITY.md](./SECURITY.md).
補充報告及指令證據會與審核工作階段一併保留。

## 基準

已於以下日期查閱官方來源： **2026-12-02 UTC**. 套件版本並非
協定版本，而發布公告亦不能證明範例可成功建置。

| 元件 | 觀察到的最新穩定版本 | 來源及資格說明 |
|---|---|---|
| MCP 規格 | 2026-07-28 | [規格](https://modelcontextprotocol.io/specification), [發布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。完整的分頁發布歷史中沒有較新的發布版本或 RC；2026-07-28-RC 早於正式發布版。 |
| Python `mcp` | 2.3.0 | [官方發布版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)；Python 3.10 或更新版本。 |
| TypeScript 拆分式 SDK | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)；client、server、core 和 server-legacy 各自是獨立套件。Node adapter 的發布版本是 2.1.2。 |
| TypeScript 單體式 `@modelcontextprotocol/sdk` | 1.32.2 | [官方發布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。請勿安裝不存在的單體式 SDK 2.4.0。 |
| C# `ModelContextProtocol` | 2.4.0 | [官方發布版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。此處仍未驗證執行階段的執行情況。 |
| Java SDK | 2.2.0 | [官方發布版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [官方發布版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AI 與底層 Java SDK 使用不同版本號。 |
| Rust `rmcp` | 3.12.1 | [官方發布版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 未找到 | 在受審核的英文模組中找不到受追蹤的 Go 相依性清單。 |
| MCP Inspector | 2.17.0 發布版本 | [官方發布版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。已設定的 npm 鏡像回報 2.16.0；發布同步狀況及 Inspector 2.17.0 的執行情況均 <strong>未經驗證</strong>. |
| 授權 | 2026-07-28 | [官方授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 安全最佳做法 | 2026-07-28 | [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 警示登記冊

受限制的登記冊中，每個即時警示均有一筆記錄，包括來源、
編號、GHSA/CVE、嚴重程度及提供的 CVSS 分數、套件、生態系統、清單、
模組、受影響範圍、已修補版本、相依關係及範圍、
Dependabot PR、以 UTC 日數計算的存在時間、基準版本、最終版本及處置方式。
缺少的欄位會標示為 <strong>未經驗證</strong>, 而不會自行推斷。

匯出資料包含所有頁面的未解決及已解除 Dependabot 警示、未解決的
程式碼掃描警示及儲存庫公告。兩份快照均回傳：

| 來源 | 觀察結果 |
|---|---|
| 未解決 Dependabot 警示 | 185：179 個 npm、2 個 pip、4 個 Rust |
| 已解除 Dependabot 警示 | 0 |
| 未解決的程式碼掃描警示 | 0；掃描器是否啟用及語言覆蓋範圍均未經驗證 |
| 未解決的秘密掃描警示 | **未經驗證：HTTP 404**, 已停用或無法存取 |
| 儲存庫安全公告 | 0 |
| 未解決的 Dependabot PR | 0；沒有可審閱或合併的 Dependabot PR |

有三個即時警示相對於受審核的 `main` 鎖定檔已過時。
受限制的附錄記錄了確切證據，並建議在考慮
解除警示之前先 `inaccurate` 重新計算。這些警示不會計作由此等修復所解決。
其他尚未解決的群組均列明負責角色、明確阻礙及
暫行緩解措施；儲存庫並未指派個別負責人。

### 已準備的提取要求

| 範圍 | 提取要求 | 新處理的原有警示實例 | 限制 |
|---|---|---:|---|
| 模組 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 全部 12 項 auth 測試均通過；這不代表 npm audit 結果完全沒有問題。 |
| 模組 03 npm 及計算器 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 兩個佔位測試指令失敗；無法在 basic-host 上乾淨安裝；舊版 SDK 遷移尚未完成。 |
| 模組 10 實驗室鎖定檔 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 另外移除了兩筆已修補的孤立鎖定項目；沒有執行外部 Git/desktop 操作。 |

使用原生套件管理工具解決相依性。未變更 npm 成品的現有 SHA512 完整性值
均予以保留。Python 鎖定檔保留原有
公開成品 URL 及雜湊；其相依圖符合原生方式 `uv`
重新產生的結果。刻意沒有加入鏡像專用的登錄檔 URL。
模組 04 的相依性淨變更為零：嘗試更新未能解決
該模組剩餘的警示。

## 清單

靜態清單包含 **77 個候選樣本/實驗室根目錄** 及 **46
相依性清單** 涵蓋模組 00 至 12。部分根目錄是總覽式
課程或內嵌程式碼實驗室；這並不表示有 77 個可獨立執行的
應用程式，也不代表已窮盡列出每個程式碼圍欄中的片段。

<!-- audit:inventory-summary -->

| 偵測到的類型 | 候選根目錄數量 |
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

受限制的清單提供所要求的每個根目錄欄位：模組、路徑、
語言、宣告的執行環境、MCP SDK 宣告及可取得時的解析版本、
提及及觀察到的協定版本、傳輸訊號、授權
審閱狀態、測試偵測、README/執行步驟審閱狀態及按嚴重程度分類的警示數量
。關鍵字比對明確不代表授權或傳輸行為正確，
亦不構成相關證明。

### 版本固定及相容性決策

- auth 範例中的目前 TypeScript 模組化套件解析至 SDK 2.4.0；
  其清單範圍與該穩定版本系列相容。
- 已測試的單體式 SDK 1.x 範例仍屬舊版。待
  匯入項目、API、清單、用戶端及協定檢查一併遷移後，才應更新其標籤；
  僅 TypeScript 建置成功並不足夠。
- 個案研究中的 Python `<2` 版本上限可維持 Chainlit/與 Semantic Kernel
  相容。新的受限解析已通過 `pip-audit`。在未測試整合前移除
  版本上限屬於 <strong>未經驗證</strong>.
- Rust `rmcp` 2.1.0 宣告落後於穩定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 範例落後於 2.1.0。在這些限制下，相容性及修復
  需要目前欠缺的工具鏈；沒有套用未經測試的主要版本升級。
- C# 2.4.0 的宣告與觀察到的 SDK 基準相符，但套件還原、
  建置、測試及協定執行仍然 <strong>未經驗證</strong>.
- Inspector 相依項目包含較舊及預發布版的 SDK 元件。
  鏡像差異令我們無法聲稱已安裝最新的 Inspector。

受限制的附錄包含來源程式碼固定版本索引及各項決策。
說明文字中的提及不會自動視為已強制執行的相依版本上限。

## 規格符合性

以下狀態適用於 <strong>所引用的證據</strong>, 而非儲存庫中的
每一處內容。文件正確不等同於執行階段符合規格。

<!-- audit:conformance -->

| 要求 | 評估 | 檔案/行號證據 | 資格說明 |
|---|---|---|---|
| 無狀態核心及要求中繼資料 | 指南正確；舊版程式碼仍然存在 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七項現代 Python 探索檢查均通過；八個已測試的 JS/／TS 目標仍使用舊版交握程序。 |
| 探索及版本錯誤 | 指南及已測試的現代子集均正確 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七個目標在收到不支援的版本時均回傳 -32022。 |
| 路由標頭及已移除的 GET/可續傳性 | 指南正確；其他 HTTP 範例未經驗證 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP 測試通過；沒有整個儲存庫層級的 HTTP 符合性斷言。 |
| MRTR 輸入要求及回應 | 已更正錯誤範例 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 範例現已使用 method/params 及物件結構描述；已根據 MCP 2.3.0 類型驗證 InputRequiredResult。 |
| 必要的 resultType | 已補充缺少的說明；已測試子集正確 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 所有觀察到的成功現代 smoke 回應均帶有 complete。 |
| 已移除的 ping 及記錄/setLevel | 已補充缺少的說明 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 已記錄每個要求的記錄級別；未有徹底測試這些方法是否不存在。 |
| Tasks 及擴充功能 | 指南正確；已更正學習指南標籤 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 未有完整執行實驗性 Tasks 整合。 |
| 快取欄位及確定性清單 | 已更正不完整的說明；觀察到已測試子集符合預期 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 已檢查現代可快取 smoke 回應；同一程序內重複取得的工具清單均保持次序。 |
| 缺少資源錯誤 -32602 | 指南正確；執行階段錯誤覆蓋範圍未經驗證 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 並未聲稱已測試每個伺服器的缺少資源分支。 |
| 3.14 取樣 | 棄用通知及替代方案正確 | `03-GettingStarted/14-sampling/README.md:4` | 由提供者支援的替代呼叫在沒有憑證時未經驗證。 |
| 5.4 Roots | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明確指出 Roots 並非存取控制機制。 |
| 5.6 取樣 | 棄用通知及替代方案正確 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 調整/未有窮盡執行提供者範例。 |
| 明確的跨呼叫控制代碼 | 指南內容正確；已補充授權說明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已記錄呼叫者綁定、逐項操作授權、有效期及撤銷。 |
| 主機/用戶端/伺服器/模型術語 | 抽樣檢查的核心定義正確；全域檢視未經驗證 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主機會建立用戶端元件；模型意圖本身並不構成 MCP 傳輸實作。 |

<!-- /audit:conformance -->

七個 Python 目標接受了 2026-07-28 的探索，並拒絕不受支援的
版本（使用 `-32022`）；八個 JavaScript/TypeScript 目標則協商採用舊版
對應項。重複 `tools/list` 要求在每個受測程序內的排序穩定。這不能證明跨執行個體排序或所有
符合性測試套件情境。
均符合。

## 抽樣結果

<strong>通過</strong> 以下表示指定檢查已通過，並不代表每個要求的
端對端情境均已通過。 <strong>已修正</strong> 表示已重現並修正
的缺陷。 <strong>失敗</strong> 表示已執行的檢查失敗。 <strong>受阻</strong> 表示所需的
測試覆蓋仍不完整。以下是完整的逐根目錄矩陣。

<!-- audit:sample-results -->

| 根目錄 | 已執行的檢查 | 狀態 | 說明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/01-first-server/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/01-first-server/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/02-client` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/02-client/solution/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/03-llm-client/solution/java` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/03-llm-client/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/03-llm-client/solution/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/06-http-streaming/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/10-advanced/code/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 套件包失敗 | 失敗 | 建置已通過；已聲明的測試只是失敗的佔位項 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `03-GettingStarted/14-sampling/code/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/14-sampling/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 套件包失敗 | 失敗 | 建置已通過；已聲明的測試只是失敗的佔位項 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 套件包失敗 | 受阻 | 所需鏡像成品無法取得，導致無法進行全新安裝 |
| `03-GettingStarted/samples/csharp/src` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/samples/java/calculator` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/samples/javascript` | npm 套件包通過；stdio 通過 (2025-11-25) | 已修正 | 已重現並修正 stdout 通訊協定失敗；算術及除以零迴歸測試通過 |
| `03-GettingStarted/samples/python` | stdio 通過 (2026-07-28)；2 項 pytest 測試及直接通訊協定/函式檢查通過 | 通過 | 計算機 stdio 檢查已通過；並非一般性的符合性認證 |
| `03-GettingStarted/samples/rust` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `03-GettingStarted/samples/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 已修正 | 已重現並修正 stdout 通訊協定失敗；算術及除以零迴歸測試通過 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `04-PracticalImplementation/samples/java/containerapp` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `04-PracticalImplementation/samples/javascript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/python` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `04-PracticalImplementation/samples/typescript` | npm 套件包通過；stdio 通過 (2025-11-25) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `05-AdvancedTopics` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `05-AdvancedTopics/web-search-mcp` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `08-BestPractices/reliability-sidecars/python` | 6 項 unittest 測試案例通過 | 通過 | 已測試文件所述的本機可靠性演練；未聲稱與託管服務整合 |
| `09-CaseStudy/docs-mcp/solution/python` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 通過 (2026-07-28) | 受阻 | stdio 冒煙測試已通過；並非完整的 README/雲端/HTTP 驗證 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 受阻 (2026-07-28) | 受阻 | 探索/模擬天氣測試已通過；刻意沒有呼叫外部 Git 和 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 套件包通過 | 受阻 | 建置/安裝檢查已通過；完整範例的/整合測試覆蓋仍不完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/02-Security` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/03-Setup` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/04-Database` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 執行階段未經驗證；僅有靜態清單 | 受阻 | 所需的僅依據 README 的全新設定、執行階段/工具呼叫或整合未有完整測試 |
| `11-MCPServerHandsOnLabs/06-Tools` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/08-Testing` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 執行階段未經核實；僅作靜態盤點 | 受阻 | 未有完整執行所需的乾淨 README-only 設定、執行階段/工具呼叫或整合 |

<!-- /audit:sample-results -->

### 指令及觀察到的輸出

| 檢查項目 | 指令 | 觀察所得證據 |
|---|---|---|
| npm 專案檢查 | 在 17 個專案中各自： `npm ci --ignore-scripts --no-audit --no-fund`、已宣告的建置，以及已宣告的測試（如有） | 14 組指令通過，3 組失敗。大部分專案沒有測試。刻意停用了生命週期指令碼，因此並非逐一實際執行所有 README 設定程序。 |
| 計算機回歸測試 | JavaScript `npm test`；TypeScript `npm test` 建置後執行共用測試 | 兩者均通過。修正前，標準輸出中的啟動文字會導致 JSON 解析失敗。測試涵蓋全部四個算術工具及除以零的情況。 |
| TypeScript 驗證 | `npm run build` 及 `npm test` | 建置及 12 項測試均通過。未有測試外部授權提供者的登入。 |
| Python 計算機 | `python -m pytest -q`；現有 `test_calculator.py` | 兩項 pytest 測試及直接協定/功能檢查均通過。 |
| 可靠性 sidecar | `python -m unittest discover` 在其範例目錄中 | 六項測試通過，包括失敗/重新啟動/及並行處理案例。 |
| Stdio 協定冒煙測試 | 工作階段本機 `smoke-stdio.py` 啟動每個伺服器並傳送 JSON-RPC | 14 項通過，1 項受阻。已測試探索或舊版初始化、重複列出工具、經審核的安全工具呼叫、已提供的資源/範本及提示。亦檢查了所需的現代 `resultType` 及快取欄位。 |
| Python 語法 | 使用以下工具解析所有受追蹤的英文 Python 檔案： `ast.parse` | 已解析 39 個檔案。這不能證明執行階段正確無誤。 |
| 實驗室鎖定還原 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 兩份最終標準鎖定檔均已還原；各有 38 個套件。冒煙測試使用這些確切的實驗室環境。 |

進階 TypeScript 及 MCP Apps my-app 專案可成功建置，但其已宣告的
測試指令碼只是失敗佔位項目。Basic-host 無法完成乾淨
安裝，因為已設定的鏡像站對所需構件回傳 404。
不要暗中移除這些失敗，亦不要稱這些範例已全面測試。

隔離的審核工具使用了 Node 24.23.0 及 Python 3.13.14。主機
有 .NET 執行階段，但沒有 .NET SDK；亦沒有 Java/Maven 或 Rust/Cargo 工具鏈。
這些建置、測試、原生掃描器及即時協定檢查均屬 <strong>未經核實</strong>.
沒有在共用機器上作出任何全域執行階段變更。

以雲端為後端的程式碼、模型退役/部署可用性、Azure
設定、即時 OAuth 提供者流程、資料庫 RLS 隔離、VS Code
互動，以及驗證測試以外的 HTTP 行為，仍然 <strong>未經核實</strong>.
沒有提供任何認證資料。不得假定部署別名是
標準模型 ID。並非所有 README 程式碼片段都經過編譯或與
其實作比對，亦未有為所有實驗室補上缺漏的冒煙測試。

## 安全性調查結果

### 內容審查

該 [原始碼安全指南](./02-Security/mcp-security-best-practices.md)
已涵蓋權杖 audience 驗證、不轉送、與呼叫方繫結的控制代碼、
最小權限、輸入邊界、工具定義變更及代理同意。
該 [驗證範例](./02-Security/samples/cimd-dcr-auth/README.md) 區分了
資源伺服器驗證與客戶端/授權伺服器的職責，
優先採用 CIMD，記錄了 PKCE 及 SSRF 控制，亦已測試 JWT 及
範圍測試。這些觀察並非對每段安全性程式碼片段的完整審查。

<!-- audit:security-coverage -->

| 主題 | 評估 | 檔案/行號證據 |
|---|---|---|
| OAuth 2.1 / PKCE | 已納入驗證設定；即時提供者流程未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保護資源中繼資料及資源指示器 | 已納入驗證指引；跨提供者互通性未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audience 驗證 / 不轉送 | 已提供；JWT/驗證範例中的範圍測試已通過 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 簽發者驗證 | 已修正有條件的缺少簽發者規則；客戶端瀏覽器流程未經核實 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 優先採用 CIMD / DCR 已棄用 | 已提供；已測試機制分類 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混淆代理 | 已提供；完整代理實作未經核實 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 已記錄為授權伺服器的職責；實作涵蓋範圍未經核實 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 工作階段及控制代碼劫持 | 控制代碼方面已提供；所有保留的舊版工作階段均未經核實 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒及 rug pull | 邊界/已提供中繼資料變更控制；成效未經核實 | `02-Security/mcp-security-best-practices.md:76` |
| 最小權限及輸入驗證 | 已提供；但不代表每個內嵌範例均有落實 | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | 所有 HTTP 範例均未經核實 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 機密資料處理及權杖/PII 記錄 | 掃描器涵蓋範圍有限；歷史記錄及所有記錄路徑均未經核實 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 及資料庫 RLS | 已檢視指定文字；租戶隔離及即時身分流程未經核實 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已更正的教學文字說明有條件的缺少`iss` 拒絕、
受完整性保護的 MRTR 狀態，以及每次控制代碼操作均須授權。
資料庫、進階 OAuth、Entra ID 及其他大型內嵌範例
仍需進行執行階段及逐行語義審查。本文並無聲稱
所有授權、shell、SQL、檔案路徑、Origin、權杖記錄或 PII 處理
均屬安全。

### 程式碼審查涵蓋範圍

此環境可用的安全審查輔助工具只接受已變更的
檔案；初始 diff 為空時，拒絕審查基準版本。因此，
其對空 diff 的回覆 <strong>並非</strong> 基準版本的漏洞評估。
本文不聲稱已獨立確認任何新的基準版本原始碼漏洞。

| # | 嚴重程度 | 檔案 | 行號 | 漏洞 | 可信度 |
|---|----------|------|-------|---------------|------------|

表格為空代表 **基準版本審查未完成，**, 並非儲存庫沒有風險。
受限制的警示登記冊已完整列出已知相依項目警示。
可能敏感的原始碼調查結果必須按 MSRC 流程處理，不得透過公開 issue 回報。

### 相依項目及機密資料掃描器

| 掃描器 | 結果 | 涵蓋範圍限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 已嘗試掃描全部 17 份 npm 清單；但已設定的審核服務因 HTTP 429 而大致受阻 | 其後成功完成的 auth 專案審核仍回報一項未解決的已知安全公告。直接存取登記處時 TLS 失敗。失敗不代表沒有漏洞；新安全公告的涵蓋範圍仍未經核實。 |
| `pip-audit` | 所有五份 Python 清單/解析目標中均沒有已知漏洞 | 計算機環境、進階 requirements、受限制的個案研究 requirements，以及兩個完全相同的凍結實驗室環境。工具的 pip 起初版本過舊，已在隔離環境中升級並重新審核。這些是新解析結果或確切環境檢查（如所述），並非掃描所有歷史鎖定檔。 |
| NuGet 原生掃描 | <strong>未經核實</strong> | `dotnet list package --vulnerable --include-transitive` 需要目前缺少的 SDK。 |
| OWASP dependency-check | <strong>未經核實</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未經核實</strong> | Rust/缺少 Cargo 工具。仍有四項 Rust 警示已記錄。 |
| `govulncheck` | 不適用 | 未偵測到 Go 清單。 |
| Gitleaks 8.30.1 | 工作樹中有三個已遮蓋的候選項目 | 私人分流審查確認其中一項是非機密的 shell 替換，另外兩項是已過期的文件 JWT。這些權杖的簽章有效性及目前是否仍會被接受，均未經核實；沒有任何一項確認為仍有效的認證資料。已排除產生的翻譯、相依項目及建置產物。未掃描 Git 歷史記錄。 |

已完成的補充掃描沒有發現超出即時登記冊所列範圍的已確認新應用程式安全公告
。原生掃描未完成，因此這並不能
證明 GitHub 已找出所有問題。若候選項目是真實認證資料，請視之為已外洩：
擁有人必須立即更換，並決定是否重寫歷史記錄。
不要將權杖值複製到 issue、PR 或本報告。

### 儲存庫安全設定

僅檢視設定；沒有作出任何變更。

| 設定 | 觀察結果 | 建議行動 |
|---|---|---|
| Dependabot 警示 | 可正常讀取 185 項即時警示；設定端點回傳 HTTP 404 | 管理員應確認設定，並在合併後允許重新計算。 |
| 安全性更新 | **未經核實：HTTP 404** | 需要管理員核實；沒有開啟的 Dependabot PR 並不能證明更新功能已停用。 |
| 版本更新 | 找不到受追蹤的 `.github/dependabot.yml` 或 `.yaml` 項目 | 維護者審查後，應為每個清單目錄及生態系統加入涵蓋範圍。 |
| CodeQL 預設設定/語言 | **未經核實：HTTP 403**, 需要管理員授權；找不到受追蹤的 CodeQL 工作流程 | 確認目前設定，以及對現有語言的涵蓋範圍。 |
| 機密資料掃描/推送保護 | <strong>未經核實</strong>: 警示端點回傳 404，回應中沒有儲存庫安全設定 | 管理員必須分辨功能已停用還是存取權限不足。 |
| 私人漏洞回報 | API 明確回傳 `enabled: false` | 請與維護者確認政策；文件列明的回報途徑是 MSRC。未經批准前，不要啟用互相競爭的回報途徑。 |

## 文件問題

連結檢查器解析了 **158 份英文 Markdown 檔案，**, 找到 **599 個本地
連結項目<strong> 以及 </strong>601 個不重複的外部目標** （在新增報告之前）。
檢查器找到 583 個現有本地路徑及 16 個失效路徑項目。外部
結果包括 530 個可連線目標、34 個 HTTP 404/（以 GET 確認的 410 個候選項目）、
27 個未經核實的 HTTP 回應、9 項網絡失敗，以及 1 個略過的範例/本地 URL。
需要驗證或視乎情境而定的 404，未必代表資源已退役。

<!-- audit:links -->

| 來源 | 目標 | 調查結果 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路徑不存在 (4 個項目) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路徑不存在 (2 個項目) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路徑不存在 (2 個項目) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路徑不存在 (4 個項目) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路徑不存在 (2 個項目) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路徑不存在 (2 個項目) |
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
圍欄式範例內的 URL 均未經全面檢查。受限證據保留了
所有 URL/來源對應關係。沒有單純為了通過檢查而猜測替代 URL
。

根目錄 README 和學習指南現已連結至此審核，並區分舊版
範例與目前 SDK 的可用情況。變更記錄載有這些修正。
兩個計算器 README 說明了其實際的舊版通訊協定、測試及
stderr 要求。其他程式碼片段和完整課程表尚未
根據每項已變更的依賴項進行全面核對。

PR #1279 將 first-server、client 和 LLM-client TypeScript README
所列的最低 Node.js 版本提高至 20，以符合鎖定版本的 Hono adapter，而非聲稱
支援 Node.js 18 相容性。這些專案中所有鎖定的 Node 引擎版本範圍
均接受 20.0.0；這是中繼資料檢查，並非在 Node.js 20 上執行。

## 優先處理事項

| 優先級 | 行動 | 負責模組/角色 | 工作量 |
|---|---|---|---|
| 緊急 | 審查並合併三個範圍明確的 PR，然後再次查詢警示；不要假設它們會自動關閉 | 模組 02、03、10 維護人員 | M |
| 緊急 | 處理其餘警示組別，並驗證每條受影響路徑；阻礙事項列於受限登記冊 | 模組 03、04、10 及 Rust 範例維護人員 | L |
| 高 | 私下分流可能的密碼候選項及無法存取的密碼掃描警示；只有確認是真實憑證時才輪替 | 儲存庫安全負責人、憑證負責人 | M |
| 高 | 完成基線原始碼安全審查、原生生態系統掃描、HTTP 檢查、雲端/資料庫檢查，以及僅根據 README 的乾淨安裝 | 所有範例負責人 | L |
| 高 | 以通訊協定層級的回歸測試遷移舊版 SDK 範例；在驗證前保留明確的舊版標籤 | 模組 03、04、09、10 | L |
| 中 | 替換失敗的佔位測試並補上缺少的冒煙測試；完成每個範例的執行證據 | 模組 03 及其餘實驗 | L |
| 中 | 在有理據地解除警示前，先根據預設分支的依賴圖核對三個過時警示 | 儲存庫安全管理員 | S |
| 中 | 確認安全設定，並在維護人員審查下加入版本更新覆蓋範圍 | 儲存庫管理員 | M |
| 低 | 修復已確認的本地連結，並核實外部 404 候選項的替代連結 | 模組 02 至 12 及根目錄導覽 | M |
| 低 | 已核准的英文來源變更合併後，重新產生翻譯 | 翻譯自動化負責人 | S |

## 需由人工決定的事項

- 為尚未解決的警示組別及未完成的範例執行工作
  指派具問責責任的負責人；本報告中的負責人角色並非指派給具名人士。
- 決定是否保留舊版課程，或撥款進行經全面驗證的 SDK 遷移。
- 恢復對無法取得的已修補成品的存取權，或在相容性審查後選擇受支援的
  替代方案。切勿略過憑證檢查。
- 只有在檢視受限的適用性
  證據後，才決定是否解除警示；本次沒有解除任何警示。
- 如果任何密碼候選項屬實，請輪替該密碼，並決定是否需要
  改寫歷史記錄。本次沒有嘗試輪替憑證或進行破壞性歷史記錄操作。
- 請管理員核實無法存取的掃描器設定，並決定
  根據 MSRC 政策停用私人報告功能是否屬有意安排。
- 透過安全渠道提供經核准的雲端/資料庫測試環境及憑證，以便完成其餘即時驗證。
  。

## 證據與結論

審核工作階段保留了帶時間戳記的前後/警示匯出資料、API 錯誤、
官方發佈中繼資料、清單及 pin JSON、npm 指令記錄、
`pip-audit` 輸出、精確的 stdio 請求檢查結果、連結結果，以及一份
已遮蓋資料的 Gitleaks 報告。受限附錄引用這些成品，
但不會提交憑證或原始的已驗證安全記錄。

**符合最新 MCP 規格：部分符合。所有範例均可運作：
未能確立。安全性：未能確立.** 基線資料是最新的，而且
已修正一些具體的教學及計算器缺陷，但有八個已觀察到的
伺服器仍使用舊版通訊協定，且大量執行/安全性覆蓋範圍
尚未核實。最後一次即時查詢仍有 **185 個未解決的 Dependabot 警示：
21 個緊急、45 個高、97 個中及 22 個低**. 三個 PR 在本地將原有的 149 個
警示個案移出其報告的版本範圍；另外三個即時警示
在已審核的 main 中原已解除，另有 33 個在本地仍受影響或未修復
。密碼掃描數量未知，並非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->