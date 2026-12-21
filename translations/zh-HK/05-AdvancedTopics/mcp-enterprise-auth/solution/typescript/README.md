# 企業驗證實驗：TypeScript 解決方案

> 本課程的目標是 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版本在同一程序內執行實驗的核心契約，使用相同的本機簽發者、
受眾，以及與 [Python 解決方案](../python/README.md)相同的用戶端 ID。它
不需要 MCP SDK，因為它涵蓋的是權杖簽發和檢查，而非
MCP 傳輸。每次執行都會產生自己的簽署金鑰，因此儲存庫內不會存放任何
金鑰。

## 先決條件

- Node.js 26.14.0
- 不需要雲端資源、帳戶或網絡連線

## 執行方法

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。如要列印每個情境中不含權杖的摘要，請執行
執行 `npm start`.

## 測試證明的事項

每項測試都會以稽核作結；稽核會在 `src/audit.ts`中驗證每個權杖
是否曾獲簽發或接受，並在任何流程擴大存取權限時擲出錯誤。必須停止的流程
也不會有權杖回應或工具結果。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換中有三個不同的受眾，而 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 用戶端憑證權杖沒有使用者主體，不能呼叫委派給使用者的工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 受眾錯誤的權杖會遭拒，同時會以受眾正確的權杖作對照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未有宣告 EMA 時，改用使用者委派作後備方案 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 必須使用 EMA 或沒有後備方案時，會乾淨地失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 的 `iss` 不匹配會在任何權杖要求前阻止用戶端 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 拒絕重新整理權杖後，會以相同範圍重新授權 | `handles a declined refresh token by re-authorizing with the same scopes` |
| AS 未有列出 `offline_access` 時不會發出要求 | `doesn't ask for offline_access when the AS doesn't list it` |
| 重新整理權杖絕不會增加範圍 | `never lets a refresh add scopes` |
| 符合 SEP-2351 順序的含路徑中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 憑證以簽發者作為索引 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 進行使用者委派， `resource`，以及逐步提升 | `user delegation steps up to notes:write and acts for Alice` |

如果你移除 `iss` 比較的 `checkAuthorizationResponse` 中的
`src/client.ts`，兩項 RFC 9207 測試便會失敗。

## 此移植版本未涵蓋的內容

Python 實驗亦涵蓋以下內容，但此移植版本沒有：

- 使用 MCP Python SDK 驗證提供者對照測試資料進行測試
- 伺服器遷移後的 CIMD 和 DCR 註冊，以及 DCR `application_type`
- ID-JAG 宣告違規和 IdP 群組政策的表格
- 傳送不相符的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。
  資源伺服器會檢查這些標頭，但此移植版本沒有任何測試會傳送不相符的標頭。
- 對話記錄與 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->