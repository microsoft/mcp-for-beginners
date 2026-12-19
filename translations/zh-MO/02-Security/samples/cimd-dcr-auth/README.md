# CIMD 授權範例

本課程以 [MCP 規範 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**可選的進階實驗。預計時間:** 60–120 分鐘，不包括設定、
下載、供應商設定及雲端佈建。請先完成
[安全性課程](../../README.md), [簡單身份驗證](../../../03-GettingStarted/11-simple-auth/README.md),
及 [OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
此實驗需要相容的外部授權供應商及公開
HTTPS 端點；本機測試則不需要。
「 [進階術語](../../README.md#terms-for-the-advanced-references)
」會定義 JWT、PKCE 及相關授權概念。

此 TypeScript 範例比較 OAuth 用戶端在存取受保護的 MCP 伺服器前，取得身份的兩種方式：
：

- **用戶端 ID 中繼資料文件 (CIMD)** 使用穩定的 HTTPS URL 作為
  `client_id`。這是用戶端與授權
  伺服器之間沒有既存關係時的首選機制。
- **動態用戶端註冊 (DCR)** 會要求授權伺服器動態建立
  不透明的用戶端 ID。MCP `2026-07-28` 保留 DCR 僅作向後
  相容之用。

此範例使用穩定版 MCP TypeScript SDK v2 及無狀態
MCP `2026-07-28` 請求模型。此範例是為外部 OAuth 2.1/OpenID
Connect 授權伺服器（例如 Auth0）而設計。MCP 伺服器是資源
伺服器：它會驗證存取權杖，但不會驗證使用者身份或簽發
權杖。

**目標版本:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 伺服器/用戶端/核心 **2.4.0**, Node 配接器 **2.1.2**, 及 Express
配接器 **2.0.2**. 伺服器會拒絕舊版流量；測試用戶端會固定使用
版本，而不啟用自動舊版回退。請遵循
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 學習目標

完成此範例後，你將能夠：

- 說明為何新 MCP 用戶端優先使用 CIMD，而非 DCR。
- 為公開原生用戶端發布有效的 CIMD 文件。
- 設定 MCP 資源伺服器以進行 OAuth 探索及 JWT 驗證。
- 使用相同的 MCP 伺服器及授權伺服器測試 CIMD 和 DCR。
- 在 MCP 工具中強制執行 OAuth 範圍。
- 識別用戶端、資源伺服器及
  授權伺服器各自負責的事項。

## 架構

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

授權伺服器會選擇並驗證註冊機制。
MCP 伺服器只會看到已驗證的 `client_id` 聲明。帶有路徑的 HTTPS URL
具有 CIMD 識別碼的格式；但這並不能證明供應商
已驗證中繼資料文件。不透明 ID 並不足以證明使用了 DCR，因為預先
註冊的用戶端也可以使用不透明 ID；可選的
`DCR_CLIENT_ID_PREFIX` 設定會提供供應商專用的示範提示。

## 註冊優先次序

支援所有機制的 MCP 用戶端應按以下次序使用：

1. 如已有預先註冊的用戶端資訊，便使用該資訊。
2. 如授權伺服器公布
   `client_id_metadata_document_supported: true`.
3. ，便使用 CIMD。
   `registration_endpoint`.
4. 只有在伺服器公布
   時，才使用 DCR 作為後備方案。

## 若以上資訊均不可用，請向使用者索取預先註冊的用戶端資訊。

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## 專案結構

- 先決條件 **Node.js** 26.14.0 LTS `--env-file` 或更新版本。指令碼會使用 `--import`.
- 及/支援以下功能的 OAuth 2.1 OpenID Connect 授權伺服器：
  - 使用 S256 PKCE 的授權碼流程。
  - OAuth 受保護資源中繼資料及資源指示器。
  - JWT 存取權杖及 JWKS 端點。
  - CIMD，以及可選的 DCR，以便比較舊版後備方案。
- MCP Inspector **2.18.0** 或其他明確支援現代版 MCP 的 `2026-07-28` 用戶端。
- 用於 CIMD 文件的公開 HTTPS URL。開發隧道適用於
  本實驗；正式環境請使用穩定網域。

## 安裝及測試

在儲存庫根目錄中，進入範例目錄：

```bash
cd 02-Security/samples/cimd-dcr-auth
```

在 PowerShell 中，請改用 `cd 02-Security\samples\cimd-dcr-auth` 。然後執行：

```bash
npm ci
npm run build
npm test
```

測試會使用臨時本機簽署金鑰、迴送測試發行者，以及
與 `npm start`相同的 HTTP 應用程式和 JWT 驗證器。測試不需要
授權伺服器帳戶。測試成功時，執行結束而不會有失敗的測試。
測試涵蓋：

- CIMD 文件格式及 URL 限制。
- 對 URL 和不透明用戶端 ID 作出準確分類。
- DCR 請求及回應處理。
- 拒絕不安全的非迴送 DCR 端點。
- JWT 簽章、發行者、目標對象、到期時間、用戶端 ID 及範圍驗證。
- 透過實際 HTTP 進行探索及呼叫兩個工具，不使用握手或工作階段標頭。
- `resultType`、私人快取提示、必要 HTTP 標頭及 `-32022` 錯誤。
- 主機/來源檢查、Bearer 解析、權杖拒絕及 HTTP `403` 範圍升級。
- 符合 S256 的授權碼交換，使用 RFC 8707 `resource` 及以發行者為鍵的
  憑證，並使用官方 SDK 用戶端。測試夾具會模擬使用者同意；
  這並非互動式瀏覽器或真實供應商登入測試。
- RFC 9207 檢查會在交換授權碼前進行，包括檢查是否存在 `iss` 但沒有
  公告，以及在支援功能有公告時是否缺少 `iss` 。
- 選擇不同的授權伺服器後重新註冊。

測試夾具不會擷取公開 CIMD URL，也不會實作正式環境的
授權伺服器。公開 HTTPS 文件託管，以及供應商的使用者同意、
CIMD 驗證、重新整理權杖政策及控制面板設定，仍需
手動核實。

### Inspector 整合

將 `INSPECTOR_CLI` 設為已安裝或從原始碼建置的 Inspector
2.18.0 CLI 進入點的絕對路徑，然後執行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

這會啟動隔離的迴送服務、執行實際的 Inspector 並使用
`--transport http --protocol-era modern --connect-timeout 15000`，列出
工具、使用已驗證的測試 JWT 呼叫兩個工具，然後關閉所有服務。
此操作不會使用你已儲存的 OAuth 狀態。

## 設定授權伺服器

不同供應商的控制項名稱可能不同。請設定以下功能：

1. 建立 API 或資源伺服器，其識別碼必須與 MCP
   URL 完全相同，包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 存取權杖，並包含 `client_id` 或 `azp` 聲明。
3. 新增 `tool:greet` 權限或範圍。
4. 為公開原生用戶端啟用使用 S256 PKCE 的授權碼流程。
5. 啟用用戶端 ID 中繼資料文件。
6. 僅供比較之用，啟用動態用戶端註冊。
7. 確保授權伺服器中繼資料公布：
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` （啟用 DCR 時）
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` （回應
     包含 RFC 9207 時） `iss`

### Auth0 範例

如使用 Auth0，請啟用用戶端 ID 中繼資料文件註冊、OIDC 動態
應用程式註冊及 Resource Parameter 相容性。建立一個 API，
其識別碼須為完全相同的 MCP URL，並新增 `tool:greet` 權限。
允許測試使用者及第三方用戶端請求該權限。

供應商控制面板及功能可用性會隨時間改變。在實驗以外使用這些
設定前，請先查閱供應商文件。

## 設定範例

建立 `.env` （可參照範例）：

```powershell
Copy-Item .env.example .env
```

在相容 bash 的 Shell 中：

```bash
cp .env.example .env
```

設定以下值：

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

重要事項：

- `AUTHORIZATION_SERVER_ISSUER` 必須與 `issuer` 探索到的授權伺服器中繼資料中的
  完全相同，包括任何結尾斜線。
- `MCP_SERVER_URL` 必須與存取權杖的目標對象相符。
- `CLIENT_METADATA_URL` 必須使用 HTTPS、包含非根路徑，並且是
  提供中繼資料路由的公開 URL。不接受查詢字串及片段，
  以確保路由與 `client_id` 保持一致。
- `OAUTH_REDIRECT_URIS` 是以逗號分隔的允許清單。預設值為 MCP
  Inspector 迴送回呼。
- `DCR_CLIENT_ID_PREFIX` 是可選項目，且因供應商而異。若
  你的供應商沒有可靠的 DCR 前綴，請留空。

## 發布 CIMD 文件

啟動隧道，將其公開 HTTPS 來源轉送至 `127.0.0.1:3001`.
將 `CLIENT_METADATA_URL` 設為該來源加上 `/client-metadata.json`，然後執行：

```bash
npm run build
npm start
```

驗證兩份探索文件：

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

健康狀態端點會傳回 `{"status":"ok"}`；中繼資料端點會傳回
JSON。核對用戶端中繼資料內的 `client_id` ，以及受保護資源中繼資料中的資源識別碼
是否與你設定的 URL 相符。

公開 HTTPS 中繼資料 URL 傳回的 `client_id` 必須與該 URL 逐位元組
完全相同。授權伺服器必須先驗證文件及其重新導向 URI，
才會簽發權杖。

> [!NOTE]
> 此範例在同一個程序中託管用戶端文件及 MCP 資源伺服器，
> 以簡化實驗。正式環境中，MCP 用戶端會獨立於資源伺服器，
> 自行管理及託管其 CIMD 文件。

## 比較 CIMD 和 DCR

啟動 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP 並連線至 `http://127.0.0.1:3001/mcp`.
使用 Inspector 2.18.0，並選擇 <strong>現代</strong> 協定模式；不要選擇自動
舊版回退。如果登錄檔尚未發布 2.18.0，請使用
[官方發行版本來源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要改用較舊的 Inspector。

### CIMD (（首選）)

1. 輸入公開的 `CLIENT_METADATA_URL` 作為 OAuth 用戶端 ID。
2. 請求 `tool:greet` 及供應商要求的任何身份範圍。
3. 完成登入及同意程序。
4. 呼叫 `registration-info`。它會回報 `mechanism: "cimd"`.
5. 。呼叫 `greet` 並使用 `{"name":"Ada"}`。使用 `tool:greet`時，其文字結果為
   `Hello, Ada.` 若沒有該範圍，伺服器便會對該請求提出挑戰。

### DCR (相容性後備方案)

1. 清除 Inspector 已儲存的 OAuth 狀態。
2. 將 OAuth 用戶端 ID 留空，讓 Inspector 可使用已公布的
   `registration_endpoint`.
3. 完成登入及同意程序。
4. 呼叫 `registration-info`.
5. 。如果 `DCR_CLIENT_ID_PREFIX` 與供應商產生的 ID 相符，工具
   會回報 `mechanism: "dcr"`；否則會正確地回報
   `opaque-client-id`.

你亦可以直接示範註冊請求：

```bash
npm run build
npm run register:dcr
```

輔助程式會列印傳回的用戶端 ID，但絕不會列印用戶端密碼。
請將任何傳回的密碼視為敏感資料，並存放在適當的密碼儲存庫中。

## 疑難排解

- **缺少環境變數:** 檢查 `.env` 是否與 `.env.example` 相符，然後重新啟動伺服器。尋求協助時，請勿分享權杖或密碼。
  。
- **發行者或目標對象不符:** 核對所設定的發行者是否完全相同，
  包括結尾斜線，並與供應商中繼資料一致。權杖的目標對象
  必須與 `MCP_SERVER_URL`相符，包括 `/mcp`.
- **範圍不足:** 向供應商請求 `tool:greet` ，並取得
  新權杖，然後再呼叫 `greet`.
- **未能擷取 CIMD:** 確認供應商可存取該公開 HTTPS 中繼資料 URL，且該 URL
  與其傳回的 `client_id`.
  完全相同。供應商支援及同意設定各有不同。
- **無法使用 Inspector 套件:** 請使用上方連結的官方原始碼發行版本；
  本機測試套件不需要 Inspector。

完成後，按 Ctrl+C 停止伺服器，並停止開發隧道。

## 工具

| 工具 | 所需範圍 | 用途 |
| --- | --- | --- |
| `registration-info` | 已驗證的用戶端 | 回報用戶端 ID 類型 |
| `greet` | `tool:greet` | 示範每個工具的授權 |

## 安全性注意事項

- 透過授權伺服器的 JWKS 端點驗證 JWT 簽章。
- 要求發行者及目標對象完全相符。
- 要求包含到期時間及用戶端 ID 聲明。
- 絕不接受為其他資源簽發的權杖。
- 絕不將 MCP 權杖傳遞至下游 API。
- 將 DCR 憑證綁定至建立它們的發行者。
- 以發行者作為權杖及註冊資料的索引鍵；更改
  授權伺服器時，請重新註冊。交換授權碼前，請比對任何已存在的
  `iss` 是否與重新導向前記錄的發行者完全相同，即使未有
  公布亦然。如中繼資料公布支援此功能，若缺少 `iss` ，便應拒絕。
- 以完全相符的方式驗證 CIMD 重新導向 URI。
- 授權伺服器擷取 CIMD URL 時，應套用 SSRF 控制。
- 對 OAuth 強制執行解析後地址及重新導向政策/，並限制 CIMD 擷取
  回應大小/、逾時時間及網絡輸出。這個本機實驗室會檢查
  已設定的端點結構及發行者身份，而非適用於任意公開中繼資料的一般
  SSRF 政策。
- 除迴環開發環境外，授權及中繼資料端點均應使用 HTTPS
  。
- 除非供應商有文件說明可靠的識別碼慣例，否則不要根據不透明的 client ID 推斷 DCR。
  。

## 目前的線上傳輸行為

每個請求均會攜帶保留的協定版本、用戶端資訊及功能
於 `_meta`。HTTP 另外亦要求 `MCP-Protocol-Version`, `Mcp-Method`,
及 `Mcp-Name` 用於 `tools/call`。SDK 會提供並驗證這些欄位。
使用 `server/discover`，而非 `initialize`；GET 和 DELETE 會傳回 `405`.
伺服器會驗證 `Host` 及任何已提供的 `Origin`，驗證每個 JWT，並在需要時於呼叫前
以 `greet` 發出質詢 `403 insufficient_scope` 。
`registration-info` 仍可與已驗證但缺少 `tool:greet`.

SDK 會輸出 `resultType: "complete"` ，並預設將可快取的探索/清單
結果設為 `ttlMs: 0`, `cacheScope: "private"`。此範例只會公布工具
：不會實作資源、提示、訂閱或 MRTR 互動。
有關 MRTR 的明確狀態控制代碼、檔案系統隔離及逐請求記錄
指引，請參閱 [模組檢查清單](../../README.md#secure-the-current-request-model).

### 舊版備註

[Roots、Sampling、Logging 及 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
可選用的 DCR 輔助工具會比較註冊機制；它不會啟用
舊版 MCP 協定服務。新用戶端宜採用 CIMD 或預先註冊。

## 參考資料

- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授權指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動態用戶端註冊 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 用戶端 ID 中繼資料文件草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 鳴謝

這種並排教學方式的靈感來自
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。此
範例是為本課程而編寫的原創、中立供應商實作，採用官方
MCP TypeScript SDK v2 建置。

## 你學到的內容

本機伺服器會在每個請求中驗證權杖，並要求 `tool:greet`
用於 `greet`。CIMD 和 DCR 是識別或註冊用戶端的方式；兩者均不能
取代資源伺服器的權杖驗證或授權。

## 繼續你的學習旅程

**上一頁:** [安全課程](../../README.md) 及
[OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一頁:** [Microsoft Entra 安全性](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->