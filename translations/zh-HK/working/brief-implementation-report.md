# 生產環境差距簡報：實施報告

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**報告日期:** 2026-12-05.
**簡報:** 「MCP for Beginners: where the current course stops short of production」
已審核，並以 `063e064` 為基準。
**分支基準:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**範圍:** 模組 00–12、根目錄文件及 CI 中的英文來源。沒有編輯
`translations/` 或 `translated_images/` 之下的任何檔案。

> [!NOTE]
> 本報告取代
> [the 2026-07-28 migration inventory](mcp-2026-07-28-migration.md) 中兩者
> 有出入的未解決差距說明。該清單維持原樣，作為有日期的審核紀錄。

## 如何閱讀結果

**缺少的用戶端/伺服器閘門現已實施.** 計劃對照
於 12 月 5 日發現，原有閘門只測試伺服器。後續工作
加入全部 32 個必要的上游用戶端情境及一個負面用戶端，並
保留證據。根據以下教學/fixture
準則，36 個矩陣項目均為 OK；這並非生產環境就緒認證。五項標準
伺服器失敗已修復； **另有 29 項明確列為
不在課程範圍內實施**.

- <strong>已測試</strong> 表示已簽入的測試會測試該行為，並且在以下
  環境中通過。
- <strong>已教授</strong> 表示課程解釋了相關規則，但課程範例沒有可
  執行的介面。原因已列明。
- **UNVERIFIED** 表示未有執行檢查，並列出原因。
- 差距矩陣中的 OK 狀態表示已執行簡報建議的行動，而且其 fixture 或測試已通過。
  這不代表課程中的每個
  實作都已獲認證。

## 環境

| 工具 | 使用的版本 | 儲存庫目標版本 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (建置機器上無法使用；確切修補版本為 UNVERIFIED) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上游一致性測試 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 版本為 `c37eec8` | 請參閱 [一致性測試固定版本](#open-decisions-and-defaults) |

所有本機執行均在 Windows 11 上進行。套件還原使用內部鏡像，因此
公共 npm 或 PyPI 還原狀況為 UNVERIFIED。

以上本機環境與
[觀察到的 GitHub Actions 執行結果](#observed-github-actions)不同。
[有日期的遠端觀察結果](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
使用相同的 Python 用戶端，沒有憑證或工具呼叫。

## 第 10 節重現測試

| 指令 | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 項測試 OK，包括 localhost/127.0.0.1 Origin 接受，以及拒絕外部 Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 項測試 OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 項通過 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 項通過 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 項通過 |

所有五項指令均於 12 月 5 日在遠端觀察變更後重新執行。
修改 loopback-Origin 後，重新執行了 3.17 協定測試及兩項上游
伺服器測試：課程伺服器有 29 項已知、0 項意外及 0 項過時的
基準檢查，而參考 fixture 在沒有基準的情況下通過全部 37 個必要情境。擴展的遷移測試套件另外通過了
25 項測試、 **21 個子測試
；其中五項觀察測試只使用 loopback 或凍結訊框。**; 3.18 HTTP 就緒探測在首次冷啟動時不再逾時。修正位於

；
沒有削弱任何斷言。 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
範例 CI 及語言測試套件

### 範例執行器為

，由 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)驅動
。其單元測試通過 [`samples.json`](../../../.github/samples.json)（55 項 OK）， (包括當遠端擷取內容變更時選取離線遷移測試套件
。這些是個別測試套件的結果，並非全課程通過率。).
生態系統

| 結果 | 未執行及原因 | npm |
| --- | --- | --- |
| TypeScript (通過) | 無 | pip |
| Python (通過) | UNVERIFIED | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 需要 AI Toolkit 主機 (。模組 05 的測試套件指令通過（)33 項通過 (），但其 CI 安裝狀況為 UNVERIFIED，因為鏡像版本落後)；這是上游 Dependabot 固定版本 `openai==3.61.0`NuGet |
| .NET (通過) | 無 | Maven |
| Java (通過) | 無 | Cargo |
| Rust (通過) | 而且 | `03-llm-client` HTTP 伺服器需要 C 編譯器才能執行 `06-http-streaming` ；此機器上的狀況為 UNVERIFIED `ring`/`aws-lc-sys`上游一致性測試 |
| 後續本機執行：32 個必要用戶端情境通過 | 402 項檢查 (；37 個必要 fixture-server 情境通過；兩項負面控制均完全按預期失敗；標準伺服器有 29 項已知、0 項意外及 0 項過時失敗)較早的 GitHub Actions（位於 | ）只測試伺服器及 34 項標準失敗；未能證明後續工作的情況 `def2bac38` 在 |

中，單獨使用 `pytest` 過去會遞迴收集實驗室資料夾 `05-AdvancedTopics` ，導致
與 `client.py` 名稱衝突。 `server.py` 現已限制為
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 模組測試套件，與 CI 指令一致。各實驗室仍保留自己的
指令。
`unittest` 觀察到的 GitHub Actions 執行結果

### 該

一致性測試 [已於](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
成功完成；時間為 **2026-12-05 01:58:02 UTC** ，對應提交為
`def2bac38bfe60a1c4e59e6d28f708eaef134846`。其記錄顯示：

- 標準伺服器：34 項列入基準的已知失敗、0 項意外失敗、0 項過時失敗。
- Fixture 伺服器：沒有必要檢查失敗。
- 負面 fixture：恰好在三項預期的版本檢查中以 exit 1 結束。

該 [範例 CI 執行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
亦已於同一修訂版本的 **2026-12-05 02:08:12 UTC**:
全部 **58 項工作** 均成功 (包括選取工作及 57 項範例工作)。其中包括
TypeScript 驗證測試、wire driver、Python/.NET 合約及 Java/測試套件。
工作流程在 `ubuntu-24.04`上執行；五項 lesson 3.20 語言工作（包括
新增的離線遠端觀察測試）均已通過。這些是工作流程工作結果，
並非全課程測試案例通過率。

這些執行結果取代了 `da9ffd081`較早的證據，包括報告中
先前有關 Linux 驗證尚待完成的註記。它們只證明所述修訂版本；
排隊中的工作或較早修訂版本的通過結果，均不能證明較新的提交。

### 一致性測試後續工作，12 月 5 日

新增的 [用戶端閘門](../.github/conformance/README.md#sdk-client-and-negative-client)
沒有失敗基準。全部 32 個必要情境均通過，包括
簽發者負面案例、scope 升級、metadata、標頭鏡像及 MRTR。
另有七個資訊性情境明確不受此
driver 支援，其上游失敗另行保留。

缺少 metadata 的用戶端只會在
`request-metadata:sep-2575-client-populates-meta`時失敗。七項執行器測試涵蓋
結果缺失、意外通過及錯誤失敗。兩項真實閘道測試
涵蓋已修復的訂閱串流及身分 metadata。全部五項 §10
指令在變更後仍保留其記錄的通過數目。

修復緩衝的 listen
回應、加入複本版本 metadata，以及在 3.17 HTTP 語言實作中允許只使用 loopback 的 Origin 後，標準基準由 34 項縮減至 29 項。
每個剩餘項目均標示為
； `not implemented in lesson scope`雙工具籃子範例並未提供這些上游 fixture 功能。
另外，完整參考 fixture 在沒有基準的情況下通過全部 37 個必要伺服器情境
。此 fixture 結果不代表課程範例已獲認證。
固定版本的

用戶端 mock 要求明確 `json-schema-ref-no-deref` 選取較舊的生命週期。其通過結果證明安全
處理，而非支援 July wire `$ref` 協定。driver 將此例外與其他 wire 證據一併記錄。
更新後的差距矩陣

## 每列保留簡報對相關範疇的原有措辭。簡報中的行號指向

已審核的提交。
規格範疇

| 之前 | 現在 | 證據 | 剩餘問題或阻礙 | 現代請求封套及版本錯誤 |
| --- | --- | --- | --- | --- |
| OK | OK | 在 | 首個伺服器 [中註解說明封套](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 檢查 `-32022` 附有 `supported`/`requested` | 無 |
| 用戶端是否必須先探索？ | 不正確 | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) 現已指出「此用戶端會先進行探索」，並展示兩個有效的首個請求； [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 會在五種語言中 `tools/list` 作為首個現代請求傳送 | 無 |
| 身分欄位與驗證 | 不一致 | OK | [Security](../02-Security/README.md) 與 [Core Concepts](../01-CoreConcepts/README.md) 一致：身分屬於 SHOULD，亦是範例慣例。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 無 |
| Stdio 相容性及回退 | 不足 | OK | 在 [lesson 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (中加入凍結的對等端) 25 項測試，包括遠端觀察保障措施#，另有 TypeScript、C | 、Rust 及 Java 實作。權限錯誤與回退分開處理 |
| 遠端觀察結果不能證明託管環境支援 July | 沒有工作階段；伺服器簽發的 handle | OK | OK [3.17](../03-GettingStarted/17-stateless-core/README.md)在 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 中使用「Claim ticket」措辭；呼叫者 A 的 handle 對呼叫者 B 會遭拒 |
| 無 | 必要 HTTP 標頭及已棄用的 GET | OK | OK [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)在 `test_tools_list_without_mcp_name_passes` | 中重用負面標頭案例，包括 |
| 無 | 自訂參數鏡像及閘道政策 | 不足 | [OK](../05-AdvancedTopics/mcp-gateway-policy/README.md)Gateway lab `region`：附註說明非機密/、有效 (無效註釋、本文不符；Python) 44 項測試 [及](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | TypeScript (選用的 APIM 政策未套用至即時閘道) |
| UNVERIFIED；沒有付費資源 | SSE 回應丟失、重試 | 不足 | OK (閘道丟棄回應測試；新請求 ID 不會重複寫入操作); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [即時追蹤記錄](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 即時追蹤記錄使用記憶體內傳輸 |
| 訂閱與請求通知 | 不足 | OK | [Lesson 3.19](../03-GettingStarted/19-subscriptions/README.md)：ack、filter、訂閱 ID、停止並重新監聽、 `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | 只支援 Python |
| 快取欄位及穩定的工具排序 | OK | OK | 3.17 檢查； [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 無 |
| 私有快取、分頁、prompt-cache 經濟效益 | 不足 | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13 項：冷/暖/及過期計數、不同 cursor、呼叫者切換、一項 `listChanged` 失效處理；MRTR 絕不快取，prompt-prefix 穩定性另行測量); [TypeScript 實作](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | prompt-prefix 穩定性以位元組計算，而非以供應商快取命中率計算 |
| 資源及保留錯誤 | OK | OK | 錯誤速查表見 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) 涵蓋 `-32021`、舊伺服器 `-32002` 及保留範圍 | 無 |
| 已移除的方法及已棄用的 Logging | OK | OK | 參考卡上的記錄層級備註； `ping` 及 `logging/setLevel` 返回 `404` 連同 `-32601` 位於 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 無 |
| MCP 跳點上的追蹤傳播 | 涵蓋不足 | OK | W3C `traceparent`/`tracestate`/`baggage` 閘道測試中的斷言；跨兩個程序的關聯追蹤，見 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 沒有執行匯出器後端 |
| MRTR 及 `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 拒絕未知值，並將「缺省即完整」限定於較早的對等端 | 無 |
| URL 模式引導 | 涵蓋不足 | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：準確目的地、同意、不預先擷取、不在框架中包含秘密、針對結果重試、不 `elicitation/complete`；Java 對等實作 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 不會啟動瀏覽器；目的地是迴環測試裝置 |
| Roots/Sampling 作為相容性概念 | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) 保留其 URL 和重新導向； [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 以明確引數為首要內容； [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 是「直接呼叫模型」 | 無 |
| 通用擴充功能協商 | 涵蓋不足 | OK | 在以下項目中比較有無擴充功能時使用相同請求 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 及 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)；EMA 不支援時的後備方案 | 無 |
| 擴充功能發布政策 | 已過時 | OK | Experimental、Beta 和 Stable，以及套件、線路和主機支援，見 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 |
| Async Tasks | 涵蓋不足 | OK | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md)：選擇加入、即時執行與任務、重新啟動、以隨機抖動輪詢、 `tasks/update`、終端結果、取消意圖、錯誤呼叫者；Python (21 項測試) 及 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks 規格固定於 `ext-tasks@cc9aaac`；沒有 TypeScript 或 Rust Tasks 實驗 |
| MCP Apps | OK | OK | 不含 UI 的主機比較，見 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 無 |
| 企業管理式驗證及 M2M 擴充功能 | 缺失 | OK | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：七份 HTTP 逐字稿、Python (33 項測試) 及 TypeScript (13)；三種不同受眾、拒絕錯誤受眾，以及不支援時的後備方案 | 僅限本機簽發者：真實的 Entra 和 Okta、SAML 斷言，以及測試裝置的 `server/discover` 尚未驗證 |
| Skills、Server Cards、Events | 缺失 | OK | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 附階段及日期；以下的一項有限選修內容 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 項測試)；在以下項目中檢查卡片和技能 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 只在主機端測試 Skills |
| OAuth、資源中繼資料、CIMD/DCR | OK | OK | 在以下項目中列明註冊次序 [安全性](../02-Security/README.md)；保留 DCR 後備方案測試 | 無 |
| RFC 9207 混淆檢查 | OK | OK | 課程連結至 `flow.test.ts` 案例，並列出三個簽發者 | 無 |
| Scopes 及逐步提升權限 | 涵蓋不足 | OK | Scopes 聯集、有限次數重試、拒絕時保留現有存取權：閘道逐步提升權限測試 | 沒有 PKCE 瀏覽器流程 (未驗證) |
| 重新整理 Token 及按路徑探索簽發者 | 涵蓋不足 | OK | 企業測試涵蓋含路徑的簽發者探索次序，以及遭拒的重新整理 Token；兩者均不會擴大存取權 | 無 |
| Token 直通、代理人、SSRF、控制代碼盜取 | OK | OK | 現代端點的「狀態控制代碼劫持」，見 [安全性](../02-Security/README.md) | 無 |
| 工具投毒、注入的工具輸出、供應鏈 | 涵蓋不足 | OK | 離線閘門見 [探索與信任](../06-CommunityContributions/discover-vs-trust/README.md)：描述變更需要重新批准，輸出維持為資料；工具設計檢查 | 無 |
| Registry/探索/發布 | 涵蓋不足 | OK | 本機 `server.json` 根據固定版本的結構描述驗證；套件身分與命名空間互相核對；沒有公開提交 | 無 |
| Inspector、合約及回歸測試 | 涵蓋不足 | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) 現已包括 32 個必需的 SDK 用戶端情境和 37 個必需的測試裝置伺服器情境、保留的線路記錄，以及針對兩種角色的精確失敗負面控制； [後續結果](#conformance-follow-up-december-5) | 標準伺服器保留 29 項標記為 `not implemented in lesson scope`的檢查；測試裝置的通過結果並不代表它已獲認證。其中一個上游用戶端 mock 明確屬於舊版；此驅動程式不支援七個資訊性情境。Inspector 2.17.0 仍未驗證 |
| 擴展規模、無伺服器及成本/延遲 | 涵蓋不足 | OK | [雙複本實驗](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：獨立程序、共用儲存區、回收的複本、延遲及關聯追蹤 (7 項測試) | ACA 部署是可選的選修內容，並未執行 (未驗證；需付費) |
| 工具設計及結構化結果 | 涵蓋不足 | OK | [工具設計](../08-BestPractices/tool-design/README.md) (37 項測試)：陣列和純量輸出、結構描述失敗、有限組合、僅限本機 `$ref` | 模型工具選擇使用確定性 stub，而非即時模型 |
| 空白分頁游標 | OK | OK | 在以下項目中分別測試空白和省略的游標 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 無 |
| 跨語言遷移 | 不一致 | OK | 一份 [共用線路逐字稿](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [卡片](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 每種語言各一份； [功能矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 配合 [附日期的 Learn 擷取內容](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 及預期不支援的現代探測 | Go 和 Ruby 僅作參考說明；Foundry 託管修訂版本仍未驗證 |
| 貢獻者指引及證據時效 | 已過時 | OK | [AGENTS.md](../AGENTS.md) 使用 00–12、C# 2.4.1 一列及明確的取代規則 | 無 |

## 規範性檢查清單涵蓋情況

| 檢查清單項目 | 課程 | 測試 | 結果 |
| --- | --- | --- | --- |
| M1 沒有工作階段；控制代碼不是授權憑證 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [安全性](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (拒絕呼叫者 B 使用呼叫者 A 的控制代碼); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| M2 不呼叫 initialize；每項請求 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [第一個伺服器](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 已測試 |
| M3 `server/discover`；stdio 探測規則 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 及連接埠 | 已測試 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 (Python) |
| M5 不使用 `ping`/`logging/setLevel`；每項請求 `logLevel` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試 |
| M6 Tasks 選擇加入；取得/更新/取消 | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 已測試 |
| M7 MRTR `input_required`、全新 ID、不透明的有界狀態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 已測試 |
| M8 `resultType`；拒絕未知值；僅對較舊的對等端使用缺省值 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 已測試 |
| M9 不恢復 SSE；新 ID；應用程式層級的重播安全性 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已測試 |
| m1 擴充功能協商 | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 選修內容](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 已測試 |
| m2 中的 W3C 追蹤鍵 `_meta` | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md), [兩個複本](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已測試 |
| m3 確定性 `tools/list` 次序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已測試 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`；不是憑證 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 已測試 |
| m5 `ttlMs`/`cacheScope`；私人快取；TTL 不是輪詢 | [快取實驗](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 已測試 |
| m6 遺失資源 `-32602`；接受舊版 `-32002` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 已測試；接受 `-32002` 有教授說明 (沒有舊版資源伺服器測試裝置) |
| m7 RFC 9207 `iss` | [安全性](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`；企業測試 | 已測試 |
| m8 DCR `application_type` | [安全性](../02-Security/README.md), [企業逐字稿 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 測試； [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 |
| m9 以簽發者為鍵的憑證 | [安全性](../02-Security/README.md) | `flow.test.ts`；企業 Python 和 TypeScript 測試 | 已測試 |
| m10 JSON Schema 2020-12；任何 JSON 值；不連接網絡 `$ref`；有界組合 | [工具設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20 輸出結構描述測試 | 已測試 |
| m11 否 `elicitation/complete`；敏感輸入使用 URL 模式 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 已測試 |
| m12 錯誤分配 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 閘道， `-32021` 任務， `-32022` 3.17 | 已測試；教授「永不輸出 `-32002` 或 `-32042`」 |
| D1 根目錄、抽樣、協定記錄 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 已測試替代方案：在 `test_advanced.py`中明確拒絕處理；每個請求 `logLevel` 內 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已測試替代方案；教授 2027-07-28 的資格日期，但不承諾移除 |
| D2 舊版 HTTP+SSE | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 舊式裸 `404` 內 `05-AdvancedTopics/tests/conftest.py` | 已測試 |
| D3 抽樣 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 無 | 教授：目前沒有樣本會傳送 Sampling |
| D4 僅供相容用途的 DCR | [安全性](../02-Security/README.md) | 保留 DCR 後備方案測試 | 已測試 |
| PR 2710 數值界限 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 教授：修正結構描述產生器，不涉及執行階段介面 |
| SEP-2596 生命週期、SEP-1850 程序 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 無 | 以程序方式教授，而非 RPC |
| SEP-2207 更新權杖 | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 拒絕更新權杖測試 | 已測試 |
| SEP-2350 範圍累積 | [閘道實驗](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 升級驗證測試 | 已測試 |
| SEP-2351 AS 中繼資料排序 | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 包含路徑的發行者測試 | 已測試 |
| PR 2463 清單 = 已授權集合，可以為空 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md), [快取實驗](../04-PracticalImplementation/caching/README.md) | 呼叫方切換於 `test_caching.py` | 已教授；已測試每位呼叫方的清單，但未測試空的已授權清單 |
| 分頁：空游標、單一範圍、抖動/退避 | [分頁](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 已測試 |
| 取消及 HTTP 框定 | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | 已測試 |
| SSE 保持連線訊息， `X-Accel-Buffering: no` | [協定功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 已測試 |
| stdio 生命週期、關閉、請求 ID 唯一性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [即時](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 關閉測試；請求 ID 測試見 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 已測試 |
| 表單不含密碼；Roots 不會強制執行；completions 上限為 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 框架內密碼測試見 `test_url_mode.py` | 已測試表單；教授 100 上限 (沒有課程樣本實作 completion) |
| SEP-2484 是 SEP 閘門 | [符合性 README](../.github/conformance/README.md) | 無 | 已教授 |
| 擴充功能：Apps (穩定) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 現有 Apps 主機專案 | 以沒有 UI 的主機作比較來教授 |
| 擴充功能：EMA、用戶端憑證 (穩定) | [企業選修內容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試 (本機發行者) |
| 擴充功能：Tasks (Beta) | [Tasks 實驗](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 是任務 ID；取消不代表完成 | 已測試 |
| 擴充功能：Skills、Server Cards、Events (Beta) | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 已測試 (選修內容) |
| 擴充功能：實驗性功能 | [比較頁面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 無 | 教授：固定修訂版本，只供選修內容使用 |

## 變更摘要

| 簡要章節 | 項目 | 變更內容 | 檔案 | 測試 | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 缺口 1：私有快取 | 雙主體快取用戶端；一項 `listChanged` 失效處理；MRTR 絕不快取 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 通過 |
| §1, §6.2 | 缺口 2：監聽及復原 | 第 3.19 課，包含兩個已擷取的串流、重新監聽及操作鍵 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 通過 |
| §1, §6.3 | 缺口 3：持久化 Tasks | Python 和 C 的 Tasks 實驗# (2.4.1 Tasks 套件) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 通過 |
| §1, §6.5 | 缺口 4：閘道 | `x-mcp-header` 鏡像、已驗證政策、升級驗證及 W3C 追蹤 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 通過 |
| §1, §6.7 | 缺口 5：遷移閘門 | 第 3.20 課，涵蓋五種語言中的凍結對等端 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 通過 |
| §2 | SDK 遷移卡 | TypeScript、Python、C#、Rust 和 Java 卡；Go/Ruby 參考說明；層級及工具說明 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 第 3.20 課測試套件 | 通過 |
| §2, §4 | C# 2.4.1 | 回歸測試後，固定版本由 2.4.0 移動；已新增 Tasks 套件 | `.csproj` modules 03–05 下的檔案 | NuGet 測試套件 | 通過 |
| §3 | 缺口矩陣列 | 全部 36 列現已標示為 OK，並附有未解決事項說明 | 參閱 [缺口矩陣](#updated-gap-matrix) | 如所列 | 通過 |
| §4 | 3.18 就緒狀態探測 | 探測會等待實際回應；沒有放寬任何斷言 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 執行 | 通過 |
| §4 | Java 和 Rust 一致性 | 僅核心功能的 Java 3.17/3.18 fixture 及 Java 3.20 舊版對等端移植；Rust 3.17 搭配 Discover 選取項目 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 和 Cargo 測試套件 | 通過 |
| §4 | 託管服務注意事項 | Foundry 頁面指出，託管端點的修訂版本未經證明 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 無 (正文) | 完成 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 已淘汰舊導覽標籤，保留 URL；已改寫生命週期句子 | 課程 README | 無 (正文) | 完成 |
| §5 | 即時功能及 sidecar | 「稍後再問」、「有變更時通知我」、「告訴我進度」並列展示，各附一條失敗追蹤 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 通過 |
| §6.4 | URL 模式同意 | 表單與 URL 模式、確切目的地、同意、不預先擷取、結果不明時重試 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 通過 |
| §6.6 | Discover 不等於信任 | Registry、Server Cards、 `server/discover` 及 `tools/list` 作比較；本機 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 通過 |
| §6.8 | 企業選修內容 | 用戶委派、M2M、EMA ID-JAG、三種對象、後備方案 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 通過 |
| §6.9 | 兩個複本 | 不同程序、共用儲存區、回收再用的複本、延遲及追蹤 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 通過；ACA 未驗證 |
| §3 | 工具設計 | 結構化結果及結構描述安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 通過 |
| §3 | Beta 擴充功能 | 以階段標示的比較及一項 Events 選修內容 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 通過 |
| §3, §7 | 符合性閘門 | 固定版本的用戶端及伺服器測試套件；負面控制；串流/身分/在標準伺服器中修正來源 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [閘道](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 個用戶端情境、37 個 fixture 伺服器情境、兩項負面控制及閘道回歸測試 | Fixture 順利通過；課程範例保留 29 項明確限定範圍的基準檢查 |
| §7 後續事項 | 有日期的遠端觀察 | 記錄一次在 7 月遭拒的探索探測，以及一次獨立選擇的舊版連線；該連線協商使用 2025-06-18；沒有憑證或工具呼叫 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 五項 `RemoteObservationTests` 在 25 項遷移測試套件中；只使用本機對等端及保留的框架 | 通過；不宣稱遠端支援 7 月版本 |
| §8 | 涵蓋範圍 | 每個檢查清單項目均已對應 | 參閱 [涵蓋範圍](#coverage-of-the-normative-checklist) | 如所列 | 完成 |
| §0.7 | 貢獻者指引 | 00–12 範圍、有日期的 SDK 表格、取代規則 | [AGENTS.md](../AGENTS.md), [變更記錄](../changelog.md) | 無 (正文) | 完成 |
| §10 | 集合修正 | 裸 `pytest` 在 module 05 中只會執行該模組的測試套件 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 項通過 | 通過 |

## 路線圖的完成定義

| 階段 | 完成定義 | 狀態 |
| --- | --- | --- |
| 目前 | 學習者路徑中沒有通用握手或首次呼叫的宣稱 | 已達成：已重寫 Inspector 和用戶端課程；共用逐字稿會傳送 `tools/list` 第一項 |
| 目前 | 若鍵值跨主體共用，快取測試便會失敗 | 已達成： `test_caching.py` 分區及呼叫方切換測試 |
| 目前 | CI 會列明確切的上游版本、修訂版本及情境；負面 fixture 會令工作失敗 | 已達成： `conformance.yml` 固定版本、修訂版本及需求集； `broken_server.py` 失敗 `sep-2575`. [GitHub Actions 證據](#observed-github-actions) 位於所述修訂版本 |
| 目前 | 已評估 .NET 修補程式 | 已達成：已檢視 2.4.1 並更新固定版本 |
| 下一步 | 已記錄兩條獨立串流 | 已達成：3.19 線路記錄器 |
| 下一步 | 工作可在用戶端重新啟動後繼續；未選擇啟用時不會使用 Tasks | 已達成： `test_tasks.py` |
| 下一步 | 標頭/主體一致性及身分已驗證 | 已達成：閘道測試 |
| 下一步 | 沒有測試需要正式環境憑證 | 已達成：只使用本機簽發者、迴圈連線對等端及凍結資料 |
| 稍後 | 能力矩陣中每個儲存格均附有證據或 UNVERIFIED 原因 | 已達成： [能力矩陣](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 稍後 | 附日期的遠端觀察結果 | 已就公開 Learn 端點達成： [附 UTC 日期的畫面及重現步驟](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 將預期中不支援的 7 月探測與 2025-06-18 目錄分開。Foundry 和互動式主機仍為 UNVERIFIED |
| 稍後 | 發布後重新檢查 Beta 擴充功能及 2027 年 3 月目標 | 按簡介要求，延後至有標記的穩定修訂版本推出後才處理 |

### 已核對的實作驗收項目

Now 階段的伺服器冒煙測試閘門並非 §3 建議的全部內容。後續
工作加入了能識別情境的 SDK 用戶端、全部 32 個必需用戶端
情境、獨立的用戶端 CI 工作，以及保留的結果。
[一致性限制](../.github/conformance/README.md#read-the-results-with-care)
仍會區分完整測試資料覆蓋範圍與標準測試集伺服器，以及
不支援的資訊性情境與必須通過的情境。

先前尚未處理的實作項目已根據其提交及執行證據完成核對
應用程式。按用戶要求，不包括翻譯追蹤
因為翻譯會自動產生。

## 未決決策及預設值

維護者應確認這些預設值。

1. **必需的互通性閘門:** Python 加 TypeScript。標準
   一致性目標是 lesson 3.17 Python 伺服器。
2. **保證支援的擴充功能:** Apps (穩定版) 及 Tasks (Beta 版)。其餘一切均屬
   選修項目。
3. **付費雲端部署:** 屬於可選修項目，並非評核成果。
4. **不保證每個儲存格:** Java 的擴充功能限制、兩項託管服務
   注意事項及缺少的 Go 模組，均已在能力矩陣中說明。
5. **一致性版本固定:** 簡介指定了 v0.1.16，該版本早於 7 月的
   要求集。閘門固定 `0.2.0-alpha.12` 於 `c37eec8` 並採用
   `--requirements 2026-07-28`。請以首個包含 7 月要求集的穩定版本取代它。
   。

### 維護者備註

- TypeScript、C# 及 Rust `Auto` 會退回使用 `initialize` 在 stdio
  `-32010`之後。實驗課程可防止這種降級；這項防護屬於實作練習，並非
  規格規則。尚未提交任何上游問題。
- 某些 lockfile 會顯示內部 npm proxy 的 `resolved` URL。
- Aspire 和 Foundry 範例仍會以遞移方式引入較舊的 MCP 套件。
- `openai==3.61.0` (上游 Dependabot 固定版本) 不在建置機器的
  鏡像中；無法在本機重現模組 05 的 CI 安裝。
- markdownlint (預設規則) 顯示與基準版本相比，沒有新增違規，行長度
  除外 (MD013、現有基準項目，以及) 中的一個 MD034。
  `08-BestPractices/tool-design/README.md`刻意保留這個未加修飾的電郵地址：
  `test_lesson_readme_lists_every_fixture_request` 會檢查 README
  是否逐字包含每個測試資料請求。

## UNVERIFIED 項目

| 項目 | 原因 |
| --- | --- |
| 本機以 Python 3.13.17 執行 Windows 測試 | 本機只提供 3.13.14；已觀察到的 Linux 工作流程則設定為 3.13.17 |
| 公開 npm 和 PyPI 還原 | 還原使用了內部鏡像 |
| 用戶端閘門資訊性情境 | 七個尚未實作的擴充功能/發布後情境保留為不支援，不納入 7 月評分。必需情境則會執行測試 |
| Inspector 2.17.0 | 需要互動式瀏覽器工作階段 |
| APIM 原則 | 未套用；需要付費閘道 |
| ACA 雙副本部署 | 可選的付費選修項目 |
| 真實 Entra 或 Okta、SAML、PKCE 瀏覽器流程 | 按設計只使用本機簽發者 |
| 需要 C 編譯器的本機 Windows Rust 範例 | 本機電腦上沒有編譯器；其範例 CI 工作已在指定修訂版本的 Linux 上通過 |
| 模組 10 AI Toolkit 主機整合 | 其離線範例 CI 工作已通過；但這並未測試真正的 AI Toolkit 主機 |
| Foundry 託管修訂版本及與互動式主機的互通性 | 附日期的遠端觀察只涵蓋公開 Learn 端點及 Python SDK 用戶端；沒有使用租戶端點、真實憑證、Inspector 或 VS Code |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 來自真實對等端 | 測試套件直接使用 SDK；沒有凍結的對等端會傳送這些錯誤，因此使用 stub 傳輸涵蓋這些情況 |
| 超出 `ext-tasks@cc9aaac` | Beta 擴充功能可能會有所變更 |
| TypeScript 或 Rust Tasks；Rust 3.18；非 Python 訂閱 | 不屬於簡介要求的語言範圍 |

## 翻譯後續工作

按用戶要求排除：翻譯會自動產生。
沒有修改任何已翻譯檔案或翻譯設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->