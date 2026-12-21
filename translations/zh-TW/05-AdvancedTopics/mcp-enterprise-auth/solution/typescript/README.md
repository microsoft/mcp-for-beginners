# 企業級驗證實驗：TypeScript 解決方案

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個移植版在程序內執行實驗的核心契約，使用相同的本機簽發者、
受眾和用戶端 ID，與 [Python 解決方案](../python/README.md)相同。它
不需要 MCP SDK，因為它涵蓋的是權杖簽發與檢查，而非
MCP 傳輸。每次執行都會產生自己的簽署金鑰，因此儲存庫中不會存放
金鑰。

## 先決條件

- Node.js 26.14.0
- 不需要雲端資源、帳戶或網路連線

## 執行方式

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。若要列印各個情境中不含權杖的
摘要，請執行 `npm start`.

## 測試驗證的內容

每項測試最後都會在 `src/audit.ts`中執行稽核，以驗證每個已
簽發或接受的權杖，並在任何流程擴大存取權時擲出錯誤。必須
停止的流程也不會回傳權杖或工具結果。

| 條件 | 測試 |
| --- | --- |
| ID-JAG 交換流程中有三個不同的受眾，且 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 用戶端憑證權杖沒有使用者主體，且無法呼叫使用者委派的工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 拒絕受眾錯誤的權杖，並以受眾正確的權杖作為對照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未公告 EMA 時，改用使用者委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 必須使用 EMA 或沒有替代方案時，會乾淨地失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 不符會在任何權杖請求送出前讓用戶端停止 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 更新權杖遭拒後，會以相同的範圍重新授權 | `handles a declined refresh token by re-authorizing with the same scopes` |
| 若 AS 未列出該項，便不會發出 `offline_access` 請求 | `doesn't ask for offline_access when the AS doesn't list it` |
| 更新權杖絕不會新增範圍 | `never lets a refresh add scopes` |
| 依 SEP-2351 順序排列含路徑的中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 依簽發者索引憑證 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 的使用者委派， `resource`，以及逐步提升驗證強度 | `user delegation steps up to notes:write and acts for Alice` |

如果你移除 `iss` 比較 `checkAuthorizationResponse` 中的
`src/client.ts`，兩項 RFC 9207 測試就會失敗。

## 此移植版未涵蓋的內容

Python 實驗也涵蓋以下項目，但此移植版沒有：

- 使用測試資料驗證 MCP Python SDK 驗證提供者
- 伺服器搬移後的 CIMD 和 DCR 註冊，以及 DCR `application_type`
- ID-JAG 宣告違規和 IdP 群組原則的表格
- 一項會傳送不相符的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。
  資源伺服器會檢查這些標頭，但此移植版中沒有測試會傳送不相符的標頭。
- 逐字稿與 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->