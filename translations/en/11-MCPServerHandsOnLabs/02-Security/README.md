# Security and multi-tenancy

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
Read the current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
alongside the [runnable app](../solution/README.md).
Allow 45–90 minutes, excluding setup and downloads. Read the
[architecture lab](../01-Architecture/README.md) first; the live isolation
check also requires the dedicated database from [lab 04](../04-Database/README.md).

## Learning objectives

- Implement and verify RLS for multi-tenant data isolation.
- Design authentication and authorization with Microsoft Entra ID.
- Configure audit logging with appropriate data protection.
- Apply defense in depth across the application and database.
- Validate controls through systematic tests.
- Monitor security events and define a response procedure.

## Establish the trust boundary

The shipped app is **stdio-only**. Its trusted local operator supplies
`DATABASE_URL` and `ALLOWED_STORES`. Tool arguments, elicitation responses,
client metadata, and retrieved product text are untrusted. None can add a store
to the principal's allowlist. Use a separate process and restricted database
credential for each local security boundary.

`Principal.authorize` runs for every tool operation before database/provider
access. MRTR only obtains a missing store choice; it never grants access.
The caller can send an arbitrary elicitation response, so authorization runs
again after selection. No previous tool call, discovery response, connection,
or opaque continuation state is an identity proof.

## Layer database controls

Review [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) and
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Use a non-owner, non-superuser runtime login that inherits `mcp_reader`,
   has no `BYPASSRLS`, and has no write or schema-creation privilege.
1. Enable and force RLS on every tenant-owned table, including embeddings
   and line items. Composite foreign keys include the tenant key.
1. Use SELECT policies with a fail-closed missing/empty store setting.
1. Open a read-only transaction before setting context with
   `set_config('app.store_id', $1, true)`.
1. Bind every query value. Expose named operations, not caller SQL or arbitrary
   table/column identifiers.
1. Bound the date range, result count, pool size, and execution time.

A custom PostgreSQL setting is **not an authentication mechanism**. Any holder
of the database login may be able to set it. The application must keep its
database credential private, reject unauthorized stores, and expose no arbitrary
SQL route. For stronger protection against a compromised application, use
separate tenant credentials/databases or a database-enforced identity mapping.

`FORCE ROW LEVEL SECURITY` doesn't constrain superusers or `BYPASSRLS` roles.
Provisioning and ingestion use separate operator authority. Never put those
credentials in the MCP host configuration. The sample reads synthetic customer
names only; adding PII requires a data classification and retention review.

## Design a remote HTTP authorization boundary

The local principal isn't sufficient for Azure Container Apps or a shared HTTP
server. OAuth delegates access using tokens; an **issuer** creates a token and
its **audience** identifies the intended recipient. Proof Key for Code
Exchange (PKCE) binds an authorization code to the client that requested it.
Cross-site request forgery (CSRF) tricks a browser into an unwanted request;
server-side request forgery (SSRF) tricks a server into fetching an unwanted
destination. DNS rebinding changes name-resolution results to redirect a
request to an unintended address. Transport Layer Security (TLS) protects
network traffic. Complete these controls before exposing an endpoint:

| Area | Required design |
| --- | --- |
| Protected-resource discovery | Publish RFC 9728 metadata and a useful `WWW-Authenticate` challenge; clients discover trusted authorization-server metadata via RFC 8414 or OpenID Connect discovery. |
| Authorization code flow | Use OAuth 2.1, PKCE with S256, exact redirect URI matching, CSRF protection, and single-use short-lived state. |
| Resource indicators | Include RFC 8707 `resource` in both authorization and token requests, identifying the canonical MCP server URI. |
| Token verification | On every request, validate signature/algorithm, trusted issuer, MCP-server audience, expiry/not-before, and operation-specific scopes; map verified identity to stores server-side. |
| Issuer response validation | Record the validated expected issuer with the PKCE request. Compare any present `iss` exactly, including on error responses, before sending the code to a token endpoint. Reject a missing `iss` if metadata advertises `authorization_response_iss_parameter_supported=true`; if not advertised and absent, the specification permits proceeding. Don't normalize the issuer string. |
| Client registration | Prefer Client ID Metadata Documents (CIMD) or pre-registration as supported. Dynamic Client Registration is deprecated, not the new sample's default. Treat fetched metadata as untrusted and defend against SSRF and DNS rebinding. |
| Downstream credentials | Never pass through the client's MCP access token to PostgreSQL or Foundry. Acquire a separate appropriately scoped downstream token/credential. |
| Network boundary | Use TLS, validate Host and Origin against explicit allowlists, reject invalid origins, protect DNS resolution, and keep local listeners on loopback. Missing Origin isn't authentication. |
| Consent and scope | Request least privilege and step up only for the current operation. A proxy needs per-client user consent before third-party authorization. |

Use the SDK's current stateless Streamable HTTP support and current-protocol
clients. Raw HTTP requests require matching routing headers (`Mcp-Method`,
and `Mcp-Name` for named operations), version metadata, and Authorization on
every request. Don't reintroduce a handshake, session ID, legacy SSE endpoint,
or a persistent `logging/setLevel` setting.

This lesson describes the remote boundary; the app doesn't include a token
verifier or a cloud endpoint. Test authorization-server, gateway, and Entra
interoperability in an actual deployment, including negative tests.

## Audit and validate

Keep operator audit events for authorization denials, tool outcome, duration,
and a non-sensitive correlation identifier. Restrict access and retention.
Don't log bearer tokens, connection strings, complete arguments, product
embeddings, or customer data. A log message is evidence for investigation,
not proof that access was denied by PostgreSQL.

Run the [offline tests](../solution/README.md#run-without-external-services)
for denied stores and MRTR cancellation. Run the
[live database test](../solution/README.md#verify-real-postgresql-isolation)
for real RLS, pool reuse, rollback, and read-only privileges. Mocks test the
application contract only; SQL parsing tests syntax only.

## Exercise

Create a threat table with an untrusted tool caller, compromised host, malicious
product description, leaked database credential, and mistaken operator role.
For each, identify prevention, detection, residual risk, and an owner.

For remote authorization, add negative test plans for wrong audience, expired
token, wrong issuer, present-but-mismatched `iss`, missing advertised `iss`,
untrusted Origin, revoked store access, and cross-tenant handle reuse. Record
the expected HTTP/protocol failure and confirm no downstream call occurred.

Check your threat table: a leaked runtime database credential is a residual
risk because a database setting alone doesn't authenticate a store. A denied
tool call should not reach the repository or provider.

For an incident, restrict access, preserve sanitized evidence, revoke affected
credentials/handles through the approved process, verify tenant boundaries,
and follow the repository's [security policy](../../SECURITY.md). Don't publish
undisclosed vulnerability details publicly.

## What you learned

Authentication establishes who is calling; authorization limits operations;
RLS provides an additional database control.
[Previous: architecture](../01-Architecture/README.md) |
[Next: environment setup](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->