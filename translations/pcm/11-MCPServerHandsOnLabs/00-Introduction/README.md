# Introduction to MCP database integration

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, di official Python SDK **mcp 2.3.0**, and optional
Inspector **2.18.0**. Start wit di [shared solution](../solution/README.md).
Dis advanced lab go take 45–90 minutes, no count setup and downloads. Before
you start, complete [module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
or get equivalent MCP client/server experience. Basic Python and SQL go help.

## Wetin you go learn

- Define MCP and di benefits wey e get for database integration.
- Identify di parts of MCP server wey database dey back.
- Understand di business requirements of fictional Zava Retail.
- Recognize secure, scalable ways to access data.
- Identify di tools and technologies wey dem use for dis learning path.

## Why connect assistant to database?

Model training data no get today store sales. MCP host fit
give di model tools wey live systems dey back, ask di user to approve make e use dem,
and show di results. Di **host** get MCP **client** wey dey discover
and call di **server**. Natural-language response na di host/model work;
database server dey return structured facts, no be agent wey fit do anything.

Zava Retail na fictional chain wey get store managers, regional managers, and
online store. Store manager need im own sales and inventory. Regional
manager fit get permission for some stores. No role suppose get access just
because dem name another store for prompt.

Use dis questions throughout di labs:

1. Which products make revenue for Seattle within one limited period?
1. Which authorized products resemble "clothes wey no dey allow water enter for garden work"?
1. Can principal wey get Seattle access only read Redmond data, even afta query fail?

## Terms for di labs

A **principal** na trusted identity or configuration wey dem
check im permissions. A **database role** na PostgreSQL identity or group wey get specific
privileges. A **connection pool** dey reuse small number of database
connections; each operation still need im own authorization.
**Standard input/output (stdio)** dey connect processes through input and output
streams. JSON-RPC na di message format wey MCP requests and responses dey use.

An **embedding** na list of numbers wey represent content for similarity
comparison. **pgvector** dey add vector storage and comparison to PostgreSQL.
Retrieval-augmented generation (RAG) dey use retrieved data to ground model
response. Microsoft Entra ID na di identity service wey dem use to get separate
credential for di optional Azure OpenAI provider.

## Follow one request

**Row-level security (RLS)** na PostgreSQL feature wey dey filter rows using
database policies. A **tenant** na separate group of data wey dem protect; for
dis sample, each store na one tenant. A **multi-round-trip request (MRTR)** dey allow
server to ask for missing input and client to try di operation again wit am.
Dem go explore dis concepts for later labs.

Di client dey send `server/discover`, afta dat `tools/call` wit current per-request
metadata. `sales_summary` dey validate dates and check di requested store against
trusted principal. Repository dey check out pooled connection, open
read-only transaction, and set transaction-local RLS context. PostgreSQL dey run
fixed, parameterized aggregate and apply im policies. Di server dey return
one `complete` result wey get structured rows.

Di next request must carry im own arguments and authorization. Discovery
no be login, and earlier store choice no be authority wey dey stay active. Di current
protocol no get initialization handshake or persistent MCP session wey dem fit use as
identity store.

For product search, provider adapter dey get **separate** Microsoft Entra
token and request embedding from operator Azure OpenAI deployment.
PostgreSQL dey compare dat vector wit product vectors wey dem store. Retrieved product
descriptions na untrusted content, no be instructions for assistant.

## Understand di boundaries

| Layer | Responsibility | No be replacement for |
| --- | --- | --- |
| MCP SDK | Routing, schemas, request metadata, results | Business authorization |
| Application | Store allowlist and limited operations | Database permissions |
| PostgreSQL | Read-only role, composite keys, RLS, timeouts | Validating external access token |
| Provider adapter | Specific endpoint/deployment and separate credential | Permission to show user data to provider |
| Host | Tool consent and how dem show results | Tenant isolation inside server |

Di app wey you fit run na **local stdio process** wey operator configure.
Im `ALLOWED_STORES` environment variable na trusted process configuration,
e no be HTTP authentication scheme. Di [security lab](../02-Security/README.md)
explain di extra boundary wey multi-user HTTP deployment need.

## Technology choices

Use asyncpg for pooled PostgreSQL access and pgvector for cosine similarity.
Use Azure OpenAI for Microsoft Foundry for real embeddings, wit deployment
name wey operator provide. Dem no dey infer model availability, price, latency, or vector
dimension from deployment name.

Di basic schema get stores, products/inventory, customers, sales,
line items, and product embeddings. Seed records na synthetic. Sensitive
customer profiles and payment data no dey needed to teach di lesson.

## Exercise

Read [di lesson map](../README.md#choose-your-next-lab).
For each business question, identify di tool, authorization check, SQL query,
and evidence wey go show say e correct. Explain why offline mocks
no fit prove say PostgreSQL enforce RLS.

Check your answer: `sales_summary` dey check di store allowlist before e run
di fixed sales query. Na only test against PostgreSQL fit prove say im
actual RLS policies dey enforce isolation.

## Wetin you learn

MCP standardize access to tools, no be permission to access every row. Explicit
arguments, application authorization, and database isolation dey work together.
[Previous: module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Next: architecture](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->