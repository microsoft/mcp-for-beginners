# TypeScript 舊版對等端練習

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程舊版對等端練習的 TypeScript 版本，/以及新版對等端練習。
你會將官方 TypeScript 用戶端連接至相同的固定對等端，而
[Python 解決方案](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 會使用這些對等端，然後根據通訊內容證明使用了哪個協定
版本。測試會展示 SDK 2.4.0 在哪裏回退至 2025-11-25、在哪裏拒絕連線，以及如何令無聲降級導致測試失敗。
並令無聲降級導致測試失敗。

請先閱讀 [課程](../../README.md) 及
[TypeScript 遷移指南](../../cards/typescript.md) 。兩者會說明
這個測試套件會檢查的規則。

## 所需項目

- Node.js 26.14.0。
- Python 3.10 或更新版本，安裝在你的 `PATH` 上 `python`。對等端只會使用
  Python 標準程式庫，因此無須為它們安裝任何東西。如果你的
  直譯器名稱是 `python3`，請設定 `PYTHON=python3` ，然後再執行
  測試。

用戶端 `@modelcontextprotocol/client` 固定使用 2.4.0。TypeScript
固定使用 6.0.3，而 `@types/node` 固定使用 26.0.0。這項 `cross-spawn` 覆寫會固定使用
上游 7.1.1 版本的提交，遵循 `f408280b07671b1c24d22c7282259016da80403a`,
相同的儲存庫慣例，正如 [無狀態核心解決方案](../../../17-stateless-core/solution/typescript/README.md)
所用的慣例。npm 會檢查鎖定檔中的封存完整性。

## 執行測試

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會在 15 秒內完成 `tests 30`, `pass 30` 及 `fail 0` 。每項測試
都會啟動自己的對等端程序，並在測試結束時將其停止。

## 測試套件的運作方式

測試不會包含 MCP 伺服器，而是啟動來自
`../python` 的 Python 對等端，並使用 `python <peer>.py`:

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會傳回 `-32010`。它會以 `initialize` 作出回應。 `-32022`. |
| `legacy_peer.py` | 固定使用 2025-11-25 的 stdio 伺服器。 `--discover-error` 會選擇回應方式 `server/discover`. |
| `broken_peer.py` | 已停止的對等端，不回應或輸出垃圾資料。 |
| `http_peer.py` | 固定使用 2025-11-25 的 Streamable HTTP 伺服器，以 400、401 或 403 回應 `server/discover` 。 |

中的輔助程式 `src` 會負責實驗中的工作：

- `trace.ts` 記錄每則 JSON-RPC 訊息，無論是透過 stdio (`recordTransport`) 還是
  HTTP (`recordingFetch`). `proveRevision()` 只根據追蹤記錄判斷
  使用了哪個版本。 `requireModern()` 會擲出錯誤 `SilentDowngradeError` 除非
  追蹤記錄顯示成功的 `server/discover` 而且之後每個請求
  都帶有 `2026-07-28` 在 `_meta`中。可將它用作 CI 防護。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是
  的空白 `StdioClientTransport`子類別。SDK 2.4.0 只會在基底類別上，於
  短暫執行的同級程序中進行 stdio 探測，因此子類別會讓
  探測在工作階段的程序中執行，追蹤記錄才能看到它。
- `outcomes.ts` 會在對等端沒有宣告 `unsupported` 能力或列出工具時回報，且不會傳送請求。它會在
  請求已送出並失敗時回報。
  `failed` 保存實驗中的權限規則，詳見
- `policy.ts` 觀察到的 SDK 行為
  [。](#observed-sdk-behavior).

## 每項測試證明的內容

測試名稱會以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 處於自動模式的 2026-07-28 對等端 > 會探索出 2026-07-28，不會傳送 initialize，並取得符合結構描述的結構化內容 | `mode: 'auto'` 提供 `getProtocolEra() === 'modern'` 及 `2026-07-28`。追蹤記錄會 `server/discover`, `tools/list`, `tools/call`，每個請求都帶有 `2026-07-28` 於 `_meta`，而 `requireModern()` 會通過。 | stdio：跨兩個時代的用戶端 "<strong>應該</strong> 先使用 `server/discover` 進行探測，然後才傳送其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 處於自動模式的 2026-07-28 對等端 > 會使用基底 StdioClientTransport，在同級程序中進行探測，因此工作階段追蹤記錄無法證明所用的版本 | 使用基底 `StdioClientTransport`時，工作階段追蹤記錄會從 `tools/list`開始，因此 `proveRevision()` 會指出 `unproven` 並 `requireModern()` 擲出錯誤，儘管 `getProtocolEra()` 會指出 `modern`. | 實踐：根據記錄下來的通訊證明所用版本 |
| 處於自動模式的 2025-11-25 對等端 > 當伺服器的/探索操作收到 method-not-found、invalid-params、由實作定義的錯誤或空結果時，會回退至 initialize (項測試) | `-32601`, `-32602`, `-32000` ，而空結果都會回退至 `initialize` ，在 `2025-11-25`時亦然。呼叫仍然有效，而 `requireModern()` 會擲出錯誤。 | stdio：「回退 <strong>不得</strong> 以某個特定錯誤代碼為依據」 |
| 處於自動模式的 2025-11-25 對等端 > 當基底 StdioClientTransport 在同級程序中探測時，工作階段追蹤記錄會顯示 initialize，卻看不到探測 | 進行同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 及 `notifications/initialized` ，而沒有 `server/discover`. | 實踐，同上 |
| 無聲降級會導致測試失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼 `EraNegotiationFailed`拒絕。只有 `server/discover` 已送出。 | [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：新版用戶端連接舊版伺服器：「在 stdio 上，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保能確定性地失敗」 |
| 無聲降級會導致測試失敗 > 使用同級程序探測時，固定版本模式不會啟動工作階段自己的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本控制，同上 |
| 無聲降級會導致測試失敗 > 預設模式在沒有探測的情況下使用 2025-11-25，而追蹤防護會捕捉到這一點 | 預設模式 (`'legacy'`) 會先傳送 `initialize` ，並以 `2025-11-25`連線，呼叫亦會成功。只有 `requireModern()` 會察覺到。 | 實踐：實驗中的追蹤防護 |
| 無聲降級會導致測試失敗 > 預設模式連接只支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會以 `initialize` 及 `UnsupportedProtocolVersionError` (`-32022`) 拒絕，因此 `supported: ['2026-07-28']`會拒絕連線。 `connect()` 版本控制 | [：「舊版用戶端連接新版伺服器時會失敗，而錯誤代碼由實作定義。只支援新版的伺服器](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)應該 "**在傳回的任何錯誤中列明支援的協定版本，以回應** 請求」 `initialize` 從未回應探測的對等端 |
| 在自動模式下，stdio 探測逾時 500 毫秒後會被視為舊版 > 在 | 內沒有回覆，便會回退至 `probe.timeoutMs` stdio：「在合理的逾時時間內沒有回應：伺服器屬舊版」 `initialize`. | 從未回應探測的對等端 |
| 在固定版本模式下會直接失敗，不會回退 > 同樣的無回應會在固定版本模式下以 | 拒絕。 `EraNegotiationFailed` 版本控制，同上：確保確定性地失敗 | 從未回應探測的對等端 |
| 對等端已停止時，會在時限內失敗 > 無回應或輸出垃圾資料 (已停止的對等端會以) | 代碼 `SdkError` 拒絕，並在探測及請求逾時期限內完成。追蹤記錄會保持 `RequestTimeout` 實踐：為所有等待設定時限 `unproven`. | Streamable HTTP 上的驗證不會用來選擇版本 |
| 探測收到 401 時會拒絕連線 > 並且不會傳送 initialize() 401 會以 | 代碼 `SdkHttpError` 拒絕，狀態為 401。唯一的 HTTP 交換就是探測。 `ClientHttpAuthentication`實踐：401 和 403 來自 | 授權 [，而非版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Streamable HTTP 上的驗證不會用來選擇版本 |
| 探測收到帶有 > 的 403 會以 InsufficientScopeError 傳出，且不會傳送 initialize insufficient_scope 帶有 | 的 403 會以 `WWW-Authenticate: Bearer error="insufficient_scope"` 拒絕，這並非 `InsufficientScopeError`。沒有 `SdkError`與上文相同 `initialize`. | Streamable HTTP 上的驗證不會用來選擇版本 |
| 探測收到沒有標頭的 403 會以 ClientHttpForbidden 拒絕 > 不帶該標頭的 403 會以 | 代碼 `SdkHttpError` 拒絕。測試會以本機 `ClientHttpForbidden`替身 `fetch` 回應探測。 | 與上文相同 |
| Streamable HTTP 上的服務中斷並非版本證據 > 探測收到 500 時會以 EraNegotiationFailed 拒絕 | 500 會以 `SdkHttpError` 代碼 `EraNegotiationFailed`拒絕，狀態為 500。使用替身。 | 實踐：服務中斷並非版本證據 |
| Streamable HTTP 上的服務中斷並非版本證據 > 探測逾時期限內沒有回覆時，會以 RequestTimeout 拒絕 | 探測無回應會以 `SdkError` 代碼 `RequestTimeout` 拒絕 HTTP 請求，不會回退。使用替身。 | 與上文相同 |
| 探測收到空白的 400 > 在自動模式下會回退至 2025-11-25 | 空白的 400 會回退至 `initialize`，然後 `tools/list` 及 `tools/call` 都會成功。 | Streamable HTTP：收到 400 時，用戶端 "<strong>應該</strong> 檢查回應本文」；本文為空即表示「回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測收到空白的 400 > 在固定版本模式下會失敗，不會回退 | 同一個 400 會以 `EraNegotiationFailed` 在固定版本模式下拒絕。 | 與上文相同 |
| 不支援不等於失敗 > 會將缺少的能力和缺少的工具回報為不支援，而不會傳送相關請求 | `resources` 及 `get_alerts` 均屬 `unsupported`。 `resources/list` 和 `tools/call` 都不會送出。 | 實踐：不支援與失敗需要不同的修正方法 |
| 權限錯誤代表失敗，絕不能降級 > 遭拒的 tools/呼叫會被視為失敗，而工作階段會維持在 2026-07-28 | `-32010` 在 `tools/call` 上 `failed`，所用版本會維持 `modern`，而 `initialize` 不會送出。使用權杖後，呼叫會 `ok`. | 實踐：修正憑證，絕不降級 |
| 權限錯誤代表失敗，絕不能降級 > SDK 2.4.0 自動模式會將遭拒的 stdio 探測視為舊版，並傳送 initialize | 使用 `--guard-discover`時，探測會收到 `-32010`，而 `'auto'` 仍會傳送 `initialize` 。記錄 SDK 行為。 | stdio，按字面理解：「任何其他錯誤……伺服器都是舊版」 |
| 權限錯誤代表失敗，絕不能降級 > 實驗防護會在 initialize 之前阻止遭拒的 stdio 探測 | `refusePermissionFallback()` 會以 `connect()` 拒絕，並在 `PermissionDeniedError` 之前阻止傳送 `initialize` 。 | 實踐：實驗刻意偏離字面規定之處 |
| 權限錯誤代表失敗，絕不能降級 > 固定版本模式也會在 initialize 之前阻止遭拒的 stdio 探測 | 固定版本模式會以 `EraNegotiationFailed`拒絕，而只有 `server/discover` 已送出。 | 版本控制，同上：確保確定性地失敗 |
| 不符合輸出結構描述的結構化內容 > 會被用戶端拒絕，並回報為失敗 (現代、舊版) | 使用 `--bad-output`, `callTool()` 會擲出 `ProtocolError` `-32602` 「Structured content does not match the tool's output schema」，在兩個世代中皆如此。錯誤內容已傳送到線路上，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「伺服器 **MUST** 提供符合此結構描述的結構化結果」及「用戶端 **SHOULD** 根據此結構描述驗證結構化結果」 |
| 不符合輸出結構描述的結構化內容 > 在 callTool 執行時，SDK 2.4.0 不會檢查() 在 listTools 執行之前() | 沒有較早的 `listTools()`, `callTool()` 會回傳錯誤內容而不報錯。記錄 SDK 的行為。 | 同上 |

## 觀察到的 SDK 行為

這些結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0 執行的測試
以及在 Windows 上使用 Python 3.13.14 執行的測試。

- **stdio 探測會在同級程序中執行.** 基本
  `StdioClientTransport` 探測會在短暫執行的第二個程序中進行，因此你的
  工作階段的追蹤記錄不會顯示 `server/discover`。如果需要在同一追蹤記錄中執行探測，請使用子類別，例如
  `InPlaceStdioClientTransport`。
- **HTTP 上的驗證永遠不會選擇世代.** 401 會回傳
  `SdkHttpError(ClientHttpAuthentication)` 而單獨的 403 會回傳
  `SdkHttpError(ClientHttpForbidden)`帶有
  `error="insufficient_scope"` 會回傳 `InsufficientScopeError` 則會回傳：傳輸層的
  範圍升級路徑會在你尚未設定
  OAuth 提供者時擲出該錯誤，而錯誤會原樣傳到 `connect()` 。如果
  你處理 403，兩者都要捕捉。Python SDK 2.3.0 遇到單獨的 401 時會回退；TypeScript SDK
  則不會。
- **stdio 探測中的權限錯誤確實會選擇世代.** `'auto'`
  會將 `-32010` 視為任何其他未識別錯誤，並傳送 `initialize`.
  這符合 stdio 規則的字面要求，但會掩蓋真正的問題。
  使用 pin 模式，或使用類似 `refusePermissionFallback()`.
- **輸出驗證需要預熱快取.** `callTool()` 會檢查
  `structuredContent` 是否符合 `outputSchema` 由較早的
  `listTools()`快取，在兩個世代中皆如此。沒有該呼叫，就不會驗證。這就是
  為何 `tryTool()` 會先列出工具。
- **已中斷的 stdio 對等端會導致 `initialize`.** stdio 探測沒有回應
  代表舊版，因此 `'auto'` 會傳送 `initialize` 然後因
  `RequestTimeout`而逾時。傳入 `{ timeout }` 至 `connect()` 以限制等待時間。

## 未涵蓋

**未經驗證:**

- **Linux 和 macOS.** 測試套件只在 Windows 上執行。Sample CI 會在
  Linux 上執行，但目前尚未有任何 CI 執行過它。
- **這個 `-32022` 修正性重試.** Python 測試套件會檢查用戶端是否
  在雙方共同支援的版本上重試一次，重試發生於 `-32022`之後。此移植版本不會這樣做，因為
  這需要用戶端先提供一個未知版本。SDK 的
  `supportedProtocolVersions` 選項或許可以做到，但未有測試。
- **`-32020` 及 `-32021` 在探測時.** 沒有凍結的對等端會傳送這些，因此並未執行
  SDK 對它們的處理。
- **公開 `npm ci`.** 鎖定檔記錄了該
  其他已提交的鎖定檔所用的內部 npm 代理。 `npm ci` 從公開登錄檔取得的
  並未執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->