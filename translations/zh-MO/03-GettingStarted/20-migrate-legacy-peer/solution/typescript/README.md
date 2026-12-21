# TypeScript 舊版對等端練習

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程舊版對等端/現代版對等端練習的 TypeScript 版本。
你會將官方 TypeScript 用戶端連接至相同的凍結對等端，而
[Python 解答](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 會使用這些對等端，然後根據線路記錄證明執行的是哪個協定
版本。測試會展示 SDK 2.4.0 在哪些情況下會回退至 2025-11-25、在哪些情況下會拒絕連線，以及如何令靜默降級失敗。
它會拒絕連線，以及如何令靜默降級失敗。

請先閱讀 [課程](../../README.md) 以及
[TypeScript 遷移指南](../../cards/typescript.md) 。它們會解釋
本測試套件檢查的規則。

## 所需項目

- Node.js 26.14.0。
- Python 3.10 或更新版本，並且在你的 `PATH` 作為 `python`。對等端只會使用
  Python 標準程式庫，因此你無須為它們安裝任何東西。如果你的
  直譯器名為 `python3`，請設定 `PYTHON=python3` ，然後再執行
  測試。

用戶端版本 `@modelcontextprotocol/client` 固定為 2.4.0。TypeScript
固定為 6.0.3，而 `@types/node` 固定為 26.0.0。該 `cross-spawn` 覆寫項固定至
上游 7.1.1 發行版的提交版本，遵循與 `f408280b07671b1c24d22c7282259016da80403a`,
相同的儲存庫慣例，而 [無狀態核心解答](../../../17-stateless-core/solution/typescript/README.md)
亦採用此慣例。npm 會檢查鎖定檔的封存完整性。

## 執行測試

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期 `tests 30`, `pass 30` 和 `fail 0` 會在 15 秒內完成。每項測試
都會啟動自己的對等端程序，並在測試結束時將其停止。

## 測試套件的運作方式

測試不包含 MCP 伺服器。它們會啟動來自
`../python` 的 Python 對等端，並使用 `python <peer>.py`:

| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會傳回 `-32010`。它會以 `initialize` 作出回應 `-32022`. |
| `legacy_peer.py` | 凍結的 2025-11-25 stdio 伺服器。 `--discover-error` 會選擇回應方式 `server/discover`. |
| `broken_peer.py` | 已停止的對等端，不作回應或輸出垃圾資料。 |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 作出回應。 |

中的輔助程式 `src` 負責實驗的工作：

- `trace.ts` 記錄每一則 JSON-RPC 訊息，無論是透過 stdio (`recordTransport`) 還是
  HTTP (`recordingFetch`). `proveRevision()` 只根據追蹤記錄判斷
  執行的是哪個版本。 `requireModern()` 會擲出錯誤 `SilentDowngradeError` 除非
  追蹤記錄顯示成功的 `server/discover` 而且之後的每個請求
  都帶有 `2026-07-28` 於 `_meta`中。可將它用作 CI 防護。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是
  的空子類別。SDK 2.4.0 只會在基底類別上使用短暫存活的同級程序執行 stdio 探測，因此此子類別會讓探測留在工作階段的程序中，令追蹤記錄可以看到它。 `StdioClientTransport`的空子類別。SDK 2.4.0 只會在基底類別上使用短暫存活的同級程序執行 stdio 探測，因此此子類別會讓探測留在工作階段的程序中，令追蹤記錄可以看到它。
  在短暫存活的同級程序上執行探測，但只適用於基底類別，因此此子類別會讓探測留在工作階段的程序中，令追蹤記錄可以看到它。
  而追蹤記錄便能看到探測。
- `outcomes.ts` 會在 `unsupported` 對等端沒有宣告某項功能或列出某個工具時
  作出回報，而不會傳送請求。若請求已送出並導致失敗，它會回報
  `failed` 請求已送出並導致失敗時。
- `policy.ts` 包含實驗室的權限規則，詳情見
  [SDK 行為觀察](#observed-sdk-behavior).

## 各項測試所證明的內容

測試名稱以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 自動模式下的 2026-07-28 對等端 > 會偵測到 2026-07-28，絕不傳送 initialize，並取得符合結構描述的有效結構化內容 | `mode: 'auto'` 會提供 `getProtocolEra() === 'modern'` 和 `2026-07-28`。追蹤記錄 `server/discover`, `tools/list`, `tools/call`，每個請求都帶有 `2026-07-28` 於 `_meta`，而且 `requireModern()` 通過。 | stdio：跨兩個版本時期的用戶端 "<strong>應該</strong> 使用 `server/discover` 進行探測，然後才傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動模式下的 2026-07-28 對等端 > 使用基底 StdioClientTransport 在同級程序上進行探測，因此工作階段追蹤記錄無法證明使用的是哪個版本時期 | 使用基底 `StdioClientTransport`時，工作階段追蹤記錄會從 `tools/list`開始，因此 `proveRevision()` 會指出 `unproven` ，並 `requireModern()` 擲出錯誤，儘管 `getProtocolEra()` 指出 `modern`. | 實踐：根據你記錄的線路證明版本時期 |
| 自動模式下的 2025-11-25 對等端 > 會在 server discover 遇到 method-not-found、invalid-params、implementation-defined 或空結果時，回退至 initialize/discover 遇到 method-not-found、invalid-params、implementation-defined 或空結果 (4 項測試) | `-32601`, `-32602`, `-32000` 以及空結果，全部都會回退至 `initialize` 於 `2025-11-25`。呼叫仍然成功，而 `requireModern()` 會擲出錯誤。 | stdio：「回退 <strong>不得</strong> 以某一個特定錯誤代碼為依據」 |
| 自動模式下的 2025-11-25 對等端 > 會在基底 StdioClientTransport 於同級程序進行探測時，顯示 initialize，但不會顯示探測 | 使用同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 和 `notifications/initialized` ，但沒有 `server/discover`. | 如上所述的實踐 |
| 靜默降級會失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼 `EraNegotiationFailed`拒絕。只有 `server/discover` 已送出。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)，新版本用戶端對舊版本伺服器：「使用 stdio 時，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保失敗結果具確定性」 |
| 靜默降級會失敗 > 使用同級程序探測時，固定版本模式絕不會啟動工作階段本身的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本管理，如上所述 |
| 靜默降級會失敗 > 預設模式不作探測，會使用 2025-11-25 通訊，而追蹤記錄防護會捕捉到這種情況 | 預設模式 (`'legacy'`) 會先傳送 `initialize` ，並以 `2025-11-25`連線，且呼叫成功。只有 `requireModern()` 會察覺到。 | 實踐：實驗室的追蹤記錄防護 |
| 靜默降級會失敗 > 預設模式面對只支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會拒絕 `initialize` ，錯誤為 `UnsupportedProtocolVersionError` (`-32022`) ，因此 `supported: ['2026-07-28']`會拒絕。 `connect()` 會拒絕。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：舊版本用戶端對新版本伺服器會失敗，錯誤代碼由實作自行定義。只支援新版本的伺服器 "<strong>應該</strong> 在傳回任何錯誤時，列出其支援的協定版本；錯誤對應的 `initialize` 請求」 |
| 未有回應探測的對等端 > 在自動模式下，stdio 探測逾時 500 毫秒後會被視為舊版本 | 在 `probe.timeoutMs` 內沒有回覆，會回退至 `initialize`. | stdio：「在合理的逾時時間內沒有回應：伺服器屬於舊版本」 |
| 未有回應探測的對等端 > 在固定版本模式下會失敗，而不會回退 | 相同的無回應會以 `EraNegotiationFailed` 拒絕固定版本模式。 | 版本管理，如上所述：確保失敗結果具確定性 |
| 未有回應探測的對等端 > 在對等端已停止時會於時限內失敗 (沒有回應、輸出垃圾資料) | 已停止的對等端會以 `SdkError` 代碼 `RequestTimeout` 在探測和請求的逾時時間內拒絕連線。追蹤記錄仍然 `unproven`. | 實踐：為每次等待設定時限 |
| 透過 Streamable HTTP 時，驗證永遠不會選擇協定版本時期 > 探測收到 401 時會拒絕連線() 而且絕不會傳送 initialize | 收到 401 時會以 `SdkHttpError` 代碼 `ClientHttpAuthentication`拒絕，狀態為 401。唯一的 HTTP 往來就是探測。 | 實踐：401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本管理 |
| 透過 Streamable HTTP 時，驗證永遠不會選擇協定版本時期 > 探測收到帶有 insufficient_scope 的 403 時，會以 InsufficientScopeError 向外傳遞，而且絕不會傳送 initialize | 收到帶有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 時會以 `InsufficientScopeError`拒絕，該錯誤並非 `SdkError`。沒有 `initialize`. | 同上 |
| 透過 Streamable HTTP 時，驗證永遠不會選擇協定版本時期 > 探測收到不帶標頭的 403 時，會以 ClientHttpForbidden 拒絕 | 收到不帶該標頭的 403 時，會以 `SdkHttpError` 代碼 `ClientHttpForbidden`拒絕。測試會以本機 `fetch` 替身回應探測。 | 同上 |
| 透過 Streamable HTTP 時，服務中斷不能作為判斷版本時期的證據 > 探測收到 500 時，會以 EraNegotiationFailed 拒絕 | 收到 500 時會以 `SdkHttpError` 代碼 `EraNegotiationFailed`拒絕，狀態為 500。使用替身。 | 實踐：服務中斷不能作為版本時期的證據 |
| 透過 Streamable HTTP 時，服務中斷不能作為判斷版本時期的證據 > 探測在逾時時間內沒有回應時，會以 RequestTimeout 拒絕 | 探測掛起時會以 `SdkError` 代碼 `RequestTimeout` 透過 HTTP 拒絕。它不會回退。使用替身。 | 同上 |
| 探測收到空的 400 回應時 > 自動模式會回退至 2025-11-25 | 空的 400 回應會回退至 `initialize`，然後 `tools/list` 和 `tools/call` 便會成功。 | Streamable HTTP：收到 400 時，用戶端 "<strong>應該</strong> 檢查回應本文」；本文為空即表示「回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測收到空的 400 回應時 > 固定版本模式會失敗，而不會回退 | 相同的 400 回應會以 `EraNegotiationFailed` 拒絕固定版本模式。 | 同上 |
| 不支援不等於失敗 > 會將缺少的功能和缺少的工具回報為不支援，而不會傳送它們 | `resources` 和 `get_alerts` 均屬於 `unsupported`。兩者都不會 `resources/list` 也不會 `tools/call` 送出。 | 實踐：不支援與失敗需要不同的修正方法 |
| 權限錯誤代表失敗，絕不能降級 > 遭拒絕的 tools/呼叫屬於失敗，而工作階段仍維持在 2026-07-28 | `-32010` 上 `tools/call` 為 `failed`，協定版本時期仍維持在 `modern`，而且沒有 `initialize` 送出。提供權杖後，呼叫便會 `ok`. | 實踐：修正認證資料，絕不降級 |
| 權限錯誤代表失敗，絕不能降級 > SDK 2.4.0 自動模式會將遭拒絕的 stdio 探測視為舊版本，並傳送 initialize | 使用 `--guard-discover`時，探測會收到 `-32010`，而 `'auto'` 仍會傳送 `initialize` 。記錄 SDK 行為。 | 按 stdio 字面規則：「任何其他錯誤……伺服器都屬於舊版本」 |
| 權限錯誤代表失敗，絕不能降級 > 實驗室防護會在 initialize 之前攔截遭拒絕的 stdio 探測 | `refusePermissionFallback()` 會以 `connect()` 拒絕 `PermissionDeniedError` ，先於 `initialize` 送出之前。 | 實踐：實驗室刻意偏離字面規則的做法 |
| 權限錯誤代表失敗，絕不能降級 > 固定版本模式也會在 initialize 之前攔截遭拒絕的 stdio 探測 | 固定版本模式會以 `EraNegotiationFailed`拒絕，而且只有 `server/discover` 已送出。 | 版本管理，如上所述：確保失敗結果具確定性 |
| 違反輸出結構描述的結構化內容 > 會被用戶端拒絕，並回報為失敗 (現代、舊版) | 使用 `--bad-output`, `callTool()` 會拋出 `ProtocolError` `-32602` 「Structured content does not match the tool's output schema」，兩種模式皆會如此。錯誤內容已在傳輸中，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」及「用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 |
| 違反輸出結構描述的結構化內容 > 在 callTool() 於 listTools 之前執行時，SDK 2.4.0 不會檢查() | 若沒有較早的 `listTools()`, `callTool()` 會原樣傳回錯誤內容，不會報錯。記錄 SDK 行為。 | 同上 |

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0 進行的測試
以及在 Windows 上使用 Python 3.13.14 進行的測試。

- **stdio 探測會在另一個同級程序中執行.** 基礎
  `StdioClientTransport` 會在短暫執行的第二個程序中進行探測，因此你的
  工作階段的追蹤記錄永遠不會顯示 `server/discover`。如有需要，可使用子類別，例如
  `InPlaceStdioClientTransport`，便可在同一追蹤記錄中進行探測。
- **HTTP 上的驗證永遠不會選擇版本模式.** 401 會傳回
  `SdkHttpError(ClientHttpAuthentication)` 而單獨的 403 會傳回
  `SdkHttpError(ClientHttpForbidden)`。帶有
  `error="insufficient_scope"` 的 403 則會傳回 `InsufficientScopeError` 而非該錯誤：傳輸層的
  scope 升級路徑會在你未設定
  OAuth provider 時拋出該錯誤，而錯誤會原樣傳至 `connect()` 。如果你要一併捕捉
  403。Python SDK 2.3.0 遇到單獨的 401 時會回退；TypeScript SDK
  2.4.0 不會。
- **stdio 探測中的權限錯誤會選擇一個版本模式.** `'auto'`
  會將 `-32010` 視作其他未識別錯誤，並傳送 `initialize`.
  這符合 stdio 規則的字面要求，但會掩蓋真正的問題。
  使用固定模式，或使用類似 `refusePermissionFallback()`.
- **輸出驗證需要已預熱的快取.** `callTool()` 會檢查
  `structuredContent` 對照 `outputSchema` 由較早的
  `listTools()`所快取的結果，兩種模式皆如此。若未呼叫該方法，就不會進行驗證。這就是
  為甚麼 `tryTool()` 會先列出工具。
- **已失效的 stdio 對端會導致 `initialize`.** stdio 探測沒有回應
  表示使用舊版模式，因此 `'auto'` 會傳送 `initialize` 然後因
  `RequestTimeout`而逾時。傳入 `{ timeout }` 至 `connect()` ，以限制等待時間。

## 未涵蓋

**未驗證:**

- **Linux 和 macOS.** 測試套件只在 Windows 上執行。Sample CI 會在 Linux 上執行此套件，
  但目前尚無任何 CI 執行曾執行此測試。
- **該 `-32022` 修正性重試.** Python 測試套件會檢查用戶端是否
  在……之後，以雙方支援的版本重試一次 `-32022`。此移植版本不會這樣做，因為
  這需要用戶端先提供一個未知版本。SDK 的
  `supportedProtocolVersions` 選項或許能做到，但並未測試。
- **`-32020` 及 `-32021` 在探測中.** 沒有任何固定的對端會傳送這些內容，因此
  未測試 SDK 對這些內容的處理方式。
- **公開 `npm ci`.** lockfile 記錄了內部 npm 代理伺服器，而
  其他已提交的 lockfile 亦使用該伺服器。 `npm ci` 從公開 registry 取得的內容並未
  執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->