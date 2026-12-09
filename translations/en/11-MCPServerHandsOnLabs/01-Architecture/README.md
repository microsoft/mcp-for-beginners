# Core architecture concepts

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
This is an architecture lesson for the [shared app](../solution/README.md),
not a second standalone server.
Allow 45–90 minutes, excluding setup and downloads. Read the
[introduction](../00-Introduction/README.md) first; the offline exercise
also requires the [solution setup](../solution/README.md#run-without-external-services).

## Learning objectives

- Analyze the protocol, business, data, and infrastructure layers.
- Explain each component's responsibility.
- Design a multi-tenant relational schema.
- Implement pooling and resource lifetime management.
- Apply error handling and logging patterns.
- Evaluate architectural trade-offs.

## Follow the dependency graph

| File | Responsibility | Read it for |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tools, principal checks, MRTR | Request boundaries |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Settings, repository and embedder protocols, real adapters | Resource lifetime and SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Retail tables, keys, RLS and indexes | Data integrity |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Official client, explicit discovery and calls | Host-side protocol flow |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Operator-only embedding ingestion | Separation of read and write authority |

`create_server(repository, embedder, principal)` composes the official SDK with
injected external dependencies. Production constructs real adapters in
`dependencies`; tests construct fakes in the test package. There is no production
environment variable that disables security or swaps the database for fake data.

The production lifespan opens a pool and HTTP client once and closes them on
shutdown. Each database operation acquires its own connection and transaction.
Never keep a checked-out connection, store selection, or bearer token on a
process-global "current user" object.

## Separate transport lifetime from authority

MCP 2026-07-28 requests are self-contained. Reusing an HTTP connection or stdio
pipe doesn't authenticate a new operation. The local process's principal is
fixed by its trusted operator, while each tool call supplies its store and
query parameters.

For remote multi-user operation, derive a principal from a token validated on
**each HTTP request**, then use that request-scoped principal in the same service
boundary. Don't make `ALLOWED_STORES` client-controlled or use a forwarded header
as identity without a protected, authenticated gateway contract.

No cross-call application handle is needed for these bounded queries. If you
add pagination or a report job, make the handle explicit, opaque, short-lived,
revocable, and bound to the authenticated caller, tenant, operation, and
normalized arguments. Reauthorize every lookup. A handle isn't a bearer
credential or permission to change store.

## Design the database layer

Every tenant-owned table includes `store_id`. Composite foreign keys prevent
a line item in one store from pointing to another store's product or sale.
Queries include an explicit store predicate **and** use RLS as defense in depth.

`PostgresRepository.connection` opens `transaction(readonly=True)` and calls
`set_config('app.store_id', $1, true)`. The final `true` makes context
transaction-local. Commit, rollback, and cancellation must all release the
connection without leaving the next caller's store attached.

The runtime role isn't a table owner, superuser, or `BYPASSRLS` role. It has
SELECT privileges only. The pool bounds concurrent connections to five and
enforces a ten-second command/statement timeout. These are sample bounds,
not universal sizing advice.

## Choose useful errors and telemetry

Expected input, authorization, and dependency failures become tool errors,
not empty successful reports. Database/provider details stay in operator
diagnostics only as sanitized failure types. Tool names and elapsed time are
safe operational labels; raw prompts, SQL values, tokens, and customer rows
aren't.

The report tool writes a sanitized row count to stderr through Python's
`logging` module. It doesn't send MCP log notifications: protocol logging
(`logging/setLevel`, `notifications/message`) is deprecated in 2026-07-28, so
the sample doesn't depend on the SDK's deprecated log helper. A request that
supplies the `io.modelcontextprotocol/logLevel` metadata key still receives no
protocol log notification. Operator logs stay on stderr so stdout remains MCP
JSON-RPC.

## Exercise

Run [the offline suite](../solution/README.md#run-without-external-services).
Trace one successful report and one database failure through the source and
tests. Then draw your own layer boundary for a remote, token-authenticated
principal without changing the repository interface.

Compare a shared-schema RLS design with separate databases per tenant. Discuss
connection count, migrations, backup recovery, operator mistakes, and blast
radius. Explain why forcing index scans or growing a pool without measurements
can make performance worse.

Check your answer: a transaction-local store setting ends with the transaction,
while the pool can reuse the connection. A separate database per tenant provides
a different isolation boundary but adds provisioning and migration work.

## What you learned

Share infrastructure, not implicit user authority.
[Previous: introduction](../00-Introduction/README.md) |
[Next: security and multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->