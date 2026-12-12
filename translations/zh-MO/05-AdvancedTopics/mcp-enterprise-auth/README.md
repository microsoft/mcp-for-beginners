# 這個權杖由誰發行，又是發給誰的？

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每個存取權杖都回答兩個問題：由誰發行，以及發給誰。在
本實驗中，你會並排執行三種為 MCP 伺服器取得權杖的方式，
並使用本機測試資料。接着，你會查看每個權杖的發行者 (`iss`)、主體
(`sub`)及受眾 (`aud`)，並觀察伺服器拒絕回答以下任一問題
有誤的權杖。

想像一幢辦公大樓。 <strong>訪客證</strong> 代表用戶委派：接待處在訪客登入後，
為一位訪客及一層樓 **列印
通行證** 代表用戶端憑證：它可以讓車輛進入，但車上並沒有任何人，
因此不能開啟任何人的辦公室。 <strong>員工證</strong> 由總部
發出，就是企業管理式授權 (EMA)：總部為
員工作擔保，而本地接待處會將該證明換成樓層通行證。沒有人會
直接用總部的證明開門。

本實驗涵蓋兩項 Stable 授權擴充、一項用戶端尋找中繼資料的方式變更，
以及防止權杖遭濫用的檢查：

- [企業管理式授權](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`、SEP-990，Stable)
- [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`、SEP-1046，Stable)
- [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  適用於帶有路徑的發行者 (SEP-2351)
- [重新整理權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  授權伺服器可選擇不發出 (SEP-2207)
- 授權回應發行者檢查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及按發行者區分的用戶端
  憑證

> [!IMPORTANT]
> 這裡所有內容都是教學用測試資料。身分提供者、授權
> 伺服器及 MCP 伺服器都是 Python 物件，使用臨時
> ES256 金鑰及固定時鐘簽署權杖。請求不會離開程序。切勿將這些
> 測試資料用於正式環境。請改用你的身分提供者及 MCP SDK。

## 學習目標

- 繪製三種流程：使用授權碼及 PKCE 的用戶委派、
  機器對機器 (M2M) （使用用戶端憑證擴充），以及 EMA
  將身分斷言交換為存取權杖。
- 說出每種流程中每個權杖的發行者、主體及受眾，並
  解釋為何 ID token、ID-JAG 及存取權杖有三個
  不同的受眾。
- 比較服務身分與透過企業
  身分提供者 (IdP).
- 委派的用戶。
  判斷授權伺服器何時沒有宣告某項擴充，並
- 按 MCP 要求的次序，為帶有路徑的發行者組合中繼資料 URL。
- 處理授權伺服器選擇不發出重新整理權杖的情況，
  而不要求更多存取權限。
- 分辨三種發行者檢查：中繼資料發行者、授權回應
  發行者及存取權杖發行者。
- 按授權伺服器發行者區分用戶端憑證，並按
  建議次序註冊。

## 先決條件

閱讀 [MCP 安全性](../../02-Security/README.md)中的 OAuth 章節。
[Entra ID 課程](../mcp-security-entra/README.md) 及
[OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 展示了實際租戶及 Spring
授權伺服器。本實驗不需要兩者。

| 語言 | 執行環境 | 固定版本 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 無；TypeScript `6.0.3` 用於建置 | [TypeScript 解決方案](solution/typescript/README.md) |
| HTTP | 任何 Markdown 檢視器 | 無 | [逐字稿](#run-the-lab) |

無需雲端資源、帳戶或網絡連線。TypeScript
移植版本使用相同的本機發行者執行核心合約。它不會重複
Python 的所有測試；請參閱其 README。

預留 60 至 90 分鐘。

## 認識各方

| 參與方 | 識別碼 | 角色 |
| --- | --- | --- |
| 企業 IdP | `https://idp.example.com` | 為用戶登入，並發出 ID token 及 ID-JAG |
| MCP 授權伺服器，租戶 1 | `https://auth.example.com/tenant1` | 為兩部 MCP 伺服器發出存取權杖。其發行者帶有路徑。 |
| MCP 授權伺服器，租戶 2 | `https://auth.example.com/tenant2` | 僅在筆記伺服器遷移時使用 |
| MCP 伺服器 A | `https://mcp.example.com/notes` | 筆記工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 伺服器 B | `https://mcp.example.com/reports` | 報告工具： `nightly_summary` |
| 用戶 | `00u-alice` (財務), `00u-bob` (銷售) | 企業政策允許財務部門讀取及寫入，銷售部門只可讀取 |

用戶端包括 `notes-desktop` (用戶登入的桌面應用程式),
`notes-agent` (由企業 IdP 擔保的 AI 代理程式)，以及兩個
沒有用戶的服務： `notes-indexer` 及 `nightly-report-bot`.

## 取得存取權杖的三種方式

### 使用授權碼及 PKCE 進行用戶委派

這是 MCP 核心流程。Alice 使用桌面應用程式。應用程式會將她的瀏覽器
導向 MCP 授權伺服器，並附上 PKCE 挑戰
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 及一個 `resource`
參數 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用以指定
MCP 伺服器。返回的存取權杖是關於 Alice，並且只適用於該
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

當 `create_note` 返回 `403 insufficient_scope`時，應用程式會執行
[提升權限流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
，並要求之前所要求的權限與挑戰
所指定權限的聯集 (SEP-2350)。請參閱 [逐字稿 01](transcripts/01-user-delegation.md).

### 使用用戶端憑證擴充進行機器對機器授權

夜間工作沒有用戶。它會以已簽署的用戶端
斷言證明自己的身分 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ，並使用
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

請參閱 [逐字稿 02](transcripts/02-client-credentials.md)。其中亦展示了
`notes-indexer`使用用戶端密碼進行驗證的第二個服務。

### 企業管理式授權

Alice 已透過公司的 IdP 登入 AI 代理程式，因此代理程式
持有她的 ID token。代理程式要求 IdP 將該 ID token 交換為
身分斷言 JWT 授權授予 (ID-JAG) ，並使用權杖交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。然後，代理程式會將
ID-JAG 連同 JWT 承載者授權授予送交 MCP 授權伺服器。Alice 不會看到
同意畫面，而 IdP 的政策會決定代理程式可以執行哪些操作。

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
最後一個請求會將 ID-JAG 直接傳送至 MCP 伺服器，並遭到拒絕。

## 查看每個權杖的發行者及受眾

### ID-JAG 交換中的發行者及受眾

三個權杖、兩個發行者、三個受眾。每個權杖只對
下一個環節有效。標籤是測試資料中的實際聲明值，而測試會
將它們與線上傳送的權杖作比較。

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

- 該 **ID token**'的受眾是 SSO 用戶端 (`notes-agent-sso`)。它證明
  Alice 已登入代理程式。它在其他地方都不能使用。
- 該 **ID-JAG**'的受眾是 MCP 授權伺服器的發行者。EMA
  規格指出，權杖交換的 `audience` "<strong>必須</strong> 是資源授權伺服器的發行者
  識別碼」，而 `resource`如有設定，則
  "<strong>必須</strong> 是 MCP 伺服器的資源識別碼」
  ([EMA 第 4 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 該 <strong>存取權杖</strong>'的受眾是 MCP 伺服器。授權伺服器
  "<strong>必須</strong>" 將其限制為「由 ID-JAG 中的 `resource` 聲明
  所識別的 MCP 伺服器」 (EMA 第 5.1 節).

MCP 伺服器只接受來自其自身授權伺服器的 `at+jwt` 權杖
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ，並以自身為
受眾。因此，即使 Alice 同時是兩者的主體，它也絕不會接受
ID-JAG。

### 用戶端憑證合約中的發行者及受眾

在 M2M 中，用戶端會發出自己的斷言，整個流程中都沒有用戶。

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

用戶端憑證擴充規定，斷言的 `iss` 及 `sub` 是
用戶端 ID，而其 `aud` 則是授權伺服器的發行者識別碼，「作為
唯一值」，而不是權杖端點 URL
([OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
測試資料會拒絕以權杖端點為對象的斷言，亦會
拒絕重播的斷言。

### 本實驗中的每個權杖

| 權杖 | 發行者 (`iss`) | 主體 (`sub`) | 受眾 (`aud`) | 代表誰行事 | 檢查方 |
| --- | --- | --- | --- | --- | --- |
| 用戶委派存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-desktop` | MCP 伺服器 A |
| 用戶端斷言 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 無人。它用來證明用戶端的身分。 | MCP 授權伺服器 |
| 用戶端憑證存取權杖 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服務本身 | MCP 伺服器 B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，以登入代理程式 | 代理程式 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，透過 `notes-agent` | MCP 授權伺服器 |
| EMA 存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-agent` | MCP 伺服器 A |

供伺服器 B 使用的權杖在伺服器 A 會被拒絕；同樣會被拒絕的還有受眾同時包含兩部
伺服器的權杖、來自租戶 2 的權杖、指向根發行者的權杖
`https://auth.example.com`，以及已過期的權杖。每個都會
`401 invalid_token`.

## 服務身分與用戶委派

兩種擴充都會略過瀏覽器，因此很容易混淆。兩者的分別在於
權杖代表誰。在這裡， `notes-indexer` 使用用戶端憑證，而
`notes-agent` 則使用 EMA，兩者都以同一部筆記伺服器為目標。

| 問題 | 用戶端憑證 (服務身分) | 企業管理式授權 (用戶委派) |
| --- | --- | --- |
| 擴充 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 由誰啟動 | 沒有用戶在場的排程工作 | Alice，透過她已登入的 AI 代理程式 |
| 誰為呼叫者作擔保 | 用戶端本身，使用密碼或已簽署的斷言 | 企業 IdP，使用關於 Alice 的 ID-JAG |
| MCP 授權伺服器上的授權授予 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 瀏覽器重新導向 | 無 | 無。代理程式從未造訪 MCP 授權伺服器的授權端點。 |
| 存取權杖 `sub` | `notes-indexer`，代表用戶端 | `00u-alice`，代表用戶 |
| 存取權杖 `client_id` | `notes-indexer` | `notes-agent` |
| 存取權杖 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由誰限制範圍 | 授權伺服器對該用戶端允許的範圍 (`notes:read`) | IdP 根據用戶所屬群組制定的政策，然後由授權伺服器處理 |
| `list_my_notes` (代表用戶行事) | 403 `user_delegation_required` | 200，代表 `00u-alice` |
| `index_stats` (服務工具) | 200，沒有使用者：服務以自身身分行事 | 200，代表 `00u-alice` |
| 刷新令牌 | 沒有。使用相同憑證要求新令牌。 | 沒有。從 IdP 取得新的 ID-JAG。 |

用戶端憑證令牌的 `sub` 等於 `client_id`。筆記伺服器
會將此視為「沒有使用者」，並拒絕代表使用者行事的工具。這是此實驗室伺服器的
政策，並非擴充功能的規則。伺服器會決定服務可以呼叫哪些
工具。切勿讓碰巧與使用者主體相符的用戶端 ID 以該使用者的身分行事；此實驗室的授權伺服器會拒絕
註冊這類用戶端。
註冊這類用戶端。

透過 EMA，政策的運作方式亦相同。Bob 屬於銷售部，因此 IdP 只向他提供
`notes:read` 。當 `create_note` 要求 `notes:write`時，代理程式會逐步提高權限，
IdP 仍只允許讀取，代理程式便會以
`403 insufficient_scope` 停止，而不會重試。

## 協商擴充功能，並在缺少時回退

擴充功能須選擇啟用：「擴充功能須選擇啟用，預設情況下永不啟用」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
雙方各自表明所支援的項目：

- 用戶端會在每個請求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出該擴充功能。
  逐字稿會在每個 `tools/call`.
- 對於 EMA，用戶端會在 MCP 授權伺服器的中繼資料中查找
  `urn:ietf:params:oauth:grant-profile:id-jag` 中的
  `authorization_grant_profiles_supported` (EMA 第 6 節)，以及 IdP 的
  中繼資料中的 `urn:ietf:params:oauth:token-type:id-jag` 中的
  `identity_chaining_requested_token_types_supported`.
- 對於用戶端憑證，授權伺服器會在 `client_credentials`
  中列出 `grant_types_supported`。MCP 伺服器亦可在
  其 `server/discover` 功能中宣告該擴充功能；擴充功能將其稱為可選，但
  建議使用。

當其中一方不支援某個擴充功能時，「支援該擴充功能的一方需要
回退至核心協定行為，或在該擴充功能為必要項目時，以
適當的錯誤拒絕請求」
([平穩降級](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
實驗室會測試這兩種結果：

| 情況 | 用戶端的處理方式 | 授權結果 |
| --- | --- | --- |
| 授權伺服器沒有宣告 ID-JAG 設定檔，而代理程式有回退方案 | 使用核心授權碼流程。從不呼叫 IdP。 | 相同的 `notes:read` 原本會要求的 |
| 相同，但代理程式要求使用 EMA | 引發 `ExtensionUnavailable` ，再傳送任何令牌請求之前 | 沒有 |
| 授權伺服器不支援 `client_credentials` | 引發 `ExtensionUnavailable`。不會傳送任何憑證。 | 沒有 |
| MCP 伺服器沒有宣告用戶端憑證擴充功能 | 仍可運作：由授權伺服器中繼資料決定 | `reports:read` 僅 |

回退絕不代表要求更多權限。回退用戶端會要求
MCP 伺服器指定的權限範圍，而非擴充功能可能允許的任何範圍。請參閱
[逐字稿 04](transcripts/04-extension-not-advertised.md).

## 尋找包含路徑的發行者中繼資料

租戶 1 的發行者包含路徑： `https://auth.example.com/tenant1`。有兩種
方式可將 `/.well-known/` 名稱放進這類 URL：

- <strong>插入路徑</strong> 會將 well-known 名稱放在主機與路徑之間。
- <strong>附加路徑</strong> 會在路徑後方加入 well-known 名稱。

對於包含路徑元件的發行者 URL，「用戶端 <strong>必須</strong> 按照以下優先次序
嘗試端點」
([授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 採用路徑插入方式的 OAuth 2.0 授權伺服器中繼資料：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 採用路徑插入方式的 OpenID Connect 探索：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 採用路徑附加方式的 OpenID Connect 探索：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

對於不包含路徑的發行者，例如 IdP，用戶端會先嘗試
`/.well-known/oauth-authorization-server` ，然後嘗試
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

測試配置可在這三個 URL 的任何一個提供租戶 1 的中繼資料。它亦會
在主機根路徑提供一份誘餌資料，當中列出的發行者為 `https://auth.example.com`
並提供一個 `notes:admin` 權限範圍。用戶端會在第一個 `200`處停止，絕不會
要求根 URL，並會拒絕任何其 `issuer` 並非與查找的發行者完全相同的文件。規格指出，若發行者不同，
則
用戶端 <strong>不得</strong> 使用該中繼資料」。MCP Python SDK 會建立相同的
清單，並由測試比較兩者。請參閱
[逐字稿 05](transcripts/05-pathful-issuer-discovery.md)，其中首兩個
URL 會傳回 `404`.

## 不要預期一定會有刷新令牌

這些 [刷新令牌規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 賦予用戶端許可，而非承諾。用戶端 "<strong>可以</strong> 在
`offline_access` 參數中加入 `scope` 」，前提是授權伺服器在
中列出該項目 `scopes_supported`，而且 "<strong>不得</strong> 假設會
發出；AS 保留酌情權」。MCP 伺服器 "<strong>不應</strong>" 在受保護資源中繼資料中列出
`offline_access` 。

租戶 1 列出 `offline_access` 及 `refresh_token` 授權類型，但在此
情境中不會發出刷新令牌。它會授予 `notes:read` ，並省略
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

用戶端不會以額外權限範圍重試，也不會傳送它沒有令牌可用的刷新
請求。存取令牌到期時，用戶端會重新授權，並且只使用第一次要求的權限範圍。請參閱
逐字稿 06
[逐字稿 06](transcripts/06-refresh-token-declined.md).

實驗室各處均適用兩項相關規則：

- 刷新絕不會擴大權限範圍。若刷新請求要求的權限範圍超出
  原始授權，便會收到 `invalid_scope`
  ([RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  刷新令牌不能轉用至另一個資源，而每個輪替後的刷新令牌只可使用一次。要取得更多權限範圍，一律需要再次詢問使用者。
  更多權限範圍一律代表要再次詢問使用者。
- EMA 存取令牌不附帶刷新令牌。授權伺服器「
  不應為 ID-JAG 傳回 Refresh Token」，而存取令牌到期時，用戶端會取得新的
  ID-JAG
  ([ID-JAG 第 4.4.3 節](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 檢查三種不同的發行者

「發行者」會在三項獨立檢查中出現，每項檢查都會阻止不同的
攻擊：

| 檢查項目 | 比較內容 | 比較對象 | 規則 | 不符時的處理方式 |
| --- | --- | --- | --- | --- |
| 中繼資料發行者 | `issuer` 中繼資料文件中的 | 建立 URL 時使用的發行者 | [RFC 8414 第 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用該中繼資料 |
| 授權回應發行者 | `iss` 重新導向回應中的 | 你將使用者導向的發行者 | [RFC 9207 第 2.4 節](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兌換授權碼，也不要顯示錯誤 |
| 存取令牌發行者 | `iss` 令牌中的聲明 | MCP 伺服器自身的授權伺服器 | [RFC 9068 第 4 節](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二項檢查可阻止混淆攻擊：惡意授權伺服器
誘騙你的應用程式將另一部伺服器的授權碼傳送給它。MCP 用戶端 "<strong>必須</strong>
在將授權碼傳送至任何令牌端點前，套用 RFC9207 第 2.4 節中的驗證」，
並以簡單字串比較方式進行比較，不會轉換大小寫或正規化尾隨斜線
。
([授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 在回應中 | 用戶端處理方式 |
| --- | --- | --- |
| `true` | 存在 | 與已記錄的發行者比較 |
| `true` | 不存在 | 拒絕回應 |
| `false` 或不存在 | 存在 | 與已記錄的發行者比較 |
| `false` 或不存在 | 不存在 | 繼續處理 |

實驗室的測試會針對 MCP Python SDK 的該表每一列執行
`validate_authorization_response_iss`，並確認不符時會在
用戶端傳送任何令牌請求前停止。
[MCP 安全性](../../02-Security/samples/cimd-dcr-auth/README.md) 中的 TypeScript 範例也有相同的
檢查，位於
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「發行者不符時，必須在令牌交換前停止」。

> [!WARNING]
> 令牌的主體無法告訴你由誰發出該令牌。ID-JAG 和存取令牌都與
> 有關 `00u-alice`。務必檢查 `iss`, `aud`及 `typ`
> 兩者，並且只信任你設定的發行者。

## 每個授權伺服器只註冊一次

支援所有選項的用戶端 "<strong>應</strong>" 依照以下次序註冊
([用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 該授權伺服器的預先註冊用戶端資訊。
2. 用戶端 ID 中繼資料文件 (CIMD)，前提是授權伺服器設定了
   `client_id_metadata_document_supported`.
3. 動態用戶端註冊 (DCR)；此方式已棄用，保留作
   向後相容之用。
4. 詢問使用者。

憑證屬於發出憑證的授權伺服器。用戶端
"<strong>必須</strong> 將憑證與發出憑證的特定授權伺服器
關聯，並以該授權伺服器的「 `issuer` 識別碼」作為索引，而且
"<strong>不得</strong> 重用另一個授權伺服器所發出的用戶端憑證」
(同一頁，「授權伺服器綁定」).

在 [逐字稿 07](transcripts/07-client-registration.md)中，筆記伺服器
由租戶 1 切換至租戶 2。三個桌面用戶端持有 `notes-desktop`,
由租戶 1 發出的憑證，因此沒有任何用戶端會將其傳送至租戶 2：

- CIMD 用戶端使用其 HTTPS 用戶端 ID；任何支援 CIMD 的授權
  伺服器均可使用此 ID。它從不呼叫註冊端點。
- 未提供 `application_type` 的 DCR 用戶端會遭拒絕，因為 OIDC
  將其視為 `web` ，而且 `web` 應用程式不能使用迴環重新導向 URI。DCR
  用戶端 "<strong>必須</strong> 指定適當的 `application_type`".
- 傳送 `application_type: "native"` 的 DCR 用戶端會成功，並將
  新的用戶端 ID 儲存在租戶 2 的發行者名下。

DCR 也不能建立服務身分。此
實驗室的授權伺服器只會註冊採用 `authorization_code` 及
`refresh_token` 授權類型的公開用戶端，而 CIMD 文件不能自行授予
`client_credentials`.

## 傳送伺服器可檢查的請求中繼資料

逐字稿中的每個 MCP 請求都會附帶 `Mcp-Method` 及 `Mcp-Name`
標頭，並與 JSON-RPC 內文一同傳送
([可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
測試配置中的 MCP 伺服器會檢查令牌，然後拒絕標頭與內文
不一致的請求，並傳回 HTTP `400` 及 JSON-RPC 錯誤 `-32020`，而且在
執行任何工具之前便會拒絕。
用戶端亦會在每個請求的 `_meta` 中傳送其協定版本及用戶端資訊，因為沒有工作階段會記住這些資料。
請求，因為沒有工作階段會記住這些資料。

## 執行實驗室

按照 [Python 解決方案](solution/python/README.md) 完成設定，然後執行
示範，位置為 `solution/python`:

```powershell
python -W error demo.py
```

示範會執行八個情境並輸出一份 JSON 報告。已提交的 HTTP
逐字稿會顯示線路上相同的請求：

| 逐字稿 | 要查看的內容 |
| --- | --- |
| [01 使用者委派](transcripts/01-user-delegation.md) | PKCE， `resource`, `iss` 重新導向時的內容，以及逐步提升至 `notes:read notes:write` |
| [02 用戶端憑證](transcripts/02-client-credentials.md) | 用戶端聲明， `sub` 等於 `client_id`, `403 user_delegation_required` |
| [03 企業管理授權](transcripts/03-enterprise-managed-authorization.md) | 令牌交換 `audience`、JWT bearer 授權類型，以及 MCP 伺服器拒絕 ID-JAG |
| [04 未宣告擴充功能](transcripts/04-extension-not-advertised.md) | 不向 IdP 發出請求，回退至授權碼流程 |
| [05 含路徑的發行者探索](transcripts/05-pathful-issuer-discovery.md) | 兩個 `404` 回應，然後在第三個 URL 取得中繼資料 |
| [06 刷新權杖遭拒](transcripts/06-refresh-token-declined.md) | `offline_access` 已要求， `notes:read` 已授予的範圍重新授權 |
| [07 客戶端註冊](transcripts/07-client-registration.md) | CIMD、一次遭拒的 DCR 請求，然後 `application_type` `native` |

### 預期輸出

此處的報告經過刪節：省略了部分鍵，而所顯示的每個值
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

在 `solution/python`中執行：

```powershell
python -W error -m pytest -q
```

預期有 33 項測試通過。每項測試最後都會執行審計，讀取請求
日誌、驗證每個已發出或已接受的權杖，並將其與
從設定中取得的限制核對：每個 MCP 伺服器定義的範圍、每項
服務的限額，以及每個群組的 IdP 政策。刷新權杖亦會根據
其所屬的授權進行核對。因此，沒有任何測試能在某個流程暗中
擴大存取權限的情況下通過；另有一項元測試證明審計能偵測每種擴大權限的情況。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換示意圖中的簽發者與受眾，均與真實權杖相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 客戶端憑證合約示意圖中的簽發者與受眾，均與真實權杖相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 服務身分與使用者委派表格符合測試資料 | `test_c2_service_identity_versus_user_delegation_table` |
| 只使用本機中繼資料，並停用通訊端 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 含路徑的簽發者：依 SEP-2351 順序先插入，再附加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 授權伺服器拒絕刷新權杖，而客戶端以相同範圍重新授權 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 使用 PKCE 的使用者委派及 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 三個不同的受眾，而 MCP 伺服器絕不接受 ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 拒絕受眾錯誤的權杖 | `test_wrong_audience_token_rejected` |
| 未公布 EMA 時的後備處理 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 不支援客戶端憑證 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 不相符的情況會在提出權杖請求前遭拒 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 三項簽發者檢查各不相同 | `test_three_issuer_checks_are_distinct` |
| 刷新權杖絕不會擴大範圍 | `test_refresh_never_broadens_scope` |
| EMA 會以新的 ID-JAG 續期，而不是使用刷新權杖 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 授權伺服器會拒絕無效的 ID-JAG：錯誤的 `aud`, `resource`, `client_id`, `typ`、簽署金鑰錯誤、已過期、沒有主體，或範圍超出 ID-JAG 所授權的範圍 | `test_as_rejects_id_jag_claim_violations` |
| IdP 會在權杖交換時套用群組政策與受眾規則 | `test_idp_enforces_policy_on_token_exchange` |
| 客戶端憑證不會超出各服務的限額 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 兩個權杖端點在收到多種客戶端驗證方法時，均會以 HTTP 400 拒絕請求 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 及 `Mcp-Name` 必須與本文內容相符 | `test_mcp_request_headers_must_match_body` |
| 以簽發者為鍵的憑證 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 註冊順序、CIMD 及 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 提供者可搭配測試資料運作 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 審計能偵測權限擴大 | `test_audit_detects_each_kind_of_broadening` |
| 逐字稿與此 README 符合測試資料 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

此 [TypeScript 移植版本](solution/typescript/README.md) 會使用
相同的審計執行測試。在 `solution/typescript`中執行 `npm ci`, `npm run build`，以及
`npm test`。這些測試涵蓋三個受眾、受眾錯誤時的拒絕、
後備處理及其正常失敗情況、RFC 9207 `iss` 不相符的情況、遭拒的
刷新權杖、含路徑的探索，以及以簽發者為鍵的憑證。

## 使用真實租戶試用

如要在真實身分識別提供者上重現此實驗，請先檢查其已發布的
中繼資料。查看 `authorization_grant_profiles_supported` MCP 上的
授權伺服器，以及 IdP 上的 `identity_chaining_requested_token_types_supported`
。若缺少其中任何一項，表示該提供者不支援 EMA，您的
客戶端應如逐字稿 04 所示，改用後備處理。然後將解碼後的權杖與
中表格核對 [實驗中的每個權杖](#every-token-in-the-lab).

> [!NOTE]
> 本實驗尚未在 Microsoft Entra ID、Okta 或任何其他
> 託管 IdP 上執行。個別提供者是否會發出 ID-JAG，以及會包含哪些聲明，
> <strong>尚未核實</strong> 。 [Entra ID 課程](../mcp-security-entra/README.md)
> 展示了使用真實租戶設定並正常運作的使用者委派。

## 本實驗未驗證的內容

以下內容不在測試執行範圍內，且每項均標示為 <strong>尚未核實</strong>:

- 真實身分識別提供者的行為，包括 Microsoft Entra ID 和 Okta。
- 真實網絡連線和 TLS。所有請求均為進程內函數呼叫。
- TypeScript 移植版本未重現的 Python 實驗部分，例如
  SDK 提供者測試，以及 CIMD 和 DCR 註冊。README 列出了這些項目。
- 此 README 的 Markdown lint 檢查及 Mermaid 圖表呈現。
- 完整的 MCP 伺服器相容性。測試用伺服器只會回應 `tools/call` 。
  其 capabilities 物件與 `server/discover` 結果所帶的內容相同，
  但它不會提供 `server/discover` 方法。
- 以 SAML 斷言或 IdP 刷新權杖作為權杖交換主體。
- 正式環境的金鑰管理。測試資料會在啟動時產生一次性金鑰。

## 與其他課程的關係

- [MCP 安全性](../../02-Security/README.md) 介紹 MCP 的 OAuth，並提供
  TypeScript CIMD 和 DCR 範例。
- [Entra ID](../mcp-security-entra/README.md) 會發出一般的 Entra 存取
  權杖以供使用者委派使用，但不會展示 ID-JAG 交換。
- [OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會執行 Spring 授權
  伺服器，並使用 `client_credentials`。該示範早於客戶端憑證
  擴充功能的合約，例如客戶端斷言受眾。

## 來源出處

於 2026-12-03 根據以下已發布頁面核對。兩項授權
擴充功能均列為 <strong>穩定</strong> ，載於
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview).

### 規範性來源

| 主題 | 來源 | 狀態 |
| --- | --- | --- |
| EMA：權杖交換 `audience` 及 `resource` (必須)、存取權杖受眾 (必須)、透過以下方式探索 `authorization_grant_profiles_supported` | [EMA 概覽](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 規範 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第 4、5.1、6 節 | SEP-990，穩定 |
| ID-JAG 格式， `typ` `oauth-id-jag+jwt`，不應使用刷新權杖 (不應)、IdP 中繼資料 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第 4.4.1、4.4.3、7 節 | IETF Internet-Draft |
| 客戶端憑證：斷言 `iss`, `sub`，以及 `aud` (僅限簽發者)、客戶端在 `_meta`中的能力、可選的伺服器公告 | [OAuth 客戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [規範 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046，穩定 |
| 擴充功能須選擇啟用；不支援時應改用後備處理或拒絕 | [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 目前 |
| 含路徑簽發者的探索順序 (必須)、中繼資料中的簽發者必須完全相符 (必須) | [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351，2026-07-28 |
| `offline_access` (可以)、不可假設存在刷新權杖 (絕不可)、不應出現在資源中繼資料中 (不應) | [刷新權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207，2026-07-28 |
| 逐步提升權限請求範圍的聯集 | [逐步提升權限授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350，2026-07-28 |
| 授權回應 `iss` 驗證 (必須)、不可正規化 (絕不可) | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 註冊順序 (應), `application_type` (必須)、以簽發者為鍵的憑證 (必須) | [客戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCR 已棄用 |
| 刷新權杖不可擴大範圍 | [RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 中繼資料 URL 與簽發者相符 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第 3.1 和 3.3 節 | RFC |
| 存取權杖 `typ` `at+jwt` 及 `iss` 及 `aud` 檢查 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第 4 節 | RFC |
| 權杖交換、JWT bearer grant 和客戶端斷言、PKCE、資源指示器、受保護資源中繼資料 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 實驗做法，並非規範

- 此處的 `user_delegation_required` 錯誤，以及服務權杖不可
  呼叫使用者工具，均屬於本實驗的伺服器政策。
- IdP 的群組政策、各服務的範圍限額，以及
  授權伺服器選擇捨棄 `offline_access` 的設定，均為測試資料設定。
- 刷新權杖遭拒後，以相同範圍重新授權是一種安全
  做法，符合上述「絕不可」規定。規範並未
  規定客戶端接下來應採取甚麼行動。
- 拒絕與使用者主體相符的客戶端 ID、拒絕重播的
  斷言，以及將斷言有效期限制為 300 秒，均屬於加固安全性的
  選擇。
- `X-Fixture-User` 用來代替瀏覽器工作階段。真實的授權伺服器
  會使用 Cookie 和登入頁面。

返回 [進階主題](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->