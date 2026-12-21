# Secure one advanced MCP application

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python examples dey use **3.13.17** and `mcp` **2.3.0**. The Java sample wey get protection
dey use Java **25.0.5.1+2**, Spring AI **2.1.0**, and MCP Java SDK **2.2.0**.
Check [Python pins](../../../../05-AdvancedTopics/requirements.txt) and
[OAuth sample](../mcp-oauth2-demo/README.md) for complete setup.

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. First complete [Module 02 security](../../02-Security/README.md),
[simple authentication](../../03-GettingStarted/11-simple-auth/README.md),
and [OAuth](../mcp-oauth2-demo/README.md) and
[Entra ID](../mcp-security-entra/README.md) lessons for Stage 3.

Authorization decision dey ask whether person wey don authenticate fit do
one operation. Consent na permission wey person give; e no replace
the server authorization check. Server-side request forgery (SSRF) dey happen
when attacker make server fetch network destination wey e no suppose fetch.
Cross-site request forgery (CSRF) dey trick browser make e send request wey person no want
using the credentials wey user don already get.
Multi-round-trip request (MRTR) dey allow server ask for input before client
try the operation again with response.

## Wetín you go learn

- Know the difference between authentication, authorization, consent, and model safety.
- Use current OAuth discovery and requirements for resource-bound tokens.
- Prevent confused-deputy behavior, token passthrough, SSRF, and handle misuse.
- Put limits on tool execution and treat retrieved instructions as untrusted data.
- Plan operational monitoring and supply-chain controls without claiming say dem cover everything.

## Know the trust boundaries

MCP host get client components wey dey talk to servers. Model fit
suggest tool call, but na the host and server still dey responsible for policy.
Tool descriptions, prompts, and output annotations no be authorization.
Authenticate the caller, check the operation permissions, validate im
arguments, collect consent wey dem require, and na only then execute am.

For stdio, the host dey launch local process and give am credentials through
im environment or secret mechanism. HTTP OAuth flows no be the stdio
authentication method. Local process still need filesystem isolation,
least privilege, and launch configuration wey person don review.

## HTTP authorization checklist

Use the official
[authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
together with the
[security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Boundary | Wetín implementation must do |
| --- | --- |
| Resource discovery | RFC 9728 metadata and public 401 challenge |
| Issuer discovery | Validate RFC 8414/OpenID Connect issuer metadata |
| Browser flow | PKCE S256, state, and exact redirect URIs wey dem register |
| Token target | RFC 8707 `resource` for the canonical MCP resource |
| Authorization response | Tie am to the expected issuer; validate am if e dey present `iss` |
| Advertised `iss` support | Reject am if e no dey present `iss` when dem advertise say e dey supported |
| Token validation | Signature, issuer, audience, expiry, scopes or roles |
| Credential storage | Keep credentials for each authorization-server issuer separate |
| Client registration | CIMD or pre-registration; DCR don deprecate |

Use authorization code flow with PKCE S256 for interactive clients. Send
RFC 8707 `resource` for both authorization and token requests. Record the
expected issuer with the PKCE transaction and compare any response wey dey present
`iss` using exact string comparison before you redeem the code. If metadata set
`authorization_response_iss_parameter_supported: true`, reject if
`iss` no dey present too. Validate the token and permissions for the operation on every
resource request, no be only during discovery.

Prefer Client ID Metadata Documents (CIMD) where dem support am, or
pre-registration. No reuse client credentials after issuer change.

CIMD no make any HTTPS metadata safe. Put limits on fetch size and time,
validate redirects, resolve destination addresses and validate dem again, and block
private, loopback, link-local, and cloud-metadata targets unless separate
local-development policy clearly allow am. Use the same SSRF
controls for resource metadata, issuer metadata, and URL fetches wey tools trigger.

Public clients no fit keep client secret. Confidential clients must protect
their credentials, preferably with managed identity or secure credential
store. No use model ability to repeat secret as authentication.

## No token passthrough

MCP server must reject tokens wey no be for im own resource audience.
No accept token wey dem intend for Microsoft Graph or Foundry and forward am
unchanged. Get another downstream credential through exchange wey dem
authorize clearly, delegated flow, or workload identity. Enforce both the
authorization for the MCP operation and the downstream API authorization.

When you dey act as OAuth proxy, get **consent from each client before** you start
the upstream flow. Tie consent to the user, client ID, scopes, and exact
redirect URI. Existing consent cookie from upstream provider no authorize
newly registered MCP client. Use CSRF protection, state wey dem fit use once, secure
cookies, and anti-framing controls for browser consent.

## Stateless no mean say permission no matter

No protocol session or initialization handshake dey for the current core.
Each request carry version and capabilities inside `_meta`; HTTP routing dey use
`Mcp-Method` and `Mcp-Name` where dem require am. These fields na untrusted metadata,
no be identity. Never give authorization based on client name, connection ID, or remembered
session.

The [context example](../../../../05-AdvancedTopics/samples/advanced_server.py) show explicit
handles wey server create, with expiry, revocation, and owner checks. E only bind to OS user
for local stdio. Remote server must bind handles to the
principal wey don validate and check authorization again for every use against shared store. Guessing
resistance by itself no be authorization.

MRTR `requestState` na something wey attacker control when client return am.
Protect state wey affect business logic by tying am to integrity, principal, operation,
parameter, and expiry. Add server-side enforcement say dem fit use am once for
one-time actions. No treat form elicitation as replacement for
authentication or approval for side effect.

## Local transport controls

The [HTTP fixture server](../../../../05-AdvancedTopics/samples/http_server.py) dey bind to `127.0.0.1`
and enable clear Host and Origin allowlists. E expose only arithmetic
and e **no be** production endpoint wey get security protection. Loopback and Origin checks
help prevent DNS rebinding; dem no replace authentication.

Use the [OAuth greeting](../mcp-oauth2-demo/README.md) for protected local
machine-to-machine flow. The tests check real token issuance, rejection of wrong
resource, issuer and audience checks, and official SDK tool calls.
E no be production authorization server or browser sign-in implementation.

## Model and tool safety

Treat search snippets, documents, tool output, and agent arguments as
untrusted data. Keep instructions separate, preserve where information come from, allowlist
tools and destinations, and require clear approval for sensitive actions.
Put limits on input size, output size, concurrency, execution time, and provider cost.
Use process/and container isolation for executable workloads; no expose
shell wey no get restriction or file-write tool as beginner example.

Microsoft Prompt Shields and Azure AI Content Safety fit add detection
signals; dem no prove protection against prompt injection or form one authorization
boundary. Test false positives, false negatives, outages, and data-retention
requirements before you enable dem. We no claim say live Content Safety integration dey
here.

## Monitoring and supply chain

Write stdio logs to stderr and use OpenTelemetry or the telemetry
pipeline wey una approve for deployments. Hide tokens, API keys for query strings, personal
content, and raw provider exceptions. Record operation names, safe status
codes, durations, correlation identifiers, and policy decisions. Restrict
who fit access telemetry and set retention time carefully.

Pin dependencies, review upstream releases, run native dependency scanning,
and keep lockfiles wey dem don test when the ecosystem dey use dem. Unit test wey pass
no prove how much coverage dependency scan get. Review reported
security findings through the repository private security process.

## Test am and check evidence

From `05-AdvancedTopics`, run:

```powershell
python -m pytest tests -q
```

Check the focused tests for wrong owner/expired handles, invalid Host and
Origin, protocol-version errors, provider failures, and clear Foundry
approval. Run the separate Java sample tests from the directory wey documentation show.
These na behavior checks, no be penetration test or security clearance.
These checks no test live Entra, external OAuth, Azure deployment, or
security-service calls; dem need resources and credentials wey dem configure.

## Check and recap

Token for another API fit allow you call this MCP resource? No.
Validate the audience wey the token intend for and the permission for each operation.
Discovery metadata and handle wey client supply no prove identity.

## Wetin come next

**Previous:** [scaling](../mcp-scaling/README.md) ·
**Next:** [web search](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->