# TypeScript 中的舊版對等端練習

> 本課程的目標是 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程舊版對等端/現代版對等端練習的 TypeScript 版本。
您會將官方 TypeScript 用戶端連線至與
[Python 解答](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 相同的凍結對等端，然後從線路記錄證明實際執行了哪個通訊協定
版本。測試會顯示 SDK 2.4.0 在何處退回至 2025-11-25、何處拒絕，以及如何讓未提示的降級失敗。
它會拒絕，以及如何讓未提示的降級失敗。

請先閱讀 [課程](../../README.md) 以及
[TypeScript 遷移卡](../../cards/typescript.md) 。它們會說明
這個測試套件所檢查的規則。

## 準備事項

- Node.js 26.14.0。
- 您的電腦上需有 Python 3.10 或更新版本，且 `PATH` 名稱為 `python`。對等端只使用
  Python 標準程式庫，因此不需要為它們安裝任何項目。如果您的
  直譯器名稱是 `python3`，請設定 `PYTHON=python3` ，再執行
  測試。

用戶端 `@modelcontextprotocol/client` 固定使用 2.4.0。TypeScript
固定使用 6.0.3，而 `@types/node` 固定使用 26.0.0。此 `cross-spawn` 覆寫固定了上游
7.1.1 版發行提交，採用 `f408280b07671b1c24d22c7282259016da80403a`,
與相同的儲存庫慣例，這也是 [無狀態核心解答](../../../17-stateless-core/solution/typescript/README.md)
所使用的慣例。npm 會檢查鎖定檔的封存完整性。

## 執行測試

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期 `tests 30`, `pass 30` 和 `fail 0` 會在 15 秒內完成。每項測試都會
啟動自己的對等端程序，並在測試結束時將其停止。

## 測試套件的運作方式

測試不包含 MCP 伺服器。它們會啟動來自
`../python` 的 Python 對等端，並使用 `python <peer>.py`:

| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回應。 `-32022`. |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 已停止、保持靜默或輸出垃圾資料的對等端。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 回應。 |

中的輔助程式 `src` 負責實驗的工作：

- `trace.ts` 記錄每則 JSON-RPC 訊息，無論是透過 stdio (`recordTransport`) 或
  HTTP (`recordingFetch`). `proveRevision()` 僅根據追蹤記錄判斷
  實際執行的版本。 `requireModern()` 除非 `SilentDowngradeError` 否則會擲出錯誤
  追蹤記錄顯示成功的 `server/discover` ，而且之後的每個請求
  都帶有 `2026-07-28` 於 `_meta`中。可將它用作 CI 防護機制。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是
  的空白子類別 `StdioClientTransport`。SDK 2.4.0 只會在基底類別上，透過
  短暫存在的同級程序執行 stdio 探測，因此子類別會讓
  探測留在工作階段的程序中，讓追蹤記錄可以看見它。
- `outcomes.ts` 會在 `unsupported` 對等端未宣告某項
  功能或未列出工具時回報，不會送出請求。它會在請求已送出並造成錯誤時回報
  `failed` 。
- `policy.ts` 包含實驗的權限規則，詳見
  [觀察到的 SDK 行為](#observed-sdk-behavior).

## 各項測試的證明內容

測試名稱以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 自動模式下的 2026-07-28 對等端 > 會探索出 2026-07-28、絕不傳送 initialize，並取得符合結構描述的有效結構化內容 | `mode: 'auto'` 會提供 `getProtocolEra() === 'modern'` 和 `2026-07-28`。追蹤記錄中 `server/discover`, `tools/list`, `tools/call`，每個請求都帶有 `2026-07-28` 於 `_meta`，而且 `requireModern()` 會成功。 | stdio：支援雙世代的用戶端 "**SHOULD** 先以 `server/discover` 進行探測，再傳送任何其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動模式下的 2026-07-28 對等端 > 會使用基底 StdioClientTransport，在同級程序上進行探測，因此工作階段追蹤記錄無法證明使用的是哪個世代 | 使用基底 `StdioClientTransport`時，工作階段追蹤記錄會從 `tools/list`開始，因此 `proveRevision()` 會指出 `unproven` ，並 `requireModern()` 擲出錯誤，即使 `getProtocolEra()` 指出 `modern`. | 實作練習：從記錄的線路證明使用的世代 |
| 自動模式下的 2025-11-25 對等端 > 如果伺服器的 server/discover 遭遇 method-not-found、invalid-params、由實作定義的錯誤，或空結果，就會退回至 initialize (4 項測試) | `-32601`, `-32602`, `-32000` 以及空結果都會退回至 `initialize` ，發生於 `2025-11-25`。呼叫仍然有效，而 `requireModern()` 會擲出錯誤。 | stdio：「退回機制 **MUST NOT** 以某個特定錯誤碼為判斷依據」 |
| 自動模式下的 2025-11-25 對等端 > 當基底 StdioClientTransport 在同級程序上進行探測時，會顯示 initialize，但不會顯示探測 | 使用同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 和 `notifications/initialized` ，但沒有 `server/discover`. | 實作練習，同上 |
| 未提示的降級會失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼 `EraNegotiationFailed`拒絕。只有 `server/discover` 已送出。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)，現代用戶端對上舊版伺服器：「在 stdio 上，用戶端 **SHOULD** 先傳送 `server/discover` ，以確保確定性地失敗」 |
| 未提示的降級會失敗 > 使用同級程序探測時，固定版本模式絕不會啟動工作階段自己的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本管理，同上 |
| 未提示的降級會失敗 > 預設模式不進行探測，而是使用 2025-11-25；追蹤記錄防護機制會抓出這種情況 | 預設模式會 (`'legacy'`) 先傳送 `initialize` ，並以 `2025-11-25`建立連線，且呼叫成功。只有 `requireModern()` 會注意到。 | 實作練習：實驗的追蹤記錄防護機制 |
| 未提示的降級會失敗 > 預設模式遇到僅支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會以 `initialize` 和 `UnsupportedProtocolVersionError` (`-32022`) 拒絕，因此 `supported: ['2026-07-28']`會拒絕。 `connect()` 拒絕。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：舊版用戶端對上現代伺服器時會失敗，錯誤碼由實作定義。僅支援現代版本的伺服器 "**SHOULD** 在回傳給 `initialize` 請求的任何錯誤中，列出其支援的通訊協定版本」 |
| 從未回應探測的對等端 > 在自動模式下，stdio 探測逾時 500 毫秒後會將其視為舊版 | 若在 `probe.timeoutMs` 內沒有回覆，就會退回至 `initialize`. | stdio：「在合理的逾時時間內沒有回應：伺服器是舊版」 |
| 從未回應探測的對等端 > 在固定版本模式下會直接失敗，而非退回舊版 | 相同的無回應在固定版本模式下會以 `EraNegotiationFailed` 拒絕。 | 版本管理，同上：確定性地失敗 |
| 從未回應探測的對等端 > 對等端已停止時，會在限定時間內失敗 (靜默或輸出垃圾資料) | 已停止的對等端會以 `SdkError` 代碼 `RequestTimeout` 在探測和請求逾時時間內拒絕。追蹤記錄保持 `unproven`. | 實作練習：為每次等待設定時間上限 |
| 在 Streamable HTTP 上，驗證永遠不會決定使用哪個世代 > 探測時收到 401 會拒絕連線() 且絕不傳送 initialize | 收到 401 會以 `SdkHttpError` 代碼 `ClientHttpAuthentication`拒絕，狀態為 401。唯一的 HTTP 往返就是探測。 | 實作練習：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而不是版本管理 |
| 在 Streamable HTTP 上，驗證永遠不會決定使用哪個世代 > 探測時收到帶有 insufficient_scope 的 403 會以 InsufficientScopeError 傳出，且絕不傳送 initialize | 帶有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 會以 `InsufficientScopeError`拒絕；它不是 `SdkError`。沒有 `initialize`. | 同上 |
| 在 Streamable HTTP 上，驗證永遠不會決定使用哪個世代 > 探測時收到未附帶標頭的 403，會以 ClientHttpForbidden 拒絕 | 未附帶該標頭的 403 會以 `SdkHttpError` 代碼 `ClientHttpForbidden`拒絕。測試使用本機 `fetch` 替身。 | 同上 |
| 在 Streamable HTTP 上，服務中斷不代表世代資訊 > 探測時收到 500 會以 EraNegotiationFailed 拒絕 | 收到 500 會以 `SdkHttpError` 代碼 `EraNegotiationFailed`拒絕，狀態為 500。使用替身。 | 實作練習：服務中斷不代表世代資訊 |
| 在 Streamable HTTP 上，服務中斷不代表世代資訊 > 探測逾時仍未收到回應，會以 RequestTimeout 拒絕 | 探測無回應會以 `SdkError` 代碼 `RequestTimeout` 拒絕。它不會退回舊版。使用替身。 | 同上 |
| 探測時收到空的 400 > 在自動模式下會退回至 2025-11-25 | 空的 400 會退回至 `initialize`，接著 `tools/list` 和 `tools/call` 都會成功。 | Streamable HTTP：收到 400 時，用戶端 "**SHOULD** 檢查回應本文」；本文為空表示「退回至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測時收到空的 400 > 在固定版本模式下會失敗，而非退回舊版 | 相同的 400 會以 `EraNegotiationFailed` 拒絕。 | 同上 |
| 不支援不等於失敗 > 將缺少的功能和工具回報為不支援，不會送出相關請求 | `resources` 和 `get_alerts` 都屬於 `unsupported`。 `resources/list` 和 `tools/call` 都不會送出。 | 實作練習：不支援和失敗需要不同的修正方式 |
| 權限錯誤代表失敗，絕不能降級 > 遭拒的 tools/呼叫會判定為失敗，且工作階段仍使用 2026-07-28 | `-32010` 在 `tools/call` 中 `failed`，使用的世代仍是 `modern`，而且不會送出 `initialize` 。提供權杖後，呼叫就會 `ok`. | 實作練習：修正憑證，絕不降級 |
| 權限錯誤代表失敗，絕不能降級 > SDK 2.4.0 自動模式會將 stdio 探測遭拒視為舊版，並傳送 initialize | 使用 `--guard-discover`時，探測會收到 `-32010`，而 `'auto'` 仍會傳送 `initialize` 。記錄 SDK 行為。 | 依 stdio 規範原文：「任何其他錯誤……伺服器都是舊版」 |
| 權限錯誤代表失敗，絕不能降級 > 實驗的防護機制會在 initialize 之前攔截遭拒的 stdio 探測 | `refusePermissionFallback()` 會以 `connect()` 拒絕，並在 `PermissionDeniedError` 之前阻止 `initialize` 送出。 | 實作練習：實驗刻意偏離規範原文之處 |
| 權限錯誤代表失敗，絕不能降級 > 固定版本模式也會在 initialize 之前攔截遭拒的 stdio 探測 | 固定版本模式會以 `EraNegotiationFailed`拒絕，且只有 `server/discover` 已送出。 | 版本管理，同上：確定性地失敗 |
| 會破壞輸出結構描述的結構化內容 > 會被用戶端拒絕，並回報為失敗 (現代、舊版) | 使用 `--bad-output`, `callTool()` 會擲回 `ProtocolError` `-32602` 「Structured content does not match the tool's output schema」，兩個時代皆如此。錯誤內容已傳送到線路上，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」；而「用戶端 <strong>應</strong> 依此結構描述驗證結構化結果」 |
| 會破壞輸出結構描述的結構化內容 > 在 callTool() 先於 listTools 執行時，SDK 2.4.0 不會檢查() | 若沒有較早的 `listTools()`, `callTool()` 呼叫，便會不帶錯誤地傳回錯誤內容。記錄 SDK 行為。 | 同上 |

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0
以及 Windows 上的 Python 3.13.14 執行測試的結果。

- **stdio 探測會在同級程序中執行.** 基本
  `StdioClientTransport` 探測會在短暫執行的第二個程序中進行，因此你的
  工作階段追蹤記錄中永遠不會顯示 `server/discover`。如果你需要在同一份追蹤記錄中進行探測，請使用子類別，例如
  `InPlaceStdioClientTransport`。
- **HTTP 驗證永遠不會選取某個時代.** 401 會得到
  `SdkHttpError(ClientHttpAuthentication)` 而單獨的 403 會得到
  `SdkHttpError(ClientHttpForbidden)`。帶有
  `error="insufficient_scope"` 的 403 則會得到 `InsufficientScopeError` ：如果你未設定
  OAuth 提供者，傳輸層的範圍升級路徑會擲回此錯誤，而錯誤會
  原封不動地傳到 `connect()` 。如果
  你會處理 403，請同時捕捉這兩種情況。Python SDK 2.3.0 遇到單獨的 401 時會改用備援方式；TypeScript SDK
  2.4.0 則不會。
- **stdio 探測中的權限錯誤確實會選取某個時代.** `'auto'`
  會將 `-32010` 視同其他無法辨識的錯誤，並傳送 `initialize`.
  這符合 stdio 規則的字面要求，但會掩蓋真正的問題。
  請使用固定模式，或像 `refusePermissionFallback()`.
- **輸出驗證需要預先暖機快取.** `callTool()` 會檢查
  `structuredContent` 與 `outputSchema` 先前由
  `listTools()`快取的項目，兩個時代皆如此。若未呼叫該項目，就不會進行驗證。這就是
  會 `tryTool()` 先列出工具的原因。
- **stdio 探測遇到失去回應的對等端時會收到 `initialize`.** stdio 探測沒有回應
  代表舊版，因此 `'auto'` 會傳送 `initialize` 接著逾時，並出現
  `RequestTimeout`。傳入 `{ timeout }` 給 `connect()` 即可限制等待時間。

## 未涵蓋項目

**未經驗證:**

- **Linux 和 macOS.** 測試套件只在 Windows 上執行。範例 CI 會在
  Linux 上執行此測試，但目前還沒有任何 CI 執行過它。
- **該 `-32022` 修正性重試.** Python 測試套件會檢查用戶端是否
  在協商版本後，以該版本重試一次 `-32022`。此移植版本不會這麼做，因為
  這需要用戶端先提供一個未知版本。SDK 的
  `supportedProtocolVersions` 選項或許能允許這種情況，但尚未測試。
- **`-32020` 和 `-32021` 在探測中的情況.** 沒有任何凍結版本的對等端會傳送這些內容，因此尚未實際執行 SDK 對它們的
  處理方式。
- **公開 `npm ci`.** 鎖定檔記錄了內部 npm 代理伺服器，其他已提交的鎖定檔也使用該代理伺服器。
  其他已提交的鎖定檔所使用的內部 npm 代理伺服器。 `npm ci` 從公開登錄站取得的內容尚未
  執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->