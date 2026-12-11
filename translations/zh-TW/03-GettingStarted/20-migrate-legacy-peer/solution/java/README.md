# Java 舊版對等端練習

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程「舊版對等端／/新版對等端」練習的 Java 版本。你
會將官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
連接到與 [Python 解決方案](../python/README.md) 相同的固定對等端，
接著從線路上的資料證明實際執行的是哪個通訊協定修訂版本。本練習僅涵蓋核心功能
。Java 沒有延伸練習。

Java SDK 2.2.0 不會自動回退。其新版用戶端
(`io.modelcontextprotocol.modern.client`) 只會使用 2026-07-28，絕不會
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
使用 2025 年的修訂版本，且一律會以 `initialize`開頭。兩者都不會
切換到另一個版本。因此，此解決方案將降級設為明確的
選擇性操作，而測試則會證明，要求使用 2026-07-28 的用戶端
遇到舊版對等端時會明確失敗，而不會悄悄地改用 2025-11-25。

請先閱讀 [課程](../../README.md) 和
[Java 遷移指南](../../cards/java.md) 。其中說明了本
測試套件所檢查的規則。

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 驗證) 以及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更新版本 `PATH` 作業系統 `python`。對等端只使用
  Python 標準函式庫，因此不需要為它們安裝任何項目。如果你的
  直譯器使用其他名稱，請設定 `PYTHON` 環境變數，例如
  這個值 `$env:PYTHON = "python3"`.

專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作為日誌工具，JUnit 則使用 6.1.3。

## 執行測試

在此資料夾中執行：

```powershell
mvn -B -ntp verify
```

預期會看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS` ，約需 20 秒。每項測試都會啟動自己的對等端程序
並在測試結束時將其停止。若要執行單一類別，請加上
`-Dtest=SilentDowngradeTest`.

執行時也會刻意輸出一些 SDK 日誌行。這些都是預期結果：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對等端以 `{}`.
- `Ignoring a malformed message from the server` 和
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  回應垃圾對等端，先由新版傳輸層探測，再由舊版傳輸層探測。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在舊版用戶端停止對等端時
  會回報此結束代碼。

## 測試套件的運作方式

測試套件不包含 MCP 伺服器。測試會啟動 Python 對等端
，來源是 `../python` 中的 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格遵循 2026-07-28 的 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回應 `-32022`。提供權杖時，它就是新版對等端。 |
| `legacy_peer.py` | 固定使用 2025-11-25 的 stdio 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或保持靜默。 |
| `broken_peer.py` | 不回應或輸出垃圾內容的失效對等端。 |
| `http_peer.py` | 固定使用 2025-11-25 的 Streamable HTTP 伺服器，會以 `server/discover` 回應 400、401 或 403。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責完成
實驗的工作：

- `Negotiator` 是連線政策。它會透過新版用戶端使用 `server/discover`
  進行探測，並根據回覆判斷協定年代。只有在
  為 true 時，才會 `Options.allowLegacy()` 改用舊版用戶端。
  `Options.strict()` 絕不會回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 會包裝 SDK 自己的
  傳輸層，並將每則 JSON-RPC 訊息記錄在同一份 `WireTrace`.
- `RevisionProof.prove()` 僅根據追蹤記錄判斷實際執行的是哪個修訂版本。
  `requireModern()` 會在追蹤記錄未顯示 `SilentDowngrade` 時擲出錯誤；除非追蹤記錄顯示
  成功的 `server/discover` ，且之後每個要求都帶有 `2026-07-28`
  ，否則不會通過 `_meta`。可將它用作 CI 防護。
- `Exercise.tryTool()` 和 `tryResources()` 會在對等端未宣告某項功能或未列出某個工具時回傳 `Outcome`:
  `unsupported` 結果
  (不會送出任何內容), `failed` 表示要求已送出但發生錯誤，而 `ok`.
- `NegotiationException` 則會針對政策的每種結果各設一個子類別：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`，以及 `SilentDowngrade`。測試會檢查例外類型，而不只檢查
  是否有發生錯誤。

### 如何記錄線路資料

兩種 SDK 用戶端都接受你建立並傳入的傳輸層。新版
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會先記錄每個要求，再將要求交給實際的傳輸層，並
記錄每則傳回的訊息。 `RecordingLegacyTransport` 舊版也會以相同方式處理
其 `sendMessage()` 與 `connect()` 方法。

用戶端傳送的每則訊息都會經過包裝器，因此已傳送
方法的清單是完整的。當測試斷言用戶端恰好只傳送了
`server/discover`, `tools/list`和 `tools/call`時，就能證明沒有送出
`initialize` 。不需要對等端配合。

## 各項測試的驗證內容

測試名稱會以 `Class.method`顯示。每個類別都對應 Python 類別
位於 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 中，類別名稱結尾為
`Tests` ，而不是 `Test`。例如， `StdioCompatibilityTest` 對應到
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 驗證內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 面對新版對等端時，嚴格模式用戶端會協商 `2026-07-28`。用戶端恰好只傳送 `server/discover`, `tools/list`, `tools/call`，因此不會送出 `initialize`. `structuredContent` ，並符合 `outputSchema`，而且 `requireModern()` 測試通過。 | 雙年代用戶端 "<strong>應該</strong> 先使用 `server/discover` 進行探測，再傳送其他要求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 如果 `-32022` 列出 `2026-07-28` ，SDK 會重試一次。即使允許使用舊版，結果仍是新版，且不會回退。使用替身傳輸層。 `server/discover` 「用戶端 | 應該 <strong>從</strong> 清單中選擇彼此支援的版本，並重試該要求」 `supported` 版本控制 ([若](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 只列出 `-32022` ，即使允許使用舊版也會擲出錯誤。使用替身。 `2099-01-01` 版本控制：「若不存在相容版本，則向使用者顯示錯誤」；stdio：「不要 `NoMutualVersion`回退至 | ，並擲出 **錯誤。使用替身。** 「可識別的新版 JSON-RPC 錯誤……表示伺服器為新版」 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` 版本控制 `-32021` ，且 `ModernPeer`在允許使用舊版時都會回退至 | 。在 ([時，追蹤記錄會是](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，而 `{}` 會將其判定為 `initialize` 「回退 `2025-11-25` 不得 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`以特定錯誤代碼為依據」 `requireModern()` stdio `legacy`. | 若在 1 秒的探測逾時內沒有回覆，且允許使用舊版，就會回退。嚴格模式用戶端會擲出 **「在 1 秒內沒有收到伺服器** discover (的回覆」) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | ，而不會採取其他處理。 `DowngradeRefused` (「若在合理的逾時時間內沒有回應，則伺服器為舊版」/stdio) 如果對等端保持靜默或傳回垃圾內容，即使已回退，也會在 7 秒內擲出錯誤。追蹤記錄仍為 | 實務建議：為所有等待設定上限 (嚴格模式用戶端連線至) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 和 `PeerUnavailable` 時，會擲出錯誤 `unproven`. | ，訊息為「伺服器 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | discover `legacy_peer` (`-32601` 以 -32601 失敗 `-32000`) 方法不存在 `DowngradeRefused` 」。對等端可能是 2025-11-25 伺服器，但此用戶端要求使用 2026-07-28，因此不會回退並呼叫 initialize。」只有/會送出。 (新版用戶端連線至舊版伺服器：「使用 stdio 時，用戶端)應該 `server/discover` 先傳送 | ，以確保失敗結果可預期；接著用戶端會向使用者顯示可採取行動的錯誤」 <strong>版本控制</strong> 若沒有探測功能的純新版用戶端，會將 `server/discover` 傳送至 ([。對等端會依 2025 年規則處理此要求，SDK 則不會發生錯誤並傳回預測結果。只有](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 會注意到：「追蹤記錄顯示未經證實：要求已獲回覆，但交握或探索皆未成功。」 `tools/call` 「仍 `legacy_peer`建議 `requireModern()` 探測，因為某些舊版伺服器……會依舊版語意處理無法判定協定年代的方法， | 例如 **」**: stdio (SDK 的舊版用戶端會傳送 `tools/call`) 和 (，並收到) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | 。只有選用該套件，才會使用 2025 年的版本。 `initialize` 仍會將追蹤記錄判定為 `notifications/initialized` 實務建議：讓降級成為明確的選擇 `2025-11-25`如果追蹤記錄顯示 `requireModern()` 和 `legacy`. | 都成功，即可證明 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ，而 `server/discover` 會拒絕此結果。 `initialize` 實務建議：使用實驗的追蹤記錄防護 `conflict`探測時 `requireModern()` 會擲出錯誤 | ，即使允許使用舊版也一樣。 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 這是實驗刻意偏離規格字面要求之處；請參閱 (`--guard-discover`) 決定何時回退 `PermissionDenied`若沒有權杖，協定年代會維持為新版，且 | 會以「JSON-RPC 錯誤 -32010：權限遭拒：請設定 [」回應，但測試仍會通過。](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 實務建議：修正認證資訊，絕不降級 `get_forecast` 探測時遇到 HTTP 401 和 403 會擲出錯誤 `failed` ，且只有 WEATHER_TOKEN". `requireModern()` 會送出。SDK 的 | 會保留 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 挑戰 `PermissionDenied`或 `server/discover` 。實務建議：401 和 403 代表 `McpHttpStatusException` 授權 `WWW-Authenticate` 問題，而非版本控制 (`resource_metadata=` 。 `insufficient_scope`). | 授權 [，而非版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)。 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空的 400 回應會讓嚴格模式用戶端擲出例外 `DowngradeRefused`。允許使用舊版時，舊版 HTTP 用戶端會在相同 URL 改用回退方式，而 `get_forecast` 完全不需要任何認證也能運作。這就是為什麼回退是選擇性啟用的。 | 「在 `400 Bad Request`，用戶端 <strong>應</strong> 先檢查回應本文，再決定是否回退」；「如果本文為空，或不是可辨識的現代 JSON-RPC 錯誤，則回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效 `structuredContent` 在 `ok` 兩個時代皆適用。 | 伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 在 `--bad-output`，現代用戶端會未經檢查就傳回錯誤內容，因此 `Exercise` 會驗證該內容並回報 `failed` (「結構化內容無效：……」)。舊版用戶端會自行拒絕該內容 (「工具呼叫結果驗證失敗」)。錯誤內容確實已傳送，因此工具確實有執行。 | 用戶端 <strong>應</strong> 依據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩個時代中， `resources` 與 `get_alerts` 工具都會 `unsupported`。連線後，唯一送出的要求是 `tools/list`既不會送出 `resources/list` 也不會送出 `tools/call` 。 | 實務提醒：不支援和失敗需要不同的修正方式；請參閱 [不支援不等於失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | 在 `../python/traces`: `before` 中的測試逐字稿上，Java 的追蹤防護與 Python 的一致； `legacy` 位於 `2025-11-25`, `after` 通過 `requireModern()` 沒有 `initialize`，而 `fallback` 則位於 `legacy` 探測回覆之後。 `-32601` 探測回覆。 | 實務提醒：使用同一份逐字稿檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 的測試執行，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端永遠不會傳送 `initialize`，而且
  你無法變更其版本清單： `protocolVersions()` 建構器方法
  是套件私有的 (`McpClient.java` L165)，而且清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則永遠會傳送 `initialize`。若要
  同時支援兩個時代，你的程式碼必須選擇用戶端，如 `Negotiator` 也有說明。
- **不會自動探測.** 現代用戶端只有在 `server/discover` 時才會呼叫
  由你呼叫 `discover()`。若沒有呼叫它，對舊版對等端的呼叫可能會成功
  而不發出任何提示，如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少 `resultType` 會被視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受它。
  [第 18 課 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  也描述了相同的缺漏。
- **回覆 `{}` 會解碼為 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆是否包含
  `supportedVersions`，因此 `{}` 會被視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自己的
  `structuredContent` 進行驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 在你啟用
  `enableCallToolSchemaCaching(true)`時。接著它會擲出
  `IllegalArgumentException` (「工具呼叫結果驗證失敗」)。啟用
  快取時，它也會在 `tools/list` 內傳送 `initialize()`，這就是為什麼
  回退追蹤會以此結尾 `tools/list`.
- **`-32022` 會重試一次** 並採用用戶端版本清單中第一個
  錯誤的 `supported` 所包含的版本。否則用戶端會擲出例外
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式傳入 `McpException`.
- **HTTP 錯誤會保留詳細資訊.** `McpHttpStatusException` 包含
  `statusCode()`, `headers()`和 `body()`，因此你可以讀取
  `WWW-Authenticate` 挑戰並啟動驗證流程。
- **現代 stdio 傳輸會丟棄非 JSON-RPC 的行**, 因此，
  雜訊對等端看起來就像沒有回應：探測會以此結尾
  `McpTimeoutException`.
- **stdio 回退會重新啟動對等端.** 這兩個用戶端不會共用
  傳輸，因此舊版用戶端會啟動新的程序。使用 HTTP 時，它會
  重複使用該 URL。

## 預期不支援的項目

以下是 Java SDK 2.2.0 不提供的功能。測試會將它們視為
預期情況，而非失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 都沒有 Java 對應功能；相關
  證據請見 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 沒有 Java
  對應功能：沒有自動降級模式。
- **在現代用戶端選擇通訊協定版本.**
- **在現代用戶端進行輸出結構描述驗證.** `Exercise` 會負責這項工作。
- **拒絕缺少 `resultType`.** 解碼後的結果不會指出
  該欄位是否缺少，因此追蹤防護是唯一的檢查方式。
- **擴充功能，包括 Tasks.** 請參閱
  [卡片](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，這是官方 Java SDK，位於
SDK [清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而且 LangChain4j 範例並未展示 2026-07-28 的
符合性。Spring AI 2.1.0 是以官方 SDK 為基礎，但除非設定
，否則仍會使用舊版通訊協定 `protocol: MODERN`；請參閱
[卡片](../../cards/java.md#choose-the-library).

## 未經驗證

- **範例 CI.** 此資料夾已登錄於 `.github/samples.json`，且
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  尚未在 GitHub Actions 中執行。Maven 工作需要在
  執行器上安裝 Python，才能啟動對等端。
- **macOS 和 Linux.** 只在 Windows 上執行過。對等端和逾時設定並不
  受作業系統影響，但記錄行可能有所不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`以及 `-32021` 來自實際對等端的.** 沒有任何固定的對等端會傳送
  這些內容，因此這些測試使用虛設傳輸。
- **HTTP 5xx、405、3xx 和 HTTP 逾時.** `Negotiator` 會將它們視為
  服務中斷 (`PeerUnavailable`)，但沒有固定的對等端會傳送這些內容，因此沒有測試
  涵蓋它們。
- **追蹤中的雜訊行.** 現代 stdio 傳輸會在
  之前丟棄它 `RecordingTransport` 收到它，因此追蹤無法顯示它。
- **`modern_peer.py`.** 它需要 Python SDK。此測試套件使用
  標準函式庫 `auth_error_peer.py` 將權杖作為現代對等端，因此
  你不需要為 Python 安裝任何項目。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 註冊情況，並且
  `test_fresh_captures_match_the_committed_traces` 會使用 Python SDK 重新記錄逐字稿
  。此測試套件僅測試用戶端，兩者都不包含。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->