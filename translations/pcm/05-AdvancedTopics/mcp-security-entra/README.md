# Microsoft Entra ID and MCP authorisation

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Di local Python exercises dey use Python **3.13.17**, `mcp` **2.3.0**, and
`azure-identity` **1.27.0**. Di protected
[Java example](../mcp-oauth2-demo/README.md) dey use Java **25.0.5.1+2**,
Spring AI **2.1.0**, and MCP Java SDK **2.2.0**.

**Stage 3 · Intermediate · E go take about 60–120 minutes**, no include setup,
downloads, and cloud provisioning. First complete [Module 02 security](../../02-Security/README.md),
[simple authentication](../../03-GettingStarted/11-simple-auth/README.md),
and di [local OAuth lesson](../mcp-oauth2-demo/README.md).

Microsoft Entra ID na identity provider. E dey issue tokens wey separate
MCP server wey dem configure fit validate; to register application by itself no
protect endpoint.

Dis flow dey use dis terms:

| Term | Meaning |
| --- | --- |
| Issuer | Di authorisation server wey issue token |
| Audience | Di resource wey dem intend make di token work for |
| Scope or role | Permission wey person request or grant for one operation |
| JWT | JSON Web Token wey get signed claims like issuer and audience |
| OIDC | OpenID Connect, identity layer wey build on OAuth |
| SSRF | Server-side request forgery, na when dem trick server make e fetch destination wey no suppose |
| PKCE | Proof Key for Code Exchange, wey connect authorisation code to di client wey request am |
| CIMD | Client ID Metadata Documents, way to publish client registration information |
| DCR | Dynamic Client Registration, registration method wey current MCP specification don deprecate |

## Wetin you go learn

- Know di difference between public and confidential OAuth clients and MCP servers.
- Plan Entra registrations for remote MCP resource.
- Validate audience, issuer, scopes, and application roles for every operation.
- Keep MCP authorisation separate from downstream Foundry credentials.
- Test local authorisation boundaries before deployment wey need credentials.

## Roles and flow

Di MCP server na protected resource. Di MCP client dey get access token
for dat resource. Entra ID na di external identity and authorisation
provider; model no be any of dem.

Desktop or browser application usually na **public client**, whether im
MCP server dey local or remote. E no fit keep client secret safely.
Daemon wey get protected credentials na **confidential client**. Server
location by itself no determine wetin kind client e be.

For interactive HTTP client:

1. Read di server 401 challenge and RFC 9728 Protected Resource Metadata.
2. Find di selected authorisation server through validated OAuth/OIDC metadata.
3. Use client wey dem register before or CIMD if di provider support am.
4. Request authorisation code plus PKCE S256, with state protection and di
   RFC 8707 `resource` indicator for dis MCP resource.
5. Before you redeem di code, compare any authorisation-response wey dey present
   `iss` exactly with di issuer wey you don record. If metadata talk say e support issuer
   support, reject am if e no dey `iss` too.
6. Put di same resource indicator for di token request.
7. Send di access token wey bind to audience for every MCP HTTP request.

No change or standardise issuer for authorisation response before you compare am.
Keep credentials under di authorisation server wey issue dem, no be only under di
server display name. DCR don obsolete; if you still dey maintain am for compatibility,
use di correct `application_type` and registration wey bind to issuer.

Entra app registrations and token parameters wey dem support depend on your
tenant and di flow wey you choose. Check di integration against current
Entra and MCP guidance; no claim say e follow protocol just because one
general OAuth bearer token dey work.

## Configure remote resource with care

Register resource application and expose delegated permissions wey get narrow
permissions and/or application roles. Register di client separately with
di correct public/or confidential type and exact redirect URIs. Use
issuer wey you trust for one tenant, unless you don explicitly implement and
test policy for trusting multiple tenants.

Di resource server suppose validate JWT signature with issuer trusted
keys, issuer, expected audience, time claims, and di scopes or roles
wey each tool need. To accept any token from tenant wey you know
no enough. Cache keys safely and support rotation; no turn off signature
or lifetime validation if metadata retrieval fail.

Publish correct protected-resource metadata and useful challenge through
your MCP application or gateway. Entra application registration by itself
no publish RFC 9728 metadata for your MCP endpoint.

## Transport and application controls

Serve remote endpoints through HTTPS. For local HTTP, bind to `127.0.0.1` and
validate Host and Origin against allowlists wey you specify clearly, to reduce DNS
rebinding. Treat OAuth/CIMD metadata fetching as SSRF boundary, including checks for
redirect and DNS re-resolution.

No pass incoming Foundry or Graph token through to MCP, and no pass MCP token
as e be go to downstream resource. Get another downstream credential wey get authorisation.
If you dey act as OAuth proxy, make each client user give consent
before di upstream flow; existing upstream consent cookie no be enough.

MCP no dey keep state: client metadata no be identity. When application dey store
state between requests, connect access to di caller wey dem validate and check
authorisation every time person use am. Di Stage 5 [security checklist](../mcp-security/README.md)
explain handles and requests wey need multiple round trips in more detail.

## Practise di authorisation boundary

Use di [OAuth-protected MCP greeting](../mcp-oauth2-demo/README.md) to learn about metadata,
resource-bound tokens, issuer/audience enforcement, and modern tool calls.
Its authorisation server wey dey run in-process na local machine-to-machine fixture,
**e no be Entra ID**, and e no implement browser PKCE or CIMD.

Di [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
dey use `DefaultAzureCredential` for di separate cloud connection and official modern MCP client for local subprocess.
Its tests dey mock Foundry and test approval and cleanup boundaries without credentials.
Its tests dey mock Foundry and test approval and cleanup boundaries without credentials.

Di local exercise no cover live Entra sign-in, tenant consent, external
authorisation-server discovery, or Azure deployment. You need
tenant and resources wey dem configure for dis. Complete those tests before you talk say
Entra ID don secure deployment.

## Exercise

Write down di issuer wey you plan to use, MCP resource URI/audience, delegated scopes or
application roles, redirect URI, and client type. Test wrong issuer, wrong
audience, expired token, scope wey dey miss, metadata wey change, and consent wey dem deny.
No paste real tokens inside source, notebooks, test fixtures, or issue text.

For local check, go back to di OAuth sample `mvn clean verify` command.
Its tests suppose end with `BUILD SUCCESS` and show resource-bound
authorisation without Entra tenant. If local check no work, use Maven
error and troubleshooting steps for OAuth lesson before you continue.

## Check wetin you understand

If token from your tenant valid, e mean say every MCP tool don authorise am automatically?
No. Di server still need validate di audience wey dem intend and check di scopes
or roles wey each operation need. Di local exercise no verify
live Entra deployment.

## References

- [MCP authorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft identity platform](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra authentication](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Wetin dey next

**Previous:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Next:** [testing MCP implementations](../../03-GettingStarted/08-testing/README.md),
then deployment.
Go back to [Foundry agent integration](../mcp-foundry-agent-integration/README.md)
for Stage 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->