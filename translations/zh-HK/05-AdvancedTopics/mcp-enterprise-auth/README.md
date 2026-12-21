# 誰發行了這個權杖？它是發給誰的？

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每個存取權杖都回答兩個問題：誰發行了它，以及它是發給誰的。在
這個實驗中，你會並排使用三種方式，透過本機測試資料
取得 MCP 伺服器的權杖，然後讀取每個權杖的發行者 (`iss`)、主體
(`sub`)和受眾 (`aud`)，並觀察伺服器拒絕那些
其中一個問題答錯的權杖。

想像一幢辦公大樓。 <strong>訪客證</strong> 代表使用者委派：接待處在訪客登入後，
會為一位訪客、一層樓 **送貨
車證** 代表用戶端憑證：它讓一輛車進入，但車上沒有任何人，
因此它不能打開任何人的辦公室。由總 <strong>部發出的員工證</strong> 就是企業
管理式授權 (EMA)：總部為這名員工作擔保，而本地接待處會把那封信換成樓層通行證。沒有人
會直接用總部的信件開門。
。

本實驗涵蓋兩項 Stable 授權擴充、一項用戶端尋找中繼資料方式的變更，
以及防止權杖遭濫用的檢查：

- [企業管理式授權](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`，SEP-990，Stable)
- [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`，SEP-1046，Stable)
- [適用於含路徑發行者的授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  （發行者含路徑） (SEP-2351)
- [授權伺服器可能拒絕發出的重新整理權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  （授權伺服器可拒絕發出） (SEP-2207)
- 授權回應發行者檢查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及按發行者
  分別保存的用戶端憑證

> [!IMPORTANT]
> 這裏所有內容都是教學用測試資料。身分提供者、授權
> 伺服器和 MCP 伺服器都是 Python 物件，會使用一次性
> ES256 金鑰和固定時鐘簽署權杖。請求不會離開程序。不要把這些
> 測試資料用於正式環境。請改用你的身分提供者和 MCP SDK。

## 學習目標

- 畫出三種流程：使用授權碼和 PKCE 的使用者委派、
  機器對機器 (M2M) 用戶端憑證擴充，以及 EMA
  把身分斷言交換成存取權杖。
- 說出每種流程中每個權杖的發行者、主體和受眾，並
  解釋為何 ID 權杖、ID-JAG 和存取權杖的受眾
  各不相同。
- 比較服務身分，以及透過企業
  身分提供者 (IdP).
- 委派的使用者；識別授權伺服器沒有公布某項擴充時的情況，並
  退回核心流程或妥善失敗。
- 按 MCP 要求的次序，為含路徑的發行者建立中繼資料網址。
- 處理拒絕發出重新整理權杖的授權伺服器，
  而不要求更多存取權。
- 分辨三種發行者檢查：中繼資料發行者、授權回應
  發行者，以及存取權杖發行者。
- 按授權伺服器發行者保存用戶端憑證，並依
  建議次序註冊。

## 先備條件

閱讀 [MCP 安全性](../../02-Security/README.md)中的 OAuth 章節。
[Entra ID 課程](../mcp-security-entra/README.md) 和
[OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會展示真實的租戶和 Spring
授權伺服器。本實驗兩者皆不需要。

| 語言 | 執行環境 | 固定版本 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 無；TypeScript `6.0.3` 用於建置 | [TypeScript 解答](solution/typescript/README.md) |
| HTTP | 任何 Markdown 檢視器 | 無 | [逐字稿](#run-the-lab) |

無需雲端資源、帳戶或網絡存取。TypeScript
移植版本會使用相同的本機發行者執行核心合約測試。它不會重複
所有 Python 測試；請參閱其 README。

預留 60 至 90 分鐘。

## 認識各方

| 參與方 | 識別碼 | 角色 |
| --- | --- | --- |
| 企業 IdP | `https://idp.example.com` | 為使用者登入，並發出 ID 權杖和 ID-JAG |
| MCP 授權伺服器，租戶 1 | `https://auth.example.com/tenant1` | 為兩部 MCP 伺服器發出存取權杖。其發行者含有路徑。 |
| MCP 授權伺服器，租戶 2 | `https://auth.example.com/tenant2` | 只會在筆記伺服器遷移時使用 |
| MCP 伺服器 A | `https://mcp.example.com/notes` | 筆記工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 伺服器 B | `https://mcp.example.com/reports` | 報告工具： `nightly_summary` |
| 使用者 | `00u-alice` (財務), `00u-bob` (銷售) | 企業政策允許財務部門讀取及寫入，銷售部門只可讀取 |

用戶端包括 `notes-desktop` (使用者登入的桌面應用程式),
`notes-agent` (由企業 IdP 擔保的 AI 代理程式)，以及兩個服務
它們沒有使用者： `notes-indexer` 和 `nightly-report-bot`.

## 取得存取權杖的三種方式

### 使用授權碼和 PKCE 的使用者委派

這是 MCP 核心流程。Alice 使用桌面應用程式。應用程式會將她的瀏覽器
導向 MCP 授權伺服器，並附上 PKCE 挑戰
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 和 `resource`
參數 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用來指定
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
[逐步提升流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
並要求先前要求的範圍與挑戰
指定的範圍之聯集 (SEP-2350)。請參閱 [逐字稿 01](transcripts/01-user-delegation.md).

### 使用用戶端憑證擴充進行機器對機器授權

夜間工作沒有使用者。它會使用已簽署的用戶端
斷言 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ，並使用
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

請參閱 [逐字稿 02](transcripts/02-client-credentials.md)。其中亦展示
`notes-indexer`，另一個使用用戶端密碼驗證的服務。

### 企業管理式授權

Alice 已透過公司的 IdP 登入 AI 代理程式，因此該代理程式
持有她的 ID 權杖。代理程式要求 IdP 把該 ID 權杖交換成
身分斷言 JWT 授權授予 (ID-JAG) ，使用權杖交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。然後，它會把
ID-JAG 連同 JWT 持有人授權類型提交給 MCP 授權伺服器。Alice 不會看到
同意畫面，而 IdP 的政策會決定代理程式可以做甚麼。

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
最後一個請求會把 ID-JAG 直接傳給 MCP 伺服器，伺服器會拒絕它。

## 讀取每個權杖的發行者和受眾

### ID-JAG 交換中的發行者和受眾

三個權杖、兩個發行者、三個受眾。每個權杖只在
下一個環節有效。標籤是測試資料中的實際宣告值，而測試會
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

- 這個 **ID 權杖**'的受眾是 SSO 用戶端 (`notes-agent-sso`)。它證明
  Alice 已登入代理程式。它在其他地方都沒有用。
- 這個 **ID-JAG**'的受眾是 MCP 授權伺服器的發行者。EMA
  規格指出，權杖交換的 `audience` "**MUST** 是資源授權伺服器的
  識別碼，而 `resource`（如有設定）
  "**MUST** 是 MCP 伺服器的資源識別碼」
  ([EMA 第 4 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 這個 <strong>存取權杖</strong>'的受眾是 MCP 伺服器。授權伺服器
  "**MUST**" 將權杖「限制為 ID-JAG 中 `resource` 宣告
  所識別的 MCP 伺服器」 (EMA 第 5.1 節).

MCP 伺服器只接受來自其本身授權伺服器的 `at+jwt` 權杖
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ，而且受眾必須是伺服器本身。這就是為甚麼它永遠不會接受
ID-JAG，即使 Alice 同時是兩者的主體。
。

### 用戶端憑證合約中的發行者和受眾

在 M2M 中，用戶端會發出自己的斷言，整個流程都沒有使用者。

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

用戶端憑證擴充指出，斷言的 `iss` 和 `sub` 分別是
用戶端 ID，而其 `aud` 是授權伺服器的發行者識別碼，並且「
是唯一值」，而非權杖端點網址
([OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
測試資料會拒絕以權杖端點為目標的斷言，亦會
拒絕重播的斷言。

### 實驗中的每個權杖

| 權杖 | 發行者 (`iss`) | 主體 (`sub`) | 受眾 (`aud`) | 代表誰行事 | 由誰檢查 |
| --- | --- | --- | --- | --- | --- |
| 使用者委派存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-desktop` | MCP 伺服器 A |
| 用戶端斷言 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 無人。它用來證明用戶端的身分。 | MCP 授權伺服器 |
| 用戶端憑證存取權杖 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服務本身 | MCP 伺服器 B |
| ID 權杖 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，登入代理程式 | 代理程式 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，透過 `notes-agent` | MCP 授權伺服器 |
| EMA 存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-agent` | MCP 伺服器 A |

發給伺服器 B 的權杖會在伺服器 A 遭拒絕，同樣遭拒的還有受眾同時包含兩部
伺服器的權杖、來自租戶 2 的權杖、指定根發行者的權杖
`https://auth.example.com`，以及已過期的權杖。每個都會得到
`401 invalid_token`.

## 服務身分與使用者委派

兩種擴充都略過瀏覽器，因此很容易混淆。分別之處在於
權杖代表誰。此處， `notes-indexer` 使用用戶端憑證，而
`notes-agent` 則使用 EMA 存取同一部筆記伺服器。

| 問題 | 用戶端憑證 (服務身分) | 企業管理式授權 (使用者委派) |
| --- | --- | --- |
| 擴充 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 由誰發起 | 排程工作，沒有使用者參與 | Alice，透過她已登入的 AI 代理程式 |
| 由誰為呼叫者作擔保 | 用戶端本身，使用密碼或已簽署的斷言 | 企業 IdP，使用關於 Alice 的 ID-JAG |
| MCP 授權伺服器上的授權類型 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 瀏覽器重新導向 | 無 | 無。代理程式不會前往 MCP 授權伺服器的授權端點。 |
| 存取權杖 `sub` | `notes-indexer`，代表用戶端 | `00u-alice`，代表使用者 |
| 存取權杖 `client_id` | `notes-indexer` | `notes-agent` |
| 存取權杖 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由誰限制範圍 | 授權伺服器為該用戶端設定的許可範圍 (`notes:read`) | IdP 按使用者群組設定的政策，然後由授權伺服器執行 |
| `list_my_notes` (代表使用者行事) | 403 `user_delegation_required` | 200，代表 `00u-alice` |
| `index_stats` (服務工具) | 200，沒有使用者：服務以自身身份行事 | 200，代表 `00u-alice` |
| 重新整理權杖 | 沒有。使用相同憑證要求新權杖。 | 沒有。向 IdP 取得新的 ID-JAG。 |

用戶端憑證權杖的 `sub` 等於 `client_id`。筆記伺服器
會將此視為「沒有使用者」，並拒絕代表使用者行事的工具。這是伺服器
在此實驗中的政策，並非擴充功能的規則。你的伺服器會決定服務可呼叫哪些
工具。切勿讓剛好與使用者主體相符的用戶端 ID 以該使用者身份行事；此實驗中的授權伺服器會拒絕
註冊這類用戶端。
註冊這類用戶端。

透過 EMA，政策的運作方式相同。Bob 在銷售部，因此 IdP 只會給他
`notes:read` 唯讀權限。當 `create_note` 要求 `notes:write`時，代理程式會再
提升權限，IdP 仍然只允許讀取，而代理程式會以
`403 insufficient_scope` 停止，而不是重試。

## 協商擴充功能，並在缺少時回退

擴充功能須選擇啟用：「擴充功能須選擇啟用，預設永不啟用」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
雙方各自說明支援的功能：

- 用戶端會在每個請求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出該擴充功能。
  對話記錄顯示該項目出現在每個 `tools/call`.
- 對於 EMA，用戶端會檢查 MCP 授權伺服器的中繼資料，查看是否有
  `urn:ietf:params:oauth:grant-profile:id-jag` 於
  `authorization_grant_profiles_supported` (EMA 第 6 節)，以及 IdP 的
  中繼資料是否有 `urn:ietf:params:oauth:token-type:id-jag` 於
  `identity_chaining_requested_token_types_supported`.
- 對於用戶端憑證，授權伺服器會在 `client_credentials`
  中列出 `grant_types_supported`。MCP 伺服器也可在
  功能中 `server/discover` 宣告此擴充功能；擴充功能稱其為可選，但
  建議使用。

當其中一方不支援擴充功能時，「支援的一方需要
回退至核心協定行為，或在擴充功能屬必要時以
適當錯誤拒絕請求」
([平順降級](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
實驗會測試兩種結果：

| 情況 | 用戶端的處理方式 | 存取權限 |
| --- | --- | --- |
| 授權伺服器沒有宣告 ID-JAG 設定檔，而代理程式有回退方案 | 使用核心授權碼流程。它不會呼叫 IdP。 | 相同的 `notes:read` 原本會要求的 |
| 情況相同，但代理程式要求 EMA | 會在傳送任何權杖請求前 `ExtensionUnavailable` 引發錯誤 | 無 |
| 授權伺服器不支援 `client_credentials` | 會引發 `ExtensionUnavailable`錯誤。不會傳送憑證。 | 無 |
| MCP 伺服器沒有宣告用戶端憑證擴充功能 | 仍然可用：由授權伺服器中繼資料決定 | `reports:read` 僅限 |

回退絕不代表要求更多權限。回退用戶端會要求 MCP 伺服器指定的
範圍，而非擴充功能可能允許的任何範圍。請參閱
[對話記錄 04](transcripts/04-extension-not-advertised.md).

## 探索有路徑的簽發者中繼資料

租戶 1 的簽發者有路徑： `https://auth.example.com/tenant1`。有兩種
方式可將 `/.well-known/` 名稱放進這類 URL：

- <strong>插入路徑</strong> 會將知名名稱放在主機與路徑之間。
- <strong>附加路徑</strong> 會將知名名稱加在路徑之後。

對於含有路徑元件的簽發者 URL，「用戶端 <strong>必須</strong> 按照以下
優先次序嘗試端點」
([授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 採用路徑插入的 OAuth 2.0 授權伺服器中繼資料：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 採用路徑插入的 OpenID Connect 探索：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 採用路徑附加的 OpenID Connect 探索：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

對於沒有路徑的簽發者，例如 IdP，用戶端會先嘗試
`/.well-known/oauth-authorization-server` 然後再嘗試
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

測試裝置可在三個 URL 中的任何一個提供租戶 1 的中繼資料。它亦會
在主機根目錄提供一份誘餌資料，其簽發者為 `https://auth.example.com`
並提供 `notes:admin` 範圍。用戶端會在第一個 `200`處停止，絕不會
要求根 URL，並會拒絕任何 `issuer` 並非完全符合
所查詢簽發者的文件。規範指出，若簽發者不同，
「用戶端 <strong>不得</strong> 使用該中繼資料」。MCP Python SDK 會建立相同的
清單，並有測試比較兩者。請參閱
[對話記錄 05](transcripts/05-pathful-issuer-discovery.md)，當中首兩個
URL 會傳回 `404`.

## 不要假設一定有重新整理權杖

這些 [重新整理權杖規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 賦予用戶端權限，而非作出保證。用戶端 "<strong>可以</strong> 將
`offline_access` 加入 `scope` 參數」，前提是授權伺服器在
中列出該項目；而且它 `scopes_supported`於 "<strong>不得</strong> 假設會獲發
權杖；AS 保留酌情權」。MCP 伺服器 "<strong>不應</strong>" 在受保護資源中繼資料中列出
`offline_access` 。

租戶 1 列出 `offline_access` 及 `refresh_token` 授權類型，但在此
情境中，它選擇不發出權杖。它會核發 `notes:read` 並捨棄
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

用戶端不會以額外範圍重試，也不會傳送它沒有權杖的重新整理
請求。存取權杖到期時，它會再次授權，
並且只使用首次要求的範圍。請參閱
[對話記錄 06](transcripts/06-refresh-token-declined.md).

以下兩項相關規則適用於實驗中的所有情況：

- 重新整理永不會擴大範圍。若重新整理請求要求超出
  原始授權範圍的內容，便會遭到拒絕 `invalid_scope`
  ([RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  重新整理權杖不能移至另一資源，而每個輪替後的重新整理權杖
  只能使用一次。要取得更多範圍，必須再次詢問使用者。
- EMA 存取權杖不會附帶重新整理權杖。授權伺服器
  「不應為 ID-JAG 傳回 Refresh Token」，存取權杖到期時，用戶端會取得新的
  ID-JAG
  ([ID-JAG 第 4.4.3 節](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 檢查三種不同的簽發者

「簽發者」會在三項獨立檢查中出現，每項檢查都能阻止不同的
攻擊：

| 檢查 | 比較 | 依據 | 規則 | 不符時的處理 |
| --- | --- | --- | --- | --- |
| 中繼資料簽發者 | `issuer` 中繼資料文件中的 | 用來建構 URL 的簽發者 | [RFC 8414 第 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用該中繼資料 |
| 授權回應簽發者 | `iss` 重新導向返回應用程式時的 | 你將使用者送往的簽發者 | [RFC 9207 第 2.4 節](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兌換授權碼，也不要顯示錯誤 |
| 存取權杖簽發者 | `iss` 權杖中的宣告 | MCP 伺服器本身的授權伺服器 | [RFC 9068 第 4 節](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二項檢查可阻止混淆攻擊：惡意授權伺服器會
誘騙你的應用程式將另一伺服器的授權碼傳給它。MCP 用戶端 "<strong>必須</strong>
在將授權碼
傳送至任何權杖端點前，套用 RFC9207 第 2.4 節的驗證」，並以簡單字串比較
方式進行比較，不轉換大小寫，也不正規化結尾斜線
([授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 回應中的 | 用戶端處理方式 |
| --- | --- | --- |
| `true` | 存在 | 與已記錄的簽發者比較 |
| `true` | 缺失 | 拒絕回應 |
| `false` 存在或缺失 | 存在 | 與已記錄的簽發者比較 |
| `false` 存在或缺失 | 缺失 | 繼續處理 |

實驗會使用 MCP Python SDK 的
`validate_authorization_response_iss`，針對該表格的每一列執行測試，並檢查不符時會否停止
用戶端在任何權杖請求前。
[MCP 安全性](../../02-Security/samples/cimd-dcr-auth/README.md) 亦有相同的
檢查，位於
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「簽發者不符時，必須在交換權杖前停止」。

> [!WARNING]
> 權杖的主體不會告訴你由誰簽發。ID-JAG 和存取權杖都與
> 相關。務必檢查 `00u-alice`主體 `iss`, `aud`及簽發者 `typ`
> ，並只信任你設定的簽發者。

## 每個授權伺服器只註冊一次

支援所有選項的用戶端 "<strong>應</strong>" 按以下次序註冊
([用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 該授權伺服器的預先註冊用戶端資訊。
2. 用戶端 ID 中繼資料文件 (CIMD)，前提是授權伺服器有設定
   `client_id_metadata_document_supported`.
3. 動態用戶端註冊 (DCR)；此功能已棄用，保留作
   向後相容之用。
4. 詢問使用者。

憑證屬於簽發該憑證的授權伺服器。用戶端
"<strong>必須</strong> 將憑證與簽發該憑證的特定授權伺服器
關聯，以該授權伺服器的 `issuer` 識別碼作為索引」，而且
"<strong>不得</strong> 重用其他授權伺服器的用戶端憑證」
(同一頁，「授權伺服器綁定」).

在 [對話記錄 07](transcripts/07-client-registration.md)中，筆記伺服器
由租戶 1 切換至租戶 2。三個桌面用戶端持有 `notes-desktop`,
由租戶 1 簽發的憑證，因此沒有一個會將憑證傳送至租戶 2：

- CIMD 用戶端使用其 HTTPS 用戶端 ID；任何支援 CIMD 的授權
  伺服器都可使用此 ID。它不會呼叫註冊端點。
- 省略 `application_type` 的 DCR 用戶端會遭拒，因為 OIDC
  會將它視為 `web` ，而 `web` 應用程式不能使用迴路傳送重新導向 URI。DCR
  用戶端 "<strong>必須</strong> 指定合適的 `application_type`".
- 傳送 `application_type: "native"` 的 DCR 用戶端會成功，並會將
  新的用戶端 ID 儲存在租戶 2 的簽發者之下。

DCR 也不能建立服務身份。此
實驗中的授權伺服器只會註冊帶有 `authorization_code` 及
`refresh_token` 授權類型的公開用戶端，而 CIMD 文件不能自行授予
`client_credentials`.

## 傳送伺服器可檢查的請求中繼資料

對話記錄中的每個 MCP 請求都會附帶 `Mcp-Method` 及 `Mcp-Name`
標頭，並與 JSON-RPC 主體一同傳送
([可串流 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
測試裝置中的 MCP 伺服器會先檢查權杖，然後拒絕標頭與主體
不一致的請求，並回傳 HTTP `400` 及 JSON-RPC 錯誤 `-32020`，之後才會
執行任何工具。
用戶端亦會在每個 `_meta` 請求中傳送其協定版本和用戶端資訊
，因為沒有任何工作階段會記住這些資料。

## 執行實驗

按照 [Python 解決方案](solution/python/README.md) 設定，然後執行
示範程式，位置在 `solution/python`:

```powershell
python -W error demo.py
```

示範程式會執行八個情境，並輸出一份 JSON 報告。已提交的 HTTP
對話記錄會顯示線上傳送的相同請求：

| 對話記錄 | 要留意的內容 |
| --- | --- |
| [01 使用者委派](transcripts/01-user-delegation.md) | PKCE、 `resource`, `iss` 重新導向中的內容，以及逐步提升權限至 `notes:read notes:write` |
| [02 用戶端憑證](transcripts/02-client-credentials.md) | 用戶端聲明、 `sub` 等於 `client_id`, `403 user_delegation_required` |
| [03 企業管理授權](transcripts/03-enterprise-managed-authorization.md) | 權杖交換 `audience`、JWT bearer 授權類型、MCP 伺服器拒絕 ID-JAG |
| [04 未宣告擴充功能](transcripts/04-extension-not-advertised.md) | 沒有 IdP 請求，回退至授權碼流程 |
| [05 有路徑的簽發者探索](transcripts/05-pathful-issuer-discovery.md) | 兩個 `404` 回應，然後在第三個 URL 取得中繼資料 |
| [Refresh token 被拒絕](transcripts/06-refresh-token-declined.md) | `offline_access` 要求， `notes:read` 已授權，重新授權 |
| [用戶端註冊](transcripts/07-client-registration.md) | CIMD，然後是遭拒絕的 DCR 請求 `application_type` `native` |

### 預期輸出

此處省略了報告的部分內容：省略了一些鍵，而每個顯示的值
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

預期有 33 個測試通過。每個測試結束時都會執行稽核，讀取請求
記錄，驗證每個已發出或已接受的權杖，並根據以下配置限制進行檢查：
每個 MCP 伺服器定義的範圍、每項服務的配額，以及每個群組的 IdP 政策。刷新也會根據
其所源自的授權進行檢查。因此，沒有任何測試會在某個流程暗中
擴大存取權時仍然通過，而一項元測試則證明稽核能偵測每種擴大存取權的情況。
準則

| 測試 | ID-JAG 交換圖中的發行者和受眾與真實權杖相符 |
| --- | --- |
| 用戶端憑證合約圖中的發行者和受眾與真實權杖相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 服務身分與用戶委派對照表與測試夾具相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 僅使用本機中繼資料，並停用通訊端 | `test_c2_service_identity_versus_user_delegation_table` |
| 含路徑的發行者：依 SEP-2351 順序先插入，再附加 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 授權伺服器拒絕刷新權杖，而用戶端以相同範圍重新授權 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 使用 PKCE 的用戶委派，以及 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 三個不同的受眾，而且 MCP 伺服器絕不接受 ID-JAG `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 拒絕受眾錯誤的權杖 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 未宣告 EMA 時的後備方式 | `test_wrong_audience_token_rejected` |
| 不支援用戶端憑證 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| RFC 9207 | `test_client_credentials_not_supported_fails_cleanly` |
| 在提出權杖請求前拒絕不相符的情況 `iss` 三項發行者檢查各不相同 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 刷新絕不會擴大範圍 | `test_three_issuer_checks_are_distinct` |
| EMA 使用新的 ID-JAG 續期，而非刷新權杖 | `test_refresh_never_broadens_scope` |
| 授權伺服器會拒絕不正確的 ID-JAG：錯誤的 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 、或簽署金鑰、已過期、沒有主體，或範圍超出 ID-JAG `aud`, `resource`, `client_id`, `typ`IdP 在權杖交換時套用群組政策和受眾規則 | `test_as_rejects_id_jag_claim_violations` |
| 用戶端憑證不會超出每項服務的配額 | `test_idp_enforces_policy_on_token_exchange` |
| 兩個權杖端點在收到多種用戶端驗證方法時都會以 HTTP 400 拒絕 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 和 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 必須符合本文 `Mcp-Name` 以發行者為鍵的憑證 | `test_mcp_request_headers_must_match_body` |
| 註冊順序、CIMD 和 DCR | `test_credentials_keyed_by_issuer_after_server_moves` |
| MCP Python SDK 提供者可配合測試夾具運作 `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| 稽核會偵測擴大存取權 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 逐字稿和此 README 與測試夾具相符 | `test_audit_detects_each_kind_of_broadening` |
| 此 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

TypeScript 移植版 [會使用](solution/typescript/README.md) 相同的稽核來執行測試。從
執行 `solution/typescript`，以及 `npm ci`, `npm run build`。涵蓋三個受眾、受眾錯誤時的拒絕、
`npm test`後備方式及其正常失敗情況、RFC 9207
不相符、遭拒絕的 `iss` 刷新權杖、含路徑的探索，以及以發行者為鍵的憑證。
使用真實租戶試用

## 若要使用真實身分識別提供者重做實驗，請先查看其已發佈的

中繼資料。請留意 MCP 上的
，以及 IdP 上的 `authorization_grant_profiles_supported` 授權伺服器
。若缺少任何一項，表示該提供者不支援 EMA，而你的 `identity_chaining_requested_token_types_supported`
用戶端應如逐字稿 04 所示改用後備方式。然後將解碼後的權杖
與
中的表格比較 [實驗中的每個權杖](#every-token-in-the-lab).

> [!NOTE]
> 此實驗尚未使用 Microsoft Entra ID、Okta 或任何其他
> 託管 IdP 執行。此處
> <strong>未經驗證</strong> 特定提供者是否會發出 ID-JAG，以及會包含哪些宣告。 [Entra ID 課程](../mcp-security-entra/README.md)
> 展示了使用真實租戶設定可運作的用戶委派。

## 此實驗未驗證的內容

這些項目不在測試執行範圍內，每項都標記為 <strong>未經驗證</strong>:

- 真實身分識別提供者的行為，包括 Microsoft Entra ID 和 Okta。
- 真實網絡通訊和 TLS。所有請求都是程序內的函式呼叫。
- TypeScript 移植版未有重做的 Python 實驗部分，例如
  SDK 提供者測試以及 CIMD 和 DCR 註冊。其 README 有列出這些項目。
- 此 README 的 Markdown lint 檢查和 Mermaid 繪圖呈現。
- 完整的 MCP 伺服器相容性。測試夾具伺服器只會回應 `tools/call` 。
  其 capabilities 物件與 `server/discover` 結果所包含的物件相同，
  但不會提供 `server/discover` 方法。
- SAML 斷言或 IdP 刷新權杖作為權杖交換主體。
- 正式環境的金鑰管理。測試夾具會在啟動時產生一次性金鑰。

## 與其他課程的關係

- [MCP 安全性](../../02-Security/README.md) 介紹 MCP 的 OAuth，並提供
  TypeScript CIMD 和 DCR 範例。
- [Entra ID](../mcp-security-entra/README.md) 會為用戶委派發出一般的 Entra 存取權
  杖，但不會展示 ID-JAG 交換。
- [OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會執行 Spring 授權
  伺服器，並使用 `client_credentials`。它早於用戶端憑證擴充功能的合約，當中包括用戶端斷言受眾。
  來源出處

## 於 2026-12-03 根據以下已發佈頁面核對。兩項授權

擴充功能在
穩定 **狀態，列於** 擴充功能概覽
[規範性來源](https://modelcontextprotocol.io/extensions/overview).

### 主題

| 來源 | 狀態 | EMA：權杖交換 |
| --- | --- | --- |
| 和 `audience` 必須 `resource` (、存取權杖受眾)必須 (、透過以下方式探索)EMA 概覽 `authorization_grant_profiles_supported` | [EMA 規格 2026-07-28](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [第 4、5.1、6 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) SEP-990，穩定 | ID-JAG 格式、 |
| 、不應有刷新權杖 `typ` `oauth-id-jag+jwt`不應 (、IdP 中繼資料)draft-ietf-oauth-identity-assertion-authz-grant-04 | [第 4.4.1、4.4.3、7 節](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) IETF 網際網路草案 | 用戶端憑證：斷言 |
| 、以及 `iss`, `sub`僅發行者 `aud` (、用戶端功能位於)、伺服器宣告為可選 `_meta`OAuth 用戶端憑證 | [規格 2026-07-28](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [SEP-1046，穩定](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | 擴充功能為選用；不支援時應改用後備方式或拒絕 |
| 擴充功能概覽 | [目前](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 含路徑的發行者探索順序 |
| 必須 (、中繼資料中的發行者必須完全相同)必須 (授權伺服器探索) | [SEP-2351，2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | 可以 |
| `offline_access` (、不可假設有刷新權杖)絕不可 (、不應出現在資源中繼資料中)不應 (刷新權杖) | [SEP-2207，2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | Step-up 會要求範圍的聯集 |
| Step-up 授權流程 | [SEP-2350，2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 授權回應 |
| 驗證 `iss` 必須 (、不可正規化)絕不可 (授權回應驗證) | [RFC 9207](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [註冊順序](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 應該 (必須), `application_type` (、以發行者為鍵的憑證)必須 (用戶端註冊) | [2026-07-28；DCR 已棄用](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 刷新不能擴大範圍 |
| RFC 6749 第 6 節 | [RFC](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | 中繼資料 URL 和發行者相符 |
| RFC 8414 | [第 3.1 和 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414) RFC | 存取權杖 |
| 和 `typ` `at+jwt` 和 `iss` 檢查 `aud` RFC 9068 | [第 4 節](https://datatracker.ietf.org/doc/html/rfc9068) RFC | 權杖交換、JWT bearer 授權、用戶端斷言、PKCE、資源指示器、受保護資源中繼資料 |
| RFC 8693 | [RFC 7523](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc8707), [RFC](https://datatracker.ietf.org/doc/html/rfc9728) | 實驗做法，並非規格 |

### 此實驗伺服器的

- 錯誤，以及服務權杖不可 `user_delegation_required` 呼叫用戶工具的規則，都是本實驗的伺服器政策。
  IdP 的群組政策、每項服務的範圍配額，以及
- 授權伺服器選擇移除
  都是測試夾具設定。 `offline_access` 刷新權杖遭拒後以相同範圍重新授權，是遵循上述 MUST NOT 的安全
- 做法。規格沒有
  規定用戶端接下來要怎樣做。
  拒絕與用戶主體相符的用戶端 ID、拒絕重播的
- 斷言，以及將斷言有效期限制為 300 秒，都是強化安全性的
  選擇。
  代表瀏覽器工作階段。真實的授權伺服器
- `X-Fixture-User` 會使用 Cookie 和登入頁面。
  返回

進階主題 [進階主題](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->