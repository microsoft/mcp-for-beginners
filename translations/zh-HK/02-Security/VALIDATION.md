# 模組 02 遷移佐證

觀察日期為 **2026年12月3日 (UTC)**. 本報告涵蓋英文版
模組 02 課程及 `samples/cimd-dcr-auth`，並非整個課程。
此遷移建基於另一項獨立的依賴項更新，見
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
它不會合併、修改或取代該拉取請求。

## 目標及來源

- 協定： [MCP `2026-07-28`][spec]，即驗證日期當日觀察到的最新官方穩定版本
  於驗證日期觀察到。
- 執行環境：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：server/client/core **2.4.0**, Node 配接器
  **2.1.2**, Express 配接器 **2.0.2**.
- Inspector： **2.17.0**, 以官方發佈原始碼在提交版本
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置後 CLI 的 `--version` 會傳回 `2.17.0`.

範例遵循已核實的 SDK 宣告及以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([現代化服務工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([原語註冊及 scope 挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調流程及 issuer 綁定][oauth]).

這些是來源參考，並非聲稱課程範例是複製自
上游範例。課程測試是原創整合程式碼。

## 原生指令結果

由 `02-Security/samples/cimd-dcr-auth` 在上述執行環境下執行：

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| 檢查項目 | 觀察結果 |
| --- | --- |
| 以乾淨 lockfile 安裝 | 通過 |
| TypeScript strict 建置 | 通過 |
| 原生測試 | 21 項通過，包括原有的 12 項測試 |
| 真實 Inspector CLI 整合測試 | 1 項通過：列出工具、呼叫兩項工具 |
| 較早的原生 npm audit | 結束代碼 0；沒有發現任何問題 |
| 最終 audit 更新 | 未經驗證：HTTP 429；直接連線至 registry 時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 指定已安裝或
源碼建置的 2.17.0 CLI 進入點。它會使用與測試執行器相同的 Node
可執行檔執行該檔案。它不會全域安裝 Inspector，亦不會
使用任何人的已儲存 OAuth 憑證。

Inspector 的 npm 套件未經驗證：指定的 registry
在審核準備期間未有提供 2.17.0 套件。此處成功
執行是官方 <strong>原始碼建置</strong>, 的佐證，
而非證明 `npx` 在所有 registry 中都能解析該版本。

最終使用指定的 registry 更新安全公告時，傳回 HTTP
`429 Too Many Requests`。另一次對 `registry.npmjs.org` 的請求
TLS 握手失敗；沒有停用 TLS 驗證。較早成功的
audit 雖然傳回零項發現，但兩次更新失敗都不代表 audit 結果乾淨。

## 測試涵蓋範圍

資源伺服器在
測試及正常啟動時均使用相同的應用程式工廠及 JWT 驗證器。正式環境沒有驗證繞過。
隔離的 issuer 只存在於 `test/` ，並會為每個 fixture 產生新的簽署
金鑰。

- 實際 HTTP `server/discover`, `tools/list`，以及兩項 `tools/call`
  操作；現代請求中繼資料及鏡像標頭。
- `resultType: "complete"`私有探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊式初始化，以及 `405` 適用於
  類 session 的 GET/及 DELETE 操作。
- JWT 驗證、缺少及格式錯誤的授權資料、到期、issuer、audience、client 身分、scope、Host 及 Origin 行為。
  在執行
- `403 insufficient_scope` 之前提供可探索的 scope challenge
  `greet` ； `registration-info` 對已驗證的呼叫者仍然可用。
- 使用官方 SDK 和資源指示器進行 S256 授權碼交換。
  測試 issuer 會將代碼綁定至其 challenge、client、redirect URI
  及 resource，然後簽發資源伺服器接受的真實 JWT。
- RFC 9207 issuer 檢查會在交換前執行，並進行精確的 issuer 比對；
  選取另一授權伺服器時，會使用以 issuer 為鍵的註冊。
- DCR 請求/回應相容性、CIMD 識別碼/文件結構，以及
  將服務失敗保留為錯誤，而非視作驗證成功
  或回退為無效使用者 token。

此範例沒有宣告任何 resources、prompts、subscriptions、application state handles 或 MRTR
互動。課程中有說明其安全要求，
但沒有將其說成已實作的測試涵蓋範圍。

## 文件及涵蓋範圍限制

六篇英文安全課程及範例 README 均指出目標
版本及現行授權/安全資料。已加入提供的參考
連結修正。翻譯及翻譯圖片維持不變；
翻譯工作流程必須從這些英文來源重新產生。

翻譯來源，相對於 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

標準的指定範圍 Markdown lint 仍然 <strong>未能通過</strong> ，原因是現有格式問題：
原有七份文件中有 659 項發現，相比未更改的安全基線 666 項，
另一次排除行長度的比較顯示 272 項，相比 278 項。
此遷移並未聲稱 lint 結果乾淨，也沒有停用全 repository 的 lint
規則。

指定範圍的 Markdown 連結審核已解析所有 37 個本機檔案連結，並檢查
新增的 request-model 錨點。在 77 個不同的外部 URL 中，有 75 個成功回應。
ISO 27001 頁面傳回 HTTP 403，而 Microsoft
Tech Community 的 API Management 文章連結傳回 HTTP 400；兩者均屬
<strong>未經驗證</strong>, ，並非已確認失效，亦未被悄悄計作通過。
原始 HTML 連結、程式碼區塊內的 URL 及無關錨點
不在本次檢查範圍內。

OAuth 測試使用 loopback issuer 模擬同意流程及重新導向。
它們並非真正的身份提供者/瀏覽器測試。公開 HTTPS CIMD
託管及擷取、真實使用者同意、提供者儀表板設定、
refresh token 政策、雲端部署及正式環境 SSRF/外連
強制執行仍屬 <strong>未經驗證</strong>. 請使用有持續維護的授權提供者
並遵循 [現行授權][auth] 及 [安全指引][security]
才部署。

依賴項審核是套件管理器在某一時間點的結果，並非
安全認證、解決 GitHub 警示，或審核每項
工具行為。原始警示記錄及私人審核資料不包括在
本公開報告內。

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