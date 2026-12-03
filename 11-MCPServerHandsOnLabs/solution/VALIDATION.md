# Validation evidence

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validation date: **2026-12-03 UTC**. Environment: Windows x64, isolated
**CPython 3.13.17** virtual environment, official **mcp 2.3.0**.

## Reproduce the checks

From `11-MCPServerHandsOnLabs/solution`, use:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

The virtual environment was created using the selected CPython 3.13.17
interpreter. Dependencies installed successfully with ordinary pip and
certificate verification after uv's package-download TLS handshake failed.
No global packages or TLS-bypass flags were used.

## Observed evidence

| Check | Result and boundary |
| --- | --- |
| Dependency restoration | PASS in a new isolated environment using the pinned requirements |
| Default pytest suite | PASS: **38 passed, 1 skipped**, with three SDK log-helper deprecation warnings |
| Dependency consistency | PASS: `python -m pip check` reports no broken requirements |
| Python compilation | PASS: runtime source and tests compile |
| Markdown lint | PASS: markdownlint-cli2 0.24.2, 17 Markdown files, zero issues; long table/code lines exempted by the module's scoped configuration |
| PowerShell examples | PASS: all PowerShell fences parsed with the native PowerShell parser; external commands weren't executed merely because they parse |
| Official SDK tool routing | PASS for all five tools, both search modes, validation, denied stores, cancellation and dependency-error cases |
| Stdio JSON-RPC | PASS: discovery, required result types, unsupported-version error `-32022`, missing-resource error `-32602`, MRTR and opt-in per-request logging |
| Database boundary | PASS with injected pool: transaction-local tenant context, bound SQL values, rollback/release on errors and cancellation |
| Provider boundary | PASS with real HTTP client and injected transport: deployment, scope, request body, vector validation and redacted failures |
| Document examples | Python source excerpts and SQL/configuration syntax/shape checks run in the default pytest suite; these aren't external service execution |
| Inspector 2.17.0 | PASS: modern `tools/list` and `tools/call` for all five tools against the real stdio app/router with test-only external dependencies |

Inspector was built from the official 2.17.0 release source at
`2069a1a4d8c777360621f4c90c04017012bd5fae`, using Node.js **26.14.0**.
This is **source-build interoperability evidence**, not a claim that the
published npm artifact was installed. The CLI invocation used the app's Python
interpreter and
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, and
`--connect-timeout 15000`. Each tool was then called with `--method tools/call`,
its `--tool-name`, and explicit `--tool-args-json`.

The SDK marks its log-notification helper deprecated. The application uses
that public helper only for request-scoped notifications; tests confirm the
current `_meta` opt-in behavior and no persistent log-level mutation.

## Explicitly unverified

- **Live PostgreSQL/pgvector/RLS:** no configured seeded test database.
  `test_live_database.py` skips explicitly without `TEST_DATABASE_URL`.
  Mocks and the SQL parser aren't credited as RLS proof.
- **Foundry:** no live endpoint, deployment, or Azure credential; real ingestion,
  provider authorization, similarity quality, latency and quota behavior unverified.
- **VS Code:** no desktop interaction or exact host-build interoperability test.
- **Containers:** no Docker build/run or base-image/platform validation.
- **Cloud:** no Azure deployment, HTTP authorization-server/gateway test,
  PostgreSQL HA/failover, Application Insights receipt, or cloud cost measurement.
- **Load/backup:** no production-scale benchmark or live backup/restore test.

These are external acceptance exercises with clear prerequisites, not reasons
to leave the runnable MCP app on an older protocol. The
[lesson/source map](../README.md) distinguishes implementation from guided
operator work.
