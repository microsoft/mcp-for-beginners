# 模組 02 遷移證據

觀察日期 **2026年12月3日 (UTC)**. 本報告涵蓋英文版
模組 02 課程及 `samples/cimd-dcr-auth`，並非整個課程。
此次遷移以另一項獨立的相依項更新為基礎，該更新載於
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
本次遷移不會合併、修改或取代該拉取請求。

## 目標及來源

- 協定： [MCP `2026-07-28`][spec]，即最新官方穩定版本
  （於驗證日期觀察所得）。
- 執行環境：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：伺服器/用戶端/核心 **2.4.0**, Node 配接器
  **2.1.2**, Express 配接器 **2.0.2**.
- Inspector： **2.17.0**, 由官方發佈版本的原始碼在提交版本
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  建置版 CLI 的 `--version` 會傳回 `2.17.0`.

範例遵循已核實的 SDK 宣告及以下上游來源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([現代服務工廠][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([基本元件註冊及範圍挑戰][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 協調及發行者綁定][oauth]).

這些是來源參考，並非聲稱課程範例是複製自
上游範例。課程測試是原創的整合程式碼。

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
| 乾淨鎖定檔安裝 | 通過 |
| TypeScript 嚴格模式建置 | 通過 |
| 原生測試 | 21 項通過，包括原創的 12 項測試 |
| 真實 Inspector CLI 整合測試 | 1 項通過：列出工具、呼叫兩項工具 |
| 較早進行的原生 npm audit | 退出碼 0；未回報任何問題 |
| 最後一次稽核更新 | 未經核實：HTTP 429；直接連線至登錄檔時 TLS 失敗 |

`test:inspector` 需要 `INSPECTOR_CLI` 以指定已安裝或
由原始碼建置的 2.17.0 CLI 進入點。它會使用與測試執行器相同的 Node
執行檔執行該檔案。它不會全域安裝 Inspector，也不會
使用任何人儲存的 OAuth 憑證。

在準備稽核期間，已設定的登錄檔
未能提供 2.17.0 套件。因此，這裡成功執行的結果可作為官方
原始碼建置版本的 **證據，**, 但不能證明
在每個登錄檔中 `npx` 都能解析該版本。

對已設定的登錄檔進行最後一次安全公告更新時，回傳 HTTP
`429 Too Many Requests`。另一次對 `registry.npmjs.org` 的請求
TLS 交握失敗；並未停用 TLS 驗證。較早一次成功的
稽核沒有發現任何問題，但兩次失敗的更新都不代表稽核結果正常。

## 測試涵蓋範圍

資源伺服器在測試及正常啟動時，使用相同的應用程式工廠和 JWT 驗證器。
正式環境中沒有繞過驗證的機制。
隔離的發行者只存在於 `test/` 之下，並會為每個測試固定項目產生新的簽署
金鑰。

- 實際 HTTP `server/discover`, `tools/list`操作，以及兩項 `tools/call`
  操作；現代請求中繼資料及鏡像標頭。
- `resultType: "complete"`、私人探索/清單快取提示、不支援的
  版本 `-32022`、拒絕舊版初始化，以及 `405` 適用於
  工作階段式 GET/DELETE 操作。
- JWT 驗證、缺少及格式錯誤的授權資料、到期、發行者、
  對象、用戶端身分、範圍、Host 及 Origin 行為。
- `403 insufficient_scope` 在執行前提供可探索的範圍挑戰
  `greet` 會執行； `registration-info` 已驗證的呼叫者仍可使用。
- 使用官方 SDK 進行 S256 授權碼交換，並附帶資源指示。
  測試發行者會將授權碼與其挑戰、用戶端、重新導向 URI
  及資源綁定，然後簽發資源伺服器接受的真實 JWT。
- 交換前進行 RFC 9207 發行者檢查、精確比對發行者，以及
  選取其他授權伺服器時按發行者鍵值註冊。
- DCR 請求/回應相容性、CIMD 識別碼/文件格式，以及
  將服務失敗保留為錯誤，而非視為驗證
  成功或回退為無效使用者權杖。

此範例不會宣告任何資源、提示、訂閱、應用程式狀態控制代碼或 MRTR
互動。課程會說明這些項目的安全要求，但不會聲稱已將其納入測試覆蓋範圍。
會在課程中說明，而非呈現為已實作的測試覆蓋範圍。

## 文件及覆蓋範圍限制

所有六篇英文安全課程及範例 README 均指出目標
版本及現行授權/安全來源。亦已修復所提供的參考
連結。翻譯及已翻譯的圖片均未變更；
翻譯工作流程必須使用這些英文來源重新產生。

翻譯來源，相對於 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

一般範圍的 Markdown lint 仍然 <strong>未能通過</strong> 現有格式檢查：
在原有七份文件中，共有 659 項問題；未變更的安全基準則有 666 項。
另一次排除行長度的比較顯示，問題數為 272 項，相比之下基準為 278 項。
此次遷移不會聲稱 lint 結果完全通過，
亦不會停用整個儲存庫的 lint 規則。

範圍內的 Markdown 連結稽核已解析全部 37 個本機檔案連結，並檢查了
新增的請求模型錨點。在 77 個不同的外部 URL 中，75 個成功回應。
ISO 27001 頁面回傳 HTTP 403，而所連結的 Microsoft
Tech Community API Management 文章回傳 HTTP 400；兩者均屬
**未經核實，**, 並未確認為失效，也沒有在未說明的情況下計作通過。
原始 HTML 連結、程式碼區塊內的 URL 及無關錨點
不在這次檢查範圍內。

OAuth 測試使用迴圈位址發行者模擬同意流程及重新導向。
它們並非真實身分提供者的/瀏覽器測試。公開 HTTPS CIMD
託管及擷取、真實使用者同意、提供者控制面板設定、
更新權杖政策、雲端部署及正式環境 SSRF/輸出
執行限制仍屬 <strong>未經核實</strong>. 請使用持續維護的授權提供者，
並遵循 [現行授權][auth] 及 [安全指引][security]
再進行部署。

相依項稽核是特定時間點的套件管理器結果，並非
安全認證、GitHub 警示的解決方案，亦非對所有
工具行為的稽核。本公開報告不包含原始警示紀錄及私人稽核資料，
以保護其私隱。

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