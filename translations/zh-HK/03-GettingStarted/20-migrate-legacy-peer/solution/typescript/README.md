# TypeScript 舊版對等端測試

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是課程中舊版對等端/現代版對等端測試的 TypeScript 版本。
你會將官方 TypeScript 用戶端連接到與
[Python 解決方案](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 相同的固定對等端，然後透過線路記錄證明執行了哪個協定
版本。測試會顯示 SDK 2.4.0 在甚麼情況下會退回至 2025-11-25、甚麼情況下會拒絕連線，以及如何令無聲降級失敗。
，並展示如何令無聲降級失敗。

請先閱讀 [課程](../../README.md) 和
[TypeScript 遷移指南](../../cards/typescript.md) 。它們會說明
這個測試套件檢查的規則。

## 所需項目

- Node.js 26.14.0。
- Python 3.10 或更新版本，並在你的 `PATH` 上以 `python`的名稱提供。對等端只使用
  Python 標準程式庫，因此你毋須為它們安裝任何東西。如果你的
  直譯器名稱是 `python3`，請在執行 `PYTHON=python3` 之前設定
  。

用戶端 `@modelcontextprotocol/client` 固定使用 2.4.0。TypeScript
固定使用 6.0.3，而 `@types/node` 固定使用 26.0.0。 `cross-spawn` 覆寫項目固定使用
上游 7.1.1 發行版的提交版本 `f408280b07671b1c24d22c7282259016da80403a`,
，遵循與 [無狀態核心解決方案](../../../17-stateless-core/solution/typescript/README.md)
相同的儲存庫慣例。npm 會檢查鎖定檔的封存完整性。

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

測試不包含 MCP 伺服器。它們會啟動來自
`../python` 的 Python 對等端，並使用 `python <peer>.py`:

| 對等端 | 說明 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會回傳 `-32010`。它會以 `initialize` 回應 `-32022`. |
| `legacy_peer.py` | 凍結版本的 2025-11-25 stdio 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 已停止回應或會輸出亂碼的對等端。 |
| `http_peer.py` | 凍結版本的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回應 400、401 或 403。 |

中的輔助程式 `src` 會執行實驗的工作：

- `trace.ts` 記錄每則 JSON-RPC 訊息（stdio (`recordTransport`) 或
  HTTP） (`recordingFetch`). `proveRevision()` 只根據追蹤記錄判斷
  執行了哪個版本。 `requireModern()` 會在以下情況擲出例外： `SilentDowngradeError` 除非
  追蹤記錄顯示成功的 `server/discover` 而且之後的每個請求
  都帶有 `2026-07-28` 在 `_meta`中。可用作 CI 防護。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是
  的空白子類別。 `StdioClientTransport`SDK 2.4.0 只會在基底類別上，透過一個
  短暫存在的同級程序執行 stdio 探測，因此子類別會讓
  探測在工作階段使用的程序中執行，追蹤記錄因而可以看到它。
- `outcomes.ts` 會回報 `unsupported` 對等端沒有宣告某項
  能力或列出某個工具的情況，而不會傳送請求。它會在
  `failed` 請求已傳送並失敗時回報。
- `policy.ts` 載有實驗的權限規則，詳見
  [觀察到的 SDK 行為](#observed-sdk-behavior).

## 各項測試的證明內容

測試名稱以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 自動模式下的 2026-07-28 對等端 > 會識別出 2026-07-28，絕不傳送 initialize，並取得符合結構描述的有效結構化內容 | `mode: 'auto'` 會提供 `getProtocolEra() === 'modern'` 及 `2026-07-28`。追蹤記錄會 `server/discover`, `tools/list`, `tools/call`，每個請求都帶有 `2026-07-28` 在 `_meta`中，而且 `requireModern()` 會成功。 | stdio：支援兩個時代的用戶端 "**SHOULD** 先以 `server/discover` 進行探測，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動模式下的 2026-07-28 對等端 > 會使用基底 StdioClientTransport 在同級程序中進行探測，因此工作階段追蹤記錄無法證明所用的版本 | 使用基底 `StdioClientTransport`時，工作階段追蹤記錄會由 `tools/list`開始，因此 `proveRevision()` 會表示 `unproven` 並 `requireModern()` 會擲出例外，儘管 `getProtocolEra()` 表示 `modern`. | 實作練習：從你記錄的線路記錄證明所用版本 |
| 自動模式下的 2025-11-25 對等端 > 會在伺服器的/discover 收到 method-not-found、invalid-params、由實作定義的錯誤，或空結果時，退回至 initialize (4 項測試) | `-32601`, `-32602`, `-32000` 以及空結果都會退回至 `initialize` 在 `2025-11-25`。呼叫仍然有效，而 `requireModern()` 會擲出例外。 | stdio：「退回 **MUST NOT** 以某個特定錯誤代碼為判斷依據」 |
| 自動模式下的 2025-11-25 對等端 > 會在基底 StdioClientTransport 於同級程序中進行探測時，顯示 initialize，卻不顯示探測 | 進行同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 和 `notifications/initialized` ，而且沒有 `server/discover`. | 實作練習，同上 |
| 無聲降級會失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼拒絕連線 `EraNegotiationFailed`。只有 `server/discover` 已傳送。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：現代用戶端連接舊版伺服器：「在 stdio 上，用戶端 **SHOULD** 先傳送 `server/discover` ，以確保失敗可預測」 |
| 無聲降級會失敗 > 使用同級程序探測的固定版本模式，不會啟動工作階段自己的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本管理，同上 |
| 無聲降級會失敗 > 預設模式不作探測便使用 2025-11-25，而追蹤記錄防護會捕捉到這種情況 | 預設模式 (`'legacy'`) 會先傳送 `initialize` ，以 `2025-11-25`連線，而且呼叫有效。只有 `requireModern()` 會察覺到。 | 實作練習：實驗的追蹤記錄防護 |
| 無聲降級會失敗 > 預設模式連接只支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會拒絕 `initialize` ，並回傳 `UnsupportedProtocolVersionError` (`-32022`) 和 `supported: ['2026-07-28']`，因此 `connect()` 會拒絕連線。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：舊版用戶端連接現代伺服器時會失敗，而錯誤代碼由實作定義。只支援現代版本的伺服器 "**SHOULD** 在回傳給 `initialize` 請求的任何錯誤中，列明所支援的協定版本」 |
| 從不回應探測的對等端 > 在自動模式下，stdio 探測逾時 500 毫秒後會被視為舊版 | 在 `probe.timeoutMs` 內沒有回覆時，會退回至 `initialize`. | stdio：「未能在合理的逾時時間內回應：伺服器屬舊版」 |
| 從不回應探測的對等端 > 在固定版本模式下會失敗，而非退回至舊版 | 同樣的無回應會在固定版本模式下以 `EraNegotiationFailed` 拒絕連線。 | 版本管理，同上：確保失敗可預測 |
| 從不回應探測的對等端 > 在對等端已停止時，會於時限內失敗 (無回應或輸出亂碼) | 已停止的對等端會以 `SdkError` 代碼拒絕連線 `RequestTimeout` ，並在探測和請求的逾時時間內完成。追蹤記錄會保持 `unproven`. | 實作練習：為所有等待設定時限 |
| 在 Streamable HTTP 上，驗證永遠不會決定協定版本 > 探測收到 401 時會拒絕連線() ，而且不會傳送 initialize | 收到 401 時會以 `SdkHttpError` 代碼拒絕連線 `ClientHttpAuthentication`，狀態碼為 401。唯一的 HTTP 交換是探測。 | 實作練習：401 和 403 屬於 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)問題，而非版本管理問題 |
| 在 Streamable HTTP 上，驗證永遠不會決定協定版本 > 探測收到帶有 insufficient_scope 的 403 時，會以 InsufficientScopeError 擲出例外，而且不會傳送 initialize insufficient_scope 而且不會傳送 initialize | 收到帶有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 時會以 `InsufficientScopeError`拒絕連線，因為它並非 `SdkError`。不會 `initialize`. | 同上 |
| 在 Streamable HTTP 上，驗證永遠不會決定協定版本 > 探測收到不帶標頭的 403 時，會以 ClientHttpForbidden 拒絕連線 | 不帶該標頭的 403 會以 `SdkHttpError` 代碼拒絕連線 `ClientHttpForbidden`。測試會使用本機 `fetch` 替身服務來回應探測。 | 同上 |
| 在 Streamable HTTP 上，服務中斷並非協定版本的證據 > 探測收到 500 時，會以 EraNegotiationFailed 拒絕連線 | 收到 500 時會以 `SdkHttpError` 代碼拒絕連線 `EraNegotiationFailed`，狀態碼為 500。使用替身服務。 | 實作練習：服務中斷並非協定版本的證據 |
| 在 Streamable HTTP 上，服務中斷並非協定版本的證據 > 探測在逾時時間內沒有回應時，會以 RequestTimeout 拒絕連線 | 探測沒有回應時會以 `SdkError` 代碼拒絕連線 `RequestTimeout` （HTTP）。不會退回舊版。使用替身服務。 | 同上 |
| 探測收到空白的 400 > 時，會在自動模式下退回至 2025-11-25 | 空白的 400 會退回至 `initialize`，然後 `tools/list` 和 `tools/call` 都會成功。 | Streamable HTTP：收到 400 時，用戶端 "**SHOULD** 檢查回應本文」；本文為空白即表示「退回至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測收到空白的 400 > 時，固定版本模式會失敗，而非退回舊版 | 同一個 400 會在固定版本模式下以 `EraNegotiationFailed` 拒絕連線。 | 同上 |
| 不支援不等於失敗 > 會將缺少的能力和工具回報為不支援，而不會傳送它們 | `resources` 和 `get_alerts` 都屬於 `unsupported`。兩者都不會 `resources/list` 或 `tools/call` 傳送出去。 | 實作練習：不支援和失敗需要不同的修正方法 |
| 權限錯誤代表失敗，絕不應降級 > 工具遭拒的/呼叫屬於失敗，而工作階段仍使用 2026-07-28 | `-32010` 對 `tools/call` 而言屬於 `failed`，協定版本仍是 `modern`，而且不會 `initialize` 傳送出去。提供權杖後，呼叫會 `ok`. | 實作練習：修正憑證，絕不降級 |
| 權限錯誤代表失敗，絕不應降級 > SDK 2.4.0 的自動模式會將遭拒的 stdio 探測視為舊版，並傳送 initialize | 使用 `--guard-discover`時，探測會收到 `-32010`，而 `'auto'` 仍會傳送 `initialize` 。記錄 SDK 行為。 | stdio 按字面解讀：「任何其他錯誤……伺服器屬舊版」 |
| 權限錯誤代表失敗，絕不應降級 > 實驗的防護會在遭拒的 stdio 探測後、initialize 傳送前停止流程 | `refusePermissionFallback()` 會以 `connect()` 拒絕連線 `PermissionDeniedError` ，並在 `initialize` 傳送之前停止。 | 實作練習：實驗刻意偏離字面規定之處 |
| 權限錯誤代表失敗，絕不應降級 > 固定版本模式也會在遭拒的 stdio 探測後、initialize 傳送前停止流程 | 固定版本模式會以 `EraNegotiationFailed`拒絕連線，而且只有 `server/discover` 已傳送。 | 版本管理，同上：確保失敗可預測 |
| 違反輸出結構描述的結構化內容 > 會被用戶端拒絕，並回報為失敗 (現代、舊版) | 使用 `--bad-output`, `callTool()` 會拋出 `ProtocolError` `-32602` 「結構化內容與工具的輸出結構描述不符」，兩個世代皆如此。錯誤內容已傳送到線上，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」及「用戶端 <strong>應該</strong> 根據此結構描述驗證結構化結果」 |
| 違反輸出結構描述的結構化內容 > 在 callTool() 於 listTools 之前執行時，不會由 SDK 2.4.0 檢查() | 若沒有較早的 `listTools()`, `callTool()` 就會傳回錯誤內容而不報錯。這記錄的是 SDK 的行為。 | 同上 |

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0
及 Python 3.13.14 在 Windows 上進行的測試。

- **stdio 探測會在另一個程序中執行.** 基本
  `StdioClientTransport` 會在短暫執行的第二個程序中進行探測，因此你的
  工作階段的追蹤記錄不會顯示 `server/discover`。如有需要，可使用子類別，例如
  `InPlaceStdioClientTransport`，以便在同一個追蹤記錄中進行探測。
- **HTTP 上的驗證永遠不會選擇世代.** 401 會傳回
  `SdkHttpError(ClientHttpAuthentication)` 而沒有附帶內容的 403 會傳回
  `SdkHttpError(ClientHttpForbidden)`。如果 403 附有
  `error="insufficient_scope"` 則會傳回 `InsufficientScopeError` 而不是：當你尚未設定
  OAuth 提供者時，傳輸層的權限範圍升級路徑會拋出這個錯誤，並且錯誤會原樣傳到
  。如果 `connect()` 你會處理 403，兩種情況都要捕捉。Python SDK 2.3.0 遇到沒有附帶內容的 401 時會退回舊版；TypeScript SDK
  2.4.0 則不會。
  stdio 探測發生權限錯誤時，確實會選擇世代
- **會將.** `'auto'`
  視同其他未識別的錯誤，並傳送 `-32010` 這符合 stdio 規則的字面要求，但會掩蓋真正的問題。 `initialize`.
  使用固定模式，或使用類似
  的防護措施。 `refusePermissionFallback()`.
- **輸出驗證需要先暖好快取.** `callTool()` 會根據較早一次
  `structuredContent` 快取的 `outputSchema` 檢查
  `listTools()`；兩個世代皆如此。若沒有呼叫該方法，就不會進行驗證。這就是
  會先列出工具的原因。 `tryTool()` stdio 探測遇到已失效的對端時，會到達
- **stdio 探測沒有回應 `initialize`.** 代表舊版，因此
  會傳送 `'auto'` ，然後逾時並回報 `initialize` 。傳入
  `RequestTimeout`給 `{ timeout }` ，即可為這段等待時間設限。 `connect()` 未涵蓋的項目

## 未經驗證

**Linux 和 macOS:**

- **測試套件只在 Windows 上執行。Sample CI 會在.** Linux 上執行該測試套件，但目前尚未有任何 CI 執行過它。
  該
- **修正性重試 `-32022` Python 測試套件會檢查用戶端是否.** 在收到
  後，以雙方都支援的版本重試一次。這個移植版本不會這樣做，因為 `-32022`它需要一個會先提供未知版本的用戶端。SDK 的
  選項或許可以做到，但我們沒有測試。
  `supportedProtocolVersions` 以及
- **`-32020` 在探測時傳送的內容 `-32021` 沒有任何已凍結的對端會傳送這些內容，因此.** SDK 對它們的處理方式並未經過測試。
  公開登錄檔
- **鎖定檔記錄了內部 npm 代理伺服器；其他已提交的鎖定檔也使用該代理伺服器。 `npm ci`.** 沒有從公開登錄檔執行
  測試。 `npm ci` 公開
  鎖定檔記錄了內部 npm 代理伺服器；其他已提交的鎖定檔也使用該代理伺服器。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->