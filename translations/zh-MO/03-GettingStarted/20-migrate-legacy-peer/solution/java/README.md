# Java 中的舊版對端練習

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課程是舊版對端/現代版對端練習的 Java 版本。你
連接官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
至與 [Python 方案](../python/README.md) 相同的凍結對端，
然後根據線路記錄證明實際執行的是哪個協定修訂版本。內容只涵蓋核心功能
Java 沒有擴充練習。

Java SDK 2.2.0 沒有自動回退功能。其現代版用戶端
(`io.modelcontextprotocol.modern.client`) 只使用 2026-07-28，絕不
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
使用 2025 年的修訂版本，並總是以 `initialize`開始。兩者都不會
切換至另一版本。因此，本方案將降級設為明確的
選擇啟用項目，而測試會顯示要求 2026-07-28 的用戶端遇上舊版對端時
會明確失敗，而非靜默地執行 2025-11-25。

請先閱讀 [課程](../../README.md) 及
[Java 遷移指南卡](../../cards/java.md) 。兩者會說明本
測試套件檢查的規則。

## 先決條件

- Temurin JDK 25 (已以 25.0.5.1+2 檢查) 及 Maven 3.9.x (已以
  3.9.11).
- Python 3.10 或更新版本（用於你的 `PATH` ）作檢查 `python`。對端只使用
  Python 標準程式庫，因此無須為它們安裝任何項目。如果你的
  解譯器名稱不同，請設定 `PYTHON` 環境變數，例如
  。 `$env:PYTHON = "python3"`.

專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作為日誌套件，以及 JUnit 6.1.3。

## 執行測試

在此資料夾執行：

```powershell
mvn -B -ntp verify
```

預計 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 及
`BUILD SUCCESS` 大約需時 20 秒。每項測試都會啟動自己的對端程序
並在測試結束時停止。若要執行單一類別，請加入
`-Dtest=SilentDowngradeTest`.

執行過程亦會刻意輸出一些 SDK 日誌行。這些都是預期情況：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對端以 `{}`.
- `Ignoring a malformed message from the server` 及
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  回應探測，分別由現代版及舊版傳輸層觀察到。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 會回報此結束代碼
  ，表示舊版用戶端停止對端時的情況。

## 測試套件的運作方式

測試套件不包括 MCP 伺服器。測試會啟動 Python 對端
，來源為 `../python` 目錄中的 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會傳回 `-32010`。它會以 `initialize` 回應 `-32022`。附有該權杖時，這就是現代版對端。 |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會選擇如何回應 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或保持靜默。 |
| `broken_peer.py` | 不回應或輸出垃圾資料的失效對端。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 回應。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責實驗
的工作：

- `Negotiator` 是連線政策。它會透過 `server/discover`
  由現代版用戶端進行探測，並根據回覆判斷所屬時代。只有在
  為 true 時，才會 `Options.allowLegacy()` 回退至舊版用戶端。
  `Options.strict()` 絕不會回退。
- `RecordingTransport` 及 `RecordingLegacyTransport` 會包裝 SDK 自身的
  傳輸層，並將每則 JSON-RPC 訊息記錄在一個 `WireTrace`.
- `RevisionProof.prove()` 僅根據追蹤記錄判定執行的是哪個修訂版本。
  `requireModern()` 若追蹤記錄未顯示 `SilentDowngrade` ，便會拋出錯誤；追蹤記錄必須顯示
  成功的 `server/discover` ，而且所有後續請求都帶有 `2026-07-28`
  。 `_meta`。可將它用作 CI 防護。
- `Exercise.tryTool()` 及 `tryResources()` 在對端未宣告某項功能或未列出工具時，會傳回 `Outcome`:
  `unsupported` 。
  (不會傳送任何內容), `failed` ；當請求已送出但失敗時，或 `ok`.
- `NegotiationException` 每種政策結果都有一個子類別：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`，以及 `SilentDowngrade`。測試會檢查類型，而不只是檢查
  是否有任何失敗。

### 線路記錄方式

兩個 SDK 用戶端都接受由你建立並傳入的傳輸層。現代版
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會在將請求交給真正的傳輸層之前，記錄每個請求；而
會記錄每則傳回的訊息。 `RecordingLegacyTransport` 會對舊版的
及 `sendMessage()` 方法 `connect()` 執行相同操作。

用戶端傳送的每則訊息都會經過包裝器，因此已完整記錄所有已傳送的
方法。當測試斷言用戶端只傳送了
`server/discover`, `tools/list`及 `tools/call`，便能證明沒有
`initialize` 傳送出去。對端無須配合。

## 各項測試的證明內容

測試名稱以 `Class.method`表示。每個類別都對應 Python 類別
於 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ，其名稱以
`Tests` 而非 `Test`結尾。例如， `StdioCompatibilityTest` 對應
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 對現代版對端而言，嚴格用戶端會協商 `2026-07-28`。用戶端只會傳送 `server/discover`, `tools/list`, `tools/call`，因此不會傳送 `initialize`. `structuredContent` 符合 `outputSchema`，且 `requireModern()` 通過。 | 雙時代用戶端 "<strong>應</strong> 先使用 `server/discover` 探測，然後才傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 一個 `-32022` 列出 `2026-07-28` 的 `server/discover` 會令 SDK 重試一次。即使允許使用舊版，結果仍是現代版，不會回退。使用存根傳輸層。 | 「用戶端 <strong>應</strong> 從 `supported` 清單中選擇共同支援的版本，並重試請求」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 一個 `-32022` 只列出 `2099-01-01` 的 `NoMutualVersion`會拋出錯誤，即使允許使用舊版亦然。使用存根。 | 版本控制：「如果不存在相容版本，或向使用者顯示錯誤」；stdio：「不應 <strong>回退至</strong> ，並 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` 拋出錯誤 `-32021` 。使用存根。 `ModernPeer`」 | 「可識別的現代 JSON-RPC 錯誤……可識別現代伺服器」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，而且 `{}` 都會回退至 `initialize` ，當 `2025-11-25` 允許使用舊版時。追蹤記錄為 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`，而且 `requireModern()` 會將它判定為 `legacy`. | 「回退 <strong>不得</strong> 以某個特定錯誤代碼為依據」 (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 在 1 秒探測逾時內沒有回覆時，若允許便會回退。嚴格用戶端會拋出 `DowngradeRefused` (「在 1 秒內未收到伺服器/探索的回覆」) 代替。 | 「在合理的逾時時間內沒有回應：伺服器是舊版」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 靜默或輸出垃圾資料的對端會在 7 秒內令 `PeerUnavailable` 拋出錯誤，即使已回退亦然。追蹤記錄仍然是 `unproven`. | 實踐：為每次等待設定上限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 嚴格用戶端對 `legacy_peer` (`-32601` 及 `-32000`) 會拋出錯誤 `DowngradeRefused` ，並顯示訊息「伺服器/探索失敗，錯誤碼為 -32601 (找不到方法)」。對端可能是 2025-11-25 伺服器，但此用戶端要求 2026-07-28，且不會回退至 initialize。」只有 `server/discover` 傳送出去。 | 現代用戶端對舊版伺服器：「使用 stdio 時，用戶端 <strong>應</strong> 先傳送 `server/discover` ，以確保確定性地失敗；然後用戶端會向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 未經探測的基本現代用戶端會傳送 `tools/call` 至 `legacy_peer`。對端會按 2025 規則執行此操作，而 SDK 會毫無錯誤地傳回預測。只有 `requireModern()` 會注意到：「追蹤記錄顯示未獲證明：請求獲得回應，但握手或探索均未成功。」 | 「探測仍然是 <strong>建議做法</strong>: 部分舊版伺服器……會按舊版語義處理時代含糊不清的方法 (，例如 `tools/call`) 」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的舊版用戶端會傳送 `initialize` 及 `notifications/initialized` ，並收到 `2025-11-25`。只有選擇該套件才會使用 2025 版本。 `requireModern()` 仍會將追蹤記錄判定為 `legacy`. | 實踐：讓降級成為明確選擇 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 同時 `server/discover` 及 `initialize` 成功的追蹤記錄可證明 `conflict`，而且 `requireModern()` 會拒絕它。 | 實踐：實驗室的追蹤記錄防護 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 探測時的 (`--guard-discover`) 會拋出錯誤 `PermissionDenied`，即使允許使用舊版亦然。 | 實驗室刻意沒有完全按規格字面執行；請參閱 [決定何時回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 沒有該權杖時，所屬時代仍維持現代版，而 `get_forecast` 是 `failed` ，並顯示「JSON-RPC 錯誤 -32010：權限遭拒：請設定 WEATHER_TOKEN". `requireModern()` 仍會通過。 | 實踐：修正憑證，絕不降級 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探測時的 HTTP 401 和 403 會令 `PermissionDenied`拋出錯誤，而只有 `server/discover` 傳送出去。SDK 的 `McpHttpStatusException` 會保留 `WWW-Authenticate` 質詢 (`resource_metadata=` 或 `insufficient_scope`). | 實踐：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空的 400 會令嚴格用戶端拋出例外 `DowngradeRefused`。允許使用舊版時，舊版 HTTP 用戶端會在同一個 URL 回退，而 `get_forecast` 完全不需要任何憑證。這就是回退功能預設不啟用的原因。 | 「在 `400 Bad Request`時，用戶端 <strong>應該</strong> 先檢查回應本文，再進行回退」；「如果本文為空，或不是可識別的現代 JSON-RPC 錯誤，則回退至 `initialize`" ([可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效 `structuredContent` 在 `ok` 兩個時代均適用。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`時，現代用戶端會原樣傳回未經檢查的錯誤內容，因此 `Exercise` 會驗證內容，並回報 `failed` (「無效的結構化內容：……」)。舊版用戶端會自行拒絕該內容 (「工具呼叫結果驗證失敗」)。錯誤內容已傳到線上，因此工具確實執行了。 | 「用戶端 <strong>應該</strong> 根據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩個時代中， `resources` 和 `get_alerts` 工具都會 `unsupported`。連線後，唯一送出的要求是 `tools/list`不會送出 `resources/list` 也不會送出 `tools/call` 。 | 實務提示：不支援和失敗需要不同的修正方法；請參閱 [不支援不代表失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | 在 `../python/traces`: `before` 中，Java 追蹤記錄保護機制對測試記錄的判斷與 Python 相同 `legacy` 於 `2025-11-25`, `after` 成功 `requireModern()` 且沒有 `initialize`，而 `fallback` 則在 `legacy` 次 `-32601` 探測回覆之後。 | 實務提示：使用同一份測試記錄檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 的測試，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端絕不會傳送 `initialize`，而且
  你無法更改其版本清單：該 `protocolVersions()` 建構器方法
  是套件私有的 (`McpClient.java` L165)，而清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則一律會傳送 `initialize`。若要
  同時支援兩個時代，你的程式碼必須選擇用戶端，正如 `Negotiator` 所做。
- **不會自動探測.** 現代用戶端只會在你呼叫 `server/discover` 時執行
  時才會呼叫 `discover()`。若沒有呼叫，向舊版對等端發出的呼叫可能會
  悄然成功，正如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少的 `resultType` 會被視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受它。
  [第 18 課 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  也說明了同一個差異。
- **一個 `{}` 回覆會解碼為 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆中的
  `supportedVersions`，因此 `{}` 會被視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自己的
  `structuredContent` 進行驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 當你啟用
  `enableCallToolSchemaCaching(true)`時，它會接着拋出
  `IllegalArgumentException` (「工具呼叫結果驗證失敗」)。啟用
  快取時，它也會在 `tools/list` 內傳送 `initialize()`，這就是
  回退追蹤記錄以……結尾的原因 `tools/list`.
- **`-32022` 只會重試一次** 並採用用戶端版本清單中首個
  包含該錯誤的 `supported` 版本。否則用戶端會拋出
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式出現 `McpException`.
- **HTTP 錯誤會保留詳細資料.** `McpHttpStatusException` 包含
  `statusCode()`, `headers()`，以及 `body()`，因此你可以讀取
  `WWW-Authenticate` 質詢並啟動驗證流程。
- **現代 stdio 傳輸會丟棄非 JSON-RPC 的行**, 因此
  有問題的對等端看起來就像沒有回應：探測會以……結尾
  `McpTimeoutException`.
- **stdio 回退會重新啟動對等端.** 兩個用戶端不會共用
  傳輸，因此舊版用戶端會啟動新的程序。使用 HTTP 時，它會
  重用 URL。

## 預期不支援的功能

以下功能是 Java SDK 2.2.0 不提供的。測試會將它們視為
預期情況，而非失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中都沒有對應功能；
  相關證據見於 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中沒有
  對應功能：沒有可自動降級的模式。
- **在現代用戶端上選擇協定版本.**
- **在現代用戶端上驗證輸出結構描述.** `Exercise` 會執行這項驗證。
- **拒絕缺少的 `resultType`.** 解碼後的結果不會指出
  該欄位是否缺少，因此追蹤記錄保護機制是唯一的檢查方法。
- **擴充功能，包括 Tasks.** 請參閱
  [卡片](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，即官方 Java SDK，見於
的 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而 LangChain4j 範例亦不能證明符合 2026-07-28 的規範。
Spring AI 2.1.0 建基於官方 SDK，但除非你設定
，否則仍會使用舊版協定；請參閱 `protocol: MODERN`的
[卡片](../../cards/java.md#choose-the-library).

## 未經驗證

- **範例 CI.** 此資料夾已登記在 `.github/samples.json`，而且
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  目前尚未在 GitHub Actions 中執行。Maven 工作需要在
  執行器上安裝 Python，才能啟動對等端。
- **macOS 和 Linux.** 目前只在 Windows 上執行過。對等端和逾時設定不
  受作業系統影響，但記錄行可能有所不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`，以及 `-32021` 來自真實對等端的.** 沒有凍結的對等端會傳送
  這些內容，因此這些測試使用 stub 傳輸。
- **HTTP 5xx、405、3xx 和 HTTP 逾時.** `Negotiator` 會將它們視為
  服務中斷 (`PeerUnavailable`)，但沒有凍結的對等端會傳送這些內容，因此沒有測試
  涵蓋這些情況。
- **追蹤記錄中的垃圾行.** 現代 stdio 傳輸會將它丟棄
  在 `RecordingTransport` 看到它之前，因此追蹤記錄無法顯示它。
- **`modern_peer.py`.** 它需要 Python SDK。此測試套件使用
  標準程式庫 `auth_error_peer.py` 作為現代對等端，並以 token 作驗證，因此
  你無需為 Python 安裝任何東西。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 登記資料，並
  `test_fresh_captures_match_the_committed_traces` 使用 Python SDK 重新記錄測試記錄
  。此測試套件只測試用戶端，兩者都沒有。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->