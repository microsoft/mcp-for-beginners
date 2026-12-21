# Plan how to deploy MCP wey OAuth protect am with Azure

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps dey host di container; Azure API Management (APIM) na di
gateway wey dey front of im MCP endpoint.

**Stage 5 · Advanced · Dem estimate say e go take 60–120 minutes**, no include setup, downloads,
and cloud provisioning. First complete [Module 02 security](../../02-Security/README.md),
di [local OAuth lesson](README.md), and [Module 09](../../09-CaseStudy/README.md).
APIM na gateway wey fit authenticate and route requests before dem reach
your backend; e no replace di backend authorization checks.
Cross-origin resource sharing (CORS) dey control which browser origins fit read
responses; e no be replacement for authorization.
OpenID Connect (OIDC) na identity layer wey dem build on OAuth.

> [!IMPORTANT]
> Dis appendix na checklist for deployment design, e no be tested Azure
> deployment recipe. Di local demo wey dem no change no
> ready for public ingress. Di local tests no test any Container App, APIM policy, external identity
> provider or cloud credentials.

## Wetin you go learn

- Identify di public MCP resource and di authorization-server issuer.
- Describe di checks wey gateway and backend need.
- Plan acceptance tests before you call deployment ready for production.

## Target versions and source wey dem test

| Component | Target |
|---|---|
| MCP specification | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | See [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Start with di [local setup and Inspector instructions](README.md). Di actual
implementation, no be another configuration example, na di reference:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) dey register
  di greeting tool and di loopback Host/and Origin allowlists.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  dey separate authorization-server and resource-server filters, publish
  protected-resource metadata, and validate issuer, resource audience and scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) dey define
  di local issuer, resource and port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  dey test local token issuance, metadata, authenticated MCP calls and
  cases wey transport reject.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  dey check client configuration and reject wrong JWT issuers and audiences.

Those tests no prove say gateway go preserve di same behavior.
Dis exercise no provide APIM policy wey you fit deploy.

## Choose di public resource and issuer

Di **issuer** dey identify di authorization server wey dey sign tokens.
Di **resource audience** dey identify di API wey token fit access. Client ID
dey identify di app wey dey call; e no be MCP resource audience.

For example, di ones wey dey follow na design placeholders, dem no be deployed endpoints:

| Setting | Example | Agreement wey dem need |
|---|---|---|
| Public MCP resource | `https://mcp.example.com/mcp` | Client `resource` parameter, JWT audience, APIM audience check and backend audience check |
| Authorization-server issuer | `https://login.example.com/tenant` | Provider metadata, JWT issuer, APIM trust and backend trust |
| Permission wey dem require | `mcp.access` | Token permissions and both gateway/and backend authorization rules |
| Protected-resource metadata | Public HTTPS URL wey MCP challenge advertise | Di metadata `resource` na di public MCP resource; `authorization_servers` dey name di issuer wey dem trust |

Use di public MCP resource URI as audience, even when APIM dey reach another
private backend hostname. Make all dis values match, no
weaken validation to accept client ID or token for another API.

Di sample dey use local client-credentials grant, client registry wey dey memory
and signing keys wey e generate when e start. To change `DEMO_OAUTH_ISSUER` or
`DEMO_OAUTH_RESOURCE` na to change demo addresses; e no connect external
identity provider, save keys or configure production trust.

For production, implement and validate one dedicated authorization-server
integration wey get persistent key rotation and credential management before
deployment. Interactive clients need OAuth 2.1 authorization code with
PKCE, authorization-response issuer validation, and current client-registration
requirements, and prefer CIMD over DCR wey don obsolete. Di local machine-to-machine
demo no implement those interactive flows. Follow di
[current MCP authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Prepare di Container App boundary

Use standalone container app for dis custom Java server. To host container
no automatically add or upgrade MCP authorization.

1. Build and verify di project locally using di [README](README.md), then
   build di [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) for environment wey get Docker. Container
   execution no dey covered by local Maven tests.
2. Plan ingress target port **8081**, wey match dis sample. Im default
   `SERVER_ADDRESS=127.0.0.1` no dey reachable through container port forwarding.
   To bind inside di container with `SERVER_ADDRESS=0.0.0.0` na necessary for
   ingress, but e no make di application ready for public use.
3. Keep di SDK header validator. Replace di local-only allowlists with
   backend values wey dem review and clearly specify/gateway Host values and approved browser Origins
   for di topology wey you choose. No remove validation or use unrestricted
   wildcards to make routing work. Only trust forwarded headers from di
   gateway wey you control.
4. Prefer private backend wey APIM fit reach, or restrict backend ingress to
   di gateway network wey you intend. No make di Container App reachable to public
   just to make gateway configuration easier.
5. Require HTTPS for di public boundary and validate backend TLS certificates.
   Keep credentials for managed secrets or Key Vault, no put dem inside image layers,
   commands or source files.
6. Settle key persistence and provider integration before you add replicas.
   Di demo wey dem no change get signing keys for each process; dem no be shared identity
   service and dem change whenever e restart.

For hosting and ingress options wey dem support, see
[MCP on Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
and [Container Apps ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configure di APIM boundary

Use APIM to protect and route di existing MCP HTTP endpoint. No assume
say turning on managed MCP feature go upgrade di backend protocol.

**Validate for both boundaries.** Configure suitable token-validation
policy to check trusted signature, issuer, expiration, public MCP audience
and required permission before routing tool requests. Match di provider's
actual scope or application-permission claim format. Keep backend JWT and
permission validation on, even when APIM dey validate di same request.

APIM `validate-jwt` policy fit use provider OpenID Connect discovery
document to find signing keys. Use metadata and key-rotation configuration wey di actual provider support. Dis demo no enable OIDC discovery:
no assume say
dey available, and no mix am up with `/.well-known/openid-configuration` authorization-server discovery and MCP protected-resource metadata.
Make discovery reachable

**Route protected-resource metadata without.** asking for access token wey clients dey try get. Preserve di 401
challenge and im
`WWW-Authenticate` URL. Di challenge `resource_metadata` and metadata must get public HTTPS URLs wey people fit reach, no be loopback or
private container addresses. If APIM reject request before e reach
di backend, APIM own 401 must provide di correct metadata challenge.
Keep authorization-server discovery and token endpoints outside di MCP tool
route access-token requirement; di token endpoint still need its
provider client authentication.
Di combined local demo dey build im metadata challenge from local issuer

because both roles dey share one origin. To separate di authorization server
from MCP resource, you need adapt dat logic and test am through
di gateway; changing address properties alone no go do am.
Preserve di protocol

**Forward POST.** , di JSON body wey include `/mcp`for each request
, and di `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`headers wey dem require for content negotiation. Preserve JSON-RPC errors and streaming
POST responses; no replace dem with login HTML, keep progress waiting until
e finish, or set timeout wey no suitable. No add startup handshake,
session header or resumable GET transport. No use shared cache for authenticated
MCP results between callers.
No pass tokens wey no relate

**Di same MCP-resource-bound bearer.** token fit pass through APIM to im own MCP backend, where dem go validate am again.
Na gateway forwarding for one logical resource, e no mean say you fit accept
token wey dem issue for another API or relay am to downstream service. Get
separate credentials wey dem authorize correctly and target for downstream calls.
Never disable backend validation or replace audience checks just to make token
accepted.
See

securing MCP access in APIM [and di](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
validate-jwt policy reference [Deployment acceptance checklist](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Run dis checks against public gateway and record di actual commands

and outputs before you describe di deployment as working:
If token dey missing, return 401 with protected-resource metadata

- challenge wey people fit reach; metadata identify di public resource and issuer wey dem trust.
  Wrong issuer, audience, permissions, expired tokens and invalid signatures
- must be rejected by both APIM and backend. No other route fit skip checks.
  Client wey get authorization and dey use current protocol fit discover server, list and call
- , and receive di greeting wey dem expect through APIM.
  `hello`Raw responses must keep
- ; reject versions wey no dey supported; `resultType`Origin
  Host protections and POST-only behavior must still work./For streaming, if dem use am, progress and completion must dey preserved. Gateway caching,
- CORS, error policies and timeouts no fit change di MCP contract.
  Restart, signing-key rotation and replica tests must preserve di authorization
- behavior wey dem intend, without exposing tokens for logs.
  Local Java and Inspector results only apply to di local sample; dem no

prove Azure deployment behavior. Check Azure resources, routing, policies,
provider trust, and deployment costs against di deployment wey you configure yourself.
Check and next step

## If gateway validate token, e mean backend fit skip im own audience and

permission checks? No. Apply and verify authorization for both boundaries.
Dis appendix na design exercise, no be deployment recipe. Go back to di
advanced topics index
[to choose another Stage 5 topic.](../README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->