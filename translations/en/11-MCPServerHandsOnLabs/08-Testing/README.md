# Testing and debugging

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
The [test directory](../../../../11-MCPServerHandsOnLabs/solution/tests) is executable source, not pseudocode.
Allow 45–90 minutes, excluding setup. Complete
[tool development](../06-Tools/README.md) and the
[offline setup](../solution/README.md#run-without-external-services).
The live database and provider checks require the optional services in labs 04
and 07; you can still complete the offline path without them.

## Learning objectives

- Implement unit and integration test suites.
- Choose appropriate tool/database test boundaries.
- Debug protocol, application, database, and provider failures.
- Validate performance under realistic load.
- Monitor outcomes with actionable telemetry.
- Automate deterministic checks in CI.

## Run the offline suite

From `solution`, after installing `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Test file | Evidence | Doesn't establish |
| --- | --- | --- |
| `test_protocol.py` | Real official client/server routing, all tools, deterministic list order, MRTR, validation, denied stores, dependency errors | Database policy execution |
| `test_stdio.py` | Real JSON-RPC subprocess transport, discovery, `resultType`, version error, missing resource error, MRTR, stderr logging without protocol log notifications | HTTP authorization or host interoperability |
| `test_database.py` | Transaction-local settings, parameter binding, rollback/release contract | RLS enforcement by PostgreSQL |
| `test_embeddings.py` | Real HTTP client with an injected transport, deployment/body/audience contract, provider errors | A live Foundry request |
| `test_documents.py` | Current target statements, Python/SQL syntax, JSON shapes, source excerpts, local links | Cloud/configuration runtime behavior |
| `test_live_database.py` | Real restricted-role RLS and pool reuse when configured | Cloud HA or production scale |

Test fakes implement the external repository/provider interfaces. The app
doesn't contain a mock mode or bypass flag. The wire harness runs a test-only
composition root with the same tool registration and real SDK.

## Inspect multi-round-trip behavior

The manual MRTR test inspects the intermediate `InputRequiredResult`, confirms
the method/schema shape, and retries with `ElicitResult`. It also tries an
unauthorized store response and decline/cancel outcomes. The JSON-RPC test
observes the same flow on a real stdio pipe.

The test client uses current mode and explicitly sends `server/discover`,
validates and adopts the response, and checks the selected protocol version.
A regression test runs the sample client's entry point through real SDK routing
and requires a discovery request despite fixed mode's synthetic discovery cache.
It doesn't initialize a legacy session or infer protocol support from a package
version alone.
`input_required` is an intermediate result, not a successful completed report.

## Verify real PostgreSQL separately

Provision and seed a dedicated database as described in
[lab 04](../04-Database/README.md). Set `TEST_DATABASE_URL` to the restricted
runtime login, then run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

The test never creates or deletes a database. It refuses to treat superuser or
`BYPASSRLS` credentials as valid evidence. It uses a one-connection pool to
exercise context reuse, verifies known Seattle/Redmond totals, checks no-context
denial, forces rollback, and attempts a forbidden write.

Without that DSN, pytest skips the live check. The rest of the suite doesn't
establish that PostgreSQL enforced RLS. Use a disposable seeded database, not
production credentials.

## Debug by boundary

Start with `test_protocol.py` for business behavior, then `test_stdio.py` for
serialization/framing. For live failures, check database connectivity with the
restricted login before launching an MCP host. Verify provider configuration
independently using approved tools and sanitized logs.

Use breakpoints in `operation`, the repository transaction, and the provider
adapter. Log tool name, outcome, and duration, not input values or access tokens.
Keep stderr visible to the operator; never add diagnostic `print` calls to the
stdio server's stdout.

The server logs through Python's `logging` module to stderr. MCP protocol
logging is deprecated in 2026-07-28, so the sample doesn't call the SDK's
log-notification helper. The wire test checks that a request which supplies
the `io.modelcontextprotocol/logLevel` metadata key still gets no
`notifications/message`, that the operator log line appears on stderr, and
that stdout stays pure JSON-RPC. It doesn't call the removed persistent
log-level method. Run the suite with warnings as errors to prove the app uses
no deprecated SDK helper:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Design meaningful load tests

Latency is the time a request takes. The p95 latency is the value at or below
which 95% of observed request latencies fall. A continuous integration (CI)
job automatically runs checks on changes.

Use synthetic data and separate load identities. Increase concurrency in stages,
keeping a fixed query/relevance corpus. Measure p50/p95/p99 latency, timeout
rate, pool wait, database CPU/I/O, provider throttling, and cross-store
correctness. Include cancellation, provider 429/5xx, cold caches, and one slow
query while another store is active.

State dataset size, pool bounds, index configuration, hardware/service tier,
request mix, and observed duration. A quick mocked tool loop is a routing
microbenchmark, not a production throughput or tenant-isolation result.

## CI contract

CI should use CPython 3.13.17, install `solution/requirements-test.txt`, and run
`python -m pytest -q` from `solution`. Fail the job on a nonzero exit code.
No live credentials are needed for default checks. Keep integration credentials
scoped to an opt-in protected job; don't expose them to untrusted code.

Container builds, cloud deployment, and UI interaction are separate checks
rather than assumptions attached to a green unit test.

## Exercise

Introduce a wrong store into a test-only request and a malformed provider
response into the mock transport. Confirm each fails at the expected boundary.
Then remove the changes and rerun. Write down what evidence would be needed
to check each external dependency in a real environment.

Check your understanding: passing `test_database.py` shows the mocked
transaction contract, not actual RLS enforcement. The configured live database
test is needed to check the policy itself.

## What you learned

Tests establish properties only at the boundaries they execute.
[Previous: semantic search](../07-Semantic-Search/README.md) |
[Next: VS Code integration](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->