# CIMD 授權範例

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**選修進階實驗。預估時間:** 60–120 分鐘，不含設定、
下載、提供者設定及雲端佈建。請先完成
[安全性課程](../../README.md), [簡易驗證課程](../../../03-GettingStarted/11-simple-auth/README.md),
和 [OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
此實驗需要相容的外部授權提供者，以及公開的
HTTPS 端點；本機測試則不需要。
「 [進階術語](../../README.md#terms-for-the-advanced-references)
」定義 JWT、PKCE 及相關授權概念。

此 TypeScript 範例比較 OAuth 用戶端在存取受保護的 MCP 伺服器之前，取得身分
的兩種方式：

- **用戶端 ID 中繼資料文件 (CIMD)** 使用穩定的 HTTPS URL 作為
  `client_id`。這是用戶端和授權
  伺服器之間沒有既有關係時的優先機制。
- **動態用戶端註冊 (DCR)** 會要求授權伺服器在執行階段產生
  不透明的用戶端 ID。MCP `2026-07-28` 僅為了向下
  相容性而保留 DCR。

此範例使用穩定版 MCP TypeScript SDK v2 和無狀態的
MCP `2026-07-28` 請求模型。此範例是為外部 OAuth 2.1/OpenID
Connect 授權伺服器（例如 Auth0）設計。MCP 伺服器是資源
伺服器：它會驗證存取權杖，但不會驗證使用者身分或簽發
權杖。

**目標:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 伺服器/用戶端/核心 **2.4.0**, Node 配接器 **2.1.2**, 和 Express
配接器 **2.0.2**. 伺服器會拒絕舊版流量；測試用戶端會固定使用
修訂版本，而非啟用自動舊版回退。請遵循
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 學習目標

完成此範例後，您將能夠：

- 說明為何新 MCP 用戶端應優先採用 CIMD，而非 DCR。
- 為公開的原生用戶端發布有效的 CIMD 文件。
- 設定 MCP 資源伺服器以進行 OAuth 探索和 JWT 驗證。
- 使用相同的 MCP 伺服器和授權伺服器測試 CIMD 與 DCR。
- 在 MCP 工具中強制執行 OAuth 範圍。
- 辨識用戶端、資源伺服器和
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
MCP 伺服器只會看到已驗證的 `client_id` 宣告。含有路徑的 HTTPS URL
具有 CIMD 識別碼的形式；但這不代表提供者已
驗證中繼資料文件。不透明 ID 不足以證明使用 DCR，因為預先
註冊的用戶端也可以使用不透明 ID；選用的
`DCR_CLIENT_ID_PREFIX` 設定會提供提供者專屬的示範提示。

## 註冊優先順序

支援所有機制的 MCP 用戶端應依照以下順序使用：

1. 若已有預先註冊的用戶端資訊，請使用該資訊。
2. 若授權伺服器宣告支援 CIMD，請使用 CIMD。
   `client_id_metadata_document_supported: true`.
3. 只有在伺服器宣告支援
   `registration_endpoint`.
4. 時，才將 DCR 作為回退方式。若以上方式皆
   無法使用，請向使用者索取預先註冊的用戶端資訊。

## 專案目錄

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

## 先決條件

- Node.js **26.14.0 LTS** 或更新版本。指令碼使用 `--env-file` 和 `--import`.
- OAuth 2.1/OpenID Connect 授權伺服器，且須支援：
  - 使用 S256 PKCE 的授權碼流程。
  - OAuth 受保護資源中繼資料和資源指示器。
  - JWT 存取權杖和 JWKS 端點。
  - CIMD；若要比較舊版回退機制，則還需支援 DCR。
- MCP Inspector **2.18.0** 或其他明確支援新版 MCP 的 `2026-07-28` 用戶端。
- CIMD 文件的公開 HTTPS URL。開發用通道可用於
  實驗；正式環境請使用穩定的網域。

## 安裝與測試

在儲存庫根目錄中，進入範例目錄：

```bash
cd 02-Security/samples/cimd-dcr-auth
```

在 PowerShell 中，請改用 `cd 02-Security\samples\cimd-dcr-auth` 。接著執行：

```bash
npm ci
npm run build
npm test
```

測試使用臨時本機簽署金鑰、迴圈本機測試簽發者，以及
與 `npm start`相同的 HTTP 應用程式和 JWT 驗證器。不需要
授權伺服器帳戶。成功執行時不會有任何測試失敗。
測試涵蓋以下項目：

- CIMD 文件格式和 URL 限制。
- 正確判定 URL 和不透明用戶端 ID 的類型。
- DCR 請求和回應處理。
- 拒絕不安全的非迴圈本機 DCR 端點。
- JWT 簽章、簽發者、對象、有效期限、用戶端 ID 和範圍驗證。
- 透過實際 HTTP 探索並呼叫兩種工具，不使用交握或工作階段標頭。
- `resultType`、私人快取提示、必要的 HTTP 標頭，以及 `-32022` 錯誤。
- 主機/Origin 檢查、Bearer 解析、權杖拒絕，以及 HTTP `403` 範圍升級。
- 使用官方 SDK 用戶端進行 S256 授權碼交換，並支援 RFC 8707 `resource` 和以簽發者為鍵的
  憑證。測試裝置會模擬使用者同意；這不是互動式瀏覽器或真實提供者的登入測試。
  。
- RFC 9207 檢查會在兌換授權碼前進行，包括檢查是否有 `iss` 但未
  宣告支援，以及在宣告支援時是否缺少 `iss` 。
- 選取不同的授權伺服器後重新註冊。

測試裝置不會擷取公開的 CIMD URL，也不會實作正式環境的
授權伺服器。公開 HTTPS 文件代管，以及提供者的同意設定、
CIMD 驗證、重新整理權杖政策和控制面板設定，仍需
手動確認。

### Inspector 整合

將 `INSPECTOR_CLI` 設為已安裝或從原始碼建置的 Inspector CLI 進入點絕對路徑，
然後執行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

此操作會啟動隔離的迴圈本機服務、執行實際的 Inspector（並使用
`--transport http --protocol-era modern --connect-timeout 15000`），列出
工具，使用已驗證的測試 JWT 呼叫兩種工具，最後關閉所有服務。
此操作不會使用您已儲存的 OAuth 狀態。

## 設定授權伺服器

各提供者的控制項名稱不盡相同。請設定以下功能：

1. 建立 API 或資源伺服器，其識別碼必須與 MCP
   URL 完全相同，包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 存取權杖，並包含 `client_id` 或 `azp` 宣告。
3. 新增 `tool:greet` 權限或範圍。
4. 為公開原生用戶端啟用使用 S256 PKCE 的授權碼流程。
5. 啟用用戶端 ID 中繼資料文件。
6. 僅供比較之用，請啟用動態用戶端註冊。
7. 確認授權伺服器中繼資料宣告支援：
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` 啟用 DCR 時
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` 回應
     包含 RFC 9207 時 `iss`

### Auth0 範例

對於 Auth0，請啟用用戶端 ID 中繼資料文件註冊、OIDC 動態
應用程式註冊，以及 Resource Parameter 相容性。建立一個 API，
其識別碼必須是完全相同的 MCP URL，並新增 `tool:greet` 權限。
允許測試使用者和第三方用戶端要求該權限。

提供者控制面板和功能可用性會隨時間改變。在實驗以外使用這些設定前，
請先查閱提供者文件。

## 設定範例

建立 `.env` （使用範例內容）：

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

重要細節：

- `AUTHORIZATION_SERVER_ISSUER` 必須與 `issuer` 探索到的
  授權伺服器中繼資料完全相同，包括結尾斜線。
- `MCP_SERVER_URL` 必須符合存取權杖的對象。
- `CLIENT_METADATA_URL` 必須使用 HTTPS、包含非根路徑，並且是
  提供中繼資料路由的公開 URL。系統會拒絕查詢字串和片段，
  以確保路由與 `client_id` 完全一致。
- `OAUTH_REDIRECT_URIS` 是以逗號分隔的允許清單。預設值是 MCP
  Inspector 迴圈本機回呼網址。
- `DCR_CLIENT_ID_PREFIX` 為選用設定，且依提供者而異。若
  您的提供者沒有可靠的 DCR 前綴，請留空。

## 發布 CIMD 文件

啟動通道，將其公開 HTTPS 來源轉送至 `127.0.0.1:3001`.
將 `CLIENT_METADATA_URL` 設為該來源加上 `/client-metadata.json`，然後執行：

```bash
npm run build
npm start
```

確認這兩份探索文件：

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

健康狀態端點會回傳 `{"status":"ok"}`；中繼資料端點會回傳
JSON。檢查用戶端中繼資料的 `client_id` ，以及受保護資源中繼資料中的資源識別碼
是否與您設定的 URL 相符。

公開 HTTPS 中繼資料 URL 回傳的 `client_id` 必須與該 URL 逐位元組完全相同。授權伺服器必須先驗證文件和
其重新導向 URI，才能簽發權杖。
。

> [!NOTE]
> 此範例將用戶端文件和 MCP 資源伺服器放在同一個程序中，
> 以簡化實驗。正式環境中，MCP 用戶端會自行管理並代管其 CIMD
> 文件，且與資源伺服器分開。

## 比較 CIMD 與 DCR

啟動 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP，並連線至 `http://127.0.0.1:3001/mcp`.
在 <strong>新版</strong> 通訊協定模式中使用 Inspector 2.18.0；不要選擇自動
舊版回退。如果套件庫尚未發布 2.18.0，請使用
[官方發行版本來源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要改用較舊的 Inspector。

### CIMD (優先方式)

1. 輸入公開的 `CLIENT_METADATA_URL` 作為 OAuth 用戶端 ID。
2. 要求 `tool:greet` 以及提供者所需的任何身分範圍。
3. 完成登入和同意程序。
4. 呼叫 `registration-info`。它會回報 `mechanism: "cimd"`.
5. 呼叫 `greet` 並使用 `{"name":"Ada"}`。若使用 `tool:greet`，其文字結果會是
   `Hello, Ada.` 若缺少該範圍，伺服器會改為對此請求提出挑戰。

### DCR (相容性回退方式)

1. 清除 Inspector 已儲存的 OAuth 狀態。
2. 將 OAuth 用戶端 ID 留空，讓 Inspector 可以使用已宣告支援的
   `registration_endpoint`.
3. 完成登入和同意程序。
4. 呼叫 `registration-info`.
5. 若 `DCR_CLIENT_ID_PREFIX` 符合提供者產生的 ID，該工具
   會回報 `mechanism: "dcr"`；否則會正確回報
   `opaque-client-id`.

您也可以直接示範註冊請求：

```bash
npm run build
npm run register:dcr
```

此輔助工具會印出回傳的用戶端 ID，但絕不會印出用戶端密碼。
請將任何回傳的密碼視為機密，並存放在適當的機密儲存區。

## 疑難排解

- **缺少環境變數:** 請檢查 `.env` 是否與 `.env.example` 相符，然後
  重新啟動伺服器。尋求協助時，請勿分享權杖或密碼。
- **簽發者或對象不符:** 請比對設定的簽發者，確認其
  （包括結尾斜線）與提供者中繼資料完全相同。權杖對象
  必須符合 `MCP_SERVER_URL`，包括 `/mcp`.
- **範圍不足:** 請向提供者要求 `tool:greet` ，並取得
  新權杖後再呼叫 `greet`.
- **未擷取 CIMD:** 請確認公開 HTTPS 中繼資料 URL 可由提供者
  連線，且與其回傳的內容完全相符 `client_id`.
  。
- **Inspector 套件無法使用:** 請使用上方連結的官方原始碼發行版本
  ；本機測試套件不需要 Inspector。

完成後，請按 Ctrl+C 停止伺服器，並停止開發用通道。

## 工具

| 工具 | 必要範圍 | 用途 |
| --- | --- | --- |
| `registration-info` | 已驗證的用戶端 | 回報用戶端 ID 類型 |
| `greet` | `tool:greet` | 示範每個工具各自的授權 |

## 安全性注意事項

- 透過授權伺服器的 JWKS 端點驗證 JWT 簽章。
- 要求簽發者和對象完全相符。
- 要求有效期限和用戶端 ID 宣告。
- 絕不接受為其他資源簽發的權杖。
- 絕不將 MCP 權杖轉送至下游 API。
- 將 DCR 憑證綁定至建立憑證的簽發者。
- 以簽發者為鍵管理權杖和註冊資訊；變更
  授權伺服器時，請重新註冊。兌換授權碼之前，請將任何存在的
  `iss` 與重新導向前記錄的簽發者完全比對，即使該簽發者未
  宣告支援也一樣。若中繼資料宣告支援，卻缺少 `iss` ，請予以拒絕。
- 驗證 CIMD 重新導向 URI 時，必須完全相符。
- 授權伺服器擷取 CIMD URL 時，請套用 SSRF 控制措施。
- 對 OAuth/CIMD 擷取作業強制執行解析後位址與重新導向政策，並限制
  回應大小/逾時，並限制網路對外連線。此本機實驗室會檢查
  已設定的端點配置與發行者身分，而非通用的 SSRF
  任意公開中繼資料政策。
- 對於迴圈位址以外的授權與中繼資料端點，請使用 HTTPS
  進行開發。
- 除非提供者文件說明了
  可靠的識別碼慣例，否則不要根據不透明的用戶端 ID 推斷 DCR。

## 目前的線路行為

每個要求都會帶上保留的通訊協定版本、用戶端資訊與功能
於 `_meta`。此外，HTTP 還要求 `MCP-Protocol-Version`, `Mcp-Method`,
以及 `Mcp-Name` 用於 `tools/call`。SDK 會提供並驗證這些欄位。
使用 `server/discover`，而非 `initialize`；GET 和 DELETE 會回傳 `405`.
伺服器會驗證 `Host` 以及（若有） `Origin`，驗證每個 JWT，並
發出 `greet` 並使用 `403 insufficient_scope` ，必要時會在呼叫前執行。
`registration-info` 仍可搭配已驗證但缺少 `tool:greet`.

SDK 會發出 `resultType: "complete"` 並預設可快取的探索/清單
結果為 `ttlMs: 0`, `cacheScope: "private"`。此範例只公布工具
：不實作資源、提示、訂閱或 MRTR 互動。
如需 MRTR、明確的狀態處理機制、檔案系統隔離及每個要求的記錄
相關指引，請參閱 [模組檢查清單](../../README.md#secure-the-current-request-model).

### 舊版注意事項

[Roots、Sampling、Logging 和 DCR 已棄用，但未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
選用的 DCR 輔助工具會比較註冊機制；它不會啟用
舊版 MCP 通訊協定服務。新用戶端請優先採用 CIMD 或預先註冊。

## 參考資料

- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全性最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授權指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動態用戶端註冊 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 用戶端 ID 中繼資料文件草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 致謝

並列教學方式的靈感來自
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。此
範例是為本課程使用官方 MCP TypeScript SDK v2 建置的原創、與提供者無關的實作。
。

## 學習成果

本機伺服器會在每個要求上驗證權杖，並要求 `tool:greet`
以供 `greet`。CIMD 和 DCR 是識別或註冊用戶端的方式；兩者皆不能
取代資源伺服器的權杖驗證或授權。

## 繼續探索

**上一課:** [安全性課程](../../README.md) 和
[OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一課:** [Microsoft Entra 安全性](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->