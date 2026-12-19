# 這個權杖由誰簽發，又是簽發給誰？

> 本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每個存取權杖都回答兩個問題：由誰簽發，以及簽發給誰。在
本實驗中，您會並列執行三種取得 MCP 伺服器權杖的方法，
使用本機測試資料。接着，您會讀取每個權杖的簽發者 (`iss`)、主體
(`sub`)及受眾 (`aud`)，並觀察伺服器拒絕
其中任何一個問題回答錯誤的權杖。

試想一幢辦公大樓。 <strong>訪客證</strong> 代表使用者委派：接待處在訪客登入後，
為一位訪客印製一張只供一層使用的證件。 **送貨
車輛通行證** 則代表用戶端憑證：它讓車輛進入，但車上並沒有任何人，
所以不能打開任何人的辦公室。 <strong>員工證</strong> 由總
部簽發，這就是 Enterprise-Managed Authorization (EMA)：總部為這名
員工作保，而本地接待處會把這封信換成樓層通行證。沒有人會
直接用總部的信件開門。

本實驗涵蓋兩項 Stable 授權擴充功能、一項用戶端尋找中繼資料的方式變更，
以及防止權杖遭濫用的檢查：

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`，SEP-990，Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`，SEP-1046，Stable)
- [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  適用於路徑中包含子路徑的簽發者 (SEP-2351)
- [重新整理權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  授權伺服器可選擇不簽發 (SEP-2207)
- 授權回應簽發者檢查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及按簽發者分開
  保存的用戶端憑證

> [!IMPORTANT]
> 此處所有內容都是教學用測試資料。身分提供者、授權
> 伺服器及 MCP 伺服器都是 Python 物件，使用一次性
> ES256 金鑰和固定時鐘簽署權杖。請求不會離開程序。不要將這些
> 測試資料用於正式環境。請改用您的身分提供者和 MCP SDK。

## 學習目標

- 畫出三種流程：使用授權碼和 PKCE 的使用者委派、
  機器對機器 (M2M) （使用用戶端憑證擴充功能），以及 EMA 中
  將身分聲明換成存取權杖的流程。
- 指出每種流程中每個權杖的簽發者、主體及受眾，並
  解釋為何 ID 權杖、ID-JAG 和存取權杖有三個
  不同的受眾。
- 比較服務身分與透過企業
  身分提供者 (IdP).
- 委派的使用者。
  識別授權伺服器未宣告某項擴充功能的情況，並
- 回退至核心流程，或妥善失敗。
- 按 MCP 要求的次序，為路徑中包含子路徑的簽發者
  建立中繼資料 URL。
- 在授權伺服器不簽發重新整理權杖時，
  不要要求更多存取權限。
- 分辨三種簽發者檢查：中繼資料簽發者、授權回應
  簽發者，以及存取權杖簽發者。

## 按授權伺服器簽發者保存用戶端憑證，並按

建議的次序進行註冊。 [先閱讀](../../02-Security/README.md)中的 OAuth 章節
[。](../mcp-security-entra/README.md) Entra ID 課程
[和](../mcp-oauth2-demo/README.md) OAuth 2.0 示範
展示了實際的租用戶和 Spring 授權伺服器。本實驗不需要這兩者。

| 語言 | 執行環境 | 指定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 無；TypeScript `6.0.3` 用於建置 | [TypeScript 解答](solution/typescript/README.md) |
| HTTP | 任何 Markdown 檢視器 | 無 | [逐字稿](#run-the-lab) |

不需要雲端資源、帳戶或網絡連線。TypeScript
移植版本以相同的本機簽發者執行核心契約測試。它不會重複
所有 Python 測試；請參閱其 README。

預留 60 至 90 分鐘。

## 認識各方

| 各方 | 識別碼 | 角色 |
| --- | --- | --- |
| 企業 IdP | `https://idp.example.com` | 為使用者登入，並簽發 ID 權杖和 ID-JAG |
| MCP 授權伺服器，租用戶 1 | `https://auth.example.com/tenant1` | 為兩個 MCP 伺服器簽發存取權杖。其簽發者包含子路徑。 |
| MCP 授權伺服器，租用戶 2 | `https://auth.example.com/tenant2` | 僅在筆記伺服器遷移時使用 |
| MCP 伺服器 A | `https://mcp.example.com/notes` | 筆記工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 伺服器 B | `https://mcp.example.com/reports` | 報告工具： `nightly_summary` |
| 使用者 | `00u-alice` (財務), `00u-bob` (銷售) | 企業政策允許財務部門讀取和寫入，銷售部門則只可讀取 |

用戶端包括 `notes-desktop` (使用者登入的桌面應用程式),
`notes-agent` (由企業 IdP 作保的 AI 代理程式)，以及兩個
沒有使用者的服務： `notes-indexer` 和 `nightly-report-bot`.

## 取得存取權杖的三種方法

### 使用授權碼和 PKCE 進行使用者委派

這是核心 MCP 流程。Alice 使用桌面應用程式。應用程式會將她的瀏覽器
導向 MCP 授權伺服器，並附上 PKCE 挑戰
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 和 `resource`
參數 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用以指定
MCP 伺服器。傳回的存取權杖代表 Alice，並只適用於該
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
[提升權限流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
，並要求先前要求的權限與挑戰
所指定權限的聯集 (SEP-2350)。請參閱 [逐字稿 01](transcripts/01-user-delegation.md).

### 使用用戶端憑證擴充功能進行機器對機器授權

夜間工作沒有使用者。它會以簽署的用戶端
聲明 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 證明自身身分，並使用
該 `client_credentials` 授權類型。沒有瀏覽器，也沒有同意畫面。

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

請參閱 [逐字稿 02](transcripts/02-client-credentials.md)。內容亦展示了
`notes-indexer`使用用戶端密碼進行驗證的第二項服務。

### 企業管理授權

Alice 已透過公司的 IdP 登入 AI 代理程式，因此代理程式
持有她的 ID 權杖。代理程式要求 IdP 將該 ID 權杖換成一個
身分聲明 JWT 授權授予 (ID-JAG) ，並使用權杖交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。然後，代理程式會將
ID-JAG 連同 JWT bearer 授權類型提交給 MCP 授權伺服器。Alice 不會看到
任何同意畫面，而 IdP 的政策會決定代理程式可執行哪些操作。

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

請參閱 [逐字稿 03](transcripts/03-enterprise-managed-authorization.md)。其
最後一個請求會將 ID-JAG 直接傳送到 MCP 伺服器，伺服器會拒絕它。

## 讀取每個權杖的簽發者和受眾

### ID-JAG 交換中的簽發者和受眾

三個權杖、兩個簽發者、三個受眾。每個權杖只在
下一個環節有效。標籤是測試資料中的實際聲明值，而測試會
將它們與傳輸中的權杖作比較。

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

- 該 **ID 權杖**'的受眾是 SSO 用戶端 (`notes-agent-sso`)。它證明
  Alice 已登入代理程式。在其他地方都不能使用。
- 該 **ID-JAG**'的受眾是 MCP 授權伺服器的簽發者。EMA
  規格指出，權杖交換中的 `audience` "<strong>必須</strong> 是 Resource Authorization Server 的簽發者
  識別碼」，而 `resource`如有設定，
  "<strong>必須</strong> 是 MCP Server 的資源識別碼」
  ([EMA 第 4 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 該 <strong>存取權杖</strong>'的受眾是 MCP 伺服器。授權伺服器
  "<strong>必須</strong>" 將其限制為「由 `resource` 聲明
  中識別的 MCP Server」使用」 (EMA 第 5.1 節).

MCP 伺服器只接受 `at+jwt` 權杖
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ，而且權杖必須來自其自身的
授權伺服器，並以該伺服器本身為受眾。這就是為何它絕不會接受
ID-JAG，即使 Alice 是兩者共同的主體。

### 用戶端憑證契約中的簽發者和受眾

在 M2M 流程中，用戶端會簽發自己的聲明，整個流程中都沒有使用者。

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

用戶端憑證擴充功能規定，聲明的 `iss` 及 `sub` 必須是
用戶端 ID，而其 `aud` 必須是授權伺服器的簽發者識別碼，「作為
唯一值」，而非權杖端點 URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
測試資料會拒絕以權杖端點為受眾的聲明，亦會
拒絕重播的聲明。

### 本實驗中的所有權杖

| 權杖 | 簽發者 (`iss`) | 主體 (`sub`) | 受眾 (`aud`) | 代表誰行事 | 檢查者 |
| --- | --- | --- | --- | --- | --- |
| 使用者委派存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-desktop` | MCP 伺服器 A |
| 用戶端聲明 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 無人。它用來證明用戶端的身分。 | MCP 授權伺服器 |
| 用戶端憑證存取權杖 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服務本身 | MCP 伺服器 B |
| ID 權杖 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，登入代理程式 | 代理程式 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，透過 `notes-agent` | MCP 授權伺服器 |
| EMA 存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-agent` | MCP 伺服器 A |

供伺服器 B 使用的權杖會在伺服器 A 被拒絕；受眾同時包含兩個
伺服器的權杖、來自租用戶 2 的權杖、指定根簽發者
`https://auth.example.com`的權杖，以及已過期的權杖也會被拒絕。每個權杖都會收到
`401 invalid_token`.

## 服務身分與使用者委派

兩種擴充功能都略過瀏覽器，因此很容易混淆。兩者的差異在於
權杖代表誰。在此， `notes-indexer` 使用用戶端憑證，而
`notes-agent` 則使用 EMA 存取同一個筆記伺服器。

| 問題 | 用戶端憑證 (服務身分) | 企業管理授權 (使用者委派) |
| --- | --- | --- |
| 擴充功能 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 由誰啟動 | 沒有使用者在場的排程工作 | 透過她已登入的 AI 代理程式操作的 Alice |
| 由誰為呼叫方作保 | 用戶端本身，使用密碼或簽署的聲明 | 企業 IdP，使用關於 Alice 的 ID-JAG |
| MCP 授權伺服器中的授權類型 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 瀏覽器重新導向 | 無 | 無。代理程式不會造訪 MCP 授權伺服器的授權端點。 |
| 存取權杖 `sub` | `notes-indexer`，用戶端 | `00u-alice`，使用者 |
| 存取權杖 `client_id` | `notes-indexer` | `notes-agent` |
| 存取權杖 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由誰限制權限範圍 | 授權伺服器對該用戶端允許的權限 (`notes:read`) | IdP 對使用者群組的政策，然後是授權伺服器 |
| `list_my_notes` (代表使用者行事) | 403 `user_delegation_required` | 200，代表他人行事 `00u-alice` |
| `index_stats` (服務工具) | 200，沒有使用者：服務以自身身分運作 | 200，代表 `00u-alice` |
| 重新整理權杖 | 無。使用相同憑證申請新權杖。 | 無。向 IdP 取得新的 ID-JAG。 |

用戶端憑證權杖有 `sub` 等於 `client_id`。備註伺服器
會將其視為「沒有使用者」，並拒絕代使用者執行工具。這是本實驗中的伺服器
政策，而非擴充功能的規則。由你的伺服器決定服務可以呼叫哪些
工具。切勿讓一個碰巧與使用者主體相同的用戶端 ID，以該使用者的身分行事；本實驗中的授權伺服器拒絕
註冊這類用戶端。
註冊這類用戶端。

透過 EMA，政策的運作方式也相同。Bob 屬於銷售部，因此 IdP 只向他提供
`notes:read` 。當 `create_note` 要求 `notes:write`時，代理會提升權限，IdP 仍然只允許讀取，而代理會以
結束，不會重試。
`403 insufficient_scope` 而不是重試。

## 協商擴充功能，並在缺少時回退

擴充功能須明確啟用：「擴充功能須明確啟用，預設絕不會啟用」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
雙方各自聲明支援的內容：

- 用戶端會在每個請求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出該擴充功能。
  逐字稿顯示它出現在每個 `tools/call`.
- 對於 EMA，用戶端會在 MCP 授權伺服器的中繼資料中查找
  `urn:ietf:params:oauth:grant-profile:id-jag` 在
  `authorization_grant_profiles_supported` (EMA 第 6 節)，以及 IdP 的
  中繼資料中的 `urn:ietf:params:oauth:token-type:id-jag` 在
  `identity_chaining_requested_token_types_supported`.
- 對於用戶端憑證，授權伺服器會在 `client_credentials`
  中列出 `grant_types_supported`。MCP 伺服器也可以在
  其 `server/discover` 功能中宣告該擴充功能；擴充功能稱之為可選，但
  建議使用。

當其中一方不支援某個擴充功能時，「支援該擴充功能的一方需要
回退至核心協定行為，或在該擴充功能為必要時，以
適當的錯誤拒絕請求」
([優雅降級](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
本實驗會測試兩種結果：

| 情況 | 用戶端的處理方式 | 已授予存取權 |
| --- | --- | --- |
| 授權伺服器沒有宣告 ID-JAG 設定檔，而代理有回退方案 | 使用核心授權碼流程。它不會呼叫 IdP。 | 相同 `notes:read` 它原本會要求 |
| 情況相同，但代理要求使用 EMA | 在傳送任何權杖請求前 `ExtensionUnavailable` 便會引發錯誤 | 沒有 |
| 授權伺服器不支援 `client_credentials` | 引發 `ExtensionUnavailable`。不會傳送任何憑證。 | 沒有 |
| MCP 伺服器沒有宣告用戶端憑證擴充功能 | 仍然可用：由授權伺服器中繼資料決定 | `reports:read` 僅 |

回退絕不代表要求更多內容。回退用戶端只會要求
MCP 伺服器指定的範圍，而非擴充功能可能允許的任何範圍。請參閱
[逐字稿 04](transcripts/04-extension-not-advertised.md).

## 尋找含路徑的 issuer 中繼資料

租戶 1 的 issuer 有路徑： `https://auth.example.com/tenant1`。有兩種
在此類 URL 中放入 `/.well-known/` 名稱的方式：

- <strong>插入路徑</strong> 會將 well-known 名稱放在主機與路徑之間。
- <strong>附加路徑</strong> 會將 well-known 名稱加在路徑之後。

對於含路徑元件的 issuer URL，「用戶端 <strong>必須</strong> 按以下優先次序
嘗試端點」
([授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 使用路徑插入的 OAuth 2.0 授權伺服器中繼資料：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 使用路徑插入的 OpenID Connect 探索：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 使用路徑附加的 OpenID Connect 探索：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

對於沒有路徑的 issuer，例如 IdP，用戶端會先嘗試
`/.well-known/oauth-authorization-server` 然後再嘗試
`/.well-known/openid-configuration` 根目錄中的項目。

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

測試裝置可在這三個 URL 中的任何一個提供租戶 1 的中繼資料。它亦會
在主機根目錄提供一份誘餌中繼資料，當中指定 issuer `https://auth.example.com`
並提供一個 `notes:admin` 範圍。用戶端會在第一個 `200`處停止，絕不會
請求根目錄 URL，並拒絕任何其 `issuer` 與
所查找的 issuer 不完全相同的文件。規格指出，如果 issuer 不同，
「用戶端 <strong>不得</strong> 使用該中繼資料」。MCP Python SDK 會建立相同的
清單，而測試會比較兩者。請參閱
[逐字稿 05](transcripts/05-pathful-issuer-discovery.md)，其中前兩個
URL 會傳回 `404`.

## 不要假設一定有重新整理權杖

中的 [重新整理權杖規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 授予用戶端的是權限，而非保證。用戶端 "<strong>可以</strong> 在
`offline_access` 參數中加入 `scope` ，前提是授權伺服器在
中列出該項 `scopes_supported`，而用戶端 "<strong>不得</strong> 假設一定會獲發重新整理權杖；AS 保留酌情決定權」。MCP 伺服器
不應 "<strong>在其受保護資源中繼資料中列出</strong>" 。
`offline_access` 在其受保護資源中繼資料中列出

租戶 1 列出了 `offline_access` 以及 `refresh_token` 授權類型，但在此
情境中，它選擇不發出重新整理權杖。它會授予 `notes:read` 並省略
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
請求。存取權杖到期時，它會重新授權，且只使用首次請求的範圍。請參閱
逐字稿 06
[逐字稿 06](transcripts/06-refresh-token-declined.md).

本實驗各處均適用兩項相關規則：

- 重新整理絕不會擴大範圍。若重新整理請求要求的範圍超出
  原本授予的範圍，便會收到 `invalid_scope`
  ([RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  重新整理權杖不能轉用至其他資源，而每個輪替後的重新整理
  權杖只能使用一次。要取得更多範圍，總是需要再次詢問使用者。
- EMA 存取權杖不會附帶重新整理權杖。授權伺服器
  「不應對 ID-JAG 傳回重新整理權杖」，而存取權杖到期時，用戶端會取得新的
  ID-JAG
  ([ID-JAG 第 4.4.3 節](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 檢查三種不同的 issuer

「Issuer」會在三項獨立檢查中出現，每項檢查都能阻止一種不同的
攻擊：

| 檢查 | 比較項目 | 比較基準 | 規則 | 不相符時的處理 |
| --- | --- | --- | --- | --- |
| 中繼資料 issuer | `issuer` 中繼資料文件中的 | 建立 URL 時使用的 issuer | [RFC 8414 第 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用該中繼資料 |
| 授權回應 issuer | `iss` 應用程式重新導向回來時的 | 你將使用者導向的 issuer | [RFC 9207 第 2.4 節](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兌換授權碼，也不要顯示錯誤 |
| 存取權杖 issuer | `iss` 權杖中的宣告 | MCP 伺服器自身的授權伺服器 | [RFC 9068 第 4 節](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二項檢查可阻止混淆攻擊：惡意授權伺服器
誘使你的應用程式將另一個伺服器的授權碼傳給它。MCP 用戶端 "<strong>必須</strong>
在將授權碼傳送至任何權杖端點前，套用 RFC9207 第 2.4 節的
驗證」，並以簡單字串比較方式進行比對
比較，不轉換大小寫，也不正規化結尾斜線
([授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 在回應中 | 用戶端處理方式 |
| --- | --- | --- |
| `true` | 存在 | 與記錄的 issuer 比較 |
| `true` | 缺少 | 拒絕該回應 |
| `false` 或缺少 | 存在 | 與記錄的 issuer 比較 |
| `false` 或缺少 | 缺少 | 繼續處理 |

本實驗的測試會針對 MCP Python SDK，執行該表中的每一列
`validate_authorization_response_iss`，並確認不相符時會在
用戶端發出任何權杖請求前停止。TypeScript 範例中的
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) 也有相同的
檢查，並要求
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「issuer 不相符時，必須在交換權杖前停止」。

> [!WARNING]
> 權杖的 subject 並不能告訴你它由誰簽發。ID-JAG 與存取
> 權杖所關聯的都是 `00u-alice`。務必檢查 `iss`, `aud`，以及 `typ`
> ，並只信任你已設定的 issuer。

## 每個授權伺服器只註冊一次

支援所有選項的用戶端 "<strong>應</strong>" 按以下次序註冊
([用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 該授權伺服器的預先註冊用戶端資訊。
2. 用戶端 ID 中繼資料文件 (CIMD)，若授權伺服器設定了
   `client_id_metadata_document_supported`.
3. 動態用戶端註冊 (DCR)，此功能已棄用，保留作
   向後相容之用。
4. 詢問使用者。

憑證屬於簽發它們的授權伺服器。用戶端
"<strong>必須</strong> 將這些憑證與簽發它們的特定授權伺服器關聯
，並以該授權伺服器的 `issuer` 識別碼作為索引」，而且
"<strong>不得</strong> 重用另一個授權伺服器的用戶端憑證」
(同一頁的「授權伺服器綁定」).

在 [逐字稿 07](transcripts/07-client-registration.md)中，備註伺服器
由租戶 1 切換至租戶 2。三個桌面用戶端都持有 `notes-desktop`,
由租戶 1 簽發的憑證，因此沒有任何一個會將憑證傳送給租戶 2：

- CIMD 用戶端使用其 HTTPS 用戶端 ID；任何支援 CIMD 的授權伺服器都可使用此 ID。它從不呼叫註冊端點。
  從不呼叫註冊端點。
- 省略 `application_type` 的 DCR 用戶端會遭拒，因為 OIDC
  會將它視為 `web` ，而 `web` 應用程式不能使用 loopback 重新導向 URI。DCR
  用戶端 "<strong>必須</strong> 指定適當的 `application_type`".
- 傳送 `application_type: "native"` 的 DCR 用戶端會註冊成功，並將
  新的用戶端 ID 儲存在租戶 2 的 issuer 之下。

DCR 也無法建立服務身分。本實驗中的授權伺服器
只會註冊具有 `authorization_code` 及
`refresh_token` 授權類型的公開用戶端，而 CIMD 文件不能自行賦予
`client_credentials`.

## 傳送伺服器可檢查的請求中繼資料

逐字稿中的每個 MCP 請求都帶有 `Mcp-Method` 及 `Mcp-Name`
標頭，並與 JSON-RPC 主體一同傳送
([可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
測試 MCP 伺服器會先檢查權杖，然後拒絕標頭與主體不一致的請求，並以 HTTP
及 JSON-RPC 錯誤回應 `400` ，之後才會 `-32020`執行任何工具。
用戶端也會在每個
請求中傳送協定版本及用戶端資訊 `_meta` ，因為工作階段不會記住這些資料。
請求中，因為工作階段不會記住這些資料。

## 執行本實驗

按照 [Python 解決方案](solution/python/README.md) 完成設定，然後執行
中的示範： `solution/python`:

```powershell
python -W error demo.py
```

示範會執行八種情境，並輸出一份 JSON 報告。已提交的 HTTP
逐字稿會顯示線路上相同的請求：

| 逐字稿 | 應查看的內容 |
| --- | --- |
| [01 使用者委派](transcripts/01-user-delegation.md) | PKCE， `resource`, `iss` 重新導向時的 `notes:read notes:write` |
| [02 用戶端憑證](transcripts/02-client-credentials.md) | 用戶端斷言， `sub` 等於 `client_id`, `403 user_delegation_required` |
| [03 企業管理的授權](transcripts/03-enterprise-managed-authorization.md) | 權杖交換 `audience`、JWT bearer 授權類型，以及 MCP 伺服器拒絕 ID-JAG |
| [04 未宣告擴充功能](transcripts/04-extension-not-advertised.md) | 沒有 IdP 請求，回退至授權碼流程 |
| [05 含路徑的 issuer 探索](transcripts/05-pathful-issuer-discovery.md) | 兩個 `404` 回應，然後在第三個 URL 取得中繼資料 |
| [06 刷新權杖遭拒](transcripts/06-refresh-token-declined.md) | `offline_access` 已請求， `notes:read` 已授權，重新授權 |
| [07 用戶端註冊](transcripts/07-client-registration.md) | CIMD、遭拒的 DCR 請求，然後 `application_type` `native` |

### 預期輸出

此處省略了報告的部分內容：省略了一些鍵，而顯示的每個值
均與示範完全一致。測試會將此區塊與 `demo.py`.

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

預期有 33 項測試通過。每項測試結束時都會執行稽核，讀取請求
記錄、驗證每個已發出或已接受的權杖，並根據以下限制進行檢查：
從設定中取得的範圍（各 MCP 伺服器定義的範圍）、各項
服務的額度，以及各組的 IdP 政策。刷新亦會根據其來源授權
進行檢查。因此，沒有測試會在某個流程暗中擴大存取權限時仍然通過，
而且元測試證明稽核能捕捉每一種擴大權限的情況。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換圖表中的簽發者和受眾與實際權杖相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 用戶端憑證合約圖表中的簽發者和受眾與實際權杖相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 服務身分與用戶委派表格與測試資料相符 | `test_c2_service_identity_versus_user_delegation_table` |
| 僅限本機中繼資料，並停用通訊端 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 帶路徑的簽發者：依 SEP-2351 順序先插入，再附加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 授權伺服器拒絕刷新權杖，而用戶端以相同範圍重新授權 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 採用 PKCE 的用戶委派，以及 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 三個不同的受眾，而 MCP 伺服器絕不接受 ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 拒絕受眾錯誤的權杖 | `test_wrong_audience_token_rejected` |
| 未宣告 EMA 時的後備處理 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 不支援用戶端憑證 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 不符情況會在提出權杖請求前遭拒 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 三項簽發者檢查各自獨立 | `test_three_issuer_checks_are_distinct` |
| 刷新絕不會擴大範圍 | `test_refresh_never_broadens_scope` |
| EMA 使用新的 ID-JAG 續期，而非刷新權杖 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 授權伺服器會拒絕錯誤的 ID-JAG：錯誤的 `aud`, `resource`, `client_id`, `typ`、簽署金鑰，或已過期、沒有主體，或範圍超出 ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP 在權杖交換時套用群組政策和受眾規則 | `test_idp_enforces_policy_on_token_exchange` |
| 用戶端憑證不會超出各項服務的額度 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 兩個權杖端點均會以 HTTP 400 拒絕多種用戶端驗證方法 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 和 `Mcp-Name` 必須與本文相符 | `test_mcp_request_headers_must_match_body` |
| 以簽發者為鍵的憑證 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 註冊順序、CIMD 和 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 提供者可使用測試資料 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 稽核會捕捉權限擴大 | `test_audit_detects_each_kind_of_broadening` |
| 逐字稿和本 README 與測試資料相符 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

此 [TypeScript 移植版本](solution/typescript/README.md) 使用
相同的稽核執行測試。從 `solution/typescript`執行 `npm ci`, `npm run build`，以及
`npm test`。測試涵蓋三個受眾、受眾錯誤時的拒絕、
後備處理及其正常失敗、RFC 9207 `iss` 不符情況、遭拒的
刷新權杖、帶路徑的探索，以及以簽發者為鍵的憑證。

## 使用真實租戶試用

如要使用真實身分識別提供者重現此實驗，請先檢查其已發布的
中繼資料。留意 `authorization_grant_profiles_supported` 是否出現在 MCP
授權伺服器上，以及 `identity_chaining_requested_token_types_supported`
是否出現在 IdP 上。若缺少其中任何一項，即表示提供者不支援 EMA，而你的
用戶端應如逐字稿 04 所示改用後備方式。然後將解碼後的權杖與
中的表格 [實驗中的每個權杖](#every-token-in-the-lab).

> [!NOTE]
> 此實驗尚未使用 Microsoft Entra ID、Okta 或任何其他
> 託管 IdP 進行測試。某個提供者是否會發出 ID-JAG，以及包含哪些聲明，
> <strong>尚未驗證</strong> 。 [Entra ID 課程](../mcp-security-entra/README.md)
> 展示了使用真實租戶設定可行的用戶委派。

## 此實驗未驗證的內容

以下項目不在測試範圍內，並且均標示為 <strong>尚未驗證</strong>:

- 真實身分識別提供者（包括 Microsoft Entra ID 和 Okta）的行為。
- 真實網絡和 TLS。所有請求均為程序內函數呼叫。
- Python 實驗中 TypeScript 移植版本未重現的部分，例如
  SDK 提供者測試，以及 CIMD 和 DCR 註冊。README 列出了這些項目。
- 本 README 的 Markdown lint 檢查和 Mermaid 渲染。
- 完整的 MCP 伺服器一致性。測試用伺服器只回應 `tools/call` 。
  其 capabilities 物件與 `server/discover` 結果會包含的內容相同，
  但它不提供 `server/discover` 方法。
- 作為權杖交換主體的 SAML 斷言或 IdP 刷新權杖。
- 正式環境的金鑰管理。測試資料會在啟動時產生一次性金鑰。

## 與其他課程的關係

- [MCP 安全性](../../02-Security/README.md) 介紹 MCP 的 OAuth，並附有
  TypeScript CIMD 和 DCR 範例。
- [Entra ID](../mcp-security-entra/README.md) 會為用戶委派簽發通用的 Entra 存取
  權杖，但不會展示 ID-JAG 交換。
- [OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會執行 Spring 授權
  伺服器，並使用 `client_credentials`。該示範早於用戶端憑證擴充功能
  的合約，例如用戶端斷言受眾。

## 來源出處

於 2026-12-03 根據下列已發布頁面核對。兩項授權
擴充功能均列為 <strong>穩定</strong> ，見
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview).

### 規範性來源

| 主題 | 來源 | 狀態 |
| --- | --- | --- |
| EMA：權杖交換 `audience` 及 `resource` (MUST)，存取權杖受眾 (MUST)，透過以下方式探索 `authorization_grant_profiles_supported` | [EMA 概覽](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第 4、5.1、6 節 | SEP-990，穩定 |
| ID-JAG 格式， `typ` `oauth-id-jag+jwt`，不使用刷新權杖 (SHOULD NOT)，IdP 中繼資料 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第 4.4.1、4.4.3、7 節 | IETF 網際網路草案 |
| 用戶端憑證：斷言 `iss`, `sub`，以及 `aud` (僅限簽發者)，用戶端功能見 `_meta`，伺服器宣告為選用 | [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046，穩定 |
| 擴充功能為選用；不支援時改用後備方式或拒絕 | [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 現行 |
| 帶路徑的簽發者探索順序 (MUST)，中繼資料中的簽發者必須完全相同 (MUST) | [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351，2026-07-28 |
| `offline_access` (MAY)，不得假定有刷新權杖 (MUST NOT)，不在資源中繼資料中 (SHOULD NOT) | [刷新權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207，2026-07-28 |
| 逐步提升權限請求範圍的聯集 | [逐步提升權限授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350，2026-07-28 |
| 授權回應 `iss` 驗證 (MUST)，不得正規化 (MUST NOT) | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 註冊順序 (SHOULD), `application_type` (MUST)，以簽發者為鍵的憑證 (MUST) | [用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCR 已棄用 |
| 刷新不能擴大範圍 | [RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 中繼資料 URL 與簽發者相符 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第 3.1 和 3.3 節 | RFC |
| 存取權杖 `typ` `at+jwt` 和 `iss` 和 `aud` 檢查 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第 4 節 | RFC |
| 權杖交換、JWT 承載者授權、用戶端斷言、PKCE、資源指示器、受保護資源中繼資料 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 實驗做法，並非規格內容

- 此處的 `user_delegation_required` 錯誤，以及服務權杖不能
  呼叫用戶工具的規則，均屬於此實驗的伺服器政策。
- IdP 的群組政策、各服務的範圍額度，以及
  授權伺服器選擇省略 `offline_access` 的設定，均屬於測試資料設定。
- 刷新權杖遭拒後以相同範圍重新授權，是遵循上述 MUST NOT 的安全
  做法。規格並未
  規定用戶端接下來應採取甚麼行動。
- 拒絕與用戶主體相符的用戶端 ID、拒絕重播的
  斷言，以及將斷言有效期限制為 300 秒，均屬於加固
  措施。
- `X-Fixture-User` 用作瀏覽器工作階段的替代項。真實授權伺服器
  會使用 Cookie 和登入頁面。

返回 [進階主題](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->