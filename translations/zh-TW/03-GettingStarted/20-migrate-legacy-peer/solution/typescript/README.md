# TypeScript 舊版對等端練習

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程舊版對等端／/新版對等端練習的 TypeScript 版本。
你會將官方 TypeScript 用戶端連線至相同的凍結對等端，而
[Python 解答](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 會使用這些對等端，接著從線路上的資料證明執行的是哪個通訊協定
修訂版。測試會顯示 SDK 2.4.0 在哪些情況會退回至 2025-11-25、在哪些情況會拒絕連線，以及
如何讓靜默降級以失敗告終。

請先閱讀 [課程](../../README.md) 和
[TypeScript 遷移指南](../../cards/typescript.md) 。這些內容會說明
本測試套件驗證的規則。

## 需求

- Node.js 26.14.0。
- Python 3.10 或更新版本，並在你的 `PATH` 設為 `python`。對等端只使用
  Python 標準函式庫，因此不需要為它們安裝任何東西。如果你的
  直譯器名稱是 `python3`，請在執行 `PYTHON=python3` 之前設定
  測試。

用戶端 `@modelcontextprotocol/client` 固定使用 2.4.0。TypeScript
固定使用 6.0.3，而 `@types/node` 固定使用 26.0.0。 `cross-spawn` override 固定使用
上游 7.1.1 發行版的提交 `f408280b07671b1c24d22c7282259016da80403a`,
，遵循與 [無狀態核心解答](../../../17-stateless-core/solution/typescript/README.md)
相同的存放庫慣例。npm 會檢查鎖定檔中的封存完整性。

## 執行測試

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期 `tests 30`, `pass 30` 和 `fail 0` 會在 15 秒內完成。每項測試
都會啟動自己的對等端程序，並在測試結束時停止它。

## 測試套件的運作方式

測試不包含 MCP 伺服器。它們會從
`../python` 啟動 Python 對等端， `python <peer>.py`:

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回應 `-32022`. |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會依照所選方式回應 `server/discover`. |
| `broken_peer.py` | 已停止運作的對等端，保持靜默或輸出垃圾資料。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 `server/discover` 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 |

中的輔助程式 `src` 負責執行實驗工作：

- `trace.ts` 記錄每則 JSON-RPC 訊息，無論是透過 stdio (`recordTransport`) 或
  HTTP (`recordingFetch`). `proveRevision()` 僅根據追蹤記錄判斷
  執行的是哪個修訂版。 `requireModern()` 會擲回例外 `SilentDowngradeError` 除非
  追蹤記錄顯示成功的 `server/discover` 而且之後的每個請求
  都帶有 `2026-07-28` 於 `_meta`中。可將它用作 CI 防護。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是
  的空白 `StdioClientTransport`子類別。SDK 2.4.0 只會在基底類別上，透過
  短暫存活的同級程序執行 stdio 探測，因此此子類別會讓
  探測留在工作階段的程序中，追蹤記錄便能觀察到它。
- `outcomes.ts` 會回報 `unsupported` 對等端未公告
  功能或未列出工具的情況，不會送出請求。若請求已送出但失敗，則會回報
  `failed` 請求已送出但失敗的情況。
- `policy.ts` 包含實驗室的權限規則，說明於
  [觀察到的 SDK 行為](#observed-sdk-behavior).

## 各項測試的證明內容

測試名稱以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 自動模式中的 2026-07-28 對等端 > 會探索到 2026-07-28，絕不傳送 initialize，並取得符合結構描述的有效結構化內容 | `mode: 'auto'` 會提供 `getProtocolEra() === 'modern'` 以及 `2026-07-28`。追蹤記錄為 `server/discover`, `tools/list`, `tools/call`，每個請求都帶有 `2026-07-28` 於 `_meta`，而且 `requireModern()` 會成功。 | stdio：跨兩個時代的用戶端 "**SHOULD** 先使用 `server/discover` 進行探測，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動模式中的 2026-07-28 對等端 > 會使用基底 StdioClientTransport，在同級程序上進行探測，因此工作階段追蹤記錄無法證明所用時代 | 使用基底 `StdioClientTransport`時，工作階段追蹤記錄會從 `tools/list`開始，因此 `proveRevision()` 會指出 `unproven` 並擲回例外，即使 `requireModern()` 指出 `getProtocolEra()` 也一樣 `modern`. | 實作練習：從你記錄的線路資料證明所用時代 |
| 自動模式中的 2025-11-25 對等端 > 會在伺服器/discover 遇到 method-not-found、invalid-params、由實作定義的錯誤或空結果時，退回至 initialize (4 項測試) | `-32601`, `-32602`, `-32000` 以及空結果都會退回至 `initialize` 於 `2025-11-25`。呼叫仍然成功，而 `requireModern()` 會擲回例外。 | stdio：「回退 **MUST NOT** 取決於某個特定錯誤碼」 |
| 自動模式中的 2025-11-25 對等端 > 會在基底 StdioClientTransport 於同級程序上進行探測時顯示 initialize，但追蹤記錄中看不到探測 | 使用同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 和 `notifications/initialized` ，但沒有 `server/discover`. | 同上，實作練習 |
| 靜默降級會失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼 `EraNegotiationFailed`拒絕。只有 `server/discover` 已送出。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：新版用戶端連線至舊版伺服器：「在 stdio 上，用戶端 **SHOULD** 先傳送 `server/discover` 以確保失敗結果具決定性」 |
| 靜默降級會失敗 > 使用同級程序探測時，固定版本模式完全不會啟動工作階段自己的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本管理，同上 |
| 靜默降級會失敗 > 預設模式不進行探測，會使用 2025-11-25，而追蹤記錄防護會偵測到此情況 | 預設模式 (`'legacy'`) 會先傳送 `initialize` ，並以 `2025-11-25`建立連線，而且呼叫成功。只有 `requireModern()` 會注意到。 | 實作練習：實驗室的追蹤記錄防護 |
| 靜默降級會失敗 > 預設模式連線至僅支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會以 `initialize` 及 `UnsupportedProtocolVersionError` (`-32022`) 拒絕，因此 `supported: ['2026-07-28']`會拒絕。 `connect()` 版本管理 | [：舊版用戶端連線至新版伺服器時會失敗，錯誤碼由實作定義。僅支援新版的伺服器](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)SHOULD "<strong>在回應</strong> 請求時，於傳回的任何錯誤中指出支援的通訊協定版本」 `initialize` 從未回應探測的對等端 |
| 在自動模式下，stdio 探測逾時 500 毫秒後會視為舊版 > 在 | 內沒有回覆 `probe.timeoutMs` 會退回至 `initialize`. | stdio：「未在合理的逾時時間內回應：伺服器為舊版」 |
| 從未回應探測的對等端 > 在固定版本模式下會失敗，而非退回舊版 | 相同的靜默情況在固定版本模式下會以 `EraNegotiationFailed` 拒絕。 | 版本管理，同上：確保失敗結果具決定性 |
| 從未回應探測的對等端 > 在對等端停止運作時，會於時限內失敗 (保持靜默或輸出垃圾資料) | 已停止運作的對等端會以 `SdkError` 代碼 `RequestTimeout` 在探測與請求逾時期限內拒絕。追蹤記錄保持 `unproven`. | 實作練習：為每次等待設定時限 |
| 透過 Streamable HTTP，驗證不會選擇通訊協定時代 > 探測收到 401 時會拒絕連線() 且絕不傳送 initialize | 收到 401 時會以 `SdkHttpError` 代碼 `ClientHttpAuthentication`拒絕，狀態碼為 401。唯一的 HTTP 交換就是探測。 | 實作練習：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本管理 |
| 透過 Streamable HTTP，驗證不會選擇通訊協定時代 > 探測收到帶有 insufficient_scope 的 403 時會以 InsufficientScopeError 向外拋出，且絕不傳送 initialize | 收到帶有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 時會以 `InsufficientScopeError`拒絕，這不是 `SdkError`。沒有 `initialize`. | 同上 |
| 透過 Streamable HTTP，驗證不會選擇通訊協定時代 > 探測收到未附帶任何標頭的 403 時會以 ClientHttpForbidden 拒絕 | 收到未附帶該標頭的 403 時會以 `SdkHttpError` 代碼 `ClientHttpForbidden`拒絕。測試會使用本機 `fetch` 替身來回應探測。 | 同上 |
| 透過 Streamable HTTP，驗證服務中斷並非通訊協定時代的證據 > 探測收到 500 時會以 EraNegotiationFailed 拒絕 | 收到 500 時會以 `SdkHttpError` 代碼 `EraNegotiationFailed`拒絕，狀態碼為 500。使用替身。 | 實作練習：服務中斷不是通訊協定時代的證據 |
| 透過 Streamable HTTP，驗證服務中斷並非通訊協定時代的證據 > 探測逾時期限內沒有回應時，會以 RequestTimeout 拒絕 | 探測逾時時會以 `SdkError` 代碼 `RequestTimeout` 透過 HTTP 拒絕。它不會退回舊版。使用替身。 | 同上 |
| 探測收到空白的 400 > 在自動模式下會退回至 2025-11-25 | 收到空白的 400 時會退回至 `initialize`，接著 `tools/list` 和 `tools/call` 都會成功。 | Streamable HTTP：收到 400 時，用戶端 "**SHOULD** 檢查回應本文」；空白本文表示「退回至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測收到空白的 400 > 在固定版本模式下會失敗，而非退回舊版 | 相同的 400 會以 `EraNegotiationFailed` 在固定版本模式下拒絕。 | 同上 |
| 不支援不等於失敗 > 會將缺少功能與缺少工具回報為不支援，而不會送出請求 | `resources` 和 `get_alerts` 都會是 `unsupported`。 `resources/list` 和 `tools/call` 都不會送出。 | 實作練習：不支援與失敗需要不同的修正方式 |
| 權限錯誤代表失敗，絕不可降級 > 遭拒的 tools/呼叫會失敗，而工作階段會維持在 2026-07-28 | `-32010` 上的 `tools/call` 為 `failed`，所用時代仍維持 `modern`，而且不會送出。使用權杖時，呼叫會 `initialize` 實作練習：修正認證資訊，絕不降級 `ok`. | 權限錯誤代表失敗，絕不可降級 |
| SDK 2.4.0 自動模式會將遭拒的 stdio 探測視為舊版，並傳送 initialize > 使用 | 時，探測會收到 `--guard-discover`，而 `-32010`仍會傳送 `'auto'` 。記錄 SDK 行為。 `initialize` stdio，依字面解讀：「任何其他錯誤……伺服器都是舊版」 | 權限錯誤代表失敗，絕不可降級 |
| 實驗室防護會在 initialize 之前攔截遭拒的 stdio 探測 > 會以 | `refusePermissionFallback()` 拒絕 `connect()` ，並在送出 `PermissionDeniedError` 之前 `initialize` 。 | 實作練習：實驗室刻意不遵循字面規定之處 |
| 權限錯誤代表失敗，絕不可降級 > 固定版本模式也會在 initialize 之前攔截遭拒的 stdio 探測 | 固定版本模式會以 `EraNegotiationFailed`拒絕，而且只有 `server/discover` 已送出。 | 版本管理，同上：確保失敗結果具決定性 |
| 不符合輸出結構描述的結構化內容 > 會遭用戶端拒絕，並回報為失敗 (現代版、舊版) | 使用 `--bad-output`, `callTool()` 會擲出 `ProtocolError` `-32602` 「結構化內容不符合工具的輸出結構描述」，兩個版本世代皆如此。錯誤內容已傳送到線路上，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「伺服器 **MUST** 提供符合此結構描述的結構化結果」以及「用戶端 **SHOULD** 根據此結構描述驗證結構化結果」 |
| 不符合輸出結構描述的結構化內容 > 在 SDK 2.4.0 中，若 callTool() 在 listTools 之前執行，就不會進行檢查() | 若沒有先前的 `listTools()`, `callTool()` 呼叫，則會直接傳回錯誤內容，不會產生錯誤。記錄 SDK 的行為。 | 同上 |

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0
和 Python 3.13.14 在 Windows 上執行的測試。

- **stdio 探測會在同級程序中執行.** 基底類別
  `StdioClientTransport` 會在存續時間很短的第二個程序上進行探測，因此你的
  工作階段追蹤記錄永遠不會顯示 `server/discover`。若要讓探測出現在同一份追蹤記錄中，請使用子類別，例如
  `InPlaceStdioClientTransport`，如果你需要讓探測出現在同一份追蹤記錄中。
- **HTTP 驗證永遠不會選擇版本世代.** 401 會回傳
  `SdkHttpError(ClientHttpAuthentication)` 而不帶內容的 403 會回傳
  `SdkHttpError(ClientHttpForbidden)`。帶有
  `error="insufficient_scope"` 的 403 則會回傳 `InsufficientScopeError` ；而
  傳輸層的 scope 升級路徑會在你尚未設定
  OAuth 提供者時擲出此錯誤，而錯誤會原封不動地傳到 `connect()` 。如果你要處理 403，兩種情況都要攔截。
  Python SDK 2.3.0 遇到不帶內容的 401 時會回退；TypeScript SDK
  2.4.0 則不會。
- **stdio 探測的權限錯誤會選擇版本世代.** `'auto'`
  會將 `-32010` 視為其他未識別錯誤，並傳送 `initialize`.
  這符合 stdio 規則的字面要求，但會掩蓋真正的問題。
  請使用固定模式，或使用類似 `refusePermissionFallback()`.
- **輸出驗證需要暖快取.** `callTool()` 會檢查
  `structuredContent` 是否符合 `outputSchema` 先前呼叫所快取的
  `listTools()`，兩個版本世代皆如此。若未先呼叫該方法，就不會進行驗證。這就是
  為什麼 `tryTool()` 會先列出工具。
- **stdio 對端程序已停止時會等到 `initialize`.** stdio 探測沒有回應
  代表舊版，因此 `'auto'` 會傳送 `initialize` 接著會逾時，並回報
  `RequestTimeout`。請將 `{ timeout }` 傳給 `connect()` 以限制等待時間。

## 未涵蓋

**未經驗證:**

- **Linux 和 macOS.** 測試套件只在 Windows 上執行過。範例 CI 會在
  Linux 上執行測試套件，但目前還沒有任何 CI 執行過它。
- **此 `-32022` 修正性重試.** Python 測試套件會檢查用戶端是否
  在收到 `-32022`後，以雙方共同支援的版本重試一次。此移植版本沒有這麼做，因為
  這需要用戶端先提供一個未知版本。SDK 的
  `supportedProtocolVersions` 選項或許能做到，但尚未測試。
- **`-32020` 以及 `-32021` 在探測時.** 沒有凍結的對端會傳送這些內容，因此
  未執行 SDK 對它們的處理方式。
- **公開 `npm ci`.** 鎖定檔記錄了其他已提交的鎖定檔所使用的內部 npm 代理伺服器。
  其他已提交的鎖定檔所使用的 `npm ci` 來自公開登錄庫的版本並未
  執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->