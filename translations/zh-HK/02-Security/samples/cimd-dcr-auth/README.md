# CIMD 授權範例

本課程以 [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**可選的進階實驗。預計所需時間:** 60–120 分鐘，不包括設定、
下載、提供者設定及雲端佈建。請先完成
[安全性課程](../../README.md), [簡單身份驗證](../../../03-GettingStarted/11-simple-auth/README.md),
及 [OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
本實驗需要相容的外部授權提供者及公開的
HTTPS 端點；本機測試則不需要。
進階 [術語](../../README.md#terms-for-the-advanced-references)
會解釋 JWT、PKCE 及相關授權概念。

此 TypeScript 範例比較 OAuth 用戶端在存取受保護的 MCP 伺服器之前，取得身份
的兩種方式：

- **用戶端 ID 中繼資料文件 (CIMD)** 會使用穩定的 HTTPS URL 作為
  `client_id`。這是用戶端及沒有預先關係的授權
  伺服器所採用的首選機制。
- **動態用戶端註冊 (DCR)** 會要求授權伺服器簽發
  不透明的用戶端 ID。MCP `2026-07-28` 保留 DCR 僅作向後
  相容之用。

本範例使用穩定版 MCP TypeScript SDK v2 及無狀態
MCP `2026-07-28` 請求模型。此範例為外部 OAuth 2.1/OpenID
Connect 授權伺服器而設，例如 Auth0。MCP 伺服器是資源
伺服器：它會驗證存取權杖，但不會驗證使用者身份或簽發
權杖。

**目標:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 伺服器/用戶端/核心 **2.4.0**, Node 配接器 **2.1.2**, 及 Express
配接器 **2.0.2**. 伺服器會拒絕舊版流量；測試用戶端會固定
版本，而不會啟用自動舊版回退。請遵循
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全性最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 學習目標

完成此範例後，你將能夠：

- 解釋為何新 MCP 用戶端應優先使用 CIMD，而非 DCR。
- 為公開原生用戶端發佈有效的 CIMD 文件。
- 設定 MCP 資源伺服器，以支援 OAuth 探索及 JWT 驗證。
- 使用同一個 MCP 伺服器及授權伺服器測試 CIMD 和 DCR。
- 在 MCP 工具中強制執行 OAuth 範圍。
- 識別用戶端、資源伺服器及
  授權伺服器各自負責的工作。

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
MCP 伺服器只會看到最終經驗證的 `client_id` 聲明。帶有路徑的 HTTPS URL
符合 CIMD 識別碼格式；但這不能證明提供者已驗證中繼資料文件。
不透明 ID 本身不足以證明使用了 DCR，因為已預先註冊的用戶端也可以使用不透明 ID；可選的
設定會提供提供者專用的示範提示。
`DCR_CLIENT_ID_PREFIX` 設定會提供提供者專用的示範提示。

## 註冊優先次序

支援所有機制的 MCP 用戶端應依照以下次序使用：

1. 如已備有預先註冊的用戶端資料，請使用該資料。
2. 如授權伺服器公布
   `client_id_metadata_document_supported: true`.
3. ，請使用 CIMD。
   `registration_endpoint`.
4. 只有在伺服器公布
   時，才使用 DCR 作為後備方案。

## 如以上皆不適用，請向使用者索取預先註冊的用戶端資料。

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

## 專案版面配置

- Node.js **26.14.0 LTS** 或更新版本。指令碼使用 `--env-file` 及 `--import`.
- OAuth 2.1/OpenID Connect 授權伺服器，並支援：
  - 採用 S256 PKCE 的授權碼流程。
  - OAuth 受保護資源中繼資料及資源指示器。
  - JWT 存取權杖及 JWKS 端點。
  - CIMD，以及（如要比較舊版後備方案）DCR。
- MCP Inspector **2.18.0** 或其他明確採用現代 MCP 的 `2026-07-28` 用戶端。
- 用於 CIMD 文件的公開 HTTPS URL。開發用通道適合
  本實驗使用；正式環境請使用穩定的網域。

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

測試會使用臨時本機簽署金鑰、迴圈測試簽發者，以及與
相同的 HTTP 應用程式和 JWT 驗證器。它們不需要 `npm start`授權伺服器帳戶。測試成功時，所有測試均會通過並正常結束。
測試涵蓋：
測試涵蓋：

- CIMD 文件格式及 URL 限制。
- 如實判別 URL 和不透明用戶端 ID。
- DCR 請求及回應處理。
- 拒絕不安全的非迴圈 DCR 端點。
- JWT 簽署、簽發者、目標對象、到期時間、用戶端 ID 及範圍驗證。
- 透過實際 HTTP 探索並呼叫兩個工具，不需要交握或工作階段標頭。
- `resultType`、私人快取提示、必要的 HTTP 標頭及 `-32022` 錯誤。
- 主機/Origin 檢查、Bearer 解析、權杖拒絕及 HTTP `403` 範圍升級。
- 採用 S256 的授權碼交換，並使用 RFC 8707 `resource` 及以簽發者為索引的
  憑證，以及官方 SDK 用戶端。測試裝置會模擬使用者同意；這不是互動式瀏覽器或真實提供者登入測試。
  憑證，以及官方 SDK 用戶端。測試裝置會模擬使用者同意；這不是互動式瀏覽器或真實提供者登入測試。
- RFC 9207 檢查會在交換授權碼前執行，包括檢查是否存在 `iss` 未有
  公布，以及在已公布支援時是否缺少 `iss` 。
- 選擇不同的授權伺服器後重新註冊。

測試裝置不會擷取公開的 CIMD URL，也不會實作正式環境用的
授權伺服器。公開 HTTPS 文件代管，以及提供者的同意設定、
CIMD 驗證、重新整理權杖政策及儀表板設定，仍須
手動確認。

### Inspector 整合

將 `INSPECTOR_CLI` 設定為已安裝或從原始碼建置的 Inspector
2.18.0 CLI 進入點的絕對路徑，然後執行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

這會啟動隔離的迴圈服務、執行實際的 Inspector 並使用
`--transport http --protocol-era modern --connect-timeout 15000`，列出
工具，使用經驗證的測試 JWT 呼叫兩個工具，然後關閉所有服務。
它不會使用你已儲存的 OAuth 狀態。

## 設定授權伺服器

各提供者的控制項名稱可能不同。請設定以下功能：

1. 建立 API 或資源伺服器，其識別碼必須與你的 MCP
   URL 完全相同，包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 存取權杖，並加入 `client_id` 或 `azp` 聲明。
3. 加入 `tool:greet` 權限或範圍。
4. 為公開原生用戶端啟用採用 S256 PKCE 的授權碼流程。
5. 啟用用戶端 ID 中繼資料文件。
6. 僅供比較之用，請啟用動態用戶端註冊。
7. 確保授權伺服器中繼資料公布：
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` 啟用 DCR 時
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` 回應包含 RFC 9207
     時 `iss`

### Auth0 範例

對於 Auth0，請啟用用戶端 ID 中繼資料文件註冊、OIDC 動態
應用程式註冊及 Resource Parameter 相容性。建立一個 API，
其識別碼必須是完全相同的 MCP URL，並加入 `tool:greet` 權限。
允許測試使用者及第三方用戶端要求該權限。

提供者儀表板及功能供應情況會隨時間改變。在實驗以外使用這些設定前，請先查閱
提供者文件。

## 設定範例

從範例建立 `.env` ：

```powershell
Copy-Item .env.example .env
```

在相容 bash 的殼層中：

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

- `AUTHORIZATION_SERVER_ISSUER` 必須與 `issuer` 探索到的
  授權伺服器中繼資料完全相同，包括任何結尾斜線。
- `MCP_SERVER_URL` 必須符合存取權杖的目標對象。
- `CLIENT_METADATA_URL` 必須使用 HTTPS、包含非根路徑，並且是
  提供中繼資料路由的公開 URL。查詢字串及片段會被拒絕，確保路由和
  保持一致。 `client_id` 保持一致。
- `OAUTH_REDIRECT_URIS` 是以逗號分隔的允許清單。預設值為 MCP
  Inspector 迴圈回呼。
- `DCR_CLIENT_ID_PREFIX` 為可選設定，且取決於提供者。如果
  你的提供者沒有可靠的 DCR 前綴，請留空。

## 發佈 CIMD 文件

啟動通道，將其公開 HTTPS 來源轉送至 `127.0.0.1:3001`.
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
JSON。檢查用戶端中繼資料內的 `client_id` ，以及受保護資源中繼資料內的資源識別碼
是否與你設定的 URL 相符。

公開 HTTPS 中繼資料 URL 傳回的 `client_id` 必須與該 URL 逐字節完全相同。授權伺服器必須先驗證文件及其
重新導向 URI，才會簽發權杖。
重新導向 URI，才會簽發權杖。

> [!NOTE]
> 本範例將用戶端文件與 MCP 資源伺服器放在同一個程序中，以簡化實驗
> 。在正式環境中，MCP 用戶端會自行擁有並代管其 CIMD
> 文件，與資源伺服器分開。

## 比較 CIMD 和 DCR

啟動 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP，並連線至 `http://127.0.0.1:3001/mcp`.
使用 Inspector 2.18.0 的 <strong>現代</strong> 協定模式；不要選擇自動
舊版回退。如果登錄庫尚未發佈 2.18.0，請使用
[官方發行版本來源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要改用較舊的 Inspector。

### CIMD (首選)

1. 輸入公開的 `CLIENT_METADATA_URL` 作為 OAuth 用戶端 ID。
2. 要求 `tool:greet` 及提供者要求的任何身份範圍。
3. 完成登入及同意程序。
4. 呼叫 `registration-info`。它會回報 `mechanism: "cimd"`.
5. 呼叫 `greet` 並使用 `{"name":"Ada"}`。使用 `tool:greet`時，其文字結果為
   `Hello, Ada.` 。如沒有該範圍，伺服器會改為對請求提出挑戰。

### DCR (相容性後備方案)

1. 清除 Inspector 已儲存的 OAuth 狀態。
2. 將 OAuth 用戶端 ID 留空，讓 Inspector 使用已公布的
   `registration_endpoint`.
3. 完成登入及同意程序。
4. 呼叫 `registration-info`.
5. 如 `DCR_CLIENT_ID_PREFIX` 符合提供者產生的 ID，該工具
   會回報 `mechanism: "dcr"`；否則會正確地回報
   `opaque-client-id`.

你亦可以直接示範註冊請求：

```bash
npm run build
npm run register:dcr
```

此輔助程式會印出傳回的用戶端 ID，但絕不會印出用戶端密碼。
請將任何傳回的密碼視為敏感資料，並存放在適當的密碼儲存區。

## 疑難排解

- **缺少環境變數:** 請檢查 `.env` 是否符合 `.env.example` 及
  ，然後重新啟動伺服器。尋求協助時，請勿分享權杖或密碼。
- **簽發者或目標對象不符:** 請核對已設定的簽發者是否完全相同，
  包括結尾斜線，並與提供者中繼資料一致。權杖的目標對象
  必須符合 `MCP_SERVER_URL`，包括 `/mcp`.
- **範圍不足:** 向提供者要求 `tool:greet` ，並取得
  新權杖後再呼叫 `greet`.
- **未有擷取 CIMD:** 請確認公開 HTTPS 中繼資料 URL 可供
  提供者存取，並與其傳回的 `client_id`.
  完全相符。提供者支援及同意設定各有不同。
- **無法使用 Inspector 套件:** 請使用上文連結的官方原始碼發行版本
  ；本機測試套件不需要 Inspector。

完成後，按 Ctrl+C 停止伺服器，並停止開發用通道。

## 工具

| 工具 | 必要範圍 | 用途 |
| --- | --- | --- |
| `registration-info` | 已驗證的用戶端 | 回報用戶端 ID 類型 |
| `greet` | `tool:greet` | 示範每個工具的授權 |

## 安全性注意事項

- 透過授權伺服器的 JWKS 端點驗證 JWT 簽署。
- 要求簽發者及目標對象完全相符。
- 要求到期時間及用戶端 ID 聲明。
- 絕不接受為其他資源簽發的權杖。
- 絕不將 MCP 權杖轉交給下游 API。
- 將 DCR 憑證綁定至建立該憑證的簽發者。
- 以簽發者為索引管理權杖及註冊資料；更改
  授權伺服器時，請重新註冊。交換授權碼之前，請比對任何已存在的
  `iss` 是否與重新導向前記錄的簽發者完全相同，即使該項目未有
  公布。若中繼資料公布支援，則必須拒絕缺少 `iss` 的情況。
- 以完全相符方式驗證 CIMD 重新導向 URI。
- 授權伺服器擷取 CIMD URL 時，實施 SSRF 控制。
- 為 OAuth/／CIMD 擷取實施解析地址及重新導向政策，並限制
  回應大小/及逾時時間，並限制網絡流量外發。此本機實驗室會檢查
  已設定的端點方案及簽發者身份，而非為任意公開中繼資料制定通用
  SSRF 政策。
- 迴環位址以外的授權及中繼資料端點須使用 HTTPS
  進行開發。
- 除非供應商有說明，否則不要單憑不透明的 client ID 推斷有 DCR，除非存在
  可靠的識別碼慣例。

## 目前的線上協定行為

每個請求都會帶上保留的協定版本、用戶端資訊及功能
於 `_meta`。HTTP 亦要求 `MCP-Protocol-Version`, `Mcp-Method`,
及 `Mcp-Name` 用於 `tools/call`。SDK 會提供並驗證這些欄位。
使用 `server/discover`，而非 `initialize`；GET 和 DELETE 會傳回 `405`.
伺服器會驗證 `Host` 及任何已提供的 `Origin`，驗證每個 JWT，並
在需要時於執行前以 `greet` 提出挑戰 `403 insufficient_scope` 。
`registration-info` 即使沒有經驗證的 token，仍可運作 `tool:greet`.

SDK 會發出 `resultType: "complete"` ，並將可快取的探索結果預設為/清單
。此範例只會宣告工具 `ttlMs: 0`, `cacheScope: "private"`。
不會實作資源、提示、訂閱或 MRTR 互動。
有關 MRTR 的明確狀態控制項、檔案系統隔離及逐請求記錄
指引，請參閱 [模組檢查清單](../../README.md#secure-the-current-request-model).

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
選用的 DCR 輔助工具會比較註冊機制；它不會啟用
舊版 MCP 協定服務。新用戶端宜採用 CIMD 或預先註冊。

## 參考資料

- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授權指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動態用戶端註冊 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 用戶端 ID 中繼資料文件草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 致謝

並列教學方式的靈感來自
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。此
範例是為本課程原創、與供應商無關的實作，並以官方
MCP TypeScript SDK v2 建置。

## 你學到的內容

本機伺服器會在每個請求中驗證 token，並要求 `tool:greet`
用於 `greet`。CIMD 和 DCR 是識別或註冊用戶端的方法；兩者都不能
取代資源伺服器的 token 驗證或授權。

## 繼續你的學習旅程

**上一課:** [安全課程](../../README.md) 及
[OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一課:** [Microsoft Entra 安全性](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->