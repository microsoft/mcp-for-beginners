# TypeScript 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本移植自 [Python 測試夾具](../python/README.md) 採用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 並
`@modelcontextprotocol/server`)。它只有測試，沒有操作導覽
指南。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件與設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝其中指定的確切版本 `package-lock.json`SDK 套件
固定為 2.4.0。實驗也使用 `jose` 來簽署及驗證實驗用權杖
以及 `zod` 作為工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 項測試通過：摘要會顯示 `tests 27`, `pass 27`以及
`fail 0`. `npm run build`
會以嚴格模式對來源檔與測試執行型別檢查，並寫入 `dist/`.

測試皆離線執行。只有閘道會監聽迴圈位址連接埠，該連接埠由
作業系統選取。閘道會在程序內呼叫 MCP 伺服器及提供者 stub
因此此連接埠不會有獨立的伺服器或提供者監聽器。

| 測試群組 | 判準 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，且通訊協定版本也必須與本文相符； `tools/list` 未指定 `Mcp-Name` 即可通過。 |
| 「Mcp-Param-Region 必須與註記的 region 引數一致」 | SDK 用戶端會同步帶入 `Region`；無效註記及標頭/本文不符會遭拒。 |
| 「授權來自權杖，絕不來自標頭」 | 簽發者、對象及到期時間錯誤 (401) 與範圍錯誤分開處理 (403)；身分僅來自權杖。 |
| 「逐步提升授權」 | 挑戰、同意、範圍聯集、一次重試、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| 「W3C 追蹤內容會跨越 MCP 跳點」 | 相同追蹤 ID、新 span ID，並保留 `tracestate`，並移除敏感 baggage。 |
| 「捨棄回應後重試，不會造成第二次副作用」 | 使用相同作業索引鍵的新請求 ID 只會建立一筆預約。 |

本課程的 [驗證行為](../../README.md#verify-the-behavior) 表格
會將每個測試名稱對應至其判準。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 政策閘道、 `startStack()`，以及捨棄回應的故障注入。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 與 `get_forecast` 以及 `book_slot`、冪等性 `BookingStore`，以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭鏡像、有限次逐步提升授權、追蹤內容及安全重試。 |
| `src/tokens.ts` | 實驗用簽發者：HS256 權杖、範圍階層、同意，以及與 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 剖析、baggage 篩選，以及記憶體內 span 記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 透過……執行測試 `tsx`. |

## 與 Python 測試夾具的差異

- TypeScript SDK 2.4.0 遇到無效的 `x-mcp-header`
  註記時會記錄警告，並仍然註冊工具。Python 則會擲出 `InvalidSignature`.
  因此 `src/mcpParams.ts` 會自行掃描註記，而閘道會使用該
  掃描結果。
- SDK 將路由標頭檢查保留在內部，因此 `src/gateway.ts` 會檢查
  `Mcp-Method`, `Mcp-Name`，以及通訊協定版本本身。
- 只有 Python 測試會涵蓋 `resources/read` URI 檢查、 `Origin`
  及 GET 請求拒絕，以及使用新索引鍵重複預訂的示範。
  TypeScript 閘道也會拒絕 `Origin` 標頭及非 POST 請求，但
  沒有 TypeScript 測試涵蓋這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->