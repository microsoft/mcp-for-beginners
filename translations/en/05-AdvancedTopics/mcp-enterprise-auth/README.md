# Who issued this token, and for whom?

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Every access token answers two questions: who issued it, and who it's for. In
this lab you run three ways of getting a token for an MCP server, side by side,
against local fixtures. Then you read each token's issuer (`iss`), subject
(`sub`), and audience (`aud`), and you watch the servers reject tokens that
answer either question wrongly.

Think of an office building. A **visitor badge** is user delegation: reception
prints it for one guest, for one floor, after the guest signs in. A **delivery
van pass** is client credentials: it lets a vehicle in, but no person is behind
it, so it can't open anyone's office. An **employee badge** issued by head
office is Enterprise-Managed Authorization (EMA): head office vouches for the
employee, and the local reception swaps that letter for a floor badge. Nobody
uses head office's letter to open a door directly.

The lab covers two Stable authorization extensions, one change to how clients
find metadata, and the checks that keep tokens from being misused:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  for issuers with a path (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  that an authorization server may decline to issue (SEP-2207)
- Authorization response issuer checks
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), and client
  credentials kept per issuer

> [!IMPORTANT]
> Everything here is a teaching fixture. The identity provider, authorization
> servers, and MCP servers are Python objects that sign tokens with throwaway
> ES256 keys and a fixed clock. Requests never leave the process. Don't copy the
> fixtures into production. Use your identity provider and the MCP SDK instead.

## Learning objectives

- Draw the three flows: user delegation with authorization code and PKCE,
  machine-to-machine (M2M) with the client credentials extension, and the EMA
  exchange of an identity assertion for an access token.
- Name the issuer, subject, and audience of every token in each flow, and
  explain why the ID token, the ID-JAG, and the access token have three
  different audiences.
- Contrast a service identity with a user delegated through the enterprise
  identity provider (IdP).
- Detect when an authorization server doesn't advertise an extension, and fall
  back to the core flow or fail cleanly.
- Build the metadata URLs for an issuer with a path, in the order MCP requires.
- Handle an authorization server that declines to issue a refresh token,
  without asking for more access.
- Tell the three issuer checks apart: metadata issuer, authorization response
  issuer, and access token issuer.
- Keep client credentials keyed by authorization server issuer, and register in
  the recommended order.

## Prerequisites

Read the OAuth sections of [MCP security](../../02-Security/README.md). The
[Entra ID lesson](../mcp-security-entra/README.md) and the
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) show a real tenant and a Spring
authorization server. This lab doesn't need either.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | None; TypeScript `6.0.3` for the build | [TypeScript solution](solution/typescript/README.md) |
| HTTP | Any Markdown viewer | None | [Transcripts](#run-the-lab) |

No cloud resources, accounts, or network access are needed. The TypeScript
port runs the core contract with the same local issuers. It doesn't repeat
every Python test; see its README.

Plan for 60 to 90 minutes.

## Meet the parties

| Party | Identifier | Role |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | Signs users in and issues ID tokens and ID-JAGs |
| MCP authorization server, tenant 1 | `https://auth.example.com/tenant1` | Issues access tokens for both MCP servers. Its issuer has a path. |
| MCP authorization server, tenant 2 | `https://auth.example.com/tenant2` | Used only when the notes server moves |
| MCP server A | `https://mcp.example.com/notes` | Notes tools: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | Reports tool: `nightly_summary` |
| Users | `00u-alice` (finance), `00u-bob` (sales) | Enterprise policy gives finance read and write, sales read only |

The clients are `notes-desktop` (a desktop app a user signs in to),
`notes-agent` (an AI agent the enterprise IdP vouches for), and two services
with no user: `notes-indexer` and `nightly-report-bot`.

## Three ways to get an access token

### User delegation with authorization code and PKCE

This is the core MCP flow. Alice uses a desktop app. The app sends her browser
to the MCP authorization server with a PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) and a `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) naming the
MCP server. The access token that comes back is about Alice and for that one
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

When `create_note` returns `403 insufficient_scope`, the app runs the
[step-up flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
and asks for the union of what it asked for before and what the challenge
names (SEP-2350). See [transcript 01](transcripts/01-user-delegation.md).

### Machine to machine with the client credentials extension

A nightly job has no user. It proves its own identity with a signed client
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) and uses
the `client_credentials` grant. There's no browser and no consent screen.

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

See [transcript 02](transcripts/02-client-credentials.md). It also shows
`notes-indexer`, a second service that authenticates with a client secret.

### Enterprise-managed authorization

Alice already signed in to an AI agent through her company's IdP, so the agent
holds her ID token. The agent asks the IdP to exchange that ID token for an
Identity Assertion JWT Authorization Grant (ID-JAG) using token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Then it presents
the ID-JAG to the MCP authorization server with the JWT bearer grant. Alice sees
no consent screen, and the IdP's policy decides what the agent may do.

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

See [transcript 03](transcripts/03-enterprise-managed-authorization.md). Its
last request sends the ID-JAG straight to the MCP server, which rejects it.

## Read each token's issuer and audience

### Issuers and audiences in the ID-JAG exchange

Three tokens, two issuers, three audiences. Each token is only good at the
next hop. The labels are the real claim values from the fixture, and a test
compares them with the tokens on the wire.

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

- The **ID token**'s audience is the SSO client (`notes-agent-sso`). It proves
  Alice signed in to the agent. It's no good anywhere else.
- The **ID-JAG**'s audience is the MCP authorization server's issuer. The EMA
  specification says the token exchange `audience` "**MUST** be the issuer
  identifier of the Resource Authorization Server", and the `resource`, if set,
  "**MUST** be the Resource Identifier of the MCP Server"
  ([EMA section 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- The **access token**'s audience is the MCP server. The authorization server
  "**MUST**" restrict it "to the MCP Server identified by the `resource` claim
  in the ID-JAG" (EMA section 5.1).

The MCP server accepts only `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) from its own
authorization server, with itself as the audience. That's why it never accepts
an ID-JAG, even though Alice is the subject of both.

### Issuers and audiences in the client credentials contract

In M2M, the client issues its own assertion, and there's no user anywhere.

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

The client credentials extension says the assertion's `iss` and `sub` are the
client ID, and its `aud` is the authorization server's issuer identifier "as
the only value", not the token endpoint URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
The fixture rejects an assertion addressed to the token endpoint, and it
rejects a replayed assertion.

### Every token in the lab

| Token | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | Acts for | Checked by |
| --- | --- | --- | --- | --- | --- |
| User delegation access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, through `notes-desktop` | MCP server A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nobody. It proves the client's identity. | MCP authorization server |
| Client credentials access token | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | The service itself | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, signing in to the agent | The agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, through `notes-agent` | MCP authorization server |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, through `notes-agent` | MCP server A |

A token for server B is rejected at server A, and so is a token with both
servers in its audience, a token from tenant 2, a token naming the root issuer
`https://auth.example.com`, and an expired token. Each gets
`401 invalid_token`.

## Service identity versus user delegation

Both extensions skip the browser, so they're easy to confuse. The difference is
who the token is about. Here, `notes-indexer` uses client credentials and
`notes-agent` uses EMA against the same notes server.

| Question | Client credentials (service identity) | Enterprise-managed authorization (user delegation) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Who starts it | A scheduled job, with no user present | Alice, through an AI agent she's signed in to |
| Who vouches for the caller | The client itself, with a secret or a signed assertion | The enterprise IdP, with an ID-JAG about Alice |
| Grant at the MCP authorization server | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser redirect | None | None. The agent never visits the MCP authorization server's authorization endpoint. |
| Access token `sub` | `notes-indexer`, the client | `00u-alice`, the user |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Who caps the scopes | The authorization server's allowance for that client (`notes:read`) | IdP policy for the user's group, then the authorization server |
| `list_my_notes` (acts for a user) | 403 `user_delegation_required` | 200, acting for `00u-alice` |
| `index_stats` (service tool) | 200, no user: the service acts as itself | 200, acting for `00u-alice` |
| Refresh token | None. Request a new token with the same credentials. | None. Get a fresh ID-JAG from the IdP. |

A client credentials token has `sub` equal to `client_id`. The notes server
treats that as "no user" and refuses tools that act for one. That's a server
policy in this lab, not a rule from the extension. Your server decides which
tools a service may call. Never let a client ID that happens to match a user's
subject act as that user; the authorization server in this lab refuses to
register such a client.

Policy works the same way through EMA. Bob is in sales, so the IdP gives him
`notes:read` only. When `create_note` asks for `notes:write`, the agent steps
up, the IdP still says read only, and the agent stops with
`403 insufficient_scope` instead of retrying.

## Negotiate the extension, and fall back when it's missing

Extensions are opt-in: "Extensions are opt-in and never active by default"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Each side states what it supports:

- The client lists the extension in each request's
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. The
  transcripts show it on every `tools/call`.
- For EMA, the client checks the MCP authorization server's metadata for
  `urn:ietf:params:oauth:grant-profile:id-jag` in
  `authorization_grant_profiles_supported` (EMA section 6), and the IdP's
  metadata for `urn:ietf:params:oauth:token-type:id-jag` in
  `identity_chaining_requested_token_types_supported`.
- For client credentials, the authorization server lists `client_credentials`
  in `grant_types_supported`. An MCP server can also advertise the extension in
  its `server/discover` capabilities, which the extension calls optional but
  recommended.

When one side doesn't support an extension, "the supporting side needs to
either fall back to core protocol behavior or reject the request with an
appropriate error if the extension is mandatory"
([Graceful degradation](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
The lab tests both outcomes:

| Situation | What the client does | Access granted |
| --- | --- | --- |
| The authorization server doesn't advertise the ID-JAG profile, and the agent has a fallback | Uses the core authorization code flow. It never calls the IdP. | The same `notes:read` it would have asked for |
| The same, but the agent requires EMA | Raises `ExtensionUnavailable` before sending any token request | Nothing |
| The authorization server doesn't support `client_credentials` | Raises `ExtensionUnavailable`. No credentials are sent. | Nothing |
| The MCP server doesn't advertise the client credentials extension | Still works: the authorization server metadata decides | `reports:read` only |

Falling back never means asking for more. The fallback client requests the
scopes the MCP server named, not anything the extension might have allowed. See
[transcript 04](transcripts/04-extension-not-advertised.md).

## Find a pathful issuer's metadata

Tenant 1's issuer has a path: `https://auth.example.com/tenant1`. There are two
ways to put a `/.well-known/` name into a URL like that:

- **Path insertion** puts the well-known name between the host and the path.
- **Path appending** adds the well-known name after the path.

For issuer URLs with path components, "clients **MUST** try endpoints in the
following priority order"
([Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0 authorization server metadata with path insertion:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect discovery with path insertion:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect discovery with path appending:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

For an issuer without a path, such as the IdP, the client tries
`/.well-known/oauth-authorization-server` and then
`/.well-known/openid-configuration` at the root.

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

The fixture can serve tenant 1's metadata at any of the three URLs. It also
serves a decoy at the host root that names issuer `https://auth.example.com`
and offers a `notes:admin` scope. The client stops at the first `200`, never
requests the root URL, and refuses any document whose `issuer` isn't exactly
the issuer it looked up. The specification says that if the issuers differ,
"the client **MUST NOT** use the metadata". The MCP Python SDK builds the same
list, and a test compares the two. See
[transcript 05](transcripts/05-pathful-issuer-discovery.md), where the first two
URLs return `404`.

## Don't count on a refresh token

The [refresh token rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) give clients permission, not a promise. A client "**MAY** add
`offline_access` to the `scope` parameter" when the authorization server lists
it in `scopes_supported`, and it "**MUST NOT** assume refresh tokens will be
issued; the AS retains discretion". MCP servers "**SHOULD NOT**" list
`offline_access` in their protected resource metadata.

Tenant 1 lists `offline_access` and the `refresh_token` grant, but in this
scenario it declines to issue one. It grants `notes:read` and drops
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

The client doesn't retry with extra scopes, and it doesn't send a refresh
request it has no token for. When the access token expires, it authorizes again
with exactly the scopes it asked for the first time. See
[transcript 06](transcripts/06-refresh-token-declined.md).

Two related rules hold everywhere in the lab:

- A refresh never broadens scope. A refresh request that asks for more than the
  original grant gets `invalid_scope`
  ([RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  a refresh token can't move to another resource, and each rotated refresh
  token works once. More scope always means asking the user again.
- EMA access tokens come with no refresh token. The authorization server
  "SHOULD NOT return a Refresh Token" for an ID-JAG, and the client gets a new
  ID-JAG when the access token expires
  ([ID-JAG section 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Check three different issuers

"Issuer" comes up in three separate checks, and each one stops a different
attack:

| Check | Compare | Against | Rule | On mismatch |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` in the metadata document | The issuer you built the URL from | [RFC 8414 section 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Don't use the metadata |
| Authorization response issuer | `iss` on the redirect back to your app | The issuer you sent the user to | [RFC 9207 section 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Don't redeem the code, and don't show the error |
| Access token issuer | `iss` claim in the token | The MCP server's own authorization server | [RFC 9068 section 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

The second check stops a mix-up attack, where a malicious authorization server
tricks your app into sending another server's code to it. MCP clients "**MUST**
apply the validation in RFC9207 Section 2.4 before transmitting the
authorization code to any token endpoint", and they compare with simple string
comparison, with no case folding or trailing-slash normalization
([Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` in response | Client action |
| --- | --- | --- |
| `true` | Present | Compare to the recorded issuer |
| `true` | Absent | Reject the response |
| `false` or absent | Present | Compare to the recorded issuer |
| `false` or absent | Absent | Proceed |

The lab's tests run every row of that table against the MCP Python SDK's
`validate_authorization_response_iss`, and they check that a mismatch stops the
client before any token request. The TypeScript sample in
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) has the same
checks in
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"issuer mismatch must stop before token exchange".

> [!WARNING]
> A token's subject doesn't tell you who issued it. The ID-JAG and the access
> token are both about `00u-alice`. Always check `iss`, `aud`, and `typ`
> together, and trust only the issuers you configured.

## Register once per authorization server

Clients that support every option "**SHOULD**" register in this order
([Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Pre-registered client information for that authorization server.
2. A Client ID Metadata Document (CIMD), when the authorization server sets
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), which is deprecated and kept for
   backwards compatibility.
4. Ask the user.

Credentials belong to the authorization server that issued them. Clients
"**MUST** associate those credentials with the specific authorization server
that issued them, keyed by the authorization server's `issuer` identifier", and
"**MUST NOT** reuse client credentials from a different authorization server"
(same page, Authorization Server Binding).

In [transcript 07](transcripts/07-client-registration.md), the notes server
moves from tenant 1 to tenant 2. Three desktop clients hold `notes-desktop`,
which tenant 1 issued, so none sends it to tenant 2:

- The CIMD client uses its HTTPS client ID, which works at any authorization
  server that supports CIMD. It never calls the registration endpoint.
- A DCR client that leaves out `application_type` is rejected, because OIDC
  treats it as `web` and a `web` app can't use a loopback redirect URI. DCR
  clients "**MUST** specify an appropriate `application_type`".
- A DCR client that sends `application_type: "native"` succeeds, and stores the
  new client ID under tenant 2's issuer.

DCR can't create a service identity either. The authorization server in this
lab registers only public clients with the `authorization_code` and
`refresh_token` grants, and a CIMD document can't give itself
`client_credentials`.

## Send request metadata the server can check

Every MCP request in the transcripts carries `Mcp-Method` and `Mcp-Name`
headers alongside the JSON-RPC body
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
The fixture MCP server checks the token, then rejects a request whose headers
disagree with its body with HTTP `400` and JSON-RPC error `-32020`, before it
runs any tool. The
client also sends its protocol version and client info in `_meta` on every
request, because no session remembers them.

## Run the lab

Follow the [Python solution](solution/python/README.md) to set up, then run the
demo from `solution/python`:

```powershell
python -W error demo.py
```

The demo runs eight scenarios and prints one JSON report. The committed HTTP
transcripts show the same requests on the wire:

| Transcript | What to look for |
| --- | --- |
| [01 User delegation](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` on the redirect, step-up to `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion, `sub` equals `client_id`, `403 user_delegation_required` |
| [03 Enterprise-managed authorization](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`, JWT bearer grant, ID-JAG rejected by the MCP server |
| [04 Extension not advertised](transcripts/04-extension-not-advertised.md) | No IdP request, fallback to the authorization code flow |
| [05 Pathful issuer discovery](transcripts/05-pathful-issuer-discovery.md) | Two `404` answers, then metadata at the third URL |
| [06 Refresh token declined](transcripts/06-refresh-token-declined.md) | `offline_access` requested, `notes:read` granted, re-authorization |
| [07 Client registration](transcripts/07-client-registration.md) | CIMD, a rejected DCR request, then `application_type` `native` |

### Expected output

The report is abridged here: some keys are left out, and every value shown
matches the demo exactly. A test checks this block against `demo.py`.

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

## Verify the behavior

From `solution/python`, run:

```powershell
python -W error -m pytest -q
```

Expect 33 passing tests. Every test ends with an audit that reads the request
log, verifies each token that was issued or accepted, and checks it against
limits taken from configuration: the scopes each MCP server defines, each
service's allowance, and each group's IdP policy. A refresh is also checked
against the grant it came from. So no test can pass while some flow quietly
widens access, and a meta-test proves the audit catches each kind of widening.

| Criterion | Test |
| --- | --- |
| Issuers and audiences in the ID-JAG exchange diagram match real tokens | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuers and audiences in the client credentials contract diagram match real tokens | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Service identity versus user delegation table matches the fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Only local metadata, with sockets disabled | `test_c3_all_metadata_comes_from_local_fixtures` |
| Pathful issuer: insertion, then appending, in SEP-2351 order | `test_c4_pathful_issuer_insertion_then_appending_order` |
| The authorization server declines a refresh token, and the client re-authorizes with the same scopes | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| User delegation with PKCE and `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Three distinct audiences, and the MCP server never accepts an ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| A wrong-audience token is rejected | `test_wrong_audience_token_rejected` |
| Fallback when EMA isn't advertised | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials not supported | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` mismatch is rejected before the token request | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Three issuer checks are distinct | `test_three_issuer_checks_are_distinct` |
| A refresh never broadens scope | `test_refresh_never_broadens_scope` |
| EMA renews with a new ID-JAG, not a refresh token | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| The authorization server rejects bad ID-JAGs: wrong `aud`, `resource`, `client_id`, `typ`, or signing key, expired, no subject, or a scope beyond the ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| The IdP applies group policy and the audience rules at token exchange | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials stay within each service's allowance | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Both token endpoints reject multiple client authentication methods with HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` and `Mcp-Name` must match the body | `test_mcp_request_headers_must_match_body` |
| Credentials keyed by issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registration order, CIMD, and DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| The MCP Python SDK providers work against the fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| The audit catches broadening | `test_audit_detects_each_kind_of_broadening` |
| The transcripts and this README match the fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

The [TypeScript port](solution/typescript/README.md) runs tests with the
same audit. From `solution/typescript`, run `npm ci`, `npm run build`, and
`npm test`. They cover the three audiences, the wrong-audience rejection, the
fallback and its clean failure, the RFC 9207 `iss` mismatch, the declined
refresh token, pathful discovery, and credentials keyed by issuer.

## Try it with a real tenant

To repeat the lab against a real identity provider, check its published
metadata first. Look for `authorization_grant_profiles_supported` on the MCP
authorization server and `identity_chaining_requested_token_types_supported`
on the IdP. If either is missing, the provider doesn't support EMA and your
client should fall back as in transcript 04. Then compare the decoded tokens
with the table in [Every token in the lab](#every-token-in-the-lab).

> [!NOTE]
> This lab hasn't been run against Microsoft Entra ID, Okta, or any other
> hosted IdP. Whether a given provider issues ID-JAGs, and with which claims, is
> **UNVERIFIED** here. The [Entra ID lesson](../mcp-security-entra/README.md)
> shows a working user delegation setup with a real tenant.

## What this lab doesn't verify

These are outside what the tests ran, and each is marked **UNVERIFIED**:

- Behavior of real identity providers, including Microsoft Entra ID and Okta.
- Real networking and TLS. All requests are in-process function calls.
- Parts of the Python lab that the TypeScript port doesn't repeat, such as
  the SDK provider tests and CIMD and DCR registration. Its README lists them.
- Markdown linting and Mermaid rendering of this README.
- Full MCP server conformance. The fixture server answers `tools/call` only.
  Its capabilities object is the one a `server/discover` result would carry,
  but it doesn't serve the `server/discover` method.
- SAML assertions or IdP refresh tokens as the token exchange subject.
- Production key management. The fixtures generate throwaway keys at startup.

## How this relates to other lessons

- [MCP security](../../02-Security/README.md) introduces OAuth for MCP and has
  the TypeScript CIMD and DCR sample.
- [Entra ID](../mcp-security-entra/README.md) issues generic Entra access
  tokens for user delegation. It doesn't show the ID-JAG exchange.
- [OAuth 2.0 demo](../mcp-oauth2-demo/README.md) runs a Spring authorization
  server with `client_credentials`. It predates the client credentials
  extension's contract, such as the client assertion audience.

## Source provenance

Checked on 2026-12-03 against the published pages below. Both authorization
extensions are listed as **Stable** in the
[extensions overview](https://modelcontextprotocol.io/extensions/overview).

### Normative sources

| Topic | Source | Status |
| --- | --- | --- |
| EMA: token exchange `audience` and `resource` (MUST), access token audience (MUST), discovery through `authorization_grant_profiles_supported` | [EMA overview](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) sections 4, 5.1, 6 | SEP-990, Stable |
| ID-JAG format, `typ` `oauth-id-jag+jwt`, no refresh token (SHOULD NOT), IdP metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) sections 4.4.1, 4.4.3, 7 | IETF Internet-Draft |
| Client credentials: assertion `iss`, `sub`, and `aud` (issuer only), client capability in `_meta`, optional server advertisement | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stable |
| Extensions are opt-in; fall back or reject when unsupported | [Extensions overview](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Current |
| Pathful issuer discovery order (MUST), exact metadata issuer (MUST) | [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), no assumed refresh token (MUST NOT), not in resource metadata (SHOULD NOT) | [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up requests the union of scopes | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Authorization response `iss` validation (MUST), no normalization (MUST NOT) | [Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registration order (SHOULD), `application_type` (MUST), credentials keyed by issuer (MUST) | [Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR deprecated |
| Refresh can't widen scope | [RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata URLs and issuer match | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) sections 3.1 and 3.3 | RFC |
| Access token `typ` `at+jwt` and `iss` and `aud` checks | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) section 4 | RFC |
| Token exchange, JWT bearer grant and client assertions, PKCE, resource indicators, protected resource metadata | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Lab practice, not specification

- The `user_delegation_required` error and the rule that service tokens can't
  call user tools are this lab's server policy.
- The IdP's group policy, the per-service scope allowances, and the
  authorization server's choice to drop `offline_access` are fixture settings.
- Re-authorizing with the same scopes after a declined refresh token is a safe
  practice that follows from the MUST NOT above. The specification doesn't
  prescribe what the client does next.
- Refusing a client ID that matches a user subject, rejecting replayed
  assertions, and limiting assertion lifetime to 300 seconds are hardening
  choices.
- `X-Fixture-User` stands in for a browser session. Real authorization servers
  use cookies and a sign-in page.

Return to [Advanced topics](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->