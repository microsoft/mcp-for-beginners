# Who issue dis token, and who e dey for?

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Each access token dey answer two questions: who issue am, and who e dey for. For
dis lab, you go run three ways to get token for MCP server, side by side,
using local fixtures. Then you go read each token issuer (`iss`)subject
(`sub`)and audience (`aud`)and watch as the servers reject tokens wey
answer either question wrong.

Make you picture office building. A **visitor badge** na user delegation: reception
print am for one visitor, for one floor, after the visitor sign in. A **delivery
van pass** na client credentials: e allow one vehicle enter, but no person dey inside
am, so e no fit open anybody office. An **employee badge** wey head office issue
na Enterprise-Managed Authorization (EMA): head office guarantee the
employee, and the local reception change that letter to floor badge. Nobody
dey use head office letter open door directly.

The lab cover two Stable authorization extensions, one change to how clients
find metadata, plus the checks wey stop people from misusing tokens:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  for issuers wey get path (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  wey authorization server fit refuse to issue (SEP-2207)
- Authorization response issuer checks
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), plus client
  credentials wey dem keep for each issuer

> [!IMPORTANT]
> Everything for here na teaching fixture. The identity provider, authorization
> servers, and MCP servers na Python objects wey dey sign tokens with throwaway
> ES256 keys and fixed clock. Requests no dey comot from the process. No copy the
> fixtures put for production. Use your identity provider and the MCP SDK instead.

## Wetin you go learn

- Draw the three flows: user delegation with authorization code and PKCE,
  machine-to-machine (M2M) with the client credentials extension, and the EMA
  exchange of identity assertion for access token.
- Name the issuer, subject, and audience of every token for each flow, and
  explain why the ID token, ID-JAG, and access token get three
  different audiences.
- Compare service identity with user wey dem delegate through the enterprise
  identity provider (IdP).
- Know when authorization server no advertise extension, and fall
  back to the core flow or fail cleanly.
- Build the metadata URLs for issuer wey get path, in the order MCP require.
- Handle authorization server wey refuse to issue refresh token,
  without asking for more access.
- Tell the three issuer checks apart: metadata issuer, authorization response
  issuer, and access token issuer.
- Keep client credentials keyed by authorization server issuer, and register in
  the order dem recommend.

## Wetin you need before you start

Read the OAuth sections for [MCP security](../../02-Security/README.md). The
[Entra ID lesson](../mcp-security-entra/README.md) and the
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) show real tenant and Spring
authorization server. This lab no need either one.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | None; TypeScript `6.0.3` for the build | [TypeScript solution](solution/typescript/README.md) |
| HTTP | Any Markdown viewer | None | [Transcripts](#run-the-lab) |

You no need cloud resources, accounts, or network access. The TypeScript
port dey run the core contract with the same local issuers. E no repeat
every Python test; see the README.

Plan for 60 to 90 minutes.

## Meet the people and systems

| Party | Identifier | Role |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | E sign users in and issue ID tokens and ID-JAGs |
| MCP authorization server, tenant 1 | `https://auth.example.com/tenant1` | E issue access tokens for both MCP servers. The issuer get path. |
| MCP authorization server, tenant 2 | `https://auth.example.com/tenant2` | Dem only use am when the notes server move |
| MCP server A | `https://mcp.example.com/notes` | Notes tools: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | Reports tool: `nightly_summary` |
| Users | `00u-alice` (finance), `00u-bob` (sales) | Enterprise policy give finance read and write access, sales read-only access |

The clients na `notes-desktop` (desktop app wey user dey sign in to),
`notes-agent` (AI agent wey enterprise IdP dey vouch for), and two services
wey no get user: `notes-indexer` and `nightly-report-bot`.

## Three ways to get access token

### User delegation with authorization code and PKCE

Na the core MCP flow be dis. Alice dey use desktop app. The app send her browser
go MCP authorization server with PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) and one `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) wey name the
MCP server. The access token wey come back dey about Alice and e dey for that one
server.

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

When `create_note` dey return `403 insufficient_scope`, the app dey run the
[step-up flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
and request the things wey e ask for before plus wetin the challenge
name (SEP-2350). See [transcript 01](transcripts/01-user-delegation.md).

### Machine-to-machine with the client credentials extension

Nightly job no get user. E prove its own identity with signed client
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) and e use
the `client_credentials` grant. No browser and no consent screen dey involved.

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

See [transcript 02](transcripts/02-client-credentials.md). E also show
`notes-indexer`, another service wey dey authenticate with client secret.

### Enterprise-managed authorization

Alice don already sign in to AI agent through her company IdP, so the agent
get her ID token. The agent ask the IdP to exchange that ID token for
Identity Assertion JWT Authorization Grant (ID-JAG) using token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Then e present
the ID-JAG to MCP authorization server with JWT bearer grant. Alice no see
consent screen, and IdP policy decide wetin the agent fit do.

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

See [transcript 03](transcripts/03-enterprise-managed-authorization.md). The
last request send ID-JAG straight to MCP server, wey reject am.

## Read the issuer and audience of each token

### Issuers and audiences for the ID-JAG exchange

Three tokens, two issuers, three audiences. Each token only work for the
next hop. The labels na the real claim values from the fixture, and one test
compare dem with the tokens wey dey pass for network.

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

- The **ID token**'audience na the SSO client (`notes-agent-sso`). E prove say
  Alice sign in to the agent. E no good anywhere else.
- The **ID-JAG**'audience na the MCP authorization server issuer. The EMA
  specification talk say the token exchange `audience` "**MUST** be the issuer
  identifier of the Resource Authorization Server", and the `resource`, if dem set am,
  "**MUST** be the Resource Identifier of the MCP Server"
  ([EMA section 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- The **access token**'audience na the MCP server. The authorization server
  "**MUST**" restrict am "to the MCP Server identified by the `resource` claim
  in the ID-JAG" (EMA section 5.1).

The MCP server only accept `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) from its own
authorization server, with itself as the audience. Na why e no ever accept
ID-JAG, even though Alice na the subject for both.

### Issuers and audiences for the client credentials contract

For M2M, the client issue its own assertion, and no user dey anywhere.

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

The client credentials extension talk say the assertion `iss` and `sub` must be the
client ID, and its `aud` must be the authorization server issuer identifier "as
the only value", no be the token endpoint URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
The fixture reject assertion wey address to the token endpoint, and e
reject assertion wey dem replay.

### Every token for the lab

| Token | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | E act for | Who check am |
| --- | --- | --- | --- | --- | --- |
| User delegation access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, through `notes-desktop` | MCP server A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nobody. E prove the client identity. | MCP authorization server |
| Client credentials access token | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | The service itself | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, as she dey sign in to the agent | The agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, through `notes-agent` | MCP authorization server |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, through `notes-agent` | MCP server A |

Token for server B go fail for server A, and token wey get both
servers for its audience go fail too, plus token from tenant 2, token wey name the root issuer
`https://auth.example.com`, and expired token. Each one dey get
`401 invalid_token`.

## Service identity versus user delegation

Both extensions skip the browser, so e easy to mix dem up. The difference na
who the token dey talk about. For here, `notes-indexer` dey use client credentials and
`notes-agent` dey use EMA against the same notes server.

| Question | Client credentials (service identity) | Enterprise-managed authorization (user delegation) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Who start am | Scheduled job, with no user present | Alice, through AI agent wey she don sign in to |
| Who vouch for the caller | The client itself, with secret or signed assertion | The enterprise IdP, with ID-JAG about Alice |
| Grant for the MCP authorization server | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser redirect | None | None. The agent no ever visit the MCP authorization server authorization endpoint. |
| Access token `sub` | `notes-indexer`, the client | `00u-alice`, the user |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Who set the limit for scopes | The authorization server allowance for that client (`notes:read`) | IdP policy for the user group, then the authorization server |
| `list_my_notes` (dey act for user) | 403 `user_delegation_required` | 200, dey act for `00u-alice` |
| `index_stats` (service tool) | 200, no user: service dey act as itself | 200, dey act for `00u-alice` |
| Refresh token | Nothing. Request new token wit di same credentials. | Nothing. Get fresh ID-JAG from di IdP. |

Token wey client credentials give get `sub` wey equal `client_id`. Di notes server
dey treat am as “no user” and dey reject tools wey dey act for person. Na server
policy for dis lab, no be rule from di extension. Na your server go decide which
tools service fit call. No ever make client ID wey just happen to match user
subject act as dat user; di authorization server for dis lab no go
register dat kind client.

Policy still dey work di same way through EMA. Bob dey sales, so di IdP give am
`notes:read` only. Wen `create_note` ask for `notes:write`, di agent step
up, di IdP still talk say na read only, and di agent stop wit
`403 insufficient_scope` instead of trying again.

## Negotiate di extension, and fall back wen e no dey

Extensions na opt-in: “Extensions na opt-in and dem no dey active by default”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Each side dey state wetin e support:

- Di client dey list di extension for each request
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Di
  transcripts show am for every `tools/call`.
- For EMA, di client dey check di MCP authorization server metadata for
  `urn:ietf:params:oauth:grant-profile:id-jag` inside
  `authorization_grant_profiles_supported` (EMA section 6), and di IdP
  metadata for `urn:ietf:params:oauth:token-type:id-jag` inside
  `identity_chaining_requested_token_types_supported`.
- For client credentials, di authorization server dey list `client_credentials`
  inside `grant_types_supported`. MCP server fit still advertise di extension for
  im `server/discover` capabilities, wey di extension call optional but
  e recommend am.

Wen one side no support extension, “di side wey support am need to
either fall back to core protocol behaviour or reject di request wit
error wey fit di situation, if di extension na must-have”
([Graceful degradation](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Di lab dey test both outcomes:

| Situation | Wetin di client dey do | Access wey dem grant |
| --- | --- | --- |
| Di authorization server no advertise di ID-JAG profile, and di agent get fallback | E use di core authorization code flow. E no ever call di IdP. | Di same `notes:read` wey e for ask for |
| Di same, but di agent require EMA | E raise `ExtensionUnavailable` before e send any token request | Nothing |
| Di authorization server no support `client_credentials` | E raise `ExtensionUnavailable`. E no send any credentials. | Nothing |
| Di MCP server no advertise di client credentials extension | E still work: na di authorization server metadata dey decide | `reports:read` only |

Fallback no ever mean say make you ask for more. Di fallback client dey request di
scopes wey di MCP server name, no be anything wey di extension for allow. See
[transcript 04](transcripts/04-extension-not-advertised.md).

## Find metadata for issuer wey get path

Tenant 1 issuer get path: `https://auth.example.com/tenant1`. Two
ways dey to put `/.well-known/` name inside URL like dat:

- **Path insertion** dey put di well-known name between host and path.
- **Path appending** dey add di well-known name after di path.

For issuer URLs wey get path parts, “clients **MUST** try endpoints for di
following priority order”
([Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0 authorization server metadata wit path insertion:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect discovery wit path insertion:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect discovery wit path appending:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

For issuer wey no get path, like di IdP, di client dey try
`/.well-known/oauth-authorization-server` and den
`/.well-known/openid-configuration` for di root.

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

Di fixture fit serve Tenant 1 metadata for any of di three URLs. E still
serve decoy for di host root wey name issuer `https://auth.example.com`
and offer `notes:admin` scope. Di client stop for di first `200`, and e no ever
request di root URL, and e dey reject any document wey `issuer` no exactly match
di issuer wey e look up. Di specification talk say if di issuers no match,
“di client **MUST NOT** use di metadata”. Di MCP Python SDK dey build di same
list, and one test dey compare di two. See
[transcript 05](transcripts/05-pathful-issuer-discovery.md), where di first two
URLs return `404`.

## No depend on refresh token

Di [refresh token rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) dey give clients permission, no be promise. Client "**MAY** add
`offline_access` to di `scope` parameter” wen di authorization server list
am for `scopes_supported`, and e "**MUST NOT** assume say dem go
give am; di AS still get di choice”. MCP servers "**SHOULD NOT**" list
`offline_access` inside dia protected resource metadata.

Tenant 1 dey list `offline_access` and di `refresh_token` grant, but for dis
scenario e choose not to issue one. E grant `notes:read` and drop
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

Di client no try again wit extra scopes, and e no send refresh
request wey e no get token for. Wen di access token expire, e authorize again
wit exactly di scopes wey e ask for di first time. See
[transcript 06](transcripts/06-refresh-token-declined.md).

Two related rules dey apply everywhere for di lab:

- Refresh no dey widen scope. If refresh request ask for more dan di
  original grant, e go get `invalid_scope`
  ([RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  refresh token no fit move go another resource, and each rotated refresh
  token fit work only once. If you want more scope, you must ask di user again.
- EMA access tokens no come wit refresh token. Di authorization server
  “SHOULD NOT return a Refresh Token” for ID-JAG, and di client go get new
  ID-JAG wen di access token expire
  ([ID-JAG section 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Check three different issuers

“Issuer” dey come up for three separate checks, and each one dey stop different
attack:

| Check | Wetin to compare | Against | Rule | Wetin to do if dem no match |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` for di metadata document | Di issuer wey you use build di URL | [RFC 8414 section 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | No use di metadata |
| Authorization response issuer | `iss` for di redirect back to your app | Di issuer wey you send di user go | [RFC 9207 section 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | No redeem di code, and no show di error |
| Access token issuer | `iss` claim for di token | Di MCP server own authorization server | [RFC 9068 section 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Di second check dey stop mix-up attack, where malicious authorization server
dey trick your app make e send another server code give am. MCP clients "**MUST**
apply di validation wey dey RFC9207 Section 2.4 before dem transmit di
authorization code go any token endpoint”, and dem dey compare am as simple string
comparison, without changing case or normalizing slash for di end
([Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` for response | Wetin client go do |
| --- | --- | --- |
| `true` | Present | Compare am wit di issuer wey dem record |
| `true` | No dey present | Reject di response |
| `false` or no dey present | Present | Compare am wit di issuer wey dem record |
| `false` or no dey present | No dey present | Continue |

Di lab tests dey run every row for dat table against di MCP Python SDK
`validate_authorization_response_iss`, and dem dey check say mismatch dey stop di
client before any token request. Di TypeScript sample for
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) get di same
checks inside
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer mismatch must stop before token exchange”.

> [!WARNING]
> Subject for token no tell you who issue am. ID-JAG and di access
> token both concern `00u-alice`. Always check `iss`, `aud`, and `typ`
> together, and trust only issuers wey you configure.

## Register once for each authorization server

Clients wey support every option "**SHOULD**" register for dis order
([Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Client information wey dem register beforehand for dat authorization server.
2. A Client ID Metadata Document (CIMD), wen di authorization server set
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), wey dem deprecate but keep for
   backwards compatibility.
4. Ask di user.

Credentials belong to di authorization server wey issue dem. Clients
"**MUST** connect those credentials to di specific authorization server
wey issue dem, using di authorization server `issuer` identifier”, and
"**MUST NOT** use client credentials again from another authorization server”
(same page, Authorization Server Binding).

Inside [transcript 07](transcripts/07-client-registration.md), di notes server
dey move from tenant 1 go tenant 2. Three desktop clients get `notes-desktop`,
wey tenant 1 issue, so none of dem send am go tenant 2:

- Di CIMD client dey use im HTTPS client ID, wey dey work for any authorization
  server wey support CIMD. E no ever call di registration endpoint.
- A DCR client wey leave out `application_type` go get rejected, because OIDC
  dey treat am as `web` and a `web` app no fit use loopback redirect URI. DCR
  clients "**MUST** specify redirect URI wey fit di situation `application_type`".
- A DCR client wey send `application_type: "native"` go succeed, and e go store di
  new client ID under tenant 2 issuer.

DCR no fit create service identity too. Di authorization server for dis
lab dey register only public clients wit di `authorization_code` and
`refresh_token` grants, and CIMD document no fit give itself
`client_credentials`.

## Send request metadata wey server fit check

Every MCP request for di transcripts get `Mcp-Method` and `Mcp-Name`
headers together wit di JSON-RPC body
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Di fixture MCP server dey check di token, then e dey reject request wey headers
no match wetin dey inside body wit HTTP `400` and JSON-RPC error `-32020`, before e
run any tool. Di
client dey send im protocol version and client info inside `_meta` for every
request too, because no session dey remember dem.

## Run di lab

Follow di [Python solution](solution/python/README.md) to set am up, then run di
demo from `solution/python`:

```powershell
python -W error demo.py
```

Di demo dey run eight scenarios and print one JSON report. Di committed HTTP
transcripts show di same requests as dem pass for di wire:

| Transcript | Wetin to look for |
| --- | --- |
| [01 User delegation](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` for di redirect, step-up to `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion, `sub` equals `client_id`, `403 user_delegation_required` |
| [03 Enterprise-managed authorization](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`, JWT bearer grant, di MCP server reject ID-JAG |
| [04 Extension no dey advertised](transcripts/04-extension-not-advertised.md) | No IdP request, fallback to authorization code flow |
| [05 Pathful issuer discovery](transcripts/05-pathful-issuer-discovery.md) | Two `404` answers, then metadata for di third URL |
| [06 Dem reject refresh token](transcripts/06-refresh-token-declined.md) | `offline_access` dem request, `notes:read` dem grant am, re-authorize |
| [07 Client registration](transcripts/07-client-registration.md) | CIMD, one DCR request wey dem reject, then `application_type` `native` |

### Wetin we expect make come out

Dem shorten the report for here: dem comot some keys, and every value wey dem show
match the demo exactly. One test dey check this block against `demo.py`.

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

## Check say e dey work

From `solution/python`run:

```powershell
python -W error -m pytest -q
```

Expect 33 tests to pass. Every test end with one audit wey read the request
log, check every token wey dem issue or accept, and compare am with
limits wey dem take from configuration: the scopes wey each MCP server define, each
service allowance, and each group IdP policy. Dem still check refresh
against the grant wey e come from. So no test fit pass while any flow dey quietly
increase access, and one meta-test prove say the audit catch every kind of increase.

| Wetin dem dey check | Test |
| --- | --- |
| Issuers and audiences for the ID-JAG exchange diagram match real tokens | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuers and audiences for the client credentials contract diagram match real tokens | `test_c1_client_credentials_contract_issuers_and_audiences` |
| The table wey show service identity versus user delegation match the fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Na local metadata only, with sockets off | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer wey get path: insertion, then appending, in SEP-2351 order | `test_c4_pathful_issuer_insertion_then_appending_order` |
| The authorization server reject one refresh token, and the client re-authorize with the same scopes | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| User delegation with PKCE and `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Three different audiences, and the MCP server no dey ever accept ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Dem reject token wey get wrong audience | `test_wrong_audience_token_rejected` |
| Fallback when EMA no dey advertised | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials no dey supported | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` Dem reject mismatch before the token request | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Three issuer checks dey different | `test_three_issuer_checks_are_distinct` |
| Refresh no dey ever increase scope | `test_refresh_never_broadens_scope` |
| EMA renew with new ID-JAG, no be refresh token | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| The authorization server reject bad ID-JAGs: wrong `aud`, `resource`, `client_id`, `typ`, or signing key, expired, no subject, or scope wey pass the ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| The IdP apply group policy and audience rules for token exchange | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials no pass each service allowance | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Both token endpoints reject multiple client authentication methods with HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` and `Mcp-Name` must match the body | `test_mcp_request_headers_must_match_body` |
| Credentials wey dem key by issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registration order, CIMD, and DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| The MCP Python SDK providers dey work with the fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| The audit catch when access increase | `test_audit_detects_each_kind_of_broadening` |
| The transcripts and this README match the fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

The [TypeScript port](solution/typescript/README.md) dey run tests with the
same audit. From `solution/typescript`run `npm ci`, `npm run build`, and
`npm test`. Dem cover the three audiences, the wrong-audience rejection, the
fallback and how e fail cleanly, the RFC 9207 `iss` mismatch, the rejected
refresh token, discovery wey get path, and credentials wey dem key by issuer.

## Try am with one real tenant

To repeat the lab against one real identity provider, check the metadata wey e publish
first. Look for `authorization_grant_profiles_supported` for the MCP
authorization server and `identity_chaining_requested_token_types_supported`
for the IdP. If either one no dey, the provider no support EMA and your
client suppose fall back like transcript 04. Then compare the decoded tokens
with the table for [Every token for the lab](#every-token-in-the-lab).

> [!NOTE]
> Dem never run this lab against Microsoft Entra ID, Okta, or any other
> hosted IdP. Whether any provider dey issue ID-JAGs, and which claims e dey include,
> **NO DEM VERIFY** for here. The [Entra ID lesson](../mcp-security-entra/README.md)
> show one user delegation setup wey dey work with real tenant.

## Wetin this lab no verify

These things dey outside wetin the tests run, and dem mark each one as **NO DEM VERIFY**:

- How real identity providers dey behave, including Microsoft Entra ID and Okta.
- Real networking and TLS. All requests na function calls wey happen inside the process.
- Parts of the Python lab wey the TypeScript port no repeat, like
  the SDK provider tests and CIMD and DCR registration. The README list dem.
- Markdown linting and Mermaid rendering for this README.
- Full MCP server conformance. The fixture server answer `tools/call` only.
  The capabilities object na the one wey a `server/discover` result fit carry,
  but e no serve the `server/discover` method.
- SAML assertions or IdP refresh tokens as the subject for token exchange.
- Production key management. The fixtures generate temporary keys when dem start.

## How this one relate to other lessons

- [MCP security](../../02-Security/README.md) introduce OAuth for MCP and get
  the TypeScript CIMD and DCR sample.
- [Entra ID](../mcp-security-entra/README.md) issue general Entra access
  tokens for user delegation. E no show the ID-JAG exchange.
- [OAuth 2.0 demo](../mcp-oauth2-demo/README.md) run Spring authorization
  server with `client_credentials`. E come before the client credentials
  extension contract, like the client assertion audience.

## Source provenance

Dem check am on 2026-12-03 against the published pages wey dey below. Dem list both authorization
extensions as **Stable** inside the
[extensions overview](https://modelcontextprotocol.io/extensions/overview).

### Sources wey set the rules

| Topic | Source | Status |
| --- | --- | --- |
| EMA: token exchange `audience` and `resource` (MUST), access token audience (MUST), discovery through `authorization_grant_profiles_supported` | [EMA overview](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) sections 4, 5.1, 6 | SEP-990, Stable |
| ID-JAG format, `typ` `oauth-id-jag+jwt`, no refresh token (SHOULD NOT), IdP metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) sections 4.4.1, 4.4.3, 7 | IETF Internet-Draft |
| Client credentials: assertion `iss`, `sub`, and `aud` (issuer only), client capability inside `_meta`, optional server advertisement | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stable |
| Extensions na opt-in; use fallback or reject am if e no support am | [Extensions overview](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Current |
| Order for issuer discovery wey get path (MUST), metadata issuer wey match exactly (MUST) | [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), no assume say refresh token dey (MUST NOT), e no dey for resource metadata (SHOULD NOT) | [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up dey request all the scopes put together | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Authorization response `iss` validation (MUST), no normalization (MUST NOT) | [Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registration order (SHOULD), `application_type` (MUST), credentials wey dem key by issuer (MUST) | [Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR don obsolete |
| Refresh no fit increase scope | [RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata URLs and issuer must match | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) sections 3.1 and 3.3 | RFC |
| Access token `typ` `at+jwt` and `iss` and `aud` checks | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) section 4 | RFC |
| Token exchange, JWT bearer grant and client assertions, PKCE, resource indicators, protected resource metadata | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Lab practice, e no be specification

- The `user_delegation_required` error and the rule say service tokens no fit
  call user tools na server policy for this lab.
- The IdP group policy, scope allowances for each service, and wetin the
  authorization server choose to drop `offline_access` na settings for the fixtures.
- To authorize again with the same scopes after dem reject refresh token na safe
  practice wey follow the MUST NOT wey dey above. The specification no
  talk wetin the client suppose do next.
- To refuse client ID wey match user subject, reject assertions wey dem replay,
  and limit assertion lifetime to 300 seconds na ways to make security strong
  we choose.
- `X-Fixture-User` dey stand for browser session. Real authorization servers
  dey use cookies and sign-in page.

Go back to [Advanced topics](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->