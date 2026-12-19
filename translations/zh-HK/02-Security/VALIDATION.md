# 模組 02 遷移證據

觀察日期： **2026 年 12 月 3 日 (UTC)**. 本報告涵蓋英文版
模組 02 課程及 `samples/cimd-dcr-auth`，而非整個課程。
此次遷移建基於另一項依賴項更新：
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
它不會合併、修改或取代該拉取要求。

## 目標及來源

- 協定： [MCP `2026-07-28`][spec]，即驗證日期當時最新的官方穩定版本
  觀察所得。
- 執行環境：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：server/client/core **2.4.0**, Node 配接器
  **2.1.2**, Express 配接器 **2.0.2**.
- Inspector： **2.17.0**, 由官方發布來源以提交版本
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置而成的 CLI `--version` 會回傳 `2.17.0`.

範例依循已核實的 SDK 宣告及以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([新式服務工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([原語註冊及範圍挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調流程及簽發者綁定][oauth]).

這些是來源參考，並非聲稱課程範例是複製
自上游範例。課程測試是原創的整合程式碼。

## 原生指令結果

從 `02-Security/samples/cimd-dcr-auth` 執行，並使用上述執行環境：

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| 檢查項目 | 觀察結果 |
| --- | --- |
| 乾淨的 lockfile 安裝 | 通過 |
| TypeScript 嚴格模式建置 | 通過 |
| 原生測試 | 21 項通過，包括原有的 12 項測試 |
| 真實 Inspector CLI 整合 | 1 項通過：列出工具、呼叫兩項工具 |
| 較早前的原生 npm audit | 結束碼 0；沒有回傳任何發現 |
| 最後一次 audit 更新 | 未經核實：HTTP 429；直接連線至登錄檔時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 以指出已安裝或
從來源建置的 2.17.0 CLI 入口點。它會使用與測試執行程式相同的 Node
可執行檔來執行該檔案。它不會全域安裝 Inspector，也不會
使用任何人已儲存的 OAuth 憑證。

未有核實 Inspector 的 npm 套件：在準備 audit 期間，已設定的登錄檔
沒有提供 2.17.0 套件。此處成功執行
是官方 <strong>來源建置</strong>, 的證據，
而非證明 `npx` 在所有登錄檔中都能解析該版本。

向已設定的登錄檔進行最後一次公告更新時，回傳了 HTTP
`429 Too Many Requests`。另一次向 `registry.npmjs.org` 發出的要求
TLS 握手失敗；並沒有停用 TLS 驗證。較早前一次成功的
audit 沒有發現任何問題，但這兩次更新失敗都不代表 audit 結果乾淨。

## 測試涵蓋範圍

資源伺服器在測試及正常啟動時，均使用相同的應用程式工廠及 JWT 驗證器。
正式環境沒有略過驗證的機制。
隔離的簽發者只會在 `test/` 之下存在，並會為每個測試固定資料
產生全新的簽署金鑰。

- 實際 HTTP `server/discover`, `tools/list`要求，以及兩項 `tools/call`
  操作；新式要求中繼資料及鏡像標頭。
- `resultType: "complete"`、私有探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊式初始化，以及 `405` 適用於
  工作階段式 GET/及 DELETE 操作。
- JWT 驗證、缺少或格式錯誤的授權資料、到期、簽發者、
  對象、用戶端身分、範圍、Host 及 Origin 行為。
- `403 insufficient_scope` 並在執行前提供可探索的範圍挑戰
  `greet` ； `registration-info` 仍可供已驗證的呼叫者使用。
- 使用官方 SDK 進行 S256 授權碼交換及資源指示器測試。
  測試簽發者會將授權碼綁定至其挑戰、用戶端、重新導向 URI
  及資源，然後簽發資源伺服器會接受的真實 JWT。
- 交換前執行 RFC 9207 簽發者檢查、精確比對簽發者，以及
  選擇其他授權伺服器時按簽發者鍵值註冊。
- DCR 要求/回應相容性、CIMD 識別碼/文件結構，以及
  將服務故障保留為錯誤，而非視作驗證
  成功，或退回無效使用者權杖的處理方式。

此範例沒有宣告任何資源、提示、訂閱、應用程式狀態控制代碼或 MRTR
互動。課程會講解這些項目的安全要求，但不會聲稱它們已納入測試範圍。
亦不會將其列作已實作的測試範圍。

## 文件及涵蓋範圍限制

全部六篇英文安全課程及範例 README 均指出目標
版本及現行授權/安全參考資料。亦已修正所提供的參考
連結。翻譯內容及翻譯圖片維持不變；
翻譯工作流程必須使用這些英文來源重新產生。

相對於 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

標準範圍內的 Markdown lint 仍然 <strong>未能通過</strong> 現有格式檢查：
原有七份文件合共 659 項發現，而未變更的安全基線有 666 項，
另一次排除行長限制的比較結果為 272 項，對比 278 項。
此次遷移並未聲稱 lint 結果乾淨，
亦沒有停用整個程式碼庫的 lint 規則。

範圍內的 Markdown 連結審核已解析全部 37 個本機檔案連結，並檢查
新增的要求模型錨點。在 77 個不同的外部 URL 中，75 個成功回應。
ISO 27001 頁面回傳 HTTP 403，而連結到的 Microsoft
Tech Community API Management 文章回傳 HTTP 400；兩者均
**未經核實，**, 並非已確認失效，也沒有被悄悄計作通過。
本次檢查不包括原始 HTML 連結、程式碼區塊內的 URL，以及不相關的錨點。
不屬於本次檢查範圍。

OAuth 測試透過迴路連線簽發者模擬同意流程及重新導向。
這並非真實識別提供者的/瀏覽器測試。公開 HTTPS CIMD
代管及擷取、真實使用者同意、提供者儀表板設定、
更新權杖政策、雲端部署及正式環境 SSRF/輸出流量
執行限制仍屬 <strong>未經核實</strong>. 請使用持續維護的授權提供者，
並在部署前套用 [現行授權][auth] 及 [安全指引][security]
。

依賴項 audit 是特定時間點的套件管理程式結果，並非
安全認證、GitHub 警示的解決方案，或對每項
工具行為的審核。本公開報告不包含原始警示記錄及私有 audit 資料
。

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->