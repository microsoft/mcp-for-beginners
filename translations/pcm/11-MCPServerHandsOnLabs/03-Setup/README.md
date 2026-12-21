# Setup environment

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Di [solution setup](../solution/README.md) na di main runbook.
Give am 45–90 minutes for di lab, no count downloads and cloud provisioning.
Read [security](../02-Security/README.md) first and make sure say you get Python, Git, and an
editor ready. Database and Azure na optional for di offline exercise.

## Wetin you go learn

- Install and set up development tools.
- Provision di Azure resources wey optional provider exercises need.
- Set up PostgreSQL and optional containers.
- Check connection before you use MCP.
- Find and fix configuration and dependency wahala.
- Understand di file structure and development workflow.

## Start offline

Install di supported CPython release from
[Python downloads](https://www.python.org/downloads/release/python-31317/).
Use Git and an editor. From di repository root for PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirm say di interpreter dey report `3.13.17`. Di offline suite dey use test-only
external dependencies with di actual MCP SDK. E no need database/cloud
credentials. We expect say dem go skip live RLS test clearly if you no get
`TEST_DATABASE_URL`; that one no mean say RLS pass.

For macOS/Linux, use di same commands with `.venv/bin/python` instead of di
Windows executable path and your shell directory/environment format.
No disable certificate verification to fix package download wahala.

## Set up real database

Use one **database wey you dedicate for testing and fit delete** PostgreSQL database wey get pgvector installed.
PostgreSQL and pgvector version availability dey different depending on provider and
installation. Use di
[database lab](../04-Database/README.md) to create di schema, seed am, and
create restricted login. Transport Layer Security (TLS) dey protect network
traffic between di app and database service.

Copy `.env.example` go `.env` as your own configuration reference. Python
no dey load this file by itself. Supply values through di shell or your
host environment/secret method. `.env` Git dey ignore am and e no dey inside
di container build context. Environment variable na named value wey process receive; data source name
na data source name (DSN) na connection string wey identify di
database and login.

Set `DATABASE_URL` to di restricted runtime login DSN, and set
`ALLOWED_STORES=seattle` inside trusted process configuration. No put passwords
for command history or tracked file. For VS Code, use di prompt-based
configuration for [lab 09](../09-VS-Code/README.md).

## Add Microsoft Foundry only when you need am

Di sales/schema/health tools no need embedding deployment. Search and
ingestion need am. Use di provisioning process wey your organization approve:

1. Choose di Azure subscription, region, resource group, and budget wey you intend to use.
1. Provision Azure OpenAI resource for Microsoft Foundry and deploy an
   embedding model wey support di sample 1536 dimensions wey e request.
1. Give di runtime/ingestion identity only di smallest permission e need, like
   `Cognitive Services OpenAI User`scoped to that resource.
1. Set `AZURE_OPENAI_ENDPOINT` to di resource endpoint and
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` to **your deployment name**.
1. Sign in locally with your approved Azure CLI identity, or use managed
   identity for an approved Azure environment.

Di resource endpoint no be Foundry project URL. No guess di model
deployment name, availability, token limits, or cost from one example.
Follow [di current embeddings guide](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Cloud provisioning and calls wey cost money na optional exercises; dem no dey part of
di default test command.

## Optional container workflow

Use [di Dockerfile wey dem provide](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) as local stdio
packaging exercise. Read [deployment constraints](../10-Deployment/README.md)
before you run am. You no need install Docker, enable virtualization, or deploy
cloud infrastructure to use di offline path.

## Find and fix wahala one layer at a time

| Wetin you notice | Wetin to check |
| --- | --- |
| SDK import error | Confirm di interpreter wey you select and `mcp==2.3.0` for that environment. |
| Environment variable dey miss | Supply trusted `DATABASE_URL` and `ALLOWED_STORES`; no add defaults wey allow too much. |
| Database access no work | Check password, TLS, network route, role membership, schema, and pgvector installation one by one. |
| Report empty | Check synthetic seed data, dates, and authorized store. No disable RLS. |
| Provider 401/403 | Check di provider token audience separately, and identity role wey scope to di resource. |
| Provider 404 | Check di resource endpoint and di actual deployment name. |
| Vector dimension error | Make schema, ingestion, query vectors, and deployment configuration match. Ingest di data again if model change. |
| Host dey use old protocol | Update di host or use official client; no change this sample back to handshake. |

## Exercise

Run di offline path for fresh virtual environment. Record di interpreter,
SDK version, command result, and explicit skips. Then decide whether to
provision external services; keep those results separate from offline evidence.

Check your result: pytest suppose finish without failures. If you no get
`TEST_DATABASE_URL`, dem go skip di live database test; that skip no prove
say PostgreSQL isolation dey work.

## Wetin you don learn

Good setup start with local check wey you fit repeat, no be cloud deployment.
[Previous: security](../02-Security/README.md) |
[Next: database design](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->