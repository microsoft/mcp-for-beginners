# 在 TypeScript 中快取目錄

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課程移植自 [快取課程](../README.md) ，使用
TypeScript SDK 提供相同的目錄。測試會統計每個
情境中到達伺服器的請求數，詳見
[請求次數表](../README.md#count-the-requests-that-reach-the-server),
因此請先完成 Python 課程。

## 先決條件及設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化用戶端、伺服器及核心套件固定為 2.4.0，Zod 固定為
4.6.7, `@types/node` 26.0.0，而 TypeScript 固定為 6.0.3。

此 `cross-spawn` 覆寫會固定使用上游 7.1.1 發佈提交版本
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫的慣例
以使用經修補的 Windows 程序產生相依套件。npm 會驗證
鎖定檔的封存完整性；無需略過 TLS 驗證。

## 執行

```powershell
npm run client
```

用戶端會透過 stdio 啟動伺服器，並列印每次讀取傳回的內容。
與 Python 課程一樣，重複出現的回應編號表示用戶端從快取
提供了該次讀取的結果：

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
請求：先進行一個 `input_required` 回合，然後再發出一個帶有答案的重試請求。
兩者都不會快取，因此編號會跳過。

`npm start` 可透過 stdio 為任何 MCP 用戶端提供相同的目錄。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄伺服器、一個 `RequestLog` 用來計算每個到達伺服器的請求，以及一個位於程序內、以測試用 bearer token 保護的 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 會按授權上下文 `createCatalogClient()`，以及 `readWithInput()` 用於 MRTR 回合。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 即上方的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每種請求次數情境各有一項測試。 |

伺服器使用低階的 `Server` ，因為目錄會自行控制其
頁面。它使用 `cacheHints` 在伺服器範圍設定清單提示，並在
`ttlMs` 和 `cacheScope` 每次讀取時傳回，就像 Python 伺服器一樣。

`createCatalogClient()` 固定 `2026-07-28`，傳入 `cachePartition` 及一個
可選的共用 `responseCacheStore`，並關閉 MRTR 自動履行功能。
下一節會說明原因。

## TypeScript 用戶端如何快取

TypeScript 用戶端預設會快取，每個
用戶端都有獨立的記憶體內儲存區。測試顯示它與 Python 用戶端有以下差異：

| 行為 | Python `mcp` 2.3.0 | TypeScript 用戶端 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 會走訪所有頁面，並使用第一頁的提示，將所有頁面合併後快取。此處首次清單請求會發出兩個請求。 |
| 帶游標的清單，包括 `""` | 一律會連線至伺服器。若發生 `-32602` 錯誤，會清除已快取的第一頁。 | 一律會連線至伺服器。若發生 `-32602` 錯誤，不會清除任何內容，因此實驗能夠 `cacheMode: 'refresh'` 從頭再來。 |
| 私有分區 | `CacheConfig(partition=...)` | 此 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，在建立用戶端時讀取。測試會模擬 `Date` 先讀取。 |
| 串流上的清單變更或資源更新 `subscriptions/listen` stream | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或透過已植入的重試取得的結果 | 一律不會快取。 | `readResource()` 會快取自動履行交換的最終結果，並僅以 URI 作為索引，之後會將該項目提供給已植入的重試。 |

規格指出，來自帶有 `inputResponses` 或
`requestState` <strong>的重試請求的結果不得</strong> 快取。規格亦指出，用戶端 <strong>不得</strong> 提供
與產生該回應的請求在方法或參數上不同的請求所對應的快取回應。最後一列同時違反了這兩項規則。canary 測試
證明了這一點：已植入的
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 重試會取得快取的 `json` 報告。 `csv` 因此，實驗用戶端會設定

。然後 `inputRequired: { autoFulfill: false }`會拒絕含有
`readResource()` 結果的 `input_required` ，並透過
`UNSUPPORTED_RESULT_TYPE`處理每個回合；它不會讀取或寫入回應快取。如果 `readWithInput()` 在 SDK 升級後開始失敗，請先查看發佈說明，再
`client.request()`移除此保護措施。
規格將每一頁描述為可獨立快取的回應。
合併結果是 SDK 的設計選擇；在此處仍然安全，因為

伺服器會對每一頁套用相同的
，正如規格
所要求。 `cacheScope` 驗證
預期會有

## 和

```powershell
npm test
```

。測試會在程序內透過 `pass 8` 執行伺服器，並使用自訂的 `fail 0`，因此不會有任何連接埠在監聽。
測試用 token `fetch`和
會代替 `Bearer local-alice` 經驗證的憑證；它們並非真實的驗證機制。 `Bearer local-bob` 作為練習檢查，請讓
傳回固定值，然後重新執行

測試。呼叫方切換測試會失敗，因為 Bob 取得了 Alice 的快取 `cachePartition()` 個人資料：
繼續之前，請還原雜湊值。
來源出處

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

及

## 已發佈的

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 套件。
  `ClientResponseCache` 及 `dist` 分頁規格
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 快取規格 `acceptedContent()`.
- [及](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  分頁規格 [.](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->