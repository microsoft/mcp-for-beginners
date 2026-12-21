# Design database and schema

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
SQL for dis lesson na to set up database, e no be MCP server by itself.
Make 45–90 minutes, no include installation and provisioning. Finish
[setup](../03-Setup/README.md); di live exercise still need
one disposable PostgreSQL installation, pgvector, `psql`, and one provisioning role.

## Wetin you go learn

- Design one retail schema wey support many tenants.
- Use PostgreSQL with pgvector.
- Set up RLS to isolate data.
- Generate synthetic test data.
- Make retail queries better based on measured plans.
- Set up and verify backup/and recovery procedures.

## Create one retail model wey make sense

Read [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) from beginning reach end before you apply am.
E dey create six tables wey get tenant keys:

| Table | Wetin e do | Important connection |
| --- | --- | --- |
| `stores` | Tenant register | `store_id` primary key |
| `products` | Catalog, price and inventory | `(store_id, product_id)` |
| `customers` | Synthetic customer records | `(store_id, customer_id)` |
| `sales` | Customer purchases wey get dates | Composite customer foreign key |
| `sale_items` | Product quantity and price for time of sale | Composite sale and product foreign keys |
| `product_embeddings` | Search vectors | Composite product foreign key |

Price for time of sale belong to the line item, so later changes to catalog price no go
rewrite old revenue records. Numeric constraints no allow negative prices and
inventory, or sale quantities wey no pass zero. Composite keys stop cross-store
references, even when stores use the same numeric product/and customer IDs.

All six tables enable and force RLS. The SELECT policy compare `store_id`
with one transaction-local setting and no return any rows if that setting dey
missing/or empty. The `mcp_reader` role get SELECT permission only.

## Set up one disposable lab database

Use one isolated PostgreSQL installation wey get pgvector available and one
password-protected loopback listener or approved private service. No enable
trust authentication, expose one shared host, or use production database again.

As operator, create one **new empty database just for dis purpose** using your approved
database tools. For example, if PostgreSQL `createdb` and `psql` tools
dey installed, first choose the host and provisioning user wey you intend to use through
protected libpq configuration. The provisioning identity need permission to
create the database, roles and extension. For shared cluster, first check say
the role names `mcp_reader` and `mcp_ingest` no dey already in use: roles dey
across the whole cluster.

Run these commands from `solution`. Use password prompt or protected
credential file instead of putting password inside command:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` normally no dey print anything if e succeed; every `psql` command end with
`COMMIT`. Stop if any command fail. The files create objects; dem no dey drop
existing databases or overwrite earlier lab without telling you. The seed need one
provisioning superuser because forced RLS apply to ordinary owners.

For that dedicated cluster, set up one non-owner login wey inherit
`mcp_reader`. Use interactive password prompt, no use SQL password wey you commit:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

For psql, run `\password zava_app`, then give am CONNECT permission for the dedicated lab
database as your database access policy require. Keep the provisioning role
and ingestion role separate from `zava_app`. Check say runtime login no fit
create objects inside `public` or `retail`; revoke public schema creation permissions
if your cluster defaults still give dem.

For the embedding stage, create one **different** login wey inherit `mcp_ingest`
and set im password interactively:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

The schema give this group read access plus INSERT/UPDATE for embeddings only,
with store-scoped write policies. E no give write access to sales/or customers, and no give
membership to the runtime login. Use this login only for `INGEST_DATABASE_URL`.

The seed file get two stores, three products, synthetic customers, and
sales with known totals. E get **no fake embeddings**. Run am as
the dedicated provisioning superuser; forced RLS no be reason to
give write permissions to the runtime role.

## Check say isolation really dey work

Set up `TEST_DATABASE_URL` with the restricted runtime login and run the
[live RLS test](../solution/README.md#verify-real-postgresql-isolation).
E check missing context, both stores on one-connection pool, concurrent
requests, rollback cleanup, and denied writes.

Offline transaction mocks no prove RLS. PostgreSQL parser no prove
say pgvector extension dey there or role grants and policies dey work. Run the
live test against your own database to check those things.

## Understand vector storage and indexes

The sample use `vector(1536)`, cosine distance, and HNSW index. Dis na
schema choice wey we state clearly, no be claim about wetin every model dey return. Ingestion and
query embeddings must use the same deployment/model configuration and dimension.
Check [semantic search](../07-Semantic-Search/README.md) before you generate vectors.
Cosine distance compare vector directions. Hierarchical Navigable Small World
(HNSW) na index wey dey find nearby vectors efficiently.

The sales query wey get limit use `(store_id, sold_on)` index. Product descriptions
get Generalized Inverted Index (GIN) for full-text search. The simple
combined hybrid-ranking query fit no
use either text or/vector index well; keep exact ranking for small labs,
then test candidate retrieval/fusion and tenant-selective plans with real data.

Use `EXPLAIN (ANALYZE, BUFFERS)` for representative read-only queries inside test
database. Compare plans and results before and/after indexing. No force
`enable_seqscan=off`, set privileged server settings on ordinary pool
connections, or claim throughput figures without measurements.

## Backup and recovery exercise

Use approved `pg_dump`, back up only your dedicated lab database in custom
format. Restore am into one **different empty disposable database** with `pg_restore`
and stop if errors happen. Roles dey at cluster level; recreate the restricted
role membership carefully and check grants after restore.

Check row counts, known revenue totals, vector dimensions, RLS denial without
context, and results for authorized stores against the restored database. File
wey dey on disk no mean say recovery test succeed. Protect backup files as
sensitive data and follow your organization retention policy.

Check wetin you understand: the runtime login no suppose own the tables or bypass
RLS. The seed include Seattle revenue of `"160.00"` for two rain jackets;
the live test check am against the real database.

## Wetin you don learn

Schema integrity, least privilege, RLS, and transaction scope dey support each
other. [Previous: setup](../03-Setup/README.md) |
[Next: server implementation](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->