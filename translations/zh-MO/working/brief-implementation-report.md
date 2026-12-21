# 生產差距簡報：實作報告

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**報告日期:** 2026-12-05.
**簡報:** 「MCP 初學者：目前課程在生產環境方面的不足」，
已根據 `063e064` 穩定修訂版 2026-07-28 進行審核。
**分支基準:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**範圍:** 模組 00–12、根目錄文件及 CI 中的英文來源。沒有編輯
`translations/` 或 `translated_images/` 中的任何檔案。

> [!NOTE]
> 本報告取代
> [2026-07-28 遷移清單](mcp-2026-07-28-migration.md) 中兩者
> 有出入之處所載的未解決差距聲明。該清單維持不變，作為具日期的審核記錄。

## 如何閱讀結果

**缺少的用戶端/伺服器閘門現已實作.** 計劃核對
於 12 月 5 日發現，原有閘門只測試伺服器。後續工作
加入全部 32 個必要的上游用戶端情境及一個負面用戶端，並保留
相關證據。36 個矩陣項目均符合教學/固定測試
條件，並非生產就緒認證。五項標準
伺服器故障已修復； **另有 29 項明確列為
未在課程範圍內實作**.

- <strong>已測試</strong> 表示有已簽入的測試涵蓋該行為，並且已在以下
  環境中通過。
- <strong>已教授</strong> 表示課程解釋了該規則，但課程範例沒有可執行的
  介面。原因已列明。
- <strong>未驗證</strong> 表示未執行該項檢查，並列明原因。
- 差距矩陣中的 OK 狀態表示已執行簡報建議的行動，而且其固定測試或測試已通過。這並不認證
  課程中的每個實作。
  此簡報的每個實作。

## 環境

| 工具 | 使用的版本 | 儲存庫目標版本 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (建置機器上不可用；確切修補程式的狀態為未驗證) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上游一致性 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 版本 `c37eec8` | 請參閱 [一致性固定版本](#open-decisions-and-defaults) |

所有本機執行均在 Windows 11 上進行。套件還原使用內部鏡像，因此
公開 npm 或 PyPI 還原尚未驗證。

上述本機環境有別於
[已觀察到的 GitHub Actions 執行](#observed-github-actions)。
[具日期的遠端觀察結果](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
使用相同的 Python 用戶端，沒有認證資料或工具呼叫。

## 第 10 節重現測試

| 指令 | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 項測試通過，包括 localhost/127.0.0.1 Origin 接受及拒絕外部 Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 項測試通過 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 項通過 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 項通過 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 項通過 |

五條指令均於 12 月 5 日在遠端觀察變更後重新執行。
修改 loopback-Origin 後，3.17 協定測試及兩項上游
伺服器執行均已重新執行：課程伺服器有 29 項已知、0 項意外及 0 項過時
基準檢查，參考固定測試則在沒有基準的情況下通過全部 37 個必要情境。
擴展遷移套件另外通過了 **25 項測試、
21 個子測試**; 其五項觀察測試只使用 loopback 或凍結框架。

3.18 HTTP 就緒探測不再於首次冷啟動時逾時。修正已納入
中 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
沒有削弱任何斷言。

### 範例 CI 及各語言套件

範例執行器為 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)，由
驅動 [`samples.json`](../../../.github/samples.json)。其單元測試通過 (55 項 OK，
包括在遠端擷取變更時選取離線遷移套件).
以下是各套件的結果，並非整個課程的通過率。

| 生態系統 | 結果 | 未執行及原因 |
| --- | --- | --- |
| npm (TypeScript) | 通過 | 無 |
| pip (Python) | 通過 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 未驗證 (需要 AI Toolkit 主機)。模組 05 的套件指令通過 (33 項通過)，但其 CI 安裝尚未驗證，因為鏡像落後於 `openai==3.61.0`上游 Dependabot 固定版本 |
| NuGet (.NET) | 通過 | 無 |
| Maven (Java) | 通過 | 無 |
| Cargo (Rust) | 通過 | `03-llm-client` 而且 `06-http-streaming` HTTP 伺服器需要 C 編譯器才能使用 `ring`/`aws-lc-sys`；此機器上未驗證 |
| 上游一致性 | 後續本機執行：32 個必要的用戶端情境通過 (402 項檢查)；37 個必要的固定測試伺服器情境通過；兩項負面控制均如預期般失敗；標準伺服器有 29 項已知、0 項意外及 0 項過時失敗 | 較早的 GitHub Actions 執行於 `def2bac38` 只涵蓋伺服器及 34 項標準失敗；不能證明後續工作的情況 |

裸 `pytest` 在 `05-AdvancedTopics` 中曾用於收集實驗室資料夾
時會遞迴處理，導致 `client.py` 和 `server.py` 名稱互相衝突。
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 現已將範圍限制
至模組套件，與 CI 指令一致。實驗室仍保留各自的
`unittest` 指令。

### 已觀察到的 GitHub Actions

該次 [一致性執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
已於 **2026-12-05 01:58:02 UTC** 成功完成
`def2bac38bfe60a1c4e59e6d28f708eaef134846`。其日誌顯示：

- 標準伺服器：34 項已基準化的已知失敗、0 項意外、0 項過時。
- 固定測試伺服器：必要檢查全部通過。
- 負面固定測試：只在恰好三項預期版本檢查上以 exit 1 結束。

同一修訂版本的 [範例 CI 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
已於 **2026-12-05 02:08:12 UTC**:
成功完成，全部 **58 個工作** 均已成功 (（選取項目加上 57 個範例工作）)。當中包括
TypeScript 認證測試、wire 驅動程式、Python/.NET 合約及 Java/Rust 套件。
工作流程於 `ubuntu-24.04`執行；五個 lesson 3.20 語言工作均已通過，包括
新的離線遠端觀察測試。這些是工作流程工作
的結果，並非整個課程的測試個案通過率。

這些執行結果取代了先前位於 `da9ffd081`的證據，包括報告中
先前尚待 Linux 驗證的保留事項。它們只證明所述修訂版本；
排隊中的工作或較早修訂版本的通過結果，均不能證明較新的提交。

### 一致性後續工作，12 月 5 日

新增的 [用戶端閘門](../.github/conformance/README.md#sdk-client-and-negative-client)
沒有失敗基準。全部 32 個必要情境均通過，包括
issuer 負面案例、scope 升級、metadata、標頭鏡像及 MRTR。
另外七個資訊性情境明確標示為此驅動程式不支援，
其上游失敗結果另行保留。

缺少 metadata 的用戶端只會在
`request-metadata:sep-2575-client-populates-meta`時失敗。七項執行器測試涵蓋
缺少結果、意外通過及錯誤失敗。兩項真實閘道測試
涵蓋已修復的訂閱串流及身分識別 metadata。變更後，全部五條 §10
指令均保留其記錄的通過數目。

修復緩衝的 listen
回應、加入副本版本 metadata，以及允許 3.17 HTTP 語言連接埠使用僅限 loopback 的 Origins 後，標準基準由 34 項縮減至 29 項。
在 3.17 HTTP 語言連接埠中。
每個剩餘項目均標示為 `not implemented in lesson scope`；
兩工具籃子範例並未提供這些上游固定測試功能。
另外，完整參考固定測試在沒有基準的情況下通過全部 37 個必要的伺服器情境。
該固定測試結果並不認證課程範例。

已固定版本的 `json-schema-ref-no-deref` 用戶端模擬程式需要明確
選取較舊的生命週期。其通過結果證明安全地 `$ref` 處理，而非支援七月的 wire
協定。驅動程式會連同其他 wire 證據記錄此例外。

## 已更新的差距矩陣

每一列均保留簡報中對該範疇的用語。簡報中的行號指向
經審核的提交。

| 規格範疇 | 原先 | 現時 | 證據 | 剩餘事項或阻礙 |
| --- | --- | --- | --- | --- |
| 現代請求封套及版本錯誤 | OK | OK | 已註釋的封套見於 [首個伺服器](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 檢查 `-32022` 中 `supported`/`requested` | 無 |
| 用戶端是否必須先探索？ | 錯誤 | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) 現時說明「此用戶端會先進行探索」，並展示兩個有效的首個請求； [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 會在五種語言中 `tools/list` 作為首個現代請求傳送 | 無 |
| 身分識別欄位與認證 | 不一致 | OK | [Security](../02-Security/README.md) 及 [Core Concepts](../01-CoreConcepts/README.md) 均同意：身分識別屬於 SHOULD，亦是範例慣例。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 無 |
| Stdio 相容性及後備方案 | 淺層 | OK | 凍結的對等端見於 [lesson 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 項測試，包括遠端觀察防護) 以及 TypeScript、C#、Rust 和 Java 連接埠。權限錯誤與後備方案分開處理 | 遠端觀察結果不能證明託管環境支援七月版本 |
| 沒有工作階段；由伺服器簽發的控制代碼 | OK | OK | 「Claim ticket」用語見於 [3.17](../03-GettingStarted/17-stateless-core/README.md)；呼叫方 A 的控制代碼遭呼叫方 B 拒絕，見於 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| 必要 HTTP 標頭及已過時的 GET | OK | OK | 負面標頭案例重用於 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)，包括 `test_tools_list_without_mcp_name_passes` | 無 |
| 自訂參數鏡像及閘道政策 | 淺層 | OK | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md)：已註釋的非機密 `region`、有效/無效註釋、本文不符；Python (44 項測試) 及 [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 沒有在即時閘道套用可選的 APIM 政策 (未驗證；沒有付費資源) |
| SSE 回應遭丟棄、重試 | 淺層 | OK | 閘道丟棄回應測試 (新的請求 ID 不會重複寫入); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [即時追蹤](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 即時追蹤使用記憶體內傳輸 |
| 訂閱與請求通知 | 淺層 | OK | [Lesson 3.19](../03-GettingStarted/19-subscriptions/README.md)：確認、篩選、訂閱 ID、取消並重新監聽， `test_graceful_close_then_relisten_and_refetch`; [wire 記錄器](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | 僅限 Python |
| 快取欄位及穩定的工具順序 | OK | OK | 3.17 檢查； [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 無 |
| 私有快取、分頁、提示快取經濟效益 | 淺層 | OK | [快取實驗室](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13：冷快取/暖快取/過期計數、不同游標、呼叫方切換、一項 `listChanged` 失效處理；MRTR 絕不快取，提示前綴穩定性另行量度); [TypeScript 移植版](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 提示前綴穩定性以位元組量度，而非以供應商快取命中率量度 |
| 資源及保留錯誤 | OK | OK | 錯誤速查表載於 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) 涵蓋 `-32021`、舊伺服器 `-32002` 及保留範圍 | 無 |
| 已移除的方法及已棄用的 Logging | OK | OK | 參考卡上的記錄層級說明； `ping` 及 `logging/setLevel` 返回 `404` 與 `-32601` 位於 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| MCP 跳點上的追蹤傳播 | 淺層 | OK | W3C `traceparent`/`tracestate`/`baggage` 閘道測試中的斷言；兩個程序間的關聯追蹤見 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 不會執行匯出器後端 |
| MRTR 及 `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 會拒絕未知值，並將「缺省即完整」限定於較早版本的對等端 | 無 |
| URL 模式的引導 | 淺層 | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：確切目的地、同意、不預先擷取、不在訊框中包含機密、重試以取得結果、不 `elicitation/complete`；Java 對等實作 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 不會啟動瀏覽器；目的地是迴圈本機測試裝置 |
| Roots/Sampling 作為相容性概念 | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) 保留其 URL 及重新導向； [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 以明確引數為先； [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 是「直接呼叫模型」 | 無 |
| 通用擴充功能協商 | 淺層 | OK | 在 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 及 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)中的相同請求；EMA 不支援時的後備方案 | 無 |
| 擴充功能發佈政策 | 已過時 | OK | Experimental、Beta 及 Stable，以及套件、線路及主機支援，載於 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 |
| Async Tasks | 淺層 | OK | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md)：選擇加入、即時處理與任務處理、重新啟動、帶隨機抖動的輪詢、 `tasks/update`、終端結果、取消意圖、錯誤呼叫者；Python (21 項測試) 及 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks 規格固定於 `ext-tasks@cc9aaac`；沒有 TypeScript 或 Rust Tasks 實驗室 |
| MCP Apps | OK | OK | 在 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 中比較沒有 UI 的主機 |
| 企業管理式驗證及 M2M 擴充功能 | 缺少 | OK | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：七份 HTTP 逐字稿，Python (33 項測試) 及 TypeScript (13)；三種不同受眾、拒絕錯誤受眾，以及不支援時的後備方案 | 僅限本機簽發者：真實的 Entra 和 Okta、SAML 斷言，以及測試裝置的 `server/discover` 尚未驗證 |
| Skills、Server Cards、Events | 缺少 | OK | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 附有階段及日期；在 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 項測試)中的卡片及技能檢查 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 僅在主機端測試 Skills |
| OAuth、資源中繼資料、CIMD/DCR | OK | OK | 在 [安全性](../02-Security/README.md)中說明註冊順序；保留 DCR 後備方案測試 | 無 |
| RFC 9207 混淆檢查 | OK | OK | 課程連結至 `flow.test.ts` 案例並指出三個簽發者 | 無 |
| 範圍及逐步提升權限 | 淺層 | OK | 範圍聯集、有限次數重試、拒絕時保留現有存取權：閘道逐步提升權限測試 | 沒有 PKCE 瀏覽器流程 (尚未驗證) |
| 重新整理權杖及基於路徑的簽發者探索 | 淺層 | OK | 企業測試中的路徑式簽發者探索順序及遭拒的重新整理權杖；兩者均不會擴大存取權 | 無 |
| 權杖直通、代理人、SSRF、控制代碼竊取 | OK | OK | 在 [安全性](../02-Security/README.md) | 中，將現代端點的情況稱為「狀態控制代碼劫持」 |
| 工具投毒、注入的工具輸出、供應鏈 | 淺層 | OK | 在 [探索與信任](../06-CommunityContributions/discover-vs-trust/README.md)中的離線閘門：描述變更後須重新取得批准，輸出維持為資料；工具設計檢查 | 無 |
| 登錄檔/探索/發佈 | 淺層 | OK | 本機 `server.json` 根據固定版本的結構描述進行驗證；核對套件身分及命名空間；不作公開提交 | 無 |
| Inspector、合約及回歸測試 | 淺層 | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) 現已包括 32 個必需的 SDK 用戶端情境及 37 個必需的測試伺服器情境、保留的線路記錄，以及針對兩種角色的精確失敗負向控制； [後續結果](#conformance-follow-up-december-5) | 標準伺服器保留 29 項標記為 `not implemented in lesson scope`的檢查；測試裝置的成功結果並不能為其作認證。一個上游用戶端模擬程式明確屬於舊版；此驅動程式不支援七個資訊性情境。Inspector 2.17.0 仍尚未驗證 |
| 橫向擴展、無伺服器架構及成本/延遲 | 淺層 | OK | [雙副本實驗室](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：分開的程序、共用儲存區、已重新部署的副本、延遲及關聯追蹤 (7 項測試) | ACA 部署是可選的選修內容，並未執行 (尚未驗證；付費) |
| 工具設計及結構化結果 | 淺層 | OK | [工具設計](../08-BestPractices/tool-design/README.md) (37 項測試)：陣列及純量輸出、結構描述失敗、有限組合、本機限定 `$ref` | 模型工具選擇使用確定性替身，而非即時模型 |
| 空的分頁游標 | OK | OK | 在 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 中分別測試空白及省略的游標 |
| 跨語言遷移 | 不一致 | OK | 一份 [共用線路逐字稿](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [張卡片](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 每種語言； [功能矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 附有 [附日期的 Learn 擷取內容](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 及預期不支援的現代探測 | Go 及 Ruby 僅作參考說明；Foundry 託管版本仍尚未驗證 |
| 貢獻者指引及證據時效 | 已過時 | OK | [AGENTS.md](../AGENTS.md) 使用 00–12、C# 2.4.1 列及明確的取代規則 | 無 |

## 規範性檢查清單的涵蓋情況

| 檢查清單項目 | 課程 | 測試 | 結果 |
| --- | --- | --- | --- |
| M1 沒有工作階段；控制代碼不是授權憑證 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [安全性](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (拒絕呼叫者 B 使用呼叫者 A 的控制代碼); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| M2 不初始化；每個請求都會 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [啟動第一個伺服器](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 已測試 |
| M3 `server/discover`；stdio 探測規則 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 及連接埠 | 已測試 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 (Python) |
| M5 沒有 `ping`/`logging/setLevel`；每個請求都會 `logLevel` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試 |
| M6 Tasks 須選擇加入；取得/更新/取消 | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 已測試 |
| M7 MRTR `input_required`、全新 ID、不透明的有界狀態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 已測試 |
| M8 `resultType`；拒絕未知值；僅對較早版本的對等端接受缺省值 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 已測試 |
| M9 不支援 SSE 恢復；使用新 ID；應用程式層級的重播安全性 | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md), [側車](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 |
| m1 擴充功能協商 | [Tasks 實驗室](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 選修內容](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 已測試 |
| m2 在 `_meta` | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md), [兩個副本](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 中的 W3C 追蹤鍵 |
| m3 確定性 `tools/list` 順序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`；並非憑證 | [閘道實驗室](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 已測試 |
| m5 `ttlMs`/`cacheScope`；私人快取；TTL 並非輪詢 | [快取實驗室](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 已測試 |
| m6 缺少資源 `-32602`；接受舊版 `-32002` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 已測試；接受 `-32002` 有教授 (沒有舊版資源伺服器測試裝置) |
| m7 RFC 9207 `iss` | [安全性](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`；企業測試 | 已測試 |
| m8 DCR `application_type` | [安全性](../02-Security/README.md), [企業逐字稿 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 測試； [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 |
| m9 以簽發者作為索引鍵的憑證 | [安全性](../02-Security/README.md) | `flow.test.ts`；企業 Python 及 TypeScript 測試 | 已測試 |
| m10 JSON Schema 2020-12；任何 JSON 值；不連網 `$ref`；有界組合 | [工具設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20 輸出結構描述測試 | 已測試 |
| m11 否 `elicitation/complete`；敏感輸入採用 URL 模式 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 已測試 |
| m12 錯誤分配 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 網關、 `-32021` Tasks、 `-32022` 3.17 | 已測試；教導「never emit `-32002` 或 `-32042`」 |
| D1 根目錄、取樣、協定日誌 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 已測試替代方案：在 `test_advanced.py`中明確拒絕控制代碼；每個請求 `logLevel` 中 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試替代方案；教導 2027-07-28 資格日期，而非承諾移除 |
| D2 舊版 HTTP+SSE | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 舊式裸 `404` 中 `05-AdvancedTopics/tests/conftest.py` | 已測試 |
| D3 取樣 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 無 | 教導內容：目前沒有樣本傳送 Sampling |
| D4 僅供相容的 DCR | [安全性](../02-Security/README.md) | 保留 DCR 後備方案測試 | 已測試 |
| PR 2710 數值界限 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 教導內容：結構描述產生器修正，不涉及執行階段介面 |
| SEP-2596 生命週期、SEP-1850 程序 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 作為程序教導，而非 RPC |
| SEP-2207 重新整理權杖 | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 已拒絕重新整理權杖測試 | 已測試 |
| SEP-2350 範圍累積 | [網關實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 升級驗證測試 | 已測試 |
| SEP-2351 AS 中繼資料順序 | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 含路徑的簽發者測試 | 已測試 |
| PR 2463 清單 = 已授權集合，可能為空 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md), [快取實驗](../04-PracticalImplementation/caching/README.md) | 呼叫者切換於 `test_caching.py` | 已教導；已測試各呼叫者的清單，但未測試空的已授權清單 |
| 分頁：空游標、單一範圍、抖動/退避 | [分頁](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 已測試 |
| 取消與 HTTP 框架 | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | 已測試 |
| SSE 保活、 `X-Accel-Buffering: no` | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 已測試 |
| stdio 生命週期、關閉、請求 ID 唯一性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [即時](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 關閉測試；請求 ID 測試在 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 已測試 |
| 表單中沒有密碼；Roots 不作強制執行；completions 上限為 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 框架內密碼測試在 `test_url_mode.py` | 已測試表單；教導 100 上限 (沒有課程範例實作 completion) |
| SEP-2484 是 SEP 閘門 | [一致性 README](../.github/conformance/README.md) | 無 | 已教導 |
| 擴充功能：Apps (穩定) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 現有 Apps 主機專案 | 透過與無 UI 主機的比較進行教導 |
| 擴充功能：EMA、用戶端憑證 (穩定) | [企業選修](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 (本機簽發者) |
| 擴充功能：Tasks (Beta) | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 是任務 ID；取消不代表完成 | 已測試 |
| 擴充功能：Skills、Server Cards、Events (Beta) | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 已測試 (選修) |
| 擴充功能：實驗性 | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 無 | 教導內容：固定修訂版本，僅限選修 |

## 變更摘要

| 簡要章節 | 項目 | 變更內容 | 檔案 | 測試 | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 差距 1：私人快取 | 雙主體快取用戶端；一項 `listChanged` 失效處理；MRTR 絕不快取 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 通過 |
| §1, §6.2 | 差距 2：監聽與復原 | 第 3.19 課，包含兩條擷取的串流、重新監聽及操作鍵 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 通過 |
| §1, §6.3 | 差距 3：持久 Tasks | Python 和 C 的 Tasks 實驗# (2.4.1 Tasks 套件) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 通過 |
| §1, §6.5 | 差距 4：網關 | `x-mcp-header` 鏡像、驗證政策、升級驗證及 W3C 追蹤 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 通過 |
| §1, §6.7 | 差距 5：遷移閘門 | 第 3.20 課，使用五種語言的凍結對等端 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 通過 |
| §2 | SDK 遷移卡 | TypeScript、Python、C#、Rust 和 Java 卡；Go/Ruby 參考說明；層級和工具說明 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 第 3.20 課測試套件 | 通過 |
| §2, §4 | C# 2.4.1 | 回歸測試後，固定版本從 2.4.0 移動；已新增 Tasks 套件 | `.csproj` 模組 03–05 中的檔案 | NuGet 測試套件 | 通過 |
| §3 | 差距矩陣列 | 全部 36 列現已標示 OK，並附有剩餘事項說明 | 請參閱 [差距矩陣](#updated-gap-matrix) | 如列出 | 通過 |
| §4 | 3.18 就緒探測 | 探測會等候真實回應；沒有放寬任何斷言 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 執行 | 通過 |
| §4 | Java 和 Rust 同等性 | 僅核心功能的 Java 3.17/3.18 固定測試資料，以及 Java 3.20 舊版對等端移植；Rust 3.17 搭配 Discover 選項 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 和 Cargo 測試套件 | 通過 |
| §4 | 託管服務注意事項 | Foundry 頁面說明，託管端點的修訂版本未經認證 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 無 (文字內容) | 完成 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 已淘汰舊版導覽標籤，保留 URL；已改寫生命週期相關句子 | 課程 README | 無 (文字內容) | 完成 |
| §5 | 即時功能與附屬服務 | 「稍後再問」、「有變更時通知我」、「告訴我進度」並列，各附一條失敗追蹤 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 通過 |
| §6.4 | URL 模式同意 | 表單與 URL 模式、確切目的地、同意、不預先擷取、結果重試 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 通過 |
| §6.6 | Discover 不代表信任 | Registry、Server Cards、 `server/discover` 及 `tools/list` 作比較；本機 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 通過 |
| §6.8 | 企業選修 | 使用者委派、M2M、EMA ID-JAG、三個受眾、後備方案 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 通過 |
| §6.9 | 兩個副本 | 獨立程序、共用儲存區、回收的副本、延遲及追蹤 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 通過；ACA 未驗證 |
| §3 | 工具設計 | 結構化結果及結構描述安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 通過 |
| §3 | Beta 擴充功能 | 按階段標示的比較及一項 Events 選修內容 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 通過 |
| §3, §7 | 一致性閘門 | 固定版本的用戶端和伺服器測試套件；負面控制；串流/識別/在標準伺服器中修復來源 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [網關](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 個用戶端情境、37 個固定測試伺服器情境、兩項負面控制及網關回歸測試 | 固定測試通過無誤；課程範例保留 29 項明確界定範圍的基準檢查 |
| §7 後續 | 有日期的遠端觀察 | 記錄了一次在 7 月遭拒的探索探測，以及一次獨立選擇的舊版連線（協商版本為 2025-06-18）；沒有憑證或工具呼叫 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 五項 `RemoteObservationTests` 在遷移測試套件的 25 項測試中；僅使用本機對等端及保留的框架 | 通過；不宣稱支援 7 月的遠端功能 |
| §8 | 覆蓋範圍 | 每個檢查清單項目均已對應 | 請參閱 [覆蓋範圍](#coverage-of-the-normative-checklist) | 如列出 | 完成 |
| §0.7 | 貢獻者指南 | 00–12 範圍、有日期的 SDK 表、取代規則 | [AGENTS.md](../AGENTS.md), [變更記錄](../changelog.md) | 無 (文字內容) | 完成 |
| §10 | 集合修正 | 裸 `pytest` 在模組 05 中只會執行模組測試套件 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 項通過 | 通過 |

## 路線圖的完成定義

| 階段 | 完成定義 | 狀態 |
| --- | --- | --- |
| 目前 | 學習者流程中不宣稱有通用交握或首次呼叫 | 已達成：已改寫 Inspector 和用戶端課程；共用逐字稿會發送 `tools/list` 第一個 |
| 目前 | 若鍵值跨越主體，快取測試便會失敗 | 已達成： `test_caching.py` 分區及呼叫者切換測試 |
| 目前 | CI 指明確切的上游版本、修訂版本及情境；負面固定測試會令作業失敗 | 已達成： `conformance.yml` 固定版本、修訂版本及需求集合； `broken_server.py` 失敗 `sep-2575`. [GitHub Actions 證據](#observed-github-actions) 位於所述修訂版本 |
| 目前 | .NET 修補程式已評估 | 符合：已審視 2.4.1 並更新固定版本 |
| 下一步 | 已記錄兩條獨立流程 | 符合：3.19 線路記錄器 |
| 下一步 | 工作可在用戶端重新啟動後繼續；未選擇啟用時不會使用 Tasks | 符合： `test_tasks.py` |
| 下一步 | 標頭/本文一致性及身分識別已驗證 | 符合：閘道測試 |
| 下一步 | 沒有測試需要正式環境憑證 | 符合：僅使用本機簽發者、迴圈連線對等端及凍結資料 |
| 稍後 | 能力矩陣中的每個儲存格均附有證據或 UNVERIFIED 原因 | 符合： [能力矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 稍後 | 有日期的遠端觀察結果 | 符合公開 Learn 端點的要求： [附有 UTC 日期的畫面及重現步驟](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 將預期不受支援的 7 月探測，與 2025-06-18 的目錄分開。Foundry 及互動式主機仍屬未經驗證 |
| 稍後 | 發布後重新檢查 Beta 擴充功能及 2027 年 3 月目標 | 按簡介要求，延至有已標記的穩定修訂版本後處理 |

### 已核對的實作驗收項目

Now 階段的伺服器冒煙測試閘道並非 §3 建議的全部內容。後續工作提供了
具備情境識別功能的 SDK 用戶端、全部 32 個必要用戶端
情境、獨立的用戶端 CI 工作及保留的結果。
[一致性限制](../.github/conformance/README.md#read-the-results-with-care)
仍將完整測試裝置覆蓋範圍，與標準測試組合伺服器分開處理；並將
不受支援的資訊性情境，與必要失敗情境分開處理。

先前未完成的實作項目，已根據其提交及執行證據完成核對
應用程式。依照用戶要求，不包括翻譯追蹤
，因為翻譯會自動產生。

## 未決定事項及預設值

維護人員應確認這些預設值。

1. **必要的互通性閘道:** Python 加 TypeScript。標準
   一致性目標為 lesson 3.17 Python 伺服器。
2. **保證提供的擴充功能:** Apps (穩定版) 及 Tasks (Beta 版)。其他所有項目均屬
   選修項目。
3. **付費雲端部署:** 屬可選修項目，並非評核成果。
4. **不保證每個儲存格:** Java 的擴充功能限制、兩項託管環境
   注意事項及缺少的 Go 模組，均已在能力矩陣中說明。
5. **一致性版本固定:** 簡介指定了 v0.1.16，但該版本早於 7 月的
   要求集。閘道固定 `0.2.0-alpha.12` 於 `c37eec8` 使用
   `--requirements 2026-07-28`。請將其替換為首個包含 7 月要求集的穩定版本。
   。

### 維護人員備註

- TypeScript、C# 及 Rust `Auto` 會退回使用 `initialize` stdio
  `-32010`之後。實驗課可防止這種降級；這項防護是實務做法，並非
  規格規則。目前尚未提交上游問題。
- 部分 lockfile 中出現內部 npm 代理的 `resolved` 網址。
- Aspire 及 Foundry 範例仍會以傳遞方式引入較舊的 MCP 套件。
- `openai==3.61.0` (上游 Dependabot 固定版本) 不在建置機器的
  鏡像中；無法在本機重現模組 05 的 CI 安裝。
- markdownlint (預設規則) 與基礎
  提交相比，沒有新增規則命中，除了行長 (MD013（既有基準）) 以及一項位於
  `08-BestPractices/tool-design/README.md`的 MD034。刻意保留該裸露的電郵地址：
  `test_lesson_readme_lists_every_fixture_request` 用來檢查 README 是否
  逐字包含每項測試裝置要求。

## 未經驗證的項目

| 項目 | 原因 |
| --- | --- |
| 在 Windows 本機使用 Python 3.13.17 執行 | 本機僅提供 3.13.14；已觀察到的 Linux 工作流程則設定為 3.13.17 |
| 從公開 npm 及 PyPI 還原套件 | 還原時使用了內部鏡像 |
| 用戶端閘道資訊性情境 | 七個尚未實作的擴充功能/正式發布後的案例會保留為不受支援，不納入 7 月評分。必要情境則會執行測試 |
| Inspector 2.17.0 | 需要互動式瀏覽器工作階段 |
| APIM 原則 | 未套用；需要付費閘道 |
| ACA 雙複本部署 | 可選的付費選修項目 |
| 真實 Entra 或 Okta、SAML、PKCE 瀏覽器流程 | 按設計僅使用本機簽發者 |
| 需要 C 編譯器的 Windows 本機 Rust 範例 | 本機電腦上沒有編譯器；相關範例 CI 工作已在指定修訂版本的 Linux 上通過 |
| 模組 10 AI Toolkit 主機整合 | 其離線範例 CI 工作已通過；但這並未測試真實的 AI Toolkit 主機 |
| Foundry 託管修訂版本及互動式主機互通性 | 有日期的遠端觀察結果僅涵蓋公開 Learn 端點及 Python SDK 用戶端；未使用租戶端點、真實憑證、Inspector 或 VS Code |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 來自真實對等端 | 測試套件直接使用 SDK；沒有凍結的對等端會傳送這些錯誤，因此以 stub 傳輸層涵蓋這些錯誤 |
| Tasks 規格超出 `ext-tasks@cc9aaac` | Beta 擴充功能可能會變更 |
| TypeScript 或 Rust Tasks；Rust 3.18；非 Python 訂閱 | 不屬於簡介規定的語言 |

## 翻譯後續工作

依照用戶要求不包括：翻譯會自動產生。
沒有變更任何已翻譯檔案或翻譯設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->