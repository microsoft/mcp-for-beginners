# Retail database and retrieval solution

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use **CPython 3.13.17**, **mcp 2.3.0**, and optional **Inspector 2.18.0**.
Na dis be di shared app wey you fit run for
[all 13 module 11 labs](../README.md). Start wit di
[introduction](../00-Introduction/README.md), den use dis guide for setup.
Di labs go take 45–90 minutes each, no include setup, downloads, and provisioning.

## Wetin you go build

Di app dey provide read-only health, schema, sales-summary, semantic/hybrid search,
and recommendation tools. Di server dey use di official `MCPServer` router.
Clients dey explicitly discover wit `mode="2026-07-28"`. If store selection no dey
e dey use request wey get many round trips (MRTR): di server dey ask for input and di client
go try again wit di response. Tests dey check results wey don complete and ones wey need input
for di actual stdio wire.

Production dey use PostgreSQL/pgvector and Azure OpenAI in Microsoft Foundry.
Tests dey replace only those external boundaries through constructor injection.
No production mock switch, fake vector fallback, arbitrary SQL tool,
or HTTP listener wey no get authentication dey inside.

## Run am witout external services

From repository root for PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirm say Python dey report `3.13.17`. For macOS/and Linux, use
`.venv/bin/python` and di correct shell syntax.

Test requirements include runtime requirements. All direct runtime
versions dey pinned for [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Test requirements
dey also install PostgreSQL parser to check SQL syntax. You no need cloud login,
database, Docker daemon, paid service, or desktop host.

If `TEST_DATABASE_URL` no dey, e go show one clear live-database skip. One
successful offline run no get failed tests; di skip no dey verify RLS.
Di offline fakes na test-only code wey dey inside `tests/fakes.py` and
`tests/stdio_server.py`; no run dem as your production server.

## Set up di real app

Check [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). You fit copy am locally if e help, but note say
Python no dey load am `.env` automatically. Put di values through your shell
or host. No ever commit connection strings or tokens wey don get values.

| Setting | Meaning |
| --- | --- |
| `DATABASE_URL` | Restricted PostgreSQL DSN wey asyncpg fit use, protected wit password; e no be provisioning/superuser login |
| `ALLOWED_STORES` | Store IDs wey trusted local operator select, separated wit comma, for example `seattle` |
| `AZURE_OPENAI_ENDPOINT` | E no compulsory until search/ingestion: HTTPS resource endpoint wey no get project path |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Name of your actual compatible embedding deployment |
| `EMBEDDING_DIMENSIONS` | `1536`, wey match schema and adapter |
| `INGEST_DATABASE_URL` | Ingestion DSN na only for operator; no ever give am to MCP host |
| `TEST_DATABASE_URL` | Opt-in disposable database wey get seed data, using restricted runtime login |

Dis na **local stdio trust boundary**. No accept am `ALLOWED_STORES` from
tool callers, client metadata, or HTTP headers wey nobody verify. For remote/wey get many users
serving, finish [di extra authorization design](../02-Security/README.md)
bifor you expose any listener.

## Prepare PostgreSQL

Use new dedicated disposable database wey get pgvector available and correct
password/TLS/network configuration. As di provisioning operator, apply
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) once, den [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Follow [di database lab](../04-Database/README.md) for di role/password steps.

Di schema dey create role wey fit only do SELECT `mcp_reader` and e dey force RLS for all tenant
tables. Give di app another non-owner login wey inherit dis role. No ever
give am superuser, `BYPASSRLS`, permission to write, or permission to create any schema.
When e start, e dey reject roles wey clearly fit bypass; database grants/and ownership still need
operator review and live verification.

Di seed data na synthetic and e get known totals: revenue from rain jackets for Seattle na
`"160.00"` for two units; revenue from garden gloves for Redmond na `"36.00"` for three.
Seed script no dey invent any embeddings.

## Run am wit real dependencies

Wit `DATABASE_URL` and `ALLOWED_STORES=seattle` provided, run:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Enter di full runtime DSN for di masked prompt, for example
`postgresql://zava_app:<password>@<host>:5432/zava_lab` using your actual
password and host. Percent-encode special characters for di password as
PostgreSQL connection URIs require. No paste credentials inside tracked
file or issue.
Di process and im children fit read di resulting environment variable;
use trusted terminal and clear am wen you don finish wit
`Remove-Item Env:DATABASE_URL`.

Di client dey use Python for dis environment to launch `server.py`, explicitly
discover, and request Seattle sales report. Di host command for di
server itself na `python server.py` using dis virtual environment.
E dey wait for MCP stdio input; e no be browser URL.

Na only search and ingestion need Foundry configuration. Use
[di search lab](../07-Semantic-Search/README.md) to give di separate provider
identity access, generate real vectors wit `python ingest.py`, and compare
semantic/hybrid/recommendation results. If model change, you need compatible
re-ingestion, no mix vector spaces.

## Check real PostgreSQL isolation

Set `TEST_DATABASE_URL` to restricted runtime login for di database wey don already get seed data
dedicated. Den run from `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

First set `DATABASE_URL` using di masked prompt above. Di live test need
permission to access both seeded stores, so use di restricted database login
from lab 04, no use provisioning login. Clear both environment variables wen
you don finish di live exercises.

Di test no dey provision/drop databases, create roles, or deploy anything.
E dey check real RLS denial without context, both stores on connection wey dem reuse,
concurrent operations, rollback cleanup, and denied writes. If DSN no dey,
pytest go skip these checks; mocks no prove say real RLS dey work.

## Wetin you don learn

One complete app fit teach protocol routing, safe database access, retrieval,
and operational boundaries, without repeating incomplete snippets.
Go back to di [lesson map](../README.md) or start di
[introduction](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->