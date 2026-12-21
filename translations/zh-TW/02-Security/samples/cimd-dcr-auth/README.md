# CIMD 授權範例

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**選修進階實作。預估時間:** 60–120 分鐘，不含設定、
下載、提供者設定及雲端佈建。請先完成
[安全性課程](../../README.md), [簡易驗證](../../../03-GettingStarted/11-simple-auth/README.md),
和 [OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
此實作需要相容的外部授權提供者及公開的
HTTPS 端點；本機測試則不需要。
這些 [進階術語](../../README.md#terms-for-the-advanced-references)
將說明 JWT、PKCE 及相關授權概念。

此 TypeScript 範例比較 OAuth 用戶端在存取受保護的 MCP 伺服器之前，取得身分
的兩種方式：

- **用戶端 ID 中繼資料文件 (CIMD)** 使用穩定的 HTTPS URL 作為
  `client_id`。對於用戶端和授權
  伺服器之間沒有既有關係的情況，這是首選機制。
- **動態用戶端註冊 (DCR)** 會要求授權伺服器在執行階段產生
  不透明的用戶端 ID。MCP `2026-07-28` 保留 DCR 僅供
  回溯相容使用。

此範例使用穩定版 MCP TypeScript SDK v2 及無狀態
MCP `2026-07-28` 請求模型。此範例是為外部 OAuth 2.1/OpenID
Connect 授權伺服器（例如 Auth0）所設計。MCP 伺服器是資源
伺服器：它會驗證存取權杖，但不會驗證使用者身分或簽發
權杖。

**目標:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 伺服器/用戶端/核心 **2.4.0**, Node 配接器 **2.1.2**, 和 Express
配接器 **2.0.2**. 伺服器會拒絕舊版流量；測試用戶端會固定使用
修訂版，而不啟用自動舊版回退。請遵循
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 學習目標

完成此範例後，您將能夠：

- 說明為何新 MCP 用戶端優先採用 CIMD，而非 DCR。
- 為公開原生用戶端發布有效的 CIMD 文件。
- 設定 MCP 資源伺服器，以進行 OAuth 探索和 JWT 驗證。
- 使用同一個 MCP 伺服器和授權伺服器測試 CIMD 與 DCR。
- 在 MCP 工具中強制執行 OAuth 範圍。
- 辨識用戶端、資源伺服器及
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
MCP 伺服器只會看到最終驗證過的 `client_id` 宣告。帶有路徑的 HTTPS URL
具有 CIMD 識別碼的格式；但這不能證明提供者
已驗證中繼資料文件。不透明 ID 不足以證明使用了 DCR，因為預先
註冊的用戶端也可以使用不透明 ID；選用的
`DCR_CLIENT_ID_PREFIX` 設定會提供特定於提供者的示範提示。

## 註冊優先順序

支援所有機制的 MCP 用戶端應依下列順序使用：

1. 若已有預先註冊的用戶端資訊，請使用該資訊。
2. 若授權伺服器宣告支援
   `client_id_metadata_document_supported: true`.
3. ，請使用 CIMD。
   `registration_endpoint`.
4. 僅在伺服器宣告支援
   時，才將 DCR 作為回退方式。

## 若以上方式都無法使用，請向使用者索取預先註冊的用戶端資訊。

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

## 專案檔案配置

- Node.js **26.14.0 LTS** 或更新版本。指令碼使用 `--env-file` 和 `--import`.
- OAuth 2.1/OpenID Connect 授權伺服器，且須支援：
  - 使用 S256 PKCE 的授權碼流程。
  - OAuth 受保護資源中繼資料和資源指示器。
  - JWT 存取權杖及 JWKS 端點。
  - CIMD，以及若要比較舊版回退方式則需支援 DCR。
- MCP Inspector **2.18.0** 或其他明確採用新式 MCP 的 `2026-07-28` 用戶端。
- 用於 CIMD 文件的公開 HTTPS URL。開發通道適合
  本實作使用；正式環境請使用穩定網域。

## 安裝與測試

在儲存庫根目錄中，進入範例目錄：

```bash
cd 02-Security/samples/cimd-dcr-auth
```

在 PowerShell 中，改用 `cd 02-Security\samples\cimd-dcr-auth` 。接著執行：

```bash
npm ci
npm run build
npm test
```

測試會使用暫時性的本機簽署金鑰、迴路測試簽發者，以及
與 `npm start`相同的 HTTP 應用程式和 JWT 驗證器。測試不需要
授權伺服器帳戶。成功執行時，不會有測試失敗。
測試涵蓋：

- CIMD 文件格式及 URL 限制。
- 如實分類 URL 和不透明用戶端 ID。
- DCR 請求和回應處理。
- 拒絕不安全的非迴路 DCR 端點。
- JWT 簽章、簽發者、對象、到期時間、用戶端 ID 及範圍驗證。
- 透過實際 HTTP 探索並呼叫兩個工具，不使用握手或工作階段標頭。
- `resultType`、私人快取提示、必要的 HTTP 標頭，以及 `-32022` 錯誤。
- 主機/Origin 檢查、Bearer 解析、權杖拒絕及 HTTP `403` 範圍升級。
- 使用 RFC 8707 `resource` 和依簽發者索引的
  認證，透過官方 SDK 用戶端進行 S256 授權碼交換。測試配置會模擬使用者同意；
  這不是互動式瀏覽器或使用真實提供者登入的測試。
- 在交換授權碼前進行 RFC 9207 檢查，包括檢查是否存在 `iss` 但沒有
  宣告，以及在宣告支援時是否缺少 `iss` 。
- 選擇不同的授權伺服器後重新註冊。

測試配置不會擷取公開 CIMD URL，也不會實作正式環境的
授權伺服器。公開 HTTPS 文件託管，以及提供者的同意設定、
CIMD 驗證、重新整理權杖政策和儀表板設定，仍須
手動確認。

### Inspector 整合

將 `INSPECTOR_CLI` 設為已安裝或從原始碼建置的 Inspector
2.18.0 CLI 進入點的絕對路徑，然後執行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

這會啟動隔離的迴路服務、執行實際的 Inspector，並使用
`--transport http --protocol-era modern --connect-timeout 15000`列出
工具、使用已驗證的測試 JWT 呼叫兩個工具，然後關閉所有服務。
此操作不會使用您儲存的 OAuth 狀態。

## 設定授權伺服器

各提供者的控制項名稱不盡相同。請設定以下功能：

1. 建立 API 或資源伺服器，其識別碼須與 MCP
   URL 完全相同，包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 存取權杖，並包含 `client_id` 或 `azp` 宣告。
3. 新增 `tool:greet` 權限或範圍。
4. 為公開原生用戶端啟用使用 S256 PKCE 的授權碼流程。
5. 啟用用戶端 ID 中繼資料文件。
6. 僅供比較時，啟用動態用戶端註冊。
7. 確認授權伺服器中繼資料宣告：
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` 啟用 DCR 時的
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` 回應
     包含 RFC 9207 時的 `iss`

### Auth0 範例

在 Auth0 中，啟用用戶端 ID 中繼資料文件註冊、OIDC 動態
應用程式註冊，以及資源參數相容性。建立 API，
其識別碼須為完全相同的 MCP URL，並新增 `tool:greet` 權限。
允許測試使用者及第三方用戶端請求該權限。

提供者儀表板和功能可用性會隨時間變動。在實驗以外使用這些設定前，請先查閱
提供者文件。

## 設定範例

從範例建立 `.env` ：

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

- `AUTHORIZATION_SERVER_ISSUER` 必須與探索到的 `issuer` 中的
  完全相同，包括任何結尾斜線。
- `MCP_SERVER_URL` 必須符合存取權杖的對象。
- `CLIENT_METADATA_URL` 必須使用 HTTPS、包含非根路徑，並且是
  提供中繼資料路由的公開 URL。系統會拒絕查詢字串和片段，
  確保路由與 `client_id` 保持一致。
- `OAUTH_REDIRECT_URIS` 是以逗號分隔的允許清單。預設值為 MCP
  Inspector 的迴路回呼網址。
- `DCR_CLIENT_ID_PREFIX` 為選用項目，且依提供者而異。若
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

健康狀態端點會傳回 `{"status":"ok"}`；中繼資料端點會傳回
JSON。檢查用戶端中繼資料的 `client_id` ，以及受保護資源中繼資料中的資源識別碼
是否符合您設定的 URL。

公開 HTTPS 中繼資料 URL 傳回的 `client_id` 必須與該 URL 逐位元組完全相同。授權伺服器必須先驗證文件和
其重新導向 URI，才會簽發權杖。
。

> [!NOTE]
> 此範例將用戶端文件和 MCP 資源伺服器託管在同一個程序中，
> 以簡化實作。正式環境中，MCP 用戶端會自行擁有並託管 CIMD
> 文件，且與資源伺服器相互獨立。

## 比較 CIMD 和 DCR

啟動 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP，並連線至 `http://127.0.0.1:3001/mcp`.
使用 Inspector 2.18.0 的 <strong>新式</strong> 通訊協定模式；不要選擇自動
舊版回退。如果登錄庫尚未發布 2.18.0，請使用
[官方發行來源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要改用較舊版的 Inspector。

### CIMD (首選)

1. 輸入公開的 `CLIENT_METADATA_URL` 作為 OAuth 用戶端 ID。
2. 請求 `tool:greet` 以及提供者要求的任何身分範圍。
3. 完成登入並同意授權。
4. 呼叫 `registration-info`。它會回報 `mechanism: "cimd"`.
5. 呼叫 `greet` 並使用 `{"name":"Ada"}`。使用 `tool:greet`時，其文字結果為
   `Hello, Ada.` 若未提供該範圍，伺服器會改為對請求提出挑戰。

### DCR (相容性回退)

1. 清除 Inspector 儲存的 OAuth 狀態。
2. 將 OAuth 用戶端 ID 留空，讓 Inspector 可以使用已宣告支援的
   `registration_endpoint`.
3. 完成登入並同意授權。
4. 呼叫 `registration-info`.
5. 如果 `DCR_CLIENT_ID_PREFIX` 符合提供者產生的 ID，該工具
   會回報 `mechanism: "dcr"`；否則會正確回報
   `opaque-client-id`.

您也可以直接示範註冊請求：

```bash
npm run build
npm run register:dcr
```

此輔助程式會顯示傳回的用戶端 ID，但絕不會顯示用戶端密鑰。
請將任何傳回的密鑰視為機密，並妥善存放於適當的密鑰儲存區。

## 疑難排解

- **缺少環境變數:** 請檢查 `.env` 是否符合 `.env.example` ，並
  重新啟動伺服器。尋求協助時，請勿分享權杖或密鑰。
- **簽發者或對象不符:** 檢查設定的簽發者是否完全一致，
  包括結尾斜線，並與提供者中繼資料相符。權杖對象
  必須符合 `MCP_SERVER_URL`，包括 `/mcp`.
- **範圍不足:** 向提供者請求 `tool:greet` ，並取得
  新權杖後再呼叫 `greet`.
- **未擷取 CIMD:** 確認公開 HTTPS 中繼資料 URL
  可由提供者連線，且與其傳回的 `client_id`.
  完全相同。提供者支援及同意設定各不相同。
- **Inspector 套件無法使用:** 請使用上方連結的官方原始碼發行版本
  ；本機測試套件不需要 Inspector。

完成後，請按 Ctrl+C 停止伺服器，並停止開發通道。

## 工具

| 工具 | 必要範圍 | 用途 |
| --- | --- | --- |
| `registration-info` | 已驗證的用戶端 | 回報用戶端 ID 類型 |
| `greet` | `tool:greet` | 示範每個工具的授權 |

## 安全性注意事項

- 透過授權伺服器的 JWKS 端點驗證 JWT 簽章。
- 要求簽發者和對象完全相符。
- 要求到期時間和用戶端 ID 宣告。
- 絕不接受為其他資源簽發的權杖。
- 絕不將 MCP 權杖轉交給下游 API。
- 將 DCR 認證綁定至建立該認證的簽發者。
- 依簽發者為權杖和註冊資訊建立索引；變更授權伺服器時，
  請重新註冊。交換授權碼之前，請將任何已存在的
  `iss` 與重新導向前記錄的簽發者完全比對，即使該簽發者未
  宣告支援也一樣。若中繼資料宣告支援，則拒絕缺少 `iss` 的情況。
- 使用完全比對來驗證 CIMD 重新導向 URI。
- 授權伺服器擷取 CIMD URL 時，請採取 SSRF 防護措施。
- 針對 OAuth/CIMD 擷取作業，限制
  回應大小/逾時時間，並限制網路對外連線。這個本機實驗室會檢查
  已設定的端點方案和簽發者身分，而非適用於任意公開中繼資料的一般用途 SSRF
  政策。
- 除迴圈位址以外的授權與中繼資料端點，請使用 HTTPS
  進行開發。
- 除非提供者文件說明了可靠的識別碼慣例，否則不要根據不透明的用戶端 ID 推斷是否使用 DCR。
  。

## 目前的線路行為

每個請求都會攜帶保留的通訊協定版本、用戶端資訊和功能
於 `_meta`。此外，HTTP 還要求 `MCP-Protocol-Version`, `Mcp-Method`,
以及 `Mcp-Name` 用於 `tools/call`。SDK 會提供並驗證這些欄位。
使用 `server/discover`，而非 `initialize`；GET 和 DELETE 會回傳 `405`.
伺服器會驗證 `Host` 以及存在時的 `Origin`，驗證每個 JWT，並且
會提出挑戰 `greet` 並附上 `403 insufficient_scope` ，必要時會在呼叫前進行。
`registration-info` 即使沒有經過驗證的權杖，仍可運作 `tool:greet`.

SDK 會送出 `resultType: "complete"` ，並將可快取的探索/清單
結果預設為 `ttlMs: 0`, `cacheScope: "private"`。此範例僅公告工具
：未實作資源、提示、訂閱或 MRTR 互動。
如需 MRTR 的明確狀態控制代碼、檔案系統隔離及每個請求的記錄
指引，請參閱 [模組檢查清單](../../README.md#secure-the-current-request-model).

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
選用的 DCR 輔助工具會比較註冊機制；它不會啟用
舊版 MCP 通訊協定服務。建立新的用戶端時，請優先採用 CIMD 或預先註冊。

## 參考資料

- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授權指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動態用戶端註冊 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 用戶端 ID 中繼資料文件草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 致謝

並列教學方式的靈感來自
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。此
範例是為本課程使用官方 MCP TypeScript SDK v2 所打造的原創、中立於提供者的實作。
。

## 你學到的內容

本機伺服器會在每個請求中驗證權杖，並要求 `tool:greet`
用於 `greet`。CIMD 和 DCR 是識別或註冊用戶端的方式；兩者都
無法取代資源伺服器的權杖驗證或授權。

## 繼續探索

**上一個:** [安全性課程](../../README.md) 和
[OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一個:** [Microsoft Entra 安全性](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->