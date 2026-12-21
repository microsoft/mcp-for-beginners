# Core architecture concepts

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Dis na architecture lesson for di [shared app](../solution/README.md),
e no be second standalone server.
Make you allow 45–90 minutes, no include setup and downloads. Read di
[introduction](../00-Introduction/README.md) first; di offline exercise
still need di [solution setup](../solution/README.md#run-without-external-services).

## Learning objectives

- Analyze di protocol, business, data, and infrastructure layers.
- Explain wetin each component dey responsible for.
- Design relational schema wey fit handle many tenants.
- Implement pooling and how resources dey live and finish.
- Use error handling and logging patterns.
- Check di trade-offs for di architecture.

## Follow di dependency graph

| File | Responsibility | Wetin to read am for |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tools, principal checks, MRTR | Request boundaries |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Settings, repository and embedder protocols, real adapters | Resource lifetime and SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Retail tables, keys, RLS and indexes | Data integrity |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Official client, clear discovery and calls | Host-side protocol flow |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Embedding ingestion wey na operators only fit do | Separate read and write authority |

`create_server(repository, embedder, principal)` dey join official SDK with
external dependencies wey dem inject. Production dey build real adapters for
`dependencies`; tests dey build fake ones for test package. No production
environment variable dey wey fit turn off security or change di database to fake data.

Di production lifespan dey open one pool and HTTP client once, then close dem during
shutdown. Each database operation dey get its own connection and transaction.
Make you no keep checked-out connection, store selection, or bearer token for
process-global "current user" object.

## Separate transport lifetime from authority

MCP 2026-07-28 requests dey complete on dia own. Reuse HTTP connection or stdio
pipe no dey authenticate new operation. Di principal for di local process dey
fixed by di trusted operator, while each tool call dey provide its store and
query parameters.

For remote multi-user operation, derive principal from token wey dem validate for
**each HTTP request**, then use dat request-scoped principal for di same service
boundary. No make am `ALLOWED_STORES` something wey client fit control or use forwarded header
as identity without protected, authenticated gateway contract.

No need cross-call application handle for dis bounded queries. If you
add pagination or report job, make di handle clear, opaque, short-lived,
revocable, and tied to di authenticated caller, tenant, operation, and
normalized arguments. Check authorization again for every lookup. Handle no be bearer
credential or permission to change store.

## Design di database layer

Every table wey tenant own dey include `store_id`. Composite foreign keys dey stop
line item for one store from pointing to product or sale for another store.
Queries dey include clear store predicate **and** use RLS as extra protection.

`PostgresRepository.connection` dey open `transaction(readonly=True)` and dey call
`set_config('app.store_id', $1, true)`. Di final `true` dey make context
stay inside di transaction. Commit, rollback, and cancellation must all release di
connection without leaving di next caller's store attached.

Di runtime role no be table owner, superuser, or `BYPASSRLS` role. E only get
SELECT privileges. Di pool dey limit concurrent connections to five and
enforce command timeout of ten seconds/statement timeout. Na sample limits be dis,
no be advice wey fit everybody.

## Choose useful errors and telemetry

Expected input, authorization, and dependency failures dey turn to tool errors,
no be successful reports wey empty. Database/provider details go stay for operator
diagnostics only as failure types wey dem don clean. Tool names and time wey e take
na safe operational labels; raw prompts, SQL values, tokens, and customer rows
no dey safe.

Di report tool dey write sanitized row count to stderr through Python
`logging` module. E no dey send MCP log notifications: protocol logging
(`logging/setLevel`, `notifications/message`) don become deprecated for 2026-07-28, so
di sample no depend on di SDK helper for deprecated logs. Request wey
provide di `io.modelcontextprotocol/logLevel` metadata key still no go receive any
protocol log notification. Operator logs dey stay for stderr so stdout go remain MCP
JSON-RPC.

## Exercise

Run [di offline suite](../solution/README.md#run-without-external-services).
Follow one successful report and one database failure through di source and
tests. Then draw your own layer boundary for remote, token-authenticated
principal without changing di repository interface.

Compare shared-schema RLS design with separate databases for each tenant. Discuss
connection count, migrations, backup recovery, operator mistakes, and blast
radius. Explain why forcing index scans or making pool bigger without measurements
fit make performance worse.

Check your answer: store setting wey belong to one transaction dey end with di transaction,
while di pool fit reuse di connection. Separate database for each tenant dey provide
different isolation boundary, but e add provisioning and migration work.

## Wetin you learn

Share infrastructure, no be user authority wey nobody declare.
[Previous: introduction](../00-Introduction/README.md) |
[Next: security and multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->