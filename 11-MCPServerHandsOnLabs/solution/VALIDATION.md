# Validate the retail solution

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this reference after [setting up the shared solution](./README.md). It
explains which checks need external services and what each check establishes.

## Run offline checks

From `11-MCPServerHandsOnLabs/solution` in PowerShell, with the virtual
environment and test requirements installed, run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

The suite should finish without failures. Without `TEST_DATABASE_URL`, the
live database test is skipped and database isolation remains **UNVERIFIED**.
Compilation has no output when successful. On macOS/Linux, use
`.venv/bin/python` instead of the Windows executable path.

| Check | What it establishes | What it doesn't establish |
| --- | --- | --- |
| Protocol and stdio tests | Official SDK routing, discovery, result types, version errors, input requests, and logging behavior | Host interoperability or HTTP authorization |
| Database boundary tests | Parameter binding and transaction cleanup against an injected pool | PostgreSQL actually enforcing RLS |
| Provider tests | Request shape, vector validation, and error handling with an injected HTTP transport | A live Foundry call or retrieval quality |
| Document tests | Local links and anchors, SQL syntax, and the included example shapes | External services or UI behavior |

## Verify external boundaries

To check actual row-level security (RLS), use the restricted login and
[live database test](./README.md#verify-real-postgresql-isolation) on a
dedicated seeded database. A parser or mock cannot replace this test.

The [search lab](../07-Semantic-Search/README.md) explains the separate
provider identity and ingestion prerequisites. Test real embeddings and
retrieval only with an approved deployment, and record the deployment and
dataset when evaluating relevance.

For [VS Code](../09-VS-Code/README.md), record the host version and observe
discovery, tool calls, and input selection. The
[deployment lab](../10-Deployment/README.md) separates local container
packaging from the extra authorization needed for a remote endpoint.
Cloud monitoring, load, and backup/restore likewise require their own
environment and checks. Mark any unexecuted external check **UNVERIFIED**.

## Interpret results

A passed offline test describes only the boundary it exercises. A skipped
live test isn't a database pass, and a container build isn't proof that an
authenticated remote deployment works. Troubleshoot by following
[setup's symptom table](../03-Setup/README.md#troubleshoot-one-layer-at-a-time).

Return to [testing and debugging](../08-Testing/README.md) or the
[module map](../README.md).
