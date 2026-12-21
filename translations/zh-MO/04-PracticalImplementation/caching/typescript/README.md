# 使用 TypeScript 快取目錄

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本移植自 [快取課程](../README.md) 使用相同目錄，並由
TypeScript SDK 提供服務。其測試會統計每個
情境中抵達伺服器的請求數，並與
[請求次數表](../README.md#count-the-requests-that-reach-the-server),
對照，因此請先完成 Python 課程。

## 先決條件與設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化的 client、server 和 core 套件固定使用 2.4.0，Zod 固定使用
4.6.7, `@types/node` 26.0.0，TypeScript 固定使用 6.0.3。

此 `cross-spawn` override 固定使用上游 7.1.1 發行版的提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫對已修補 Windows 程序啟動相依套件的慣例
。npm 會驗證鎖定檔中的封存完整性；不需要略過 TLS 驗證。
。

## 執行

```powershell
npm run client
```

用戶端會透過 stdio 啟動伺服器，並列印每次讀取傳回的內容。
與 Python 課程一樣，重複出現的回應編號表示用戶端從快取提供
該次讀取的內容：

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

實際輸出會縮排並跨越更多行。每次讀取報告會產生兩個
請求：一個 `input_required` 回合，接著是附帶答案的重試。
兩者都不會快取，因此編號會跳過。

`npm start` 透過 stdio 為任何 MCP 用戶端提供相同目錄。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄伺服器、每個抵達伺服器的請求的 `RequestLog` ，以及位於程序內、由測試用 bearer token 保護的 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 依授權內容分區的 `createCatalogClient()`，以及 `readWithInput()` 用於 MRTR 回合的 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 即上方的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每種請求次數情境各有一項測試。 |

伺服器使用低階的 `Server` ，因為目錄會自行控制其
頁面。伺服器會透過以下設定全域套用清單提示： `cacheHints` 並在每次讀取時傳回
`ttlMs` 和 `cacheScope` ，與 Python 伺服器相同。

`createCatalogClient()` 固定 `2026-07-28`、傳入 `cachePartition` 以及一個
選用的共用 `responseCacheStore`，並關閉 MRTR 自動履行功能。
下一節會說明原因。

## TypeScript 用戶端如何快取

TypeScript 用戶端預設會快取，每個
用戶端各自有私有的記憶體內儲存區。它與 Python 用戶端的差異會在測試中顯現：

| 行為 | Python `mcp` 2.3.0 | TypeScript 用戶端 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 會遍歷所有頁面，並以第一頁的提示為索引，將所有頁面快取為一個彙總結果。在此處，冷快取清單會發出兩個請求。 |
| 帶游標的清單，包括 `""` | 一律會送達伺服器。若發生 `-32602` 錯誤，會清除已快取的第一頁。 | 一律會送達伺服器。若發生 `-32602` 錯誤，不會清除任何內容，因此實驗會通過 `cacheMode: 'refresh'` 以重新開始。 |
| 私有分區 | `CacheConfig(partition=...)` | 此 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，會在建立用戶端時讀取。測試會模擬 `Date` 優先。 |
| 清單變更或資源更新經由 `subscriptions/listen` 串流 | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或透過已植入的重試 | 一律不會快取。 | `readResource()` 會快取自動履行交換的最終結果，僅以 URI 為索引，並在之後有已植入的重試時提供該項目。 |

規格指出，來自附帶 `inputResponses` 或
`requestState` <strong>絕不可</strong> 快取。規格亦指出，用戶端 <strong>絕不可</strong> 提供
快取回應，以回應其方法或參數與產生該快取回應的請求不同的
請求。最後一列違反了這兩項規則。金絲雀測試
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 證明了這一點：已植入的 `json` 重試會取得快取的 `csv` 報告。

因此，實驗用戶端會設定 `inputRequired: { autoFulfill: false }`。然後
`readResource()` 會拒絕含有 `input_required` 的結果，並
`UNSUPPORTED_RESULT_TYPE`透過 `readWithInput()` 處理每個回合，該功能絕不會讀取或寫入回應快取。如果
`client.request()`金絲雀測試在 SDK 升級後開始失敗，請先查閱發行說明，
再移除此保護措施。
。

規格將每一頁描述為可獨立快取的回應。
彙總結果是 SDK 的設計選擇；由於伺服器對每一頁都套用相同的
，因此在此處仍然安全，這也符合規格 `cacheScope` 的要求。
。

## 驗證

```powershell
npm test
```

預期 `pass 8` 和 `fail 0`。測試會在程序內透過
Streamable HTTP 搭配自訂 `fetch`執行，因此不會有任何程序監聽連接埠。
測試用 token `Bearer local-alice` 和 `Bearer local-bob` 代表
已驗證的憑證；它們並非真正的驗證機制。

作為練習檢查，請讓 `cachePartition()` 傳回固定值，然後重新執行
測試。呼叫者切換測試會失敗，因為 Bob 取得了 Alice 的快取個人資料：
。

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->