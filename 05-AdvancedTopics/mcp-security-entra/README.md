# Microsoft Entra ID and MCP authorization

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The local Python exercises use Python **3.13.17**, `mcp` **2.3.0**, and
`azure-identity` **1.27.0**. The protected
[Java example](../mcp-oauth2-demo/README.md) uses Java **25.0.5.1+2**,
Spring AI **2.1.0**, and MCP Java SDK **2.2.0**.

## Learning objectives

- Distinguish public and confidential OAuth clients from MCP servers.
- Plan Entra registrations for a remote MCP resource.
- Validate audience, issuer, scopes, and application roles on each operation.
- Separate MCP authorization from downstream Foundry credentials.
- Test local authorization boundaries before a credential-dependent deployment.

## Roles and flow

The MCP server is a protected resource. The MCP client obtains an access token
for that resource. Entra ID is the external identity and authorization
provider; the model isn't any of these components.

A desktop or browser application is usually a **public client**, whether its
MCP server is local or remote. It can't safely store a client secret.
A daemon with protected credentials is a **confidential client**. Server
location alone doesn't determine the client's type.

For an interactive HTTP client:

1. Read the server's 401 challenge and RFC 9728 Protected Resource Metadata.
2. Discover the selected authorization server through validated OAuth/OIDC metadata.
3. Use a pre-registered client or CIMD where the provider supports it.
4. Request authorization code plus PKCE S256, with state protection and the
   RFC 8707 `resource` indicator for this MCP resource.
5. Before redeeming the code, compare any present authorization-response
   `iss` exactly with the recorded issuer. If metadata advertises issuer
   support, reject a missing `iss` too.
6. Include the same resource indicator in the token request.
7. Send the audience-bound access token on every MCP HTTP request.

Don't normalize an authorization response's issuer before comparison.
Persist credentials under the issuing authorization server, not just the
server's display name. DCR is deprecated; if maintaining it for compatibility,
use the correct `application_type` and issuer-bound registration.

Entra app registrations and supported token parameters depend on your
tenant and selected flow. Validate the integration against the current
Entra and MCP guidance; don't claim protocol conformance merely because a
generic OAuth bearer token works.

## Configure a remote resource deliberately

Register a resource application and expose narrowly scoped delegated
permissions and/or application roles. Register the client separately with
the appropriate public/confidential type and exact redirect URIs. Use a
tenant-specific trusted issuer unless you have explicitly implemented and
tested a multi-tenant trust policy.

The resource server must validate the JWT signature against the issuer's
trusted keys, issuer, expected audience, time claims, and the scopes or roles
required by each tool. Accepting any token from a familiar tenant is
insufficient. Cache keys safely and support rotation; don't disable signature
or lifetime validation when metadata retrieval fails.

Publish correct protected-resource metadata and a useful challenge through
your MCP application or gateway. An Entra application registration alone
doesn't publish RFC 9728 metadata for your MCP endpoint.

## Transport and application controls

Serve remote endpoints over HTTPS. For local HTTP, bind to `127.0.0.1` and
validate Host and Origin against explicit allowlists to mitigate DNS
rebinding. Treat OAuth/CIMD metadata fetching as an SSRF boundary, including
redirect and DNS re-resolution checks.

Don't pass an incoming Foundry or Graph token through to MCP, or an MCP token
unchanged to a downstream resource. Obtain a separate authorized downstream
credential. If acting as an OAuth proxy, enforce per-client user consent
before the upstream flow; an existing upstream consent cookie isn't enough.

MCP is stateless: client metadata isn't identity, and a handle isn't a session
credential. Bind server-minted handles and integrity-protected MRTR state to
the validated principal, operation, and expiry, rechecking authorization on
every use. See the [security checklist](../mcp-security/README.md).

## Runnable replacement and validation

The former snippets mixed incomplete bearer middleware and invented MCP
adapters. Instead, use the actual
[OAuth-protected MCP greeting](../mcp-oauth2-demo/README.md) to learn metadata,
resource-bound tokens, issuer/audience enforcement, and modern tool calls.
Its in-process authorization server is a local machine-to-machine fixture,
**not Entra ID**, and doesn't implement browser PKCE or CIMD.

The [Foundry bridge](../mcp-foundry-agent-integration/foundry_bridge.py)
uses `DefaultAzureCredential` for the separate cloud connection and an
official modern MCP client for a local subprocess. Its tests mock Foundry
and exercise the approval and cleanup boundaries without credentials.

**Live Entra sign-in, tenant consent, external authorization-server discovery,
and Azure deployment are UNVERIFIED without a configured tenant and
resources.** Complete those tests before describing a deployment as secured
by Entra ID.

## Exercise

Document your intended issuer, MCP resource URI/audience, delegated scopes or
application roles, redirect URI, and client type. Test wrong issuer, wrong
audience, expired token, missing scope, changed metadata, and denied consent.
Never paste real tokens into source, notebooks, test fixtures, or issue text.

## References

- [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft identity platform](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra authentication](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## What's next

Continue to [Foundry agent integration](../mcp-foundry-agent-integration/README.md).
