# Java 舊對等端練習

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程中 Java 版本的舊對等端/新對等端練習。你會
連接官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
到與 [Python 解決方案](../python/README.md) 相同的固定對等端，
然後根據傳輸記錄證明實際執行的是哪個協定版本。內容只涵蓋核心功能
。Java 沒有擴充練習。

Java SDK 2.2.0 不會自動回退。其現代用戶端
(`io.modelcontextprotocol.modern.client`) 只會使用 2026-07-28，絕不會
傳送 `initialize`。其舊版用戶端 (`io.modelcontextprotocol.client`)
只會使用 2025 年的修訂版本，並總是以 `initialize`開始。兩者都不會
切換至另一版本。因此，此解決方案將降級設為明確的
選擇加入選項，而測試亦顯示，要求使用 2026-07-28 的用戶端遇上舊對等端時
會明確報錯，而不會悄悄使用 2025-11-25。

請先閱讀 [課程](../../README.md) 和
[Java 遷移指南](../../cards/java.md) 。它們會說明本測試套件
所檢查的規則。

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 測試) 及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更新版本，並在你的 `PATH` 作為 `python`。對等端只會使用
  Python 標準函式庫，因此你毋須為它們安裝任何東西。如果你的
  直譯器名稱不同，請設定 `PYTHON` 環境變數，例如
  這個名稱 `$env:PYTHON = "python3"`.

專案固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 作記錄用途，以及 JUnit 6.1.3。

## 執行測試

在此資料夾中執行：

```powershell
mvn -B -ntp verify
```

預期會看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS` ，約需 20 秒。每項測試都會啟動自己的對等端程序
並在測試結束時停止。若要執行單一類別，請加上
`-Dtest=SilentDowngradeTest`.

執行時亦會刻意輸出一些 SDK 記錄行。這些都是預期結果：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：舊版對等端以 `{}`.
- `Ignoring a malformed message from the server` 和
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  回應探測；現代傳輸和舊版傳輸分別會看到垃圾資料對等端。
- `Tool call result validation failed`：舊版用戶端拒絕
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在舊版用戶端停止對等端時會回報此結束代碼
  。

## 測試套件的運作方式

測試套件不包含 MCP 伺服器。測試會啟動 Python 對等端
，位置來自 `../python` ，並使用 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回應 `-32022`。提供權杖時，它就是現代對等端。 |
| `legacy_peer.py` | 固定版本為 2025-11-25 的 stdio 伺服器。 `--discover-error` 會選擇如何回應 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或保持沉默。 |
| `broken_peer.py` | 已停止運作、保持沉默或輸出垃圾資料的對等端。 |
| `http_peer.py` | 固定版本為 2025-11-25 的 Streamable HTTP 伺服器，會以 `server/discover` 回應 400、401 或 403。 |
<!-- markdownlint-enable MD013 -->

中的類別 `src/main/java/com/microsoft/mcp/sample/migration` 負責實驗的
工作：

- `Negotiator` 是連線政策。它會透過現代用戶端使用 `server/discover`
  進行探測，並根據回覆判斷所屬年代。只有在
  為 true 時，才會 `Options.allowLegacy()` 回退至舊版用戶端。
  `Options.strict()` 絕不會回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 包裝 SDK 自身的
  傳輸，並在同一個位置記錄每則 JSON-RPC 訊息； `WireTrace`.
- `RevisionProof.prove()` 只根據傳輸記錄判斷實際執行的是哪個版本。
  `requireModern()` 會擲出例外， `SilentDowngrade` 除非傳輸記錄顯示
  成功， `server/discover` 而且之後的每個請求都帶有 `2026-07-28`
  於 `_meta`。可用作 CI 防護。
- `Exercise.tryTool()` 和 `tryResources()` 會在對等端未宣告某項功能或未列出工具時，回傳 `Outcome`:
  `unsupported` 。
  (不會傳送任何內容), `failed` ；若請求已送出但失敗，則會使用 `ok`.
- `NegotiationException` 。它為政策的每種結果設有一個子類別：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`、以及 `SilentDowngrade`。測試會檢查類型，而不只是
  確認有某種錯誤發生。

### 如何記錄傳輸內容

兩個 SDK 用戶端都接受你建立並傳入的傳輸。現代用戶端的
`McpClientTransport` 只有一個方法， `exchange()`因此 `RecordingTransport`
會在將每個請求交給實際傳輸之前先記錄該請求，並
記錄每則傳回的訊息。 `RecordingLegacyTransport` 則會為舊版的
和 `sendMessage()` 方法執行相同操作。 `connect()` 。

用戶端傳送的每則訊息都會經過包裝器，因此已傳送方法的清單是完整的。當測試斷言用戶端只傳送了
、
`server/discover`, `tools/list`和 `tools/call`時，就證明沒有任何
`initialize` 送出。對等端毋須配合。

## 各項測試證明的內容

測試名稱會以 `Class.method`顯示。每個類別都對應 Python 類別
，位於 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 中，並以
`Tests` 而非 `Test`結尾。例如， `StdioCompatibilityTest` 對應
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 面對現代對等端時，嚴格用戶端會協商 `2026-07-28`。用戶端只會傳送 `server/discover`, `tools/list`, `tools/call`，因此不會傳送任何 `initialize`. `structuredContent` 符合 `outputSchema`，而且 `requireModern()` 會通過。 | 雙年代用戶端 "<strong>應該</strong> 先使用 `server/discover` 進行探測，再傳送任何其他請求" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 列出 `-32022` 的 `2026-07-28` 會令 SDK 重試 `server/discover` 一次。即使允許使用舊版，結果仍是現代版本，而且不會回退。使用替身傳輸。 | "用戶端 <strong>應該</strong> 從 `supported` 清單中選擇雙方支援的版本，並重試請求" ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 只列出 `-32022` 的 `2099-01-01` 會擲出例外 `NoMutualVersion`，即使允許使用舊版亦然。使用替身。 | 版本管理：「如果沒有相容版本，或向使用者顯示錯誤」；stdio：「不 <strong>要</strong> 回退至 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ，並 `-32021` 擲出例外 `ModernPeer`。使用替身。 | 「可識別的現代 JSON-RPC 錯誤……表示伺服器是現代版本」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，而 `{}` 都會回退至 `initialize` ，並在 `2025-11-25` 進行。傳輸記錄會是 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`，而 `requireModern()` 會以 `legacy`. | 拒絕。 <strong>回退</strong> 不得 (依據某個特定錯誤代碼而定") |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 在 1 秒探測逾時內沒有回覆時，若允許使用舊版便會回退。嚴格用戶端則會擲出例外 `DowngradeRefused` (「伺服器探索在 1 秒內沒有回覆」/而不是) 。 | 「伺服器在合理的逾時時間內沒有回應：伺服器是舊版」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 沉默或輸出垃圾資料的對等端會在 7 秒內擲出例外 `PeerUnavailable` ，即使已回退亦然。傳輸記錄會保持 `unproven`. | 實務做法：為每次等待設定時限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 嚴格用戶端面對 `legacy_peer` (`-32601` 及 `-32000`) 時會擲出例外 `DowngradeRefused` ，並顯示訊息「伺服器/探索失敗，錯誤碼為 -32601 (找不到方法)」。對等端可能是 2025-11-25 伺服器，但此用戶端要求使用 2026-07-28，不會回退至 initialize。」只有 `server/discover` 曾經送出。 | 現代用戶端面對舊版伺服器：「在 stdio 上，用戶端 <strong>應該</strong> 先傳送 `server/discover` 以確保失敗結果明確可預測；然後用戶端會向使用者顯示可採取行動的錯誤」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 沒有探測的基本現代用戶端會傳送 `tools/call` 至 `legacy_peer`。對等端會按 2025 規則執行該請求，而 SDK 會在沒有錯誤的情況下傳回天氣預報。只有 `requireModern()` 會注意到：「傳輸記錄顯示未經證實：請求獲得回覆，但握手或探索均未成功。」 | 「仍然 <strong>建議</strong>: 某些舊版伺服器……會按舊版語義處理年代不明的請求方法 (例如 `tools/call`) 」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的舊版用戶端會傳送 `initialize` 和 `notifications/initialized` ，並取得 `2025-11-25`。只有選用該套件，才會使用 2025 版本。 `requireModern()` 仍會將傳輸記錄判定為 `legacy`. | 實務做法：讓降級成為明確選擇 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 如果傳輸記錄顯示 `server/discover` 及 `initialize` 都成功，就能證明 `conflict`，而 `requireModern()` 會拒絕它。 | 實務做法：使用實驗室的傳輸記錄防護 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 在探測時使用 (`--guard-discover`) 會擲出例外 `PermissionDenied`，即使允許使用舊版亦然。 | 實驗室刻意不完全遵循規格原文；請參閱 [決定何時回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 沒有權杖時，年代會維持現代版本，而 `get_forecast` 會以 `failed` 「JSON-RPC 錯誤 -32010：權限遭拒：請設定 WEATHER_TOKEN". `requireModern()` 仍會通過。 | 實務做法：修正憑證，絕不降級 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探測時遇到 HTTP 401 和 403 會擲出例外 `PermissionDenied`，而且只會 `server/discover` 送出。SDK 的 `McpHttpStatusException` 會保留 `WWW-Authenticate` 驗證要求 (`resource_metadata=` 或 `insufficient_scope`). | 實務做法：401 和 403 屬於 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)問題，而非版本管理」 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空白的 400 會令嚴格模式用戶端擲出錯誤 `DowngradeRefused`。允許使用舊版協定時，舊版 HTTP 用戶端會在同一個 URL 回退，而 `get_forecast` 即使完全沒有憑證亦可運作。這就是為何回退功能需要明確啟用。 | 「在 `400 Bad Request`，用戶端 <strong>應</strong> 在回退前檢查回應本文」；「如果本文為空，或不是可識別的現代 JSON-RPC 錯誤，就回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效 `structuredContent` 在 `ok` 兩個時代都成立。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`時，現代用戶端會不加檢查地傳回錯誤內容，因此 `Exercise` 會驗證內容並回報 `failed` (「無效的結構化內容：……」)。舊版用戶端則會自行拒絕內容 (「工具呼叫結果驗證失敗」)。錯誤內容已送上線路，因此工具確實有執行。 | 「用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在兩個時代中， `resources` 以及 `get_alerts` 工具都 `unsupported`。連線後，唯一送出的請求是 `tools/list`； `resources/list` 和 `tools/call` 都不會送出。 | 實務建議：不支援和失敗需要不同的修正方法；請參閱 [不支援不等於失敗](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | 在 `../python/traces`: `before` 的逐字記錄中，Java 追蹤防護機制與 Python 的一致， `legacy` 位於 `2025-11-25`, `after` 會通過 `requireModern()` 且沒有 `initialize`，而 `fallback` 則在 `legacy` 探測回覆 `-32601` 之後。 | 實務建議：以同一份逐字記錄檢查每種語言 |
<!-- markdownlint-enable MD013 -->

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 的測試，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不會自動回退.** 現代用戶端永遠不會傳送 `initialize`，而且
  你無法更改其版本清單： `protocolVersions()` 建構器方法
  是套件私有 (`McpClient.java` L165)，而清單預設為
  `[2026-07-28]` (L91)。舊版用戶端則總會傳送 `initialize`。若要
  同時支援兩個時代，你的程式碼需要選擇用戶端，正如 `Negotiator` 所做的一樣。
- **不會自動探測.** 現代用戶端只會在你呼叫 `server/discover` 時才呼叫
  。若沒有呼叫它，呼叫舊版對等端可能會 `discover()`成功
  所示，卻不會有任何提示 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 。
- **缺少 `resultType` 會被視為 `complete`.** 2025 年的回覆沒有
  `resultType`，而現代用戶端會接受該回覆。
  [第 18 課 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  亦描述了同一個差異。
- **一個 `{}` 回覆會解碼為 `DiscoverResult`.** SDK 會填入預設值
  並記錄警告。 `Negotiator` 會檢查原始回覆中的
  `supportedVersions`，因此 `{}` 會被視為舊版。
- **現代用戶端不會檢查 `outputSchema`.** `Exercise` 會使用 SDK 自己的
  `structuredContent` 進行驗證 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **舊版用戶端會檢查 `outputSchema`** 在你啟用
  `enableCallToolSchemaCaching(true)`時。之後它會擲出
  `IllegalArgumentException` (「工具呼叫結果驗證失敗」)。啟用
  快取時，它亦會在 `tools/list` 之內傳送 `initialize()`，因此
  回退追蹤記錄會以 `tools/list`.
- **`-32022` 會重試一次** 用戶端版本清單中第一個
  包含該錯誤 `supported` 的版本結束。否則用戶端會擲出錯誤
  `McpException`. `-32021` 會以 `McpMissingClientCapabilityException`,
  的子類別形式傳入 `McpException`.
- **HTTP 錯誤會保留其詳細資料.** `McpHttpStatusException` 有
  `statusCode()`, `headers()`，而 `body()`，所以你可以讀取
  `WWW-Authenticate` 驗證挑戰並開始驗證流程。
- **現代 stdio 傳輸會丟棄不是 JSON-RPC 的行**, 因此，
  有問題的對等端看起來就像沒有回應一樣：探測會以
  `McpTimeoutException`.
- **stdio 回退會重新啟動對等端.** 兩個用戶端不會共用
  傳輸，因此舊版用戶端會啟動新的程序。使用 HTTP 時，它會
  重用 URL。

## 預期中的不支援項目

以下是 Java SDK 2.2.0 不提供的功能。測試將這些情況視為
預期結果，而不是失敗：

- **自動雙時代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中沒有對應功能；相關
  證據見於 [觀察到的 SDK 行為](#observed-sdk-behavior)。因此，
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中沒有
  對應功能：沒有可自動降級的模式。
- **在現代用戶端上選擇協定版本.**
- **在現代用戶端上驗證輸出結構描述.** `Exercise` 會執行此操作。
- **拒絕缺少 `resultType`.** 解碼後的結果不會指出
  欄位是否缺少，因此追蹤防護機制是唯一的檢查方法。
- **擴充功能，包括 Tasks.** 請參閱
  [資訊卡](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此測試套件使用 `io.modelcontextprotocol.sdk:mcp`，即官方 Java SDK，並在
上查看 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 並非
官方 MCP SDK，而 LangChain4j 範例亦不能證明符合 2026-07-28 的
規範。Spring AI 2.1.0 以官方 SDK 為基礎，但除非設定
，否則仍會使用舊版協定；請參閱 `protocol: MODERN`相關
[資訊卡](../../cards/java.md#choose-the-library).

## 未經驗證

- **範例 CI.** 此資料夾已登記在 `.github/samples.json`，而且
  `python .github/scripts/samples_ci.py --run` 已在本機通過 (19 項測試).
  目前尚未在 GitHub Actions 執行。Maven 工作需要在
  執行器上安裝 Python，才能啟動對等端。
- **macOS 和 Linux.** 只在 Windows 上執行過。對等端和逾時設定並不
  依賴作業系統，但記錄行可能有所不同。
- **Spring AI `protocol: MODERN`.** 此測試套件直接使用 SDK。
- **`-32022`, `-32020`，以及 `-32021` 來自真實對等端的回覆.** 沒有固定的對等端會傳送
  這些內容，因此這些測試使用虛設傳輸。
- **HTTP 5xx、405、3xx 及 HTTP 逾時.** `Negotiator` 會將這些情況視為
  服務中斷 (`PeerUnavailable`)，但沒有固定的對等端會傳送這些情況，因此沒有測試
  涵蓋它們。
- **追蹤記錄中的錯誤行.** 現代 stdio 傳輸會丟棄該行
  ，所以 `RecordingTransport` 看不到它，追蹤記錄亦無法顯示它。
- **`modern_peer.py`.** 它需要 Python SDK。此測試套件使用
  標準程式庫 `auth_error_peer.py` ，並以權杖作為現代對等端，因此
  你無需為 Python 安裝任何東西。
- **Python 的其他檢查.** `RegistrationTests` 會檢查 Python 伺服器的
  `x-mcp-header` 註冊，並且
  `test_fresh_captures_match_the_committed_traces` 使用 Python SDK 重新記錄逐字記錄
  。此測試套件只測試用戶端，不包含這兩項功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->