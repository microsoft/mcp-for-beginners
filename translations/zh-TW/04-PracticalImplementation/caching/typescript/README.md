# 在 TypeScript 中快取目錄

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個移植版的 [快取課程](../README.md) 透過 TypeScript SDK 提供同一個目錄。
其測試會計算每個
情境中送達伺服器的請求數，請參閱
[請求數量表](../README.md#count-the-requests-that-reach-the-server),
因此請先完成 Python 課程。

## 先備條件與設定

請使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化的 client、server 和 core 套件固定使用 2.4.0，Zod 固定使用
4.6.7, `@types/node` 至 26.0.0，TypeScript 固定使用 6.0.3。

此 `cross-spawn` 覆寫會固定使用上游 7.1.1 發行版的提交版本
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫的慣例
以使用修補過的 Windows 程序啟動相依套件。npm 會驗證
鎖定檔的封存完整性；不需要繞過 TLS。

## 執行

```powershell
npm run client
```

用戶端會透過 stdio 啟動伺服器，並印出每次讀取傳回的內容。
與 Python 課程相同，若回應編號重複，表示用戶端是從快取
提供該次讀取的結果：

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

實際輸出會以更多行縮排呈現。每次報告讀取會送出兩個
請求：一個 `input_required` 回合，接著是帶有答案的重試。
兩者都不會快取，因此編號會跳號。

`npm start` 透過 stdio 提供相同目錄，供任何 MCP 用戶端使用。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄伺服器、一個用來記錄每個請求的 `RequestLog` 函式，以及一個位於程序內、使用測試用 bearer token 的 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 依授權內容區分快取， `createCatalogClient()`以及 `readWithInput()` 用於 MRTR 回合。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 與 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上方的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每個請求數量情境各有一項測試。 |

伺服器使用低階的 `Server` ，因為目錄會自行控制其
頁面。它使用 `cacheHints` 在伺服器層級設定清單提示，並在每次讀取時傳回
`ttlMs` 和 `cacheScope` ，與 Python 伺服器相同。

`createCatalogClient()` 固定使用 `2026-07-28`，傳入 `cachePartition` 以及一個
選用的共用 `responseCacheStore`，並關閉 MRTR 自動完成。
下一節會說明原因。

## TypeScript 用戶端如何快取

TypeScript 用戶端預設會快取，每個
用戶端都有私有的記憶體內儲存區。它與 Python 用戶端的差異會在測試中顯現：

| 行為 | Python `mcp` 2.3.0 | TypeScript 用戶端 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 會逐頁讀取，並依第一頁的提示將所有頁面快取為一個整體。此處的冷快取清單會送出兩個請求。 |
| 帶游標的清單，包括 `""` | 一律會送達伺服器。若發生 `-32602` 錯誤，會清除快取中的第一頁。 | 一律會送達伺服器。若發生 `-32602` 錯誤，不會清除任何內容，因此實驗室必須 `cacheMode: 'refresh'` 才能重新開始。 |
| 私有分區 | `CacheConfig(partition=...)` | 此 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，在建立用戶端時讀取。測試會模擬 `Date` 第一個。 |
| 清單變更或資源更新時，若更新發生在 `subscriptions/listen` 串流上 | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或帶有預設內容的重試 | 永不快取。 | `readResource()` 會快取自動完成交握的最終結果，僅以 URI 為索引，並在之後有帶有預設內容的重試時提供該項目。 |

規格指出，來自重試且帶有 `inputResponses` 或
`requestState` **MUST NOT** 的結果不得快取。規格也指出，用戶端 **MUST NOT** 提供
方法或參數與產生該快取回應的請求不同的請求所對應的快取回應。最後一列違反了這兩項規則。canary 測試
證明了這一點：帶有預設內容的
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 重試會取得快取的 `json` 報告。 `csv` 因此，實驗室用戶端會設定

。接著 `inputRequired: { autoFulfill: false }`會拒絕帶有
`readResource()` 的 `input_required` 結果，並透過
`UNSUPPORTED_RESULT_TYPE`驅動每個回合；這個函式不會讀取或寫入回應快取。如果 `readWithInput()` 升級 SDK 後 canary 測試開始失敗，請先查看發行說明，
`client.request()`再移除此防護。
規格將每一頁描述為可獨立快取的回應。
整體快取是 SDK 的設計選擇；在此仍然安全，是因為

伺服器會對每一頁套用相同的
，如同規格
所要求。 `cacheScope` 驗證
預期結果為

## 和

```powershell
npm test
```

。測試會在程序內透過 Streamable HTTP 執行伺服器，並使用自訂的 `pass 8` ，因此不會有任何連接埠處於監聽狀態。 `fail 0`測試用 token
和 `fetch`是
已驗證的憑證替代品；它們不是真正的驗證機制。 `Bearer local-alice` 作為練習，請讓 `Bearer local-bob` 傳回固定值，然後重新執行
測試。呼叫端切換測試會失敗，因為 Bob 取得的是 Alice 的

快取個人資料： `cachePartition()` 請先還原雜湊值再繼續。
來源與出處
以及

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

發佈的套件中。

## 和

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 快取規格
  `ClientResponseCache` 以及 `dist` 分頁規格.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 分頁規格. `acceptedContent()`.
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->