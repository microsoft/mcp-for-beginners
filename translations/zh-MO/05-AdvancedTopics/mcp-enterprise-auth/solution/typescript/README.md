# 企業驗證實驗室：TypeScript 解決方案

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版本會在同一個程序內執行實驗室的核心合約，使用相同的本機發行者、
受眾及用戶端 ID，與 [Python 解決方案](../python/README.md)。它
不需要 MCP SDK，因為它涵蓋的是權杖簽發及檢查，而非
MCP 傳輸。每次執行都會產生其簽署金鑰，因此儲存庫內沒有
金鑰。

## 先決條件

- Node.js 26.14.0
- 無需雲端資源、帳戶或網絡存取

## 執行

在此資料夾中執行：

```powershell
npm ci
npm run build
npm test
```

預期會看到 `tests 13`, `pass 13`，以及 `fail 0`。如要列印各個情境的
不含權杖的摘要，請執行 `npm start`.

## 測試證明的內容

每項測試都會以稽核作結，並在 `src/audit.ts`中驗證每個權杖
的簽發或接受情況；若任何流程擴大了存取權限便會擲出錯誤。必須
停止的流程亦不會有權杖回應或工具結果。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換中的三個不同受眾，而 MCP 伺服器會拒絕 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 用戶端憑證權杖沒有使用者主體，亦不能呼叫使用者委派工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 受眾錯誤的權杖會被拒絕，並有受眾正確的對照組 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未宣告 EMA 時，回退至使用者委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 必須使用 EMA 或沒有回退方案時，會乾淨地失敗 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 不匹配會在任何權杖請求前令用戶端停止 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 被拒絕的重新整理權杖會導致重新授權，並使用相同範圍 | `handles a declined refresh token by re-authorizing with the same scopes` |
| 沒有 `offline_access` 若 AS 未列出它，便不會發出請求 | `doesn't ask for offline_access when the AS doesn't list it` |
| 重新整理絕不會增加範圍 | `never lets a refresh add scopes` |
| 按 SEP-2351 順序排列的含路徑中繼資料 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 憑證按發行者作為索引 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 的使用者委派、 `resource`，以及逐步驗證 | `user delegation steps up to notes:write and acts for Alice` |

如果移除 `iss` 比較，從 `checkAuthorizationResponse` 內的
`src/client.ts`，兩項 RFC 9207 測試便會失敗。

## 此移植版本未涵蓋的內容

Python 實驗室亦涵蓋以下內容，而此移植版本未有：

- MCP Python SDK 驗證提供者與測試資料
- 伺服器遷移後的 CIMD 及 DCR 註冊，以及 DCR `application_type`
- ID-JAG 聲明違規及 IdP 群組政策的列表
- 發送不相符的 `Mcp-Method` 或 `Mcp-Name` 標頭的測試。該
  資源伺服器會檢查它們，但此移植版本沒有測試會發送不相符的標頭。
- 對話紀錄及 README 一致性檢查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->