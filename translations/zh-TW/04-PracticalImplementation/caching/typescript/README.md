# 在 TypeScript 中快取目錄

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個 [快取課程](../README.md) 使用 TypeScript SDK 提供相同的目錄。其測試會計算每種
情境中抵達伺服器的請求數，這些情境列於
中的
[請求次數表](../README.md#count-the-requests-that-reach-the-server),
因此請先完成 Python 課程。

## 必要條件與設定

請使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化的 client、server 和 core 套件固定為 2.4.0，Zod 固定為
4.6.7, `@types/node` 固定為 26.0.0，TypeScript 固定為 6.0.3。

這項 `cross-spawn` 覆寫設定固定使用上游 7.1.1 發行版的提交版本
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫中
修補過的 Windows 程序產生相依套件所採用的慣例。npm 會驗證
鎖定檔的封存完整性；不需要略過 TLS 驗證。

## 執行

```powershell
npm run client
```

client 會透過 stdio 啟動 server，並印出每次讀取傳回的內容。
與 Python 課程相同，重複出現的回應編號表示 client 從快取提供了
該次讀取的結果：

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

實際輸出會以更多行縮排呈現。每次報告讀取都會送出兩個
請求：先進行一個 `input_required` 回合，接著重試並附上答案。
兩者都不會快取，因此編號會跳過。

`npm start` 透過 stdio 提供相同的目錄，供任何 MCP client 使用。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄 server，以及一個 `RequestLog` 計算每個抵達 server 的請求，並在程序內提供一個使用 fixture bearer token 的 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 依授權情境快取， `createCatalogClient()`，以及 `readWithInput()` 供 MRTR 回合使用。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上方的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每種請求次數情境各有一項測試。 |

server 使用低階的 `Server` ，因為目錄會自行控制
頁面。它使用 `cacheHints` 在 server 層級設定清單提示，並在每次讀取時傳回
`ttlMs` 和 `cacheScope` ，與 Python server 相同。

`createCatalogClient()` 固定 `2026-07-28`，傳入 `cachePartition` 和一個
選用的共用 `responseCacheStore`，並關閉 MRTR 自動履約。
下一節會說明原因。

## TypeScript client 如何快取

TypeScript client 預設會快取，每個 client 都有自己的記憶體內儲存區。
它與 Python client 的差異會在測試中顯現：

| 行為 | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 會逐頁讀取並將所有頁面合併後，以第一頁的提示作為索引快取。此處的冷清單會送出兩個請求。 |
| 帶游標的清單，包括 `""` | 一律會連線至 server。若發生 `-32602` 錯誤，就會清除快取中的第一頁。 | 一律會連線至 server。若發生 `-32602` 錯誤，不會清除任何內容，因此實驗室會傳入 `cacheMode: 'refresh'` 重新開始。 |
| 私有分區 | `CacheConfig(partition=...)` | 此 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，會在建立 client 時讀取。測試會先模擬 `Date` 。 |
| 在一條 `subscriptions/listen` 串流上發生清單變更或資源更新 | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或帶種子的重試 | 絕不會快取。 | `readResource()` 會快取自動履約交換的最終結果，僅以 URI 作為索引，並在之後的帶種子重試中提供該項目。 |

規格指出，來自重試且附帶 `inputResponses` 或
`requestState` <strong>絕不可</strong> 快取。規格也指出，client <strong>絕不可</strong> 提供
快取回應給方法或參數與產生該回應的
請求不同的請求。最後一列違反了這兩項規則。canary 測試
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 證明了這點：帶種子的 `json` 重試取得了快取中的 `csv` 報告。

因此，實驗室的 client 會設定 `inputRequired: { autoFulfill: false }`。接著
`readResource()` 會拒絕帶有 `input_required` 的結果，並且
`UNSUPPORTED_RESULT_TYPE`透過 `readWithInput()` 處理每一個回合，這個機制絕不會讀取或寫入回應快取。如果
`client.request()`在 SDK 升級後 canary 開始失敗，請先查看發行說明，再
移除此防護。
。

規格將每一頁視為可獨立快取的回應。
合併結果是 SDK 的設計選擇；此處仍然安全，是因為
server 對每一頁都套用相同的 `cacheScope` ，符合規格的
要求。

## 驗證

```powershell
npm test
```

預期 `pass 8` 以及 `fail 0`。測試會在程序內透過 Streamable HTTP 執行 server
，並使用自訂的 `fetch`，因此不會有任何程序監聽連接埠。
fixture token `Bearer local-alice` 和 `Bearer local-bob` 是用來代替
已驗證的憑證；它們不是真正的驗證機制。

作為練習，請讓 `cachePartition()` 傳回固定值，然後再次執行
測試。呼叫者切換測試會失敗，因為 Bob 收到了 Alice 的快取
個人資料：

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

繼續之前，請還原雜湊值。

## 來源出處

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 和
  `ClientResponseCache` 收錄於已發布的 `dist` 套件中。
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 和 `acceptedContent()`.
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  和 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->