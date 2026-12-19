# Java 舊版對等端練習

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程中 Java 版的舊版對等端／/新版對等端練習。你
將官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
連接到與 [Python 解答](../python/README.md) 相同的凍結對等端，
接著從傳輸線路證明實際執行的是哪個通訊協定修訂版。本課程僅涵蓋核心功能
。Java 沒有擴充練習。

Java SDK 2.2.0 沒有自動回退機制。其新版用戶端
(`io.modelcontextprotocol.modern.client`) 只使用 2026-07-28，且絕不會
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
使用 2025 年的修訂版，並一律以 `initialize`開頭。兩者都不會
切換到另一個版本。因此，此解答將降級設為明確的
選擇加入選項，而測試則證明要求 2026-07-28 的用戶端遇到舊版對等端時
會明確失敗，而不是悄悄使用 2025-11-25 執行。

請先閱讀 [課程](../../README.md) 和
[Java 遷移指南](../../cards/java.md) 。其中說明了本
測試套件所檢查的規則。

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 驗證) 以及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更新版本，安裝於你的 `PATH` 環境中，路徑為 `python`。對等端只使用
  Python 標準函式庫，因此不需要為它們安裝任何東西。如果你的
  直譯器名稱不同，請設定 `PYTHON` 環境變數，例如
  。 `$env:PYTHON = "python3"`.

此專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作為日誌工具，並使用 JUnit 6.1.3。

## 執行測試

在此資料夾中執行：

```powershell
mvn -B -ntp verify
```

預期會看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS` ，約需 20 秒。每個測試都會啟動自己的對等端程序
並在測試結束時將其停止。若要執行單一類別，請加上
`-Dtest=SilentDowngradeTest`.

執行時也會刻意輸出一些 SDK 日誌行。這些都是預期輸出：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對等端以 `{}`.
- `Ignoring a malformed message from the server` 回覆探查，以及
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  垃圾對等端的情況；分別由新版和舊版傳輸層觀察到。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在舊版用戶端停止對等端時
  會回報此結束代碼。

## 測試套件的運作方式

測試套件不包含 MCP 伺服器。測試會啟動 Python 對等端
，檔案位於 `../python` 之中，並使用 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回覆 `-32022`。提供權杖時，它就是新版對等端。 |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會決定如何回覆 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或保持沉默。 |
| `broken_peer.py` | 不回應或輸出垃圾內容的無效對等端。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回覆 400、401 或 403。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責實驗的工作：
。

- `Negotiator` 是連線政策。它會透過新版用戶端使用 `server/discover`
  進行探查，並根據回覆判斷所屬時代。只有在
  為 true 時，才會 `Options.allowLegacy()` 回退到舊版用戶端。
  `Options.strict()` 絕不會回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 包裝 SDK 自己的
  傳輸層，並將每則 JSON-RPC 訊息記錄在同一份 `WireTrace`.
- `RevisionProof.prove()` 中，僅根據追蹤記錄判斷執行的是哪個修訂版。
  `requireModern()` 會擲回例外 `SilentDowngrade` 除非追蹤記錄顯示
  成功的 `server/discover` ，且之後的每個請求都帶有 `2026-07-28`
  。 `_meta`可將其用作 CI 防護。
- `Exercise.tryTool()` 和 `tryResources()` 在對等端未宣告某項能力或未列出某個工具時，會回傳 `Outcome`:
  `unsupported` 。
  (沒有傳送任何內容), `failed` ；如果已送出請求但失敗，則會 `ok`.
- `NegotiationException` 。
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`有一個子類別對應政策的每種結果： `SilentDowngrade`以及
  。測試會檢查例外類型，而不只是確認某處發生了失敗。

### 如何記錄傳輸線路

兩種 SDK 用戶端都會採用你建立並傳入的傳輸層。新版用戶端的
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會在將請求交給實際傳輸層之前記錄每個請求，並
記錄每則回傳的訊息。 `RecordingLegacyTransport` 則會為舊版的
執行相同操作，涵蓋 `sendMessage()` 和 `connect()` 方法。

用戶端傳送的每則訊息都會經過包裝器，因此已送出
方法清單是完整的。當測試斷言用戶端恰好傳送了
`server/discover`, `tools/list`和 `tools/call`，就能證明沒有
`initialize` 送出。對等端不必配合。

## 各項測試的證明內容

測試名稱會以 `Class.method`顯示。每個類別都對應 Python 類別
中的 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ，其名稱以
`Tests` 而非 `Test`結尾。例如， `StdioCompatibilityTest` 對應
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 對新版對等端而言，嚴格用戶端會協商 `2026-07-28`。用戶端恰好傳送 `server/discover`, `tools/list`, `tools/call`，因此沒有 `initialize`. `structuredContent` ，符合 `outputSchema`規則，且 `requireModern()` 通過。 | 支援兩個時代的用戶端 "<strong>應</strong> 先以 `server/discover` 進行探查，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 某個 `-32022` 列出 `2026-07-28` 的用戶端會使 SDK 重試 `server/discover` 一次。結果是新版，而且不會回退，即使允許使用舊版也一樣。使用 stub 傳輸層。 | 「用戶端 <strong>應</strong> 從 `supported` 清單中選擇彼此支援的版本，並重試請求」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 某個 `-32022` 只列出 `2099-01-01` 的用戶端會擲回例外 `NoMutualVersion`，即使允許使用舊版也一樣。使用 stub。 | 版本管理：「若不存在相容版本，則向使用者顯示錯誤」；stdio：「不 <strong>得</strong> 回退至 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ，並 `-32021` 擲回 `ModernPeer`。使用 stub。 | 「可辨識的現代 JSON-RPC 錯誤……表示這是現代伺服器」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，並且 `{}` 全部都會在允許使用舊版時回退至 `initialize` ，且 `2025-11-25` 。追蹤記錄為 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`，而 `requireModern()` 會將其判定為 `legacy`. | 。回退 <strong>絕不可</strong> 依據某個特定錯誤代碼來決定」 (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 在 1 秒探查逾時內沒有回覆時，若允許使用舊版，就會回退。嚴格用戶端則會擲回 `DowngradeRefused` (「伺服器對/探查在 1 秒內沒有回覆」) 。 | 「在合理的逾時時間內沒有回應：伺服器為舊版」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 無回應或輸出垃圾內容的對等端會擲回 `PeerUnavailable` ，並在 7 秒內結束，即使已回退也一樣。追蹤記錄維持 `unproven`. | 實務做法：為所有等待設定上限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 嚴格用戶端對上 `legacy_peer` (`-32601` 和 `-32000`) 會擲回例外 `DowngradeRefused` ，訊息為「伺服器/探查失敗，錯誤碼為 -32601 (找不到方法)」。對等端可能是 2025-11-25 伺服器，但此用戶端要求 2026-07-28，且不會回退至 initialize。」只有 `server/discover` 送出。 | 新版用戶端對上舊版伺服器：「使用 stdio 時，用戶端 <strong>應</strong> 先傳送 `server/discover` 以確保失敗結果明確；接著用戶端會向使用者顯示可採取行動的錯誤」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 沒有探查的純新版用戶端會傳送 `tools/call` 至 `legacy_peer`。對等端會依照 2025 年的規則處理它，而 SDK 會在沒有錯誤的情況下回傳預測結果。只有 `requireModern()` 會察覺：「追蹤記錄顯示未經證實：請求有收到回覆，但交握或探索都未成功。」 | 「仍 <strong>建議</strong>: 某些舊版伺服器……會依照舊版語意處理時代不明確的方法， (例如 `tools/call`) 」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的舊版用戶端會傳送 `initialize` 和 `notifications/initialized` ，並收到 `2025-11-25`。只有選用該套件，才會使用 2025 版。 `requireModern()` 仍會將追蹤記錄判定為 `legacy`. | 實務做法：讓降級成為明確的選擇 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 同時包含 `server/discover` 和 `initialize` 且都成功的追蹤記錄，代表 `conflict`，而 `requireModern()` 會拒絕它。 | 實務做法：實驗的追蹤記錄檢查器 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 在探查時的 (`--guard-discover`) 會擲回例外 `PermissionDenied`，即使允許使用舊版也一樣。 | 這是實驗有意偏離規格字面要求之處；請參閱 [決定何時回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 沒有權杖時，所屬時代會維持新版，而 `get_forecast` 會 `failed` ，並顯示「JSON-RPC 錯誤 -32010：拒絕存取：請設定 WEATHER_TOKEN". `requireModern()` 仍會通過。 | 實務做法：修正憑證，絕不降級 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探查時收到 HTTP 401 和 403 會擲回 `PermissionDenied`，而且只有 `server/discover` 送出。SDK 的 `McpHttpStatusException` 會保留 `WWW-Authenticate` 挑戰 (`resource_metadata=` ，或 `insufficient_scope`). | 。實務做法：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本管理 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空的 400 回應會使嚴格模式用戶端擲出例外 `DowngradeRefused`。允許使用舊版協定時，舊版 HTTP 用戶端會在相同 URL 改用舊版方式，且 `get_forecast` 即使完全沒有憑證也能運作。這就是為什麼回退是選擇性啟用的。 | 「在 `400 Bad Request`時，用戶端 **SHOULD** 先檢查回應本文，再進行回退」；「如果本文為空，或不是可辨識的現代 JSON-RPC 錯誤，則回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效的 `structuredContent` 在 `ok` 兩種時代都成立。 | 「伺服器 **MUST** 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`時，現代用戶端會不經檢查便回傳錯誤內容，因此 `Exercise` 會驗證內容並回報 `failed` (「無效的結構化內容：……」)。舊版用戶端會自行拒絕該內容 (「工具呼叫結果驗證失敗」)。錯誤內容確實已傳到線路上，因此工具確實有執行。 | 「用戶端 **SHOULD** 根據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩種時代中， `resources` 和 `get_alerts` 工具都會 `unsupported`。連線後，唯一送出的請求是 `tools/list`；既不會送出 `resources/list` ，也不會送出 `tools/call` 。 | 實務要點：不支援和失敗需要不同的修正方式；請參閱 [不支援不等於失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java 的追蹤防護器在 `../python/traces`: `before` 中的逐字稿上與 Python 的一致 `legacy` 位於 `2025-11-25`, `after` 通過 `requireModern()` ，沒有 `initialize`，而且 `fallback` 位於 `legacy` 之後，接著是 `-32601` 探測回覆。 | 實務要點：使用同一份逐字稿檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 的測試執行，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端永遠不會送出 `initialize`，而且
  你無法變更其版本清單： `protocolVersions()` 建置器方法
  是套件私有的 (`McpClient.java` L165)，且清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則一律會送出 `initialize`。若要
  同時支援兩種時代，你的程式碼必須選擇用戶端，正如 `Negotiator` 所做的一樣。
- **不會自動探測.** 現代用戶端只會呼叫 `server/discover` 當
  你呼叫 `discover()`時才會執行。若未呼叫，對舊版對端的呼叫可能會成功
  而不發出任何提示，正如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少的 `resultType` 會被視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受它。
  [第 18 課 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  也說明了相同的落差。
- **一個 `{}` 回覆會解碼為 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆中的
  `supportedVersions`，因此 `{}` 會被視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自己的
  `structuredContent` 進行驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 當你啟用
  `enableCallToolSchemaCaching(true)`時。接著它會擲出
  `IllegalArgumentException` (「工具呼叫結果驗證失敗」)。如果啟用
  快取，它也會在 `tools/list` 內送出 `initialize()`，這就是為什麼
  回退追蹤會以 `tools/list`.
- **`-32022` 會重試一次** 並採用用戶端版本清單中第一個
  包含該錯誤的 `supported` 版本。否則用戶端會擲出
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式傳入 `McpException`.
- **HTTP 錯誤會保留詳細資訊.** `McpHttpStatusException` 包含
  `statusCode()`, `headers()`，以及 `body()`，因此你可以讀取
  `WWW-Authenticate` 挑戰內容並啟動驗證流程。
- **現代 stdio 傳輸會丟棄非 JSON-RPC 的行**, 因此，一個
  輸出垃圾內容的對端看起來會像是沒有回應：探測最後會得到
  `McpTimeoutException`.
- **stdio 回退會重新啟動對端.** 兩個用戶端不共用
  傳輸，因此舊版用戶端會啟動新的程序。透過 HTTP 時，它會
  重複使用該 URL。

## 預期不支援的項目

這些是 Java SDK 2.2.0 不提供的功能。測試將它們視為
預期情況，而非失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中沒有對應功能；相關
  證據請見 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中沒有
  對應功能：沒有可自動降級的模式。
- **在現代用戶端上選擇通訊協定版本.**
- **在現代用戶端上驗證輸出結構描述.** `Exercise` 會執行這項驗證。
- **拒絕缺少的 `resultType`.** 解碼後的結果不會指出
  欄位是否原本就不存在，因此追蹤防護器是唯一的檢查方式。
- **擴充功能，包括 Tasks.** 請參閱
  [卡片](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，也就是官方 Java SDK，位於
的 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而 LangChain4j 範例也無法證明符合 2026-07-28 規範。Spring AI 2.1.0 建置於官方 SDK 之上，但除非設定
，否則仍使用
；請參閱 `protocol: MODERN`的
[卡片](../../cards/java.md#choose-the-library).

## 尚未驗證

- **範例 CI.** 此資料夾已登錄於 `.github/samples.json`，且
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  目前尚未在 GitHub Actions 中執行。Maven 工作需要在
  執行器上安裝 Python，才能啟動對端。
- **macOS 和 Linux.** 只在 Windows 上執行過。對端和逾時設定
  不受作業系統影響，但記錄檔行內容可能不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`，以及 `-32021` 來自實際對端的.** 沒有固定逐字稿的對端會傳送
  這些內容，因此這些測試使用 Stub 傳輸。
- **HTTP 5xx、405、3xx 和 HTTP 逾時.** `Negotiator` 會將它們視為
  服務中斷 (`PeerUnavailable`)，但沒有固定逐字稿的對端會傳送這些內容，因此沒有測試
  涵蓋它們。
- **追蹤中的垃圾行.** 現代 stdio 傳輸會在
  看到它之前 `RecordingTransport` 將它丟棄，因此追蹤中不會顯示它。
- **`modern_peer.py`.** 此項需要 Python SDK。此測試套件使用
  標準函式庫 `auth_error_peer.py` 搭配作為現代對端的權杖，因此
  不必為 Python 安裝任何東西。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 註冊情形，並
  `test_fresh_captures_match_the_committed_traces` 使用 Python SDK 重新錄製逐字稿
  。此測試套件僅測試用戶端，不包含這兩項。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->