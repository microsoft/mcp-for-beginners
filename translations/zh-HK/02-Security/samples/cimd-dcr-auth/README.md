# CIMD 授權範例

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**可選的進階實驗。預計所需時間:** 60–120 分鐘，不包括設定，
下載、供應商設定及雲端佈建。請先完成
[安全課程](../../README.md), [簡易驗證](../../../03-GettingStarted/11-simple-auth/README.md),
以及 [OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
此實驗需要相容的外部授權供應商及公開的
HTTPS 端點；本機測試則不需要。
「 [進階術語](../../README.md#terms-for-the-advanced-references)
」會定義 JWT、PKCE 及相關授權概念。

此 TypeScript 範例會比較 OAuth 客戶端在存取受保護的 MCP 伺服器前，取得身分
的兩種方式：

- **客戶端 ID 中繼資料文件 (CIMD)** 會使用穩定的 HTTPS URL 作為
  `client_id`。這是客戶端及沒有既有關係的授權
  伺服器的首選機制。
- **動態客戶端註冊 (DCR)** 會要求授權伺服器在執行階段產生
  不透明的客戶端 ID。MCP `2026-07-28` 只為向後
  相容性而保留 DCR。

此範例使用穩定版 MCP TypeScript SDK v2，以及無狀態的
MCP `2026-07-28` 要求模型。此範例適用於外部 OAuth 2.1/OpenID
Connect 授權伺服器，例如 Auth0。MCP 伺服器是資源
伺服器：它會驗證存取權杖，但不會驗證使用者身分或發出
權杖。

**目標:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 伺服器/客戶端/核心 **2.4.0**, Node 配接器 **2.1.2**, 及 Express
配接器 **2.0.2**. 伺服器會拒絕舊版流量；測試客戶端會固定使用
修訂版本，而不會啟用自動舊版後備機制。請遵循
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 學習目標

完成此範例後，你將能夠：

- 說明為何新 MCP 客戶端應優先使用 CIMD 而非 DCR。
- 為公開原生客戶端發佈有效的 CIMD 文件。
- 設定 MCP 資源伺服器，以進行 OAuth 探索及 JWT 驗證。
- 使用同一個 MCP 伺服器及授權伺服器測試 CIMD 和 DCR。
- 在 MCP 工具中強制執行 OAuth 範圍。
- 識別客戶端、資源伺服器及授權伺服器各自負責的事項。
  授權伺服器。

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
MCP 伺服器只會看到經驗證的 `client_id` 聲明。帶有路徑的 HTTPS URL
符合 CIMD 識別碼的形式；但這不代表供應商已
驗證中繼資料文件。不透明 ID 並不足以證明使用 DCR，因為
已預先註冊的客戶端亦可使用不透明 ID；可選的
`DCR_CLIENT_ID_PREFIX` 設定則會提供供應商專屬的示範提示。

## 註冊優先次序

支援所有機制的 MCP 客戶端應採用以下次序：

1. 如已有預先註冊的客戶端資料，請使用該資料。
2. 如授權伺服器宣告支援 CIMD，請使用 CIMD。
   `client_id_metadata_document_supported: true`.
3. 只有在伺服器宣告支援
   `registration_endpoint`.
4. 時，才將 DCR 作為後備方案。若以上選項都
   不可用，請向使用者索取預先註冊的客戶端資料。

## 專案結構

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

- Node.js **26.14.0 LTS** 或更新版本。指令碼使用 `--env-file` 及 `--import`.
- 一個 OAuth 2.1/OpenID Connect 授權伺服器，並支援：
  - 使用 S256 PKCE 的授權碼流程。
  - OAuth 受保護資源中繼資料及資源指示器。
  - JWT 存取權杖及 JWKS 端點。
  - CIMD，以及（如要比較舊版後備方案）DCR。
- MCP Inspector **2.18.0** 或其他明確採用新版協定的 MCP `2026-07-28` 客戶端。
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

測試會使用臨時本機簽署金鑰、迴圈測試簽發者，以及
與 `npm start`相同的 HTTP 應用程式及 JWT 驗證器。測試不需要
授權伺服器帳戶。成功執行後，結束時不會有失敗的測試。
測試涵蓋：

- CIMD 文件格式及 URL 限制。
- 正確分類 URL 及不透明客戶端 ID。
- DCR 要求及回應處理。
- 拒絕不安全的非迴圈 DCR 端點。
- JWT 簽章、簽發者、對象、到期時間、客戶端 ID 及範圍驗證。
- 透過實際 HTTP 探索及呼叫兩個工具，不使用交握或工作階段標頭。
- `resultType`、私人快取提示、必要的 HTTP 標頭，以及 `-32022` 錯誤。
- 主機/Origin 檢查、Bearer 解析、權杖拒絕及 HTTP `403` 範圍提升驗證。
- 使用 RFC 8707 的 S256 授權碼交換 `resource` 及以簽發者為索引的
  憑證，搭配官方 SDK 客戶端。測試裝置會模擬使用者同意；
  這並非互動式瀏覽器或真實供應商登入測試。
- RFC 9207 檢查會在交換授權碼前進行，包括確認 `iss` 存在
  宣告，且在支援已宣告時確認 `iss` 不存在。
- 選擇不同的授權伺服器後重新註冊。

測試裝置不會擷取公開 CIMD URL，亦不會實作正式環境的
授權伺服器。公開 HTTPS 文件託管，以及供應商的同意設定、
CIMD 驗證、重新整理權杖政策及儀表板設定，仍需
手動核實。

### Inspector 整合

將 `INSPECTOR_CLI` 設定為已安裝或由原始碼建置的 Inspector CLI
2.18.0 進入點絕對路徑，然後執行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

這會啟動隔離的迴圈服務，執行實際的 Inspector，並使用
`--transport http --protocol-era modern --connect-timeout 15000`列出
工具、使用經驗證的測試 JWT 呼叫兩個工具，然後關閉所有服務。
此操作不會使用你已儲存的 OAuth 狀態。

## 設定授權伺服器

各供應商的控制項名稱或有不同。請設定以下功能：

1. 建立 API 或資源伺服器，其識別碼必須與 MCP 的
   URL 完全相同，並包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 存取權杖，並包含 `client_id` 或 `azp` 聲明。
3. 新增 `tool:greet` 權限或範圍。
4. 為公開原生客戶端啟用使用 S256 PKCE 的授權碼流程。
5. 啟用客戶端 ID 中繼資料文件。
6. 只為比較用途啟用動態客戶端註冊。
7. 確保授權伺服器中繼資料宣告支援：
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

對於 Auth0，請啟用客戶端 ID 中繼資料文件註冊、OIDC 動態
應用程式註冊及資源參數相容性。建立一個 API，
其識別碼須與 MCP URL 完全相同，並新增 `tool:greet` 權限。
允許測試使用者及第三方客戶端要求該權限。

供應商儀表板及功能供應情況會隨時間改變。除本實驗以外使用這些
設定前，請先查閱供應商文件。

## 設定範例

建立 `.env` （使用範例中的內容）：

```powershell
Copy-Item .env.example .env
```

在相容 bash 的 shell 中：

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
- `MCP_SERVER_URL` 必須與存取權杖的對象相符。
- `CLIENT_METADATA_URL` 必須使用 HTTPS、包含非根路徑，並且是
  提供中繼資料路由的公開 URL。不接受查詢字串及片段，
  以確保路由與 `client_id` 保持一致。
- `OAUTH_REDIRECT_URIS` 是一份以逗號分隔的允許清單。預設值為 MCP
  Inspector 的迴圈回呼 URL。
- `DCR_CLIENT_ID_PREFIX` 屬於可選設定，並視供應商而定。如果
  你的供應商沒有可靠的 DCR 前綴，請留空。

## 發佈 CIMD 文件

啟動通道，將其公開 HTTPS 來源轉送至 `127.0.0.1:3001`.
將 `CLIENT_METADATA_URL` 設定為該來源加上 `/client-metadata.json`，然後執行：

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
JSON。檢查客戶端中繼資料內的 `client_id` ，以及受保護資源中繼資料中的資源識別碼
是否與你設定的 URL 相符。

公開 HTTPS 中繼資料 URL 傳回的 `client_id` 必須與該 URL 逐位元組完全相同。授權伺服器必須先驗證文件及
其重新導向 URI，然後才會發出權杖。
其重新導向 URI，然後才會發出權杖。

> [!NOTE]
> 此範例將客戶端文件及 MCP 資源伺服器託管在同一個程序中，
> 以簡化實驗。正式環境中，MCP 客戶端會自行擁有並託管其 CIMD
> 文件，與資源伺服器互相獨立。

## 比較 CIMD 與 DCR

啟動 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP 並連線至 `http://127.0.0.1:3001/mcp`.
使用 Inspector 2.18.0，並選擇 <strong>新版</strong> 協定模式；不要選擇自動
舊版後備機制。如果登錄檔尚未發佈 2.18.0，請使用
[官方發佈來源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
而不要改用較舊的 Inspector。

### CIMD (首選)

1. 輸入公開的 `CLIENT_METADATA_URL` 作為 OAuth 客戶端 ID。
2. 要求 `tool:greet` 以及供應商要求的任何身分範圍。
3. 完成登入及同意程序。
4. 呼叫 `registration-info`。它會回報 `mechanism: "cimd"`.
5. 呼叫 `greet` 並提供 `{"name":"Ada"}`。使用 `tool:greet`時，其文字結果為
   `Hello, Ada.` 若缺少該範圍，伺服器會改為向要求發出挑戰。

### DCR (相容性後備方案)

1. 清除 Inspector 已儲存的 OAuth 狀態。
2. 將 OAuth 客戶端 ID 留空，讓 Inspector 使用已宣告的
   `registration_endpoint`.
3. 完成登入及同意程序。
4. 呼叫 `registration-info`.
5. 若 `DCR_CLIENT_ID_PREFIX` 與供應商產生的 ID 相符，該工具
   會回報 `mechanism: "dcr"`；否則會正確地回報
   `opaque-client-id`.

你亦可以直接示範註冊要求：

```bash
npm run build
npm run register:dcr
```

此輔助程式會列印傳回的客戶端 ID，但絕不會列印客戶端密碼。
任何傳回的密碼都應視為敏感資料，並存放在適當的密碼管理系統中。

## 疑難排解

- **缺少環境變數:** 檢查 `.env` 是否與 `.env.example` 相符，然後
  重新啟動伺服器。尋求協助時，請勿分享權杖或密碼。
- **簽發者或對象不符:** 比較設定的簽發者是否完全相同，
  包括結尾斜線，並與供應商中繼資料一致。權杖對象
  必須與 `MCP_SERVER_URL`相符，包括 `/mcp`.
- **範圍不足:** 向供應商要求 `tool:greet` ，並取得
  新權杖，然後再呼叫 `greet`.
- **未擷取 CIMD:** 確認公開 HTTPS 中繼資料 URL 可由供應商
  連線，並與其傳回的內容完全相同 `client_id`.
  。供應商支援及同意設定各有不同。
- **無法使用 Inspector 套件:** 請使用上文連結的官方原始碼發佈版本
  ；本機測試套件不需要 Inspector。

完成後，按 Ctrl+C 停止伺服器，並停止開發用通道。

## 工具

| 工具 | 必要範圍 | 用途 |
| --- | --- | --- |
| `registration-info` | 已驗證的客戶端 | 回報客戶端 ID 類型 |
| `greet` | `tool:greet` | 示範每個工具各自的授權 |

## 安全注意事項

- 透過授權伺服器的 JWKS 端點驗證 JWT 簽章。
- 要求簽發者及對象完全相符。
- 要求包含到期時間及客戶端 ID 聲明。
- 絕不接受為其他資源簽發的權杖。
- 絕不將 MCP 權杖傳遞至下游 API。
- 將 DCR 憑證綁定至建立該憑證的簽發者。
- 以簽發者作為權杖及註冊資料的索引；更改授權
  伺服器時須重新註冊。交換授權碼前，請將任何已提供的
  `iss` 與重新導向前記錄的簽發者完全比對，即使該項資訊並未
  宣告。若中繼資料宣告支援，則拒絕缺少 `iss` 的情況。
- 使用完全相符的方式驗證 CIMD 重新導向 URI。
- 當授權伺服器擷取 CIMD URL 時，套用 SSRF 控制。
- 為 OAuth 強制執行已解析地址及重新導向政策/CIMD 擷取、限制
  回應大小/逾時時間及受限制的網絡輸出。此本機實驗室會檢查
  已設定的端點方案及 issuer 身分，而非一般用途的 SSRF
  任意公開中繼資料政策。
- 對迴圈位址以外的授權及中繼資料端點使用 HTTPS
  開發環境。
- 除非供應商有文件說明可靠的識別碼慣例，否則不要單憑不透明的 client ID
  推斷 DCR。

## 目前的網絡協定行為

每個請求都會帶上保留的協定版本、用戶端資訊及功能
於 `_meta`。HTTP 亦要求 `MCP-Protocol-Version`, `Mcp-Method`,
及 `Mcp-Name` 用於 `tools/call`。SDK 會提供並驗證這些欄位。
使用 `server/discover`，而非 `initialize`；GET 和 DELETE 會傳回 `405`.
伺服器會驗證 `Host` 以及任何已提供的 `Origin`，驗證每個 JWT，並在需要時於呼叫前
向 `greet` 發出 `403 insufficient_scope` 挑戰。
`registration-info` 仍可搭配已驗證但缺少 `tool:greet`.

SDK 會輸出 `resultType: "complete"` ，並將可快取的探索/清單
結果預設為 `ttlMs: 0`, `cacheScope: "private"`。此範例只會公布工具
：不會實作資源、提示、訂閱或 MRTR 互動。
如需 MRTR 的明確狀態控制代碼、檔案系統隔離及逐請求記錄
指引，請參閱 [模組檢查清單](../../README.md#secure-the-current-request-model).

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
選用的 DCR 輔助工具會比較註冊機制；它不會啟用
舊版 MCP 協定服務。新用戶端宜使用 CIMD 或預先註冊。

## 參考資料

- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授權指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動態用戶端註冊 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 用戶端 ID 中繼資料文件草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 致謝

並列教學方法的靈感來自
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。此
範例是為本課程以官方 MCP TypeScript SDK v2 建構的原創、中立於供應商的實作。
（空）

## 你學到的內容

本機伺服器會在每個請求中驗證權杖，並要求 `tool:greet`
用於 `greet`。CIMD 和 DCR 是識別或註冊用戶端的方法；兩者都不能
取代資源伺服器的權杖驗證或授權。

## 繼續你的學習旅程

**上一頁:** [安全課程](../../README.md) 及
[OAuth 課程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一頁:** [Microsoft Entra 安全性](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->