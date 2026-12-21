# TypeScript 閘道政策

> 本課的目標版本是 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個 [Python fixture](../python/README.md) 採用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 和
`@modelcontextprotocol/server`)。它只有測試，沒有逐步講解
腳本。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝其中指定的確切版本 `package-lock.json`。SDK 套件
固定為 2.4.0。實驗亦會使用 `jose` 簽署及驗證實驗用 token
以及 `zod` 作為工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 項測試通過：摘要會顯示 `tests 27`, `pass 27`，以及
`fail 0`. `npm run build`
會以嚴格模式對來源檔案及測試進行類型檢查，並寫入 `dist/`.

測試不會連線上網。只有閘道會在 loopback 連接埠上監聽，該連接埠由
作業系統指定。閘道會在程序內呼叫 MCP 伺服器及 provider stub
，因此此連接埠不會有獨立的伺服器或 provider 監聽器。

| 測試組別 | 準則 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，而協定版本亦必須與本文相符； `tools/list` 毋須 `Mcp-Name` 便會通過。 |
| 「Mcp-Param-Region 會反映已註釋的 region 引數」 | SDK 客戶端會鏡像 `Region`；無效的註釋及標頭與/本文不符時會被拒絕。 |
| 「授權來自 token，而非標頭」 | 發行者、受眾及到期時間驗證失敗 (401) 與範圍驗證失敗分開處理 (403)；身分只會從 token 取得。 |
| 「step-up 授權」 | 挑戰、同意、範圍聯集、重試一次、拒絕、限制重試次數，以及 RFC 9207 `iss`. |
| 「W3C trace context 會跨越 MCP hop」 | trace ID 相同、span ID 不同、保留 `tracestate`，並捨棄敏感的 baggage。 |
| 「捨棄回應後重試，不會再次產生副作用」 | 使用新的請求 ID 和相同的操作 key，只會建立一項預約。 |

本課的 [驗證行為](../../README.md#verify-the-behavior) 表格
會將每個測試名稱對應至其準則。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 政策閘道、 `startStack()`以及捨棄回應的故障。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 包括 `get_forecast` 和 `book_slot`、冪等 `BookingStore`，以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭鏡像、有限次 step-up、trace context，以及安全重試。 |
| `src/tokens.ts` | 實驗用發行者：HS256 token、範圍層級、同意，以及與 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 剖析、baggage 篩選，以及記憶體內的 span 記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 測試會透過 `tsx`. |

## 與 Python fixture 的差異

- TypeScript SDK 2.4.0 遇到無效的 `x-mcp-header`
  註釋時會記錄警告，並仍然註冊工具。Python 則會引發 `InvalidSignature`.
  因此 `src/mcpParams.ts` 會自行掃描註釋，而閘道會使用該
  掃描。
- SDK 會在內部保留其路由標頭檢查，因此 `src/gateway.ts` 會檢查
  `Mcp-Method`, `Mcp-Name`以及協定版本本身。
- 只有 Python 測試會涵蓋 `resources/read` URI 檢查、 `Origin`
  以及拒絕 GET 請求，還有使用新 key 示範重複預約。
  TypeScript 閘道亦會拒絕 `Origin` 標頭及非 POST 請求，但
  沒有 TypeScript 測試會測試這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->