# 企業驗證實驗：TypeScript 方案

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版本會在程序內執行實驗的核心合約，並使用相同的本機簽發者、
受眾及用戶端 ID，與 [Python 方案](../python/README.md)相同。它
不需要 MCP SDK，因為它涵蓋的是權杖簽發及檢查，而非
MCP 傳輸。每次執行都會產生簽署金鑰，因此儲存庫不會存放任何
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

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。若要列印各個情境的
不含權杖的摘要，請執行 `npm start`.

## 測試證明了甚麼

每項測試結束時都會執行稽核，並以 `src/audit.ts`驗證每個權杖是否
已簽發或已接受；若任何流程擴大了存取權限，便會拋出錯誤。必須
停止的流程也不會傳回權杖或工具結果。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換中有三個不同的受眾，而 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 用戶端憑證權杖沒有使用者主體，亦無法呼叫使用者委派工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 拒絕錯誤受眾的權杖，並以受眾正確的權杖作對照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未宣告 EMA 時，改用使用者委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 必須使用 EMA 或沒有後備方案時，會清楚失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 不相符會令用戶端在提出任何權杖請求前停止 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 不會發出 | `handles a declined refresh token by re-authorizing with the same scopes` |
| 請求（當 AS 未列出該項時） `offline_access` 重新授權時會沿用相同的範圍 | `doesn't ask for offline_access when the AS doesn't list it` |
| 重新整理權杖絕不會增加範圍 | `never lets a refresh add scopes` |
| 依 SEP-2351 順序排列、包含路徑的中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 憑證以簽發者為鍵值 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用者委派，採用 PKCE、 `resource`及 step-up | `user delegation steps up to notes:write and acts for Alice` |

如果你移除 `iss` 的比較，從 `checkAuthorizationResponse` 中的
`src/client.ts`，兩項 RFC 9207 測試便會失敗。

## 此移植版本未涵蓋的內容

Python 實驗亦涵蓋以下內容，但此移植版本沒有：

- 針對測試裝置的 MCP Python SDK 驗證提供者
- 伺服器遷移後的 CIMD 及 DCR 註冊，以及 DCR `application_type`
- ID-JAG 聲明違規及 IdP 群組政策的列表
- 傳送不相符的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。
  資源伺服器會檢查這些標頭，但此移植版本中沒有測試會傳送不相符的標頭。
- 對話記錄與 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->