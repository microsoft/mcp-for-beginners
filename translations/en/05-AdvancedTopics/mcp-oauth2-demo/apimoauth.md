# Plan an OAuth-protected MCP deployment with Azure

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hosts the container; Azure API Management (APIM) is the
gateway in front of its MCP endpoint.

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. First complete [Module 02 security](../../02-Security/README.md),
the [local OAuth lesson](README.md), and [Module 09](../../09-CaseStudy/README.md).
APIM is a gateway that can authenticate and route requests before they reach
your backend; it doesn't replace the backend's authorization checks.
Cross-origin resource sharing (CORS) controls which browser origins may read
responses; it isn't a substitute for authorization.
OpenID Connect (OIDC) is an identity layer built on OAuth.

> [!IMPORTANT]
> This appendix is a deployment design checklist, not a tested Azure
> deployment recipe. The unchanged local demo isn't
> ready for public ingress. No Container App, APIM policy, external identity
> provider or cloud credentials were exercised by the local tests.

## What you'll learn

- Identify the public MCP resource and the authorization-server issuer.
- Describe the checks required at the gateway and backend.
- Plan acceptance tests before calling a deployment production-ready.

## Target versions and tested source

| Component | Target |
|---|---|
| MCP specification | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | See [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.17.0 |
| Node.js for Inspector | 26.14.0 |

Start with the [local setup and Inspector instructions](README.md). The actual
implementation, rather than a second configuration example, is the reference:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registers
  the greeting tool and the loopback Host/Origin allowlists.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separates authorization-server and resource-server filters, publishes
  protected-resource metadata, and validates issuer, resource audience and scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) defines
  the local issuer, resource and port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  exercises local token issuance, metadata, authenticated MCP calls and
  transport rejection cases.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  checks client configuration and rejects incorrect JWT issuers and audiences.

Those tests don't establish that a gateway preserves the same behavior.
This exercise doesn't provide a deployable APIM policy.

## Choose the public resource and issuer

The **issuer** identifies the authorization server that signs tokens.
The **resource audience** identifies the API a token may access. A client ID
identifies the calling application; it isn't the MCP resource audience.

For example, the following are design placeholders, not deployed endpoints:

| Setting | Example | Required agreement |
|---|---|---|
| Public MCP resource | `https://mcp.example.com/mcp` | Client's `resource` parameter, JWT audience, APIM audience check and backend audience check |
| Authorization-server issuer | `https://login.example.com/tenant` | Provider metadata, JWT issuer, APIM trust and backend trust |
| Required permission | `mcp.access` | Token permissions and both gateway/backend authorization rules |
| Protected-resource metadata | A public HTTPS URL advertised by the MCP challenge | Metadata's `resource` is the public MCP resource; `authorization_servers` names the trusted issuer |

Use the public MCP resource URI as the audience even when APIM reaches a
different private backend hostname. Keep these values consistent rather than
weakening validation to accept a client ID or an unrelated API's token.

The sample uses a local client-credentials grant, an in-memory client registry
and signing keys generated at startup. Changing `DEMO_OAUTH_ISSUER` or
`DEMO_OAUTH_RESOURCE` changes demo addresses; it doesn't integrate an external
identity provider, persist keys or configure production trust.

For production, implement and validate a dedicated authorization-server
integration with persistent key rotation and credential management before
deployment. Interactive clients require OAuth 2.1 authorization code with
PKCE, authorization-response issuer validation, and current client-registration
requirements, preferring CIMD over deprecated DCR. The local machine-to-machine
demo doesn't implement those interactive flows. Follow the
[current MCP authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Prepare the Container App boundary

Use a standalone container app for this custom Java server. Hosting a container
doesn't automatically add or upgrade MCP authorization.

1. Build and verify the project locally using the [README](README.md), then
   build the [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) in an environment with Docker. Container
   execution isn't covered by the local Maven tests.
2. Plan an ingress target port of **8081**, matching this sample. Its default
   `SERVER_ADDRESS=127.0.0.1` isn't reachable through container port forwarding.
   Binding inside the container with `SERVER_ADDRESS=0.0.0.0` is necessary for
   ingress but doesn't make the application ready for public use.
3. Keep the SDK header validator. Replace its local-only allowlists with
   reviewed, explicit backend/gateway Host values and approved browser Origins
   for the chosen topology. Don't remove validation or use unrestricted
   wildcards to make routing work. Trust forwarded headers only from the
   gateway you control.
4. Prefer a private backend reachable by APIM, or restrict backend ingress to
   the intended gateway network. Don't make the Container App publicly
   reachable merely to simplify gateway configuration.
5. Require HTTPS at the public boundary and validate backend TLS certificates.
   Store credentials in managed secrets or Key Vault, not image layers,
   commands or source files.
6. Resolve key persistence and provider integration before adding replicas.
   The unchanged demo's per-process signing keys aren't a shared identity
   service and change when it restarts.

For supported hosting and ingress choices, see
[MCP on Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
and [Container Apps ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configure the APIM boundary

Use APIM to protect and route the existing MCP HTTP endpoint. Don't assume
that enabling a managed MCP feature upgrades the backend protocol.

**Validate at both boundaries.** Configure an appropriate token-validation
policy to check the trusted signature, issuer, expiration, public MCP audience
and required permission before routing tool requests. Match the provider's
actual scope or application-permission claim format. Keep backend JWT and
permission validation enabled even when APIM validates the same request.

APIM's `validate-jwt` policy can use a provider's OpenID Connect discovery
document to locate signing keys. Use the actual provider's supported metadata
and key-rotation configuration. This demo doesn't enable OIDC discovery:
don't assume `/.well-known/openid-configuration` exists, and don't confuse
authorization-server discovery with MCP protected-resource metadata.

**Keep discovery reachable.** Route protected-resource metadata without
requiring the access token clients are trying to obtain. Preserve the 401
`WWW-Authenticate` challenge and its `resource_metadata` URL. The challenge
and metadata must contain reachable public HTTPS URLs, not loopback or
private container addresses. If APIM rejects a request before it reaches
the backend, APIM's own 401 must supply the appropriate metadata challenge.
Keep authorization-server discovery and token endpoints outside the MCP tool
route's access-token requirement; the token endpoint still requires its
provider's client authentication.

The combined local demo builds its metadata challenge from its local issuer
because both roles share one origin. Separating the authorization server
from the MCP resource requires adapting that logic and testing it through
the gateway; changing address properties alone isn't sufficient.

**Preserve the protocol.** Forward POST `/mcp`, the JSON body including
per-request `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, and the
required content-negotiation headers. Preserve JSON-RPC errors and streaming
POST responses without substituting login HTML, buffering progress until
completion, or imposing an unsuitable timeout. Don't add a startup handshake,
session header or resumable GET transport. Don't share-cache authenticated
MCP results between callers.

**Don't pass unrelated tokens through.** The same MCP-resource-bound bearer
token may cross APIM to its own MCP backend, where it is validated again.
That's gateway forwarding for one logical resource, not permission to accept
a token issued for another API or relay it to a downstream service. Obtain
separately authorized, correctly targeted credentials for downstream calls.
Never disable backend validation or replace audience checks to make a token
accepted.

See [securing MCP access in APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
and the [validate-jwt policy reference](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Deployment acceptance checklist

Run these checks against the public gateway and record the actual commands
and outputs before describing the deployment as working:

- A missing token returns 401 with a reachable protected-resource metadata
  challenge; metadata identifies the public resource and trusted issuer.
- Wrong issuer, audience, permissions, expired tokens and invalid signatures
  are rejected by both APIM and the backend. No alternate route skips checks.
- An authorized current-protocol client discovers the server, lists and calls
  `hello`, and receives the expected greeting through APIM.
- Raw responses retain `resultType`; unsupported versions are rejected;
  Origin/Host protections and POST-only behavior remain effective.
- Streaming, where used, preserves progress and completion. Gateway caching,
  CORS, error policies and timeouts don't change the MCP contract.
- Restart, signing-key rotation and replica tests preserve the intended
  authorization behavior without exposing tokens in logs.

Local Java and Inspector results apply only to the local sample; they don't
establish Azure deployment behavior. Verify Azure resources, routing, policies,
provider trust, and deployment costs against your own configured deployment.

## Check and next step

If a gateway validates a token, may the backend skip its own audience and
permission checks? No. Apply and verify authorization at both boundaries.
This appendix is a design exercise, not a deployment recipe. Return to the
[advanced topics index](../README.md) to choose another Stage 5 topic.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->