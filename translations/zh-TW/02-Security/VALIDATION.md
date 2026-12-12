# 模組 02 遷移佐證

觀察日期： **2026 年 12 月 3 日 (UTC)**. 本報告涵蓋英文版
模組 02 課程， `samples/cimd-dcr-auth`不涵蓋整個課程。
此次遷移以另一項獨立的相依性更新為基礎，該更新位於
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
此遷移不會合併、修改或取代該拉取請求。

## 目標與來源

- 通訊協定： [MCP `2026-07-28`][spec]，最新的官方穩定版本
  於驗證日期觀察到。
- 執行環境：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector： **2.17.0**, 根據官方發行版原始碼，在提交版本
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置後的 CLI `--version` 會回傳 `2.17.0`.

範例依循經驗證的 SDK 宣告與以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([現代服務建立工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([原語註冊與範圍挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調流程與簽發者綁定][oauth]).

這些是原始碼參考，不代表課程範例是從上游範例複製而來。
課程測試是原創的整合程式碼。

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
| 乾淨安裝鎖定檔中的套件 | 通過 |
| TypeScript 嚴格模式建置 | 通過 |
| 原生測試 | 21 項通過，包含原有的 12 項測試 |
| 與實際 Inspector CLI 整合 | 1 項通過：列出工具、呼叫兩個工具 |
| 先前的原生 npm audit | 結束碼 0；未回報任何發現 |
| 最終稽核更新 | 未驗證：HTTP 429；直接連線至登錄檔時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 來指定已安裝或
由原始碼建置的 2.17.0 CLI 進入點。它會使用與測試執行器相同的 Node
可執行檔來執行該檔案。它不會全域安裝 Inspector，也不會
使用任何人的已儲存 OAuth 憑證。

Inspector 的 npm 成品未經驗證：稽核準備期間，已設定的登錄檔
未提供 2.17.0 成品。此處成功
執行的證據是官方 **原始碼建置版，**, 而非證明
在所有登錄檔中 `npx` 都能解析到該版本。

對已設定登錄檔進行的最終安全公告更新回傳 HTTP
`429 Too Many Requests`。另一次對 `registry.npmjs.org` 的請求
TLS 握手失敗；未停用 TLS 驗證。先前成功的
稽核未發現任何問題，但這兩次更新失敗都不代表稽核結果乾淨。

## 測試涵蓋內容

資源伺服器在測試與正常啟動時，都使用相同的應用程式工廠和 JWT 驗證器。
正式環境中沒有略過驗證的機制。
隔離的簽發者僅存在於 `test/` ，並會為每個測試樣例產生新的簽署
金鑰。

- 實際 HTTP `server/discover`, `tools/list`操作，以及兩種 `tools/call`
  作業；現代請求中繼資料與鏡像標頭。
- `resultType: "complete"`、私有探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊版初始化，以及 `405` 適用於
  工作階段式 GET/與 DELETE 作業。
- JWT 驗證、缺少及格式錯誤的授權資訊、到期時間、簽發者、
  受眾、用戶端身分、範圍、Host 與 Origin 行為。
- `403 insufficient_scope` 並在執行前提供可探索的範圍挑戰
  `greet` ； `registration-info` 仍可供已驗證的呼叫端使用。
- 使用官方 SDK 進行 S256 授權碼交換，並支援資源指示器。
  測試簽發者會將授權碼綁定至其挑戰值、用戶端、重新導向 URI
  及資源，接著簽發資源伺服器可接受的真實 JWT。
- 交換前執行 RFC 9207 簽發者檢查、精確比較簽發者，並在
  選取其他授權伺服器時，依簽發者註冊。
- DCR 請求/回應相容性、CIMD 識別碼/文件格式，以及
  將服務失敗保留為錯誤，而非當作驗證
  成功或回退為無效使用者權杖。

此範例未宣告任何資源、提示、訂閱、應用程式狀態控制代碼或 MRTR
互動。課程會說明這些項目的安全要求，
但不會聲稱測試涵蓋了尚未實作的內容。

## 文件與涵蓋範圍限制

全部六篇英文安全課程與範例 README 都指出目標
版本與最新的授權/安全性來源。也已修正所提供的參考
連結。翻譯及翻譯後的圖片未變更；
翻譯工作流程必須根據這些英文來源重新產生它們。

翻譯來源，相對於 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

標準範圍內的 Markdown lint 仍然 <strong>未通過</strong> 現有格式檢查：
原有七份文件共發現 659 項問題，未變更的安全性基準則有 666 項。
另行排除行長限制後進行比較，結果為 272 項與 278 項。
此遷移不會宣稱 lint 結果完全乾淨，也不會停用整個儲存庫的 lint
規則。

範圍內的 Markdown 連結稽核已解析全部 37 個本機檔案連結，並檢查
新增的請求模型錨點。在 77 個不同的外部 URL 中，有 75 個回應
成功。ISO 27001 頁面回傳 HTTP 403，而連結中的 Microsoft
Tech Community API Management 文章回傳 HTTP 400；兩者皆為
**未驗證，**, 不能確認為失效連結，也未被悄悄計為通過。
原始 HTML 連結、程式碼區塊內的 URL，以及無關的錨點
均不在此次檢查範圍內。

OAuth 測試使用迴送簽發者模擬同意流程與重新導向。
這些測試並非真實身分提供者的/瀏覽器測試。公開 HTTPS CIMD
託管與擷取、使用者實際同意、提供者控制台設定、
重新整理權杖政策、雲端部署，以及正式環境的 SSRF/輸出流量
控管仍屬於 <strong>未驗證</strong>. 請使用持續維護的授權提供者，
並套用 [最新的授權][auth] 與 [安全性指引][security]
之後再進行部署。

相依性稽核是特定時間點的套件管理器結果，不代表
已通過安全認證、GitHub 警示已解決，或已稽核每項
工具的行為。本公開報告未包含原始警示記錄及私人稽核資料，
亦未包含相關資料。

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