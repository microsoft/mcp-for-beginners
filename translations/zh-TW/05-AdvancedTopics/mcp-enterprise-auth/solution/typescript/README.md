# 企業驗證實驗室：TypeScript 解決方案

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版會在程序內執行實驗室的核心契約，使用相同的本機簽發者、
受眾與用戶端 ID，與 [Python 解決方案](../python/README.md)相同。它
不需要 MCP SDK，因為涵蓋的是權杖簽發與檢查，而非
MCP 傳輸。每次執行都會產生簽署金鑰，因此儲存庫中沒有任何
金鑰。

## 先決條件

- Node.js 26.14.0
- 不需要雲端資源、帳戶或網路存取

## 執行方式

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。若要列印各情境的
不含權杖的摘要，請執行 `npm start`.

## 測試證明的內容

每項測試結束時都會進行稽核，並在 `src/audit.ts`中，確認每個權杖
已簽發或接受，若任何流程擴大了存取權限則會擲出錯誤。必須
停止的流程也不會有權杖回應或工具結果。

| 條件 | 測試 |
| --- | --- |
| ID-JAG 交換中有三個不同的受眾，且 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 用戶端憑證權杖沒有使用者主體，且無法呼叫使用者委派的工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 錯誤受眾的權杖會遭拒，並以受眾正確的權杖作為對照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未公告 EMA 時改用使用者委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 要求 EMA 或沒有備援方式時，會明確失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 的 `iss` 不相符會在任何權杖請求前中止用戶端 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 遭拒的 refresh token 會導致使用相同範圍重新授權 | `handles a declined refresh token by re-authorizing with the same scopes` |
| AS 未列出時不會有 `offline_access` 請求 | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh 絕不會增加範圍 | `never lets a refresh add scopes` |
| 依 SEP-2351 順序排列的含路徑中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 憑證以簽發者為索引 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 的使用者委派， `resource`，以及逐步升級 | `user delegation steps up to notes:write and acts for Alice` |

如果你移除 `iss` 比對 `checkAuthorizationResponse` 中的
`src/client.ts`，兩項 RFC 9207 測試就會失敗。

## 此移植版未涵蓋的內容

Python 實驗室也涵蓋以下內容，而此移植版沒有：

- MCP Python SDK 的驗證提供者與測試 fixture
- 伺服器移動後的 CIMD 和 DCR 註冊，以及 DCR `application_type`
- ID-JAG 宣告違規和 IdP 群組原則的表格
- 傳送不相符的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。該
  資源伺服器會檢查這些內容，但此移植版沒有任何測試傳送不相符值。
- 逐字稿與 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->