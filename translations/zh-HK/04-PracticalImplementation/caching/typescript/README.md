# 以 TypeScript 快取目錄

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課程是對 [快取課程](../README.md) 的移植版本，使用
TypeScript SDK 提供相同的目錄。測試會計算每個
情境中到達伺服器的請求數，詳情請參閱
[請求數量表](../README.md#count-the-requests-that-reach-the-server),
因此請先完成 Python 課程。

## 先決條件及設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化的 client、server 和 core 套件固定為 2.4.0，Zod 固定為
4.6.7, `@types/node` 至 26.0.0，而 TypeScript 固定為 6.0.3。

此 `cross-spawn` 固定採用上游 7.1.1 發行版本的提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫的慣例
以使用經修補的 Windows 程序啟動相依套件。npm 會驗證
鎖定檔的封存完整性；毋須繞過 TLS。

## 執行

```powershell
npm run client
```

client 會透過 stdio 啟動 server，並列印每次讀取傳回的內容。
與 Python 課程一樣，重複出現的回應編號表示 client 從快取
提供了該次讀取：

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

實際輸出會縮排並分成更多行。每次報告讀取會發出兩個
請求：先進行 `input_required` 輪次，然後重試並附上答案。
兩者都不會快取，因此編號會跳過。

`npm start` 透過 stdio 為任何 MCP client 提供相同的目錄。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄 server、每個到達伺服器的請求的 `RequestLog` ，以及一個使用 fixture bearer token 的程序內 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 供授權情境使用的 `createCatalogClient()`，以及 `readWithInput()` 供 MRTR 輪次使用的。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 即上方的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每個請求數量情境各有一項測試。 |

server 使用低階 `Server` ，因為目錄會自行控制
頁面。它使用 `cacheHints` 設定全伺服器的清單提示，並在每次讀取時傳回
`ttlMs` 和 `cacheScope` ，與 Python server 一樣。

`createCatalogClient()` 固定 `2026-07-28`，傳入 `cachePartition` 和一個
選用的共用 `responseCacheStore`，並關閉 MRTR 自動履行功能。
下一節會解釋原因。

## TypeScript client 如何快取

TypeScript client 預設會快取，每個 client 都有自己的記憶體內儲存區。
它與 Python client 的差異會在測試中顯現：

| 行為 | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 逐頁讀取並將所有頁面合併快取，使用第一頁的提示作為索引。此處的冷清單會發出兩個請求。 |
| 帶游標的清單，包括 `""` | 每次都會到達 server。若發生 `-32602` 錯誤，會清除已快取的第一頁。 | 每次都會到達 server。若發生 `-32602` 錯誤，不會清除任何快取，因此實驗必須傳入 `cacheMode: 'refresh'` 才能重新開始。 |
| 私有分區 | `CacheConfig(partition=...)` | 此 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，在建立 client 時讀取。測試會模擬 `Date` 第一個。 |
| 清單變更或資源在 `subscriptions/listen` 串流 | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或透過已預先填入快取的重試取得的結果 | 永不快取。 | `readResource()` 會快取自動履行交換的最終結果，只以 URI 作為索引，並在之後的已預先填入快取的重試中提供該項目。 |

規格指出，來自附帶 `inputResponses` 或
`requestState` <strong>絕不可</strong> 的重試結果不得快取。規格亦指出，client <strong>絕不可</strong> 提供
方法或參數與產生該回應的請求不同的請求所對應的快取回應。最後一列違反了這兩項規則。Canary 測試
證明了這一點：已預先填入快取的
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 重試會取得快取中的 `json` 報告。 `csv` 因此，實驗用 client 設定

。然後 `inputRequired: { autoFulfill: false }`會拒絕帶有
`readResource()` 的 `input_required` 結果，並透過
`UNSUPPORTED_RESULT_TYPE`處理每一輪；此方式不會讀取或寫入回應快取。如果 `readWithInput()` 在 SDK 升級後開始失敗，請先查看發行說明，再
`client.request()`移除此防護。
規格將每一頁描述為可獨立快取的回應。
合併結果是 SDK 的設計選擇；此處仍然安全，因為

server 對每一頁都套用相同的
，正如規格
所要求。 `cacheScope` 驗證
預期會看到

## 和

```powershell
npm test
```

。測試會透過 `pass 8` 在程序內執行 server `fail 0`，並使用自訂的
Streamable HTTP，因此不會有任何程式監聽連接埠。 `fetch`fixture token
和 `Bearer local-alice` 只是用來代替 `Bearer local-bob` 已驗證的憑證；它們並非真正的身份驗證。
作為練習檢查，請讓

傳回固定值，然後再次執行 `cachePartition()` 測試。caller-switch 測試會失敗，因為 Bob 取得的是 Alice 的
快取個人檔案：
繼續之前，請還原雜湊值。

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

來源出處

## 以及

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 已發佈
  `ClientResponseCache` 套件中的 `dist` 。
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 快取規格 `acceptedContent()`.
- [和](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  分頁規格 [。](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->