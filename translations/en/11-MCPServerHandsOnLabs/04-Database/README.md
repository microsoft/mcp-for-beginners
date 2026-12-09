# Database design and schema

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
SQL in this lesson is database setup, not an independent MCP server.
Allow 45–90 minutes, excluding installation and provisioning. Complete
[setup](../03-Setup/README.md); the live exercise additionally needs a
disposable PostgreSQL installation, pgvector, `psql`, and a provisioning role.

## Learning objectives

- Design a multi-tenant retail schema.
- Use PostgreSQL with pgvector.
- Configure RLS for data isolation.
- Generate synthetic test data.
- Optimize retail queries from measured plans.
- Implement and verify backup/recovery procedures.

## Create a coherent retail model

Read [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) from top to bottom before applying it.
It creates six tables with tenant keys:

| Table | Purpose | Important relationship |
| --- | --- | --- |
| `stores` | Tenant registry | `store_id` primary key |
| `products` | Catalog, price and inventory | `(store_id, product_id)` |
| `customers` | Synthetic customer records | `(store_id, customer_id)` |
| `sales` | Dated customer purchases | Composite customer foreign key |
| `sale_items` | Product quantity and price at sale time | Composite sale and product foreign keys |
| `product_embeddings` | Search vectors | Composite product foreign key |

Price-at-sale belongs on the line item, so later catalog price changes don't
rewrite historical revenue. Numeric constraints prevent negative prices and
inventory and nonpositive sale quantities. Composite keys prevent cross-store
references even when stores reuse the same numeric product/customer IDs.

All six tables enable and force RLS. The SELECT policy compares `store_id`
with a transaction-local setting and returns no rows if that setting is
missing/empty. The `mcp_reader` role receives SELECT only.

## Provision a disposable lab database

Use an isolated PostgreSQL installation with pgvector available and a
password-protected loopback listener or approved private service. Don't enable
trust authentication, expose a shared host, or reuse a production database.

As the operator, create a **new empty dedicated database** using your approved
database tooling. For example, with PostgreSQL's `createdb` and `psql` tools
installed, first select the intended host and provisioning user through
protected libpq configuration. The provisioning identity needs permission to
create the database, roles and extension. On a shared cluster, check first that
the role names `mcp_reader` and `mcp_ingest` aren't already in use: roles are
cluster-wide.

The following commands run from `solution`. Use a password prompt or protected
credential file rather than embedding a password in a command:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` normally prints nothing on success; each `psql` command ends with
`COMMIT`. Stop if any command fails. The files create objects; they don't drop
existing databases or silently overwrite an earlier lab. The seed requires a
provisioning superuser because forced RLS applies to ordinary owners.

In that dedicated cluster, provision a non-owner login that inherits
`mcp_reader`. Use an interactive password prompt, not a committed SQL password:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

In psql, run `\password zava_app`, then grant CONNECT on the dedicated lab
database as needed by your database access policy. Keep the provisioning role
and ingestion role separate from `zava_app`. Verify the runtime login cannot
create objects in `public` or `retail`; revoke public schema creation privileges
if your cluster's defaults still grant them.

For the embedding stage, create a **different** login inheriting `mcp_ingest`
and set its password interactively:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

The schema grants this group read access plus INSERT/UPDATE on embeddings only,
with store-scoped write policies. It doesn't grant writes to sales/customers or
membership to the runtime login. Use this login only for `INGEST_DATABASE_URL`.

The seed file contains two stores, three products, synthetic customers, and
sales with known totals. It contains **no fabricated embeddings**. Run it as
the dedicated provisioning superuser; forced RLS is intentionally not an excuse
to grant write permissions to the runtime role.

## Verify real isolation

Configure `TEST_DATABASE_URL` with the restricted runtime login and run the
[live RLS test](../solution/README.md#verify-real-postgresql-isolation).
It checks missing context, both stores on a one-connection pool, concurrent
requests, rollback cleanup, and denied writes.

Offline transaction mocks don't prove RLS. A PostgreSQL parser doesn't prove
the pgvector extension exists or that role grants and policies work. Run the
live test against your own database to check those properties.

## Understand vector storage and indexes

The sample uses `vector(1536)`, cosine distance, and an HNSW index. This is an
explicit schema choice, not a claim about every model's output. Ingestion and
query embeddings must use the same deployment/model configuration and dimension.
Review [semantic search](../07-Semantic-Search/README.md) before generating vectors.
Cosine distance compares vector directions. Hierarchical Navigable Small World
(HNSW) is an index for finding nearby vectors efficiently.

The bounded sales query has a `(store_id, sold_on)` index. Product descriptions
have a Generalized Inverted Index (GIN) for full-text search. The simple
combined hybrid-ranking query may not
use either text/vector index optimally; keep exact ranking for small labs,
then evaluate candidate retrieval/fusion and tenant-selective plans on real data.

Use `EXPLAIN (ANALYZE, BUFFERS)` on representative read-only queries in a test
database. Compare plans and results before/after indexing. Don't force
`enable_seqscan=off`, set privileged server settings on ordinary pool
connections, or claim throughput numbers without measurements.

## Backup and recovery exercise

Using approved `pg_dump`, back up only your dedicated lab database in custom
format. Restore to a **different empty disposable database** with `pg_restore`
and stop on errors. Roles are cluster-level objects; recreate the restricted
role membership deliberately and review grants after restore.

Verify row counts, known revenue totals, vector dimensions, RLS denial without
context, and authorized-store results against the restored database. A file
existing on disk isn't a successful recovery test. Protect backup files as
sensitive data and apply your organization's retention policy.

Check your understanding: the runtime login must not own the tables or bypass
RLS. The seed includes Seattle revenue of `"160.00"` for two rain jackets;
the live test verifies this against the real database.

## What you learned

Schema integrity, least privilege, RLS, and transaction scope reinforce each
other. [Previous: setup](../03-Setup/README.md) |
[Next: server implementation](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->