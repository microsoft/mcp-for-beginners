# TypeScript 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個移植版本的 [Python 測試夾具](../python/README.md) 採用模組化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 及
`@modelcontextprotocol/server`)。它只有測試，沒有逐步教學
指令碼。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Node.js 26.14.0。在此目錄中：

```powershell
npm ci
```

`npm ci` 會安裝 `package-lock.json`中的確切版本。SDK 套件
固定使用 2.4.0。實驗亦使用 `jose` 簽署及驗證實驗用權杖
以及 `zod` 作為工具輸入結構描述。

## 驗證

```powershell
npm test
npm run build
```

預期有 27 項測試通過：摘要會顯示 `tests 27`, `pass 27`，而且
`fail 0`. `npm run build`
會以 strict 模式對來源檔案及測試進行型別檢查，並寫入 `dist/`.

測試離線執行。只有閘道會監聽迴送位址埠口，而該埠口由
作業系統選取。閘道會在同一程序內呼叫 MCP 伺服器及供應商 stub
，因此此埠口沒有獨立的伺服器或供應商監聽程序。

| 測試組別 | 準則 |
| --- | --- |
| 「路由標頭必須與本文相符」 | `Mcp-Method`, `Mcp-Name`，而且協定版本必須與本文相符； `tools/list` 不帶 `Mcp-Name` 即可通過。 |
| 「Mcp-Param-Region 必須與帶註解的 region 引數相符」 | SDK 用戶端會對應 `Region`；無效註解及標頭/本文不相符時會遭拒絕。 |
| 「授權只根據權杖，而非標頭」 | 簽發者、受眾及到期時間錯誤 (401) 與範圍錯誤分開處理 (403)；身份只取自權杖。 |
| 「逐步提升授權」 | 挑戰、同意、範圍聯集、一次重試、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| 「W3C 追蹤內容會經過 MCP 跳轉」 | 追蹤 ID 相同、Span ID 更新，並保留 `tracestate`，以及移除敏感的行李資料。 |
| 「遺失的回應會重試，而不會產生第二次副作用」 | 使用相同操作鍵的新要求只會建立一筆預訂。 |

本課程的 [行為驗證](../../README.md#verify-the-behavior) 表格
將每個測試名稱對應至其準則。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `src/gateway.ts` | 政策閘道、 `startStack()`以及遺失回應故障。 |
| `src/mcpParams.ts` | `x-mcp-header` 掃描、 `Mcp-Param-*` 編碼及標頭/本文驗證。 |
| `src/server.ts` | `McpServer` 與 `get_forecast` 及 `book_slot`、冪等 `BookingStore`，以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：標頭鏡像、有限次逐步提升授權、追蹤內容及安全重試。 |
| `src/tokens.ts` | 實驗用簽發者：HS256 權杖、範圍階層、同意，以及與 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 剖析、行李資料篩選及記憶體內的 Span 記錄。 |
| `test/gateway.test.ts` | 27 `node:test` 測試透過 `tsx`. |

## 與 Python 測試夾具的差異

- TypeScript SDK 2.4.0 會在無效的 `x-mcp-header`
  註解上記錄警告，但仍會註冊工具。Python 則會拋出錯誤 `InvalidSignature`.
  因此， `src/mcpParams.ts` 會自行掃描註解，而閘道會使用該
  掃描結果。
- SDK 將路由標頭檢查保留在內部，因此 `src/gateway.ts` 會檢查
  `Mcp-Method`, `Mcp-Name`以及協定版本本身。
- 只有 Python 測試會涵蓋 `resources/read` URI 檢查、 `Origin`
  及 GET 拒絕處理，以及使用新鍵重複預訂的示範。
  TypeScript 閘道亦會拒絕 `Origin` 標頭及非 POST 要求，但
  沒有 TypeScript 測試會測試這些路徑。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->