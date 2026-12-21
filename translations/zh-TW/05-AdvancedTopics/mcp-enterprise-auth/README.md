# 誰簽發了這個權杖？又是為誰簽發的？

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每個存取權杖都回答兩個問題：誰簽發了它，以及它是為誰簽發的。在
這個實驗中，你會並列執行三種取得 MCP 伺服器權杖的方式，
使用本機測試資料。接著讀取每個權杖的簽發者 (`iss`)、主體
(`sub`)和受眾 (`aud`)，並觀察伺服器如何拒絕
對其中任一問題回答錯誤的權杖。

想像一棟辦公大樓。 <strong>訪客識別證</strong> 代表使用者委派：接待處會在訪客登入後，
為一位訪客、針對一個樓層核發識別證。 **送貨
車通行證** 代表用戶端憑證：它讓車輛進入，但車上沒有任何人，
因此無法打開任何人的辦公室。由總 <strong>公司核發的員工識別證</strong> 則由總公司
簽發，這就是企業管理授權 (EMA)：總公司為這位
員工背書，當地接待處再將這封證明換成樓層識別證。沒有人會
直接用總公司的證明開門。

本實驗涵蓋兩個穩定版授權擴充、一項用戶端尋找中繼資料方式的變更，
以及防止權杖遭到濫用的檢查：

- [企業管理授權](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`，SEP-990，穩定版)
- [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`，SEP-1046，穩定版)
- [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  （適用於含路徑的簽發者） (SEP-2351)
- [更新權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  （授權伺服器可能拒絕核發） (SEP-2207)
- 授權回應簽發者檢查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及每個簽發者各自保存的用戶端
  憑證

> [!IMPORTANT]
> 這裡所有內容都是教學用測試資料。身分提供者、授權
> 伺服器和 MCP 伺服器都是 Python 物件，使用一次性
> ES256 金鑰和固定時鐘簽署權杖。請求不會離開處理程序。請勿將這些
> 測試資料用於正式環境。請改用你的身分提供者和 MCP SDK。

## 學習目標

- 繪製三種流程：使用授權碼和 PKCE 的使用者委派、
  機器對機器 (M2M) （使用用戶端憑證擴充），以及 EMA 中將身分聲明
  交換為存取權杖。
- 說明每種流程中每個權杖的簽發者、主體和受眾，並
  解釋為什麼 ID 權杖、ID-JAG 和存取權杖各自有
  不同的受眾。
- 比較服務身分與透過企業
  身分提供者委派給使用者的身分 (IdP).
- 辨識授權伺服器未公告某項擴充的情況，並
  退回核心流程或妥善失敗。
- 依照 MCP 要求的順序，建構含路徑之簽發者的中繼資料 URL。
- 處理拒絕核發更新權杖的授權伺服器，
  而不要求更多存取權限。
- 區分三種簽發者檢查：中繼資料簽發者、授權回應
  簽發者和存取權杖簽發者。
- 依授權伺服器簽發者保存用戶端憑證，並依
  建議的順序註冊。

## 先備知識

請閱讀 [MCP 安全性](../../02-Security/README.md)中的 OAuth 章節。
[Entra ID 課程](../mcp-security-entra/README.md) 和
[OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會介紹真實的租用戶和 Spring
授權伺服器。本實驗不需要這兩者。

| 語言 | 執行環境 | 固定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 無；TypeScript `6.0.3` 用於建置 | [TypeScript 解答](solution/typescript/README.md) |
| HTTP | 任何 Markdown 檢視器 | 無 | [逐字稿](#run-the-lab) |

不需要雲端資源、帳戶或網路連線。TypeScript
移植版會使用相同的本機簽發者執行核心契約，但不會重現
Python 的所有測試；請參閱其 README。

預留 60 到 90 分鐘。

## 認識各方

| 參與方 | 識別碼 | 角色 |
| --- | --- | --- |
| 企業 IdP | `https://idp.example.com` | 讓使用者登入，並核發 ID 權杖和 ID-JAG |
| MCP 授權伺服器，租用戶 1 | `https://auth.example.com/tenant1` | 為兩台 MCP 伺服器核發存取權杖。其簽發者包含路徑。 |
| MCP 授權伺服器，租用戶 2 | `https://auth.example.com/tenant2` | 僅在 notes 伺服器移動時使用 |
| MCP 伺服器 A | `https://mcp.example.com/notes` | Notes 工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 伺服器 B | `https://mcp.example.com/reports` | Reports 工具： `nightly_summary` |
| 使用者 | `00u-alice` (finance), `00u-bob` (sales) | 企業政策允許 finance 讀取和寫入，sales 僅能讀取 |

用戶端包括 `notes-desktop` (使用者登入的桌面應用程式),
`notes-agent` (由企業 IdP 背書的 AI 代理程式)，以及兩個
沒有使用者的服務： `notes-indexer` 和 `nightly-report-bot`.

## 取得存取權杖的三種方式

### 使用授權碼和 PKCE 進行使用者委派

這是 MCP 核心流程。Alice 使用桌面應用程式。應用程式會將她的瀏覽器
導向 MCP 授權伺服器，並附上 PKCE 挑戰
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 以及 `resource`
參數 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用以指定
MCP 伺服器。取得的存取權杖代表 Alice，且僅適用於該
伺服器。

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

當 `create_note` 傳回 `403 insufficient_scope`時，應用程式會執行
[升級流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
並要求先前要求的權限與挑戰
所指定權限的聯集 (SEP-2350)。請參閱 [逐字稿 01](transcripts/01-user-delegation.md).

### 使用用戶端憑證擴充的機器對機器流程

夜間批次工作沒有使用者。它會使用簽署的用戶端
聲明 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 進行
此 `client_credentials` 授權授予。沒有瀏覽器，也沒有同意畫面。

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

請參閱 [逐字稿 02](transcripts/02-client-credentials.md)。其中也示範
`notes-indexer`第二個使用用戶端密鑰進行驗證的服務。

### 企業管理授權

Alice 已透過公司的 IdP 登入 AI 代理程式，因此代理程式
持有她的 ID 權杖。代理程式會要求 IdP 將該 ID 權杖交換為
身分聲明 JWT 授權授予 (ID-JAG) （使用權杖交換）
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。接著代理程式會將
ID-JAG 連同 JWT bearer 授權授予呈交給 MCP 授權伺服器。Alice 不會看到
同意畫面，由 IdP 的政策決定代理程式可以執行哪些操作。

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

請參閱 [逐字稿 03](transcripts/03-enterprise-managed-authorization.md)。其中的
最後一個請求會直接將 ID-JAG 傳送至 MCP 伺服器，伺服器則會拒絕它。

## 讀取每個權杖的簽發者與受眾

### ID-JAG 交換中的簽發者與受眾

三個權杖、兩個簽發者、三種受眾。每個權杖都只適用於
下一個環節。標籤是測試資料中的實際宣告值，測試會
將它們與線上傳送的權杖進行比對。

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- 此 **ID 權杖**'的受眾是 SSO 用戶端 (`notes-agent-sso`)。它證明
  Alice 已登入代理程式。它在其他任何地方都不能使用。
- 此 **ID-JAG**'的受眾是 MCP 授權伺服器的簽發者。EMA
  規格指出權杖交換的 `audience` "**MUST** 必須是資源授權伺服器的
  識別碼」，而 `resource`若有設定，
  "**MUST** 必須是 MCP 伺服器的資源識別碼」
  ([EMA 第 4 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 此 <strong>存取權杖</strong>'的受眾是 MCP 伺服器。授權伺服器
  "**MUST**" 必須將其「限制為由 ID-JAG 中的 `resource` 宣告
  所識別的 MCP 伺服器」 (EMA 第 5.1 節).

MCP 伺服器只接受來自其自身 `at+jwt` 授權伺服器的
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) 權杖，且受眾必須是該伺服器本身。因此，即使 Alice 同時是兩者的主體，
伺服器也絕不會接受 ID-JAG。
因為 Alice 同時是這兩個權杖的主體。

### 用戶端憑證契約中的簽發者與受眾

在 M2M 流程中，用戶端會自行簽發聲明，整個流程中沒有任何使用者。

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

用戶端憑證擴充指出，聲明的 `iss` 和 `sub` 必須是
用戶端 ID，而其 `aud` 必須是授權伺服器的簽發者識別碼，且「
只能使用此值」，不能使用權杖端點 URL
([OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
測試資料會拒絕以權杖端點為收件對象的聲明，也會
拒絕重複使用的聲明。

### 實驗中的所有權杖

| 權杖 | 簽發者 (`iss`) | 主體 (`sub`) | 受眾 (`aud`) | 代表誰行事 | 檢查者 |
| --- | --- | --- | --- | --- | --- |
| 使用者委派存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-desktop` | MCP 伺服器 A |
| 用戶端聲明 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 無人。它用來證明用戶端的身分。 | MCP 授權伺服器 |
| 用戶端憑證存取權杖 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服務本身 | MCP 伺服器 B |
| ID 權杖 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，登入代理程式 | 代理程式 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，透過 `notes-agent` | MCP 授權伺服器 |
| EMA 存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-agent` | MCP 伺服器 A |

發給伺服器 B 的權杖會在伺服器 A 遭到拒絕，受眾同時包含兩台
伺服器的權杖、來自租用戶 2 的權杖，以及指定根簽發者
`https://auth.example.com`或已過期的權杖也一樣。這些權杖都會遭到拒絕。
`401 invalid_token`.

## 服務身分與使用者委派

這兩種擴充都略過瀏覽器，因此很容易混淆。差別在於權杖代表
誰。在此， `notes-indexer` 使用用戶端憑證，而
`notes-agent` 則使用 EMA 連線至同一台 notes 伺服器。

| 問題 | 用戶端憑證 (服務身分) | 企業管理授權 (使用者委派) |
| --- | --- | --- |
| 擴充 | `io.modelcontextprotocol/oauth-client-credentials` (穩定版) | `io.modelcontextprotocol/enterprise-managed-authorization` (穩定版) |
| 由誰啟動 | 沒有使用者在場的排程工作 | Alice，透過她登入的 AI 代理程式 |
| 由誰為呼叫者背書 | 用戶端本身，使用密鑰或簽署的聲明 | 企業 IdP，使用關於 Alice 的 ID-JAG |
| MCP 授權伺服器的授權授予 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 瀏覽器重新導向 | 無 | 無。代理程式不會造訪 MCP 授權伺服器的授權端點。 |
| 存取權杖 `sub` | `notes-indexer`，用戶端 | `00u-alice`，使用者 |
| 存取權杖 `client_id` | `notes-indexer` | `notes-agent` |
| 存取權杖 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由誰限制範圍 | 授權伺服器對該用戶端允許的範圍 (`notes:read`) | IdP 依使用者群組套用政策，接著由授權伺服器決定 |
| `list_my_notes` (代表使用者行事) | 403 `user_delegation_required` | 200，代表 `00u-alice` |
| `index_stats` (服務工具) | 200，沒有使用者：服務會以自身身分執行 | 200，代表 `00u-alice` |
| 重新整理權杖 | 無。使用相同憑證要求新權杖。 | 無。向 IdP 取得新的 ID-JAG。 |

用戶端憑證權杖的 `sub` 等於 `client_id`。筆記伺服器
會將其視為「沒有使用者」，並拒絕代表使用者執行的工具。這是伺服器
在此實驗中的政策，不是擴充功能的規則。伺服器會決定服務可以呼叫哪些
工具。絕不可讓剛好與使用者
主旨相符的用戶端 ID 以該使用者身分執行；此實驗中的授權伺服器會拒絕
註冊這類用戶端。

透過 EMA，政策的運作方式也相同。Bob 在業務部門，因此 IdP 只給他
`notes:read` 唯讀權限。當 `create_note` 要求 `notes:write`時，代理程式會提升權限，
IdP 仍然只允許讀取，代理程式便會以
`403 insufficient_scope` 停止，而不是重試。

## 協商擴充功能，並在缺少時改用備援方式

擴充功能採選擇性啟用：「擴充功能採選擇性啟用，預設永遠不會啟用」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
雙方各自說明支援哪些功能：

- 用戶端會在每個請求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出擴充功能。
  逐字稿顯示，每個 `tools/call`.
- 對於 EMA，用戶端會檢查 MCP 授權伺服器的中繼資料，確認其中是否有
  `urn:ietf:params:oauth:grant-profile:id-jag` 於
  `authorization_grant_profiles_supported` (EMA 第 6 節)，以及 IdP 的
  中是否有 `urn:ietf:params:oauth:token-type:id-jag` 於
  `identity_chaining_requested_token_types_supported`.
- 對於用戶端憑證，授權伺服器會在 `client_credentials`
  中列出 `grant_types_supported`。MCP 伺服器也可以在
  其 `server/discover` 功能中宣告此擴充功能；擴充功能稱其為選擇性，但
  建議支援。

當其中一方不支援某個擴充功能時，「支援該擴充功能的一方需要
改回核心協定行為，或在該擴充功能為必要項目時，以
適當錯誤拒絕請求」
([優雅降級](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
此實驗會測試這兩種結果：

| 情況 | 用戶端的行為 | 授權結果 |
| --- | --- | --- |
| 授權伺服器未宣告 ID-JAG 設定檔，而代理程式有備援方式 | 使用核心授權碼流程。完全不會呼叫 IdP。 | 相同的 `notes:read` 原本會要求的 |
| 相同，但代理程式要求使用 EMA | 在傳送任何權杖請求前 `ExtensionUnavailable` 引發錯誤 | 無 |
| 授權伺服器不支援 `client_credentials` | 引發錯誤 `ExtensionUnavailable`。不會傳送任何憑證。 | 無 |
| MCP 伺服器未宣告用戶端憑證擴充功能 | 仍可運作：由授權伺服器中繼資料決定 | `reports:read` 僅 |

改用備援方式絕不代表要求更多權限。備援用戶端會要求
MCP 伺服器指定的範圍，而非擴充功能可能允許的任何範圍。請參閱
[逐字稿 04](transcripts/04-extension-not-advertised.md).

## 尋找具有路徑的簽發者中繼資料

租戶 1 的簽發者網址有路徑： `https://auth.example.com/tenant1`。有兩種
方式可將 `/.well-known/` 名稱放入這類 URL：

- <strong>插入路徑</strong> 會將 well-known 名稱放在主機與路徑之間。
- <strong>附加路徑</strong> 會將 well-known 名稱加在路徑之後。

對於含有路徑元件的簽發者 URL，「用戶端 <strong>必須</strong> 依照以下優先順序
嘗試端點」
([授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 採用路徑插入的 OAuth 2.0 授權伺服器中繼資料：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 採用路徑插入的 OpenID Connect 探索：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 採用路徑附加的 OpenID Connect 探索：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

對於沒有路徑的簽發者，例如 IdP，用戶端會先嘗試
`/.well-known/oauth-authorization-server` 再嘗試
`/.well-known/openid-configuration` 根路徑。

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

測試裝置可在上述三個 URL 中的任一個提供租戶 1 的中繼資料。它也會
在主機根路徑提供一份誘餌資料，宣告簽發者為 `https://auth.example.com`
並提供 `notes:admin` 範圍。用戶端會在第一個 `200`處停止，絕不
要求根 URL，並拒絕任何 `issuer` 與其查詢的簽發者不完全相符的文件。規格指出，如果簽發者不同，
文件就必須拒絕使用。
「用戶端 <strong>不得</strong> 使用該中繼資料」。MCP Python SDK 也會建立相同的
清單，並有測試會比較兩者。請參閱
[逐字稿 05](transcripts/05-pathful-issuer-discovery.md)，其中前兩個
URL 會回傳 `404`.

## 別指望一定有重新整理權杖

這些 [重新整理權杖規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 賦予用戶端權限，而非保證。用戶端 "<strong>可以</strong> 在授權伺服器列出
`offline_access` 時，將 `scope` 加入「參數」，前提是授權伺服器在
中列出 `scopes_supported`；而用戶端 "<strong>不得</strong> 假設一定會核發重新整理權杖；授權伺服器仍保有裁量權」。MCP 伺服器
不應 "<strong>在受保護資源中繼資料中列出</strong>" 。
`offline_access` Tenant 1 列出

和 `offline_access` 授權類型，但在此 `refresh_token` 情境中，它選擇不核發。它會核發
並捨棄 `notes:read` 。
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

用戶端不會以額外範圍重試，也不會傳送自己沒有權杖可用的重新整理
請求。存取權杖到期後，它會以與第一次完全相同的範圍重新授權。請參閱
逐字稿 06
[。](transcripts/06-refresh-token-declined.md).

整個實驗中有兩項相關規則：

- 重新整理絕不會擴大範圍。若重新整理請求要求的範圍超出
  原始授權，就會遭到拒絕 `invalid_scope`
  ([RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  重新整理權杖不能轉用至其他資源，而且每個輪替後的重新整理權杖只能使用一次。若要取得更多範圍，一律必須再次詢問使用者。
  EMA 存取權杖不會附帶重新整理權杖。授權伺服器「
- 不應為 ID-JAG 回傳 Refresh Token」，而存取權杖到期時，用戶端會取得新的
  ID-JAG
  ID-JAG 第 4.4.3 節
  ([。](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 檢查三種不同的簽發者

「簽發者」會出現在三項不同的檢查中，每項檢查都能阻止不同的
攻擊：

| 檢查項目 | 比較對象 | 基準 | 規則 | 不符時的處置 |
| --- | --- | --- | --- | --- |
| 中繼資料簽發者 | `issuer` 中繼資料文件中的 | 用來建構 URL 的簽發者 | [RFC 8414 第 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用該中繼資料 |
| 授權回應簽發者 | `iss` 重新導向回應中，返回應用程式時的 | 你將使用者導向的簽發者 | [RFC 9207 第 2.4 節](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兌換授權碼，也不要顯示錯誤 |
| 存取權杖簽發者 | `iss` 權杖中的宣告 | MCP 伺服器自己的授權伺服器 | [RFC 9068 第 4 節](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二項檢查可阻止混淆攻擊：惡意授權伺服器
誘使你的應用程式將另一個伺服器的授權碼傳給它。MCP 用戶端 "<strong>必須</strong>
在將授權碼傳送至任何權杖端點之前，套用 RFC9207 第 2.4 節中的驗證，
並以簡單字串比較方式進行比對，不進行大小寫轉換或結尾斜線正規化
。
([授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 出現在回應中 | 用戶端處置 |
| --- | --- | --- |
| `true` | 存在 | 與記錄的簽發者比較 |
| `true` | 缺少 | 拒絕回應 |
| `false` 或缺少 | 存在 | 與記錄的簽發者比較 |
| `false` 或缺少 | 缺少 | 繼續處理 |

實驗中的測試會使用 MCP Python SDK，測試上表中的每一列，並檢查其
`validate_authorization_response_iss`是否能在不符時停止
用戶端，避免發出任何權杖請求。
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) 中的 TypeScript 範例也有相同的
檢查：
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「簽發者不符時，必須在權杖交換前停止」。

> [!WARNING]
> 權杖的主旨無法告訴你是誰簽發了它。ID-JAG 和存取權杖都與
> 相同的對象有關 `00u-alice`。務必檢查 `iss`, `aud`以及 `typ`
> 兩者，並且只信任你設定的簽發者。

## 每個授權伺服器只註冊一次

支援所有選項的用戶端 "<strong>應</strong>" 依照以下順序註冊
([用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 該授權伺服器預先註冊的用戶端資訊。
2. 用戶端 ID 中繼資料文件 (CIMD)，前提是授權伺服器已設定
   `client_id_metadata_document_supported`.
3. 動態用戶端註冊 (DCR)；此方式已棄用，保留它是為了
   向下相容。
4. 詢問使用者。

憑證屬於簽發它們的授權伺服器。用戶端
"<strong>必須</strong> 將這些憑證與簽發它們的特定授權伺服器建立關聯，
並以該授權伺服器的「 `issuer` 識別碼」作為索引；而且
"<strong>不得</strong> 重複使用其他授權伺服器的用戶端憑證」
(同頁的「授權伺服器綁定」).

在 [逐字稿 07](transcripts/07-client-registration.md)中，筆記伺服器
從租戶 1 切換到租戶 2。三個桌面用戶端都持有 `notes-desktop`,
由租戶 1 核發的憑證，因此沒有任何一個會將憑證傳給租戶 2：

- CIMD 用戶端使用其 HTTPS 用戶端 ID；任何支援 CIMD 的授權
  伺服器都可使用此 ID。它不會呼叫註冊端點。
- 省略 `application_type` 的 DCR 用戶端會遭到拒絕，因為 OIDC
  會將其視為 `web` ，而且 `web` 應用程式不能使用迴圈傳回重新導向 URI。DCR
  用戶端 "<strong>必須</strong> 指定適當的 `application_type`".
- 傳送 `application_type: "native"` 的 DCR 用戶端會成功，並將
  新的用戶端 ID 儲存在租戶 2 的簽發者之下。

DCR 也無法建立服務身分。此
實驗中的授權伺服器只會註冊使用 `authorization_code` 和
`refresh_token` 授權類型的公開用戶端，而 CIMD 文件也不能自行給予
`client_credentials`.

## 傳送伺服器可檢查的請求中繼資料

逐字稿中的每個 MCP 請求都會附帶 `Mcp-Method` 和 `Mcp-Name`
標頭，以及 JSON-RPC 主體
([可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
測試用 MCP 伺服器會先檢查權杖，再以 HTTP
和 JSON-RPC 錯誤拒絕標頭與主體不一致的請求， `400` 且在 `-32020`執行任何工具之前。
用戶端也會在每個
請求中傳送其協定版本與用戶端資訊，因為沒有工作階段會記住這些資訊。 `_meta` 於
請求。

## 執行實驗

按照 [Python 解決方案](solution/python/README.md) 完成設定，然後執行
中的示範： `solution/python`:

```powershell
python -W error demo.py
```

示範會執行八種情境，並輸出一份 JSON 報告。已提交的 HTTP
逐字稿會顯示線路上相同的請求：

| 逐字稿 | 查看內容 |
| --- | --- |
| [01 使用者委派](transcripts/01-user-delegation.md) | PKCE， `resource`, `iss` 重新導向時的內容，以及提升權限至 `notes:read notes:write` |
| [02 用戶端憑證](transcripts/02-client-credentials.md) | 用戶端聲明， `sub` 等於 `client_id`, `403 user_delegation_required` |
| [03 企業管理授權](transcripts/03-enterprise-managed-authorization.md) | 權杖交換 `audience`、JWT bearer 授權類型，以及 MCP 伺服器拒絕 ID-JAG |
| [04 未宣告擴充功能](transcripts/04-extension-not-advertised.md) | 不會發出 IdP 請求，改用授權碼流程 |
| [05 具有路徑的簽發者探索](transcripts/05-pathful-issuer-discovery.md) | 兩個 `404` 回應，接著在第三個 URL 取得中繼資料 |
| [06 刷新權杖遭拒](transcripts/06-refresh-token-declined.md) | `offline_access` 已要求， `notes:read` 已授予，重新授權 |
| [07 用戶端註冊](transcripts/07-client-registration.md) | CIMD、一項遭拒的 DCR 要求，接著 `application_type` `native` |

### 預期輸出

此處略去了報告中的部分內容：省略了一些索引鍵，而每個顯示的值
都與示範完全一致。測試會將此區塊與 `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## 驗證行為

從 `solution/python`執行：

```powershell
python -W error -m pytest -q
```

預期有 33 項測試通過。每項測試最後都會執行稽核，讀取請求
記錄，驗證每個已核發或已接受的權杖，並檢查是否符合
從設定中取得的限制：每個 MCP 伺服器定義的範圍、每個
服務的額度，以及每個群組的 IdP 原則。也會檢查刷新操作是否符合
其所依據的授權。因此，沒有任何測試會在某個流程暗中
擴大存取權限時仍然通過；另有一項元測試證明稽核能偵測每種擴大權限的情況。

| 檢驗項目 | 測試 |
| --- | --- |
| ID-JAG 交換圖中的簽發者與受眾，與實際權杖相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 用戶端憑證合約圖中的簽發者與受眾，與實際權杖相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 服務身分與使用者委派對照表，與測試資料相符 | `test_c2_service_identity_versus_user_delegation_table` |
| 僅使用本機中繼資料，並停用通訊端 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 含路徑的簽發者：依 SEP-2351 順序先插入，再附加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 授權伺服器拒絕刷新權杖，而用戶端以相同範圍重新授權 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 使用 PKCE 的使用者委派，以及 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 三個不同的受眾，且 MCP 伺服器絕不接受 ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 拒絕受眾錯誤的權杖 | `test_wrong_audience_token_rejected` |
| 未宣告 EMA 時的備援處理 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 不支援用戶端憑證 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 不相符時會在提出權杖請求前遭拒 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 三種簽發者檢查各不相同 | `test_three_issuer_checks_are_distinct` |
| 刷新絕不會擴大範圍 | `test_refresh_never_broadens_scope` |
| EMA 以新的 ID-JAG 續期，而非使用刷新權杖 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 授權伺服器會拒絕錯誤的 ID-JAG：錯誤的 `aud`, `resource`, `client_id`, `typ`、簽署金鑰錯誤、已過期、沒有主體，或範圍超出 ID-JAG 所允許的範圍 | `test_as_rejects_id_jag_claim_violations` |
| IdP 會在權杖交換時套用群組原則與受眾規則 | `test_idp_enforces_policy_on_token_exchange` |
| 用戶端憑證使用範圍不會超出各服務的額度 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 兩個權杖端點都會以 HTTP 400 拒絕多種用戶端驗證方法 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 與 `Mcp-Name` 必須符合本文內容 | `test_mcp_request_headers_must_match_body` |
| 以簽發者為索引鍵的憑證 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 註冊順序、CIMD 與 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 提供者可使用測試資料運作 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 稽核會偵測權限擴大 | `test_audit_detects_each_kind_of_broadening` |
| 逐字稿與此 README 均與測試資料相符 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

此 [TypeScript 移植版本](solution/typescript/README.md) 使用
相同的稽核執行測試。從 `solution/typescript`執行 `npm ci`, `npm run build`，而
`npm test`。這些測試涵蓋三個受眾、受眾錯誤時遭拒、
備援處理及其明確的失敗結果、RFC 9207 `iss` 不相符、遭拒的
刷新權杖、含路徑的探索，以及以簽發者為索引鍵的憑證。

## 使用真實租用戶試試看

若要使用真實身分識別提供者重現此實驗，請先檢查其已發布的
中繼資料。查看 `authorization_grant_profiles_supported` MCP 上的
授權伺服器，以及 IdP 上的 `identity_chaining_requested_token_types_supported`
。若缺少任一項，表示該提供者不支援 EMA，而您的
用戶端應如逐字稿 04 所示改用備援處理。接著將解碼後的權杖
與 [實驗中的每個權杖](#every-token-in-the-lab).

> [!NOTE]
> 此實驗尚未使用 Microsoft Entra ID、Okta 或任何其他
> 託管 IdP 進行測試。特定提供者是否會核發 ID-JAG，以及其中包含哪些宣告，
> <strong>尚未驗證</strong> 。 [Entra ID 教學課程](../mcp-security-entra/README.md)
> 展示了使用真實租用戶設定可運作的使用者委派。

## 此實驗未驗證的項目

以下項目不在測試範圍內，且各項均標示為 <strong>尚未驗證</strong>:

- 真實身分識別提供者（包括 Microsoft Entra ID 和 Okta）的行為。
- 真實網路通訊與 TLS。所有請求都是程序內函式呼叫。
- Python 實驗中 TypeScript 移植版本未重現的部分，例如
  SDK 提供者測試以及 CIMD 和 DCR 註冊。其 README 列出了這些項目。
- 此 README 的 Markdown lint 檢查與 Mermaid 呈現。
- 完整的 MCP 伺服器相容性。測試用伺服器只會回應 `tools/call` 。
  其 capabilities 物件與 `server/discover` 結果所包含的內容相同，
  但它不會提供 `server/discover` 方法。
- 作為權杖交換主體的 SAML assertion 或 IdP 刷新權杖。
- 正式環境的金鑰管理。測試資料會在啟動時產生臨時金鑰。

## 與其他教學課程的關聯

- [MCP 安全性](../../02-Security/README.md) 介紹 MCP 的 OAuth，並提供
  TypeScript CIMD 和 DCR 範例。
- [Entra ID](../mcp-security-entra/README.md) 會核發通用的 Entra 存取
  權杖以供使用者委派使用，但不會示範 ID-JAG 交換。
- [OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會執行 Spring 授權
  伺服器，並使用 `client_credentials`。該示範早於用戶端憑證擴充功能的合約，例如用戶端 assertion 的受眾。
  擴充功能合約，例如用戶端 assertion 的受眾。

## 來源與版本資訊

於 2026-12-03 依據下列已發布頁面核對。兩項授權
擴充功能皆列為 <strong>穩定</strong> ，可見於
[擴充功能總覽](https://modelcontextprotocol.io/extensions/overview).

### 規範性來源

| 主題 | 來源 | 狀態 |
| --- | --- | --- |
| EMA：權杖交換 `audience` 與 `resource` (MUST)、存取權杖受眾 (MUST)、透過以下方式探索 `authorization_grant_profiles_supported` | [EMA 總覽](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第 4、5.1、6 節 | SEP-990，穩定 |
| ID-JAG 格式、 `typ` `oauth-id-jag+jwt`不使用刷新權杖 (SHOULD NOT)、IdP 中繼資料 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第 4.4.1、4.4.3、7 節 | IETF 網際網路草案 |
| 用戶端憑證：assertion `iss`, `sub`以及 `aud` (僅限簽發者)、用戶端在 `_meta`中的功能，以及伺服器選擇性公告 | [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046，穩定 |
| 擴充功能採選擇性啟用；不支援時應改用備援處理或拒絕 | [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 目前版本 |
| 含路徑的簽發者探索順序 (MUST)、中繼資料中的簽發者必須完全相符 (MUST) | [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351，2026-07-28 |
| `offline_access` (MAY)、不得假設存在刷新權杖 (MUST NOT)、不在資源中繼資料中 (SHOULD NOT) | [刷新權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207，2026-07-28 |
| 步驟提升會要求範圍的聯集 | [步驟提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350，2026-07-28 |
| 授權回應 `iss` 驗證 (MUST)、不得正規化 (MUST NOT) | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 註冊順序 (SHOULD), `application_type` (MUST)、以簽發者為索引鍵的憑證 (MUST) | [用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCR 已棄用 |
| 刷新不得擴大範圍 | [RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 中繼資料 URL 與簽發者必須相符 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第 3.1 和 3.3 節 | RFC |
| 存取權杖 `typ` `at+jwt` 與 `iss` 與 `aud` 檢查 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第 4 節 | RFC |
| 權杖交換、JWT bearer 授權授予與用戶端 assertions、PKCE、資源指示器、受保護資源中繼資料 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 實驗做法，非規格要求

- 此實驗伺服器的 `user_delegation_required` 錯誤，以及服務權杖不得
  呼叫使用者工具的規則，都是本實驗的伺服器原則。
- IdP 的群組原則、各服務的範圍額度，以及
  授權伺服器選擇捨棄 `offline_access` 的設定，都是測試資料的設定。
- 刷新權杖遭拒後以相同範圍重新授權，是一種遵循上述 MUST NOT 的安全
  做法。規格並未
  規定用戶端接下來該怎麼做。
- 拒絕與使用者主體相符的用戶端 ID、拒絕重複使用的
  assertion，以及將 assertion 有效期限限制為 300 秒，都是強化安全性的
  選擇。
- `X-Fixture-User` 代表瀏覽器工作階段。真實的授權伺服器
  會使用 Cookie 和登入頁面。

返回 [進階主題](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->