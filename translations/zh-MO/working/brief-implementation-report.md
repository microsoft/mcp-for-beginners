# 生產環境差距簡報：實施報告

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**報告日期:** 2026-12-05.
**簡報:** 《MCP 初學者：現行課程在生產環境方面的不足》
以 `063e064` 穩定修訂版 2026-07-28 為基準進行審核。
**分支基礎:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**範圍:** 模組 00–12 的英文來源、根目錄文件及 CI。沒有編輯
`translations/` 或 `translated_images/` 下的任何檔案。

> [!NOTE]
> 本報告取代
> [2026-07-28 遷移清單](mcp-2026-07-28-migration.md) 中兩者
> 不一致之處的未解決差距陳述。該清單保持不變，作為附有日期的審核歷史記錄。

## 如何閱讀結果

**缺少的用戶端/伺服器閘門現已實施.** 計劃核對
於 12 月 5 日發現，原有閘門只測試伺服器。後續工作
加入全部 32 個必要的上游用戶端情境及一個負面用戶端，並
保留了證據。根據以下教學/測試裝置
準則，36 個矩陣項目均為 OK，這並非生產環境就緒認證。五項標準
伺服器失敗已修正； **另有 29 項明確列為
課程範圍內尚未實施**.

- <strong>已測試</strong> 表示已簽入測試，以檢驗相關行為，並已在以下
  環境中通過。
- <strong>已教授</strong> 表示課程講解了該規則，但課程範例沒有可
  執行的介面。原因已列明。
- <strong>未驗證</strong> 表示未執行的檢查，並附有原因。
- 差距矩陣中的 OK 狀態表示已執行簡報建議的行動，而且其測試裝置或測試已通過。這並不代表
  課程中的每個實作
  均獲認證。

## 環境

| 工具 | 使用的版本 | 儲存庫目標版本 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (建置機器上不可用；未能驗證確切修補版本) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上游一致性測試 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 版本 `c37eec8` | 請參閱 [一致性測試版本鎖定](#open-decisions-and-defaults) |

所有本機執行均在 Windows 11 上進行。套件還原使用內部鏡像，因此公開 npm 或 PyPI 還原
未驗證。

上述本機環境有別於
[已觀察到的 GitHub Actions 執行結果](#observed-github-actions)。
[附有日期的遠端觀察結果](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
使用相同的 Python 用戶端，沒有憑證，也沒有呼叫工具。

## 第 10 節重現測試

| 指令 | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 項測試 OK，包括 localhost/127.0.0.1 Origin 接受，以及拒絕外部 Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 項測試 OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 項通過 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 項通過 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 項通過 |

12 月 5 日在遠端觀察變更後，重新執行了全部五項指令。
變更迴環 Origin 後，重新執行了 3.17 協定測試及兩次上游
伺服器執行：課程伺服器有 29 項已知、0 項非預期及 0 項過期
基線檢查；參考測試裝置在沒有基線的情況下，通過全部 37 個必要情境。擴展遷移測試套件另外通過
了 **25 項測試，
21 個子測試**; ；其五項觀察測試只使用迴環或凍結訊框。

3.18 HTTP 就緒探測現在不會在首次冷啟動時逾時。修正位於
此處 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
沒有放寬任何斷言。

### 範例 CI 及語言測試套件

範例執行器為 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)，由
驅動 [`samples.json`](../../../.github/samples.json)。其自身單元測試通過 (55 項 OK，
包括遠端擷取內容變更時選取離線遷移測試套件).
這些是各個測試套件的結果，並非整個課程的通過率。

| 生態系統 | 結果 | 未執行及原因 |
| --- | --- | --- |
| npm (TypeScript) | 通過 | 無 |
| pip (Python) | 通過 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 未驗證 (需要 AI Toolkit 主機)。模組 05 的測試套件指令通過 (33 項)，但其 CI 安裝未經驗證，因為鏡像版本落後 `openai==3.61.0`於一項上游 Dependabot 版本鎖定 |
| NuGet (.NET) | 通過 | 無 |
| Maven (Java) | 通過 | 無 |
| Cargo (Rust) | 通過 | `03-llm-client` 而且 `06-http-streaming` HTTP 伺服器需要 C 編譯器來編譯 `ring`/`aws-lc-sys`；此機器上未經驗證 |
| 上游一致性測試 | 後續本機執行：32 個必要用戶端情境通過 (402 項檢查)；37 個必要測試裝置伺服器情境通過；兩項負面控制均按預期失敗；標準伺服器有 29 項已知、0 項非預期及 0 項過期失敗 | 較早的 GitHub Actions 執行結果於 `def2bac38` 只涵蓋伺服器及 34 項標準失敗；不能證明後續工作已完成 |

單獨執行 `pytest` 會 `05-AdvancedTopics` 用來收集實驗室資料夾
，其中 `client.py` 和 `server.py` 名稱會互相衝突。
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 現已將其範圍限制
在模組測試套件內，與 CI 指令一致。各實驗室保留自己的
`unittest` 指令。

### 已觀察到的 GitHub Actions 執行結果

這次 [一致性測試執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
已於 **2026-12-05 01:58:02 UTC** 成功完成，
`def2bac38bfe60a1c4e59e6d28f708eaef134846`。其記錄顯示：

- 標準伺服器：34 項基線已知失敗，0 項非預期，0 項過期。
- 測試裝置伺服器：沒有必要檢查失敗。
- 負面測試裝置：只在三項預期版本檢查上以結束碼 1 結束。

同一修訂版本的 [範例 CI 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
已於 **2026-12-05 02:08:12 UTC**:
成功完成， **全部 58 個工作** 均已成功 (包括選擇工作及 57 個範例工作)。當中包括
TypeScript 驗證測試、線路驅動程式、Python/.NET 合約及 Java/Rust 測試套件。
工作流程在 `ubuntu-24.04`上執行；五個課程 3.20 語言工作，包括
新的離線遠端觀察測試，均已通過。這些是工作流程工作
的結果，並非整個課程的測試案例通過率。

這些執行結果取代了 `da9ffd081`處較早的證據，包括報告中
先前尚待 Linux 驗證的備註。它們只證明指定修訂版本的狀態；
排隊中的工作或較早修訂版本的通過結果，均不能證明較新的提交。

### 一致性測試後續工作，12 月 5 日

新增的 [用戶端閘門](../.github/conformance/README.md#sdk-client-and-negative-client)
沒有失敗基線。全部 32 個必要情境均已通過，包括
簽發者負面案例、範圍升級、metadata、標頭鏡像及 MRTR。
另有七個資訊性情境明確標示為此
驅動程式不支援，並另行保留其上游失敗記錄。

缺少 metadata 的用戶端只會在
`request-metadata:sep-2575-client-populates-meta`時失敗。七項執行器測試涵蓋
缺少結果、非預期通過及錯誤失敗。兩項真實閘道測試
涵蓋已修復的訂閱串流及身份 metadata。全部五項 §10
指令在變更後仍保留其記錄的通過數目。

標準基線由 34 項縮減至 29 項，原因是修復了緩衝的監聽
回應、加入副本版本 metadata，以及在 3.17 HTTP 語言連接埠中允許只限迴環的 Origin。
。
每個剩餘項目均標示為 `not implemented in lesson scope`；
雙工具籃子範例沒有提供這些上游測試裝置功能。
另外，完整參考測試裝置在沒有基線的情況下，通過全部 37 個必要伺服器情境。
該測試裝置結果不代表課程範例已獲認證。

已鎖定版本的 `json-schema-ref-no-deref` 用戶端模擬程式需要明確
選取較舊的生命週期。其通過結果證明安全 `$ref` 處理，而非支援七月線路
協定。驅動程式會把此例外與其他線路證據一併記錄。

## 更新後的差距矩陣

每一列均保留簡報對該範疇的措辭。簡報中的行號指
向已審核的提交。

| 規範範疇 | 原狀 | 現狀 | 證據 | 剩餘問題或阻礙 |
| --- | --- | --- | --- | --- |
| 現代請求封套及版本錯誤 | OK | OK | 已註釋的封套位於 [第一個伺服器](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 檢查項目 `-32022` 中的 `supported`/`requested` | 無 |
| 用戶端是否必須先探索？ | 不正確 | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) 現在說明「此用戶端會先進行探索」，並展示兩個有效的首個請求； [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 會傳送 `tools/list` 作為五種語言中的首個現代請求 | 無 |
| 身份欄位與驗證 | 不一致 | OK | [Security](../02-Security/README.md) 和 [Core Concepts](../01-CoreConcepts/README.md) 兩者說法一致：身份是 SHOULD，而且是範例慣例。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 無 |
| Stdio 相容性及回退 | 淺層 | OK | 凍結的對等端位於 [課程 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 項測試，包括遠端觀察保護措施) 以及 TypeScript、C#、Rust 和 Java 連接埠。權限錯誤與回退分開處理 | 遠端觀察結果不能證明託管環境支援七月版本 |
| 沒有工作階段；由伺服器發出的控制代碼 | OK | OK | 「索取票據」的措辭見於 [3.17](../03-GettingStarted/17-stateless-core/README.md)；呼叫者 A 的控制代碼對呼叫者 B 會遭拒 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| 必要 HTTP 標頭及過時的 GET | OK | OK | 負面標頭案例於 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)中重用，包括 `test_tools_list_without_mcp_name_passes` | 無 |
| 自訂參數鏡像及閘道政策 | 淺層 | OK | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md)：已註釋的非機密 `region`、有效/及無效註釋、本文不一致；Python (44 項測試) 及 [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 沒有在實際閘道上套用可選的 APIM 政策 (未驗證；沒有付費資源) |
| SSE 回應遺失、重試 | 淺層 | OK | 閘道回應遺失測試 (新的請求 ID 不會重複寫入); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [即時追蹤記錄](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 即時追蹤使用記憶體內傳輸 |
| 訂閱與請求通知 | 淺層 | OK | [課程 3.19](../03-GettingStarted/19-subscriptions/README.md)：確認、篩選、訂閱 ID、切斷並重新監聽， `test_graceful_close_then_relisten_and_refetch`; [線路記錄器](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | 僅 Python |
| 快取欄位及穩定的工具順序 | OK | OK | 3.17 檢查； [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 無 |
| 私有快取、分頁、提示快取成本效益 | 淺層 | OK | [快取實驗室](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13：冷/暖/及已過期項目計數、不同游標、呼叫者切換、一項 `listChanged` 失效處理；MRTR 絕不快取，提示前綴穩定性另行測量); [TypeScript 連接埠](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 提示前綴穩定性以位元組計算，而非以供應商快取命中計算 |
| 資源及保留錯誤 | OK | OK | 錯誤快速參考，載於 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) 涵蓋 `-32021`、舊伺服器 `-32002` 及保留範圍 | 無 |
| 已移除的方法及已棄用的 Logging | OK | OK | 參考卡上的記錄級別備註； `ping` 及 `logging/setLevel` 返回 `404` 並 `-32601` 位於 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| MCP hop 上的追蹤傳播 | 淺層 | OK | W3C `traceparent`/`tracestate`/`baggage` 閘道測試中的斷言；兩個程序之間的關聯追蹤位於 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 沒有執行任何匯出器後端 |
| MRTR 及 `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 會拒絕未知值，並將「缺省表示完整」限定於較早的對等端 | 無 |
| URL 模式引導 | 淺層 | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：目的地必須準確、取得同意、不預先擷取、訊框中不含機密、針對結果重試、不 `elicitation/complete`；與 Java 保持一致 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 不會啟動瀏覽器；目的地是 loopback fixture |
| Roots/作為相容性概念的 Sampling | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) 會保留其 URL 及重新導向； [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 會先列出明確引數； [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 是「直接呼叫模型」 | 無 |
| 通用擴充協商 | 淺層 | OK | 相同要求在有及沒有擴充功能時的比較，見 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 及 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)；EMA 不支援時的後備方案 | 無 |
| 擴充功能發布政策 | 過時 | OK | Experimental、Beta 及 Stable，以及套件、wire 與 host 支援，載於 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 |
| Async Tasks | 淺層 | OK | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md)：選擇加入、即時處理與 task、重新啟動、帶抖動的輪詢、 `tasks/update`、終端結果、取消意圖、錯誤呼叫者；Python (21 項測試) 及 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks 規格固定於 `ext-tasks@cc9aaac`；沒有 TypeScript 或 Rust Tasks 實驗 |
| MCP Apps | OK | OK | 不含 UI 的 host 比較，見 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 無 |
| 企業受管理驗證及 M2M 擴充功能 | 缺失 | OK | [企業選修項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：七份 HTTP 對話紀錄，Python (33 項測試) 及 TypeScript (13)；三種不同受眾、拒絕錯誤受眾，以及不支援時的後備方案 | 僅限本機發行者：實際的 Entra 和 Okta、SAML assertions，以及 fixture 的 `server/discover` 尚未驗證 |
| Skills、Server Cards、Events | 缺失 | OK | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 附有階段及日期；其中一項範圍有限的選修項目在 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 項測試)；card 及 skill 檢查在 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 僅在 host 端測試 Skills |
| OAuth、資源中繼資料、CIMD/DCR | OK | OK | 註冊次序載於 [Security](../02-Security/README.md)；保留 DCR 後備方案測試 | 無 |
| RFC 9207 混淆檢查 | OK | OK | 課程連結至 `flow.test.ts` 案例，並列出三個發行者 | 無 |
| 範圍及逐步提升權限 | 淺層 | OK | 範圍聯集、有限次數重試、拒絕時保留現有存取權：閘道逐步提升權限測試 | 沒有 PKCE 瀏覽器流程 (尚未驗證) |
| 重新整理權杖及依路徑探索發行者 | 淺層 | OK | 企業測試中的帶路徑發行者探索次序及遭拒的重新整理權杖；兩者都不會擴大存取權 | 無 |
| 權杖直通、代理人、SSRF、handle 竊取 | OK | OK | 現代端點的「State-handle 劫持」，載於 [Security](../02-Security/README.md) | 無 |
| 工具投毒、注入的工具輸出、供應鏈 | 淺層 | OK | 離線閘門，見 [探索與信任](../06-CommunityContributions/discover-vs-trust/README.md)：描述變更後須重新取得批准，輸出仍是資料；工具設計檢查 | 無 |
| Registry/探索/發布 | 淺層 | OK | 本機 `server.json` 根據固定版本的結構描述驗證；核對套件身分及命名空間；不會提交至公開平台 | 無 |
| Inspector、合約及迴歸 | 淺層 | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) 現已包括 32 個必需 SDK 用戶端情境及 37 個必需 fixture 伺服器情境、保留的 wire 記錄，以及適用於兩種角色的精確失敗負面控制； [後續結果](#conformance-follow-up-december-5) | Canonical 伺服器仍保留 29 項標記為 `not implemented in lesson scope`的檢查；fixture 的成功結果並不能為它作認證。明確標示一個上游用戶端 mock 為舊版；此驅動程式不支援七個資訊性情境。Inspector 2.17.0 仍未驗證 |
| 橫向擴展、無伺服器及成本/延遲 | 淺層 | OK | [雙複本實驗](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：獨立程序、共用儲存區、替換複本、延遲及關聯追蹤 (7 項測試) | ACA 部署是可選的選修項目，並未執行 (尚未驗證；須付費) |
| 工具設計及結構化結果 | 淺層 | OK | [工具設計](../08-BestPractices/tool-design/README.md) (37 項測試)：陣列及純量輸出、結構描述失敗、有限組合、僅限本機 `$ref` | 模型工具選擇使用確定性 stub，而非即時模型 |
| 空的分頁游標 | OK | OK | 在 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 中分別測試空游標及省略游標 |
| 跨語言遷移 | 不一致 | OK | 一份 [共用 wire 對話紀錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [張卡片](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 按語言劃分； [功能矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 附有 [附日期的 Learn 擷取資料](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 以及預期不支援的現代探測 | Go 和 Ruby 僅有參考說明；Foundry 代管修訂版本仍未驗證 |
| 貢獻者指引及證據時效 | 過時 | OK | [AGENTS.md](../AGENTS.md) 使用 00–12、C 的# 2.4.1 列及明確的取代規則 | 無 |

## 規範檢查清單的涵蓋情況

| 檢查清單項目 | 課程 | 測試 | 結果 |
| --- | --- | --- | --- |
| M1 沒有 sessions；handle 不是授權憑證 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (拒絕呼叫者 B 使用呼叫者 A 的 handle); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| M2 不呼叫 initialize；每個要求 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [第一個伺服器](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 已測試 |
| M3 `server/discover`；stdio 探測規則 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 及連接埠 | 已測試 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 (Python) |
| M5 沒有 `ping`/`logging/setLevel`；每個要求 `logLevel` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試 |
| M6 Tasks 須選擇加入；取得/更新/取消 | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 已測試 |
| M7 MRTR `input_required`、全新 ID、不透明的繫結狀態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 已測試 |
| M8 `resultType`；拒絕未知值；僅對較早的對等端接受缺省值 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 已測試 |
| M9 不支援 SSE 恢復；使用新 ID；應用程式層級的重播安全性 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 |
| m1 擴充協商 | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 選修項目](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 已測試 |
| m2 W3C 追蹤金鑰，見 `_meta` | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md), [兩個複本](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已測試 |
| m3 確定性 `tools/list` 次序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`；不是憑證 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 已測試 |
| m5 `ttlMs`/`cacheScope`；私有快取；TTL 不代表輪詢 | [快取實驗](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 已測試 |
| m6 缺少資源 `-32602`；接受舊版 `-32002` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 已測試；接受 `-32002` 有教授 (沒有舊版資源伺服器 fixture) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`；企業測試 | 已測試 |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [企業對話紀錄 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 測試； [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 |
| m9 以發行者為鍵的憑證 | [Security](../02-Security/README.md) | `flow.test.ts`；企業 Python 及 TypeScript 測試 | 已測試 |
| m10 JSON Schema 2020-12；任何 JSON 值；不連網 `$ref`；有界組合 | [工具設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20 輸出結構描述測試 | 已測試 |
| m11 無 `elicitation/complete`；敏感輸入使用 URL 模式 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 已測試 |
| 錯誤分配 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway， `-32021` Tasks， `-32022` 3.17 | 已測試；已教授「絕不輸出 `-32002` 或 `-32042`」 |
| D1 根目錄、抽樣、協定記錄 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 已測試替代方案：明確拒絕 handle（處理程序）於 `test_advanced.py`；每個請求 `logLevel` 內 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試替代方案；已教授 2027-07-28 的資格日期，但沒有承諾移除 |
| D2 舊版 HTTP+SSE | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 舊式裸露 `404` 內 `05-AdvancedTopics/tests/conftest.py` | 已測試 |
| D3 抽樣 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 無 | 已教授：目前沒有樣本傳送 Sampling |
| D4 僅供相容的 DCR | [安全性](../02-Security/README.md) | 保留 DCR 後備方案測試 | 已測試 |
| PR 2710 數值界限 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 已教授：修正結構描述產生器，不涉及執行階段介面 |
| SEP-2596 生命週期、SEP-1850 流程 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 作為流程教授，而非 RPC |
| SEP-2207 更新權杖 | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 拒絕更新權杖測試 | 已測試 |
| SEP-2350 範圍累積 | [Gateway 實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 逐步提升權限測試 | 已測試 |
| SEP-2351 AS 中繼資料順序 | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 含路徑的 issuer 測試 | 已測試 |
| PR 2463 清單 = 已授權集合，可以為空 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md), [快取實驗](../04-PracticalImplementation/caching/README.md) | 呼叫者切換於 `test_caching.py` | 已教授；已測試每位呼叫者各自的清單，但沒有測試空的已授權清單 |
| 分頁：空游標、單一範圍、抖動/退避 | [分頁](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 已測試 |
| 取消和 HTTP 框架 | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | 已測試 |
| SSE 保活訊號、 `X-Accel-Buffering: no` | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 已測試 |
| stdio 生命週期、關閉、請求 ID 唯一性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [即時](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | 標準輸入關閉測試；請求 ID 測試於 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 已測試 |
| 表單中不含密碼；Roots 不會強制執行；completions 上限為 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 訊框中密碼測試於 `test_url_mode.py` | 已測試表單；已教授上限 100 (沒有課程範例實作 completion) |
| SEP-2484 是 SEP 閘門 | [Conformance README](../.github/conformance/README.md) | 無 | 已教授 |
| 擴充功能：Apps (穩定) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 現有 Apps 主機專案 | 以「有主機但沒有 UI」作比較教授 |
| 擴充功能：EMA、用戶端認證 (穩定) | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 (本機 issuers) |
| 擴充功能：Tasks (Beta) | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 是任務 ID；取消不等於完成 | 已測試 |
| 擴充功能：Skills、Server Cards、Events (Beta) | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 已測試 (選修內容) |
| 擴充功能：實驗性 | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 無 | 已教授：固定修訂版本，僅供選修內容 |

## 變更摘要

| 簡要章節 | 項目 | 變更內容 | 檔案 | 測試 | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 缺口 1：私有快取 | 雙主體快取用戶端；一次 `listChanged` 失效處理；MRTR 絕不快取 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 通過 |
| §1, §6.2 | 缺口 2：監聽及復原 | 第 3.19 課，包含兩個擷取的串流、重新監聽及操作鍵 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 通過 |
| §1, §6.3 | 缺口 3：持久 Tasks | Python 和 C 的 Tasks 實驗# (2.4.1 Tasks 套件) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 通過 |
| §1, §6.5 | 缺口 4：gateway | `x-mcp-header` 鏡像、已驗證政策、逐步提升權限及 W3C 追蹤 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 通過 |
| §1, §6.7 | 缺口 5：遷移閘門 | 第 3.20 課，包含五種語言中已凍結的對等端 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 通過 |
| §2 | SDK 遷移卡 | TypeScript、Python、C#、Rust 和 Java 卡；Go/Ruby 參考說明；層級及工具說明 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 第 3.20 課測試套件 | 通過 |
| §2, §4 | C# 2.4.1 | 回歸測試後將固定版本由 2.4.0 更新；新增 Tasks 套件 | `.csproj` 模組 03–05 下的檔案 | NuGet 測試套件 | 通過 |
| §3 | 缺口矩陣列 | 全部 36 列現均為 OK，並附有剩餘事項註記 | 參閱 [缺口矩陣](#updated-gap-matrix) | 如所列 | 通過 |
| §4 | 3.18 就緒探測 | 探測會等待實際回應；沒有放寬任何判斷 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 執行 | 通過 |
| §4 | Java 和 Rust 對等性 | 僅核心功能的 Java 3.17/3.18 fixtures 及 Java 3.20 舊版對等端移植；Rust 3.17 使用 Discover 選擇 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 和 Cargo 測試套件 | 通過 |
| §4 | 託管服務注意事項 | Foundry 頁面說明，託管端點的修訂版本未經認證 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 無 (正文) | 完成 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 已淘汰舊導覽標籤，但保留 URL；已重寫生命週期相關句子 | 課程 README | 無 (正文) | 完成 |
| §5 | 即時功能和 sidecar | 「稍後再問」、「有變更時通知我」、「告訴我目前進度」並列，每項各有一段失敗追蹤 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 通過 |
| §6.4 | URL 模式同意 | 表單模式與 URL 模式、確切目的地、同意、不預先擷取，以及結果重試 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 通過 |
| §6.6 | Discover 不等於信任 | Registry、Server Cards、 `server/discover` 及 `tools/list` 作比較；本機 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 通過 |
| §6.8 | 企業選修內容 | 使用者委派、M2M、EMA ID-JAG、三種對象、後備方案 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 通過 |
| §6.9 | 兩個複本 | 獨立程序、共用儲存區、重新使用的複本、延遲及追蹤 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 通過；ACA 未驗證 |
| §3 | 工具設計 | 結構化結果及結構描述安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 通過 |
| §3 | Beta 擴充功能 | 按階段標示的比較及一項 Events 選修內容 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 通過 |
| §3, §7 | 一致性閘門 | 固定版本的用戶端及伺服器測試套件；負面控制；串流/身分/canonical server 中的來源修正 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 個用戶端情境、37 個 fixture-server 情境、兩項負面控制及 gateway 回歸測試 | Fixture 順利通過；課程範例保留 29 項明確界定範圍的基線檢查 |
| §7 後續 | 具日期的遠端觀察 | 記錄了一次於 7 月被拒絕的 discovery 探測，以及一次獨立選擇的舊版連線；該連線協商使用 2025-06-18；沒有憑證或工具呼叫 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 五項 `RemoteObservationTests` 位於 25 項遷移測試套件中；僅使用本機對等端及保留的訊框 | 通過；不宣稱遠端支援 7 月版本 |
| §8 | 覆蓋範圍 | 已對應每一項檢查清單項目 | 參閱 [覆蓋範圍](#coverage-of-the-normative-checklist) | 如所列 | 完成 |
| §0.7 | 貢獻者指南 | 00–12 範圍、具日期的 SDK 表格、取代規則 | [AGENTS.md](../AGENTS.md), [變更記錄](../changelog.md) | 無 (正文) | 完成 |
| §10 | 套件集合修正 | 未限定的 `pytest` 在 module 05 中只會執行該模組的測試套件 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 項通過 | 通過 |

## 路線圖的完成定義

| 階段 | 完成定義 | 狀態 |
| --- | --- | --- |
| 目前 | 學習者路徑中沒有通用握手或首次呼叫的宣稱 | 符合：已重寫 Inspector 和用戶端課程；共用 transcript 會傳送 `tools/list` 第一個 |
| 目前 | 若快取鍵跨越不同主體，測試便會失敗 | 符合： `test_caching.py` 分區及呼叫者切換測試 |
| 目前 | CI 會列明確切的上游版本、修訂版本及情境；負面 fixture 會令工作失敗 | 符合： `conformance.yml` 固定版本、修訂版本及需求集； `broken_server.py` 失敗 `sep-2575`. [GitHub Actions 證據](#observed-github-actions) 於所述修訂版本 |
| 現時 | .NET 修補程式已評估 | 已完成：已審視 2.4.1 並更新固定版本 |
| 下一步 | 已記錄兩個獨立流程 | 已完成：3.19 線路記錄器 |
| 下一步 | 用戶端重新啟動後，工作仍會保留；未啟用選項時不會使用 Tasks | 已完成： `test_tasks.py` |
| 下一步 | 標頭/本文一致性及身分識別已驗證 | 已完成：閘道測試 |
| 下一步 | 沒有測試需要正式環境憑證 | 僅使用本機簽發者、迴圈連線對等端及凍結資料 |
| 稍後 | 能力矩陣中的每個儲存格均附有證據或 UNVERIFIED 原因 | 已完成： [能力矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 稍後 | 有日期的遠端觀察結果 | 對公開 Learn 端點而言已完成： [附有 UTC 日期的畫面及重現方法](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 將預期不支援的 7 月探測與 2025-06-18 目錄分開。Foundry 及互動式主機仍標記為 UNVERIFIED |
| 稍後 | 發布後重新檢查 Beta 擴充功能及 2027 年 3 月目標 | 按簡介要求，延後至有已標記的穩定版本為止 |

### 已核對的實作驗收

現階段的伺服器冒煙測試關卡並非 §3 建議的全部。其
後續工作提供了能識別情境的 SDK 用戶端、全部 32 個必要用戶端
情境、獨立的用戶端 CI 工作，以及保留的結果。至於
[一致性限制](../.github/conformance/README.md#read-the-results-with-care)
仍將完整測試裝置覆蓋範圍與標準 basket 伺服器分開，並將
不支援的資訊性情境與必要失敗情況分開。

先前未處理的實作項目，已根據其提交記錄及執行證據重新核對
按用戶要求，不包括翻譯追蹤，
因為翻譯會自動生成。

## 尚待決定的事項及預設值

維護者應確認這些預設值。

1. **必要的互通性關卡:** Python 和 TypeScript。標準的
   一致性目標是第 3.17 課的 Python 伺服器。
2. **保證支援的擴充功能:** Apps (穩定版) 及 Tasks (Beta 版)。其餘一切均屬於
   選修項目。
3. **付費雲端部署:** 屬可選修項目，並非評核成果。
4. **不承諾支援每個儲存格:** Java 的擴充功能限制、兩項託管環境
   注意事項及缺少的 Go 模組，均已在能力矩陣中列明。
5. **一致性固定版本:** 簡介指定 v0.1.16，該版本早於 7 月的
   要求集。關卡固定使用 `0.2.0-alpha.12` 至 `c37eec8` 並採用
   `--requirements 2026-07-28`。請以首個
   包含 7 月要求集的穩定版本取代它。

### 維護者備註

- TypeScript、C# 及 Rust `Auto` 會退回使用 `initialize` （stdio）之後
  `-32010`。實驗課程會防止這種降級；這項防護是實務做法，而非
  規格規則。目前尚未向上游提交問題。
- 內部 npm 代理伺服器出現在部分鎖定檔的 `resolved` 網址中。
- Aspire 及 Foundry 範例仍會以傳遞方式載入較舊的 MCP 套件。
- `openai==3.61.0` (上游 Dependabot 固定版本) 不在建置機器的
  鏡像中；模組 05 的 CI 安裝無法在本機重現。
- markdownlint (預設規則) 與基準提交相比，沒有出現新的規則命中
  ，但行長問題 (MD013（既有基準問題）) 及一個位於
  `08-BestPractices/tool-design/README.md`。刻意保留該純文字電郵地址：
  `test_lesson_readme_lists_every_fixture_request` 用來檢查 README
  是否逐字包含每項測試裝置要求。

## UNVERIFIED 項目

| 項目 | 原因 |
| --- | --- |
| 在本機以 Python 3.13.17 執行 Windows 測試 | 本機只有 3.13.14 可用；觀察到的 Linux 工作流程設定為使用 3.13.17 |
| 從公開 npm 及 PyPI 還原套件 | 套件還原使用了內部鏡像 |
| 用戶端關卡中的資訊性情境 | 七個尚未實作的擴充功能/發布後的情況會保留為不支援，不納入 7 月評分。必要情境則會進行測試 |
| Inspector 2.17.0 | 需要互動式瀏覽器工作階段 |
| APIM 原則 | 未有套用；需要付費閘道 |
| ACA 雙複本部署 | 可選的付費選修項目 |
| 真實 Entra 或 Okta、SAML、PKCE 瀏覽器流程 | 按設計僅使用本機簽發者 |
| 需要 C 編譯器的本機 Windows Rust 範例 | 本機電腦沒有編譯器；其範例 CI 工作已在所述版本的 Linux 上通過 |
| 模組 10 AI Toolkit 主機整合 | 其離線範例 CI 工作已通過；但這並未測試真正的 AI Toolkit 主機 |
| Foundry 託管版本及與互動式主機的互通性 | 有日期的遠端觀察結果只涵蓋公開 Learn 端點及 Python SDK 用戶端；未使用租戶端點、真實憑證、Inspector 或 VS Code |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 來自真實對等端 | 測試套件直接使用 SDK；沒有凍結的對等端會傳送這些錯誤，因此以虛設傳輸層涵蓋相關情況 |
| Tasks 規格超出 `ext-tasks@cc9aaac` | Beta 擴充功能可能會變更 |
| TypeScript 或 Rust Tasks；Rust 3.18；非 Python 訂閱 | 不屬於簡介要求的語言範圍 |

## 翻譯後續工作

按用戶要求排除：翻譯會自動生成。
沒有修改已翻譯檔案或翻譯設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->