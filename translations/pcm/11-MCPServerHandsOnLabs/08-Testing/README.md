# Testing and debugging

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
The [test directory](../../../../11-MCPServerHandsOnLabs/solution/tests) na executable source, no be pseudocode.
Allow 45–90 minutes, no count setup. Complete
[tool development](../06-Tools/README.md) and the
[offline setup](../solution/README.md#run-without-external-services).
The live database and provider checks need the optional services for labs 04
and 07; you fit still complete the offline path without dem.

## Learning objectives

- Implement unit and integration test suites.
- Choose correct tool/and database test boundaries.
- Debug protocol, application, database, and provider failures.
- Check performance under realistic load.
- Monitor outcomes with useful telemetry wey show wetin to do.
- Automate deterministic checks for CI.

## Run the offline suite

From `solution`, after you don install `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Test file | Evidence | E no prove |
| --- | --- | --- |
| `test_protocol.py` | Real official client/server routing, all tools, deterministic list order, MRTR, validation, denied stores, dependency errors | Database policy execution |
| `test_stdio.py` | Real JSON-RPC subprocess transport, discovery, `resultType`, version error, missing resource error, MRTR, stderr logging without protocol log notifications | HTTP authorization or host interoperability |
| `test_database.py` | Transaction-local settings, parameter binding, rollback/release contract | RLS enforcement by PostgreSQL |
| `test_embeddings.py` | Real HTTP client with an injected transport, deployment/body/audience contract, provider errors | One live Foundry request |
| `test_documents.py` | Current target statements, Python/SQL syntax, JSON shapes, source excerpts, local links | Cloud/configuration runtime behavior |
| `test_live_database.py` | Real restricted-role RLS and pool reuse when dem configure am | Cloud HA or production scale |

Test fakes dey implement the external repository/provider interfaces. The app
no get mock mode or bypass flag. The wire harness dey run test-only
composition root with the same tool registration and real SDK.

## Inspect multi-round-trip behavior

The manual MRTR test dey inspect the intermediate `InputRequiredResult`, confirm
the method/schema shape, and try again with `ElicitResult`. E still try one
unauthorized store response and decline/cancel outcomes. The JSON-RPC test
dey observe the same flow for real stdio pipe.

The test client dey use current mode and send `server/discover`,
validate and adopt the response, and check the protocol version wey dem select.
One regression test dey run the sample client's entry point through real SDK routing
and require discovery request even though fixed mode get synthetic discovery cache.
E no initialize legacy session or infer protocol support from package
version alone.
`input_required` na intermediate result, no be successful completed report.

## Verify real PostgreSQL separately

Provision and seed one dedicated database as dem describe for
[lab 04](../04-Database/README.md). Set `TEST_DATABASE_URL` to the restricted
runtime login, then run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

The test no dey create or delete any database. E refuse to accept superuser or
`BYPASSRLS` credentials as valid evidence. E dey use one-connection pool to
test context reuse, verify known Seattle/and Redmond totals, check no-context
denial, force rollback, and try forbidden write.

Without that DSN, pytest dey skip the live check. The rest of the suite no dey
prove say PostgreSQL enforce RLS. Use disposable seeded database, no be
production credentials.

## Debug by boundary

Start with `test_protocol.py` for business behavior, then `test_stdio.py` for
serialization/framing. For live failures, check database connection with the
restricted login before you launch MCP host. Check provider configuration
separately with approved tools and sanitized logs.

Use breakpoints for `operation`, the repository transaction, and the provider
adapter. Log tool name, outcome, and duration, no be input values or access tokens.
Make stderr visible to the operator; no add diagnostic `print` calls to the
stdio server's stdout.

The server dey log through Python's `logging` module to stderr. MCP protocol
logging don deprecated for 2026-07-28, so the sample no call the SDK's
log-notification helper. The wire test dey check say request wey send
the `io.modelcontextprotocol/logLevel` metadata key still no get
`notifications/message`, say the operator log line show for stderr, and
say stdout remain pure JSON-RPC. E no call the removed persistent
log-level method. Run the suite with warnings as errors to prove say the app dey use
no deprecated SDK helper:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Design meaningful load tests

Latency na the time wey request take. The p95 latency na the value wey 95% of observed request latencies dey at or below. One continuous integration
job dey automatically run checks when changes happen. (CI)
job dey automatically run checks when changes happen.

Use synthetic data and separate load identities. Increase concurrency in stages,
while you keep query/relevance corpus fixed. Measure p50/p95/p99 latency, timeout
rate, pool wait, database CPU/I/O, provider throttling, and cross-store
correctness. Include cancellation, provider 429/5xx, cold caches, and one slow
query while another store dey active.

Talk about dataset size, pool bounds, index configuration, hardware/service tier,
request mix, and how long e take. Quick mocked tool loop na routing
microbenchmark, no be production throughput or tenant-isolation result.

## CI contract

CI suppose use CPython 3.13.17, install `solution/requirements-test.txt`, and run
`python -m pytest -q` from `solution`. Make the job fail if exit code no be zero.
Default checks no need live credentials. Limit integration credentials
to opt-in protected job; no expose dem to code wey person no trust.

Container builds, cloud deployment, and UI interaction na separate checks
no be things wey you suppose assume just because unit test pass.

## Exercise

Put wrong store inside test-only request and malformed provider
response inside mock transport. Confirm say each one fail for the boundary wey you expect.
Then remove the changes and run am again. Write down the evidence wey you need
to check each external dependency for real environment.

Check wetin you understand: passing `test_database.py` show the mocked
transaction contract, no be actual RLS enforcement. You need configured live database
test to check the policy itself.

## Wetin you learn

Tests dey prove properties only for the boundaries wey dem execute.
[Previous: semantic search](../07-Semantic-Search/README.md) |
[Next: VS Code integration](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->