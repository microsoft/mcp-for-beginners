# 企業驗證實驗：TypeScript 解決方案

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版本會在程序內執行實驗的核心契約，使用相同的本機簽發者、
受眾及客戶端 ID，與 [Python 解決方案](../python/README.md)相同。它
不需要 MCP SDK，因為它涵蓋的是權杖簽發及檢查，而非
MCP 傳輸。每次執行都會產生自己的簽署金鑰，因此存放庫不會存有任何
金鑰。

## 先決條件

- Node.js 26.14.0
- 不需要雲端資源、帳戶或網絡存取

## 執行方式

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。如要列印每個情境的
不含權杖的摘要，請執行 `npm start`.

## 測試證明的內容

每項測試結束時都會執行一次審核，並在 `src/audit.ts`中
驗證每個已簽發或已接受的權杖；如果任何流程擴大了存取權限，便會擲出錯誤。必須
停止的流程亦不會有權杖回應或工具結果。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換中有三個不同的受眾，而 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 客戶端憑證權杖沒有使用者主體，亦無法呼叫使用者委派工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 錯誤受眾的權杖會被拒絕，並以受眾正確的權杖作對照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未公布 EMA 時，改用使用者委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 必須使用 EMA 或沒有後備方案時，會乾淨地失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 不匹配會在提出任何權杖要求前令客戶端停止 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 重新整理權杖遭拒後，會以相同的範圍重新授權 | `handles a declined refresh token by re-authorizing with the same scopes` |
| 不會提出 `offline_access` 要求（當 AS 沒有列出它時） | `doesn't ask for offline_access when the AS doesn't list it` |
| 重新整理權杖絕不會增加範圍 | `never lets a refresh add scopes` |
| SEP-2351 順序中的含路徑中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 憑證以簽發者為鍵 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 的使用者委派、 `resource`及逐步提升驗證 | `user delegation steps up to notes:write and acts for Alice` |

如果你移除 `iss` 比較設定（在 `checkAuthorizationResponse` 中的
`src/client.ts`，兩項 RFC 9207 測試便會失敗。

## 此移植版本未涵蓋的內容

Python 實驗亦涵蓋以下內容，但此移植版本沒有：

- 使用 MCP Python SDK 驗證提供者對照測試裝置
- 伺服器遷移後的 CIMD 和 DCR 註冊，以及 DCR `application_type`
- ID-JAG 聲明違規及 IdP 群組政策的表格
- 傳送不匹配的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。
  資源伺服器會檢查這些標頭，但此移植版本沒有測試會傳送不匹配的值。
- 對話記錄與 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->