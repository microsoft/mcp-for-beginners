# 正式環境落差簡報：實作報告

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**報告日期:** 2026-12-05.
**簡報:** 「MCP 入門：目前課程在哪些方面尚未達到正式環境標準」，
已依據 `063e064` 穩定修訂版 2026-07-28 進行稽核。
**分支基底:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**範圍:** 模組 00–12、根目錄文件與 CI 中的英文來源。未編輯
`translations/` 或 `translated_images/` 底下的任何檔案。

> [!NOTE]
> 本報告取代
> [2026-07-28 遷移盤點](mcp-2026-07-28-migration.md) 中兩者
> 不一致之處所記載的未解決落差。該盤點維持原樣，作為有日期的稽核歷史。

## 如何解讀結果

**缺少的用戶端/伺服器關卡現已實作.** 計畫核對
於 12 月 5 日發現，原本的關卡只測試伺服器。後續工作
新增全部 32 個必要的上游用戶端情境與一個負向用戶端，並保留
測試證據。36 個矩陣列依照下列教學/測試夾具
標準均為 OK，這並不代表已取得正式環境就緒認證。修復了五項典型
伺服器失敗； **另有 29 項明確列為
不在課程範圍內實作**.

- <strong>已測試</strong> 表示已簽入測試來驗證該行為，且在下列環境中通過。
  環境。
- <strong>已教學</strong> 表示課程說明了此規則，但課程範例中沒有可執行的
  實作介面。此處列出原因。
- <strong>未驗證</strong> 表示未執行檢查，並列出原因。
- 落差矩陣中的 OK 狀態，表示已執行簡報建議的行動，且其測試夾具或測試
  已通過。這不代表課程中的每一種
  實作都已獲得認證。

## 環境

| 工具 | 使用的版本 | 儲存庫目標版本 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (建置電腦上無法使用；未驗證是否符合確切修補版本) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上游一致性測試 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 版本 `c37eec8` | 請參閱 [一致性測試鎖定版本](#open-decisions-and-defaults) |

所有本機執行都在 Windows 11 上進行。套件還原使用內部鏡像，因此
是否能從公開的 npm 或 PyPI 還原尚未驗證。

上述本機環境與
[觀察到的 GitHub Actions 執行結果](#observed-github-actions)不同。
[有日期的遠端觀察結果](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
使用相同的 Python 用戶端，且未使用認證資訊或呼叫工具。

## 第 10 節重現測試

| 命令 | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 項測試 OK，包括 localhost/127.0.0.1 Origin 接受測試，以及拒絕外部 Origin 的測試 |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 項測試 OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 項通過 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 項通過 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 項通過 |

五個命令都在 12 月 5 日遠端觀察變更後重新執行。
迴路來源 Origin 變更後，重新執行了 3.17 通訊協定測試與兩項上游
伺服器執行：課程伺服器有 29 項已知、0 項非預期及 0 項過期的
基準檢查；參考測試夾具則在沒有基準的情況下通過全部 37 個必要情境。延伸遷移測試套件另外通過了
25 項測試， **21 項子測試；
其五項觀察測試僅使用迴路來源或凍結影格。**; 3.18 HTTP 就緒探測在首次冷啟動時不再逾時。修正內容位於

中，
沒有放寬任何判斷條件。 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
範例 CI 與語言測試套件

### 範例執行器由

驅動， [`samples_ci.py`](../../../.github/scripts/samples_ci.py)並透過
執行。其單元測試通過 [`samples.json`](../../../.github/samples.json)55 項 OK， (包括在遠端擷取結果變更時選取離線遷移測試套件
這些是各測試套件的結果，不是整門課的通過率。).
生態系

| 結果 | 未執行及原因 | npm |
| --- | --- | --- |
| TypeScript (通過) | 無 | pip |
| Python (通過) | 未驗證 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 需要 AI Toolkit 主機 (。模組 05 的測試套件命令通過)33 項通過， (但其 CI 安裝尚未驗證，因為鏡像版本落後)，未包含上游 Dependabot 鎖定版本 `openai==3.61.0`NuGet |
| .NET (通過) | 無 | Maven |
| Java (通過) | 無 | Cargo |
| Rust (通過) | 且 | `03-llm-client` HTTP 伺服器需要 C 編譯器才能建置 `06-http-streaming` ；此電腦上未驗證 `ring`/`aws-lc-sys`上游一致性測試 |
| 後續本機執行：32 個必要的用戶端情境通過 | 402 項檢查 (；37 個必要的測試夾具伺服器情境通過；兩項負向控制均如預期失敗；典型伺服器有 29 項已知、0 項非預期、0 項過期的失敗)較早的 GitHub Actions 執行於 | 僅涵蓋伺服器與 34 項典型失敗；無法證明後續工作的情況 `def2bac38` 單獨執行 |

中的 `pytest` 原本會遞迴收集實驗室資料夾 `05-AdvancedTopics` ，當中
與 `client.py` 名稱重複。 `server.py` 現在已將其限制
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 在模組測試套件範圍內，與 CI 命令一致。各實驗室仍保留自己的
命令。
`unittest` 觀察到的 GitHub Actions 執行結果

### 該

一致性測試執行 [已於](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
2026-12-05 01:58:02 UTC **順利完成，** 結果如下
`def2bac38bfe60a1c4e59e6d28f708eaef134846`。其記錄顯示：

- 典型伺服器：34 項基準已知失敗、0 項非預期失敗、0 項過期失敗。
- 測試夾具伺服器：必要檢查皆未失敗。
- 負向測試夾具：僅在三項預期的版本檢查上以 exit 1 結束。

同一修訂版本的 [範例 CI 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
於 **2026-12-05 02:08:12 UTC**:
所有 **58 個工作** 皆成功 (其中包含選取的工作與 57 個範例工作)。這包括
TypeScript 驗證測試、線路驅動程式、Python/.NET 合約與 Java/Rust 測試套件。
工作流程在 `ubuntu-24.04`上執行；五個課程 3.20 語言工作（包括
新的離線遠端觀察測試）均已通過。這些是工作流程工作
的結果，不是整門課的測試案例通過率。

這些執行結果取代了先前位於 `da9ffd081`的證據，包括報告中
先前關於 Linux 驗證待完成的但書。它們僅能證明所述修訂版本；
排入佇列的工作或較早修訂版本的通過結果，都不能證明較新的提交也通過。

### 一致性測試後續工作，12 月 5 日

新增的 [用戶端關卡](../.github/conformance/README.md#sdk-client-and-negative-client)
沒有失敗基準。全部 32 個必要情境均通過，包括
簽發者負向案例、scope 升級、metadata、標頭鏡像與 MRTR。
另外七個資訊性情境明確標示為此
驅動程式不支援，並將其上游失敗另行保留。

缺少 metadata 的用戶端僅在
`request-metadata:sep-2575-client-populates-meta`時失敗。七項執行器測試涵蓋
缺少結果、非預期通過與錯誤失敗。兩項真實閘道測試
涵蓋已修復的訂閱串流與身分 metadata。所有五個 §10
命令在變更後仍保有其記錄的通過數量。

修復緩衝的 listen
回應、加入副本版本 metadata，並允許 3.17 HTTP 語言連接埠使用僅限迴路來源的 Origin 後，典型基準從 34 項縮減為 29 項。
每個剩餘項目都標示為
； `not implemented in lesson scope`雙工具籃範例並未提供這些上游測試夾具功能。
另外，完整的參考測試夾具在沒有基準的情況下通過全部 37 個必要伺服器情境。
該測試夾具結果不代表課程範例已獲認證。
鎖定版本的

用戶端模擬需要明確 `json-schema-ref-no-deref` 選取較舊的生命週期。其通過結果證明了安全
處理能力，而非支援 7 月的線路 `$ref` 協定。驅動程式會將此例外與其他線路證據一併記錄。
已更新的落差矩陣

## 每列沿用簡報中對該領域的措辭。簡報中的行號指的是

受稽核的提交。
規格領域

| 先前 | 目前 | 證據 | 剩餘問題或阻礙 | 現代請求封套與版本錯誤 |
| --- | --- | --- | --- | --- |
| OK | OK | 中的註解封套 | 第一個伺服器 [檢查](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 顯示 `-32022` 無 `supported`/`requested` | 用戶端是否必須先探索？ |
| 錯誤 | OK | Inspector | [現在指出「此用戶端會先探索」，並展示兩個有效的首個請求；](../03-GettingStarted/13-mcp-inspector/README.md) 在五種語言中將 [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 作為第一個現代請求傳送 `tools/list` 無 | 身分欄位與驗證 |
| 不一致 | OK | Security | [與](../02-Security/README.md) Core Concepts [一致：身分是 SHOULD 規範，也是範例慣例。](../01-CoreConcepts/README.md) 無 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Stdio 相容性與備援機制 |
| 不足 | OK | 課程 3.20 中的凍結對等端 | 25 項測試，包括遠端觀察防護 [以及 TypeScript、C](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (、Rust 與 Java 連接埠。權限錯誤與備援機制分開處理) 遠端觀察無法證明託管環境支援 7 月版本#沒有工作階段；由伺服器發出的控制代碼 | OK |
| OK | 「認領票證」措辭位於 | ；呼叫端 A 的控制代碼被拒於呼叫端 B | 無 [3.17](../03-GettingStarted/17-stateless-core/README.md)必要的 HTTP 標頭與過時的 GET [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | OK |
| OK | 重複使用於 | 中的負向標頭案例，包括 | 無 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)自訂參數鏡像與閘道政策 `test_tools_list_without_mcp_name_passes` | 不足 |
| OK | 閘道實驗室 | ：已註記的非機密 | [、有效的](../05-AdvancedTopics/mcp-gateway-policy/README.md)無效註記、本文不符；Python `region`44 項測試/與 (TypeScript) 選用的 APIM 政策未套用至即時閘道 [未驗證；沒有付費資源](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | SSE 回應遭丟棄、重試 (不足) |
| OK | 閘道丟棄回應測試 | 新請求 ID 不會重複執行寫入 | 即時追蹤 (即時追蹤使用記憶體內傳輸); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [訂閱與請求通知](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 不足 |
| OK | 課程 3.19 | ：確認回覆、篩選、訂閱 ID、取消訂閱並重新訂閱， | [線路記錄器](../03-GettingStarted/19-subscriptions/README.md)僅限 Python `test_graceful_close_then_relisten_and_refetch`; [快取欄位與穩定的工具順序](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | OK |
| OK | 3.17 檢查； | 無 | 私有快取、分頁、提示快取效益 [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 不足 |
| OK | 快取實驗室 | 13：冷 | [暖](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (過期計數、不同游標、呼叫端切換、一項/失效；MRTR 絕不快取，提示前綴穩定性另行測量/TypeScript 連接埠 `listChanged` 提示前綴穩定性以位元組衡量，而非以提供者快取命中衡量); [範例 CI 與語言測試套件](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 提示前綴穩定性以位元組衡量，而非以提供者快取命中衡量 |
| 資源與保留錯誤 | 符合 | 符合 | 錯誤快速參考收錄於 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) 涵蓋 `-32021`、舊版伺服器 `-32002` 及保留範圍 | 無 |
| 已移除的方法與已棄用的 Logging | 符合 | 符合 | 參考卡上的記錄層級說明； `ping` 以及 `logging/setLevel` 回傳 `404` 使用 `-32601` 於 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| MCP 跳接上的追蹤傳遞 | 涵蓋不足 | 符合 | W3C `traceparent`/`tracestate`/`baggage` 閘道測試中的斷言；兩個程序間的關聯追蹤位於 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 未執行任何匯出器後端 |
| MRTR 與 `resultType` | 符合 | 符合 | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 拒絕未知值，並將「缺少表示完整」限定為適用於較早的對等端 | 無 |
| URL 模式的引導 | 涵蓋不足 | 符合 | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：目的地完全相同、取得同意、不預先擷取、框架中不含祕密、針對結果重試、不 `elicitation/complete`；Java 對等實作 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 未啟動瀏覽器；目的地是迴環測試裝置 |
| Roots/Sampling 作為相容性概念 | 符合 | 符合 | [3.14](../03-GettingStarted/14-sampling/README.md) 保留其 URL 和重新導向； [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 優先使用明確引數； [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 是「直接呼叫模型」 | 無 |
| 通用擴充功能協商 | 涵蓋不足 | 符合 | 相同請求在有無擴充功能時，皆於 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 及 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)；EMA 不支援時的備援方案 | 無 |
| 擴充功能發布政策 | 已過時 | 符合 | Experimental、Beta 和 Stable，以及套件、線路與主機支援的區別，見 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 |
| Async Tasks | 涵蓋不足 | 符合 | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md)：選擇加入、立即執行或以工作執行、重新啟動、帶有抖動的輪詢、 `tasks/update`、終端結果、取消意圖、呼叫者錯誤；Python (21 項測試) 以及 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks 規格固定於 `ext-tasks@cc9aaac`；沒有 TypeScript 或 Rust Tasks 實驗室 |
| MCP Apps | 符合 | 符合 | 不含 UI 的主機比較位於 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 無 |
| 企業受管理驗證與 M2M 擴充功能 | 缺漏 | 符合 | [企業選修項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：七份 HTTP 逐字稿、Python (33 項測試) 以及 TypeScript (13)；三種不同的受眾、拒絕錯誤受眾，以及不支援時的備援方案 | 僅限本機簽發者：實際的 Entra 和 Okta、SAML 述詞，以及測試裝置的 `server/discover` 均未驗證 |
| Skills、Server Cards、Events | 缺漏 | 符合 | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 含階段與日期；一項範圍明確的選修項目位於 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 項測試)；卡片與技能檢查位於 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 僅在主機端測試 Skills |
| OAuth、資源中繼資料、CIMD/DCR | 符合 | 符合 | Registration 順序載於 [Security](../02-Security/README.md)；保留 DCR 備援測試 | 無 |
| RFC 9207 混淆攻擊檢查 | 符合 | 符合 | 課程連結至 `flow.test.ts` 案例，並列出三個簽發者 | 無 |
| 範圍與逐步提升權限 | 涵蓋不足 | 符合 | 範圍聯集、有限次數的重試、拒絕時保留現有存取權：閘道逐步提升權限測試 | 沒有 PKCE 瀏覽器流程 (未驗證) |
| 重新整理權杖與依路徑探索簽發者 | 涵蓋不足 | 符合 | 企業測試中的含路徑簽發者探索順序與遭拒的重新整理權杖；兩者都不會擴大存取權 | 無 |
| 權杖直通、代理人、SSRF、控制代碼竊取 | 符合 | 符合 | 現代端點中的「狀態控制代碼劫持」位於 [Security](../02-Security/README.md) | 無 |
| 工具投毒、注入的工具輸出、供應鏈 | 涵蓋不足 | 符合 | 離線閘門位於 [探索與信任](../06-CommunityContributions/discover-vs-trust/README.md)：描述變更後須重新取得核准，輸出維持為資料；工具設計檢查 | 無 |
| 登錄/探索/發布 | 涵蓋不足 | 符合 | 本機 `server.json` 依固定版本的結構描述驗證；套件身分與命名空間相互核對；沒有公開提交 | 無 |
| Inspector、合約與回歸測試 | 涵蓋不足 | 符合 | [`conformance.yml`](../../../.github/workflows/conformance.yml) 現已納入 32 個必要的 SDK 用戶端情境和 37 個必要的測試裝置伺服器情境、保留的線路紀錄，以及針對兩種角色的精確失敗負向控制； [後續結果](#conformance-follow-up-december-5) | 正規伺服器保留 29 項標示為 `not implemented in lesson scope`的檢查；測試裝置通過不代表該伺服器已獲認證。明確標示一個上游用戶端模擬為舊版；此驅動程式不支援七個資訊性情境。Inspector 2.17.0 仍未驗證 |
| 擴展規模、無伺服器架構與成本/延遲 | 涵蓋不足 | 符合 | [雙複本實驗](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：分離的程序、共用儲存區、替換的複本、延遲與關聯追蹤 (7 項測試) | ACA 部署是選修項目，未執行 (未驗證；需付費) |
| 工具設計與結構化結果 | 涵蓋不足 | 符合 | [工具設計](../08-BestPractices/tool-design/README.md) (37 項測試)：陣列與純量輸出、結構描述失敗、有限組合、僅限本機 `$ref` | 模型工具選擇使用確定性替身，而非即時模型 |
| 空白分頁游標 | 符合 | 符合 | 分別測試空白游標與省略游標，見 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 無 |
| 跨語言遷移 | 不一致 | 符合 | 一份 [共用線路逐字稿](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [卡片](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 每種語言各一份； [功能矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 搭配 [附日期的 Learn 擷取內容](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 以及預期不支援的現代探測 | Go 和 Ruby 僅供參考；Foundry 代管修訂版本仍未驗證 |
| 貢獻者指南與證據時效 | 已過時 | 符合 | [AGENTS.md](../AGENTS.md) 使用 00–12、C# 2.4.1 列，以及明確的取代規則 | 無 |

## 規範檢查清單涵蓋情況

| 檢查清單項目 | 課程 | 測試 | 結果 |
| --- | --- | --- | --- |
| M1 沒有工作階段；控制代碼不是授權憑證 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (拒絕呼叫者 B 使用呼叫者 A 的控制代碼); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| M2 不呼叫 initialize；每個請求皆由 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [第一個伺服器處理](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 已測試 |
| M3 `server/discover`；stdio 探測規則 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 與連接埠 | 已測試 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 (Python) |
| M5 沒有 `ping`/`logging/setLevel`；每個請求皆由 `logLevel` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試 |
| M6 Tasks 須選擇加入；取得/更新/取消 | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 已測試 |
| M7 MRTR `input_required`、全新 ID、不透明的綁定狀態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 已測試 |
| M8 `resultType`；拒絕未知值；僅對較早的對等端使用缺省值 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 已測試 |
| M9 不支援 SSE 恢復；使用新 ID；應用程式層級的重播安全性 | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 |
| m1 擴充功能協商 | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 選修項目](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 已測試 |
| m2 W3C 追蹤金鑰位於 `_meta` | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md), [兩個複本](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已測試 |
| m3 確定性 `tools/list` 順序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`；不是憑證 | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 已測試 |
| m5 `ttlMs`/`cacheScope`；私有快取；TTL 不代表輪詢 | [快取實驗室](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 已測試 |
| m6 缺少資源 `-32602`；接受舊版 `-32002` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 已測試；接受 `-32002` 有教學說明 (沒有舊版資源伺服器測試裝置) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`；企業測試 | 已測試 |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [企業逐字稿 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 測試； [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 |
| m9 憑證以簽發者為鍵 | [Security](../02-Security/README.md) | `flow.test.ts`；企業 Python 與 TypeScript 測試 | 已測試 |
| m10 JSON Schema 2020-12；任何 JSON 值；不連網 `$ref`；有界組合 | [工具設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20 輸出結構描述測試 | 已測試 |
| m11 否 `elicitation/complete`；敏感輸入使用 URL 模式 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 已測試 |
| m12 錯誤分配 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 閘道， `-32021` Tasks， `-32022` 3.17 | 已測試；教導「絕不輸出 `-32002` 或 `-32042`」 |
| D1 Roots、Sampling、通訊協定記錄 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 已測試替代方案：在 `test_advanced.py`中明確拒絕 handle `logLevel` 每個請求 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試替代方案；教導 2027-07-28 的資格日期，但不承諾移除 |
| D2 舊版 HTTP+SSE | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 舊式裸值 `404` 中 `05-AdvancedTopics/tests/conftest.py` | 已測試 |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 無 | 教導內容：目前沒有範例會傳送 Sampling |
| D4 僅供相容性的 DCR | [安全性](../02-Security/README.md) | 保留 DCR 備援測試 | 已測試 |
| PR 2710 數值界限 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 教導內容：結構描述產生器修正，不涉及執行階段 |
| SEP-2596 生命週期、SEP-1850 程序 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 作為程序教導，而非 RPC |
| SEP-2207 重新整理權杖 | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 未採用重新整理權杖測試 | 已測試 |
| SEP-2350 範圍累積 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 升級驗證測試 | 已測試 |
| SEP-2351 AS 中繼資料順序 | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 含路徑的簽發者測試 | 已測試 |
| PR 2463 清單 = 已授權集合，可以為空 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md), [快取實驗](../04-PracticalImplementation/caching/README.md) | 呼叫端切換 `test_caching.py` | 已教導；會測試各呼叫端清單，但不會測試空的已授權清單 |
| 分頁：空游標、單一範圍、抖動/退避 | [分頁](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 已測試 |
| 取消與 HTTP 框定 | [通訊協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | 已測試 |
| SSE 保持連線訊息、 `X-Accel-Buffering: no` | [通訊協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 已測試 |
| stdio 生命週期、關閉、請求 ID 唯一性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [即時](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 關閉測試；請求 ID 測試位於 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 已測試 |
| 表單中不含密鑰；Roots 不會強制執行；completions 上限為 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 影格中含密鑰的測試位於 `test_url_mode.py` | 已測試表單；教導 100 的上限 (沒有課程範例實作 completion) |
| SEP-2484 是 SEP 閘門 | [Conformance README](../.github/conformance/README.md) | 無 | 已教導 |
| 擴充功能：Apps (穩定) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 現有的 Apps 主機專案 | 透過與無 UI 主機的比較進行教學 |
| 擴充功能：EMA、用戶端憑證 (穩定) | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 (本機簽發者) |
| 擴充功能：Tasks (Beta) | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 是工作 ID；取消不代表完成 | 已測試 |
| 擴充功能：Skills、Server Cards、Events (Beta) | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 已測試 (選修) |
| 擴充功能：實驗性 | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 無 | 教導內容：固定修訂版本，僅供選修 |

## 變更摘要

| 簡要章節 | 項目 | 變更內容 | 檔案 | 測試 | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 缺口 1：私人快取 | 雙主體快取用戶端；一項 `listChanged` 失效處理；不會快取 MRTR | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 通過 |
| §1, §6.2 | 缺口 2：監聽與復原 | 第 3.19 課，包含兩條已擷取的串流、重新監聽及作業金鑰 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 通過 |
| §1, §6.3 | 缺口 3：持久化 Tasks | Python 和 C 的 Tasks 實驗# (2.4.1 Tasks 套件) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 通過 |
| §1, §6.5 | 缺口 4：閘道 | `x-mcp-header` 鏡像、已驗證的原則、升級驗證與 W3C 追蹤 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 通過 |
| §1, §6.7 | 缺口 5：遷移閘門 | 第 3.20 課，包含五種語言中凍結的對等端 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 通過 |
| §2 | SDK 遷移卡 | TypeScript、Python、C#、Rust 和 Java 卡；Go/Ruby 參考說明；層級與工具說明 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 第 3.20 課測試套件 | 通過 |
| §2, §4 | C# 2.4.1 | 回歸測試後，固定版本從 2.4.0 更新；新增 Tasks 套件 | `.csproj` 模組 03–05 中的檔案 | NuGet 測試套件 | 通過 |
| §3 | 缺口矩陣列 | 全部 36 列現已標示為 OK，並附有待處理事項 | 請參閱 [缺口矩陣](#updated-gap-matrix) | 如列出 | 通過 |
| §4 | 3.18 就緒探測 | 探測會等待實際回應；未放寬任何斷言 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 執行 | 通過 |
| §4 | Java 與 Rust 同等性 | 僅含核心功能的 Java 3.17/3.18 測試資料與 Java 3.20 舊版對等端移植；Rust 3.17 搭配 Discover 選項 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 與 Cargo 測試套件 | 通過 |
| §4 | 代管服務注意事項 | Foundry 頁面說明，代管端點的修訂版本未經證明 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 無 (文字) | 完成 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 已淘汰舊導覽標籤，保留 URL；重寫生命週期相關句子 | 課程 README | 無 (文字) | 完成 |
| §5 | 即時功能與側邊服務 | 「稍後再問」、「有變更時通知我」、「告訴我進度」並列，各附一條失敗追蹤 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 通過 |
| §6.4 | URL 模式同意 | 表單與 URL 模式、確切目的地、同意、不預先擷取、結果重試 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 通過 |
| §6.6 | Discover 不等於信任 | Registry、Server Cards、 `server/discover` 與 `tools/list` 進行比較；本機 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 通過 |
| §6.8 | 企業選修 | 使用者委派、M2M、EMA ID-JAG、三種受眾、備援 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 通過 |
| §6.9 | 兩個複本 | 獨立程序、共用儲存區、重新使用的複本、延遲與追蹤 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 通過；ACA 未驗證 |
| §3 | 工具設計 | 結構化結果與結構描述安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 通過 |
| §3 | Beta 擴充功能 | 標示階段的比較與一項 Events 選修內容 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 通過 |
| §3, §7 | 一致性閘門 | 固定版本的用戶端與伺服器測試套件；負向控制；串流/身分/在標準伺服器中修復來源 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [閘道](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 個用戶端情境、37 個測試伺服器情境、兩項負向控制及閘道回歸測試 | 測試伺服器順利通過；課程範例保留 29 項明確界定範圍的基準檢查 |
| §7 後續 | 有日期的遠端觀察 | 記錄了一次在 7 月遭拒的探索探測，以及一次獨立選擇的舊版連線，該連線協商使用 2025-06-18；不含憑證或工具呼叫 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 五項 `RemoteObservationTests` 在遷移測試套件的 25 項測試中；僅使用本機對等端與保留的影格 | 通過；未宣稱遠端支援 7 月版本 |
| §8 | 涵蓋範圍 | 每個檢查清單項目皆有對應項目 | 請參閱 [涵蓋範圍](#coverage-of-the-normative-checklist) | 如列出 | 完成 |
| §0.7 | 貢獻者指南 | 00–12 範圍、有日期的 SDK 表格、取代規則 | [AGENTS.md](../AGENTS.md), [變更記錄](../changelog.md) | 無 (文字) | 完成 |
| §10 | 集合修正 | 裸值 `pytest` 在模組 05 中只會執行模組測試套件 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 項通過 | 通過 |

## 路線圖完成定義

| 階段 | 完成定義 | 狀態 |
| --- | --- | --- |
| 目前 | 學習者的操作路徑中沒有通用交握或首次呼叫的宣稱 | 已達成：已重寫 Inspector 與用戶端課程；共用逐字稿會傳送 `tools/list` 第一個 |
| 目前 | 若快取金鑰跨主體共用，快取測試就會失敗 | 已達成： `test_caching.py` 分區與呼叫端切換測試 |
| 目前 | CI 會列出確切的上游版本、修訂版本與情境；負向測試資料會使工作失敗 | 已達成： `conformance.yml` 固定版本、修訂版本與需求集合； `broken_server.py` 失敗 `sep-2575`. [GitHub Actions 證據](#observed-github-actions) 位於所述修訂版本 |
| 目前 | .NET 修補程式已評估 | 符合：已審查 2.4.1 並更新固定版本 |
| 接下來 | 已擷取兩個獨立串流 | 符合：3.19 線路記錄器 |
| 接下來 | 工作可在用戶端重新啟動後繼續；未選擇加入時不使用 Tasks | 符合： `test_tasks.py` |
| 接下來 | 標頭/本文一致性與身分已驗證 | 符合：閘道測試 |
| 接下來 | 沒有測試需要正式環境憑證 | 符合：僅使用本機簽發者、迴路對接端與凍結資料 |
| 稍後 | 能力矩陣中每個儲存格均附有證據或 UNVERIFIED 原因 | 符合： [能力矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 稍後 | 有日期的遠端觀察 | 公開 Learn 端點符合要求： [附有 UTC 日期的影格與重現方式](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 將預期不支援的 7 月探測與 2025-06-18 的目錄區分開來。Foundry 與互動式主機仍為 UNVERIFIED |
| 稍後 | 發布後重新檢查 Beta 擴充功能與 2027 年 3 月目標 | 依簡要說明要求，延後至存在已標記的穩定版本 |

### 已核對的實作驗收

Now 階段的伺服器 smoke gate 並非 §3 建議的全部內容。後續
補上具情境感知能力的 SDK 用戶端、全部 32 個必要用戶端
情境、獨立的用戶端 CI 工作，以及留存的結果。
[一致性限制](../.github/conformance/README.md#read-the-results-with-care)
仍將完整測試固定資料集的涵蓋範圍與標準測試組伺服器分開，並將
不支援的資訊性情境與必要失敗情境分開。

先前尚未解決的實作項目，已依其提交與執行證據完成核對。
依使用者要求，不納入翻譯追蹤，
因為翻譯會自動產生。

## 待決事項與預設值

維護者應確認這些預設值。

1. **必要的互通性閘道:** Python 加上 TypeScript。標準
   一致性目標為 lesson 3.17 Python 伺服器。
2. **保證支援的擴充功能:** Apps (穩定版) 和 Tasks (Beta 版)。其他項目均為
   選修項目。
3. **付費雲端部署:** 屬於選修項目，不是評量成果。
4. **不保證每個儲存格:** Java 的擴充功能限制、兩項託管環境
   注意事項，以及缺少的 Go 模組，均已在能力矩陣中說明。
5. **一致性固定版本:** 簡要說明指定 v0.1.16，該版本早於 7 月的
   必要需求集。驗收閘道固定使用 `0.2.0-alpha.12` 於 `c37eec8` 並搭配
   `--requirements 2026-07-28`。請以第一個包含 7 月需求集的穩定版本取代。
   包含 7 月需求集。

### 維護者備註

- TypeScript、C# 與 Rust `Auto` 會退回使用 `initialize` 在 stdio
  `-32010`之後。實驗課程會防止這種降級；這項防護是練習內容，而非
  規格規則。目前尚未提交任何上游問題。
- 某些 lockfiles 的網址中會出現內部 npm 代理 `resolved` 網址。
- Aspire 和 Foundry 範例仍會以遞移方式引入較舊的 MCP 套件。
- `openai==3.61.0` (上游 Dependabot 固定版本) 不在建置機器的
  鏡像站上；無法在本機重現 module 05 的 CI 安裝。
- markdownlint (預設規則) 顯示相較於基礎
  提交內容，沒有新增規則命中，只有行長度 (MD013（既有基準）) 以及位於
  `08-BestPractices/tool-design/README.md`中的一項 MD034。刻意保留該裸露的電子郵件：
  `test_lesson_readme_lists_every_fixture_request` 檢查 README 是否
  逐字包含每個測試固定資料請求。

## 未驗證項目

| 項目 | 原因 |
| --- | --- |
| 在本機以 Python 3.13.17 執行的 Windows 測試 | 本機僅有 3.13.14；已觀察到的 Linux 工作流程設定為使用 3.13.17 |
| 從公開 npm 和 PyPI 還原套件 | 還原作業使用內部鏡像站 |
| 用戶端閘道的資訊性情境 | 七個尚未實作的擴充功能/發布後案例保留為不支援，不列入 7 月評分。必要情境則會進行測試 |
| Inspector 2.17.0 | 需要互動式瀏覽器工作階段 |
| APIM 原則 | 未套用；需要付費閘道 |
| ACA 雙複本部署 | 可選的付費選修項目 |
| 實際的 Entra 或 Okta、SAML、PKCE 瀏覽器流程 | 依設計僅使用本機簽發者 |
| 需要 C 編譯器的本機 Windows Rust 範例 | 本機電腦上沒有編譯器；其範例 CI 工作在指定修訂版的 Linux 上通過 |
| Module 10 AI Toolkit 主機整合 | 其離線範例 CI 工作已通過；但這並未測試實際的 AI Toolkit 主機 |
| Foundry 託管版本與互動式主機互通性 | 有日期的遠端觀察僅涵蓋公開 Learn 端點與 Python SDK 用戶端；未使用租用戶端點、實際憑證、Inspector 或 VS Code |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 來自實際對接端 | 測試套件直接使用 SDK；沒有凍結的對接端會傳送這些錯誤，因此以替身傳輸涵蓋這些情況 |
| Tasks 規格超出 `ext-tasks@cc9aaac` | Beta 擴充功能可能會變更 |
| TypeScript 或 Rust Tasks；Rust 3.18；非 Python 訂閱 | 超出簡要說明要求的語言範圍 |

## 翻譯後續處理

依使用者要求排除：翻譯會自動產生。
未變更任何已翻譯檔案或翻譯設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->