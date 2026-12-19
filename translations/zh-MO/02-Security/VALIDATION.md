# 模組 02 遷移證據

觀察日期為 **2026年12月3日 (UTC)**. 本報告涵蓋英文版
模組 02 課程及 `samples/cimd-dcr-auth`，而非整個課程大綱。
此次遷移建基於另一項獨立的依賴項更新，位於
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
本次遷移不會合併、修改或取代該拉取請求。

## 目標與來源

- 協定： [MCP `2026-07-28`][spec]，即最新官方穩定版本
  （於驗證日期觀察所得）。
- 執行階段：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：伺服器/用戶端/核心 **2.4.0**, Node 配接器
  **2.1.2**, Express 配接器 **2.0.2**.
- Inspector： **2.17.0**, 由官方發布來源於提交版本
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置後 CLI 的 `--version` 會回傳 `2.17.0`.

範例遵循已核實的 SDK 宣告及以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([現代服務工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([原語註冊及範圍挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調及發行者綁定][oauth]).

這些是來源參考，並非聲稱課程範例是從上游範例複製
而來。課程測試是原創整合程式碼。

## 原生指令結果

從 `02-Security/samples/cimd-dcr-auth` 使用上述執行階段執行：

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
| TypeScript strict 建置 | 通過 |
| 原生測試 | 21 項通過，包括原有的 12 項測試 |
| 真實 Inspector CLI 整合 | 1 項通過：列出工具、呼叫兩項工具 |
| 較早的原生 npm audit | 退出碼 0；沒有回傳任何發現 |
| 最後一次 audit 更新 | 未經核實：HTTP 429；直接連線至 registry 時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 以指定已安裝或
從來源建置的 2.17.0 CLI 入口點。它使用與測試執行程式相同的 Node
可執行檔執行該檔案。它不會全域安裝 Inspector，也不會
使用任何人已儲存的 OAuth 憑證。

Inspector 的 npm 套件未經驗證：在準備 audit 期間，已設定的 registry
未有提供 2.17.0 套件。在此成功
執行是官方 <strong>來源建置</strong>, 的證據，但並不能證明
此處的 `npx` 能在所有 registry 中解析該版本。

最後一次向已設定的 registry 更新安全公告時，回傳 HTTP
`429 Too Many Requests`。另一次向 `registry.npmjs.org` 的請求失敗，
TLS 握手；並未停用 TLS 驗證。較早一次成功的
audit 回傳零項發現，但兩次更新失敗都不代表 audit 結果乾淨。

## 測試涵蓋範圍

資源伺服器在
測試和正常啟動時使用相同的應用程式工廠及 JWT 驗證器。不存在正式環境的
隔離發行者僅存在於 `test/` 中，並會為
每個測試樣本產生新的簽署金鑰。

- 實際 HTTP `server/discover`, `tools/list`請求，以及兩項 `tools/call`
  操作；現代請求中繼資料及鏡像標頭。
- `resultType: "complete"`私有探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊版初始化，以及 `405` 用於
  類工作階段的 GET/DELETE 操作。
- JWT 驗證、缺失及格式錯誤的授權資料、到期、發行者、
  受眾、用戶端身分、範圍、Host 及 Origin 行為。
- `403 insufficient_scope` 執行前提供可探索的範圍挑戰
  `greet` 會執行； `registration-info` 對已驗證的呼叫者仍可用。
- 使用官方 SDK 進行 S256 授權碼交換及資源指標。
  測試發行者會將授權碼綁定至其挑戰、用戶端、重新導向 URI
  及資源，然後簽發資源伺服器接受的真實 JWT。
- 交換前執行 RFC 9207 發行者檢查、精確發行者比較，以及
  選擇另一個授權伺服器時採用以發行者為鍵的註冊。
- DCR 請求/回應相容性、CIMD 識別碼/文件形狀，以及
  將服務故障保留為錯誤，而非認證
  成功或無效使用者權杖的後備處理。

此範例不會宣告任何資源、提示、訂閱、應用程式狀態控制代碼或 MRTR
互動。課程會說明其安全要求，
而不會將其描述為已實作的測試涵蓋範圍。

## 文件與涵蓋範圍限制

全部六篇英文安全課程及範例 README 均指出目標
版本及現行授權/安全資料來源。提供的參考
連結修正已包含在內。翻譯及已翻譯圖片維持不變；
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

標準的指定範圍 Markdown lint 仍然 <strong>未能通過</strong> 因現有格式問題：
在原有七份文件中，發現 659 個問題，較未變更的安全基線的 666 個為少；
另行排除行長後比較，
發現數為 272 對 278。此次遷移並未聲稱 lint 結果乾淨，
亦未停用儲存庫範圍的 lint 規則。

指定範圍的 Markdown 連結審核已解析全部 37 個本機檔案連結，並檢查
新增的請求模型錨點。在 77 個不同的外部 URL 中，有 75 個成功回應。
ISO 27001 頁面回傳 HTTP 403，而所連結的 Microsoft
Tech Community API Management 文章回傳 HTTP 400；兩者均屬
**未經核實，**, 不能確認為失效，也未有被默默計作成功。
原始 HTML 連結、程式碼區塊內的 URL 及無關錨點均
不在此次檢查範圍內。

OAuth 測試使用迴圈位址發行者模擬同意流程及重新導向。
這並非真實身份提供者的/瀏覽器測試。公開 HTTPS CIMD
託管及擷取、真實使用者同意、提供者儀表板設定、
更新權杖政策、雲端部署及正式環境 SSRF/輸出流量
強制執行仍屬 **未經核實。**. 請使用受維護的授權提供者，
並遵循 [現行授權][auth] 及 [安全指引][security]
再行部署。

依賴項 audit 是特定時間點的套件管理器結果，並非
安全認可、GitHub 警示的解決方案，亦非對每項
工具行為的審核。原始警示記錄及私人 audit 資料並未納入
本公開報告。

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->