# CIMD ਅਧਿਕਾਰਕਰਨ ਦਾ ਨਮੂਨਾ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ਵਿਕਲਪਿਕ ਉੱਨਤ ਲੈਬ। ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** 60–120 ਮਿੰਟ, ਸੈੱਟਅੱਪ ਤੋਂ ਇਲਾਵਾ,
ਡਾਊਨਲੋਡਾਂ, ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਕਲਾਉਡ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਸਮੇਤ ਨਹੀਂ। ਪਹਿਲਾਂ
[ਸੁਰੱਖਿਆ ਪਾਠ](../../README.md), [ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](../../../03-GettingStarted/11-simple-auth/README.md),
ਅਤੇ [OAuth ਪਾਠ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ਪੂਰਾ ਕਰੋ।
ਇਸ ਲੈਬ ਲਈ ਇੱਕ ਅਨੁਕੂਲ ਬਾਹਰੀ ਅਧਿਕਾਰਕਰਨ ਪ੍ਰਦਾਤਾ ਅਤੇ ਜਨਤਕ
HTTPS ਐਂਡਪੌਇੰਟ ਦੀ ਲੋੜ ਹੈ; ਸਥਾਨਕ ਟੈਸਟਾਂ ਲਈ ਨਹੀਂ।
ਉੱਨਤ ਸ਼ਰਤਾਂ [JWT, PKCE ਅਤੇ ਸੰਬੰਧਿਤ ਅਧਿਕਾਰਕਰਨ ਧਾਰਨਾਵਾਂ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀਆਂ ਹਨ।](../../README.md#terms-for-the-advanced-references)
ਇਹ TypeScript ਨਮੂਨਾ ਉਹਨਾਂ ਦੋ ਤਰੀਕਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨਾਲ OAuth ਕਲਾਇੰਟ ਪਛਾਣ ਪ੍ਰਾਪਤ ਕਰ ਸਕਦਾ ਹੈ

ਸੁਰੱਖਿਅਤ MCP ਸਰਵਰ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ:
ਕਲਾਇੰਟ ਆਈਡੀ ਮੈਟਾਡੇਟਾ ਦਸਤਾਵੇਜ਼

- **CIMD (ਇੱਕ ਸਥਿਰ HTTPS URL ਨੂੰ)** ਵਜੋਂ ਵਰਤਦੇ ਹਨ। ਇਹ ਕਲਾਇੰਟਾਂ ਅਤੇ ਅਧਿਕਾਰਕਰਨ
  `client_id`ਸਰਵਰਾਂ ਲਈ ਪਸੰਦੀਦਾ ਤਰੀਕਾ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿਚਕਾਰ ਪਹਿਲਾਂ ਤੋਂ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਹੈ।
  ਡਾਇਨਾਮਿਕ ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ
- **DCR (ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਨੂੰ)** ਰਨਟਾਈਮ 'ਤੇ ਇੱਕ ਅਪਾਰਦਰਸ਼ੀ ਕਲਾਇੰਟ ਆਈਡੀ ਬਣਾਉਣ ਲਈ ਕਹਿੰਦਾ ਹੈ। MCP
  DCR ਨੂੰ ਸਿਰਫ਼ ਪਿਛਲੀ ਵਰਜਨ ਨਾਲ `2026-07-28` ਅਨੁਕੂਲਤਾ ਲਈ ਰੱਖਦਾ ਹੈ।
  ਇਹ ਨਮੂਨਾ ਸਥਿਰ MCP TypeScript SDK v2 ਅਤੇ ਸਟੇਟਲੈੱਸ

MCP
ਬੇਨਤੀ ਮਾਡਲ ਵਰਤਦਾ ਹੈ। ਇਹ ਬਾਹਰੀ OAuth 2.1 `2026-07-28` OpenID/Connect ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ, ਜਿਵੇਂ Auth0, ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। MCP ਸਰਵਰ ਇੱਕ ਰਿਸੋਰਸ
ਸਰਵਰ ਹੈ: ਇਹ ਐਕਸੈੱਸ ਟੋਕਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਪਰ ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ ਜਾਂ ਟੋਕਨ ਜਾਰੀ ਨਹੀਂ ਕਰਦਾ।
ਟੋਕਨ।
ਟੀਚਾ

**MCP:** [TypeScript ਸਰਵਰ `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
ਕਲਾਇੰਟ/ਕੋਰ/Node ਐਡੈਪਟਰ **2.4.0**, ਅਤੇ Express **2.1.2**, ਐਡੈਪਟਰ
ਸਰਵਰ ਪੁਰਾਣੇ ਟ੍ਰੈਫਿਕ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ; ਟੈਸਟ ਕਲਾਇੰਟ **2.0.2**. ਸੰਸ਼ੋਧਨ ਨੂੰ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ, ਨਾ ਕਿ ਆਟੋਮੈਟਿਕ ਪੁਰਾਣੇ ਫਾਲਬੈਕ ਨੂੰ ਚਾਲੂ ਕਰਦੇ ਹਨ।
ਅਧਿਕਾਰਕਰਨ ਦੀਆਂ ਲੋੜਾਂ
[ਅਤੇ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਤਰੀਕੇ [ਦੀ ਪਾਲਣਾ ਕਰੋ।](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਹ ਨਮੂਨਾ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝਾਉਣਾ ਕਿ ਨਵੇਂ MCP ਕਲਾਇੰਟਾਂ ਲਈ DCR ਨਾਲੋਂ CIMD ਕਿਉਂ ਪਸੰਦੀਦਾ ਹੈ।
- ਜਨਤਕ ਨੇਟਿਵ ਕਲਾਇੰਟ ਲਈ ਇੱਕ ਵੈਧ CIMD ਦਸਤਾਵੇਜ਼ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨਾ।
- OAuth ਖੋਜ ਅਤੇ JWT ਪ੍ਰਮਾਣਿਕਤਾ ਲਈ MCP ਰਿਸੋਰਸ ਸਰਵਰ ਕੌਂਫਿਗਰ ਕਰਨਾ।
- ਇੱਕੋ MCP ਸਰਵਰ ਅਤੇ ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਨਾਲ CIMD ਅਤੇ DCR ਦੀ ਜਾਂਚ ਕਰਨਾ।
- MCP ਟੂਲ ਅੰਦਰ OAuth ਸਕੋਪ ਲਾਗੂ ਕਰਨਾ।
- ਪਛਾਣਨਾ ਕਿ ਕਿਹੜੀਆਂ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਕਲਾਇੰਟ, ਰਿਸੋਰਸ ਸਰਵਰ ਅਤੇ
  ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਦੀਆਂ ਹਨ।

## ਆਰਕੀਟੈਕਚਰ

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

ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵਿਧੀ ਚੁਣਦਾ ਅਤੇ ਪ੍ਰਮਾਣਿਤ ਕਰਦਾ ਹੈ।
MCP ਸਰਵਰ ਸਿਰਫ਼ ਨਤੀਜੇ ਵਜੋਂ ਮਿਲਿਆ ਪ੍ਰਮਾਣਿਤ `client_id` ਕਲੇਮ ਵੇਖਦਾ ਹੈ। ਪਾਥ ਵਾਲੇ HTTPS URL
ਦਾ CIMD ਪਛਾਣ-ਰੂਪ ਹੁੰਦਾ ਹੈ; ਇਸ ਨਾਲ ਇਹ ਸਾਬਤ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਪ੍ਰਦਾਤਾ ਨੇ ਮੈਟਾਡੇਟਾ ਦਸਤਾਵੇਜ਼
ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ ਹੈ। ਅਪਾਰਦਰਸ਼ੀ ਆਈਡੀ ਨਾਲ DCR ਸਾਬਤ ਨਹੀਂ ਹੁੰਦਾ, ਕਿਉਂਕਿ ਪਹਿਲਾਂ ਤੋਂ
ਰਜਿਸਟਰ ਕੀਤਾ ਕਲਾਇੰਟ ਵੀ ਅਪਾਰਦਰਸ਼ੀ ਆਈਡੀ ਵਰਤ ਸਕਦਾ ਹੈ; ਵਿਕਲਪਿਕ
`DCR_CLIENT_ID_PREFIX` ਸੈਟਿੰਗ ਪ੍ਰਦਾਤਾ-ਵਿਸ਼ੇਸ਼ ਡੈਮੋ ਸੰਕੇਤ ਦਿੰਦੀ ਹੈ।

## ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਤਰਜੀਹ

ਜਿਹੜੇ MCP ਕਲਾਇੰਟ ਹਰ ਵਿਧੀ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ ਇਹ ਕ੍ਰਮ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ:

1. ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟਰ ਕੀਤੀ ਕਲਾਇੰਟ ਜਾਣਕਾਰੀ ਵਰਤੋ, ਜੇ ਇਹ ਪਹਿਲਾਂ ਹੀ ਉਪਲਬਧ ਹੋਵੇ।
2. CIMD ਵਰਤੋ, ਜੇ ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਇਸ ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੋਵੇ
   `client_id_metadata_document_supported: true`.
3. DCR ਸਿਰਫ਼ ਫਾਲਬੈਕ ਵਜੋਂ ਵਰਤੋ, ਜਦੋਂ ਸਰਵਰ ਇਸ ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੋਵੇ
   `registration_endpoint`.
4. ਜੇ ਉਪਰੋਕਤ ਵਿੱਚੋਂ ਕੁਝ ਵੀ
   ਉਪਲਬਧ ਨਾ ਹੋਵੇ ਤਾਂ ਵਰਤੋਂਕਾਰ ਤੋਂ ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟਰ ਕੀਤੀ ਕਲਾਇੰਟ ਜਾਣਕਾਰੀ ਮੰਗੋ।

## ਪ੍ਰੋਜੈਕਟ ਲੇਆਉਟ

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

## ਪੂਰਵ-ਲੋੜਾਂ

- Node.js **26.14.0 LTS** ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ। ਸਕ੍ਰਿਪਟਾਂ ਵਰਤਦੀਆਂ ਹਨ `--env-file` ਅਤੇ `--import`.
- ਇੱਕ OAuth 2.1/OpenID Connect ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਜੋ ਇਹਨਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ:
  - S256 PKCE ਨਾਲ Authorization code flow।
  - OAuth Protected Resource Metadata ਅਤੇ Resource Indicators।
  - JWT ਐਕਸੈੱਸ ਟੋਕਨ ਅਤੇ JWKS ਐਂਡਪੌਇੰਟ।
  - CIMD, ਅਤੇ ਜੇ ਪੁਰਾਣੇ ਫਾਲਬੈਕ ਦੀ ਤੁਲਨਾ ਕਰਨੀ ਹੋਵੇ ਤਾਂ DCR ਵੀ।
- MCP Inspector **2.18.0** ਜਾਂ ਕੋਈ ਹੋਰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਆਧੁਨਿਕ MCP `2026-07-28` ਕਲਾਇੰਟ।
- CIMD ਦਸਤਾਵੇਜ਼ ਲਈ ਜਨਤਕ HTTPS URL। ਡਿਵੈਲਪਮੈਂਟ ਟਨਲ
  ਲੈਬ ਲਈ ਢੁੱਕਵੀਂ ਹੈ; ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਸਥਿਰ ਡੋਮੇਨ ਵਰਤੋ।

## ਇੰਸਟਾਲ ਅਤੇ ਟੈਸਟ ਕਰੋ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell ਵਿੱਚ ਇਸ ਦੀ ਬਜਾਏ `cd 02-Security\samples\cimd-dcr-auth` ਵਰਤੋ। ਫਿਰ ਚਲਾਓ:

```bash
npm ci
npm run build
npm test
```

ਟੈਸਟ ਅਸਥਾਈ ਸਥਾਨਕ ਸਾਈਨਿੰਗ ਕੁੰਜੀਆਂ, ਲੂਪਬੈਕ ਟੈਸਟ ਇਸ਼ੂਅਰ ਅਤੇ
ਉਹੀ HTTP ਐਪਲੀਕੇਸ਼ਨ ਅਤੇ JWT ਵੈਰੀਫਾਇਰ ਵਰਤਦੇ ਹਨ ਜੋ `npm start`ਵਰਤਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਲਈ ਕਿਸੇ
ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਖਾਤੇ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਸਫਲ ਰਨ ਬਿਨਾਂ ਅਸਫਲ ਟੈਸਟਾਂ ਦੇ ਮੁੱਕਦਾ ਹੈ।
ਟੈਸਟ ਇਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ:

- CIMD ਦਸਤਾਵੇਜ਼ ਦਾ ਰੂਪ ਅਤੇ URL ਦੀਆਂ ਪਾਬੰਦੀਆਂ।
- URL ਅਤੇ ਅਪਾਰਦਰਸ਼ੀ ਕਲਾਇੰਟ ਆਈਡੀ ਦੀ ਸਹੀ ਵਰਗੀਕਰਨ।
- DCR ਬੇਨਤੀ ਅਤੇ ਜਵਾਬ ਦੀ ਸੰਭਾਲ।
- ਅਸੁਰੱਖਿਅਤ, ਗੈਰ-ਲੂਪਬੈਕ DCR ਐਂਡਪੌਇੰਟਾਂ ਨੂੰ ਰੱਦ ਕਰਨਾ।
- JWT ਦਸਤਖ਼ਤ, ਇਸ਼ੂਅਰ, ਆਡੀਅੰਸ, ਮਿਆਦ-ਪੂਰੀ, ਕਲਾਇੰਟ ਆਈਡੀ ਅਤੇ ਸਕੋਪ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ।
- ਅਸਲ HTTP ਰਾਹੀਂ ਖੋਜ ਅਤੇ ਦੋਵੇਂ ਟੂਲ, ਬਿਨਾਂ ਹੈਂਡਸ਼ੇਕ ਜਾਂ ਸੈਸ਼ਨ ਹੈਡਰਾਂ ਦੇ।
- `resultType`ਨਿੱਜੀ ਕੈਸ਼ ਸੰਕੇਤ, ਲਾਜ਼ਮੀ HTTP ਹੈਡਰ ਅਤੇ `-32022` ਗਲਤੀਆਂ।
- ਹੋਸਟ/Origin ਜਾਂਚਾਂ, Bearer ਪਾਰਸਿੰਗ, ਟੋਕਨ ਰੱਦ ਕਰਨਾ ਅਤੇ HTTP `403` ਸਕੋਪ ਵਧਾਉਣਾ।
- RFC 8707 ਨਾਲ S256 authorization-code ਐਕਸਚੇਂਜ `resource` ਅਤੇ ਇਸ਼ੂਅਰ-ਕੁੰਜੀ ਵਾਲੇ
  ਅਧਿਕਾਰਕ SDK ਕਲਾਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ ਪ੍ਰਮਾਣ-ਪੱਤਰ। ਫਿਕਸਚਰ ਵਰਤੋਂਕਾਰ ਦੀ ਸਹਿਮਤੀ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ;
  ਇਹ ਇੰਟਰਐਕਟਿਵ ਬ੍ਰਾਊਜ਼ਰ ਜਾਂ ਅਸਲ ਪ੍ਰਦਾਤਾ-ਸਾਈਨ-ਇਨ ਟੈਸਟ ਨਹੀਂ ਹੈ।
- ਕੋਡ ਐਕਸਚੇਂਜ ਤੋਂ ਪਹਿਲਾਂ RFC 9207 ਜਾਂਚਾਂ, ਜਿਸ ਵਿੱਚ ਮੌਜੂਦ `iss` ਇਸ਼ਤਿਹਾਰ
  ਤੋਂ ਬਿਨਾਂ ਅਤੇ ਗੁੰਮ `iss` ਸ਼ਾਮਲ ਹਨ, ਜਦੋਂ ਸਮਰਥਨ ਦਾ ਐਲਾਨ ਕੀਤਾ ਗਿਆ ਹੋਵੇ।
- ਵੱਖਰਾ ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਚੁਣਨ ਤੋਂ ਬਾਅਦ ਨਵੀਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ।

ਫਿਕਸਚਰ ਜਨਤਕ CIMD URL ਤੋਂ ਸਮੱਗਰੀ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਪ੍ਰੋਡਕਸ਼ਨ
ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਲਾਗੂ ਕਰਦਾ ਹੈ। ਜਨਤਕ HTTPS ਦਸਤਾਵੇਜ਼ ਹੋਸਟਿੰਗ ਅਤੇ ਤੁਹਾਡੇ ਪ੍ਰਦਾਤਾ ਦੀ ਸਹਿਮਤੀ,
CIMD ਪ੍ਰਮਾਣਿਕਤਾ, ਰਿਫ੍ਰੈਸ਼-ਟੋਕਨ ਨੀਤੀ ਅਤੇ ਡੈਸ਼ਬੋਰਡ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਹਾਲੇ ਵੀ
ਹੱਥੀਂ ਜਾਂਚ ਕਰਨ ਦੀ ਲੋੜ ਹੈ।

### Inspector ਇੰਟੀਗ੍ਰੇਸ਼ਨ

ਸੈੱਟ ਕਰੋ `INSPECTOR_CLI` ਇੰਸਟਾਲ ਕੀਤੇ ਜਾਂ ਸਰੋਤ ਤੋਂ ਬਣਾਏ Inspector
2.18.0 CLI ਐਂਟਰੀ ਪੁਆਇੰਟ ਦੇ ਪੂਰੇ ਪਾਥ 'ਤੇ, ਫਿਰ ਚਲਾਓ:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

ਇਹ ਇਕੱਲੀਆਂ ਲੂਪਬੈਕ ਸੇਵਾਵਾਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਅਸਲ Inspector ਨੂੰ
`--transport http --protocol-era modern --connect-timeout 15000`ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ,
ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ, ਪ੍ਰਮਾਣਿਤ ਟੈਸਟ JWT ਨਾਲ ਦੋਵੇਂ ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ ਅਤੇ ਸਭ ਕੁਝ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।
ਇਹ ਤੁਹਾਡੀ ਸੰਭਾਲੀ ਹੋਈ OAuth ਸਥਿਤੀ ਨਹੀਂ ਵਰਤਦਾ।

## ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਕੌਂਫਿਗਰ ਕਰੋ

ਕੰਟਰੋਲਾਂ ਦੇ ਸਹੀ ਨਾਂ ਪ੍ਰਦਾਤਾ ਮੁਤਾਬਕ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ। ਇਹ ਸਮਰੱਥਾਵਾਂ ਕੌਂਫਿਗਰ ਕਰੋ:

1. ਇੱਕ API ਜਾਂ ਰਿਸੋਰਸ ਸਰਵਰ ਬਣਾਓ, ਜਿਸ ਦਾ ਪਛਾਣਕਰਤਾ ਤੁਹਾਡੇ MCP
   URL ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦਾ ਹੋਵੇ, ਜਿਸ ਵਿੱਚ `/mcp`ਸ਼ਾਮਲ ਹੋਵੇ, ਉਦਾਹਰਨ ਲਈ `http://127.0.0.1:3001/mcp`.
2. RS256 ਐਕਸੈੱਸ ਟੋਕਨ ਵਰਤੋ ਅਤੇ ਇੱਕ `client_id` ਜਾਂ `azp` ਕਲੇਮ ਸ਼ਾਮਲ ਕਰੋ।
3. ਸ਼ਾਮਲ ਕਰੋ `tool:greet` ਅਨੁਮਤੀ ਜਾਂ ਸਕੋਪ।
4. ਜਨਤਕ ਨੇਟਿਵ ਕਲਾਇੰਟਾਂ ਲਈ S256 PKCE ਨਾਲ authorization code flow ਚਾਲੂ ਕਰੋ।
5. Client ID Metadata Documents ਚਾਲੂ ਕਰੋ।
6. ਸਿਰਫ਼ ਤੁਲਨਾ ਲਈ Dynamic Client Registration ਚਾਲੂ ਕਰੋ।
7. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਮੈਟਾਡੇਟਾ ਇਹਨਾਂ ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੈ:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` ਜਦੋਂ DCR ਚਾਲੂ ਹੋਵੇ
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` ਜਦੋਂ ਜਵਾਬ
     RFC 9207 ਸ਼ਾਮਲ ਕਰਦੇ ਹੋਣ `iss`

### Auth0 ਉਦਾਹਰਨ

Auth0 ਲਈ Client ID Metadata Document Registration, OIDC Dynamic
Application Registration ਅਤੇ Resource Parameter ਅਨੁਕੂਲਤਾ ਚਾਲੂ ਕਰੋ। ਇੱਕ API ਬਣਾਓ
ਜਿਸ ਦਾ ਪਛਾਣਕਰਤਾ ਸਹੀ MCP URL ਹੋਵੇ ਅਤੇ `tool:greet` ਅਨੁਮਤੀ ਸ਼ਾਮਲ ਕਰੋ।
ਟੈਸਟ ਵਰਤੋਂਕਾਰ ਅਤੇ ਤੀਜੀ-ਧਿਰ ਦੇ ਕਲਾਇੰਟਾਂ ਨੂੰ ਉਸ ਅਨੁਮਤੀ ਦੀ ਬੇਨਤੀ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ।

ਪ੍ਰਦਾਤਾ ਡੈਸ਼ਬੋਰਡ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਉਪਲਬਧਤਾ ਸਮੇਂ ਨਾਲ ਬਦਲਦੀ ਰਹਿੰਦੀ ਹੈ।
ਇਸ ਲੈਬ ਤੋਂ ਬਾਹਰ ਇਹ ਸੈਟਿੰਗਾਂ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਦਾਤਾ ਦੇ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ।

## ਨਮੂਨਾ ਕੌਂਫਿਗਰ ਕਰੋ

ਬਣਾਓ `.env` ਉਦਾਹਰਨ ਤੋਂ:

```powershell
Copy-Item .env.example .env
```

bash-ਅਨੁਕੂਲ ਸ਼ੈੱਲਾਂ 'ਤੇ:

```bash
cp .env.example .env
```

ਇਹ ਮੁੱਲ ਸੈੱਟ ਕਰੋ:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

ਮਹੱਤਵਪੂਰਨ ਵੇਰਵੇ:

- `AUTHORIZATION_SERVER_ISSUER` ਦਾ ਬਿਲਕੁਲ ਮੇਲ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ `issuer` ਖੋਜੇ ਗਏ
  ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਮੈਟਾਡੇਟਾ ਵਿੱਚ, ਅੰਤਲੇ ਸਲੈਸ਼ ਸਮੇਤ।
- `MCP_SERVER_URL` ਦਾ ਐਕਸੈੱਸ ਟੋਕਨ ਆਡੀਅੰਸ ਨਾਲ ਮੇਲ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ।
- `CLIENT_METADATA_URL` HTTPS ਵਰਤਣਾ, ਰੂਟ ਤੋਂ ਇਲਾਵਾ ਪਾਥ ਰੱਖਣਾ ਅਤੇ ਇਹ
  ਜਨਤਕ URL ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ ਜੋ ਮੈਟਾਡੇਟਾ ਰੂਟ ਸਰਵ ਕਰਦਾ ਹੈ। ਕਵੇਰੀ ਸਤਰਾਂ ਅਤੇ ਫ੍ਰੈਗਮੈਂਟ
  ਰੱਦ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਤਾਂ ਜੋ ਰੂਟ ਅਤੇ `client_id` ਇੱਕੋ ਜਿਹੇ ਰਹਿਣ।
- `OAUTH_REDIRECT_URIS` ਕੌਮਿਆਂ ਨਾਲ ਵੱਖ ਕੀਤੀ ਮਨਜ਼ੂਰ-ਸੂਚੀ ਹੈ। ਮੂਲ ਮੁੱਲ MCP
  Inspector ਦਾ ਲੂਪਬੈਕ ਕਾਲਬੈਕ ਹੈ।
- `DCR_CLIENT_ID_PREFIX` ਵਿਕਲਪਿਕ ਅਤੇ ਪ੍ਰਦਾਤਾ-ਵਿਸ਼ੇਸ਼ ਹੈ। ਇਸ ਨੂੰ ਖਾਲੀ ਛੱਡੋ ਜਦੋਂ
  ਤੁਹਾਡੇ ਪ੍ਰਦਾਤਾ ਕੋਲ ਭਰੋਸੇਯੋਗ DCR ਪ੍ਰੀਫਿਕਸ ਨਾ ਹੋਵੇ।

## CIMD ਦਸਤਾਵੇਜ਼ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ

ਇੱਕ ਟਨਲ ਸ਼ੁਰੂ ਕਰੋ ਜੋ ਇਸਦੇ ਜਨਤਕ HTTPS ਮੂਲ ਨੂੰ ਅੱਗੇ ਭੇਜੇ `127.0.0.1:3001`.
ਸੈੱਟ ਕਰੋ `CLIENT_METADATA_URL` ਉਸ ਮੂਲ ਅਤੇ `/client-metadata.json`ਨਾਲ, ਫਿਰ ਚਲਾਓ:

```bash
npm run build
npm start
```

ਦੋਵੇਂ ਖੋਜ ਦਸਤਾਵੇਜ਼ਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

ਹੈਲਥ ਐਂਡਪੌਇੰਟ `{"status":"ok"}`ਵਾਪਸ ਕਰਦਾ ਹੈ; ਮੈਟਾਡੇਟਾ ਐਂਡਪੌਇੰਟ
JSON ਵਾਪਸ ਕਰਦੇ ਹਨ। ਕਲਾਇੰਟ ਮੈਟਾਡੇਟਾ ਵਿੱਚ `client_id` ਅਤੇ ਸੁਰੱਖਿਅਤ ਰਿਸੋਰਸ ਮੈਟਾਡੇਟਾ ਵਿੱਚ ਰਿਸੋਰਸ ਪਛਾਣਕਰਤਾ ਦੀ ਜਾਂਚ ਕਰੋ ਕਿ ਉਹ ਤੁਹਾਡੇ ਕੌਂਫਿਗਰ ਕੀਤੇ URL ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ।
ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।

ਜਨਤਕ HTTPS ਮੈਟਾਡੇਟਾ URL ਵੱਲੋਂ ਵਾਪਸ ਕੀਤਾ `client_id` ਉਸ URL ਨਾਲ ਬਾਈਟ-ਦਰ-ਬਾਈਟ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿਹਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਟੋਕਨ ਜਾਰੀ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਨੂੰ ਦਸਤਾਵੇਜ਼ ਅਤੇ
ਇਸਦੇ ਰੀਡਾਇਰੈਕਟ URI ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ।

> [!NOTE]
> ਲੈਬ ਨੂੰ ਛੋਟਾ ਰੱਖਣ ਲਈ ਨਮੂਨਾ ਕਲਾਇੰਟ ਦਸਤਾਵੇਜ਼ ਅਤੇ MCP ਰਿਸੋਰਸ ਸਰਵਰ ਨੂੰ ਇੱਕੋ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਹੋਸਟ ਕਰਦਾ ਹੈ।
> ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ MCP ਕਲਾਇੰਟ ਆਪਣੇ CIMD ਦਸਤਾਵੇਜ਼ ਦਾ ਮਾਲਕ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਰਿਸੋਰਸ ਸਰਵਰ ਤੋਂ
> ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਹੋਸਟ ਕਰਦਾ ਹੈ।

## CIMD ਅਤੇ DCR ਦੀ ਤੁਲਨਾ ਕਰੋ

MCP Inspector ਸ਼ੁਰੂ ਕਰੋ:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP ਵਰਤੋ ਅਤੇ ਇਸ ਨਾਲ ਕਨੈਕਟ ਕਰੋ `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0 ਨੂੰ **ਆਧੁਨਿਕ** ਪ੍ਰੋਟੋਕੋਲ ਮੋਡ ਵਿੱਚ ਵਰਤੋ; ਆਟੋਮੈਟਿਕ
ਪੁਰਾਣਾ ਫਾਲਬੈਕ ਨਾ ਚੁਣੋ। ਜੇ ਰਜਿਸਟਰੀ ਨੇ 2.18.0 ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ
[ਅਧਿਕਾਰਕ ਰਿਲੀਜ਼ ਸਰੋਤ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
ਵਰਤੋ, ਇਸ ਦੀ ਥਾਂ ਪੁਰਾਣਾ Inspector ਨਾ ਵਰਤੋ।

### CIMD (ਪਸੰਦੀਦਾ)

1. ਜਨਤਕ `CLIENT_METADATA_URL` ਨੂੰ OAuth Client ID ਵਜੋਂ ਦਾਖ਼ਲ ਕਰੋ।
2. ਬੇਨਤੀ ਕਰੋ `tool:greet` ਅਤੇ ਆਪਣੇ ਪ੍ਰਦਾਤਾ ਲਈ ਲੋੜੀਂਦੇ ਹੋਰ ਪਛਾਣ ਸਕੋਪ।
3. ਸਾਈਨ-ਇਨ ਅਤੇ ਸਹਿਮਤੀ ਪੂਰੀ ਕਰੋ।
4. ਕਾਲ ਕਰੋ `registration-info`. ਇਹ ਦਿਖਾਉਂਦਾ ਹੈ `mechanism: "cimd"`.
5. ਕਾਲ ਕਰੋ `greet` ਨਾਲ `{"name":"Ada"}`ਦੇ ਨਾਲ `tool:greet`, ਇਸਦਾ ਟੈਕਸਟ ਨਤੀਜਾ ਹੈ
   `Hello, Ada.` ਉਸ ਸਕੋਪ ਤੋਂ ਬਿਨਾਂ, ਸਰਵਰ ਇਸ ਦੀ ਥਾਂ ਬੇਨਤੀ ਨੂੰ ਚੈਲੈਂਜ ਕਰਦਾ ਹੈ।

### DCR (ਅਨੁਕੂਲਤਾ ਫਾਲਬੈਕ)

1. Inspector ਦੀ ਸੰਭਾਲੀ ਹੋਈ OAuth ਸਥਿਤੀ ਮਿਟਾਓ।
2. OAuth Client ID ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਜੋ Inspector ਇਸ਼ਤਿਹਾਰਿਤ
   `registration_endpoint`.
3. ਸਾਈਨ-ਇਨ ਅਤੇ ਸਹਿਮਤੀ ਪੂਰੀ ਕਰ ਸਕੇ।
4. ਕਾਲ ਕਰੋ `registration-info`.
5. ਜੇ `DCR_CLIENT_ID_PREFIX` ਪ੍ਰਦਾਤਾ ਵੱਲੋਂ ਬਣਾਈਆਂ ਆਈਡੀਆਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਤਾਂ ਟੂਲ
   ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `mechanism: "dcr"`; ਨਹੀਂ ਤਾਂ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ
   `opaque-client-id`.

ਤੁਸੀਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਬੇਨਤੀ ਦਾ ਸਿੱਧਾ ਪ੍ਰਦਰਸ਼ਨ ਵੀ ਕਰ ਸਕਦੇ ਹੋ:

```bash
npm run build
npm run register:dcr
```

ਮਦਦਗਾਰ ਵਾਪਸ ਮਿਲੀ ਕਲਾਇੰਟ ਆਈਡੀ ਦਿਖਾਉਂਦਾ ਹੈ, ਪਰ ਕਦੇ ਵੀ ਕਲਾਇੰਟ ਸੀਕ੍ਰੇਟ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
ਵਾਪਸ ਮਿਲੇ ਕਿਸੇ ਵੀ ਸੀਕ੍ਰੇਟ ਨੂੰ ਸੰਵੇਦਨਸ਼ੀਲ ਸਮਝੋ ਅਤੇ ਇਸਨੂੰ ਢੁੱਕਵੇਂ ਸੀਕ੍ਰੇਟ ਸਟੋਰ ਵਿੱਚ ਰੱਖੋ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

- **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਗੁੰਮ ਹੈ:** ਜਾਂਚੋ `.env` ਦਾ `.env.example` ਨਾਲ ਮੇਲ ਅਤੇ
  ਸਰਵਰ ਮੁੜ ਚਾਲੂ ਕਰੋ। ਮਦਦ ਮੰਗਦੇ ਸਮੇਂ ਟੋਕਨ ਜਾਂ ਸੀਕ੍ਰੇਟ ਸਾਂਝੇ ਨਾ ਕਰੋ।
- **ਇਸ਼ੂਅਰ ਜਾਂ ਆਡੀਅੰਸ ਮੇਲ ਨਹੀਂ ਖਾਂਦੇ:** ਕੌਂਫਿਗਰ ਕੀਤੇ ਇਸ਼ੂਅਰ ਦੀ ਤੁਲਨਾ ਕਰੋ,
  ਅੰਤਲੇ ਸਲੈਸ਼ ਸਮੇਤ, ਪ੍ਰਦਾਤਾ ਮੈਟਾਡੇਟਾ ਨਾਲ। ਟੋਕਨ ਆਡੀਅੰਸ ਦਾ
  ਮੇਲ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ `MCP_SERVER_URL`ਸਮੇਤ `/mcp`.
- **ਸਕੋਪ ਨਾਕਾਫ਼ੀ ਹੈ:** ਬੇਨਤੀ ਕਰੋ `tool:greet` ਪ੍ਰਦਾਤਾ ਤੋਂ ਅਤੇ
  ਨਵਾਂ ਟੋਕਨ ਪ੍ਰਾਪਤ ਕਰਨ ਤੋਂ ਬਾਅਦ ਹੀ ਕਾਲ ਕਰੋ `greet`.
- **CIMD ਪ੍ਰਾਪਤ ਨਹੀਂ ਹੁੰਦਾ:** ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਜਨਤਕ HTTPS ਮੈਟਾਡੇਟਾ URL
  ਪ੍ਰਦਾਤਾ ਵੱਲੋਂ ਪਹੁੰਚਯੋਗ ਹੈ ਅਤੇ ਉਸਦੇ ਵਾਪਸ ਕੀਤੇ URL ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦਾ ਹੈ `client_id`.
  ਪ੍ਰਦਾਤਾ ਦਾ ਸਮਰਥਨ ਅਤੇ ਸਹਿਮਤੀ ਸੈਟਿੰਗਾਂ ਵੱਖ-ਵੱਖ ਹੁੰਦੀਆਂ ਹਨ।
- **Inspector ਪੈਕੇਜ ਉਪਲਬਧ ਨਹੀਂ ਹੈ:** ਉੱਪਰ ਦਿੱਤਾ ਅਧਿਕਾਰਕ ਸਰੋਤ ਰਿਲੀਜ਼ ਵਰਤੋ
  ; ਸਥਾਨਕ ਟੈਸਟ ਸੂਟ ਲਈ Inspector ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

ਮੁਕੰਮਲ ਹੋਣ 'ਤੇ Ctrl+C ਨਾਲ ਸਰਵਰ ਰੋਕੋ ਅਤੇ ਡਿਵੈਲਪਮੈਂਟ ਟਨਲ ਬੰਦ ਕਰੋ।

## ਟੂਲ

| ਟੂਲ | ਲੋੜੀਂਦਾ ਸਕੋਪ | ਉਦੇਸ਼ |
| --- | --- | --- |
| `registration-info` | ਪ੍ਰਮਾਣਿਤ ਕਲਾਇੰਟ | ਕਲਾਇੰਟ ਆਈਡੀ ਦੀ ਕਿਸਮ ਦੱਸੋ |
| `greet` | `tool:greet` | ਹਰੇਕ ਟੂਲ ਲਈ ਅਧਿਕਾਰਕਰਨ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰੋ |

## ਸੁਰੱਖਿਆ ਨੋਟ

- ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਦੇ JWKS ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ JWT ਦਸਤਖ਼ਤਾਂ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਕਰੋ।
- ਇਸ਼ੂਅਰ ਅਤੇ ਆਡੀਅੰਸ ਦਾ ਬਿਲਕੁਲ ਸਹੀ ਮੇਲ ਲਾਜ਼ਮੀ ਕਰੋ।
- ਮਿਆਦ-ਪੂਰੀ ਅਤੇ ਕਲਾਇੰਟ ਆਈਡੀ ਕਲੇਮ ਲਾਜ਼ਮੀ ਕਰੋ।
- ਕਿਸੇ ਹੋਰ ਰਿਸੋਰਸ ਲਈ ਜਾਰੀ ਕੀਤਾ ਟੋਕਨ ਕਦੇ ਵੀ ਸਵੀਕਾਰ ਨਾ ਕਰੋ।
- MCP ਟੋਕਨ ਨੂੰ ਕਦੇ ਵੀ ਡਾਊਨਸਟ੍ਰੀਮ API ਤੱਕ ਨਾ ਭੇਜੋ।
- DCR ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਉਸ ਇਸ਼ੂਅਰ ਨਾਲ ਬੰਨ੍ਹ ਕੇ ਰੱਖੋ ਜਿਸਨੇ ਉਹ ਬਣਾਏ ਸਨ।
- ਟੋਕਨਾਂ ਅਤੇ ਰਜਿਸਟ੍ਰੇਸ਼ਨਾਂ ਨੂੰ ਇਸ਼ੂਅਰ ਅਨੁਸਾਰ ਕੁੰਜੀਬੱਧ ਕਰੋ; ਬਦਲਦੇ ਸਮੇਂ ਮੁੜ-ਰਜਿਸਟਰ ਕਰੋ
  ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ। ਕੋਡ ਦਾ ਐਕਸਚੇਂਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਮੌਜੂਦ ਹੋਣ 'ਤੇ ਕਿਸੇ ਵੀ
  `iss` ਦੀ ਤੁਲਨਾ ਰੀਡਾਇਰੈਕਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਦਰਜ ਕੀਤੇ ਇਸ਼ੂਅਰ ਨਾਲ ਬਿਲਕੁਲ ਸਹੀ ਕਰੋ, ਭਾਵੇਂ ਇਸਦਾ
  ਐਲਾਨ ਨਾ ਕੀਤਾ ਗਿਆ ਹੋਵੇ। ਗੁੰਮ `iss` ਨੂੰ ਰੱਦ ਕਰੋ ਜਦੋਂ ਮੈਟਾਡੇਟਾ ਸਮਰਥਨ ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੋਵੇ।
- CIMD ਰੀਡਾਇਰੈਕਟ URI ਦੀ ਸਟੀਕ ਮਿਲਾਣ ਨਾਲ ਜਾਂਚ ਕਰੋ।
- ਜਦੋਂ authorization server CIMD URLs ਲਿਆਉਂਦਾ ਹੈ, ਤਾਂ SSRF ਨਿਯੰਤਰਣ ਲਾਗੂ ਕਰੋ।
- OAuth ਲਈ ਹੱਲ ਕੀਤੇ ਪਤਿਆਂ ਅਤੇ ਰੀਡਾਇਰੈਕਟ ਨੀਤੀ ਨੂੰ ਲਾਗੂ ਕਰੋ/CIMD ਫੈਚਾਂ ਲਈ, ਸੀਮਿਤ
  ਜਵਾਬ ਦੇ ਆਕਾਰ/ਟਾਈਮਆਉਟ ਅਤੇ ਸੀਮਿਤ ਨੈੱਟਵਰਕ ਈਗ੍ਰੈੱਸ। ਇਹ ਸਥਾਨਕ ਲੈਬ ਜਾਂਚਦੀ ਹੈ
  ਸੰਰਚਿਤ ਐਂਡਪੌਇੰਟ ਸਕੀਮਾਂ ਅਤੇ issuer ਦੀ ਪਛਾਣ, ਨਾ ਕਿ ਮਨਮਾਨੇ ਜਨਤਕ ਮੈਟਾਡੇਟਾ ਲਈ ਇੱਕ ਆਮ-ਉਦੇਸ਼ SSRF
  ਨੀਤੀ।
- ਲੂਪਬੈਕ
  ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਤੋਂ ਬਾਹਰਲੇ authorization ਅਤੇ metadata endpoints ਲਈ HTTPS ਵਰਤੋ।
- ਜਦ ਤੱਕ provider ਕੋਈ ਭਰੋਸੇਯੋਗ ਪਛਾਣ-ਪਰੰਪਰਾ ਦਸਤਾਵੇਜ਼ਬੱਧ ਨਾ ਕਰਦਾ ਹੋਵੇ, ਕਿਸੇ opaque client ID ਤੋਂ DCR ਦਾ ਅਨੁਮਾਨ ਨਾ ਲਗਾਓ।
  ਭਰੋਸੇਯੋਗ ਪਛਾਣ-ਪਰੰਪਰਾ ਦਸਤਾਵੇਜ਼ਬੱਧ ਨਾ ਕਰਦਾ ਹੋਵੇ।

## ਮੌਜੂਦਾ ਵਾਇਰ ਵਿਹਾਰ

ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਰਾਖਵਾਂ ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ, client ਜਾਣਕਾਰੀ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਸ਼ਾਮਲ ਹੁੰਦੀਆਂ ਹਨ
ਵਿੱਚ `_meta`. HTTP ਲਈ ਇਸ ਤੋਂ ਇਲਾਵਾ ਲੋੜੀਂਦਾ ਹੈ `MCP-Protocol-Version`, `Mcp-Method`,
ਅਤੇ `Mcp-Name` ਲਈ `tools/call`. SDK ਇਹ ਖੇਤਰ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ ਅਤੇ ਇਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।
ਵਰਤੋ `server/discover`, ਨਾ ਕਿ `initialize`; GET ਅਤੇ DELETE ਇਹ ਵਾਪਸ ਕਰਦੇ ਹਨ `405`.
ਸਰਵਰ ਜਾਂਚਦਾ ਹੈ `Host` ਅਤੇ ਮੌਜੂਦ ਹੋਣ 'ਤੇ `Origin`, ਹਰ JWT ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਅਤੇ
ਚੁਣੌਤੀ ਦਿੰਦਾ ਹੈ `greet` ਨਾਲ `403 insufficient_scope` ਲੋੜ ਪੈਣ 'ਤੇ ਬੇਨਤੀ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।
`registration-info` ਪੁਸ਼ਟੀ ਕੀਤੇ ਟੋਕਨ ਨਾਲ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ, ਭਾਵੇਂ ਉਸ ਵਿੱਚ `tool:greet`.

SDK ਇਹ ਜਾਰੀ ਕਰਦਾ ਹੈ `resultType: "complete"` ਅਤੇ ਕੈਸ਼ਯੋਗ ਖੋਜ ਦੇ/ਸੂਚੀ
ਨਤੀਜਿਆਂ ਨੂੰ ਡਿਫ਼ਾਲਟ ਰੂਪ ਵਿੱਚ `ttlMs: 0`, `cacheScope: "private"`। ਇਹ ਨਮੂਨਾ ਸਿਰਫ਼ tools ਦੀ ਪੇਸ਼ਕਸ਼ ਕਰਦਾ ਹੈ
: ਇਸ ਵਿੱਚ resources, prompts, subscriptions ਜਾਂ MRTR ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਲਾਗੂ ਨਹੀਂ ਕੀਤੀਆਂ ਗਈਆਂ।
MRTR ਲਈ, ਸਪਸ਼ਟ state handles, ਫ਼ਾਈਲ ਸਿਸਟਮ ਆਈਸੋਲੇਸ਼ਨ ਅਤੇ ਹਰ ਬੇਨਤੀ ਦੀ ਲੌਗਿੰਗ ਬਾਰੇ
ਮਾਰਗਦਰਸ਼ਨ ਲਈ ਵੇਖੋ [ਮੋਡੀਊਲ ਚੈਕਲਿਸਟ](../../README.md#secure-the-current-request-model).

### ਪੁਰਾਣੇ ਨੋਟ

[Roots, Sampling, Logging ਅਤੇ DCR ਨੂੰ ਹਟਾਇਆ ਨਹੀਂ ਗਿਆ, ਸਗੋਂ ਅਪ੍ਰਚਲਿਤ ਕੀਤਾ ਗਿਆ ਹੈ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
ਵਿਕਲਪਿਕ DCR helper ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵਿਧੀਆਂ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ; ਇਹ
ਪੁਰਾਣੇ MCP ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਸੇਵਾ ਚਾਲੂ ਨਹੀਂ ਕਰਦਾ। ਨਵੇਂ clients ਲਈ CIMD ਜਾਂ ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਤਰਜੀਹ ਦਿਓ।

## ਹਵਾਲੇ

- [MCP authorization ਨਿਰਧਾਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client ਰਜਿਸਟ੍ਰੇਸ਼ਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization ਗਾਈਡ](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document ਦਾ ਖਰੜਾ](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## ਧੰਨਵਾਦ

ਨਾਲ-ਨਾਲ ਸਿਖਾਉਣ ਦੀ ਪਹੁੰਚ ਤੋਂ ਪ੍ਰੇਰਿਤ ਸੀ
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)। ਇਹ
ਇਸ ਪਾਠਕ੍ਰਮ ਲਈ ਅਧਿਕਾਰਤ
MCP TypeScript SDK v2 ਨਾਲ ਬਣਾਇਆ ਗਿਆ ਇੱਕ ਮੂਲ, provider-ਨਿਰਪੱਖ ਅਮਲ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ

ਸਥਾਨਕ ਸਰਵਰ ਹਰ ਬੇਨਤੀ 'ਤੇ ਟੋਕਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ `tool:greet`
ਲਈ `greet`। CIMD ਅਤੇ DCR client ਦੀ ਪਛਾਣ ਕਰਨ ਜਾਂ ਉਸਨੂੰ ਰਜਿਸਟਰ ਕਰਨ ਦੇ ਤਰੀਕੇ ਹਨ; ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ
resource server ਵੱਲੋਂ ਟੋਕਨ ਦੀ ਜਾਂਚ ਜਾਂ authorization ਦੀ ਥਾਂ ਨਹੀਂ ਲੈਂਦਾ।

## ਆਪਣੀ ਯਾਤਰਾ ਜਾਰੀ ਰੱਖੋ

**ਪਿਛਲਾ:** [ਸੁਰੱਖਿਆ ਪਾਠ](../../README.md) ਅਤੇ
[OAuth ਪਾਠ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**ਅਗਲਾ:** [Microsoft Entra ਸੁਰੱਖਿਆ](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->