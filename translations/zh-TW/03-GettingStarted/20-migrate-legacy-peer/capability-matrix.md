# 能力矩陣：各語言可驗證的項目

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本頁顯示哪些 MCP `2026-07-28` 行為是本課程在各種
語言中驗證的，以及驗證方式。每個儲存格屬於以下其中一種：

- <strong>已測試</strong>: 範例 CI 中的測試會執行此行為，並以
  正確原因失敗。儲存格會列出測試名稱。
- <strong>預期不支援</strong>: 固定版本的 SDK 未提供此功能。這是
  已知限制，並非失敗。
- <strong>尚未實作</strong>: 課程中沒有這組組合的範例。儲存格會說明
  原因。
- <strong>未驗證</strong>: 有範例或程式碼片段，但此存放庫中沒有測試會
  執行此行為。儲存格會說明原因。

Go 僅供參考。本課程沒有 Go 課程，因此不會
評估任何 Go 儲存格。請參閱 [Go 和 Ruby 參考說明](cards/reference-go-ruby.md).

最後於 2026-12-05 依據 [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0、TypeScript 2.4.0 搭配 Node adapter 2.1.2、C# 2.4.1、Java
2.2.0，以及 Rust `rmcp` 3.12.1。所有「已測試」的儲存格均已通過本機範例 CI
於 2026-12-04 和 2026-12-05 執行的測試。

> [!IMPORTANT]
> 此矩陣並未承諾涵蓋每個儲存格。Java 2.2.0 的現代 API 不支援 Tasks，
> 兩個代管的 Foundry 端點不會證明線路版本，而
> 本課程沒有 Go 模組。僅應依據已標記的穩定
> MCP 修訂版本重新校準此頁面。

## 核心通訊協定

| 行為 | Python | TypeScript | C# | Java | Rust | Go (參考) |
| --- | --- | --- | --- | --- | --- | --- |
| 共用的九步驟線路逐字稿：探索、 `_meta`, `-32022`, `tools/list` 作為第一個現代請求，身分識別為選用 | 已測試： [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) 針對 `solution/python` | 已測試： `npm test` 執行 `test_transcript.py` 針對 `solution/typescript` | 已測試： `test_transcript.py` 針對 `solution/dotnet` | 已測試： `test_transcript.py` 針對 `solution/java` | 已測試： `test_transcript.py` 針對 `solution/rust` | 僅供參考 |
| 在複本間將無狀態控制代碼繫結至呼叫者 (M1) | 已測試： [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 已測試：使用相同指令碼透過 `npm test` | 已測試：使用相同指令碼對照 `solution/dotnet` | 已測試： `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | 已測試： `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 僅供參考 |
| stdio 上逐個請求進行版本檢查 (M2) | 已測試： `17 test_protocol.py` | 已測試，並附有標示的替代方案：SDK 2.4.0 `serveStdio` 只會檢查第一個請求。請參閱 [TypeScript 說明卡](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | 已測試： `17 test_protocol.py` | 已測試： `17 test_protocol.py` | 已測試： `17 test_protocol.py` | 僅供參考 |
| SDK 用戶端固定指定修訂版本 (`ProtocolVersion`、可為 null 的結構化輸出、附註內容) | 已測試： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | 已測試： [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | 已測試： [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 未驗證：Java 說明卡展示現代用戶端，但只有伺服器和 URL 用戶端有測試 | 已測試： `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 僅供參考 |
| 舊版對等端回退、靜默降級防護、不支援與失敗的區別 (第 3.20 課) | 已測試： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)，包含 25 項測試，其中包括已註明日期的遠端證據檢查 | 已測試： [`solution/typescript`](solution/typescript/README.md), 30 `node --test` 個案例，包括絕不會觸發降級的權限錯誤，以及錯誤的 `structuredContent` | 已測試： [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`，7 項檢查；SDK 在 stdio `-32010` 探測錯誤時會回退，因此實驗室包裝函式會拒絕 | 已測試： [`solution/java`](solution/java/README.md)，SDK 2.2.0 現代 API 的 19 項 JUnit 測試；沒有自動回退，因此降級須明確選擇，嚴格模式用戶端會清楚報錯 | 已測試： [`solution/rust`](solution/rust/README.md), 13 `cargo test` 個案例； `Discover` 拒絕 `-32010`, `Auto` 回退 | 僅供參考 |
| 上游一致性， `0.2.0-alpha.12` 於 `c37eec8` | 已測試：針對兩種角色的 32 個必要 SDK 用戶端情境與負向控制，位於 [`conformance.yml`](../../../../.github/workflows/conformance.yml)。參考測試資料通過了 37 項/項必要伺服器情境，且未設定基準；這不代表認證了標準 basket 伺服器，該伺服器仍保留 29 項標記為 `not implemented in lesson scope`. [其中一個用戶端測試架構模擬物明確採用舊版](../../.github/conformance/README.md#sdk-client-and-negative-client) | 尚未實作：刻意只指定一種標準語言 | 尚未實作：刻意只指定一種標準語言 | 尚未實作：刻意只指定一種標準語言 | 尚未實作：刻意只指定一種標準語言 | 僅供參考 |

## 互動模式

| 行為 | Python | TypeScript | C# | Java | Rust | Go (參考) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`、新的請求 ID、不透明的繫結狀態 (M7) | 已測試： [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | 已測試： `npm test` 執行 `18 test_protocol.py` | 已測試： `18 test_protocol.py` 針對 `solution/dotnet` | 尚未實作：Java 3.18 範例僅是 URL 模式用戶端 | 尚未實作：沒有 Rust 3.18 範例； [Rust 說明卡](cards/rust.md) 列出可識別 MRTR 的回應類型 | 僅供參考 |
| 未知 `resultType` 遭拒；缺少表示僅對較早版本的對等端視為完整 (M8) | 已測試： [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 尚未實作 | 尚未實作 | 已測試： [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 改寫一個 `resultType` | 尚未實作 | 僅供參考 |
| URL 模式的引導：精確目的地、同意、不預先擷取、針對結果重試 (m11) | 已測試： [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 尚未實作 | 尚未實作 | 已測試 (用戶端一致性): `UrlClientTest` 與 `parity_check.py` | 尚未實作 | 僅供參考 |
| `subscriptions/listen`：確認、篩選、重新訂閱、不重播；在呼叫串流上提供進度 (M4、M9) | 已測試： [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 尚未實作：需求簡述指定 TS 或 Python | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| 跨授權情境的私有快取； `listChanged` 僅失效一次 (m5) | 已測試： [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | 已測試： [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |

## 擴充功能

| 行為 | Python | TypeScript | C# | Java | Rust | Go (參考) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (穩定) 並提供文字備援 | 尚未實作 | 已測試： [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| Tasks (Beta)：選擇加入、輪詢、 `tasks/update`、取消、呼叫者繫結、重新啟動 (M6) | 已測試： [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 尚未實作 | 已測試： [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) 使用 `ModelContextProtocol.Extensions.Tasks` | 預期不支援：Java SDK 2.2.0 的現代 API 不支援 Tasks | 尚未實作 | 僅供參考 |
| 有無擴充功能時的擴充功能協商 (m1) | 已測試： `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 尚未實作 | 已測試： `SelfTest.cs` | 預期不支援：沒有 Java 擴充功能測試 | 尚未實作 | 僅供參考 |
| 事件 (Beta) 選擇性 | 已測試： `test_events.py` | 尚未實作 | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| 企業管理式授權與用戶端憑證 (穩定) | 已測試： [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已測試： [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)，僅涵蓋核心契約 | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |

## 傳輸、閘道與授權

| 行為 | Python | TypeScript | C# | Java | Rust | Go (參考) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 符合本文； `400` 使用 `-32020` (m4) | 已測試： [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | 已測試： [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| 投影標頭絕不授權；範圍拒絕與提升驗證 | 已測試： `test_gateway.py` | 已測試： `gateway.test.ts` | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| 跨越跳躍的 W3C trace context (m2) | 已測試： `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已測試： `gateway.test.ts` | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| RFC 9207 `iss` 在要求權杖前檢查 (m7) | 已測試： `test_gateway.py` 提升驗證測試； `test_enterprise_auth.py` | 已測試： [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |
| 優先使用 CIMD，DCR 作為相容性回退 (D4、m8) | 已測試： `test_enterprise_auth.py` 註冊測試 | 已測試： [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 尚未實作 | 尚未實作 | 尚未實作 | 僅供參考 |

## 遠端觀察結果

於 **2026-12-05 01:47 UTC**, Python `mcp==2.3.0` 觀察到公開的 Microsoft
Learn 端點。 [有日期的擷取資料與重現步驟](remote-observations/README.md)
可區分現代探測失敗與明確選取的舊版連線。

| 遠端行為 | 證據與狀態 |
| --- | --- |
| 七月 `server/discover` | 觀察到不支援：HTTP 200 回應包含 `-32601`。嚴格模式用戶端拒絕降級；尚未確認七月支援。 |
| 舊版初始化與目錄清單 | 觀察結果：另一個獨立連線協商出 **2025-06-18** 並列出三個公開工具。未呼叫任何工具。 |
| 授權、訂閱、擴充功能與工具執行 | 未驗證：僅有中繼資料；未測試所宣告的功能。 |
| Foundry Toolbox 代管端點 | 未驗證：未使用專案端點或憑證。 [3.16](../16-foundry-toolbox/README.md) 與 [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) 仍有其限制；這些用戶端在 CI 中使用本機測試資料。 |
| Inspector、VS Code 與其他互動式主機 | 此觀察未驗證這些主機：它使用的是 Python SDK 用戶端，而非那些主機。 |

本機 `RemoteObservationTests` 會在不連線的情況下檢查這些擷取資料
Microsoft Learn，包括一項否定斷言；兩者都無法證明七月的
支援情況。託管端點可能會獨立於其 SDK 或這些
快照而變更；請勿將觀察結果提升為協定保證。

## 如何更新此頁面

1. 只有在有一項範例 CI 會執行的測試，或已明確註明
   未驗證原因時，才新增或變更儲存格。
2. 記錄日期以及你檢查過的 SDK 固定版本。
3. 如果某個 SDK 新增了一項原本標示為 <strong>預期不支援</strong>, 請變更該儲存格
   但僅限測試通過後。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->