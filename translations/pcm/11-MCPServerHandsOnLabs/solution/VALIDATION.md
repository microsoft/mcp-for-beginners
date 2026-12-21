# Evidence wey show say validation happen

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validation date: **2026-12-03 UTC**. Environment: Windows x64, isolated
**CPython 3.13.17** virtual environment, official **mcp 2.3.0**.

## Run di checks again

Inside `11-MCPServerHandsOnLabs/solution`, run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Dem create di virtual environment wit di selected CPython 3.13.17
interpreter. Di dependencies install well wit ordinary pip and
certificate verification afta uv package-download TLS handshake fail.
Dem no use any global packages or TLS-bypass flags.

## Evidence wey dem observe

| Check | Result and limit |
| --- | --- |
| Restore dependencies | PASS inside new isolated environment wey use di pinned requirements |
| Default pytest suite | PASS: **39 passed, 1 skipped**, wit warnings as errors (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); no SDK deprecation warnings remain |
| Dependency consistency | PASS: `python -m pip check` e no report any broken requirements |
| Python compilation | PASS: runtime source and tests compile |
| Markdown lint | PASS: markdownlint-cli2 0.24.2, 17 Markdown files, zero issues; long table/code lines no count because di module scoped configuration exempt dem |
| PowerShell examples | PASS: native PowerShell parser parse all PowerShell fences; dem no run external commands just because dem parse |
| Official SDK tool routing | PASS for all five tools, both search modes, validation, denied stores, cancellation and dependency-error cases; explicit wire discovery confirm/say e adopt di server response and assert di version wey dem select |
| Stdio JSON-RPC | PASS: discovery, required result types, unsupported-version error `-32022`, missing-resource error `-32602`, MRTR, operator logging for stderr, and no protocol log notification even when `logLevel` dem supply am |
| Database boundary | PASS wit injected pool: transaction-local tenant context, bound SQL values, rollback/release when errors happen and when dem cancel |
| Provider boundary | PASS wit real HTTP client and injected transport: deployment, scope, request body, vector validation and failures wey dem redact |
| Document examples | Python source excerpts and SQL/configuration syntax/shape checks run inside default pytest suite; dis no be execution for external service |
| Inspector 2.17.0 | PASS: modern `tools/list` and `tools/call` for all five tools against di real stdio app/router wit external dependencies wey na only for tests |

Dem build Inspector from di official 2.17.0 release source at
`2069a1a4d8c777360621f4c90c04017012bd5fae`, wey use Node.js **26.14.0**.
Dis na **evidence of interoperability from source build**, e no mean say di
published npm artifact don install. Di CLI invocation use di app Python
interpreter and
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, and
`--connect-timeout 15000`. Dem call each tool afta dat wit `--method tools/call`,
its `--tool-name`, and explicit `--tool-args-json`.

Di SDK mark its log-notification helper as deprecated (SEP-2577). Di
application no dey call am again: di report tool dey log sanitized row count
through Python `logging` module to stderr. Before dis change di suite
don emit four `MCPDeprecationWarning` messages from di helper call; wit
warnings treated as errors, e don dey pass without issue. Di stdio wire test confirm
say no `notifications/message` dey send even when request get
`io.modelcontextprotocol/logLevel`, say di stderr line dey show, and say no
persistent log-level mutation dey happen.

### Re-validate di logging change on 2026-12-04

Dem run di suite again on 2026-12-04 UTC wit CPython 3.13.17 and di pinned
`mcp 2.3.0`. `httpx2` resolve to **2.16.2** instead of di pinned
**2.17.0**: di package index wey reachable stop at 2.16.2 and di PyPI file
host fail di TLS handshake from dat machine. `mcp 2.3.0` only need
`httpx2>=2.10.0`, but di exact **2.17.0 pin NO GET VERIFIED** for here. Dem no use
TLS-bypass flags or global installs. Dem **no** run am again for
dis logging change; di Inspector evidence above happen before am.

## Regression for fixed-mode discovery

SDK 2.3.0 preload synthetic discovery for `Client(mode="2026-07-28")`;
`session.discover()` fit return am without sending request. Di sample and
protocol tests now call `send_discover("2026-07-28")`, validate di raw response
as `DiscoverResult`, adopt am, and check am `session.protocol_version`.

Di new sample-entry-point regression fail against di original client:
e see say no discovery request happen. E pass wit di corrected client through
real SDK routing. Focused protocol, stdio and document checks return
**24 passed** (that time, wit four SDK log-helper warnings wey dem don remove now):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Dem run di full suite again and get di result above. Earlier Inspector evidence
still independent; dem no rerun Inspector for dis Python-client correction.

## Wetin dem never verify clearly

- **Live PostgreSQL/pgvector/RLS:** no configured seeded test database.
  `test_live_database.py` e skip am clearly without `TEST_DATABASE_URL`.
  Mocks and di SQL parser no count as proof for RLS.
- **Foundry:** no live endpoint, deployment, or Azure credential; real ingestion,
  provider authorization, similarity quality, latency and quota behavior never verify.
- **VS Code:** no desktop interaction or exact host-build interoperability test.
- **Containers:** no Docker build/run or base-image/platform validation.
- **Cloud:** no Azure deployment, HTTP authorization-server/gateway test,
  PostgreSQL HA/failover, Application Insights receipt, or cloud cost measurement.
- **Load/backup:** no production-scale benchmark or live backup/restore test.

Dis na external acceptance exercises wey get clear prerequisites, no be reasons
to leave di runnable MCP app on older protocol. Di
[lesson/source map](../README.md) show di difference between implementation and guided
operator work.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->