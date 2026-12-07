# Environment setup

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
The [solution setup](../solution/README.md) is the authoritative runbook.
Allow 45–90 minutes for the lab, excluding downloads and cloud provisioning.
Read [security](../02-Security/README.md) first and have Python, Git, and an
editor available. A database and Azure are optional for the offline exercise.

## Learning objectives

- Install and configure development tools.
- Provision the Azure resources needed for optional provider exercises.
- Set up PostgreSQL and optional containers.
- Validate connectivity before using MCP.
- Troubleshoot configuration and dependency failures.
- Understand the file structure and development workflow.

## Start offline

Install the supported CPython release from
[Python downloads](https://www.python.org/downloads/release/python-31317/).
Use Git and an editor. From the repository root in PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirm that the interpreter reports `3.13.17`. The offline suite uses test-only
external dependencies with the actual MCP SDK. It doesn't need database/cloud
credentials. An explicitly skipped live RLS test is expected without
`TEST_DATABASE_URL`; it isn't an RLS pass.

On macOS/Linux, use the same commands with `.venv/bin/python` instead of the
Windows executable path and your shell's directory/environment syntax.
Don't disable certificate verification to repair a package download.

## Configure a real database

Use a **dedicated disposable** PostgreSQL database with pgvector installed.
PostgreSQL and pgvector version availability varies by provider and
installation. Use the
[database lab](../04-Database/README.md) to create the schema, seed it, and
create a restricted login. Transport Layer Security (TLS) protects network
traffic between the app and a database service.

Copy `.env.example` to `.env` for your own configuration reference. Python
doesn't automatically load this file. Supply values through the shell or your
host's environment/secret mechanism. `.env` is ignored by Git and excluded from
the container build context. An environment variable is a named value supplied
to a process; a data source name (DSN) is a connection string identifying the
database and login.

Set `DATABASE_URL` to the restricted runtime login's DSN, and set
`ALLOWED_STORES=seattle` in trusted process configuration. Don't put passwords
in command history or in a tracked file. In VS Code, use the prompt-based
configuration in [lab 09](../09-VS-Code/README.md).

## Add Microsoft Foundry only when needed

The sales/schema/health tools don't need an embedding deployment. Search and
ingestion do. Using your organization's approved provisioning process:

1. Select the intended Azure subscription, region, resource group, and budget.
1. Provision an Azure OpenAI resource in Microsoft Foundry and deploy an
   embedding model that supports the sample's requested 1536 dimensions.
1. Grant the runtime/ingestion identity the least privilege needed, such as
   `Cognitive Services OpenAI User`, scoped to that resource.
1. Set `AZURE_OPENAI_ENDPOINT` to the resource endpoint and
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` to **your deployment name**.
1. Sign in locally with your approved Azure CLI identity, or use managed
   identity in an approved Azure environment.

The resource endpoint isn't a Foundry project URL. Don't guess a model
deployment's name, availability, token limits, or cost from an example.
Follow [the current embeddings guide](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Cloud provisioning and billable calls are optional exercises, not part of
the default test command.

## Optional container workflow

Use [the provided Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) as a local stdio
packaging exercise. Read [deployment constraints](../10-Deployment/README.md)
before running it. Installing Docker, enabling virtualization, or deploying
cloud infrastructure isn't necessary for the offline path.

## Troubleshoot one layer at a time

| Symptom | Check |
| --- | --- |
| SDK import error | Confirm the selected interpreter and `mcp==2.3.0` in that environment. |
| Missing environment variable | Supply trusted `DATABASE_URL` and `ALLOWED_STORES`; don't add permissive defaults. |
| Database access fails | Verify password, TLS, network route, role membership, schema, and pgvector installation independently. |
| Empty report | Verify synthetic seed data, dates, and authorized store. Don't disable RLS. |
| Provider 401/403 | Check the separate provider token audience and identity's resource-scoped role. |
| Provider 404 | Check resource endpoint and actual deployment name. |
| Vector dimension error | Match schema, ingestion, query vectors, and deployment configuration. Re-ingest after a model change. |
| Host uses an old protocol | Update the host or use the official client; don't switch this sample back to a handshake. |

## Exercise

Run the offline path in a fresh virtual environment. Record the interpreter,
SDK version, command outcome, and explicit skips. Then choose whether to
provision external services; keep those results separate from offline evidence.

Check your result: pytest should finish without failures. Without
`TEST_DATABASE_URL`, the live database test is skipped; that skip isn't proof
that PostgreSQL isolation works.

## What you learned

A useful setup starts with a reproducible local check, not a cloud deployment.
[Previous: security](../02-Security/README.md) |
[Next: database design](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->