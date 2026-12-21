# Sikuriti and multi-tenancy

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Read di current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
together wit di [runnable app](../solution/README.md).
Take 45–90 minutes, no count setup and downloads. Read di
[architecture lab](../01-Architecture/README.md) first; di live isolation
check still need di dedicated database from [lab 04](../04-Database/README.md).

## Wetin you go learn

- Implement and verify RLS to isolate data for different tenants.
- Design authentication and authorization wit Microsoft Entra ID.
- Set up audit logging wit di correct data protection.
- Use defense in depth across di application and database.
- Check say controls dey work through systematic tests.
- Monitor security events and set procedure for how to respond.

## Set di trust boundary

Di app wey dem provide na **stdio-only**. Na im trusted local operator dey provide
`DATABASE_URL` and `ALLOWED_STORES`. Tool arguments, elicitation responses,
client metadata, and product text wey dem retrieve no get trust. None of dem fit add store
to di principal allowlist. Use separate process and restricted database
credential for each local security boundary.

`Principal.authorize` dey run for every tool operation before database/provider
access. MRTR only get store choice wey dey miss; e no dey give access.
Di caller fit send any elicitation response, so authorization dey run
again after selection. No previous tool call, discovery response, connection,
or opaque continuation state be proof of identity.

## Add database controls layer by layer

Check [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) and
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Use runtime login wey no be owner or superuser, and wey get inheritance from `mcp_reader`,
   has no `BYPASSRLS`, and no write or schema-creation privilege.
1. Turn on and force RLS for every tenant-owned table, embeddings
   and line items join. Composite foreign keys include tenant key.
1. Use SELECT policies wey go fail closed if di/store setting dey empty.
1. Start read-only transaction before you set context wit
   `set_config('app.store_id', $1, true)`.
1. Bind every query value. Make named operations available, no caller SQL or any
   table/column identifiers.
1. Put limits on date range, result count, pool size, and execution time.

Custom PostgreSQL setting **no be authentication method**. Anybody wey get hold
of di database login fit set am. Di application gats keep its
database credential secret, reject stores wey no get authorization, and no provide any
SQL route. To get stronger protection if person don compromise di application, use
separate tenant credentials,/databases, or identity mapping wey database enforce.

`FORCE ROW LEVEL SECURITY` no dey limit superusers or `BYPASSRLS` roles.
Provisioning and ingestion use separate operator authority. No ever put those
credentials for di MCP host configuration. Di sample dey read only synthetic customer
names; if you add PII, first review data classification and retention.

## Design authorization boundary for remote HTTP

Di local principal no dey enough for Azure Container Apps or shared HTTP
server. OAuth dey pass access wit tokens; an **issuer** dey create token and di
token **audience** dey show who suppose receive am. Proof Key for Code
Exchange (PKCE) dey connect authorization code to di client wey request am.
Cross-site request forgery (CSRF) dey trick browser to make request wey person no want;
server-side request forgery (SSRF) dey trick server to fetch
place wey e no suppose go. DNS rebinding dey change name-resolution results to redirect
request go address wey no be di intended one. Transport Layer Security (TLS) dey protect
network traffic. Complete these controls before you expose endpoint:

| Area | Design wey dem require |
| --- | --- |
| Protected-resource discovery | Publish RFC 9728 metadata and useful `WWW-Authenticate` challenge; clients dey discover trusted authorization-server metadata through RFC 8414 or OpenID Connect discovery. |
| Authorization code flow | Use OAuth 2.1, PKCE wit S256, exact redirect URI matching, CSRF protection, and short-lived state wey dem fit use once only. |
| Resource indicators | Put RFC 8707 `resource` inside both authorization and token requests, to identify canonical MCP server URI. |
| Token verification | For every request, check signature/algorithm, trusted issuer, MCP-server audience, expiry,/not-before, and scopes for di operation; connect verified identity to stores on di server side. |
| Issuer response validation | Record di validated expected issuer together wit di PKCE request. Compare any issuer wey dey present `iss` exactly, even for error responses, before you send code to token endpoint. Reject missing `iss` if metadata dey advertise am `authorization_response_iss_parameter_supported=true`; if metadata no advertise am and e no dey present, di specification allow you to continue. No normalize issuer string. |
| Client registration | Prefer Client ID Metadata Documents (CIMD) or pre-registration, as supported. Dynamic Client Registration don deprecate, e no be di new sample default. Treat metadata wey dem fetch as untrusted and protect against SSRF and DNS rebinding. |
| Downstream credentials | No ever pass di client MCP access token to PostgreSQL or Foundry. Get separate downstream token wey get correct scope/credential. |
| Network boundary | Use TLS, check Host and Origin against clear allowlists, reject invalid origins, protect DNS resolution, and keep local listeners on loopback. Missing Origin no be authentication. |
| Consent and scope | Request only di least privilege and increase am only for di current operation. Proxy need each client user consent before authorization by another party. |

Use di SDK current stateless Streamable HTTP support and current-protocol
clients. Raw HTTP requests need matching routing headers (`Mcp-Method`,
and `Mcp-Name` for named operations), version metadata, and Authorization for
every request. No bring back handshake, session ID, old SSE endpoint,
or persistent `logging/setLevel` setting.

Dis lesson dey explain remote boundary; di app no include token
verifier or cloud endpoint. Test how authorization server, gateway, and Entra
work together in real deployment, including tests for things wey suppose fail.

## Audit and check

Keep operator audit events for authorization denials, tool outcome, duration,
and correlation identifier wey no reveal sensitive info. Limit who fit access am and how long to keep am.
No log bearer tokens, connection strings, complete arguments, product
embeddings, or customer data. Log message na evidence for investigation,
e no prove say PostgreSQL deny access.

Run di [offline tests](../solution/README.md#run-without-external-services)
for stores wey dem deny and MRTR cancellation. Run di
[live database test](../solution/README.md#verify-real-postgresql-isolation)
to test real RLS, pool reuse, rollback, and read-only privileges. Mocks only test di
application contract; SQL parsing tests only test syntax.

## Try am out

Create threat table wey include untrusted tool caller, compromised host, malicious
product description, leaked database credential, and operator role wey person use wrongly.
For each one, identify prevention, detection, risk wey remain, and person responsible.

For remote authorization, add negative test plans for wrong audience, expired
token, wrong issuer, issuer wey dey present but no match, `iss`Origin wey no dey trusted, store access wey dem revoke, and handle wey dem reuse across tenants. Record `iss`,
di expected HTTP
protocol failure and confirm say no downstream call happen./Check di threat table: leaked runtime database credential na risk wey remain

because database setting by itself no authenticate store. Tool call wey dem deny
no suppose reach repository or provider.
For incident, limit access, keep evidence wey don remove sensitive info, revoke affected

credentials
and handles through approved process, check tenant boundaries,/and follow di repository
security policy [. No publish](../../SECURITY.md)details of vulnerability wey dem never disclose publicly.
Wetin you don learn

## Authentication establish who dey call; authorization limit operations;

RLS provide one more database control.
Previous: architecture
[Next: environment setup](../01-Architecture/README.md) |
[.](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->