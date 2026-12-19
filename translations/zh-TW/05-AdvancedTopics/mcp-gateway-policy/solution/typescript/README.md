# TypeScript 中的閘道政策

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個移植自 [Python 範例](../python/README.md) 使用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 以及
`@modelcontextprotocol/server`)。此專案僅包含測試，沒有操作指南
腳本。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件與設定

請使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝 `package-lock.json`中指定的確切版本。SDK 套件
固定為 2.4.0。本實驗也使用 `jose` 來簽署及驗證實驗權杖
以及 `zod` 工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 個測試通過：摘要會顯示 `tests 27`, `pass 27`，以及
`fail 0`. `npm run build`
會以嚴格模式對原始碼和測試進行型別檢查，並寫入 `dist/`.

測試皆離線執行。只有閘道會監聽迴路位址上的連接埠，該連接埠由
作業系統選擇。閘道會在程序內呼叫 MCP 伺服器和提供者 stub
因此此連接埠不會有獨立的伺服器或提供者監聽器。

| 測試群組 | 判定標準 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，且通訊協定版本也必須與本文相符； `tools/list` 不帶 `Mcp-Name` 即通過。 |
| 「Mcp-Param-Region 與標註的 region 引數相符」 | SDK 用戶端會鏡像 `Region`；無效的標註與標頭/本文不相符時會遭到拒絕。 |
| 「授權來自權杖，絕非標頭」 | 簽發者、對象及到期時間錯誤 (401) 與權限範圍錯誤分開處理 (403)；身分只來自權杖。 |
| 「升級授權」 | 挑戰、同意、權限範圍聯集、一次重試、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| 「W3C 追蹤內容跨越 MCP 跳點」 | 追蹤 ID 相同、Span ID 不同，並保留 `tracestate`，且會捨棄敏感的行李資料。 |
| 「回應遭捨棄時會重試，且不會產生第二次副作用」 | 使用相同作業索引鍵的新請求 ID 只會建立一次預約。 |

本課程的 [行為驗證](../../README.md#verify-the-behavior) 表格
將每個測試名稱對應至其判定標準。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 政策閘道、 `startStack()`以及遭捨棄回應的故障情況。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 含有 `get_forecast` 和 `book_slot`、冪等的 `BookingStore`以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭鏡像、有限次升級授權、追蹤內容和安全重試。 |
| `src/tokens.ts` | 實驗用簽發者：HS256 權杖、權限範圍階層、同意，以及與 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 剖析、行李資料篩選，以及記憶體內的 Span 記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 測試透過 `tsx`. |

## 與 Python 範例的差異

- TypeScript SDK 2.4.0 遇到無效的 `x-mcp-header`
  標註仍會註冊該工具。Python 則會擲出 `InvalidSignature`.
  因此 `src/mcpParams.ts` 會自行掃描標註，而閘道會使用該
  掃描結果。
- SDK 將路由標頭檢查保留在內部，因此 `src/gateway.ts` 會自行檢查
  `Mcp-Method`, `Mcp-Name`以及通訊協定版本。
- 只有 Python 測試涵蓋 `resources/read` URI 檢查、 `Origin`
  以及 GET 請求拒絕和使用新索引鍵造成重複預約的示範。
  TypeScript 閘道也會拒絕 `Origin` 標頭和非 POST 請求，但
  沒有 TypeScript 測試會執行這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->