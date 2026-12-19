# TypeScript 中的閘道政策

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本移植自 [Python fixture](../python/README.md) 並採用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 以及
`@modelcontextprotocol/server`)。只有測試，沒有逐步講解
script。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝 `package-lock.json`中指定的確切版本。SDK 套件
固定為 2.4.0。此實驗亦使用 `jose` 來簽署及驗證實驗室 token
以及 `zod` 來定義工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 項測試通過：摘要會顯示 `tests 27`, `pass 27`以及
`fail 0`. `npm run build`
會以嚴格模式對來源檔案及測試進行型別檢查，並寫入 `dist/`.

測試不連線網絡。只有閘道會監聽一個 loopback 連接埠，該連接埠由
作業系統選取。閘道會在同一個程序中呼叫 MCP 伺服器及 provider stub，
因此此連接埠不會有獨立的伺服器或 provider 監聽器。

| 測試組別 | 判定標準 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，而且協定版本亦須與本文相符； `tools/list` 不含 `Mcp-Name` 則會通過。 |
| 「Mcp-Param-Region 必須與註解中的 region 引數相符」 | SDK 用戶端也會映照 `Region`；無效的註解及標頭/與本文不符的情況會被拒絕。 |
| 「授權來自 token，而非標頭」 | Issuer、audience 及 expiry 錯誤 (401) 與 scope 錯誤分開處理 (403)；身份只來自 token。 |
| 「提升授權」 | 挑戰、同意、scope 聯集、一次重試、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| 「W3C trace context 會經過 MCP 跳轉」 | 相同的 trace ID、新的 span ID、保留 `tracestate`，並丟棄敏感的 baggage。 |
| 「丟失的回應會重試，而不會產生第二次副作用」 | 使用相同的操作鍵及新的請求 ID，只會建立一筆預約。 |

本課程的 [行為驗證](../../README.md#verify-the-behavior) 表格
列出每個測試名稱及其判定標準。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 閘道政策、 `startStack()`以及丟失回應的故障。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 以及 `get_forecast` 和 `book_slot`、具冪等性的 `BookingStore`以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭映照、有限次提升授權、追蹤內容，以及安全重試。 |
| `src/tokens.ts` | 實驗室簽發者：HS256 token、scope 階層、同意，以及透過 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 剖析、baggage 篩選，以及記憶體內的 span 記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 測試透過 `tsx`. |

## 與 Python fixture 的差異

- TypeScript SDK 2.4.0 會在 `x-mcp-header`
  註解無效時記錄警告，但仍會註冊工具。Python 則會擲出 `InvalidSignature`.
  因此， `src/mcpParams.ts` 會自行掃描註解，而閘道會使用該
  掃描結果。
- SDK 會在內部處理路由標頭檢查，因此 `src/gateway.ts` 會檢查
  `Mcp-Method`, `Mcp-Name`以及協定版本本身。
- 只有 Python 測試會涵蓋 `resources/read` URI 檢查、 `Origin`
  以及 GET 請求拒絕，還有使用新鍵導致重複預約的示範。
  TypeScript 閘道亦會拒絕 `Origin` 標頭及非 POST 請求，但
  沒有 TypeScript 測試會執行這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->