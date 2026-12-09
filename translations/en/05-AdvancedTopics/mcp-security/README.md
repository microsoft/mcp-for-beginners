# Secure an advanced MCP application

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python examples use **3.13.17** and `mcp` **2.3.0**. The protected Java sample
uses Java **25.0.5.1+2**, Spring AI **2.1.0**, and MCP Java SDK **2.2.0**.
See the [Python pins](../../../../05-AdvancedTopics/requirements.txt) and
[OAuth sample](../mcp-oauth2-demo/README.md) for complete setup.

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. First complete [Module 02 security](../../02-Security/README.md),
[simple authentication](../../03-GettingStarted/11-simple-auth/README.md),
and the [OAuth](../mcp-oauth2-demo/README.md) and
[Entra ID](../mcp-security-entra/README.md) lessons in Stage 3.

An authorization decision asks whether an authenticated caller may perform
an operation. Consent records permission from a person; it doesn't replace
the server's authorization check. Server-side request forgery (SSRF) occurs
when an attacker causes a server to fetch an unintended network destination.
Cross-site request forgery (CSRF) tricks a browser into sending an unwanted
request using a user's existing credentials.
A multi-round-trip request (MRTR) lets a server ask for input before the client
retries the operation with a response.

## Learning objectives

- Separate authentication, authorization, consent, and model safety.
- Apply current OAuth discovery and resource-bound token requirements.
- Prevent confused-deputy behavior, token passthrough, SSRF, and handle misuse.
- Bound tool execution and treat retrieved instructions as untrusted data.
- Plan operational monitoring and supply-chain controls without overstating coverage.

## Identify the trust boundaries

An MCP host contains client components that talk to servers. A model may
suggest a tool call, but the host and server remain responsible for policy.
Tool descriptions, prompts, and output annotations aren't authorization.
Authenticate the caller, check the operation's permissions, validate its
arguments, obtain required consent, and only then execute it.

For stdio, the host launches a local process and supplies credentials through
its environment or secret mechanism. HTTP OAuth flows aren't the stdio
authentication mechanism. A local process still needs filesystem isolation,
least privilege, and a reviewed launch configuration.

## HTTP authorization checklist

Use the normative
[authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
alongside the
[security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Boundary | Required implementation behavior |
| --- | --- |
| Resource discovery | RFC 9728 metadata and a public 401 challenge |
| Issuer discovery | Validate RFC 8414/OpenID Connect issuer metadata |
| Browser flow | PKCE S256, state, and exact registered redirect URIs |
| Token targeting | RFC 8707 `resource` for the canonical MCP resource |
| Authorization response | Bind the expected issuer; validate present `iss` |
| Advertised `iss` support | Reject missing `iss` when support is advertised |
| Token validation | Signature, issuer, audience, expiry, scopes or roles |
| Credential storage | Isolate credentials by authorization-server issuer |
| Client registration | CIMD or pre-registration; DCR is deprecated |

Use the authorization code flow with PKCE S256 for interactive clients. Send
RFC 8707 `resource` in both authorization and token requests. Record the
expected issuer with the PKCE transaction and compare any present response
`iss` by exact string comparison before redeeming the code. If metadata sets
`authorization_response_iss_parameter_supported: true`, reject a missing
`iss` as well. Validate the token and operation-specific permissions on every
resource request, not just during discovery.

Prefer Client ID Metadata Documents (CIMD) where supported, or
pre-registration. Don't reuse client credentials after an issuer change.

CIMD doesn't make arbitrary HTTPS metadata safe. Bound fetch size and time,
validate redirects, resolve and revalidate destination addresses, and block
private, loopback, link-local, and cloud-metadata targets unless explicitly
authorized by a separate local-development policy. Apply the same SSRF
controls to resource metadata, issuer metadata, and tool-driven URL fetches.

Public clients can't keep a client secret. Confidential clients must protect
their credentials, preferably through managed identity or a secure credential
store. Don't use a model's ability to repeat a secret as authentication.

## No token passthrough

The MCP server must reject tokens not issued for its own resource audience.
Don't accept a token intended for Microsoft Graph or Foundry and forward it
unchanged. Obtain a separate downstream credential through an explicitly
authorized exchange, delegated flow, or workload identity. Enforce both the
MCP operation's authorization and the downstream API's authorization.

When acting as an OAuth proxy, obtain **per-client consent before** initiating
the upstream flow. Bind consent to the user, client ID, scopes, and exact
redirect URI. An upstream provider's existing consent cookie doesn't authorize
a newly registered MCP client. Use CSRF protection, single-use state, secure
cookies, and anti-framing controls for browser consent.

## Stateless doesn't mean permissionless

There is no protocol session or initialization handshake in the current core.
Each request carries version and capabilities in `_meta`; HTTP routing uses
`Mcp-Method` and `Mcp-Name` where required. These fields are untrusted metadata,
not identity. Never authorize by client name, a connection ID, or a remembered
session.

The [context example](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstrates explicit
server-minted handles with expiry, revocation, and owner checks. Its OS-user
binding is only for local stdio. A remote server must bind handles to the
validated principal and reauthorize each use against a shared store. Guessing
resistance alone isn't authorization.

MRTR `requestState` is attacker-controlled when returned by the client.
Protect state affecting business logic with integrity, principal, operation,
parameter, and expiry binding. Add server-side single-use enforcement for
one-time actions. Don't interpret form elicitation as a substitute for
authentication or approval of a side effect.

## Local transport controls

The [HTTP fixture server](../../../../05-AdvancedTopics/samples/http_server.py) binds to `127.0.0.1`
and enables explicit Host and Origin allowlists. It exposes only arithmetic
and is **not** a secured production endpoint. Loopback and Origin checks
mitigate DNS rebinding; they don't replace authentication.

Use the [OAuth greeting](../mcp-oauth2-demo/README.md) for the protected local
machine-to-machine flow. Its tests exercise real token issuance, wrong
resource rejection, issuer and audience checks, and official SDK tool calls.
It isn't a production authorization server or browser sign-in implementation.

## Model and tool safety

Treat search snippets, documents, tool output, and agent arguments as
untrusted data. Keep instructions separate, preserve provenance, allowlist
tools and destinations, and require explicit approval for sensitive actions.
Bound input size, output size, concurrency, execution time, and provider cost.
Use process/container isolation for executable workloads; don't expose an
unrestricted shell or file-write tool as a beginner example.

Microsoft Prompt Shields and Azure AI Content Safety can add detection
signals; they aren't proof against prompt injection or an authorization
boundary. Test false positives, false negatives, outages, and data-retention
requirements before enabling them. No live Content Safety integration is
claimed here.

## Monitoring and supply chain

Write stdio logs to stderr and use OpenTelemetry or your approved telemetry
pipeline for deployments. Redact tokens, query-string API keys, personal
content, and raw provider exceptions. Record operation names, safe status
codes, durations, correlation identifiers, and policy decisions. Restrict
telemetry access and set retention deliberately.

Pin dependencies, review upstream releases, run native dependency scanning,
and keep tested lockfiles when the ecosystem uses them. A passing unit test
doesn't establish the coverage of a dependency scan. Review reported
security findings through the repository's private security process.

## Exercise and evidence

From `05-AdvancedTopics`, run:

```powershell
python -m pytest tests -q
```

Inspect the focused tests for wrong-owner/expired handles, invalid Host and
Origin, protocol-version errors, provider failures, and explicit Foundry
approval. Run the separate Java sample tests from its directory as documented.
These are behavior checks, not a penetration test or security clearance.
These checks don't exercise live Entra, external OAuth, Azure deployment, or
security-service calls; those require configured resources and credentials.

## Check and recap

Is an OAuth token for another API enough to call this MCP resource? No.
Validate the token's intended audience and the permission for each operation.
Discovery metadata and a client-supplied handle aren't proof of identity.

## What's next

**Previous:** [scaling](../mcp-scaling/README.md) ·
**Next:** [web search](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->