# TypeScript 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本移植自 [Python fixture](../python/README.md) 採用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 和
`@modelcontextprotocol/server`)。它只包含測試，沒有逐步講解
指令碼。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

請使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝以下項目中的精確版本 `package-lock.json`。SDK 套件
固定為 2.4.0。實驗亦會使用 `jose` 來簽署及驗證實驗用權杖
以及 `zod` 作為工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 項測試通過：摘要會顯示 `tests 27`, `pass 27`，而且
`fail 0`. `npm run build`
會以嚴格模式對來源檔案及測試進行型別檢查，並寫入 `dist/`.

測試均以離線方式執行。只有閘道會監聽迴送連接埠，連接埠由
作業系統選取。閘道會在同一程序內呼叫 MCP 伺服器及供應商替身
因此此連接埠不會有獨立的伺服器或供應商監聽器。

| 測試組別 | 準則 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，而通訊協定版本亦必須與本文相符； `tools/list` 未有 `Mcp-Name` 便會通過。 |
| 「Mcp-Param-Region 會反映已註釋的 region 引數」 | SDK 用戶端會反映 `Region`；無效註釋及標頭/本文不符都會被拒絕。 |
| 「授權來自權杖，而非標頭」 | 發行者、受眾及到期時間錯誤 (401) 與權限範圍錯誤分開處理 (403)；身分只會取自權杖。 |
| 「提升權限授權」 | 挑戰、同意、權限範圍聯集、重試一次、拒絕、限制重試次數，以及 RFC 9207 `iss`. |
| 「W3C 追蹤內容會跨越 MCP 跳轉」 | 追蹤 ID 相同、跨度 ID 不同，並保留 `tracestate`，以及移除敏感的行李資料。 |
| 「丟棄回應後重試，不會產生第二次副作用」 | 以相同操作鍵建立新的請求 ID，只會建立一筆預訂。 |

本課程的 [驗證行為](../../README.md#verify-the-behavior) 表格
將每個測試名稱對應至其準則。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 政策閘道、 `startStack()`，以及丟棄回應故障。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 包括 `get_forecast` 及 `book_slot`、冪等 `BookingStore`，以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭鏡像、受限的權限提升、追蹤內容及安全重試。 |
| `src/tokens.ts` | 實驗用發行者：HS256 權杖、權限範圍階層、同意，以及與 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 解析、行李資料篩選，以及記憶體內的跨度記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 測試會透過 `tsx`. |

## 與 Python fixture 的差異

- TypeScript SDK 2.4.0 遇到無效的 `x-mcp-header`
  註釋時會記錄警告，但仍會註冊工具。Python 則會擲出 `InvalidSignature`.
  因此 `src/mcpParams.ts` 會自行掃描註釋，而閘道會使用該次
  掃描結果。
- SDK 會將路由標頭檢查保留在內部，因此 `src/gateway.ts` 會檢查
  `Mcp-Method`, `Mcp-Name`以及通訊協定版本本身。
- 只有 Python 測試會涵蓋 `resources/read` URI 檢查，以及 `Origin`
  和 GET 請求的拒絕測試，還有使用新鍵重複預訂的示範。
  TypeScript 閘道亦會拒絕 `Origin` 標頭及非 POST 請求，但
  沒有任何 TypeScript 測試會測試這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->