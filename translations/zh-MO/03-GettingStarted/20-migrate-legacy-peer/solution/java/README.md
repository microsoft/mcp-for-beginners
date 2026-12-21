# Java 舊版對等端練習

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是課程中舊版對等端/／新版對等端練習的 Java 版本。你
連接官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
至與 [Python 解決方案](../python/README.md) 相同的固定對等端，
然後從通訊內容證明實際執行的是哪個通訊協定修訂版本。本課程只涵蓋核心功能
。Java 沒有擴充練習。

Java SDK 2.2.0 不會自動回退。其現代用戶端
(`io.modelcontextprotocol.modern.client`) 只支援 2026-07-28，且從不
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
支援 2025 年的修訂版本，並總是以 `initialize`開始。兩者都不會
切換至另一版本。因此，此解決方案會將降級明確設定為
選擇性操作；測試也會顯示，要求使用 2026-07-28 的用戶端遇到舊版對等端時，
會明確失敗，而不是悄悄地以 2025-11-25 執行。

請先閱讀 [課程](../../README.md) 及
[Java 遷移指南](../../cards/java.md) 。它們會說明本測試套件
所檢查的規則。

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 核對) 及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更新版本，安裝於你的 `PATH` 環境中 `python`。對等端只使用
  Python 標準程式庫，因此無須為它們安裝任何內容。如果你的
  直譯器名稱不同，請設定 `PYTHON` 環境變數，例如
  。 `$env:PYTHON = "python3"`.

專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作為日誌工具，以及 JUnit 6.1.3。

## 執行測試

在此資料夾中執行：

```powershell
mvn -B -ntp verify
```

預計會看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 及
`BUILD SUCCESS` ，整個過程約需 20 秒。每項測試都會啟動自己的對等端程序
，並在測試結束時將其停止。若要執行單一類別，請加入
`-Dtest=SilentDowngradeTest`.

執行時也會刻意輸出一些 SDK 日誌行。以下輸出均屬預期：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對等端以 `{}`.
- `Ignoring a malformed message from the server` 回應探測，並
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  呈現垃圾資料的對等端，分別由現代傳輸及舊版傳輸觀察到。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在舊版用戶端停止對等端時會回報此結束代碼
  。

## 測試套件的運作方式

此測試套件不包含 MCP 伺服器。測試會啟動 Python 對等端
，來源為 `../python` 中的 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則便會回傳 `-32010`。它會以 `initialize` 作答，並附上 `-32022`。提供權杖時，它就是現代對等端。 |
| `legacy_peer.py` | 固定的 2025-11-25 stdio 伺服器。 `--discover-error` 會選擇如何回應 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，亦可能保持沉默。 |
| `broken_peer.py` | 失效的對等端，會保持沉默或寫入垃圾資料。 |
| `http_peer.py` | 固定的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回應 400、401 或 403。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責完成
實驗的工作：

- `Negotiator` 是連線政策。它會透過 `server/discover`
  現代用戶端進行探測，並根據回覆判斷所用時代。只有在
  為 true 時，才會 `Options.allowLegacy()` 回退至舊版用戶端。
  `Options.strict()` 絕不會回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 包裝 SDK 本身的
  傳輸，並在同一個 `WireTrace`.
- `RevisionProof.prove()` 中記錄每一則 JSON-RPC 訊息。它只根據追蹤記錄
  `requireModern()` 判斷實際執行的是哪個修訂版本。若 `SilentDowngrade` 追蹤記錄沒有顯示一次
  成功的 `server/discover` ，以及之後每個請求都帶有 `2026-07-28`
  ，便會 `_meta`拋出例外。可將它用作 CI 防護。
- `Exercise.tryTool()` 和 `tryResources()` 會在對等端未宣告某項功能或未列出某個工具時，回傳 `Outcome`:
  `unsupported` ；若請求已送出但執行失敗，則
  (不會傳送任何內容), `failed` ； `ok`.
- `NegotiationException` 會為政策的每種結果各提供一個子類別：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`，以及 `SilentDowngrade`。測試會檢查類型，而不只是檢查
  是否有任何失敗。

### 如何記錄通訊內容

兩個 SDK 用戶端都會接收你建構並傳入的傳輸。現代用戶端
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會在將請求交給實際傳輸之前記錄每個請求，並
記錄每一則回覆訊息。 `RecordingLegacyTransport` 對舊版用戶端的
及 `sendMessage()` 方法也會 `connect()` 執行相同操作。

用戶端傳送的每則訊息都會經過包裝器，因此已傳送
方法的清單完整無缺。測試若斷言用戶端只傳送了
`server/discover`, `tools/list`和 `tools/call`，便可證明沒有發出
`initialize` 。無須對等端配合。

## 每項測試的證明內容

測試名稱以 `Class.method`顯示。每個類別都對應 Python 中名稱以
開頭的類別， [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 而該類別名稱以
`Tests` 而非 `Test`結尾。例如， `StdioCompatibilityTest` 對應
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 所證明的內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 面對現代對等端時，嚴格用戶端會協商 `2026-07-28`。用戶端只會傳送 `server/discover`, `tools/list`, `tools/call`，因此沒有 `initialize`. `structuredContent` 符合 `outputSchema`，而且 `requireModern()` 通過。 | 雙時代用戶端 "<strong>應該</strong> 先以 `server/discover` 進行探測，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 某個 `-32022` 列出 `2026-07-28` 的 `server/discover` 會令 SDK 重試一次。結果是現代版本，不會回退，即使允許使用舊版也一樣。使用存根傳輸。 | 「用戶端 <strong>應該</strong> 從 `supported` 清單中選擇互相支援的版本，並重試請求」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 某個 `-32022` 只列出 `2099-01-01` 的 `NoMutualVersion`會拋出例外，即使允許使用舊版也一樣。使用存根。 | 版本管理：「如果不存在相容版本，則向用戶顯示錯誤」；stdio：「不要 <strong>回退</strong> 至 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ，而是 `-32021` 拋出 `ModernPeer`例外」。使用存根。 | 「可識別的現代 JSON-RPC 錯誤……表示伺服器是現代伺服器」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，而且 `{}` 全部都會回退至 `initialize` ，前提是允許使用舊版。追蹤記錄會 `2025-11-25` 顯示這些內容，且 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`會拒絕它，理由是 `requireModern()` 。 `legacy`. | 「回退 <strong>不得</strong> 以某一個特定錯誤代碼為依據」 (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 若在 1 秒探測逾時內沒有收到回覆，且允許使用舊版，便會回退。嚴格用戶端則會拋出 `DowngradeRefused` (「伺服器/探索) 在 1 秒內沒有回覆」例外。 | 「在合理的逾時時間內沒有回應：伺服器是舊版」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 若對等端保持沉默或傳送垃圾資料， `PeerUnavailable` 即使已回退，也會在 7 秒內拋出例外。追蹤記錄仍會保持 `unproven`. | 實踐守則：為每次等待設定時限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 嚴格用戶端連接至 `legacy_peer` (`-32601` 和 `-32000`) 時，會 `DowngradeRefused` 拋出例外，訊息為「伺服器/探索失敗，錯誤代碼為 -32601 (找不到方法)」。對等端可能是 2025-11-25 伺服器，但此用戶端要求使用 2026-07-28，且不會回退至 initialize。」只有 `server/discover` 會被送出。 | 現代用戶端連接至舊版伺服器：「對於 stdio，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保失敗結果明確；然後用戶端會向使用者顯示可採取行動的錯誤」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 不進行探測的純現代用戶端會傳送 `tools/call` 至 `legacy_peer`。對等端會依照 2025 規則執行它，而 SDK 會在沒有錯誤的情況下回傳預測結果。只有 `requireModern()` 會發現：「追蹤記錄顯示狀態未獲證明：請求已有回覆，但握手或探索均未成功。」 | 「進行探測仍然是 <strong>建議做法</strong>: 某些舊版伺服器……會依照舊版語義處理時代含糊不明的方法， (例如 `tools/call`) 」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的舊版用戶端會傳送 `initialize` 和 `notifications/initialized` ，並取得 `2025-11-25`。只有選用該套件，才能使用 2025 版本。 `requireModern()` 仍會將追蹤記錄判定為 `legacy`. | 實踐守則：讓降級成為明確的選擇 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 若追蹤記錄顯示 `server/discover` 和 `initialize` 均成功，便可證明 `conflict`，而 `requireModern()` 會拒絕該記錄。 | 實踐守則：實驗的追蹤記錄防護 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 在探測時遇到 (`--guard-discover`) 便會拋出例外， `PermissionDenied`即使允許使用舊版也一樣。 | 實驗刻意偏離規格原文的做法；請參閱 [決定何時回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 若未提供權杖，時代會維持為現代，而 `get_forecast` 則 `failed` 顯示「JSON-RPC 錯誤 -32010：權限被拒絕：請設定 WEATHER_TOKEN". `requireModern()` 仍會通過。 | 實踐守則：修正憑證，絕不降級 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探測時遇到 HTTP 401 和 403，會拋出 `PermissionDenied`，而且只有 `server/discover` 會被送出。SDK 的 `McpHttpStatusException` 會保留 `WWW-Authenticate` 挑戰 (`resource_metadata=` 或 `insufficient_scope`). | 實踐守則：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本管理 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空白的 400 會令嚴格模式用戶端擲出例外 `DowngradeRefused`。允許舊版時，舊版 HTTP 用戶端會在相同 URL 回退，而 `get_forecast` 完全不需要任何憑證也能正常運作。這就是回退採用選擇性啟用的原因。 | 「在 `400 Bad Request`，用戶端 <strong>應</strong> 在回退之前檢查回應本文」；「如果本文為空或不是可識別的現代 JSON-RPC 錯誤，則回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效的 `structuredContent` 在兩個時代中都是 `ok` 都有效。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`，現代用戶端會不經檢查便傳回錯誤內容，因此 `Exercise` 會驗證該內容並報告 `failed` (「結構化內容無效：……」)。舊版用戶端會自行拒絕它 (「工具呼叫結果驗證失敗」)。錯誤內容確實已透過網絡傳送，因此工具有執行。 | 「用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩個時代中， `resources` 和 `get_alerts` 工具都 `unsupported`。連線後，唯一送出的請求是 `tools/list`；既沒有 `resources/list` ，也沒有 `tools/call` 送出。 | 實務提示：不支援和失敗需要不同的修正方法；請參閱 [不支援並非失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java 軌跡防護機制在中的記錄上與 Python 的一致 `../python/traces`: `before` 是 `legacy` 位於 `2025-11-25`, `after` 通過 `requireModern()` 沒有 `initialize`而 `fallback` 是 `legacy` 位於一個 `-32601` 探測回覆之後。 | 實務提示：以同一份記錄檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 的測試執行，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端永遠不會傳送 `initialize`，而
  你無法更改其版本清單： `protocolVersions()` 建置器方法
  是套件私有的 (`McpClient.java` L165)，而清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則總會傳送 `initialize`。若要
  同時支援兩個時代，你的程式碼會自行選擇用戶端， `Negotiator` 亦會這樣做。
- **不會自動探測.** 現代用戶端只會呼叫 `server/discover` 僅當
  你呼叫 `discover()`時才會呼叫。若不呼叫，對舊版對等端的呼叫可能會成功
  而不會有任何提示，如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少的 `resultType` 會視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受它。
  [第 18 課 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  描述了相同的缺口。
- **一個 `{}` 回覆會解碼為 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆是否包含
  `supportedVersions`，因此 `{}` 會視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自身的
  `structuredContent` 進行驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 當你啟用
  `enableCallToolSchemaCaching(true)`時，然後會擲出
  `IllegalArgumentException` (「工具呼叫結果驗證失敗」)。啟用
  快取時，它亦會在 `tools/list` 內傳送 `initialize()`，這就是為何
  回退軌跡會以 `tools/list`.
- **`-32022` 會重試一次** 用戶端版本清單中首個
  錯誤的 `supported` 所包含的版本。否則，用戶端會擲出
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式傳入 `McpException`.
- **HTTP 錯誤會保留詳細資料.** `McpHttpStatusException` 具有
  `statusCode()`, `headers()`，以及 `body()`，因此你可以讀取
  `WWW-Authenticate` 挑戰並開始驗證流程。
- **現代 stdio 傳輸會捨棄非 JSON-RPC 的行**, 因此
  垃圾資料對等端看起來就像沒有回應：探測會以
  `McpTimeoutException`.
- **stdio 回退會重新啟動對等端.** 兩個用戶端不會共用
  傳輸，因此舊版用戶端會啟動新的程序。透過 HTTP 時，它會
  重用 URL。

## 預期不支援的功能

以下是 Java SDK 2.2.0 不提供的功能。測試會將它們視為
預期情況，而非失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中沒有對應功能；
  證據見 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中沒有
  對應功能：沒有自動降級模式。
- **在現代用戶端上選擇協定版本.**
- **在現代用戶端上驗證輸出結構描述.** `Exercise` 會執行此操作。
- **拒絕缺少的 `resultType`.** 解碼後的結果不會顯示
  欄位是否缺失，因此軌跡防護機制是唯一的檢查。
- **擴充功能，包括 Tasks.** 請參閱
  [卡片](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，即
上的官方 Java SDK [SDK 清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而 LangChain4j 範例亦不代表符合 2026-07-28 的規範
Spring AI 2.1.0 建基於官方 SDK，但仍使用舊版協定，除非你設定
；請參閱 `protocol: MODERN`卡片
[卡片](../../cards/java.md#choose-the-library).

## 未經驗證

- **範例 CI.** 此資料夾已在 `.github/samples.json`中登記，而
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  尚未在 GitHub Actions 中執行。Maven 工作需要 runner 上有 Python，
  才能啟動對等端。
- **macOS 和 Linux.** 只在 Windows 上執行過。對等端和逾時設定並不
  依賴作業系統，但記錄行可能有所不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`，以及 `-32021` 來自真實對等端.** 沒有凍結的對等端會傳送
  它們，因此這些測試使用 stub 傳輸。
- **HTTP 5xx、405、3xx 和 HTTP 逾時.** `Negotiator` 會將它們視為
  服務中斷 (`PeerUnavailable`)，但沒有凍結的對等端會傳送它們，因此沒有測試
  涵蓋這些情況。
- **軌跡中的垃圾資料行.** 現代 stdio 傳輸會將其捨棄
  在 `RecordingTransport` 看見它之前，因此軌跡無法顯示它。
- **`modern_peer.py`.** 需要 Python SDK。此測試套件使用
  標準程式庫 `auth_error_peer.py` ，並以 token 作為現代對等端，因此
  你無需為 Python 安裝任何東西。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 註冊情況，並
  `test_fresh_captures_match_the_committed_traces` 使用 Python SDK 重新錄製記錄
  。此測試套件僅測試用戶端，兩者皆不包含。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->