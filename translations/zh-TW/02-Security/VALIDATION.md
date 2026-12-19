# 模組 02 遷移佐證資料

觀察日期為 **2026 年 12 月 3 日 (UTC)**. 本報告涵蓋英文版
模組 02 課程與 `samples/cimd-dcr-auth`，而非整套課程。
遷移以另一項獨立的相依性更新為基礎，該更新位於
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
未合併、修改或取代該提取要求。

## 目標與來源

- 協定： [MCP `2026-07-28`][spec]，最新官方穩定版本
  於驗證日期觀察到。
- 執行環境：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector： **2.17.0**, 由官方發布來源在 commit 上建置，commit 為
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置後 CLI 的 `--version` 會回傳 `2.17.0`.

範例依據已驗證的 SDK 宣告與以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([現代服務工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([基本項目註冊與範圍挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調流程與簽發者綁定][oauth]).

這些是來源參考，並非聲稱課程範例是複製
自上游範例。課程測試是原創的整合程式碼。

## 原生指令結果

從 `02-Security/samples/cimd-dcr-auth` 使用上述執行環境執行：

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
| 較早的原生 npm audit | 結束代碼 0；未回傳任何發現 |
| 最終稽核更新 | 未驗證：HTTP 429；直接連線至 registry 時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 指定已安裝或
從原始碼建置的 2.17.0 CLI 進入點。它會使用與測試執行器相同的 Node
可執行檔來執行該檔案。它不會全域安裝 Inspector，也不會
使用任何人儲存的 OAuth 憑證。

Inspector 的 npm 成品未經驗證：稽核準備期間，設定的 registry
未提供 2.17.0 成品。在此成功
執行是官方 <strong>原始碼建置版本</strong>, 的佐證，
而非證明 `npx` 每個 registry 都能解析出該版本。

針對設定的 registry 執行最終公告更新時，回傳 HTTP
`429 Too Many Requests`。另一次對 `registry.npmjs.org` 的請求
TLS 交握失敗；並未停用 TLS 驗證。較早一次成功的
稽核未發現任何問題，但兩次失敗的更新都不代表稽核結果乾淨。

## 測試涵蓋的內容

資源伺服器在測試與一般啟動時使用相同的應用程式工廠和 JWT 驗證器。
正式環境沒有略過驗證的機制。
隔離的簽發者只存在於 `test/` ，並為每個測試裝置產生新的簽署
金鑰。

- 實際 HTTP `server/discover`, `tools/list`，以及兩種 `tools/call`
  操作；新版請求中繼資料與鏡像標頭。
- `resultType: "complete"`私人探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊版初始化，以及 `405` 對
  工作階段形式的 GET/DELETE 操作。
- JWT 驗證、缺少及格式錯誤的授權資訊、到期、簽發者、
  對象、用戶端身分、範圍、Host 與 Origin 行為。
- `403 insufficient_scope` 在執行前提供可探索的範圍挑戰
  `greet` 執行； `registration-info` 仍可供已驗證的呼叫者使用。
- 使用官方 SDK，搭配資源指示器進行 S256 授權碼交換。
  測試簽發者會將授權碼綁定至其挑戰、用戶端、重新導向 URI，
  以及資源，接著簽發資源伺服器可接受的真實 JWT。
- 交換前執行 RFC 9207 簽發者檢查、精確比對簽發者，以及
  選取其他授權伺服器時，使用以簽發者為鍵的註冊資料。
- DCR 請求/回應相容性、CIMD 識別碼/文件結構，以及
  將服務失敗保留為錯誤，而非視為驗證
  成功或回退為無效使用者權杖。

此範例未宣告任何資源、提示、訂閱、應用程式狀態控制代碼或 MRTR
互動。課程會說明這些功能的安全要求，但不會將其描述為已實作的測試涵蓋範圍。
。

## 文件與涵蓋範圍限制

六篇英文安全課程與範例 README 均標示目標
版本與目前的授權/安全來源。提供的參考
連結修正已納入。翻譯內容與翻譯後的圖片維持不變；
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

範圍內的標準 Markdown lint 仍然 <strong>未通過</strong> 既有格式問題：
原有七份文件中有 659 項發現，未變更的安全基準則有 666 項，
另行排除行長度後比較，
發現 272 項，相較於 278 項。遷移並未宣稱 lint 結果
乾淨，也未抑制整個儲存庫範圍的 lint 規則。

範圍內的 Markdown 連結稽核解析了全部 37 個本機檔案連結，並檢查了
新增的請求模型錨點。在 77 個不重複的外部 URL 中，有 75 個成功回應。
ISO 27001 頁面回傳 HTTP 403，而連結的 Microsoft
Tech Community API Management 文章回傳 HTTP 400；兩者皆
**未驗證，**, 並未確認失效，也未在未說明的情況下算作通過。
原始 HTML 連結、程式碼區塊中的 URL，以及無關的錨點
不在此次檢查範圍內。

OAuth 測試使用迴路介面簽發者模擬同意與重新導向。
這些並非真實身分提供者的/瀏覽器測試。公開 HTTPS CIMD
託管與擷取、真實使用者同意、提供者儀表板設定、
重新整理權杖政策、雲端部署，以及正式環境 SSRF/外連
強制執行仍屬 <strong>未驗證</strong>. 請使用受維護的授權提供者，
並遵循 [目前的授權][auth] 與 [安全指引][security]
再進行部署。

相依性稽核是套件管理器在特定時間點的結果，並非
安全認證、GitHub 警示的解決方案，也不是對每項
工具行為的稽核。原始警示記錄與私人稽核資料未包含在
這份公開報告中。

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->