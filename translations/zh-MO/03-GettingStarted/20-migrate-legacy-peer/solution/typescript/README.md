# TypeScript 中的舊版對等端測試

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是本課程舊版對等端/現代版對等端測試的 TypeScript 版本。
你會將官方 TypeScript 用戶端連線至相同的固定對等端，這些對等端與
[Python 解決方案](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 使用的對等端相同，然後根據線路上的資料證明實際執行的是哪個協定
版本。測試會展示 SDK 2.4.0 在哪些情況下會回退至 2025-11-25、在哪些情況下會拒絕連線，以及如何令靜默降級失敗。
它會拒絕連線，以及如何令靜默降級失敗。

請先閱讀 [課程](../../README.md) 及
[TypeScript 遷移卡](../../cards/typescript.md) ，當中會說明
本測試套件所檢查的規則。

## 所需項目

- Node.js 26.14.0。
- Python 3.10 或更新版本，並須在你的 `PATH` 之中 `python`。對等端只使用
  Python 標準程式庫，因此你無須為它們安裝任何項目。如果你的
  直譯器名為 `python3`，請在執行 `PYTHON=python3` 之前設定
  測試。

用戶端 `@modelcontextprotocol/client` 固定使用 2.4.0。TypeScript
固定使用 6.0.3，而 `@types/node` 固定使用 26.0.0。這項 `cross-spawn` 覆寫會固定
上游 7.1.1 版本的提交 `f408280b07671b1c24d22c7282259016da80403a`,
，並採用與 [無狀態核心解決方案](../../../17-stateless-core/solution/typescript/README.md)
相同的儲存庫慣例。npm 會檢查鎖定檔中的封存完整性。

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

測試不會包含 MCP 伺服器，而是會啟動來自
`../python` 的 Python 對等端，並使用 `python <peer>.py`:

| 對等端 | 內容 |
| --- | --- |
| `auth_error_peer.py` | 嚴格的 2026-07-28 stdio 伺服器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否則會傳回 `-32010`。它會以 `initialize` 作答。 `-32022`. |
| `legacy_peer.py` | 固定的 2025-11-25 stdio 伺服器。 `--discover-error` 會選擇作答方式 `server/discover`. |
| `broken_peer.py` | 已停止運作的對等端，不作回應或輸出亂碼。 |
| `http_peer.py` | 固定的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 作答。 `server/discover` 並傳回 400、401 或 403。 |

中的輔助程式 `src` 負責實驗的工作：

- `trace.ts` 記錄每則 JSON-RPC 訊息，不論是透過 stdio (`recordTransport`) 還是
  HTTP (`recordingFetch`). `proveRevision()` 僅根據追蹤記錄判斷
  實際執行的是哪個版本。 `requireModern()` 若 `SilentDowngradeError` 未能在追蹤記錄中顯示成功的
  ，便會擲出錯誤， `server/discover` 而且之後的每個請求
  都帶有 `2026-07-28` 。 `_meta`請將它用作 CI 防護。
- `peers.ts` 會啟動對等端。 `InPlaceStdioClientTransport` 是一個空的
  子類別 `StdioClientTransport`。SDK 2.4.0 只會在基礎類別上，於
  短暫使用的同級程序中執行 stdio 探測，因此這個子類別會將
  探測保留在工作階段的程序中，讓追蹤記錄能夠看到它。
- `outcomes.ts` 會在 `unsupported` 對等端沒有宣告某項
  功能或沒有列出某個工具時回報，不會送出請求。若請求已送出但失敗，它會回報
  `failed` 。
- `policy.ts` 包含實驗室的權限規則，詳見
  [觀察到的 SDK 行為](#observed-sdk-behavior).

## 各項測試的證明內容

測試名稱以 `suite > test`.

| 測試 | 證明內容 | 規則 |
| --- | --- | --- |
| 處於自動模式的 2026-07-28 對等端 > 會識別出 2026-07-28，絕不傳送 initialize，並取得符合結構描述的有效結構化內容 | `mode: 'auto'` 會傳回 `getProtocolEra() === 'modern'` 及 `2026-07-28`。追蹤記錄 `server/discover`, `tools/list`, `tools/call`中每個請求都帶有 `2026-07-28` ，而 `_meta`會 `requireModern()` 成功。 | stdio：支援兩個時代的用戶端 "<strong>應該</strong> 先以 `server/discover` 探測，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 處於自動模式的 2026-07-28 對等端 > 會使用基礎 StdioClientTransport 在同級程序中進行探測，因此工作階段追蹤記錄無法證明所用的版本時代 | 使用基礎 `StdioClientTransport`時，工作階段追蹤記錄會由 `tools/list`開始，因此 `proveRevision()` 會指出 `unproven` 並 `requireModern()` 擲出錯誤，儘管 `getProtocolEra()` 指出 `modern`. | 實踐：從你記錄的線路資料證明版本時代 |
| 處於自動模式的 2025-11-25 對等端 > 會在伺服器的 initialize/discover 呼叫傳回 method-not-found、invalid-params、由實作決定的錯誤或空結果時，回退至 initialize (4 項測試) | `-32601`, `-32602`, `-32000` 以及空結果都會回退至 `initialize` ，並在 `2025-11-25`時成功執行該呼叫，而 `requireModern()` 會擲出錯誤。 | stdio：「回退 <strong>不得</strong> 取決於某個特定錯誤代碼」 |
| 處於自動模式的 2025-11-25 對等端 > 當基礎 StdioClientTransport 在同級程序中進行探測時，會顯示 initialize，但不會顯示探測 | 使用同級程序探測時，工作階段追蹤記錄會顯示 `initialize` 及 `notifications/initialized` ，不會顯示 `server/discover`. | 實踐，同上 |
| 靜默降級會失敗 > 固定版本模式會在 initialize 之前拒絕 2025-11-25 對等端 | `{ pin: '2026-07-28' }` 會以 `SdkError` 代碼 `EraNegotiationFailed`拒絕。只有 `server/discover` 已送出。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：現代用戶端對舊版伺服器：「在 stdio 上，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保失敗結果明確」 |
| 靜默降級會失敗 > 使用同級程序探測時，固定版本模式絕不會啟動工作階段本身的程序 | 使用同級程序探測時，固定版本模式會在工作階段程序傳送任何內容之前失敗。 | 版本管理，同上 |
| 靜默降級會失敗 > 預設模式不作探測，會使用 2025-11-25，而追蹤記錄防護會捕捉到這一點 | 預設模式 (`'legacy'`) 會先傳送 `initialize` ，以 `2025-11-25`連線並成功執行呼叫。只有 `requireModern()` 會察覺到。 | 實踐：實驗室的追蹤記錄防護 |
| 靜默降級會失敗 > 預設模式面對僅支援 2026-07-28 的對等端時會明確失敗 | 嚴格的對等端會拒絕 `initialize` ，並傳回 `UnsupportedProtocolVersionError` (`-32022`) 及 `supported: ['2026-07-28']`，因此 `connect()` 會拒絕連線。 | [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：舊版用戶端對現代伺服器會失敗，錯誤代碼由實作決定。僅支援現代版本的伺服器 "<strong>應該</strong> 在傳回的任何錯誤中列出其支援的協定版本，供 `initialize` 請求使用」 |
| 永不回應探測的對等端 > 在自動模式中，stdio 探測逾時 500 毫秒後會被視為舊版 | 在 `probe.timeoutMs` 內沒有回覆，便會回退至 `initialize`. | stdio：「在合理的逾時時間內沒有回應：伺服器屬舊版」 |
| 永不回應探測的對等端 > 在固定版本模式中會失敗，而非回退 | 相同的無回應情況會以 `EraNegotiationFailed` 拒絕固定版本模式。 | 版本管理，同上：明確失敗 |
| 永不回應探測的對等端 > 在對等端已停止運作時會於時限內失敗 (沒有回應或輸出亂碼) | 已停止運作的對等端會以 `SdkError` 代碼 `RequestTimeout` 拒絕，且探測與請求逾時均會受到限制。追蹤記錄會保持 `unproven`. | 實踐：為所有等待設定時限 |
| 透過 Streamable HTTP 時，驗證絕不會選擇版本時代 > 探測傳回 401 時會拒絕連線() 且不會傳送 initialize | 401 會以 `SdkHttpError` 代碼 `ClientHttpAuthentication`拒絕，狀態為 401。唯一的 HTTP 交換是探測。 | 實踐：401 和 403 屬於 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)問題，而非版本管理 |
| 透過 Streamable HTTP 時，驗證絕不會選擇版本時代 > 探測傳回 403，並附有 insufficient_scope 時會以 InsufficientScopeError 回傳，且不會傳送 initialize | 附有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 會以 `InsufficientScopeError`拒絕，這並非 `SdkError`。沒有 `initialize`. | 同上 |
| 透過 Streamable HTTP 時，驗證絕不會選擇版本時代 > 探測傳回沒有其他內容的 403 時會以 ClientHttpForbidden 拒絕 | 403 沒有該標頭時會以 `SdkHttpError` 代碼 `ClientHttpForbidden`拒絕。測試會以本機 `fetch` 存根程式回應探測。 | 同上 |
| 透過 Streamable HTTP 時，服務中斷不能作為判斷版本時代的證據 > 探測傳回 500 時會以 EraNegotiationFailed 拒絕 | 500 會以 `SdkHttpError` 代碼 `EraNegotiationFailed`拒絕，狀態為 500。使用存根程式。 | 實踐：服務中斷不能作為版本時代的證據 |
| 透過 Streamable HTTP 時，服務中斷不能作為判斷版本時代的證據 > 探測逾時仍未收到回覆時會以 RequestTimeout 拒絕 | 探測掛起時會以 `SdkError` 代碼 `RequestTimeout` 拒絕 HTTP 請求，不會回退。使用存根程式。 | 同上 |
| 探測傳回空白的 400 > 自動模式會回退至 2025-11-25 | 空白的 400 會回退至 `initialize`，接着 `tools/list` 及 `tools/call` 均會成功。 | Streamable HTTP：收到 400 時，用戶端 "<strong>應該</strong> 檢查回應內容」；內容為空即表示「回退至 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探測傳回空白的 400 > 固定版本模式會失敗，而非回退 | 相同的 400 會以 `EraNegotiationFailed` 拒絕固定版本模式。 | 同上 |
| 不支援不等於失敗 > 若缺少功能或工具，會回報為不支援，而不會送出相關請求 | `resources` 及 `get_alerts` 均屬 `unsupported`。兩者都不會 `resources/list` 亦不會 `tools/call` 送出。 | 實踐：不支援與失敗需要不同的修正方法 |
| 權限錯誤代表失敗，絕不能降級 > 遭拒的 tools/呼叫會被視為失敗，而工作階段仍使用 2026-07-28 | `-32010` 對 `tools/call` 的呼叫遭拒時， `failed`版本時代會維持在 `modern`，而且不會送出。提供權杖後，呼叫會 `initialize` 成功。 `ok`. | 實踐：修正憑證，絕不降級 |
| 權限錯誤代表失敗，絕不能降級 > SDK 2.4.0 的自動模式會將遭拒的 stdio 探測視為舊版，並傳送 initialize | 使用 `--guard-discover`時，探測會收到 `-32010`，而 `'auto'` 仍會傳送 `initialize` 。記錄 SDK 行為。 | 按 stdio 字面解讀：「任何其他錯誤……伺服器皆屬舊版」 |
| 權限錯誤代表失敗，絕不能降級 > 實驗室的防護會在 initialize 之前阻止遭拒的 stdio 探測 | `refusePermissionFallback()` 會以 `connect()` 拒絕， `PermissionDeniedError` 之前不會 `initialize` 送出。 | 實踐：實驗室刻意偏離字面規定之處 |
| 權限錯誤代表失敗，絕不能降級 > 固定版本模式同樣會在 initialize 之前阻止遭拒的 stdio 探測 | 固定版本模式會以 `EraNegotiationFailed`拒絕，而且只有 `server/discover` 已送出。 | 版本管理，同上：明確失敗 |
| 違反輸出結構描述的結構化內容 > 會被用戶端拒絕，並回報為失敗 (現代、舊版) | 使用 `--bad-output`, `callTool()` 會拋出 `ProtocolError` `-32602` 「結構化內容不符合工具的輸出結構描述」，在兩個時代都一樣。錯誤內容已傳送到線上，因此工具確實有執行。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果」及「用戶端 <strong>應該</strong> 根據此結構描述驗證結構化結果」 |
| 違反輸出結構描述的結構化內容 > 在 callTool 先於 listTools 執行時，不會由 SDK 2.4.0 檢查() 先於 listTools 執行() | 若沒有先行的 `listTools()`, `callTool()` 會在沒有錯誤的情況下傳回錯誤內容。記錄 SDK 的行為。 | 與上文相同 |

## 觀察到的 SDK 行為

以下結果來自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0
及 Python 3.13.14 在 Windows 上進行的測試。

- **stdio 探測會在一個同級程序中執行.** 基本版本
  `StdioClientTransport` 會在短暫存續的第二個程序中進行探測，因此你的
  工作階段追蹤記錄不會顯示 `server/discover`。如有需要，可使用子類別，例如
  `InPlaceStdioClientTransport`，讓探測出現在同一份追蹤記錄中。
- **HTTP 上的驗證不會選擇任何時代.** 401 會傳回
  `SdkHttpError(ClientHttpAuthentication)` 而單獨的 403 會傳回
  `SdkHttpError(ClientHttpForbidden)`。帶有
  `error="insufficient_scope"` 的 403 則會傳回 `InsufficientScopeError` ；當你尚未設定
  OAuth 提供者時，傳輸層的範圍升級路徑會拋出此錯誤，而錯誤會
  原樣傳至 `connect()` 。如需處理 403，請同時捕捉兩者。Python SDK 2.3.0 遇到單獨的 401 時會回退；TypeScript SDK
  2.4.0 則不會。
  在 stdio 探測中，權限錯誤會選擇一個時代
- **會將.** `'auto'`
  視為其他未識別錯誤，並傳送 `-32010` 這符合 stdio 規則的字面要求，但會掩蓋真正的問題。 `initialize`.
  使用固定模式，或使用類似
  的守衛。 `refusePermissionFallback()`.
- **輸出驗證需要預熱快取.** `callTool()` 會根據先前一次
  `structuredContent` 所快取的 `outputSchema` 進行檢查
  `listTools()`，在兩個時代都一樣。若沒有該呼叫，就不會進行驗證。這就是
  為甚麼 `tryTool()` 會先列出工具。
- **已失效的 stdio 對端會導致 `initialize`.** stdio 探測沒有回應
  代表舊版，因此 `'auto'` 會傳送 `initialize` 然後逾時，並出現
  `RequestTimeout`。傳入 `{ timeout }` 至 `connect()` ，即可限制等待時間。

## 未涵蓋

**未經驗證:**

- **Linux 和 macOS.** 測試套件只在 Windows 上執行過。Sample CI 會在
  Linux 上執行此測試，但目前尚無任何 CI 執行過它。
- **這項 `-32022` 修正性重試.** Python 測試套件會檢查用戶端是否
  在遇到 `-32022`後，使用雙方支援的版本重試一次。此移植版本沒有這項行為，因為
  這需要一個先提供未知版本的用戶端。SDK 的
  `supportedProtocolVersions` 選項或許可以允許這樣做，但尚未測試。
- **`-32020` 及 `-32021` 在探測時.** 沒有凍結的對端會傳送這些內容，因此
  SDK 對這些內容的處理方式尚未測試。
- **公開版本 `npm ci`.** 鎖定檔記錄了其他已提交的鎖定檔所使用的內部 npm 代理伺服器。
  其他已提交的鎖定檔所使用的 `npm ci` 公開登錄檔版本尚未
  執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->