# ਇਹ ਟੋਕਨ ਕਿਸਨੇ ਜਾਰੀ ਕੀਤਾ, ਅਤੇ ਇਹ ਕਿਸ ਲਈ ਹੈ?

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਹਰ ਐਕਸੈੱਸ ਟੋਕਨ ਦੋ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਇਸਨੂੰ ਕਿਸਨੇ ਜਾਰੀ ਕੀਤਾ, ਅਤੇ ਇਹ ਕਿਸ ਲਈ ਹੈ।
ਇਸ ਲੈਬ ਵਿੱਚ ਤੁਸੀਂ MCP ਸਰਵਰ ਲਈ ਟੋਕਨ ਪ੍ਰਾਪਤ ਕਰਨ ਦੇ ਤਿੰਨ ਤਰੀਕੇ ਨਾਲ-ਨਾਲ ਚਲਾਉਂਦੇ ਹੋ,
ਸਥਾਨਕ fixtures ਦੇ ਵਿਰੁੱਧ। ਫਿਰ ਤੁਸੀਂ ਹਰ ਟੋਕਨ ਦੇ issuer (`iss`), subject
(`sub`), ਅਤੇ audience (`aud`)ਪੜ੍ਹਦੇ ਹੋ, ਅਤੇ ਵੇਖਦੇ ਹੋ ਕਿ ਸਰਵਰ ਉਹ ਟੋਕਨ ਰੱਦ ਕਰਦੇ ਹਨ ਜੋ
ਕਿਸੇ ਵੀ ਸਵਾਲ ਦਾ ਗਲਤ ਜਵਾਬ ਦਿੰਦੇ ਹਨ।

ਇੱਕ ਦਫ਼ਤਰੀ ਇਮਾਰਤ ਬਾਰੇ ਸੋਚੋ। ਇੱਕ **ਵਿਜ਼ਟਰ ਬੈਜ** ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਹੁੰਦਾ ਹੈ: ਰਿਸੈਪਸ਼ਨ
ਇੱਕ ਮਹਿਮਾਨ ਲਈ, ਇੱਕ ਮੰਜ਼ਿਲ ਵਾਸਤੇ, ਮਹਿਮਾਨ ਦੇ ਸਾਈਨ ਇਨ ਕਰਨ ਤੋਂ ਬਾਅਦ ਇਸਨੂੰ **ਡਿਲਿਵਰੀ
ਵੈਨ ਪਾਸ** ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲ ਹੁੰਦੇ ਹਨ: ਇਹ ਵਾਹਨ ਨੂੰ ਅੰਦਰ ਆਉਣ ਦਿੰਦਾ ਹੈ, ਪਰ ਇਸ ਦੇ ਪਿੱਛੇ ਕੋਈ ਵਿਅਕਤੀ ਨਹੀਂ ਹੁੰਦਾ
ਇਸ ਲਈ ਇਹ ਕਿਸੇ ਦਾ ਦਫ਼ਤਰ ਨਹੀਂ ਖੋਲ੍ਹ ਸਕਦਾ। ਇੱਕ **ਕਰਮਚਾਰੀ ਬੈਜ** ਮੁੱਖ
ਦਫ਼ਤਰ ਵੱਲੋਂ ਜਾਰੀ ਕੀਤਾ ਗਿਆ Enterprise-Managed Authorization ਹੁੰਦਾ ਹੈ (EMA): ਮੁੱਖ ਦਫ਼ਤਰ
ਕਰਮਚਾਰੀ ਦੀ ਤਸਦੀਕ ਕਰਦਾ ਹੈ, ਅਤੇ ਸਥਾਨਕ ਰਿਸੈਪਸ਼ਨ ਉਸ ਪੱਤਰ ਨੂੰ ਮੰਜ਼ਿਲ ਦੇ ਬੈਜ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ। ਕੋਈ ਵੀ
ਮੁੱਖ ਦਫ਼ਤਰ ਦੇ ਪੱਤਰ ਨਾਲ ਸਿੱਧਾ ਦਰਵਾਜ਼ਾ ਨਹੀਂ ਖੋਲ੍ਹਦਾ।

ਇਸ ਲੈਬ ਵਿੱਚ ਦੋ Stable authorization extensions, ਕਲਾਇੰਟਾਂ ਵੱਲੋਂ metadata
ਲੱਭਣ ਦੇ ਤਰੀਕੇ ਵਿੱਚ ਇੱਕ ਬਦਲਾਅ, ਅਤੇ ਟੋਕਨਾਂ ਦੀ ਗ਼ਲਤ ਵਰਤੋਂ ਰੋਕਣ ਵਾਲੀਆਂ ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਹਨ:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  path ਵਾਲੇ issuers ਲਈ (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ਜਿਨ੍ਹਾਂ ਨੂੰ ਜਾਰੀ ਕਰਨ ਤੋਂ authorization server ਇਨਕਾਰ ਕਰ ਸਕਦਾ ਹੈ (SEP-2207)
- Authorization response issuer checks
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), ਅਤੇ ਪ੍ਰਤੀ issuer ਸੰਭਾਲੇ ਗਏ client
  credentials

> [!IMPORTANT]
> ਇੱਥੇ ਸਭ ਕੁਝ ਸਿਖਲਾਈ ਲਈ ਬਣਾਇਆ fixture ਹੈ। Identity provider, authorization
> servers, ਅਤੇ MCP servers Python objects ਹਨ, ਜੋ ਅਸਥਾਈ
> ES256 keys ਅਤੇ ਇੱਕ ਨਿਸ਼ਚਿਤ clock ਨਾਲ ਟੋਕਨ ਸਾਈਨ ਕਰਦੇ ਹਨ। ਬੇਨਤੀਆਂ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦੀਆਂ। ਇਹ
> fixtures ਉਤਪਾਦਨ ਵਿੱਚ ਨਕਲ ਨਾ ਕਰੋ। ਇਸ ਦੀ ਬਜਾਏ ਆਪਣਾ identity provider ਅਤੇ MCP SDK ਵਰਤੋ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਤਿੰਨ flows ਦਰਸਾਓ: authorization code ਅਤੇ PKCE ਨਾਲ user delegation,
  ਮਸ਼ੀਨ-ਤੋਂ-ਮਸ਼ੀਨ (M2M) client credentials extension ਨਾਲ, ਅਤੇ EMA ਰਾਹੀਂ
  identity assertion ਨੂੰ access token ਨਾਲ ਬਦਲਣਾ।
- ਹਰ flow ਦੇ ਹਰੇਕ ਟੋਕਨ ਦਾ issuer, subject, ਅਤੇ audience ਦੱਸੋ, ਅਤੇ
  ਸਮਝਾਓ ਕਿ ID token, ID-JAG, ਅਤੇ access token ਦੇ audiences
  ਤਿੰਨ ਵੱਖਰੇ ਕਿਉਂ ਹਨ।
- Enterprise
  identity provider ਰਾਹੀਂ delegated user ਨਾਲ service identity ਦੀ ਤੁਲਨਾ ਕਰੋ (IdP).
- ਪਤਾ ਲਗਾਓ ਕਿ authorization server ਕਿਸੇ extension ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੰਦਾ, ਅਤੇ
  ਮੁੱਖ flow ਵੱਲ ਵਾਪਸ ਜਾਓ ਜਾਂ ਸਾਫ਼-ਸੁਥਰੇ ਢੰਗ ਨਾਲ ਅਸਫਲ ਹੋਵੋ।
- MCP ਵੱਲੋਂ ਲੋੜੀਂਦੇ ਕ੍ਰਮ ਵਿੱਚ, path ਵਾਲੇ issuer ਲਈ metadata URLs ਬਣਾਓ।
- ਅਜਿਹੇ authorization server ਨੂੰ ਸੰਭਾਲੋ ਜੋ refresh token ਜਾਰੀ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ,
  ਵਾਧੂ access ਮੰਗੇ ਬਿਨਾਂ।
- ਤਿੰਨ issuer checks ਵਿੱਚ ਫ਼ਰਕ ਪਛਾਣੋ: metadata issuer, authorization response
  issuer, ਅਤੇ access token issuer।
- Authorization server issuer ਦੇ ਆਧਾਰ 'ਤੇ client credentials ਵੱਖਰੇ ਰੱਖੋ, ਅਤੇ
  ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਕ੍ਰਮ ਵਿੱਚ ਰਜਿਸਟਰ ਕਰੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

OAuth ਦੇ ਭਾਗ ਪੜ੍ਹੋ [MCP security](../../02-Security/README.md)ਦੇ।
[Entra ID lesson](../mcp-security-entra/README.md) ਅਤੇ
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) ਇੱਕ ਅਸਲੀ tenant ਅਤੇ Spring
authorization server ਦਿਖਾਉਂਦੇ ਹਨ। ਇਸ ਲੈਬ ਲਈ ਦੋਵਾਂ ਦੀ ਲੋੜ ਨਹੀਂ।

| ਭਾਸ਼ਾ | ਰਨਟਾਈਮ | ਨਿਸ਼ਚਿਤ SDK | ਹਦਾਇਤਾਂ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ਹੱਲ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ਕੋਈ ਨਹੀਂ; TypeScript `6.0.3` ਬਿਲਡ ਲਈ | [TypeScript ਹੱਲ](solution/typescript/README.md) |
| HTTP | ਕੋਈ ਵੀ Markdown viewer | ਕੋਈ ਨਹੀਂ | [ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ](#run-the-lab) |

ਕਲਾਊਡ ਸਰੋਤਾਂ, ਖਾਤਿਆਂ ਜਾਂ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। TypeScript
ਪੋਰਟ ਉਸੇ ਸਥਾਨਕ issuers ਨਾਲ ਮੁੱਖ contract ਚਲਾਉਂਦਾ ਹੈ। ਇਹ
ਹਰ Python ਟੈਸਟ ਦੁਹਰਾਉਂਦਾ ਨਹੀਂ; ਇਸਦਾ README ਵੇਖੋ।

60 ਤੋਂ 90 ਮਿੰਟ ਰੱਖੋ।

## ਭਾਗੀਦਾਰਾਂ ਨੂੰ ਜਾਣੋ

| ਭਾਗੀਦਾਰ | ਪਛਾਣਕਰਤਾ | ਭੂਮਿਕਾ |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | ਯੂਜ਼ਰਾਂ ਨੂੰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ ਅਤੇ ID tokens ਤੇ ID-JAGs ਜਾਰੀ ਕਰਦਾ ਹੈ |
| MCP authorization server, tenant 1 | `https://auth.example.com/tenant1` | ਦੋਵਾਂ MCP servers ਲਈ access tokens ਜਾਰੀ ਕਰਦਾ ਹੈ। ਇਸਦੇ issuer ਵਿੱਚ path ਹੈ। |
| MCP authorization server, tenant 2 | `https://auth.example.com/tenant2` | ਸਿਰਫ਼ ਉਦੋਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ ਜਦੋਂ notes server ਨੂੰ ਤਬਦੀਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ |
| MCP server A | `https://mcp.example.com/notes` | Notes tools: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | Reports tool: `nightly_summary` |
| ਯੂਜ਼ਰ | `00u-alice` (ਵਿੱਤ), `00u-bob` (ਵਿਕਰੀ) | Enterprise ਨੀਤੀ finance ਨੂੰ ਪੜ੍ਹਨ ਅਤੇ ਲਿਖਣ, ਤੇ sales ਨੂੰ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੀ ਹੈ |

ਕਲਾਇੰਟ ਹਨ `notes-desktop` (ਇੱਕ desktop app ਜਿਸ ਵਿੱਚ ਯੂਜ਼ਰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ),
`notes-agent` (ਇੱਕ AI agent ਜਿਸਦੀ ਤਸਦੀਕ enterprise IdP ਕਰਦਾ ਹੈ), ਅਤੇ ਦੋ ਸੇਵਾਵਾਂ
ਜਿਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ: `notes-indexer` ਅਤੇ `nightly-report-bot`.

## Access token ਪ੍ਰਾਪਤ ਕਰਨ ਦੇ ਤਿੰਨ ਤਰੀਕੇ

### Authorization code ਅਤੇ PKCE ਨਾਲ user delegation

ਇਹ ਮੁੱਖ MCP flow ਹੈ। Alice ਇੱਕ desktop app ਵਰਤਦੀ ਹੈ। App ਉਸਦੇ browser ਨੂੰ
PKCE challenge ਨਾਲ MCP authorization server ਕੋਲ ਭੇਜਦੀ ਹੈ
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ਅਤੇ ਇੱਕ `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ਜੋ MCP server ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ। ਵਾਪਸ ਆਉਣ ਵਾਲਾ access token Alice
ਬਾਰੇ ਹੁੰਦਾ ਹੈ ਅਤੇ ਉਸੇ ਇੱਕ server ਲਈ ਹੁੰਦਾ ਹੈ।
ਉਸ server ਲਈ।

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

ਜਦੋਂ `create_note` ਵਾਪਸ ਆਉਂਦਾ ਹੈ `403 insufficient_scope`, app
[step-up flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ਚਲਾਉਂਦੀ ਹੈ ਅਤੇ ਪਹਿਲਾਂ ਮੰਗੀਆਂ ਚੀਜ਼ਾਂ ਤੇ challenge ਵੱਲੋਂ
ਦੱਸੀਆਂ ਚੀਜ਼ਾਂ ਦੇ ਇਕੱਠੇ ਅਧਿਕਾਰ ਮੰਗਦੀ ਹੈ (SEP-2350). ਵੇਖੋ [transcript 01](transcripts/01-user-delegation.md).

### Client credentials extension ਨਾਲ machine-to-machine

ਇੱਕ ਰਾਤ ਨੂੰ ਚੱਲਣ ਵਾਲੇ job ਦਾ ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਸਾਈਨ ਕੀਤੀ client
assertion ਨਾਲ ਆਪਣੀ ਪਛਾਣ ਸਾਬਤ ਕਰਦਾ ਹੈ ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ਅਤੇ ਵਰਤਦਾ ਹੈ
ਇਹ `client_credentials` grant। ਕੋਈ browser ਜਾਂ consent screen ਨਹੀਂ ਹੁੰਦੀ।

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

ਵੇਖੋ [transcript 02](transcripts/02-client-credentials.md). ਇਹ
`notes-indexer`, ਇੱਕ ਦੂਜੀ service ਵੀ ਦਿਖਾਉਂਦਾ ਹੈ ਜੋ client secret ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਹੁੰਦੀ ਹੈ।

### Enterprise-managed authorization

Alice ਆਪਣੀ ਕੰਪਨੀ ਦੇ IdP ਰਾਹੀਂ ਪਹਿਲਾਂ ਹੀ ਇੱਕ AI agent ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰ ਚੁੱਕੀ ਹੈ, ਇਸ ਲਈ agent
ਉਸਦਾ ID token ਆਪਣੇ ਕੋਲ ਰੱਖਦਾ ਹੈ। Agent IdP ਨੂੰ ਉਸ ID token ਨੂੰ
Identity Assertion JWT Authorization Grant (ID-JAG) ਵਿੱਚ ਬਦਲਣ ਲਈ ਕਹਿੰਦਾ ਹੈ, token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))ਦੀ ਵਰਤੋਂ ਕਰਕੇ। ਫਿਰ ਇਹ ਪੇਸ਼ ਕਰਦਾ ਹੈ
ID-JAG ਨੂੰ MCP authorization server ਕੋਲ JWT bearer grant ਨਾਲ। Alice ਨੂੰ
ਕੋਈ consent screen ਨਹੀਂ ਦਿਖਦੀ, ਅਤੇ IdP ਦੀ ਨੀਤੀ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ agent ਕੀ ਕਰ ਸਕਦਾ ਹੈ।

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

ਵੇਖੋ [transcript 03](transcripts/03-enterprise-managed-authorization.md). ਇਸਦੀ
ਆਖ਼ਰੀ ਬੇਨਤੀ ID-JAG ਨੂੰ ਸਿੱਧਾ MCP server ਕੋਲ ਭੇਜਦੀ ਹੈ, ਜੋ ਇਸਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ।

## ਹਰੇਕ ਟੋਕਨ ਦਾ issuer ਅਤੇ audience ਪੜ੍ਹੋ

### ID-JAG exchange ਵਿੱਚ issuers ਅਤੇ audiences

ਤਿੰਨ ਟੋਕਨ, ਦੋ issuers, ਤਿੰਨ audiences। ਹਰ ਟੋਕਨ ਸਿਰਫ਼
ਅਗਲੇ ਪੜਾਅ 'ਤੇ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ। ਲੇਬਲ fixture ਦੇ ਅਸਲ claim values ਹਨ, ਅਤੇ ਇੱਕ ਟੈਸਟ
wire 'ਤੇ ਮੌਜੂਦ ਟੋਕਨਾਂ ਨਾਲ ਉਹਨਾਂ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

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

- ਇਹ **ID token**'ਦਾ audience SSO client (`notes-agent-sso`)ਹੁੰਦਾ ਹੈ। ਇਹ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ
  Alice ਨੇ agent ਵਿੱਚ ਸਾਈਨ ਇਨ ਕੀਤਾ। ਇਹ ਹੋਰ ਕਿਤੇ ਕਿਸੇ ਕੰਮ ਦਾ ਨਹੀਂ।
- ਇਹ **ID-JAG**'ਦਾ audience MCP authorization server ਦਾ issuer ਹੁੰਦਾ ਹੈ। EMA
  specification ਕਹਿੰਦੀ ਹੈ ਕਿ token exchange ਦਾ `audience` "**MUST** Resource Authorization Server ਦਾ issuer
  identifier ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ, ਅਤੇ `resource`, ਜੇ ਸੈੱਟ ਕੀਤਾ ਹੋਵੇ, ਤਾਂ
  "**MUST** MCP Server ਦਾ Resource Identifier ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ
  ([EMA section 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ਇਹ **access token**'ਦਾ audience MCP server ਹੁੰਦਾ ਹੈ। Authorization server ਨੂੰ
  "**MUST**" ਇਸਨੂੰ "ਇਸ ਵੱਲੋਂ ਪਛਾਣੇ ਗਏ MCP Server ਤੱਕ ਸੀਮਤ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ `resource` claim
  ਜੋ ID-JAG ਵਿੱਚ ਹੈ" (EMA section 5.1).

MCP server ਸਿਰਫ਼ `at+jwt` ਟੋਕਨ
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ਆਪਣੇ authorization server ਤੋਂ
ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਜਿਸਦਾ audience ਉਹ ਖੁਦ ਹੁੰਦਾ ਹੈ। ਇਸੇ ਲਈ ਇਹ ਕਦੇ ਵੀ
ID-JAG ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ, ਭਾਵੇਂ ਦੋਵਾਂ ਦਾ subject Alice ਹੀ ਹੋਵੇ।

### Client credentials contract ਵਿੱਚ issuers ਅਤੇ audiences

M2M ਵਿੱਚ, ਕਲਾਇੰਟ ਆਪਣੀ assertion ਜਾਰੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਿਤੇ ਵੀ ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ ਹੁੰਦਾ।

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

Client credentials extension ਕਹਿੰਦੀ ਹੈ ਕਿ assertion ਦਾ `iss` ਅਤੇ `sub` ਇਹ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ:
client ID, ਅਤੇ ਇਸਦਾ `aud` authorization server ਦਾ issuer identifier ਹੁੰਦਾ ਹੈ, "
ਇੱਕੋ ਮੁੱਲ ਵਜੋਂ", token endpoint URL ਨਹੀਂ
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Fixture token endpoint ਨੂੰ ਸੰਬੋਧਿਤ assertion ਰੱਦ ਕਰਦਾ ਹੈ, ਅਤੇ
ਦੁਬਾਰਾ ਵਰਤੀ ਗਈ assertion ਨੂੰ ਵੀ ਰੱਦ ਕਰਦਾ ਹੈ।

### ਲੈਬ ਦੇ ਹਰੇਕ ਟੋਕਨ

| ਟੋਕਨ | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | ਕਿਸ ਵੱਲੋਂ ਕਾਰਵਾਈ | ਜਾਂਚਣ ਵਾਲਾ |
| --- | --- | --- | --- | --- | --- |
| User delegation access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, ਰਾਹੀਂ `notes-desktop` | MCP server A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ਕੋਈ ਨਹੀਂ। ਇਹ ਕਲਾਇੰਟ ਦੀ ਪਛਾਣ ਸਾਬਤ ਕਰਦਾ ਹੈ। | MCP authorization server |
| Client credentials access token | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | ਸੇਵਾ ਖੁਦ | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, agent ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਦੀ ਹੋਈ | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, ਰਾਹੀਂ `notes-agent` | MCP authorization server |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, ਰਾਹੀਂ `notes-agent` | MCP server A |

Server B ਲਈ ਟੋਕਨ ਨੂੰ server A ਰੱਦ ਕਰਦਾ ਹੈ। ਇਸੇ ਤਰ੍ਹਾਂ ਦੋਵਾਂ
servers ਨੂੰ audience ਵਜੋਂ ਰੱਖਣ ਵਾਲਾ ਟੋਕਨ, tenant 2 ਦਾ ਟੋਕਨ, root issuer ਦਾ ਨਾਮ ਦੇਣ ਵਾਲਾ ਟੋਕਨ
`https://auth.example.com`, ਅਤੇ ਮਿਆਦ ਪੁੱਗ ਚੁੱਕਾ ਟੋਕਨ ਵੀ ਰੱਦ ਹੁੰਦੇ ਹਨ। ਹਰ ਇੱਕ ਨੂੰ
`401 invalid_token`.

## Service identity ਬਨਾਮ user delegation

ਦੋਵੇਂ extensions browser ਨੂੰ ਛੱਡ ਦਿੰਦੇ ਹਨ, ਇਸ ਲਈ ਇਨ੍ਹਾਂ ਨੂੰ ਗੁੰਝਲਾਉਣਾ ਆਸਾਨ ਹੈ। ਫ਼ਰਕ ਇਹ ਹੈ ਕਿ
ਟੋਕਨ ਕਿਸ ਬਾਰੇ ਹੈ। ਇੱਥੇ, `notes-indexer` client credentials ਵਰਤਦਾ ਹੈ ਅਤੇ
`notes-agent` ਉਸੇ notes server ਲਈ EMA ਵਰਤਦਾ ਹੈ।

| ਸਵਾਲ | Client credentials (service identity) | Enterprise-managed authorization (user delegation) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ਇਸਦੀ ਸ਼ੁਰੂਆਤ ਕੌਣ ਕਰਦਾ ਹੈ | ਇੱਕ ਨਿਰਧਾਰਤ ਸਮੇਂ 'ਤੇ ਚੱਲਣ ਵਾਲਾ job, ਜਿਸ ਵੇਲੇ ਕੋਈ ਯੂਜ਼ਰ ਮੌਜੂਦ ਨਹੀਂ | Alice, ਇੱਕ AI agent ਰਾਹੀਂ ਜਿਸ ਵਿੱਚ ਉਹ ਸਾਈਨ ਇਨ ਕਰ ਚੁੱਕੀ ਹੈ |
| ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਤਸਦੀਕ ਕੌਣ ਕਰਦਾ ਹੈ | ਕਲਾਇੰਟ ਖੁਦ, secret ਜਾਂ signed assertion ਨਾਲ | Enterprise IdP, Alice ਬਾਰੇ ID-JAG ਨਾਲ |
| MCP authorization server 'ਤੇ grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser redirect | ਕੋਈ ਨਹੀਂ | ਕੋਈ ਨਹੀਂ। Agent ਕਦੇ ਵੀ MCP authorization server ਦੇ authorization endpoint 'ਤੇ ਨਹੀਂ ਜਾਂਦਾ। |
| Access token `sub` | `notes-indexer`, ਕਲਾਇੰਟ | `00u-alice`, ਯੂਜ਼ਰ |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Scopes ਦੀ ਹੱਦ ਕੌਣ ਤੈਅ ਕਰਦਾ ਹੈ | Authorization server ਵੱਲੋਂ ਉਸ ਕਲਾਇੰਟ ਲਈ ਦਿੱਤੀ ਇਜਾਜ਼ਤ (`notes:read`) | ਯੂਜ਼ਰ ਦੇ ਗਰੁੱਪ ਲਈ IdP ਨੀਤੀ, ਫਿਰ authorization server |
| `list_my_notes` (ਯੂਜ਼ਰ ਵੱਲੋਂ ਕਾਰਵਾਈ ਕਰਦਾ ਹੈ) | 403 `user_delegation_required` | 200, ਦੀ ਥਾਂ ਕਾਰਵਾਈ ਕਰਦਾ ਹੋਇਆ `00u-alice` |
| `index_stats` (ਸੇਵਾ ਟੂਲ) | 200, ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ: ਸੇਵਾ ਆਪਣੇ ਆਪ ਵਜੋਂ ਕੰਮ ਕਰਦੀ ਹੈ | 200, ਕਿਸੇ ਦੀ ਥਾਂ ਕੰਮ ਕਰਦੇ ਹੋਏ `00u-alice` |
| Refresh token | ਕੋਈ ਨਹੀਂ। ਉਹੀ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਰਤ ਕੇ ਨਵਾਂ ਟੋਕਨ ਮੰਗੋ। | ਕੋਈ ਨਹੀਂ। IdP ਤੋਂ ਨਵਾਂ ID-JAG ਲਵੋ। |

ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਟੋਕਨ ਦਾ `sub` ਦੇ ਬਰਾਬਰ `client_id`. ਨੋਟਸ ਸਰਵਰ
ਇਸਨੂੰ «ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ» ਮੰਨਦਾ ਹੈ ਅਤੇ ਕਿਸੇ ਦੀ ਥਾਂ ਕੰਮ ਕਰਨ ਵਾਲੇ ਟੂਲਾਂ ਨੂੰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ। ਇਹ ਸਰਵਰ
ਇਸ ਲੈਬ ਦੀ ਨੀਤੀ ਹੈ, ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਨਿਯਮ ਨਹੀਂ। ਤੁਹਾਡਾ ਸਰਵਰ ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜੇ
ਟੂਲ ਕਿਸੇ ਸੇਵਾ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਕਦੇ ਵੀ ਅਜਿਹੇ ਕਲਾਇੰਟ ID ਨੂੰ, ਜੋ ਇਤਫ਼ਾਕ ਨਾਲ ਕਿਸੇ ਯੂਜ਼ਰ ਦੇ
subject ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੋਵੇ, ਉਸ ਯੂਜ਼ਰ ਵਜੋਂ ਕੰਮ ਨਾ ਕਰਨ ਦਿਓ; ਇਸ ਲੈਬ ਦਾ authorization server ਅਜਿਹੇ
ਕਲਾਇੰਟ ਨੂੰ ਰਜਿਸਟਰ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।

EMA ਰਾਹੀਂ ਵੀ ਨੀਤੀ ਇਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੀ ਹੈ। ਬੌਬ ਸੇਲਜ਼ ਵਿੱਚ ਹੈ, ਇਸ ਲਈ IdP ਉਸਨੂੰ ਸਿਰਫ਼
`notes:read` ਸਿਰਫ਼ `create_note` ਮੰਗਦਾ ਹੈ `notes:write`, ਏਜੰਟ ਅੱਗੇ ਵਧਦਾ ਹੈ
ਪਰ IdP ਫਿਰ ਵੀ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਏਜੰਟ
`403 insufficient_scope` ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਦੀ ਬਜਾਏ ਇੱਥੇ ਰੁਕ ਜਾਂਦਾ ਹੈ।

## ਐਕਸਟੈਂਸ਼ਨ ਬਾਰੇ ਗੱਲਬਾਤ ਕਰੋ, ਅਤੇ ਇਸਦੇ ਨਾ ਹੋਣ 'ਤੇ ਵਿਕਲਪ ਵਰਤੋ

ਐਕਸਟੈਂਸ਼ਨਾਂ ਚੋਣਵੀਆਂ ਹੁੰਦੀਆਂ ਹਨ: «ਐਕਸਟੈਂਸ਼ਨਾਂ ਚੋਣਵੀਆਂ ਹੁੰਦੀਆਂ ਹਨ ਅਤੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਕਦੇ ਸਰਗਰਮ ਨਹੀਂ ਹੁੰਦੀਆਂ»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ਹਰ ਪੱਖ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਕਿਸ ਚੀਜ਼ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ:

- ਕਲਾਇੰਟ ਹਰ ਬੇਨਤੀ ਦੇ
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਦਰਜ ਕਰਦਾ ਹੈ।
  ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਇਸਨੂੰ ਹਰ `tools/call`.
- EMA ਲਈ, ਕਲਾਇੰਟ MCP authorization server ਦੇ ਮੈਟਾਡੇਟਾ ਵਿੱਚ ਜਾਂਚ ਕਰਦਾ ਹੈ ਕਿ
  `urn:ietf:params:oauth:grant-profile:id-jag` ਵਿੱਚ
  `authorization_grant_profiles_supported` (EMA ਭਾਗ 6), ਅਤੇ IdP ਦੇ
  ਮੈਟਾਡੇਟਾ ਵਿੱਚ `urn:ietf:params:oauth:token-type:id-jag` ਵਿੱਚ
  `identity_chaining_requested_token_types_supported`.
- ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਲਈ, authorization server `client_credentials`
  ਵਿੱਚ ਦਰਜ ਕਰਦਾ ਹੈ `grant_types_supported`. MCP ਸਰਵਰ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ
  ਆਪਣੀਆਂ `server/discover` ਸਮਰੱਥਾਵਾਂ ਵਿੱਚ ਵੀ ਦਰਸਾ ਸਕਦਾ ਹੈ; ਐਕਸਟੈਂਸ਼ਨ ਇਸਨੂੰ ਵਿਕਲਪਿਕ ਪਰ
  ਸਿਫ਼ਾਰਸ਼ੀ ਕਹਿੰਦੀ ਹੈ।

ਜਦੋਂ ਕਿਸੇ ਪੱਖ ਵੱਲੋਂ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਹੁੰਦਾ, ਤਾਂ «ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ ਪੱਖ ਨੂੰ
ਜਾਂ ਤਾਂ ਮੁੱਖ ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਵਿਹਾਰ 'ਤੇ ਵਾਪਸ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜਾਂ ਜੇ ਐਕਸਟੈਂਸ਼ਨ ਲਾਜ਼ਮੀ ਹੋਵੇ ਤਾਂ
ਉਚਿਤ ਤਰੁੱਟੀ ਨਾਲ ਬੇਨਤੀ ਰੱਦ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ»
([ਸੁਚੱਜਾ ਘਟਾਅ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ਲੈਬ ਦੋਵੇਂ ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ:

| ਸਥਿਤੀ | ਕਲਾਇੰਟ ਕੀ ਕਰਦਾ ਹੈ | ਪਹੁੰਚ ਦਿੱਤੀ ਗਈ |
| --- | --- | --- |
| Authorization server ID-JAG ਪ੍ਰੋਫ਼ਾਈਲ ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੰਦਾ, ਅਤੇ ਏਜੰਟ ਕੋਲ ਵਿਕਲਪ ਮੌਜੂਦ ਹੈ | ਮੁੱਖ authorization code flow ਵਰਤਦਾ ਹੈ। ਇਹ ਕਦੇ ਵੀ IdP ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦਾ। | ਉਹੀ `notes:read` ਜੋ ਇਹ ਮੰਗਦਾ |
| ਉਹੀ, ਪਰ ਏਜੰਟ ਨੂੰ EMA ਲਾਜ਼ਮੀ ਚਾਹੀਦਾ ਹੈ | ਉਠਾਉਂਦਾ ਹੈ `ExtensionUnavailable` ਕੋਈ ਟੋਕਨ ਬੇਨਤੀ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ | ਕੁਝ ਨਹੀਂ |
| Authorization server ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ `client_credentials` | ਉਠਾਉਂਦਾ ਹੈ `ExtensionUnavailable`. ਕੋਈ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ ਭੇਜੇ ਜਾਂਦੇ। | ਕੁਝ ਨਹੀਂ |
| MCP ਸਰਵਰ ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੰਦਾ | ਫਿਰ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ: authorization server ਦਾ ਮੈਟਾਡੇਟਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ | `reports:read` ਸਿਰਫ਼ |

ਵਿਕਲਪ ਵਰਤਣ ਦਾ ਮਤਲਬ ਕਦੇ ਵੀ ਵੱਧ ਮੰਗਣਾ ਨਹੀਂ ਹੁੰਦਾ। ਵਿਕਲਪ ਵਰਤਣ ਵਾਲਾ ਕਲਾਇੰਟ ਉਹ
scopes ਮੰਗਦਾ ਹੈ ਜੋ MCP ਸਰਵਰ ਨੇ ਦਰਜ ਕੀਤੇ ਹਨ, ਨਾ ਕਿ ਉਹ ਜੋ ਐਕਸਟੈਂਸ਼ਨ ਨੇ ਸ਼ਾਇਦ ਮਨਜ਼ੂਰ ਕੀਤੇ ਹੋਣ। ਵੇਖੋ
[ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 04](transcripts/04-extension-not-advertised.md).

## ਪਾਥ ਵਾਲੇ issuer ਦਾ ਮੈਟਾਡੇਟਾ ਲੱਭੋ

Tenant 1 ਦੇ issuer ਵਿੱਚ ਪਾਥ ਹੈ: `https://auth.example.com/tenant1`. ਇਸ ਤਰ੍ਹਾਂ ਦੇ URL ਵਿੱਚ ਨਾਮ ਰੱਖਣ ਦੇ ਦੋ
ਤਰੀਕੇ ਹਨ: `/.well-known/` ਜਿਵੇਂ ਕਿ ਇਸ URL ਵਿੱਚ

- **ਪਾਥ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨਾ** well-known ਨਾਮ ਨੂੰ ਹੋਸਟ ਅਤੇ ਪਾਥ ਦੇ ਵਿਚਕਾਰ ਰੱਖਦਾ ਹੈ।
- **ਪਾਥ ਦੇ ਅੰਤ ਵਿੱਚ ਜੋੜਨਾ** well-known ਨਾਮ ਨੂੰ ਪਾਥ ਤੋਂ ਬਾਅਦ ਜੋੜਦਾ ਹੈ।

ਪਾਥ ਵਾਲੇ ਹਿੱਸਿਆਂ ਵਾਲੇ issuer URL ਲਈ, «ਕਲਾਇੰਟਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ** ਹੇਠਾਂ ਦਿੱਤੇ ਤਰਜੀਹੀ ਕ੍ਰਮ ਵਿੱਚ endpoints
ਅਜ਼ਮਾਉਣੇ»
([Authorization server ਦੀ ਖੋਜ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. ਪਾਥ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਵਾਲੇ ਢੰਗ ਨਾਲ OAuth 2.0 authorization server ਮੈਟਾਡੇਟਾ:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. ਪਾਥ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਵਾਲੇ ਢੰਗ ਨਾਲ OpenID Connect ਦੀ ਖੋਜ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. ਪਾਥ ਦੇ ਅੰਤ ਵਿੱਚ ਜੋੜਨ ਵਾਲੇ ਢੰਗ ਨਾਲ OpenID Connect ਦੀ ਖੋਜ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP ਵਾਂਗ, ਬਿਨਾਂ ਪਾਥ ਵਾਲੇ issuer ਲਈ, ਕਲਾਇੰਟ ਪਹਿਲਾਂ
`/.well-known/oauth-authorization-server` ਅਤੇ ਫਿਰ
`/.well-known/openid-configuration` ਰੂਟ 'ਤੇ ਅਜ਼ਮਾਉਂਦਾ ਹੈ।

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

ਫਿਕਸਚਰ ਤਿੰਨਾਂ URL ਵਿੱਚੋਂ ਕਿਸੇ 'ਤੇ ਵੀ tenant 1 ਦਾ ਮੈਟਾਡੇਟਾ ਦੇ ਸਕਦਾ ਹੈ। ਇਹ
ਹੋਸਟ ਰੂਟ 'ਤੇ ਇੱਕ ਭੁਲੇਖਾ ਪਾਉਣ ਵਾਲਾ ਮੈਟਾਡੇਟਾ ਵੀ ਦਿੰਦਾ ਹੈ, ਜੋ issuer ਦਾ ਨਾਮ `https://auth.example.com`
ਦਿੰਦਾ ਹੈ ਅਤੇ ਇੱਕ `notes:admin` scope ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਕਲਾਇੰਟ ਪਹਿਲੇ `200`'ਤੇ ਹੀ ਰੁਕ ਜਾਂਦਾ ਹੈ, ਕਦੇ ਵੀ
ਰੂਟ URL ਦੀ ਬੇਨਤੀ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਅਜਿਹਾ ਕੋਈ ਦਸਤਾਵੇਜ਼ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ ਜਿਸਦਾ `issuer` issuer ਬਿਲਕੁਲ
ਉਹ ਨਾ ਹੋਵੇ ਜਿਸਨੂੰ ਇਸਨੇ ਲੱਭਿਆ ਸੀ। ਨਿਰਧਾਰਨ ਕਹਿੰਦਾ ਹੈ ਕਿ ਜੇ issuers ਵੱਖਰੇ ਹੋਣ, ਤਾਂ
«ਕਲਾਇੰਟ ਨੂੰ **ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਮੈਟਾਡੇਟਾ ਵਰਤਣਾ»। MCP Python SDK ਵੀ ਇਹੀ
ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਟੈਸਟ ਦੋਵਾਂ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ। ਵੇਖੋ
[ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 05](transcripts/05-pathful-issuer-discovery.md), ਜਿੱਥੇ ਪਹਿਲੇ ਦੋ
URL ਇਹ ਵਾਪਸ ਕਰਦੇ ਹਨ `404`.

## Refresh token ਮਿਲਣ ਦੀ ਉਮੀਦ ਨਾ ਰੱਖੋ

ਦੇ [refresh token ਨਿਯਮ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ਕਲਾਇੰਟਾਂ ਨੂੰ ਇਜਾਜ਼ਤ ਦਿੰਦੇ ਹਨ, ਵਾਅਦਾ ਨਹੀਂ। ਇੱਕ ਕਲਾਇੰਟ "**ਕਰ ਸਕਦਾ ਹੈ** ਜੋੜਨਾ
`offline_access` ਨੂੰ `scope` ਪੈਰਾਮੀਟਰ ਵਿੱਚ», ਜਦੋਂ authorization server
ਵਿੱਚ ਇਸਨੂੰ ਦਰਜ ਕਰਦਾ ਹੋਵੇ `scopes_supported`, ਅਤੇ ਇਸਨੂੰ "**ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਇਹ ਮੰਨਣਾ ਕਿ refresh token
ਜਾਰੀ ਕੀਤੇ ਜਾਣਗੇ; AS ਕੋਲ ਆਪਣੀ ਮਰਜ਼ੀ ਦਾ ਅਧਿਕਾਰ ਰਹਿੰਦਾ ਹੈ»। MCP ਸਰਵਰਾਂ ਨੂੰ "**ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ**" ਦਰਜ ਕਰਨਾ
`offline_access` ਆਪਣੇ protected resource ਮੈਟਾਡੇਟਾ ਵਿੱਚ।

Tenant 1 ਦਰਜ ਕਰਦਾ ਹੈ `offline_access` ਅਤੇ `refresh_token` grant, ਪਰ ਇਸ
ਸਥਿਤੀ ਵਿੱਚ ਇਹ ਟੋਕਨ ਜਾਰੀ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ। ਇਹ ਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ `notes:read` ਅਤੇ ਹਟਾ ਦਿੰਦਾ ਹੈ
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

ਕਲਾਇੰਟ ਵਾਧੂ scopes ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਨਾ ਹੀ ਉਹ refresh
ਬੇਨਤੀ ਭੇਜਦਾ ਹੈ ਜਿਸ ਲਈ ਉਸ ਕੋਲ ਟੋਕਨ ਨਹੀਂ। ਜਦੋਂ access token ਦੀ ਮਿਆਦ ਮੁੱਕਦੀ ਹੈ, ਇਹ ਮੁੜ ਅਧਿਕਾਰ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ
ਬਿਲਕੁਲ ਉਨ੍ਹਾਂ scopes ਨਾਲ ਜੋ ਇਸਨੇ ਪਹਿਲੀ ਵਾਰ ਮੰਗੇ ਸਨ। ਵੇਖੋ
[ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 06](transcripts/06-refresh-token-declined.md).

ਲੈਬ ਵਿੱਚ ਹਰ ਥਾਂ ਦੋ ਸੰਬੰਧਿਤ ਨਿਯਮ ਲਾਗੂ ਹੁੰਦੇ ਹਨ:

- Refresh ਕਦੇ ਵੀ scope ਨੂੰ ਵਧਾਉਂਦਾ ਨਹੀਂ। ਅਸਲ
  grant ਨਾਲੋਂ ਵੱਧ ਮੰਗਣ ਵਾਲੀ refresh ਬੇਨਤੀ ਨੂੰ `invalid_scope`
  ([RFC 6749 ਭਾਗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  refresh token ਕਿਸੇ ਹੋਰ resource ਵੱਲ ਨਹੀਂ ਲਿਜਾ ਸਕਦਾ, ਅਤੇ ਹਰ ਘੁੰਮਾਇਆ ਗਿਆ refresh
  token ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਕੰਮ ਕਰਦਾ ਹੈ। ਵੱਧ scope ਲਈ ਹਮੇਸ਼ਾ ਯੂਜ਼ਰ ਤੋਂ ਮੁੜ ਪੁੱਛਣਾ ਪੈਂਦਾ ਹੈ।
- EMA access token ਨਾਲ refresh token ਨਹੀਂ ਆਉਂਦਾ। Authorization server
  ID-JAG ਲਈ «Refresh Token ਵਾਪਸ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ», ਅਤੇ access token ਦੀ ਮਿਆਦ ਮੁੱਕਣ 'ਤੇ ਕਲਾਇੰਟ ਨੂੰ ਨਵਾਂ
  ID-JAG ਮਿਲਦਾ ਹੈ
  ([ID-JAG ਭਾਗ 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## ਤਿੰਨ ਵੱਖਰੇ issuers ਦੀ ਜਾਂਚ ਕਰੋ

«Issuer» ਤਿੰਨ ਵੱਖਰੀਆਂ ਜਾਂਚਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ, ਅਤੇ ਹਰ ਜਾਂਚ ਇੱਕ ਵੱਖਰੇ
ਹਮਲੇ ਨੂੰ ਰੋਕਦੀ ਹੈ:

| ਜਾਂਚ | ਤੁਲਨਾ ਕਰੋ | ਇਸ ਨਾਲ | ਨਿਯਮ | ਨਾ ਮਿਲਣ 'ਤੇ |
| --- | --- | --- | --- | --- |
| ਮੈਟਾਡੇਟਾ issuer | `issuer` ਮੈਟਾਡੇਟਾ ਦਸਤਾਵੇਜ਼ ਵਿੱਚ | ਉਹ issuer ਜਿਸ ਤੋਂ ਤੁਸੀਂ URL ਬਣਾਇਆ | [RFC 8414 ਭਾਗ 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | ਮੈਟਾਡੇਟਾ ਨਾ ਵਰਤੋ |
| Authorization response issuer | `iss` ਤੁਹਾਡੀ ਐਪ ਵੱਲ ਵਾਪਸ ਆਉਣ ਵਾਲੇ redirect 'ਤੇ | ਉਹ issuer ਜਿੱਥੇ ਤੁਸੀਂ ਯੂਜ਼ਰ ਨੂੰ ਭੇਜਿਆ ਸੀ | [RFC 9207 ਭਾਗ 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | ਕੋਡ redeem ਨਾ ਕਰੋ ਅਤੇ ਤਰੁੱਟੀ ਨਾ ਦਿਖਾਓ |
| Access token issuer | `iss` ਟੋਕਨ ਵਿੱਚ claim | MCP ਸਰਵਰ ਦਾ ਆਪਣਾ authorization server | [RFC 9068 ਭਾਗ 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

ਦੂਜੀ ਜਾਂਚ mix-up ਹਮਲੇ ਨੂੰ ਰੋਕਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਕੋਈ ਖ਼ਰਾਬ authorization server
ਤੁਹਾਡੀ ਐਪ ਨੂੰ ਧੋਖਾ ਦੇ ਕੇ ਕਿਸੇ ਹੋਰ ਸਰਵਰ ਦਾ ਕੋਡ ਉਸਨੂੰ ਭੇਜਣ ਲਈ ਮਜਬੂਰ ਕਰਦਾ ਹੈ। MCP ਕਲਾਇੰਟਾਂ ਨੂੰ "**ਲਾਜ਼ਮੀ ਹੈ**
ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ RFC9207 ਭਾਗ 2.4 ਵਿੱਚ ਦਿੱਤੀ ਜਾਂਚ ਲਾਗੂ ਕਰਨੀ
ਕਿਸੇ ਵੀ token endpoint ਨੂੰ authorization code», ਅਤੇ ਸਧਾਰਨ string
ਤੁਲਨਾ ਨਾਲ ਮੇਲ ਜਾਂਚਣਾ, ਬਿਨਾਂ case folding ਜਾਂ ਪਿਛਲੇ slash ਨੂੰ ਸਧਾਰਨ ਬਣਾਏ
([Authorization response ਦੀ ਜਾਂਚ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ਜਵਾਬ ਵਿੱਚ ਮੌਜੂਦ | ਕਲਾਇੰਟ ਦੀ ਕਾਰਵਾਈ |
| --- | --- | --- |
| `true` | ਮੌਜੂਦ | ਦਰਜ ਕੀਤੇ issuer ਨਾਲ ਤੁਲਨਾ ਕਰੋ |
| `true` | ਗੈਰ-ਮੌਜੂਦ | ਜਵਾਬ ਰੱਦ ਕਰੋ |
| `false` ਜਾਂ ਗੈਰ-ਮੌਜੂਦ | ਮੌਜੂਦ | ਦਰਜ ਕੀਤੇ issuer ਨਾਲ ਤੁਲਨਾ ਕਰੋ |
| `false` ਜਾਂ ਗੈਰ-ਮੌਜੂਦ | ਗੈਰ-ਮੌਜੂਦ | ਅੱਗੇ ਵਧੋ |

ਲੈਬ ਦੇ ਟੈਸਟ ਉਸ ਸਾਰਣੀ ਦੀ ਹਰ ਕਤਾਰ ਨੂੰ MCP Python SDK ਦੇ
`validate_authorization_response_iss`ਨਾਲ ਚਲਾਉਂਦੇ ਹਨ, ਅਤੇ ਜਾਂਚਦੇ ਹਨ ਕਿ ਮੇਲ ਨਾ ਹੋਣ 'ਤੇ
ਕਿਸੇ ਵੀ token ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ਕਲਾਇੰਟ ਰੁਕ ਜਾਂਦਾ ਹੈ।
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) ਵਿੱਚ ਵੀ ਉਹੀ
ਜਾਂਚਾਂ ਹਨ
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«issuer ਦਾ ਮੇਲ ਨਾ ਹੋਣ 'ਤੇ token exchange ਤੋਂ ਪਹਿਲਾਂ ਰੁਕਣਾ ਲਾਜ਼ਮੀ ਹੈ»।

> [!WARNING]
> ਟੋਕਨ ਦਾ subject ਤੁਹਾਨੂੰ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਇਸਨੂੰ ਕਿਸਨੇ ਜਾਰੀ ਕੀਤਾ। ID-JAG ਅਤੇ access
> token ਦੋਵੇਂ `00u-alice`ਬਾਰੇ ਹਨ। ਹਮੇਸ਼ਾ ਜਾਂਚੋ `iss`, `aud`, ਅਤੇ `typ`
> ਨੂੰ ਇਕੱਠੇ ਜਾਂਚੋ, ਅਤੇ ਸਿਰਫ਼ ਉਹਨਾਂ issuers 'ਤੇ ਭਰੋਸਾ ਕਰੋ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਕੌਂਫ਼ਿਗਰ ਕੀਤਾ ਹੈ।

## ਹਰ authorization server ਲਈ ਇੱਕ ਵਾਰ ਰਜਿਸਟਰ ਕਰੋ

ਹਰ ਵਿਕਲਪ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ ਕਲਾਇੰਟਾਂ ਨੂੰ "**ਚਾਹੀਦਾ ਹੈ**" ਇਸ ਕ੍ਰਮ ਵਿੱਚ ਰਜਿਸਟਰ ਕਰਨਾ
([ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ਉਸ authorization server ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟਰ ਕੀਤੀ ਕਲਾਇੰਟ ਜਾਣਕਾਰੀ।
2. ਇੱਕ Client ID Metadata Document (CIMD), ਜਦੋਂ authorization server ਇਸਨੂੰ ਸੈੱਟ ਕਰਦਾ ਹੈ
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), ਜੋ ਹਟਾਈ ਜਾ ਰਹੀ ਹੈ ਅਤੇ ਇਸਨੂੰ
   ਪਿਛਲੀ ਅਨੁਕੂਲਤਾ ਲਈ ਰੱਖਿਆ ਗਿਆ ਹੈ।
4. ਯੂਜ਼ਰ ਨੂੰ ਪੁੱਛੋ।

ਪ੍ਰਮਾਣ-ਪੱਤਰ ਉਸ authorization server ਦੇ ਹੁੰਦੇ ਹਨ ਜਿਸਨੇ ਉਹ ਜਾਰੀ ਕੀਤੇ ਹਨ। ਕਲਾਇੰਟਾਂ ਨੂੰ
"**ਲਾਜ਼ਮੀ ਹੈ** ਉਹਨਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਖ਼ਾਸ authorization server ਨਾਲ ਜੋੜਨਾ ਜਿਸਨੇ ਉਹ
ਜਾਰੀ ਕੀਤੇ ਹਨ, authorization server ਦੇ `issuer` identifier» ਦੇ ਆਧਾਰ 'ਤੇ, ਅਤੇ
"**ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਕਿਸੇ ਹੋਰ authorization server ਦੇ ਕਲਾਇੰਟ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਮੁੜ ਵਰਤਣਾ»
(ਉਸੇ ਸਫ਼ੇ 'ਤੇ, Authorization Server Binding).

ਵਿੱਚ [ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 07](transcripts/07-client-registration.md), ਨੋਟਸ ਸਰਵਰ
tenant 1 ਤੋਂ tenant 2 ਵੱਲ ਬਦਲਦਾ ਹੈ। ਤਿੰਨ ਡੈਸਕਟਾਪ ਕਲਾਇੰਟਾਂ ਕੋਲ `notes-desktop`,
tenant 1 ਵੱਲੋਂ ਜਾਰੀ ਕੀਤੀ ਚੀਜ਼ ਹੈ, ਇਸ ਲਈ ਕੋਈ ਵੀ ਇਸਨੂੰ tenant 2 ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ:

- CIMD ਕਲਾਇੰਟ ਆਪਣੀ HTTPS client ID ਵਰਤਦਾ ਹੈ, ਜੋ CIMD ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ ਕਿਸੇ ਵੀ authorization
  server 'ਤੇ ਕੰਮ ਕਰਦੀ ਹੈ। ਇਹ ਕਦੇ ਵੀ registration endpoint ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦਾ।
- ਇੱਕ DCR ਕਲਾਇੰਟ ਜੋ `application_type` ਛੱਡ ਦਿੰਦਾ ਹੈ, ਰੱਦ ਕਰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ OIDC
  ਇਸਨੂੰ `web` ਮੰਨਦਾ ਹੈ ਅਤੇ ਇੱਕ `web` ਐਪ loopback redirect URI ਵਰਤ ਨਹੀਂ ਸਕਦੀ। DCR
  ਕਲਾਇੰਟਾਂ ਨੂੰ "**ਲਾਜ਼ਮੀ ਹੈ** ਇੱਕ ਢੁਕਵਾਂ `application_type`".
- ਇੱਕ DCR ਕਲਾਇੰਟ ਜੋ `application_type: "native"` ਭੇਜਦਾ ਹੈ, ਸਫ਼ਲ ਹੁੰਦਾ ਹੈ ਅਤੇ
  ਨਵੀਂ client ID ਨੂੰ tenant 2 ਦੇ issuer ਹੇਠ ਸੰਭਾਲਦਾ ਹੈ।

DCR ਸੇਵਾ ਪਛਾਣ ਵੀ ਨਹੀਂ ਬਣਾ ਸਕਦਾ। ਇਸ
ਲੈਬ ਦਾ authorization server ਸਿਰਫ਼ ਜਨਤਕ ਕਲਾਇੰਟਾਂ ਨੂੰ `authorization_code` ਅਤੇ
`refresh_token` grants ਨਾਲ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ, ਅਤੇ CIMD ਦਸਤਾਵੇਜ਼ ਆਪਣੇ ਆਪ ਨੂੰ
`client_credentials`.

## ਬੇਨਤੀ ਦਾ ਮੈਟਾਡੇਟਾ ਭੇਜੋ ਜਿਸਦੀ ਸਰਵਰ ਜਾਂਚ ਕਰ ਸਕੇ

ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਵਿੱਚ ਹਰ MCP ਬੇਨਤੀ ਨਾਲ `Mcp-Method` ਅਤੇ `Mcp-Name`
JSON-RPC ਬਾਡੀ ਦੇ ਨਾਲ headers ਵੀ ਹੁੰਦੇ ਹਨ
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ਫਿਕਸਚਰ MCP ਸਰਵਰ ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਫਿਰ ਉਸ ਬੇਨਤੀ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਜਿਸਦੇ headers
ਉਸਦੀ ਬਾਡੀ ਨਾਲ ਸਹਿਮਤ ਨਹੀਂ ਹੁੰਦੇ; HTTP `400` ਅਤੇ JSON-RPC ਤਰੁੱਟੀ ਨਾਲ `-32020`, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਇਹ
ਕੋਈ ਟੂਲ ਚਲਾਏ।
ਕਲਾਇੰਟ ਹਰ `_meta` 'ਤੇ ਆਪਣਾ protocol version ਅਤੇ client ਜਾਣਕਾਰੀ ਵੀ ਭੇਜਦਾ ਹੈ
ਬੇਨਤੀ ਵਿੱਚ, ਕਿਉਂਕਿ ਕੋਈ session ਇਹਨਾਂ ਨੂੰ ਯਾਦ ਨਹੀਂ ਰੱਖਦਾ।

## ਲੈਬ ਚਲਾਓ

ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ [Python ਹੱਲ](solution/python/README.md) ਸੈੱਟ ਅੱਪ ਕਰੋ, ਫਿਰ
ਤੋਂ ਡੈਮੋ ਚਲਾਓ `solution/python`:

```powershell
python -W error demo.py
```

ਡੈਮੋ ਅੱਠ ਦ੍ਰਿਸ਼ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਇੱਕ JSON ਰਿਪੋਰਟ ਛਾਪਦਾ ਹੈ। ਕਮਿਟ ਕੀਤੇ HTTP
ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਵਾਇਰ 'ਤੇ ਉਹੀ ਬੇਨਤੀਆਂ ਦਿਖਾਉਂਦੇ ਹਨ:

| ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ | ਕੀ ਵੇਖਣਾ ਹੈ |
| --- | --- |
| [01 ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect 'ਤੇ, step-up ਕਰਕੇ `notes:read notes:write` |
| [02 ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼](transcripts/02-client-credentials.md) | Client assertion, `sub` ਦੇ ਬਰਾਬਰ ਹੈ `client_id`, `403 user_delegation_required` |
| [03 ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪ੍ਰਬੰਧਿਤ ਅਧਿਕਾਰ](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`, JWT bearer grant, MCP ਸਰਵਰ ਵੱਲੋਂ ID-JAG ਰੱਦ |
| [04 ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੱਤਾ ਗਿਆ](transcripts/04-extension-not-advertised.md) | IdP ਲਈ ਕੋਈ ਬੇਨਤੀ ਨਹੀਂ, authorization code flow 'ਤੇ ਵਾਪਸੀ |
| [05 ਪਾਥ ਵਾਲੇ issuer ਦੀ ਖੋਜ](transcripts/05-pathful-issuer-discovery.md) | ਦੋ `404` ਜਵਾਬ, ਫਿਰ ਤੀਜੇ URL 'ਤੇ ਮੈਟਾਡੇਟਾ |
| [06 ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ](transcripts/06-refresh-token-declined.md) | `offline_access` ਮੰਗੇ ਗਏ, `notes:read` ਮਨਜ਼ੂਰ ਕੀਤੇ ਗਏ, ਮੁੜ-ਅਧਿਕਾਰ ਪ੍ਰਾਪਤੀ |
| [07 ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ](transcripts/07-client-registration.md) | CIMD, ਅਸਵੀਕਾਰ ਕੀਤੀ DCR ਬੇਨਤੀ, ਫਿਰ `application_type` `native` |

### ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ

ਰਿਪੋਰਟ ਇੱਥੇ ਸੰਖੇਪ ਕੀਤੀ ਗਈ ਹੈ: ਕੁਝ ਕੁੰਜੀਆਂ ਛੱਡੀਆਂ ਗਈਆਂ ਹਨ, ਅਤੇ ਦਿਖਾਈ ਗਈ ਹਰ ਵੈਲਿਊ
ਡੈਮੋ ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦੀ ਹੈ। ਇੱਕ ਟੈਸਟ ਇਸ ਬਲਾਕ ਦੀ ਜਾਂਚ `demo.py`.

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

## ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਤੋਂ `solution/python`, ਚਲਾਓ:

```powershell
python -W error -m pytest -q
```

33 ਟੈਸਟਾਂ ਦੇ ਪਾਸ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ। ਹਰ ਟੈਸਟ ਦੇ ਅੰਤ ਵਿੱਚ ਇੱਕ ਆਡਿਟ ਹੁੰਦਾ ਹੈ, ਜੋ ਬੇਨਤੀ
ਲੌਗ ਪੜ੍ਹਦਾ ਹੈ, ਜਾਰੀ ਕੀਤੇ ਜਾਂ ਸਵੀਕਾਰ ਕੀਤੇ ਹਰੇਕ ਟੋਕਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਉਸਦੀ ਜਾਂਚ
ਕੌਂਫਿਗਰੇਸ਼ਨ ਤੋਂ ਲਈਆਂ ਗਈਆਂ ਸੀਮਾਵਾਂ ਨਾਲ ਕਰਦਾ ਹੈ: ਹਰ MCP ਸਰਵਰ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਸਕੋਪ, ਹਰ
ਸੇਵਾ ਦੀ ਮਨਜ਼ੂਰ ਹੱਦ, ਅਤੇ ਹਰ ਗਰੁੱਪ ਦੀ IdP ਨੀਤੀ। ਰਿਫ੍ਰੈਸ਼ ਦੀ ਵੀ ਜਾਂਚ
ਉਸ ਗ੍ਰਾਂਟ ਦੇ ਮੁਤਾਬਕ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਜਿਸ ਤੋਂ ਇਹ ਆਇਆ ਸੀ। ਇਸ ਲਈ ਕੋਈ ਟੈਸਟ ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ ਪਾਸ ਨਹੀਂ ਹੋ ਸਕਦਾ ਜਦੋਂ ਕੋਈ ਫਲੋ ਚੁੱਪਚਾਪ
ਪਹੁੰਚ ਵਧਾ ਦੇਵੇ, ਅਤੇ ਇੱਕ ਮੈਟਾ-ਟੈਸਟ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ ਆਡਿਟ ਹਰ ਕਿਸਮ ਦੀ ਪਹੁੰਚ-ਵਧੋਤਰੀ ਨੂੰ ਫੜਦਾ ਹੈ।

| ਮਾਪਦੰਡ | ਟੈਸਟ |
| --- | --- |
| ID-JAG ਐਕਸਚੇਂਜ ਡਾਇਗ੍ਰਾਮ ਦੇ ਜਾਰੀਕਰਤਾ ਅਤੇ ਦਰਸ਼ਕ ਅਸਲ ਟੋਕਨਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਇਕਰਾਰਨਾਮਾ ਡਾਇਗ੍ਰਾਮ ਦੇ ਜਾਰੀਕਰਤਾ ਅਤੇ ਦਰਸ਼ਕ ਅਸਲ ਟੋਕਨਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ | `test_c1_client_credentials_contract_issuers_and_audiences` |
| ਸੇਵਾ ਦੀ ਪਛਾਣ ਬਨਾਮ ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਸਾਰਣੀ ਫਿਕਸਚਰਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ | `test_c2_service_identity_versus_user_delegation_table` |
| ਸਿਰਫ਼ ਸਥਾਨਕ ਮੈਟਾਡਾਟਾ, ਸਾਕਟ ਅਸਮਰੱਥ ਕੀਤੇ ਹੋਏ | `test_c3_all_metadata_comes_from_local_fixtures` |
| ਪਾਥ ਵਾਲਾ ਜਾਰੀਕਰਤਾ: ਪਹਿਲਾਂ ਸ਼ਾਮਲ ਕਰਨਾ, ਫਿਰ ਜੋੜਨਾ, SEP-2351 ਦੇ ਕ੍ਰਮ ਅਨੁਸਾਰ | `test_c4_pathful_issuer_insertion_then_appending_order` |
| ਅਧਿਕਾਰ ਸਰਵਰ ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਅਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਉਹੀ ਸਕੋਪਾਂ ਨਾਲ ਮੁੜ-ਅਧਿਕਾਰ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ਨਾਲ ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਅਤੇ `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ਤਿੰਨ ਵੱਖਰੇ ਦਰਸ਼ਕ, ਅਤੇ MCP ਸਰਵਰ ਕਦੇ ਵੀ ID-JAG ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ਗਲਤ ਦਰਸ਼ਕ ਵਾਲਾ ਟੋਕਨ ਅਸਵੀਕਾਰ ਹੁੰਦਾ ਹੈ | `test_wrong_audience_token_rejected` |
| ਜਦੋਂ EMA ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ ਤਾਂ ਵਿਕਲਪਕ ਰਾਹ | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਸਮਰਥਿਤ ਨਹੀਂ ਹਨ | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ਟੋਕਨ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ਮੇਲ ਨਾ ਖਾਣਾ ਅਸਵੀਕਾਰ ਹੁੰਦਾ ਹੈ | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| ਜਾਰੀਕਰਤਾ ਦੀਆਂ ਤਿੰਨ ਜਾਂਚਾਂ ਵੱਖਰੀਆਂ ਹਨ | `test_three_issuer_checks_are_distinct` |
| ਰਿਫ੍ਰੈਸ਼ ਕਦੇ ਵੀ ਸਕੋਪ ਨਹੀਂ ਵਧਾਉਂਦਾ | `test_refresh_never_broadens_scope` |
| EMA ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਦੀ ਬਜਾਏ ਨਵੇਂ ID-JAG ਨਾਲ ਨਵੀਨੀਕਰਨ ਕਰਦਾ ਹੈ | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| ਅਧਿਕਾਰ ਸਰਵਰ ਖਰਾਬ ID-JAG ਅਸਵੀਕਾਰ ਕਰਦਾ ਹੈ: ਗਲਤ `aud`, `resource`, `client_id`, `typ`, ਜਾਂ ਦਸਤਖ਼ਤੀ ਕੁੰਜੀ, ਮਿਆਦ ਪੁੱਗੀ ਹੋਈ, ਵਿਸ਼ਾ ਨਹੀਂ, ਜਾਂ ID-JAG ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਸਕੋਪ | `test_as_rejects_id_jag_claim_violations` |
| IdP ਟੋਕਨ ਐਕਸਚੇਂਜ ਵੇਲੇ ਗਰੁੱਪ ਨੀਤੀ ਅਤੇ ਦਰਸ਼ਕ ਨਿਯਮ ਲਾਗੂ ਕਰਦਾ ਹੈ | `test_idp_enforces_policy_on_token_exchange` |
| ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਹਰ ਸੇਵਾ ਦੀ ਮਨਜ਼ੂਰ ਹੱਦ ਅੰਦਰ ਰਹਿੰਦੇ ਹਨ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ਦੋਵੇਂ ਟੋਕਨ ਐਂਡਪੌਇੰਟ HTTP 400 ਨਾਲ ਕਲਾਇੰਟ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਕਈ ਤਰੀਕੇ ਅਸਵੀਕਾਰ ਕਰਦੇ ਹਨ `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ਅਤੇ `Mcp-Name` ਬਾਡੀ ਨਾਲ ਮੇਲ ਖਾਣਾ ਲਾਜ਼ਮੀ ਹੈ | `test_mcp_request_headers_must_match_body` |
| ਜਾਰੀਕਰਤਾ ਅਨੁਸਾਰ ਕੁੰਜੀਬੱਧ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ | `test_credentials_keyed_by_issuer_after_server_moves` |
| ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕ੍ਰਮ, CIMD, ਅਤੇ DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK ਪ੍ਰਦਾਤਾ ਫਿਕਸਚਰਾਂ ਨਾਲ ਕੰਮ ਕਰਦੇ ਹਨ | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ਆਡਿਟ ਪਹੁੰਚ-ਵਧੋਤਰੀ ਫੜਦਾ ਹੈ | `test_audit_detects_each_kind_of_broadening` |
| ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਅਤੇ ਇਹ README ਫਿਕਸਚਰਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ਇਹ [TypeScript ਪੋਰਟ](solution/typescript/README.md) ਟੈਸਟ ਚਲਾਉਂਦਾ ਹੈ
ਉਸੇ ਆਡਿਟ ਨਾਲ। `solution/typescript`, ਚਲਾਓ `npm ci`, `npm run build`, ਅਤੇ
`npm test`. ਇਹ ਤਿੰਨ ਦਰਸ਼ਕਾਂ, ਗਲਤ ਦਰਸ਼ਕ ਦੀ ਅਸਵੀਕ੍ਰਿਤੀ,
ਵਿਕਲਪਕ ਰਾਹ ਅਤੇ ਉਸਦੀ ਸਾਫ਼ ਅਸਫਲਤਾ, RFC 9207 `iss` ਮੇਲ ਨਾ ਖਾਣ, ਅਸਵੀਕਾਰ ਕੀਤੇ
ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ, ਪਾਥ ਵਾਲੀ ਡਿਸਕਵਰੀ, ਅਤੇ ਜਾਰੀਕਰਤਾ ਅਨੁਸਾਰ ਕੁੰਜੀਬੱਧ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ।

## ਇਸਨੂੰ ਅਸਲ ਟੈਨੈਂਟ ਨਾਲ ਅਜ਼ਮਾਓ

ਇਸ ਲੈਬ ਨੂੰ ਅਸਲ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਦੇ ਖ਼ਿਲਾਫ਼ ਦੁਹਰਾਉਣ ਲਈ, ਪਹਿਲਾਂ ਉਸਦਾ ਪ੍ਰਕਾਸ਼ਿਤ
ਮੈਟਾਡਾਟਾ ਜਾਂਚੋ। ਇਹ ਲੱਭੋ `authorization_grant_profiles_supported` MCP ਦੇ
ਅਧਿਕਾਰ ਸਰਵਰ ਉੱਤੇ ਅਤੇ `identity_chaining_requested_token_types_supported`
IdP ਉੱਤੇ। ਜੇ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਗੈਰਮੌਜੂਦ ਹੈ, ਤਾਂ ਪ੍ਰਦਾਤਾ EMA ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਤੁਹਾਡੇ
ਕਲਾਇੰਟ ਨੂੰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 04 ਵਾਂਗ ਵਿਕਲਪਕ ਰਾਹ ਅਪਣਾਉਣਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨਾਂ ਦੀ ਤੁਲਨਾ
ਵਿੱਚਲੀ ਸਾਰਣੀ ਨਾਲ ਕਰੋ [ਲੈਬ ਦਾ ਹਰ ਟੋਕਨ](#every-token-in-the-lab).

> [!NOTE]
> ਇਹ ਲੈਬ Microsoft Entra ID, Okta ਜਾਂ ਕਿਸੇ ਹੋਰ
> ਹੋਸਟ ਕੀਤੇ IdP ਨਾਲ ਨਹੀਂ ਚਲਾਈ ਗਈ। ਕੀ ਕੋਈ ਦਿੱਤਾ ਪ੍ਰਦਾਤਾ ID-JAG ਜਾਰੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਿਹੜੇ ਕਲੇਮਾਂ ਨਾਲ ਕਰਦਾ ਹੈ, ਇਹ
> **ਅਣ-ਪੁਸ਼ਟੀਸ਼ੁਦਾ** ਹੈ। [Entra ID ਦਾ ਪਾਠ](../mcp-security-entra/README.md)
> ਅਸਲ ਟੈਨੈਂਟ ਨਾਲ ਕੰਮ ਕਰਦਾ ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਸੈਟਅੱਪ ਦਿਖਾਉਂਦਾ ਹੈ।

## ਇਹ ਲੈਬ ਕਿਹੜੀ ਗੱਲ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀ

ਇਹ ਗੱਲਾਂ ਟੈਸਟਾਂ ਦੇ ਦਾਇਰੇ ਤੋਂ ਬਾਹਰ ਹਨ, ਅਤੇ ਹਰ ਇੱਕ ਉੱਤੇ **ਅਣ-ਪੁਸ਼ਟੀਸ਼ੁਦਾ**:

- ਅਸਲ ਪਛਾਣ ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ ਵਿਹਾਰ, ਜਿਸ ਵਿੱਚ Microsoft Entra ID ਅਤੇ Okta ਸ਼ਾਮਲ ਹਨ।
- ਅਸਲ ਨੈੱਟਵਰਕਿੰਗ ਅਤੇ TLS। ਸਾਰੀਆਂ ਬੇਨਤੀਆਂ ਇਨ-ਪ੍ਰੋਸੈੱਸ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਹਨ।
- Python ਲੈਬ ਦੇ ਉਹ ਹਿੱਸੇ ਜਿਨ੍ਹਾਂ ਨੂੰ TypeScript ਪੋਰਟ ਦੁਹਰਾਉਂਦਾ ਨਹੀਂ, ਜਿਵੇਂ ਕਿ
  SDK ਪ੍ਰਦਾਤਾ ਟੈਸਟ ਅਤੇ CIMD ਤੇ DCR ਰਜਿਸਟ੍ਰੇਸ਼ਨ। ਇਸਦਾ README ਉਹਨਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ।
- ਇਸ README ਦੀ Markdown ਲਿੰਟਿੰਗ ਅਤੇ Mermaid ਰੈਂਡਰਿੰਗ।
- ਪੂਰੀ MCP ਸਰਵਰ ਅਨੁਕੂਲਤਾ। ਫਿਕਸਚਰ ਸਰਵਰ ਸਿਰਫ਼ `tools/call` ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।
  ਇਸਦਾ ਸਮਰੱਥਾ ਆਬਜੈਕਟ ਉਹੀ ਹੈ ਜੋ ਇੱਕ `server/discover` ਨਤੀਜੇ ਵਿੱਚ ਹੁੰਦਾ,
  ਪਰ ਇਹ `server/discover` ਵਿਧੀ ਨਹੀਂ ਦਿੰਦਾ।
- ਟੋਕਨ ਐਕਸਚੇਂਜ ਵਿਸ਼ੇ ਵਜੋਂ SAML ਅਸਰਸ਼ਨ ਜਾਂ IdP ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ।
- ਉਤਪਾਦਨ ਕੁੰਜੀ ਪ੍ਰਬੰਧਨ। ਫਿਕਸਚਰ ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਅਸਥਾਈ ਕੁੰਜੀਆਂ ਬਣਾਉਂਦੇ ਹਨ।

## ਇਹ ਹੋਰ ਪਾਠਾਂ ਨਾਲ ਕਿਵੇਂ ਜੁੜਦਾ ਹੈ

- [MCP ਸੁਰੱਖਿਆ](../../02-Security/README.md) MCP ਲਈ OAuth ਦੀ ਜਾਣ-ਪਛਾਣ ਕਰਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ
  TypeScript CIMD ਅਤੇ DCR ਨਮੂਨਾ ਹੈ।
- [Entra ID](../mcp-security-entra/README.md) ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਲਈ ਆਮ Entra ਪਹੁੰਚ
  ਟੋਕਨ ਜਾਰੀ ਕਰਦਾ ਹੈ। ਇਹ ID-JAG ਐਕਸਚੇਂਜ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
- [OAuth 2.0 ਡੈਮੋ](../mcp-oauth2-demo/README.md) Spring ਅਧਿਕਾਰ
  ਸਰਵਰ ਚਲਾਉਂਦਾ ਹੈ `client_credentials`. ਇਹ ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼
  ਐਕਸਟੈਂਸ਼ਨ ਦੇ ਇਕਰਾਰਨਾਮੇ, ਜਿਵੇਂ ਕਲਾਇੰਟ ਅਸਰਸ਼ਨ ਦਰਸ਼ਕ, ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਹੈ।

## ਸਰੋਤ ਦਾ ਪ੍ਰਮਾਣ-ਮੂਲ

ਹੇਠਾਂ ਦਿੱਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਪੰਨਿਆਂ ਦੇ ਮੁਤਾਬਕ 2026-12-03 ਨੂੰ ਜਾਂਚਿਆ ਗਿਆ। ਦੋਵੇਂ ਅਧਿਕਾਰ
ਐਕਸਟੈਂਸ਼ਨ ਇਸ ਤਰ੍ਹਾਂ ਦਰਜ ਹਨ: **ਸਥਿਰ** ਵਿੱਚ
[ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੇ ਝਲਕ ਪੰਨੇ](https://modelcontextprotocol.io/extensions/overview).

### ਮਿਆਰੀ ਸਰੋਤ

| ਵਿਸ਼ਾ | ਸਰੋਤ | ਸਥਿਤੀ |
| --- | --- | --- |
| EMA: ਟੋਕਨ ਐਕਸਚੇਂਜ `audience` ਅਤੇ `resource` (ਲਾਜ਼ਮੀ), ਪਹੁੰਚ ਟੋਕਨ ਦਰਸ਼ਕ (ਲਾਜ਼ਮੀ), ਡਿਸਕਵਰੀ ਰਾਹੀਂ `authorization_grant_profiles_supported` | [EMA ਝਲਕ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA ਵਿਸ਼ੇਸ਼ਤਾ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) ਭਾਗ 4, 5.1, 6 | SEP-990, ਸਥਿਰ |
| ID-JAG ਫਾਰਮੈਟ, `typ` `oauth-id-jag+jwt`, ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਨਹੀਂ (ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ), IdP ਮੈਟਾਡਾਟਾ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) ਭਾਗ 4.4.1, 4.4.3, 7 | IETF ਇੰਟਰਨੈੱਟ ਡਰਾਫਟ |
| ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼: ਅਸਰਸ਼ਨ `iss`, `sub`, ਅਤੇ `aud` (ਸਿਰਫ਼ ਜਾਰੀਕਰਤਾ), ਕਲਾਇੰਟ ਸਮਰੱਥਾ `_meta`, ਵਿਕਲਪਿਕ ਸਰਵਰ ਇਸ਼ਤਿਹਾਰ | [OAuth ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [ਵਿਸ਼ੇਸ਼ਤਾ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, ਸਥਿਰ |
| ਐਕਸਟੈਂਸ਼ਨ ਚੋਣਵਾਂ ਹਨ; ਸਮਰਥਨ ਨਾ ਹੋਣ 'ਤੇ ਵਿਕਲਪਕ ਰਾਹ ਅਪਣਾਓ ਜਾਂ ਅਸਵੀਕਾਰ ਕਰੋ | [ਐਕਸਟੈਂਸ਼ਨਾਂ ਦਾ ਝਲਕ ਪੰਨਾ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | ਮੌਜੂਦਾ |
| ਪਾਥ ਵਾਲੇ ਜਾਰੀਕਰਤਾ ਦੀ ਡਿਸਕਵਰੀ ਦਾ ਕ੍ਰਮ (ਲਾਜ਼ਮੀ), ਮੈਟਾਡਾਟਾ ਦਾ ਸਹੀ ਜਾਰੀਕਰਤਾ (ਲਾਜ਼ਮੀ) | [ਅਧਿਕਾਰ ਸਰਵਰ ਡਿਸਕਵਰੀ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (ਹੋ ਸਕਦਾ ਹੈ), ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਮੰਨ ਕੇ ਨਹੀਂ ਚੱਲਣਾ (ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ), ਸਰੋਤ ਮੈਟਾਡਾਟਾ ਵਿੱਚ ਨਹੀਂ (ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ) | [ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| ਸਟੈਪ-ਅੱਪ ਸਕੋਪਾਂ ਦੇ ਮਿਲਾਪ ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ | [ਸਟੈਪ-ਅੱਪ ਅਧਿਕਾਰ ਫਲੋ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ਅਧਿਕਾਰ ਜਵਾਬ `iss` ਪ੍ਰਮਾਣਿਕਤਾ (ਲਾਜ਼ਮੀ), ਸਧਾਰਨਕਰਨ ਨਹੀਂ (ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ) | [ਅਧਿਕਾਰ ਜਵਾਬ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕ੍ਰਮ (ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ), `application_type` (ਲਾਜ਼ਮੀ), ਜਾਰੀਕਰਤਾ ਅਨੁਸਾਰ ਕੁੰਜੀਬੱਧ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ (ਲਾਜ਼ਮੀ) | [ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ਅਪ੍ਰਚਲਿਤ |
| ਰਿਫ੍ਰੈਸ਼ ਸਕੋਪ ਨਹੀਂ ਵਧਾ ਸਕਦਾ | [RFC 6749 ਭਾਗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| ਮੈਟਾਡਾਟਾ URL ਅਤੇ ਜਾਰੀਕਰਤਾ ਦਾ ਮੇਲ | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) ਭਾਗ 3.1 ਅਤੇ 3.3 | RFC |
| ਪਹੁੰਚ ਟੋਕਨ `typ` `at+jwt` ਅਤੇ `iss` ਅਤੇ `aud` ਜਾਂਚਾਂ | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) ਭਾਗ 4 | RFC |
| ਟੋਕਨ ਐਕਸਚੇਂਜ, JWT ਬੇਅਰਰ ਗ੍ਰਾਂਟ ਅਤੇ ਕਲਾਇੰਟ ਅਸਰਸ਼ਨ, PKCE, ਸਰੋਤ ਸੰਕੇਤਕ, ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਮੈਟਾਡਾਟਾ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ਲੈਬ ਅਭਿਆਸ, ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ

- ਇਹ `user_delegation_required` ਗਲਤੀ ਅਤੇ ਇਹ ਨਿਯਮ ਕਿ ਸੇਵਾ ਟੋਕਨ ਯੂਜ਼ਰ ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰ ਸਕਦੇ
  ਇਸ ਲੈਬ ਦੀ ਸਰਵਰ ਨੀਤੀ ਹਨ।
- IdP ਦੀ ਗਰੁੱਪ ਨੀਤੀ, ਪ੍ਰਤੀ-ਸੇਵਾ ਸਕੋਪ ਮਨਜ਼ੂਰੀਆਂ, ਅਤੇ
  ਅਧਿਕਾਰ ਸਰਵਰ ਵੱਲੋਂ `offline_access` ਨੂੰ ਛੱਡਣ ਦੀ ਚੋਣ ਫਿਕਸਚਰ ਸੈਟਿੰਗਾਂ ਹਨ।
- ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਅਸਵੀਕਾਰ ਹੋਣ ਤੋਂ ਬਾਅਦ ਉਹੀ ਸਕੋਪਾਂ ਨਾਲ ਮੁੜ-ਅਧਿਕਾਰ ਪ੍ਰਾਪਤ ਕਰਨਾ ਇੱਕ ਸੁਰੱਖਿਅਤ
  ਅਭਿਆਸ ਹੈ, ਜੋ ਉੱਪਰ ਦਿੱਤੇ MUST NOT ਨਿਯਮ ਤੋਂ ਨਿਕਲਦਾ ਹੈ। ਵਿਸ਼ੇਸ਼ਤਾ ਇਹ
  ਨਿਰਧਾਰਤ ਨਹੀਂ ਕਰਦੀ ਕਿ ਕਲਾਇੰਟ ਅੱਗੇ ਕੀ ਕਰੇ।
- ਯੂਜ਼ਰ ਵਿਸ਼ੇ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਕਲਾਇੰਟ ID ਨੂੰ ਅਸਵੀਕਾਰ ਕਰਨਾ, ਮੁੜ ਚਲਾਏ ਗਏ
  ਅਸਰਸ਼ਨਾਂ ਨੂੰ ਰੱਦ ਕਰਨਾ, ਅਤੇ ਅਸਰਸ਼ਨ ਦੀ ਮਿਆਦ 300 ਸਕਿੰਟ ਤੱਕ ਸੀਮਿਤ ਕਰਨਾ ਸੁਰੱਖਿਆ ਮਜ਼ਬੂਤ ਕਰਨ ਦੇ
  ਵਿਕਲਪ ਹਨ।
- `X-Fixture-User` ਬ੍ਰਾਊਜ਼ਰ ਸੈਸ਼ਨ ਦੀ ਥਾਂ ਵਰਤਿਆ ਗਿਆ ਹੈ। ਅਸਲ ਅਧਿਕਾਰ ਸਰਵਰ
  ਕੂਕੀਜ਼ ਅਤੇ ਸਾਈਨ-ਇਨ ਪੰਨਾ ਵਰਤਦੇ ਹਨ।

ਵਾਪਸ ਜਾਓ [ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->