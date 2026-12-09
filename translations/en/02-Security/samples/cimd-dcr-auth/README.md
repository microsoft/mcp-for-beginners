# CIMD authorization sample

This lesson targets [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Optional advanced lab. Estimated time:** 60–120 minutes, excluding setup,
downloads, provider configuration, and cloud provisioning. Complete the
[security lesson](../../README.md), [simple authentication](../../../03-GettingStarted/11-simple-auth/README.md),
and [OAuth lesson](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) first.
This lab requires a compatible external authorization provider and a public
HTTPS endpoint; the local tests don't.
The [advanced terms](../../README.md#terms-for-the-advanced-references)
define JWT, PKCE, and related authorization concepts.

This TypeScript sample compares two ways an OAuth client can obtain an identity
before accessing a protected MCP server:

- **Client ID Metadata Documents (CIMD)** use a stable HTTPS URL as the
  `client_id`. This is the preferred mechanism for clients and authorization
  servers that have no pre-existing relationship.
- **Dynamic Client Registration (DCR)** asks the authorization server to mint
  an opaque client ID at runtime. MCP `2026-07-28` retains DCR only for backward
  compatibility.

The sample uses the stable MCP TypeScript SDK v2 and the stateless
MCP `2026-07-28` request model. It's designed for an external OAuth 2.1/OpenID
Connect authorization server such as Auth0. The MCP server is a resource
server: it validates access tokens but does not authenticate users or issue
tokens.

**Target:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript server/client/core **2.4.0**, Node adapter **2.1.2**, and Express
adapter **2.0.2**. The server rejects legacy traffic; test clients pin the
revision rather than enabling automatic legacy fallback. Follow the
[authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Learning Objectives

By completing this sample, you will be able to:

- Explain why CIMD is preferred over DCR for new MCP clients.
- Publish a valid CIMD document for a public native client.
- Configure an MCP resource server for OAuth discovery and JWT validation.
- Exercise CIMD and DCR with the same MCP server and authorization server.
- Enforce an OAuth scope inside an MCP tool.
- Identify which responsibilities belong to the client, resource server, and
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

The authorization server chooses and validates the registration mechanism.
The MCP server sees only the resulting verified `client_id` claim. An HTTPS URL
with a path has the CIMD identifier shape; it doesn't prove the provider
validated a metadata document. An opaque ID is not enough to prove DCR because a
pre-registered client can also use an opaque ID; the optional
`DCR_CLIENT_ID_PREFIX` setting supplies a provider-specific demo hint.

## Registration Priority

MCP clients that support every mechanism should use this order:

1. Use pre-registered client information when it is already available.
2. Use CIMD when the authorization server advertises
   `client_id_metadata_document_supported: true`.
3. Use DCR only as a fallback when the server advertises a
   `registration_endpoint`.
4. Ask the user for pre-registered client information when none of the above is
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

- Node.js **26.14.0 LTS** or newer. The scripts use `--env-file` and `--import`.
- An OAuth 2.1/OpenID Connect authorization server that supports:
  - Authorization code flow with S256 PKCE.
  - OAuth Protected Resource Metadata and Resource Indicators.
  - JWT access tokens and a JWKS endpoint.
  - CIMD, plus DCR if you want to compare the legacy fallback.
- MCP Inspector **2.17.0** or another explicitly modern MCP `2026-07-28` client.
- A public HTTPS URL for the CIMD document. A development tunnel is suitable
  for the lab; use a stable domain in production.

## Install and Test

From the repository root, enter the sample directory:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

In PowerShell, use `cd 02-Security\samples\cimd-dcr-auth` instead. Then run:

```bash
npm ci
npm run build
npm test
```

The tests use ephemeral local signing keys, a loopback test issuer, and the
same HTTP application and JWT verifier used by `npm start`. They don't need an
authorization server account. A successful run exits with no failed tests.
The tests cover:

- CIMD document shape and URL constraints.
- Honest classification of URL and opaque client IDs.
- DCR request and response handling.
- Rejection of insecure non-loopback DCR endpoints.
- JWT signature, issuer, audience, expiry, client ID, and scope validation.
- Discovery and both tools over real HTTP, with no handshake or session headers.
- `resultType`, private cache hints, required HTTP headers, and `-32022` errors.
- Host/Origin checks, Bearer parsing, token rejection, and HTTP `403` scope step-up.
- S256 authorization-code exchange with RFC 8707 `resource` and issuer-keyed
  credentials using the official SDK client. The fixture simulates user consent;
  this isn't an interactive browser or real-provider sign-in test.
- RFC 9207 checks before code exchange, including a present `iss` without
  advertisement and a missing `iss` when support is advertised.
- New registration after selecting a different authorization server.

The fixture doesn't fetch a public CIMD URL or implement a production
authorization server. Public HTTPS document hosting and your provider's consent,
CIMD validation, refresh-token policy, and dashboard configuration still need
manual verification.

### Inspector integration

Set `INSPECTOR_CLI` to the absolute path of an installed or source-built Inspector
2.17.0 CLI entry point, then run:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

This starts isolated loopback services, runs the actual Inspector with
`--transport http --protocol-era modern --connect-timeout 15000`, lists the
tools, calls both tools with a verified test JWT, and shuts everything down.
It doesn't use your saved OAuth state.

## Configure the Authorization Server

The exact control names vary by provider. Configure these capabilities:

1. Create an API or resource server whose identifier exactly matches your MCP
   URL, including `/mcp`, for example `http://127.0.0.1:3001/mcp`.
2. Use RS256 access tokens and include a `client_id` or `azp` claim.
3. Add the `tool:greet` permission or scope.
4. Enable authorization code flow with S256 PKCE for public native clients.
5. Enable Client ID Metadata Documents.
6. For the comparison only, enable Dynamic Client Registration.
7. Ensure authorization server metadata advertises:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` when DCR is enabled
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` when responses
     include RFC 9207 `iss`

### Auth0 Example

For Auth0, enable Client ID Metadata Document Registration, OIDC Dynamic
Application Registration, and Resource Parameter compatibility. Create an API
whose identifier is the exact MCP URL and add the `tool:greet` permission.
Permit the test user and third-party clients to request that permission.

Provider dashboards and feature availability change over time. Check the
provider documentation before using these settings outside this lab.

## Configure the Sample

Create `.env` from the example:

```powershell
Copy-Item .env.example .env
```

On bash-compatible shells:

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

- `AUTHORIZATION_SERVER_ISSUER` must exactly match `issuer` in the discovered
  authorization server metadata, including any trailing slash.
- `MCP_SERVER_URL` must match the access token audience.
- `CLIENT_METADATA_URL` must use HTTPS, contain a non-root path, and be the
  public URL that serves the metadata route. Query strings and fragments are
  rejected so the route and `client_id` remain identical.
- `OAUTH_REDIRECT_URIS` is a comma-separated allowlist. The default is the MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` is optional and provider-specific. Leave it empty when
  your provider has no reliable DCR prefix.

## Publish the CIMD Document

Start a tunnel that forwards its public HTTPS origin to `127.0.0.1:3001`.
Set `CLIENT_METADATA_URL` to that origin plus `/client-metadata.json`, then run:

```bash
npm run build
npm start
```

Verify both discovery documents:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

The health endpoint returns `{"status":"ok"}`; the metadata endpoints return
JSON. Check the `client_id` in the client metadata and the resource identifier
in the protected resource metadata against your configured URLs.

The `client_id` returned by the public HTTPS metadata URL must be byte-for-byte
identical to that URL. The authorization server must validate the document and
its redirect URI before issuing a token.

> [!NOTE]
> The sample hosts the client document and MCP resource server in one process
> to keep the lab small. In production, the MCP client owns and hosts its CIMD
> document independently of the resource server.

## Compare CIMD and DCR

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

Use Streamable HTTP and connect to `http://127.0.0.1:3001/mcp`.
Use Inspector 2.17.0 in **modern** protocol mode; don't select automatic
legacy fallback. If the registry hasn't published 2.17.0, use the
[official release source](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
instead of substituting an older Inspector.

### CIMD (Preferred)

1. Enter the public `CLIENT_METADATA_URL` as the OAuth Client ID.
2. Request `tool:greet` plus any identity scopes required by your provider.
3. Complete sign-in and consent.
4. Call `registration-info`. It reports `mechanism: "cimd"`.
5. Call `greet` with `{"name":"Ada"}`. With `tool:greet`, its text result is
   `Hello, Ada.` Without that scope, the server challenges the request instead.

### DCR (Compatibility Fallback)

1. Clear Inspector's saved OAuth state.
2. Leave OAuth Client ID empty so Inspector may use the advertised
   `registration_endpoint`.
3. Complete sign-in and consent.
4. Call `registration-info`.
5. If `DCR_CLIENT_ID_PREFIX` matches the provider's generated IDs, the tool
   reports `mechanism: "dcr"`; otherwise it correctly reports
   `opaque-client-id`.

You can also demonstrate the registration request directly:

```bash
npm run build
npm run register:dcr
```

The helper prints the returned client ID but never prints a client secret.
Treat any returned secret as sensitive and store it in a proper secret store.

## Troubleshooting

- **Missing environment variable:** Check `.env` against `.env.example` and
  restart the server. Don't share tokens or secrets when asking for help.
- **Issuer or audience mismatch:** Compare the configured issuer exactly,
  including the trailing slash, with provider metadata. The token audience
  must match `MCP_SERVER_URL`, including `/mcp`.
- **Insufficient scope:** Request `tool:greet` from the provider and obtain a
  new token before calling `greet`.
- **CIMD isn't fetched:** Verify that the public HTTPS metadata URL is
  reachable by the provider and exactly matches its returned `client_id`.
  Provider support and consent settings vary.
- **Inspector package unavailable:** Use the official source release linked
  above; the local test suite doesn't require Inspector.

Stop the server with Ctrl+C and stop the development tunnel when finished.

## Tools

| Tool | Required scope | Purpose |
| --- | --- | --- |
| `registration-info` | Verified client | Report the client ID type |
| `greet` | `tool:greet` | Demonstrate per-tool authorization |

## Security Notes

- Validate JWT signatures through the authorization server's JWKS endpoint.
- Require exact issuer and audience matches.
- Require expiration and client ID claims.
- Never accept a token issued for a different resource.
- Never pass the MCP token through to a downstream API.
- Keep DCR credentials bound to the issuer that created them.
- Key tokens and registrations by issuer; re-register when changing
  authorization servers. Before exchanging a code, compare any present
  `iss` exactly with the issuer recorded before redirecting, even if it wasn't
  advertised. Reject a missing `iss` when metadata advertises support.
- Validate CIMD redirect URIs with exact matching.
- Apply SSRF controls when an authorization server fetches CIMD URLs.
- Enforce resolved-address and redirect policy for OAuth/CIMD fetches, bounded
  response sizes/timeouts, and restricted network egress. This local lab checks
  configured endpoint schemes and issuer identity, not a general-purpose SSRF
  policy for arbitrary public metadata.
- Use HTTPS for authorization and metadata endpoints outside loopback
  development.
- Do not infer DCR from an opaque client ID unless the provider documents a
  reliable identifier convention.

## Current wire behavior

Each request carries the reserved protocol version, client info, and capabilities
in `_meta`. HTTP additionally requires `MCP-Protocol-Version`, `Mcp-Method`,
and `Mcp-Name` for `tools/call`. The SDK supplies and validates these fields.
Use `server/discover`, not `initialize`; GET and DELETE return `405`.
The server validates `Host` and a present `Origin`, verifies each JWT, and
challenges `greet` with `403 insufficient_scope` before invocation when needed.
`registration-info` still works with a verified token lacking `tool:greet`.

The SDK emits `resultType: "complete"` and defaults cacheable discovery/list
results to `ttlMs: 0`, `cacheScope: "private"`. This sample advertises tools
only: no resources, prompts, subscriptions, or MRTR interactions are implemented.
For MRTR, explicit state handles, filesystem isolation, and per-request logging
guidance, see the [module checklist](../../README.md#secure-the-current-request-model).

### Legacy notes

[Roots, Sampling, Logging, and DCR are deprecated, not removed](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
The optional DCR helper compares registration mechanisms; it doesn't enable
legacy MCP protocol serving. Prefer CIMD or pre-registration for new clients.

## References

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization guide](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Acknowledgement

The side-by-side teaching approach was inspired by
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). This
sample is an original, provider-neutral implementation built with the official
MCP TypeScript SDK v2 for this curriculum.

## What you learned

The local server validates tokens on each request and requires `tool:greet`
for `greet`. CIMD and DCR are ways to identify or register a client; neither
replaces token validation or authorization by the resource server.

## Continue your journey

**Previous:** [Security lesson](../../README.md) and
[OAuth lesson](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Next:** [Microsoft Entra security](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->