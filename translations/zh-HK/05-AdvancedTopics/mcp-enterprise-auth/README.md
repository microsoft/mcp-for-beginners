# 誰簽發此權杖，以及權杖代表誰？

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每個存取權杖都回答兩個問題：由誰簽發，以及代表誰。在
此實驗中，你會並排執行三種為 MCP 伺服器取得權杖的方法，
使用本機測試裝置。然後查看每個權杖的簽發者 (`iss`)、主體
(`sub`)及受眾 (`aud`)，並觀察伺服器拒絕回答其中任何一個問題錯誤的權杖
。

試想一幢辦公大樓。 <strong>訪客證</strong> 代表使用者委派：接待處在訪客登入後，
為一位訪客印發一張只適用於一層的證件。 **送貨
車輛通行證** 代表用戶端認證：它可讓車輛進入，但沒有任何人在背後
，因此它不能打開任何人的辦公室。 <strong>員工證</strong> 由總部
簽發的員工證，就是企業管理授權 (EMA)：總部為該名
員工背書，而本地接待處會將這封證明信換成樓層通行證。沒有人會
直接用總部的信來開門。

此實驗涵蓋兩個穩定版授權擴充、一項用戶端尋找中繼資料方式的變更，
以及防止權杖遭到濫用的檢查：

- [企業管理授權](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`，SEP-990，穩定版)
- [OAuth 用戶端認證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`，SEP-1046，穩定版)
- [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  適用於含有路徑的簽發者 (SEP-2351)
- [重新整理權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  授權伺服器可能拒絕簽發 (SEP-2207)
- 授權回應簽發者檢查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及按簽發者分開保存的用戶端
  認證資料

> [!IMPORTANT]
> 此處所有內容都是教學用測試裝置。身分識別提供者、授權
> 伺服器及 MCP 伺服器都是 Python 物件，使用一次性
> ES256 金鑰和固定時鐘簽署權杖。請求不會離開程序。不要將這些測試
> 裝置複製到正式環境。請改用你的身分識別提供者和 MCP SDK。

## 學習目標

- 繪製三種流程：使用授權碼和 PKCE 的使用者委派，
  機器對機器 (M2M) 搭配用戶端認證擴充，以及 EMA
  將身分聲明交換為存取權杖。
- 說出每種流程中每個權杖的簽發者、主體及受眾，並
  解釋為何 ID 權杖、ID-JAG 和存取權杖各自有不同的
  受眾。
- 比較服務身分與透過企業
  身分識別提供者 (IdP).
- 委派的使用者身分
  識別授權伺服器沒有公布某項擴充的情況，並退回
- 核心流程，或以妥善方式失敗。
- 按 MCP 規定的順序，為含有路徑的簽發者
  組成中繼資料 URL。
- 在授權伺服器拒絕簽發重新整理權杖時，
  不要要求更多存取權限。
- 分辨三種簽發者檢查：中繼資料簽發者、授權回應
  簽發者和存取權杖簽發者。

## 按授權伺服器簽發者保存用戶端認證資料，並按

建議的次序進行註冊。 [先閱讀](../../02-Security/README.md)MCP 安全性
[中有關 OAuth 的章節。](../mcp-security-entra/README.md) Entra ID 課程
[和](../mcp-oauth2-demo/README.md) OAuth 2.0 示範
展示了真實的租戶和 Spring 授權伺服器。此實驗兩者皆不需要。

| 語言 | 執行環境 | 固定版本 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 無；TypeScript `6.0.3` 用於建置 | [TypeScript 解決方案](solution/typescript/README.md) |
| HTTP | 任何 Markdown 檢視器 | 無 | [文字記錄](#run-the-lab) |

毋須雲端資源、帳戶或網絡存取。TypeScript
移植版本使用相同的本機簽發者執行核心合約測試。它不會重複
所有 Python 測試；請參閱其 README。

預留 60 至 90 分鐘。

## 認識各方

| 參與方 | 識別碼 | 角色 |
| --- | --- | --- |
| 企業 IdP | `https://idp.example.com` | 為使用者登入，並簽發 ID 權杖和 ID-JAG |
| MCP 授權伺服器，租戶 1 | `https://auth.example.com/tenant1` | 為兩部 MCP 伺服器簽發存取權杖。其簽發者包含路徑。 |
| MCP 授權伺服器，租戶 2 | `https://auth.example.com/tenant2` | 只會在筆記伺服器遷移時使用 |
| MCP 伺服器 A | `https://mcp.example.com/notes` | 筆記工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 伺服器 B | `https://mcp.example.com/reports` | 報告工具： `nightly_summary` |
| 使用者 | `00u-alice` (財務), `00u-bob` (銷售) | 企業政策允許財務人員讀取和寫入，銷售人員則只可讀取 |

用戶端包括 `notes-desktop` (使用者登入的桌面應用程式),
`notes-agent` (由企業 IdP 背書的 AI 代理程式)，以及兩項服務
它們沒有使用者： `notes-indexer` 以及 `nightly-report-bot`.

## 取得存取權杖的三種方法

### 使用授權碼和 PKCE 委派使用者權限

這是核心 MCP 流程。Alice 使用桌面應用程式。應用程式會將她的瀏覽器
導向 MCP 授權伺服器，並附上 PKCE 挑戰
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 和一個 `resource`
參數 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用來指定
MCP 伺服器。傳回的存取權杖代表 Alice，並只適用於該部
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
，並要求先前所要求權限與挑戰
指定權限的聯集 (SEP-2350)。請參閱 [文字記錄 01](transcripts/01-user-delegation.md).

### 使用用戶端認證擴充進行機器對機器通訊

夜間工作沒有使用者。它會透過已簽署的用戶端
聲明 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 證明自己的身分，並使用
該 `client_credentials` 授權類型。過程中沒有瀏覽器，也沒有同意畫面。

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

請參閱 [文字記錄 02](transcripts/02-client-credentials.md)。當中亦展示
`notes-indexer`另一項使用用戶端密碼進行認證的服務。

### 企業管理授權

Alice 已透過公司的 IdP 登入 AI 代理程式，因此代理程式
持有她的 ID 權杖。代理程式要求 IdP 將該 ID 權杖交換成
身分聲明 JWT 授權授予 (ID-JAG) ，並使用權杖交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。然後它會將
ID-JAG 連同 JWT 持有人授權授予一併呈交給 MCP 授權伺服器。Alice 不會看到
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

請參閱 [文字記錄 03](transcripts/03-enterprise-managed-authorization.md)。其中的
最後一個請求會將 ID-JAG 直接傳送至 MCP 伺服器，伺服器會拒絕該請求。

## 查看每個權杖的簽發者和受眾

### ID-JAG 交換中的簽發者和受眾

三個權杖、兩個簽發者、三個受眾。每個權杖只適用於
下一個環節。標籤是測試裝置中實際的聲明值，而測試會
將它們與傳輸中的權杖進行比較。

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
  Alice 已登入代理程式。它在其他任何地方都不可用。
- 該 **ID-JAG**'的受眾是 MCP 授權伺服器的簽發者。EMA
  規格指出，權杖交換的 `audience` "**MUST** 是資源授權伺服器的簽發者
  識別碼」，而 `resource`（如有設定）
  "**MUST** 是 MCP 伺服器的資源識別碼」
  ([EMA 第 4 節](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 該 <strong>存取權杖</strong>'的受眾是 MCP 伺服器。授權伺服器
  "**MUST**" 將其限制「只供由 ID-JAG 中的 `resource` 聲明
  識別的 MCP 伺服器使用」 (EMA 第 5.1 節).

MCP 伺服器只接受 `at+jwt` 符合 RFC 9068 的
([權杖](https://datatracker.ietf.org/doc/html/rfc9068)) ，而這些權杖必須來自其本身的
授權伺服器，並以該伺服器為受眾。因此，即使 Alice 是兩者的主體，伺服器也絕不會接受
ID-JAG。

### 用戶端認證合約中的簽發者和受眾

在 M2M 中，用戶端會簽發自己的聲明，整個流程中沒有任何使用者。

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

用戶端認證擴充指出，聲明的 `iss` 和 `sub` 是
用戶端 ID，而其 `aud` 是授權伺服器的簽發者識別碼，「作為
唯一值」，而不是權杖端點 URL
([OAuth 用戶端認證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
測試裝置會拒絕以權杖端點為受眾的聲明，亦會
拒絕重播的聲明。

### 實驗中的每個權杖

| 權杖 | 簽發者 (`iss`) | 主體 (`sub`) | 受眾 (`aud`) | 代表誰行事 | 由誰檢查 |
| --- | --- | --- | --- | --- | --- |
| 使用者委派存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-desktop` | MCP 伺服器 A |
| 用戶端聲明 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 無人。它用來證明用戶端的身分。 | MCP 授權伺服器 |
| 用戶端認證存取權杖 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服務本身 | MCP 伺服器 B |
| ID 權杖 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，登入代理程式 | 代理程式 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，透過 `notes-agent` | MCP 授權伺服器 |
| EMA 存取權杖 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，透過 `notes-agent` | MCP 伺服器 A |

供伺服器 B 使用的權杖在伺服器 A 會遭拒；受眾同時包含兩部
伺服器的權杖、來自租戶 2 的權杖、以根簽發者為名稱的權杖
`https://auth.example.com`，以及已過期的權杖也一樣。每種情況都會收到
`401 invalid_token`.

## 服務身分與使用者委派

兩種擴充都會略過瀏覽器，因此很容易混淆。兩者的分別在於權杖代表
誰。在此， `notes-indexer` 使用用戶端認證，而
`notes-agent` 則使用 EMA 存取同一部筆記伺服器。

| 問題 | 用戶端認證 (服務身分) | 企業管理授權 (使用者委派) |
| --- | --- | --- |
| 擴充 | `io.modelcontextprotocol/oauth-client-credentials` (穩定版) | `io.modelcontextprotocol/enterprise-managed-authorization` (穩定版) |
| 由誰啟動 | 沒有使用者在場的排程工作 | Alice 透過已登入的 AI 代理程式 |
| 由誰為呼叫者背書 | 用戶端本身，以密碼或已簽署的聲明背書 | 企業 IdP，透過關於 Alice 的 ID-JAG 背書 |
| MCP 授權伺服器上的授權授予 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 瀏覽器重新導向 | 無 | 無。代理程式不會前往 MCP 授權伺服器的授權端點。 |
| 存取權杖 `sub` | `notes-indexer`，代表用戶端 | `00u-alice`，代表使用者 |
| 存取權杖 `client_id` | `notes-indexer` | `notes-agent` |
| 存取權杖 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由誰限制範圍 | 授權伺服器對該用戶端所允許的權限 (`notes:read`) | IdP 按使用者群組制定政策，然後由授權伺服器處理 |
| `list_my_notes` (代表使用者行事) | 403 `user_delegation_required` | 200，代表 `00u-alice` |
| `index_stats` (服務工具) | 200，沒有使用者：服務以自身身份執行 | 200，代表 `00u-alice` |
| 更新權杖 | 沒有。使用相同憑證要求新權杖。 | 沒有。向 IdP 取得新的 ID-JAG。 |

用戶端憑證權杖的 `sub` 等於 `client_id`。備註伺服器
會將此視為「沒有使用者」，並拒絕代表使用者執行的工具。這是伺服器
在此實驗中的政策，不是擴充功能的規則。伺服器會決定服務可呼叫哪些
工具。切勿讓碰巧與使用者主體相符的用戶端 ID 以該使用者身份行事；此實驗中的
授權伺服器會拒絕
註冊這類用戶端。

透過 EMA，政策的運作方式也一樣。Bob 在銷售部，因此 IdP 只向他提供
`notes:read` 。當 `create_note` 要求 `notes:write`時，代理程式會提高權限
，但 IdP 仍只允許讀取，代理程式便會以
`403 insufficient_scope` 停止，而不會重試。

## 協商擴充功能，並在缺少時回退

擴充功能須選擇啟用：「擴充功能須選擇啟用，預設永不啟用」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
每一方都會說明自己支援甚麼：

- 用戶端會在每個請求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出擴充功能。
  逐步記錄顯示每個 `tools/call`.
- 對於 EMA，用戶端會檢查 MCP 授權伺服器的中繼資料，確認是否有
  `urn:ietf:params:oauth:grant-profile:id-jag` 在
  `authorization_grant_profiles_supported` (EMA 第 6 節)中，而 IdP 的
  中繼資料則會確認是否有 `urn:ietf:params:oauth:token-type:id-jag` 在
  `identity_chaining_requested_token_types_supported`.
- 對於用戶端憑證，授權伺服器會在 `client_credentials`
  中列出 `grant_types_supported`。MCP 伺服器亦可在
  其 `server/discover` 功能中宣告此擴充功能；擴充功能稱之為可選，但
  建議採用。

當其中一方不支援某個擴充功能時，「支援該擴充功能的一方需要
回退至核心協定行為，或在該擴充功能為必要項目時，以
適當錯誤拒絕請求」
([優雅降級](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
此實驗會測試兩種結果：

| 情況 | 用戶端的處理方式 | 是否授予存取權 |
| --- | --- | --- |
| 授權伺服器沒有宣告 ID-JAG 設定檔，而代理程式設有回退方案 | 使用核心授權碼流程。完全不會呼叫 IdP。 | 相同 `notes:read` 原本會要求的 |
| 情況相同，但代理程式要求 EMA | 在發出任何權杖請求前 `ExtensionUnavailable` 便會引發錯誤 | 沒有 |
| 授權伺服器不支援 `client_credentials` | 會引發 `ExtensionUnavailable`。不會傳送憑證。 | 沒有 |
| MCP 伺服器沒有宣告用戶端憑證擴充功能 | 仍然可用：由授權伺服器中繼資料決定 | `reports:read` 只 |

回退絕不代表索取更多權限。回退用戶端只會要求
MCP 伺服器列出的範圍，不會要求擴充功能可能允許的任何範圍。請參閱
[逐步記錄 04](transcripts/04-extension-not-advertised.md).

## 尋找具有路徑的發行者中繼資料

租戶 1 的發行者網址包含路徑： `https://auth.example.com/tenant1`。有兩種
方式可將 `/.well-known/` 名稱放入這類網址：

- <strong>插入路徑</strong> 會將 well-known 名稱放在主機與路徑之間。
- <strong>附加路徑</strong> 會將 well-known 名稱加在路徑之後。

對於含有路徑元件的發行者網址，「用戶端 <strong>必須</strong> 按以下
優先次序嘗試端點」
([授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 採用路徑插入方式的 OAuth 2.0 授權伺服器中繼資料：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 採用路徑插入方式的 OpenID Connect 探索：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 採用路徑附加方式的 OpenID Connect 探索：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

對於不含路徑的發行者，例如 IdP，用戶端會先嘗試
`/.well-known/oauth-authorization-server` 然後嘗試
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

測試配置可在三個網址中的任何一個提供租戶 1 的中繼資料。它亦會在主機根目錄
提供一份誘餌中繼資料，當中列出的發行者是 `https://auth.example.com`
並提供一個 `notes:admin` 範圍。用戶端會在找到第一個 `200`後停止，絕不會
要求根目錄網址，並會拒絕任何 `issuer` 與其查詢的發行者不完全相符的文件。規格指出，如果發行者不同，
「用戶端
不得 **使用該中繼資料」。MCP Python SDK 會建立相同的** 清單，而且有測試會比較兩者。請參閱
逐步記錄
[05](transcripts/05-pathful-issuer-discovery.md)，當中首兩個
網址會回傳 `404`.

## 不要假設一定會有更新權杖

《 [更新權杖規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 》給予用戶端的是許可，而非承諾。當授權伺服器在 "<strong>列出</strong> 時，用戶端
`offline_access` 可將 `scope` 加入
參數」，而且授權伺服器亦會在 `scopes_supported`中列出該項目，但用戶端 "<strong>不得</strong> 假設一定會獲發更新權杖；授權伺服器保留酌情權」。MCP 伺服器
不應 "<strong>在受保護資源中繼資料中列出</strong>" 。
`offline_access` 租戶 1 列出

以及 `offline_access` 授權，但在此 `refresh_token` 情境中，它選擇不發出更新權杖。它會授予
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

用戶端不會重試並索取額外範圍，也不會傳送自己沒有更新權杖可用的
更新請求。存取權杖到期時，它會以首次要求時完全相同的範圍重新進行授權。請參閱
逐步記錄 06
[。](transcripts/06-refresh-token-declined.md).

此實驗中有兩項相關規則處處適用：

- 更新權杖絕不會擴大範圍。若更新請求要求的範圍超出
  原有授權，便會收到 `invalid_scope`
  ([RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  的規定：更新權杖不能轉移至其他資源，每個輪替後的更新權杖只能使用一次。若要擴大範圍，必須再次詢問使用者。
  。
- EMA 存取權杖不會附帶更新權杖。授權伺服器
  「不應為 ID-JAG 回傳更新權杖」，而存取權杖到期時，用戶端會取得新的
  ID-JAG
  ([ID-JAG 第 4.4.3 節](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 檢查三種不同的發行者

「發行者」會在三項不同檢查中出現，每項檢查都能阻止一種不同的
攻擊：

| 檢查 | 比較項目 | 比較對象 | 規則 | 不相符時的處理 |
| --- | --- | --- | --- | --- |
| 中繼資料發行者 | `issuer` 中繼資料文件中的 | 用來建構網址的發行者 | [RFC 8414 第 3.3 節](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用該中繼資料 |
| 授權回應發行者 | `iss` 重新導向回應中的 | 你將使用者送往的發行者 | [RFC 9207 第 2.4 節](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兌換授權碼，也不要顯示錯誤 |
| 存取權杖發行者 | `iss` 權杖中的宣告 | MCP 伺服器本身的授權伺服器 | [RFC 9068 第 4 節](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二項檢查可阻止混淆攻擊：惡意授權伺服器會誘使你的應用程式將另一部伺服器的授權碼傳給它。MCP 用戶端
必須 "**在將授權碼傳送至任何權杖端點之前，套用 RFC9207 第 2.4 節的驗證」，並以簡單字串**
比較方式進行比對，不會忽略大小寫，也不會正規化結尾斜線
。
授權回應驗證
([。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 回應中的 | 用戶端處理方式 |
| --- | --- | --- |
| `true` | 存在 | 與已記錄的發行者比較 |
| `true` | 缺少 | 拒絕該回應 |
| `false` 或缺少 | 存在 | 與已記錄的發行者比較 |
| `false` 或缺少 | 缺少 | 繼續處理 |

此實驗的測試會將該表格中的每一列套用至 MCP Python SDK 的
`validate_authorization_response_iss`，並確認不相符時會停止
用戶端，不會發出任何權杖請求。位於
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) 的 TypeScript 範例也有相同的
檢查，當中
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
寫明「發行者不相符時，必須在兌換權杖前停止」。

> [!WARNING]
> 權杖的主體並不能告訴你由誰發行。ID-JAG 和存取
> 權杖所指的都是 `00u-alice`。務必檢查 `iss`, `aud`，並一併檢查 `typ`
> ，而且只信任你已設定的發行者。

## 每個授權伺服器只註冊一次

支援所有選項的用戶端 "<strong>應</strong>" 按此順序註冊
([用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 該授權伺服器預先註冊的用戶端資料。
2. 用戶端 ID 中繼資料文件 (CIMD)，前提是授權伺服器已設定
   `client_id_metadata_document_supported`.
3. 動態用戶端註冊 (DCR)；此方式已棄用，但仍保留作
   向後兼容用途。
4. 詢問使用者。

憑證屬於發出它們的授權伺服器。用戶端
"<strong>必須</strong> 將憑證與發出它們的特定授權伺服器關聯
，並以該授權伺服器的 `issuer` 識別碼作為鍵」，而且
"<strong>不得</strong> 重用其他授權伺服器的用戶端憑證」
(同一頁的「授權伺服器綁定」).

在 [逐步記錄 07](transcripts/07-client-registration.md)中，備註伺服器
由租戶 1 移至租戶 2。三個桌面用戶端持有 `notes-desktop`,
由租戶 1 發出的憑證，因此沒有任何一個會將它傳給租戶 2：

- CIMD 用戶端使用其 HTTPS 用戶端 ID；任何支援 CIMD 的授權
  伺服器都可使用此 ID。它完全不會呼叫註冊端點。
- 省略 `application_type` 的 DCR 用戶端會遭拒，因為 OIDC
  將其視為 `web` ，而 `web` 應用程式不能使用 loopback 重新導向 URI。DCR
  用戶端 "<strong>必須</strong> 指定合適的 `application_type`".
- 傳送 `application_type: "native"` 的 DCR 用戶端會成功，並將
  新的用戶端 ID 儲存在租戶 2 的發行者之下。

DCR 也不能建立服務身份。此實驗中的授權伺服器只會註冊帶有
及 `authorization_code` 授權類型的公開用戶端，而 CIMD 文件不能自行授予
`refresh_token` 。
`client_credentials`.

## 傳送伺服器可檢查的請求中繼資料

逐步記錄中的每個 MCP 請求都會附帶 `Mcp-Method` 及 `Mcp-Name`
標頭，以及 JSON-RPC 主體
([串流式 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
測試配置中的 MCP 伺服器會檢查權杖，然後以 HTTP
及 JSON-RPC 錯誤拒絕標頭 `400` 與主體不一致的請求 `-32020`，並且不會
執行任何工具。
用戶端亦會在每個 `_meta` 請求中傳送其協定版本和用戶端資料，因為沒有工作階段會記住這些資訊。
。

## 執行實驗

依照 [Python 解決方案](solution/python/README.md) 進行設定，然後從
執行示範： `solution/python`:

```powershell
python -W error demo.py
```

示範會執行八個情境，並輸出一份 JSON 報告。已提交的 HTTP
逐步記錄顯示了線上傳送的相同請求：

| 逐步記錄 | 留意事項 |
| --- | --- |
| [01 使用者委派](transcripts/01-user-delegation.md) | PKCE、 `resource`, `iss` 重新導向時的內容，以及提高權限至 `notes:read notes:write` |
| [02 用戶端憑證](transcripts/02-client-credentials.md) | 用戶端斷言、 `sub` 等於 `client_id`, `403 user_delegation_required` |
| [03 企業管理式授權](transcripts/03-enterprise-managed-authorization.md) | 權杖交換 `audience`、JWT bearer 授權類型，以及 MCP 伺服器拒絕 ID-JAG |
| [04 未宣告擴充功能](transcripts/04-extension-not-advertised.md) | 沒有 IdP 請求，回退至授權碼流程 |
| [05 具有路徑的發行者探索](transcripts/05-pathful-issuer-discovery.md) | 兩個 `404` 回應，然後在第三個網址取得中繼資料 |
| [06 刷新權杖遭拒](transcripts/06-refresh-token-declined.md) | `offline_access` 已要求， `notes:read` 已授權，重新授權 |
| [07 用戶端註冊](transcripts/07-client-registration.md) | CIMD、遭拒的 DCR 請求，然後 `application_type` `native` |

### 預期輸出

此處的報告經過刪節：省略了部分鍵，而所有顯示的值
都與示範完全一致。測試會檢查此區塊是否符合 `demo.py`.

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

預期有 33 項測試通過。每項測試結束時都會進行稽核，讀取請求
記錄、驗證每個已發出或已接受的權杖，並根據
從設定取得的限制逐一檢查：每個 MCP 伺服器定義的範圍、每項
服務的允許範圍，以及每個群組的 IdP 政策。刷新亦會根據
其所源自的授權進行檢查。因此，任何測試都不會在某個流程暗中
擴大存取權時仍然通過，而一項元測試亦證明稽核能偵測每種擴大存取權的情況。

| 準則 | 測試 |
| --- | --- |
| ID-JAG 交換圖中的發行者和受眾與實際權杖相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 用戶端憑證合約圖中的發行者和受眾與實際權杖相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 服務身分與用戶委派對照表與測試資料相符 | `test_c2_service_identity_versus_user_delegation_table` |
| 只有本機中繼資料，並停用通訊端 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 含路徑的發行者：依 SEP-2351 次序先插入，然後附加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 授權伺服器拒絕刷新權杖，而用戶端以相同範圍重新授權 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 使用 PKCE 的用戶委派，以及 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 三個不同的受眾，而 MCP 伺服器絕不接受 ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 拒絕受眾錯誤的權杖 | `test_wrong_audience_token_rejected` |
| 未宣告 EMA 時的後備處理 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 不支援用戶端憑證 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 會在提出權杖請求前拒絕不符情況 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 三項發行者檢查彼此獨立 | `test_three_issuer_checks_are_distinct` |
| 刷新絕不會擴大範圍 | `test_refresh_never_broadens_scope` |
| EMA 以新的 ID-JAG 續期，而非刷新權杖 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 授權伺服器會拒絕無效的 ID-JAG：錯誤的 `aud`, `resource`, `client_id`, `typ`、簽署金鑰，或已過期、沒有主體，或範圍超出 ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP 會在權杖交換時套用群組政策和受眾規則 | `test_idp_enforces_policy_on_token_exchange` |
| 用戶端憑證不會超出各項服務的允許範圍 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 兩個權杖端點都會以 HTTP 400 拒絕多種用戶端驗證方法 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 及 `Mcp-Name` 必須符合本文 | `test_mcp_request_headers_must_match_body` |
| 按發行者索引的憑證 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 註冊次序、CIMD 和 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 提供者可與測試資料配合運作 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 稽核會偵測範圍擴大 | `test_audit_detects_each_kind_of_broadening` |
| 逐字稿和此 README 與測試資料相符 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

此 [TypeScript 移植版本](solution/typescript/README.md) 使用
相同的稽核來執行測試。從 `solution/typescript`執行 `npm ci`, `npm run build`，以及
`npm test`。測試涵蓋三個受眾、拒絕受眾錯誤的權杖、
後備處理及其妥善失敗情況、RFC 9207 `iss` 不符情況、遭拒的
刷新權杖、含路徑的探索，以及按發行者索引的憑證。

## 使用真實租戶試用

如要在真實身分識別提供者上重做實驗，請先檢查其已發布的
中繼資料。請查看 `authorization_grant_profiles_supported` MCP 上的
授權伺服器，以及 IdP 上的 `identity_chaining_requested_token_types_supported`
。如缺少其中任何一項，即表示該提供者不支援 EMA，而你的
用戶端應如逐字稿 04 所示改用後備方案。然後將解碼後的權杖
與 [實驗中的每個權杖](#every-token-in-the-lab).

> [!NOTE]
> 此實驗尚未在 Microsoft Entra ID、Okta 或任何其他
> 託管 IdP 上執行。個別提供者是否會簽發 ID-JAG，以及會包含哪些聲明，
> <strong>尚未驗證</strong> 。此處的 [Entra ID 課程](../mcp-security-entra/README.md)
> 展示了使用真實租戶設定可運作的用戶委派。

## 此實驗未驗證的內容

以下內容不在測試執行範圍內，而且每項均標示為 <strong>尚未驗證</strong>:

- 真實身分識別提供者的行為，包括 Microsoft Entra ID 和 Okta。
- 真實網絡連線和 TLS。所有請求都是進程內函式呼叫。
- Python 實驗中 TypeScript 移植版本沒有重做的部分，例如
  SDK 提供者測試及 CIMD 和 DCR 註冊。README 列出了這些項目。
- 此 README 的 Markdown lint 檢查和 Mermaid 繪圖呈現。
- 完整的 MCP 伺服器合規性。測試用伺服器只會回應 `tools/call` 。
  其功能物件與一項 `server/discover` 結果所包含的相同，
  但它不會提供 `server/discover` 方法。
- SAML 聲明，或以 IdP 刷新權杖作為權杖交換主體。
- 正式環境的金鑰管理。測試資料會在啟動時產生一次性金鑰。

## 與其他課程的關係

- [MCP 安全性](../../02-Security/README.md) 介紹 MCP 的 OAuth，並附有
  TypeScript CIMD 和 DCR 範例。
- [Entra ID](../mcp-security-entra/README.md) 會簽發用於用戶委派的一般 Entra 存取
  權杖，但不會展示 ID-JAG 交換。
- [OAuth 2.0 示範](../mcp-oauth2-demo/README.md) 會執行 Spring 授權
  伺服器，並附有 `client_credentials`。它早於用戶端憑證
  擴充功能的合約，例如用戶端聲明受眾。

## 來源沿革

於 2026-12-03 根據以下已發布頁面核對。兩項授權
擴充功能均列為 <strong>穩定</strong> ，載於
[擴充功能概覽](https://modelcontextprotocol.io/extensions/overview).

### 規範性來源

| 主題 | 來源 | 狀態 |
| --- | --- | --- |
| EMA：權杖交換 `audience` 及 `resource` (必須)、存取權杖受眾 (必須)、透過以下方式探索 `authorization_grant_profiles_supported` | [EMA 概覽](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第 4、5.1、6 節 | SEP-990，穩定 |
| ID-JAG 格式， `typ` `oauth-id-jag+jwt`，不得使用刷新權杖 (不應)、IdP 中繼資料 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第 4.4.1、4.4.3、7 節 | IETF 網際網路草案 |
| 用戶端憑證：聲明 `iss`, `sub`，以及 `aud` (僅限發行者)、位於以下位置的用戶端功能 `_meta`、可選的伺服器公告 | [OAuth 用戶端憑證](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [規格 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046，穩定 |
| 擴充功能為選擇性；不支援時應使用後備方案或拒絕 | [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 目前 |
| 含路徑的發行者探索次序 (必須)、中繼資料中的發行者必須完全相同 (必須) | [授權伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351，2026-07-28 |
| `offline_access` (可以)、不得假設存在刷新權杖 (絕不可)、不應出現在資源中繼資料中 (不應) | [刷新權杖](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207，2026-07-28 |
| 升級驗證會要求範圍的聯集 | [升級驗證授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350，2026-07-28 |
| 授權回應 `iss` 驗證 (必須)、不得正規化 (絕不可) | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 註冊次序 (應), `application_type` (必須)、按發行者索引的憑證 (必須) | [用戶端註冊](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCR 已棄用 |
| 刷新不得擴大範圍 | [RFC 6749 第 6 節](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 中繼資料 URL 和發行者相符 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第 3.1 和 3.3 節 | RFC |
| 存取權杖 `typ` `at+jwt` 及 `iss` 及 `aud` 檢查 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第 4 節 | RFC |
| 權杖交換、JWT bearer 授權授予和用戶端聲明、PKCE、資源指示符、受保護資源中繼資料 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 實驗做法，並非規格

- 此處的 `user_delegation_required` 錯誤，以及服務權杖不能
  呼叫用戶工具的規則，都是此實驗的伺服器政策。
- IdP 的群組政策、每項服務的範圍允許值，以及
  授權伺服器選擇捨棄 `offline_access` 的做法，均為測試資料設定。
- 刷新權杖遭拒後以相同範圍重新授權，是一種安全的
  做法，源自上述「絕不可」規定。規格沒有
  規定用戶端接下來應怎樣做。
- 拒絕與用戶主體相符的用戶端 ID、拒絕重播的
  聲明，以及將聲明有效期限制為 300 秒，都是強化安全性的
  選擇。
- `X-Fixture-User` 代表瀏覽器工作階段。真實的授權伺服器
  會使用 Cookie 和登入頁面。

返回 [進階主題](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->