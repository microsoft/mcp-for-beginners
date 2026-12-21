# CIMD authorization example

Dis one lesson dey target [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Optional advanced lab. Estimated time:** na 60–120 minutes, no include setup,
downloads, provider configuration, and cloud provisioning. Complete the
[security lesson](../../README.md), [simple authentication](../../../03-GettingStarted/11-simple-auth/README.md),
and [OAuth lesson](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) first.
Dis lab need compatible external authorization provider and public
HTTPS endpoint; local tests no need am.
The [advanced terms](../../README.md#terms-for-the-advanced-references)
explain JWT, PKCE, and related authorization concepts.

Dis TypeScript example dey compare two ways wey OAuth client fit get identity
before e access protected MCP server:

- **Client ID Metadata Documents (CIMD)** dey use stable HTTPS URL as the
  `client_id`. Na dis be the preferred method for clients and authorization
  servers wey no get any relationship before.
- **Dynamic Client Registration (DCR)** dey ask authorization server make e create
  opaque client ID for runtime. MCP `2026-07-28` keep DCR only for backward
  compatibility.

The example dey use stable MCP TypeScript SDK v2 and stateless
MCP `2026-07-28` request model. Dem design am for external OAuth 2.1/OpenID
Connect authorization server like Auth0. The MCP server na resource
server: e dey validate access tokens but e no dey authenticate users or issue
tokens.

**Target:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript server/client/core **2.4.0**, Node adapter **2.1.2**, and Express
adapter **2.0.2**. The server dey reject legacy traffic; test clients dey lock the
revision instead of enabling automatic legacy fallback. Follow the
[authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Learning Objectives

When you complete dis example, you go fit:

- Explain why CIMD better pass DCR for new MCP clients.
- Publish valid CIMD document for public native client.
- Configure MCP resource server for OAuth discovery and JWT validation.
- Test CIMD and DCR with the same MCP server and authorization server.
- Enforce OAuth scope inside MCP tool.
- Know which responsibilities belong to client, resource server, and
  authorization server.

## Architecture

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

Na authorization server dey choose and validate the registration method.
The MCP server dey see only the verified `client_id` claim wey result from am. HTTPS URL
wey get path get the CIMD identifier format; e no prove say the provider
validate metadata document. Opaque ID no dey prove DCR, because pre-registered client fit use opaque ID too; the optional
setting dey provide provider-specific demo hint.
`DCR_CLIENT_ID_PREFIX` setting dey provide provider-specific demo hint.

## Registration Priority

MCP clients wey support every method suppose use dis order:

1. Use pre-registered client information if e don dey available.
2. Use CIMD when authorization server advertise
   `client_id_metadata_document_supported: true`.
3. Use DCR only as fallback when the server advertise
   `registration_endpoint`.
4. Ask user for pre-registered client information if none of the options above dey
   available.

## Project Layout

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

## Prerequisites

- Node.js **26.14.0 LTS** or newer. The scripts dey use `--env-file` and `--import`.
- An OAuth 2.1/OpenID Connect authorization server wey dey support:
  - Authorization code flow with S256 PKCE.
  - OAuth Protected Resource Metadata and Resource Indicators.
  - JWT access tokens and JWKS endpoint.
  - CIMD, plus DCR if you wan compare the legacy fallback.
- MCP Inspector **2.18.0** or another explicitly modern MCP `2026-07-28` client.
- Public HTTPS URL for the CIMD document. Development tunnel dey okay
  for the lab; use stable domain for production.

## Install and Test

From repository root, enter the sample directory:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

For PowerShell, use `cd 02-Security\samples\cimd-dcr-auth` instead. Then run:

```bash
npm ci
npm run build
npm test
```

The tests dey use temporary local signing keys, loopback test issuer, and the
same HTTP application and JWT verifier wey `npm start`dey use. Dem no need
authorization server account. If e run successfully, no test go fail.
The tests dey cover:

- CIMD document format and URL limits.
- Correct classification of URL and opaque client IDs.
- DCR request and response handling.
- Rejecting insecure non-loopback DCR endpoints.
- JWT signature, issuer, audience, expiry, client ID, and scope validation.
- Discovery and both tools over real HTTP, with no handshake or session headers.
- `resultType`, private cache hints, required HTTP headers, and `-32022` errors.
- Host/Origin checks, Bearer parsing, token rejection, and HTTP `403` scope step-up.
- S256 authorization-code exchange with RFC 8707 `resource` and credentials wey dey keyed by issuer
  using official SDK client. The fixture dey simulate user consent;
  dis one no be interactive browser or real-provider sign-in test.
- RFC 9207 checks before code exchange, including a present `iss` without
  advertisement and missing `iss` when support dey advertised.
- New registration after selecting different authorization server.

The fixture no dey fetch public CIMD URL or implement production
authorization server. Public HTTPS document hosting and your provider consent,
CIMD validation, refresh-token policy, and dashboard configuration still need
manual checking.

### Inspector integration

Set `INSPECTOR_CLI` to the absolute path of installed or source-built Inspector
2.18.0 CLI entry point, then run:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Dis one dey start isolated loopback services, run the real Inspector with
`--transport http --protocol-era modern --connect-timeout 15000`, list the
tools, call both tools with verified test JWT, and shut everything down.
E no dey use your saved OAuth state.

## Configure the Authorization Server

The exact control names dey change depending on provider. Configure these features:

1. Create API or resource server wey identifier match your MCP
   URL exactly, including `/mcp`, for example `http://127.0.0.1:3001/mcp`.
2. Use RS256 access tokens and include `client_id` or `azp` claim.
3. Add the `tool:greet` permission or scope.
4. Enable authorization code flow with S256 PKCE for public native clients.
5. Enable Client ID Metadata Documents.
6. For comparison only, enable Dynamic Client Registration.
7. Make sure authorization server metadata dey advertise:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` when DCR dey enabled
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` when responses
     include RFC 9207 `iss`

### Auth0 Example

For Auth0, enable Client ID Metadata Document Registration, OIDC Dynamic
Application Registration, and Resource Parameter compatibility. Create API
wey identifier na the exact MCP URL and add the `tool:greet` permission.
Allow the test user and third-party clients to request that permission.

Provider dashboards and feature availability dey change over time. Check the
provider documentation before you use these settings outside dis lab.

## Configure the Sample

Create `.env` from the example:

```powershell
Copy-Item .env.example .env
```

For bash-compatible shells:

```bash
cp .env.example .env
```

Set these values:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Important details:

- `AUTHORIZATION_SERVER_ISSUER` must match exactly with `issuer` for the discovered
  authorization server metadata, including any slash at the end.
- `MCP_SERVER_URL` must match the access token audience.
- `CLIENT_METADATA_URL` must use HTTPS, get non-root path, and be the
  public URL wey dey serve the metadata route. Query strings and fragments dey
  get rejected so the route and `client_id` remain the same.
- `OAUTH_REDIRECT_URIS` na comma-separated allowlist. The default na the MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` na optional and provider-specific. Leave am empty if
  your provider no get reliable DCR prefix.

## Publish the CIMD Document

Start tunnel wey forward public HTTPS origin to `127.0.0.1:3001`.
Set `CLIENT_METADATA_URL` to that origin plus `/client-metadata.json`, then run:

```bash
npm run build
npm start
```

Check both discovery documents:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

The health endpoint dey return `{"status":"ok"}`; the metadata endpoints dey return
JSON. Check the `client_id` inside client metadata and the resource identifier
inside protected resource metadata against the URLs wey you configure.

The `client_id` wey public HTTPS metadata URL return must be exactly the same, byte for byte,
as that URL. The authorization server must validate the document and
its redirect URI before e issue token.

> [!NOTE]
> The example dey host the client document and MCP resource server inside one process
> to make the lab small. For production, the MCP client dey own and host its CIMD
> document separately from the resource server.

## Compare CIMD and DCR

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Use Streamable HTTP and connect to `http://127.0.0.1:3001/mcp`.
Use Inspector 2.18.0 for **modern** protocol mode; no choose automatic
legacy fallback. If registry never publish 2.18.0, use the
[official release source](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
instead of using older Inspector.

### CIMD (Preferred)

1. Enter the public `CLIENT_METADATA_URL` as OAuth Client ID.
2. Request `tool:greet` plus any identity scopes wey your provider need.
3. Complete sign-in and consent.
4. Call `registration-info`. E go report `mechanism: "cimd"`.
5. Call `greet` with `{"name":"Ada"}`. With `tool:greet`, the text result na
   `Hello, Ada.` If no get that scope, the server go challenge the request instead.

### DCR (Compatibility Fallback)

1. Clear the OAuth state wey Inspector save.
2. Leave OAuth Client ID empty so Inspector fit use the advertised
   `registration_endpoint`.
3. Complete sign-in and consent.
4. Call `registration-info`.
5. If `DCR_CLIENT_ID_PREFIX` match the IDs wey provider generate, the tool
   go report `mechanism: "dcr"`; if no, e go correctly report
   `opaque-client-id`.

You fit also show the registration request directly:

```bash
npm run build
npm run register:dcr
```

The helper dey print the client ID wey return, but e no dey print client secret.
Treat any secret wey return as sensitive and store am for proper secret store.

## Troubleshooting

- **Environment variable dey miss:** Check `.env` against `.env.example` and
  restart the server. No share tokens or secrets when you dey ask for help.
- **Issuer or audience no match:** Compare the configured issuer exactly,
  including the slash for the end, with provider metadata. The token audience
  must match `MCP_SERVER_URL`, including `/mcp`.
- **Scope no reach:** Request `tool:greet` from provider and get
  new token before you call `greet`.
- **CIMD no dey fetch:** Check say public HTTPS metadata URL dey
  reachable by provider and match exactly with the URL wey e return `client_id`.
  Provider support and consent settings dey differ.
- **Inspector package no dey available:** Use the official source release wey link
  above; local test suite no need Inspector.

Stop the server with Ctrl+C and stop the development tunnel when you finish.

## Tools

| Tool | Scope wey e need | Purpose |
| --- | --- | --- |
| `registration-info` | Verified client | Report the client ID type |
| `greet` | `tool:greet` | Show authorization for each tool |

## Security Notes

- Validate JWT signatures through authorization server JWKS endpoint.
- Require issuer and audience to match exactly.
- Require expiration and client ID claims.
- No ever accept token wey dem issue for different resource.
- No ever pass MCP token through to downstream API.
- Keep DCR credentials tied to the issuer wey create them.
- Key tokens and registrations by issuer; register again when you change
  authorization servers. Before you exchange code, compare any present
  `iss` exactly with the issuer wey you record before redirect, even if dem no
  advertise am. Reject missing `iss` when metadata advertise support.
- Make sure say CIMD redirect URIs match exactly.
- Put SSRF controls in place wen authorization server dey fetch CIMD URLs.
- Make sure say OAuth redirect and resolved-address rules apply to/CIMD fetches, with limit on
  response size/timeouts, and restricted network egress. This local lab dey check
  configured endpoint schemes and issuer identity, e no be general-purpose SSRF
  policy for any public metadata.
- Use HTTPS for authorization and metadata endpoints wey dey outside loopback
  development.
- No assume DCR from opaque client ID unless provider document one
  reliable identifier convention.

## How wire dey work now

Each request dey carry reserved protocol version, client info, and capabilities
inside `_meta`and `MCP-Protocol-Version`, `Mcp-Method`,
and `Mcp-Name` for `tools/call`. SDK dey provide and validate these fields.
Use `server/discover`, no be `initialize`; GET and DELETE dey return `405`.
Server dey validate `Host` and any wey dey present `Origin`, verify each JWT, and
challenge `greet` with `403 insufficient_scope` before invocation wen e dey necessary.
`registration-info` still dey work with verified token wey no get `tool:greet`.

SDK dey send `resultType: "complete"` and e dey default cacheable discovery/list
results to `ttlMs: 0`, `cacheScope: "private"`. This sample dey advertise tools
only: e no implement resources, prompts, subscriptions, or MRTR interactions.
For MRTR guidance about explicit state handles, filesystem isolation, and logging for each request,
see di [module checklist](../../README.md#secure-the-current-request-model).

### Legacy notes

[Roots, Sampling, Logging, and DCR don deprecated, dem no remove am](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Di optional DCR helper dey compare registration methods; e no enable
legacy MCP protocol serving. For new clients, use CIMD or pre-registration.

## References

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization guide](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Acknowledgement

Di side-by-side teaching approach get inspiration from
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Dis
sample na original implementation wey no depend on any provider, and dem build am with official
MCP TypeScript SDK v2 for dis curriculum.

## Wetín you learn

Di local server dey validate tokens for every request and e require `tool:greet`
for `greet`. CIMD and DCR na ways to identify or register client; none of dem
replace token validation or authorization by di resource server.

## Continue your journey

**Previous:** [Security lesson](../../README.md) and
[OAuth lesson](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Next:** [Microsoft Entra security](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->