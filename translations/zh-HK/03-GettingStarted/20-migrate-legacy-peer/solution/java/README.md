# Java 中的舊對等端練習

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程中舊對等端/現代對等端練習的 Java 版本。你會
將官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
連接至與 [Python solution](../python/README.md) 相同的凍結對等端，
然後從線路資料證明實際執行的是哪個協定修訂版本。內容只涵蓋核心功能
不包括 Java 的擴充練習。

Java SDK 2.2.0 不會自動回退。其現代用戶端
(`io.modelcontextprotocol.modern.client`) 只會使用 2026-07-28 通訊，而且絕不會
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
使用 2025 年修訂版本通訊，並一律以 `initialize`開始。兩者都不會
切換至另一個。因此，此解決方案會將降級設為明確的
選擇加入選項，而測試會顯示需要 2026-07-28 的用戶端
遇到舊對等端時會明確失敗，而非悄悄以 2025-11-25 執行。

請先閱讀 [課程](../../README.md) 及
[Java migration card](../../cards/java.md) 。兩者會說明本
測試套件所檢查的規則。

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 測試) 及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更新版本，安裝於你的 `PATH` 作為 `python`。對等端只會使用
  Python 標準程式庫，因此你毋須為它們安裝任何東西。如果你的
  解譯器名稱不同，請設定 `PYTHON` 環境變數，例如
  以下例子 `$env:PYTHON = "python3"`.

專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作記錄用途，以及 JUnit 6.1.3。

## 執行測試

在此資料夾中執行：

```powershell
mvn -B -ntp verify
```

預期會看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS` ，大約需時 20 秒。每項測試都會啟動自己的對等端程序
並在測試結束時將其停止。若要執行單一類別，請加入
`-Dtest=SilentDowngradeTest`.

執行時亦會刻意輸出一些 SDK 記錄行。這些都是預期之內：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對等端以 `{}`.
- `Ignoring a malformed message from the server` 回應探測，並且
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  垃圾對等端的情況，分別由現代傳輸和舊版傳輸觀察到。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在舊版用戶端停止對等端時會回報此結束代碼
  。

## 測試套件的運作方式

測試套件不包含 MCP 伺服器。測試會啟動 Python 對等端
，來源是 `../python` ，並使用 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 必須包含 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 作出回應 `-32022`。提供權杖後，它就是現代對等端。 |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會選擇如何回應 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或者保持靜默。 |
| `broken_peer.py` | 不回應或輸出垃圾內容的失效對等端。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 `server/discover` 。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責實驗室
的工作：

- `Negotiator` 是連線策略。它會透過現代用戶端以 `server/discover`
  進行探測，並根據回覆判斷所屬時代。只有在
  為 true 時，它才會 `Options.allowLegacy()` 回退至舊版用戶端。
  `Options.strict()` 永不回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 會包裝 SDK 自己的
  傳輸，並在同一個 `WireTrace`.
- `RevisionProof.prove()` 中記錄每則 JSON-RPC 訊息，單憑追蹤資料判斷實際執行的是哪個修訂版本。
  `requireModern()` 會擲出例外 `SilentDowngrade` ，除非追蹤資料顯示有一次
  成功的 `server/discover` ，而且其後的每個請求都包含 `2026-07-28`
  於 `_meta`中。可用作 CI 防護。
- `Exercise.tryTool()` 和 `tryResources()` 會在對等端未宣告某項功能或未列出某個工具時，回傳 `Outcome`:
  `unsupported` 。
  (不會傳送任何內容), `failed` ；若已送出請求但失敗，或 `ok`.
- `NegotiationException` 則會為策略的每種結果提供一個子類別：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`，以及 `SilentDowngrade`。測試會檢查類型，而不只是
  某些操作失敗了。

### 如何記錄線路資料

兩個 SDK 用戶端都會接收你建立並傳入的傳輸。現代用戶端的
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會在將每個請求交給實際傳輸前先記錄該請求，並
記錄每則傳回的訊息。 `RecordingLegacyTransport` 則會為舊版
用戶端的 `sendMessage()` 及 `connect()` 方法執行相同操作。

用戶端傳送的每則訊息都會經過包裝器，因此已送出
方法的清單是完整的。當測試斷言用戶端恰好只傳送了
`server/discover`, `tools/list`及 `tools/call`時，就能證明沒有
`initialize` 送出。對等端毋須配合。

## 各項測試的證明內容

測試名稱會以 `Class.method`顯示。每個類別都對應 Python 類別
中的 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 名稱以
`Tests` 而非 `Test`結尾。例如， `StdioCompatibilityTest` 對應
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 針對現代對等端，嚴格用戶端會協商 `2026-07-28`。用戶端只會傳送 `server/discover`, `tools/list`, `tools/call`，因此不會傳送 `initialize`. `structuredContent` ，符合 `outputSchema`，並且 `requireModern()` 通過。 | 雙時代用戶端 "<strong>應該</strong> 先以 `server/discover` 進行探測，然後才傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 會列出 `-32022` 的 `2026-07-28` 會令 SDK 重試 `server/discover` 一次。即使允許使用舊版，結果仍是現代版本，且不會回退。使用存根傳輸。 | 「用戶端 <strong>應該</strong> 從 `supported` 清單選取互相支援的版本，並重試請求」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 若只列出 `-32022` 的 `2099-01-01` 會擲出例外 `NoMutualVersion`，即使允許使用舊版亦然。使用存根。 | 版本控制：「若不存在相容版本，或向用戶顯示錯誤」；stdio：「不要 <strong>回退至</strong> 和 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ，並擲出例外 `-32021` 。使用存根。 `ModernPeer`「已識別的現代 JSON-RPC 錯誤……表示這是現代伺服器」 | 版本控制 ([，而且](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`都會在允許使用舊版時回退至 `{}` ，並在 `initialize` 時回退。追蹤資料為 `2025-11-25` ，而且 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`會將其判定為 `requireModern()` 。 `legacy`. | 「回退 <strong>絕不可</strong> 取決於某個特定錯誤代碼」 (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 若在 1 秒探測逾時內沒有回覆，則在允許時回退。嚴格用戶端會擲出例外 `DowngradeRefused` (「在 1 秒內找不到伺服器的回覆」/發現) 。 | 「在合理的逾時時間內沒有回應：伺服器是舊版」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 不回應或輸出垃圾內容的對等端會在 7 秒內擲出例外 `PeerUnavailable` ，即使已經回退亦然。追蹤資料仍然 `unproven`. | 實踐：為所有等待設定時限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 嚴格用戶端連接至 `legacy_peer` (`-32601` 及 `-32000`) 時會擲出例外 `DowngradeRefused` ，訊息為「伺服器/探索失敗，錯誤碼為 -32601 (找不到方法)」。對等端可能是 2025-11-25 伺服器，但此用戶端要求 2026-07-28，不會回退至 initialize。」只有 `server/discover` 送出。 | 現代用戶端連接至舊版伺服器：「在 stdio 上，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保確定性地失敗；然後用戶端會向用戶顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 未經探測的現代用戶端會傳送 `tools/call` 至 `legacy_peer`。對等端會按 2025 規則處理它，而 SDK 會在沒有錯誤的情況下傳回預測結果。只有 `requireModern()` 會察覺：「追蹤資料顯示未經證實：請求獲得回應，但握手或探索均未成功。」 | 「仍然建議 <strong>進行探測</strong>: 一些舊版伺服器……會按某個時代的語義處理含糊不清的方法 (例如 `tools/call`) ，並使用舊版語義」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的舊版用戶端會傳送 `initialize` 及 `notifications/initialized` ，並收到 `2025-11-25`。只有選擇該套件，才會使用 2025 版本。 `requireModern()` 仍會將追蹤資料判定為不合格 `legacy`. | 實踐：讓降級成為明確的選擇 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 若追蹤資料中 `server/discover` 及 `initialize` 都成功，就能證明 `conflict`，而且 `requireModern()` 會拒絕該資料。 | 實踐：實驗室的追蹤防護 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 在探測時 (`--guard-discover`) 會擲出例外 `PermissionDenied`，即使允許使用舊版亦然。 | 實驗室刻意偏離規格字面要求之處；請參閱 [決定何時回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 沒有權杖時，時代維持現代，而 `get_forecast` 會 `failed` 收到「JSON-RPC 錯誤 -32010：權限遭拒：請設定 WEATHER_TOKEN". `requireModern()` 仍然通過。 | 實踐：修正憑證，絕不降級 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探測時遇到 HTTP 401 和 403 會擲出例外 `PermissionDenied`，而且只有 `server/discover` 會送出。SDK 的 `McpHttpStatusException` 會保留 `WWW-Authenticate` 挑戰 (`resource_metadata=` 或 `insufficient_scope`). | 實踐：401 和 403 是由 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)引起，而非版本控制 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空白的 400 會令嚴格模式用戶端擲出例外 `DowngradeRefused`允許使用舊版時，舊版 HTTP 用戶端會在同一 URL 回退，而 `get_forecast` 完全毋須任何憑證亦可運作。這就是回退功能採用選擇啟用的原因。 | 「在 `400 Bad Request`，用戶端 <strong>應</strong> 在回退前檢查回應本文」；「如果本文為空，或不是可識別的現代 JSON-RPC 錯誤，則回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效的 `structuredContent` 在 `ok` 兩個時代都有效。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`時，現代用戶端會原樣傳回錯誤內容，因此 `Exercise` 會驗證該內容並回報 `failed` (「Invalid structured content: ...」)。舊版用戶端會自行拒絕該內容 (「Tool call result validation failed」)。錯誤內容已傳送到線上，因此工具確實有執行。 | 「用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩個時代， `resources` 和 `get_alerts` 工具都會 `unsupported`。連線後，唯一發出的請求是 `tools/list`； `resources/list` 和 `tools/call` 都不會發出。 | 實踐要點：不支援和失敗需要不同的修正方法；請參閱 [不支援不等於失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java 的追蹤防護程式在 `../python/traces`: `before` 中 `legacy` 於 `2025-11-25`, `after` 通過 `requireModern()` 而沒有 `initialize`，而 `fallback` 則是 `legacy` 在一次探測回覆 `-32601` 之後。 | 實踐要點：使用同一份逐字稿檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 的測試執行，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端絕不會傳送 `initialize`，而且
  你無法更改它的版本清單： `protocolVersions()` 建構器方法
  是 package-private (`McpClient.java` L165)，而清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則總會傳送 `initialize`。要
  支援兩個時代，你的程式碼會選擇用戶端，正如 `Negotiator` 所做的一樣。
- **不會自動探測.** 現代用戶端只會在你呼叫 `server/discover` 時才呼叫
  。如果沒有呼叫它，對舊版對等端的呼叫可能會 `discover()`靜默地成功
  ，正如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少的 `resultType` 會被視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受該回覆。
  [第 18 課的 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  亦描述了同一個缺漏。
- **一個 `{}` 回覆會解碼為一個 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆中的
  `supportedVersions`，因此 `{}` 會被視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自身的
  `structuredContent` 來驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 當你啟用
  `enableCallToolSchemaCaching(true)`時。接着它會擲出
  `IllegalArgumentException` (「Tool call result validation failed」)。啟用
  快取時，它亦會在 `tools/list` 內傳送 `initialize()`，這就是為甚麼
  回退追蹤會以 `tools/list`.
- **`-32022` 只會重試一次** ，使用用戶端版本清單中第一個
  包含該錯誤的 `supported` 版本。否則，用戶端會擲出
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式傳入 `McpException`.
- **HTTP 錯誤會保留其詳細資料.** `McpHttpStatusException` 有
  `statusCode()`, `headers()`，而 `body()`也有，因此你可以讀取
  `WWW-Authenticate` 驗證挑戰並開始驗證流程。
- **現代 stdio 傳輸會丟棄不是 JSON-RPC 的行**, 因此，
  回應雜亂的對等端看起來就像沒有回應一樣：探測以
  `McpTimeoutException`.
- **stdio 回退會重新啟動對等端.** 兩個用戶端不會共用
  傳輸，因此舊版用戶端會啟動新的程序。使用 HTTP 時，它會
  重用 URL。

## 預期不支援的項目

以下是 Java SDK 2.2.0 不提供的功能。測試將它們視為
預期情況，而非失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中沒有對應項目；相關
  證據見於 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中沒有
  對應功能：沒有自動降級模式。
- **在現代用戶端上選擇通訊協定版本.**
- **在現代用戶端上驗證輸出結構描述.** `Exercise` 會執行驗證。
- **拒絕缺少的 `resultType`.** 解碼後的結果不會指出
  該欄位是否缺少，因此追蹤防護程式是唯一的檢查方法。
- **擴充功能，包括 Tasks.** 請參閱
  [資訊卡](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，即官方 Java SDK，在
上列出的 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而 LangChain4j 範例亦不能證明符合 2026-07-28 的規範。
Spring AI 2.1.0 建基於官方 SDK，但除非你設定
，否則它仍會使用舊版通訊協定；請參閱 `protocol: MODERN`資訊卡
[。](../../cards/java.md#choose-the-library).

## 未經驗證

- **範例 CI.** 此資料夾已登記在 `.github/samples.json`中，而
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  目前尚未在 GitHub Actions 中執行。Maven 工作需要 runner 上有 Python，才能啟動對等端。
  執行器上以啟動對等端。
- **macOS 和 Linux.** 只在 Windows 上執行過。對等端和逾時設定並不
  取決於作業系統，但記錄行可能會不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`，而且 `-32021` 來自真實對等端的.** 沒有凍結的對等端會傳送
  這些內容，因此這些測試使用模擬傳輸。
- **HTTP 5xx、405、3xx 及 HTTP 逾時.** `Negotiator` 會將它們視為
  服務中斷 (`PeerUnavailable`)，但沒有凍結的對等端會傳送這些內容，因此沒有測試
  涵蓋它們。
- **追蹤中的雜亂行.** 現代 stdio 傳輸會丟棄該行
  ，在 `RecordingTransport` 看到它之前，因此追蹤無法顯示該行。
- **`modern_peer.py`.** 它需要 Python SDK。此測試套件使用
  標準程式庫 `auth_error_peer.py` ，並以帶有 token 的現代對等端，因此
  你毋須為 Python 安裝任何東西。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 登記情況，並
  `test_fresh_captures_match_the_committed_traces` 重新錄製逐字稿
  時使用 Python SDK。此測試套件只測試用戶端，兩者都沒有。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->