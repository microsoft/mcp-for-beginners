# Retail database and retrieval solution

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use **CPython 3.13.17**, **mcp 2.3.0**, and optional **Inspector 2.17.0**.
This is the shared runnable app for
[all 13 module 11 labs](../README.md). Begin with the
[introduction](../00-Introduction/README.md), then use this guide for setup.
The labs take 45–90 minutes each, excluding setup, downloads, and provisioning.

## What you'll build

The app exposes read-only health, schema, sales-summary, semantic/hybrid search,
and recommendation tools. The server uses the official `MCPServer` router.
Clients explicitly discover with `mode="2026-07-28"`. A missing store selection
uses a multi-round-trip request (MRTR): the server asks for input and the client
retries with the response. Tests inspect completed and input-required results
on the actual stdio wire.

Production uses PostgreSQL/pgvector and Azure OpenAI in Microsoft Foundry.
Tests replace only those external boundaries through constructor injection.
There is no production mock switch, fake vector fallback, arbitrary SQL tool,
or unauthenticated HTTP listener.

## Run without external services

From the repository root in PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirm Python reports `3.13.17`. On macOS/Linux, substitute
`.venv/bin/python` and the corresponding shell syntax.

The test requirements include the runtime requirements. All direct runtime
versions are pinned in [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Test requirements
also install a PostgreSQL parser for SQL syntax checks. No cloud login,
database, Docker daemon, paid service, or desktop host is required.

An absent `TEST_DATABASE_URL` produces one explicit live-database skip. A
successful offline run has no failed tests; the skip doesn't verify RLS.
The offline fakes are test-only code in `tests/fakes.py` and
`tests/stdio_server.py`; don't launch those as your production server.

## Configure the real app

Review [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Copy it locally if useful, but note that
Python doesn't load `.env` automatically. Supply the values through your shell
or host. Never commit populated connection strings or tokens.

| Setting | Meaning |
| --- | --- |
| `DATABASE_URL` | Restricted, password-protected asyncpg PostgreSQL DSN; not a provisioning/superuser login |
| `ALLOWED_STORES` | Comma-separated store IDs selected by the trusted local operator, for example `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Optional until search/ingestion: HTTPS resource endpoint without a project path |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Your actual compatible embedding deployment's name |
| `EMBEDDING_DIMENSIONS` | `1536`, matching schema and adapter |
| `INGEST_DATABASE_URL` | Operator-only ingestion DSN; never supplied to an MCP host |
| `TEST_DATABASE_URL` | Opt-in seeded disposable database using the restricted runtime login |

This is a **local stdio trust boundary**. Do not accept `ALLOWED_STORES` from
tool callers, client metadata, or unverified HTTP headers. For remote/multi-user
serving, complete [the additional authorization design](../02-Security/README.md)
before exposing a listener.

## Provision PostgreSQL

Use a new dedicated disposable database with pgvector available and appropriate
password/TLS/network configuration. As the provisioning operator, apply
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) once, then [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Follow [the database lab](../04-Database/README.md) for role/password steps.

The schema creates a SELECT-only `mcp_reader` role and forces RLS on all tenant
tables. Give the app a separate non-owner login inheriting this role. Never
grant it superuser, `BYPASSRLS`, write permissions, or arbitrary schema creation.
Startup refuses obvious bypass roles; database grants/ownership still need
operator review and live verification.

Seed data is synthetic and has known totals: Seattle rain-jacket revenue is
`"160.00"` for two units; Redmond garden-glove revenue is `"36.00"` for three.
No embeddings are invented in the seed script.

## Run against real dependencies

With `DATABASE_URL` and `ALLOWED_STORES=seattle` supplied, run:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Enter the full runtime DSN at the masked prompt, for example
`postgresql://zava_app:<password>@<host>:5432/zava_lab` using your actual
password and host. Percent-encode reserved characters in the password as
required by PostgreSQL connection URIs. Don't paste credentials into a tracked
file or issue.
The resulting environment variable is readable by this process and its
children; use a trusted terminal and clear it when finished with
`Remove-Item Env:DATABASE_URL`.

The client uses this environment's Python to launch `server.py`, explicitly
discovers, and requests the Seattle sales report. The host command for the
server itself is `python server.py` using this virtual environment.
It waits for MCP stdio input; it isn't a browser URL.

Only search and ingestion require Foundry configuration. Use
[the search lab](../07-Semantic-Search/README.md) to grant the separate provider
identity access, generate real vectors with `python ingest.py`, and compare
semantic/hybrid/recommendation results. A model change requires compatible
re-ingestion rather than mixing vector spaces.

## Verify real PostgreSQL isolation

Set `TEST_DATABASE_URL` to the restricted runtime login for the already-seeded
dedicated database. Then run from `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

First set `DATABASE_URL` using the masked prompt above. The live test needs
permission to access both seeded stores, so use the restricted database login
from lab 04, not a provisioning login. Clear both environment variables when
you've finished the live exercises.

The test doesn't provision/drop databases, create roles, or deploy anything.
It checks real RLS denial without context, both stores on a reused connection,
concurrent operations, rollback cleanup, and denied writes. Without the DSN,
pytest skips these checks; mocks don't establish real RLS behavior.

## What you learned

One coherent app can teach protocol routing, safe database access, retrieval,
and operational boundaries without duplicating incomplete snippets.
Return to the [lesson map](../README.md) or start the
[introduction](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->