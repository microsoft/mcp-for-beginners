# 以 TypeScript 快取目錄

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個移植版本的 [快取課程](../README.md) 會透過
TypeScript SDK 提供相同的目錄。其測試會計算每個
情境中
[要求次數表](../README.md#count-the-requests-that-reach-the-server),
因此請先完成 Python 課程。

## 先決條件及設定

請使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
npm run build
```

模組化的 client、server 和 core 套件固定為 2.4.0，Zod 則固定為
4.6.7, `@types/node` TypeScript 則固定為 6.0.3。

這個 `cross-spawn` 覆寫會固定使用上游 7.1.1 發行版的提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫慣例
以使用經修補的 Windows 程序啟動相依套件。npm 會驗證
鎖定檔的封存完整性；毋須略過 TLS 驗證。

## 執行

```powershell
npm run client
```

client 會透過 stdio 啟動 server，並列印每次讀取傳回的內容。
與 Python 課程一樣，重複的回應編號表示 client 從快取
提供該次讀取：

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
輪次，然後 `input_required` 重試並附帶答案。
兩者都不會快取，因此編號會跳過。

`npm start` 會透過 stdio 為任何 MCP client 提供相同的目錄。

## 了解檔案

| 檔案 | 用途 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目錄 server、每個到達伺服器的要求的 `RequestLog` 記錄，以及一個使用測試 bearer token 保護的程序內 Streamable HTTP 端點。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 按授權情境 `createCatalogClient()`，以及 `readWithInput()` 用於 MRTR 輪次。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上面的 stdio 示範。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每個要求次數情境各有一項測試。 |

server 使用低階的 `Server` ，因為目錄會自行控制
頁面。它會透過 `cacheHints` 在整個 server 設定清單提示，並在每次讀取時傳回
`ttlMs` 和 `cacheScope` ，與 Python server 一樣。

`createCatalogClient()` 固定 `2026-07-28`，傳入 `cachePartition` 及一個
可選的共用 `responseCacheStore`，並停用 MRTR 自動履行。
下一節會解釋原因。

## TypeScript client 如何快取

TypeScript client 預設會快取，每個 client 都有自己的記憶體內儲存區。
測試會顯示它與 Python client 的不同之處：

| 行為 | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| 不帶游標的清單 | 只快取第一頁。 | 會遍歷所有頁面，並將整合結果以第一頁的提示為鍵快取。此處首次執行清單會發出兩個要求。 |
| 帶游標的清單，包括 `""` | 一律會連到 server。遇到 `-32602` 錯誤時會清除已快取的第一頁。 | 一律會連到 server。遇到 `-32602` 錯誤時不會清除任何項目，因此實驗會通過 `cacheMode: 'refresh'` 以重新開始。 |
| 獨立分區 | `CacheConfig(partition=...)` | 這個 `cachePartition` 選項。 |
| 時鐘 | `CacheConfig(clock=...)` | `Date.now`，會在建立 client 時讀取。測試會模擬 `Date` 優先。 |
| 串流上的清單變更或資源更新 `subscriptions/listen` 事件 | SDK 會自動清除該項目。 | SDK 會自動清除該項目。 |
| 透過 `input_required`取得的結果，或透過預先填入快取的重試取得的結果 | 絕不會快取。 | `readResource()` 會快取自動履行交換的最終結果，並且只以 URI 為鍵；之後遇到預先填入快取的重試時，會提供該項目。 |

規格指出，來自附帶 `inputResponses` 或
`requestState` <strong>絕不可</strong> 的重試的結果，不得快取。規格亦指出，client <strong>絕不可</strong> 提供
與產生該快取回應的要求在方法或參數上不同的要求所對應的快取回應。最後一列違反了這兩項規則。canary 測試
證明了這點：預先填入快取的
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 重試會取得已快取的 `json` 報告。 `csv` 。

因此，實驗用的 client 會設定 `inputRequired: { autoFulfill: false }`。然後
`readResource()` 會拒絕帶有 `input_required` 的結果，其中
`UNSUPPORTED_RESULT_TYPE`，並且 `readWithInput()` 會透過
`client.request()`處理每個輪次；它絕不會讀取或寫入回應快取。如果
canary 在 SDK 升級後開始失敗，請先查看發行說明，再
移除這項保護。

規格將每一頁描述為可獨立快取的回應。
整合結果是 SDK 的設計選擇；此處仍然安全，因為
server 會對每一頁套用相同的 `cacheScope` ，正如規格
所要求。

## 驗證

```powershell
npm test
```

預期會看到 `pass 8` 和 `fail 0`。測試會在程序內透過
使用自訂的 Streamable HTTP `fetch`執行 server，因此不會有任何內容在連接埠上接聽。
測試用 token `Bearer local-alice` 和 `Bearer local-bob` 代表
經驗證的憑證；它們並非真正的驗證資料。

作為練習檢查，請讓 `cachePartition()` 傳回固定值，然後再次執行
測試。呼叫者切換測試會失敗，因為 Bob 取得了 Alice 已快取的
個人資料：

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

繼續之前，請還原雜湊值。

## 來源出處

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 和
  `ClientResponseCache` 均見於已發布的 `dist` 套件中。
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 和 `acceptedContent()`.
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  和 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->