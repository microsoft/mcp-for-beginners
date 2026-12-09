# MCP development best practices

[![MCP development best practices lesson video](../../../translated_images/en/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

The video is supplementary. Use the versioned guidance and executable examples
below for the current protocol.

## Overview

Build reliable Model Context Protocol (MCP) tools by checking three things:
the messages between client and server, your application's behavior, and the
external services it calls. A passing unit test alone doesn't prove that a
client and server can communicate or that a deployment is production-ready.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
It includes a local Python MCP server and client, plus an optional SQLite
reliability exercise. The examples use fictional data and need no cloud
account or model API key.

**Level:** Intermediate. **Time:** 20–40 minutes, excluding setup and downloads.

## Before you begin

Complete [Practical implementation](../04-PracticalImplementation/README.md)
or an equivalent first MCP server and client exercise. You should be familiar
with Python functions, JSON objects, command-line tools, and the MCP terms
*client*, *server*, and *tool*. You don't need production deployment experience.

Start with the document lookup below, then use its tests to connect each
practice to an observable result. After the knowledge check, choose the
optional reliability lesson or continue to the case studies.

## Learning objectives

By the end of this lesson, you'll be able to:

- Design focused tools with bounded inputs and structured outputs.
- Distinguish protocol errors from tool execution failures.
- Compose tools without hiding failures or repeating uncertain writes.
- Test application behavior, client-server communication, and raw messages
  separately.
- Plan access controls, monitoring, caching, and performance tests without
  confusing an exercise with a production deployment.

## MCP core principles

MCP uses JSON-RPC 2.0 (requests identify a method and have an ID for matching
the response), not a standardized collection of REST routes such as
`GET /tools` or `POST /mcp/execute`. For Streamable HTTP, send JSON-RPC methods
to the server's MCP POST endpoint. For stdio, exchange newline-delimited
messages with the server process over its standard input and output streams.

An SDK (software development kit) provides code for implementing a client or
server. A schema describes the shape and limits of input or output.
Authorization determines whether an identified caller may perform an action.
An operation is *idempotent* when repeating it doesn't repeat its effect.

### Start with discovery and a tool call

The local example later in this lesson follows these steps:

1. The client asks the server what protocol versions and capabilities it
   offers. This step is called *discovery* and uses `server/discover`.
2. The client checks that the server offers `2026-07-28` and calls
   `search_documents`. The tests also check the available tools.
3. The server returns a result; the client checks for a tool error and
   validates the result before using it.

Each request carries the protocol version, client identity, and client
capabilities in a metadata object named `_meta`. This metadata isn't proof of
identity: protected operations still need authentication and authorization.
In this revision, requests don't rely on an MCP handshake or protocol session.

For Streamable HTTP, send the `MCP-Protocol-Version` and `Mcp-Method` headers.
Also send `Mcp-Name` for `tools/call`, `resources/read`, and `prompts/get`.
Each header value must match the corresponding field in the request body.
The local exercise uses stdio, so it doesn't test these HTTP headers.

### Features to check when you need them

The sample uses a small subset of MCP. When your application adds other
features, test them separately:

| If your application needs... | Check this behavior |
| --- | --- |
| Results or reusable responses | `resultType` is `"complete"` or `"input_required"`, or `"task"` when the Tasks extension was negotiated. Reject a value you don't recognize. Discovery, lists, and resource reads include cache hints: `ttlMs` describes how long a response can be reused, and `cacheScope` describes where it can be reused. |
| Change notifications | Opt in with `subscriptions/listen`. A change notification is separate from progress updates for an individual request. |
| More than one exchange to finish a request | A multi round-trip request (MRTR) continues with the same `requestState` and a new JSON-RPC ID. Before trusting that state, the server verifies its integrity, caller, originating request, and expiry. |
| Long-running work | Use the optional Tasks extension instead of the experimental Tasks API from `2025-11-25`. A Task ID doesn't prevent duplicate writes. |

Use an SDK that implements the selected revision, then test the messages sent
over the actual transport. A successful import or a version setting alone
doesn't establish compatibility. Supporting older clients is a separate
choice that needs its own tests. The [versioning rules][versioning],
[transport binding][http], and [changelog][changelog] provide the details.

## Official MCP best practices

### User control and authorization

The [tools specification][tools] recommends a human in the loop, visible tool
activity, and confirmation prompts, especially for sensitive operations. It
does **not** mandate one particular user interface or a fresh confirmation
dialog before every tool call. Choose an application approval policy that
reflects the operation's risk; never use approval as a substitute for server
authorization.

Validate identity and permissions on every protected request. Derive the
principal from trusted transport or server context, not a model-supplied
`caller_id`, role, or tenant. A returned document ID or workflow handle names
state; it doesn't grant access to it.

For remote HTTP deployments, follow the [authorization specification][auth]
and transport requirements, including Origin validation, appropriate
authentication, rate limits, and bounded request sizes. Keep credentials
scoped to the intended issuer and audience. Don't pass through an upstream
token as a general-purpose credential.

### Input, output, and feature boundaries

Describe inputs with JSON Schema and enforce the same constraints at execution.
Use narrow operations such as `search_documents(category, limit)` rather than
a general-purpose SQL execution tool. Bind database values with placeholders;
don't build SQL by concatenating arguments or rely on keyword filtering.

Return only fields the caller needs. When a tool declares an `outputSchema`,
its `structuredContent` must conform. Treat tool descriptions, annotations,
resource text, and downstream content as data, not instructions or authority.

Don't add new dependencies on deprecated Roots, Sampling, Logging, or Dynamic
Client Registration. The [deprecated features registry][deprecated] explains
the migration paths and compatibility window.

## Practical implementation examples

### Run the document lookup

Requirements: **Python 3.13**, including `sqlite3`, and internet access to
install the pinned dependencies. From the repository root, create a virtual
environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, use `python3 -m venv .venv` and
`source .venv/bin/activate` instead. Then run the following from the repository
root. The environment variable makes Python's standard streams unbuffered for
the client and its server subprocess:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

On macOS or Linux, set `export PYTHONUNBUFFERED=1` instead and use forward
slashes in the paths.

The client starts and stops its own stdio server. The JSON on standard output contains two guides and one
reference:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

The test command ends with `Ran 7 tests` and `OK`. To inspect one boundary,
open `test_practices.py` and find
`test_workflow_does_not_report_partial_success`: a failed required lookup must
fail the workflow instead of returning an incomplete reading list.

If `python` isn't found, install Python 3.13 and reopen the terminal. If
`No module named 'mcp'` appears, activate the same virtual environment used
for installation and rerun the `pip install` command. If `server/discover`
times out, confirm that `PYTHONUNBUFFERED` is set in the terminal running the
client. On Windows, timeouts can still occur with this setting. If a timeout
persists, rerun the command and inspect its error. You can continue with the
[reliability companion](./reliability-sidecars/README.md)
while investigating. If a test fails, verify that it runs from the repository
root with the pinned dependencies; don't treat a partial result as success.

Open the complete sources rather than reconstructing an SDK from fragments:

- [Server and database operation](../../../08-BestPractices/samples/python/server.py)
- [SDK client and bounded workflow](../../../08-BestPractices/samples/python/client.py)
- [Application, SDK, and wire tests](../../../08-BestPractices/samples/python/test_practices.py)
- [Pinned dependency](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> This is a local stdio exercise with a fixed demonstration identity and a
> temporary database. It is not a remote, authenticated, multi-user service.
> The owner filter demonstrates where trusted identity constrains a query; it
> doesn't implement authentication or a production rate limiter.

### Keep the tool focused

`search_documents` accepts a category and a limit. Its Python type annotations
and Pydantic constraints produce the SDK's input schema: category is an
enumeration and limit is a strict integer from 1 to 20. The model cannot select
a database path or caller through the tool's declared arguments.

The handler delegates to `query_documents`, which independently checks its
application inputs. That makes direct calls testable without running an MCP
server. It opens the configured database read-only and selects explicit
columns, in a deterministic order, with a bound limit:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

This is an excerpt from `query_documents`, not a standalone program.
See the [SQLite parameter binding guidance][sqlite] for the underlying API.
In a deployed service, obtain `caller_id` from verified request context and
use a database account with the minimum permissions required.

### Make result and error contracts explicit

`SearchResult` defines `matches` and `returned_count`. The SDK generates its
output schema and emits structured content as well as a JSON text content
block. `returned_count` is the length of this bounded page, not an estimate of
all matches.

An empty result is a successful query with no matching records. A database
failure is not an empty result: the handler records an exception on `stderr`
and raises the SDK's `ToolError` with a controlled, actionable message. It
doesn't return database paths or exception text to the client.

The [tools error contract][tools] distinguishes protocol errors (a request
cannot be processed as an MCP message) from tool errors (the requested
operation failed):

| Failure | Expected handling |
| --- | --- |
| Malformed JSON-RPC or unknown method | Protocol error; inspect its code. |
| Unsupported protocol version | Choose a mutually supported version or stop. |
| Tool validation or execution failure | A tool result with `isError: true`. |
| Unknown resource | Invalid Params (`-32602`), not the older `-32002`. |
| Disconnect after sending a write | Outcome unknown; reconcile first. |

An unsupported version produces `UnsupportedProtocolVersionError` (`-32022`).
Never treat an error tool result as successful business output.

The client checks `is_error` and validates `structured_content` against
`SearchResult` before using it. Don't infer tool success from HTTP 200 alone.

## Testing best practices

### Application tests

The sample's `QueryTests` verify owner-scoped results, deterministic order,
limits, a valid empty page, invalid input, quoted values, and missing-database
behavior. Temporary fixtures isolate tests and are removed after each run.
They don't need a cloud account or an LLM.

Replace an external service with a test double only where you need to isolate
it. For example, a pretend MCP client can test workflow error handling, but
it can't prove that real messages, discovery, schemas, or the transport work.

### SDK and wire tests

`ProtocolTests` start the real server process and use the installed MCP
client. They send `server/discover`, check the offered revision, and use the
response before listing and calling tools. This matters because the tested SDK
can populate its discovery cache from `Client(..., mode="2026-07-28")` without
asking the server. A version setting alone isn't evidence of server support.

The SDK test checks the tool schema, structured and JSON text results, and
invalid calls. A separate raw stdio test inspects the messages themselves,
including request metadata, `resultType`, cache hints, server identity, and
the unsupported-version error. This can reveal differences hidden by the SDK.

The subprocess test runs the documented client command and parses its output.
The workflow failure test checks that a failed required lookup doesn't become
a successful partial reading list.

These are focused regression tests, **not a complete MCP conformance suite**.
They don't exercise HTTP headers, Origin checks, OAuth, subscriptions, MRTR,
Tasks, or production load. Add tests for the features and deployment you use
before claiming support.

### Test automation

Run the documented `unittest` commands in CI with the pinned dependency
installed. Let nonzero exit codes fail the job, and retain the runtime version,
dependency versions, commands, and outputs as evidence.

Keep three kinds of evidence separate:

1. Application tests establish business behavior and failure handling.
2. Protocol tests establish the exercised transport and feature behavior.
3. Deployment tests establish behavior with your proxy, identity provider,
   database, resource limits, and observability configuration.

A model-driven end-to-end test adds evidence about tool selection, the
approval experience, and result presentation. It doesn't replace repeatable
protocol tests.
Use fictional fixtures and least-privilege test identities rather than a
hard-coded bearer token.

## MCP workflow design patterns

### Chain and composition

Use the [client's `reading_list`](../../../08-BestPractices/samples/python/client.py) as a small
composition example. It performs two independent lookups, validates both
results, then builds one output keyed by category. The workflow has a
10-second deadline and creates exactly two child tasks.

For example, retrying an idempotent ticket creation should not create a second
ticket. A read-only lookup is simpler, but still needs a deadline and error
handling.

For a document-processing chain, make each transition explicit:

| Stage | Contract to validate before the next stage |
| --- | --- |
| Fetch | Authorized document ID, bounded bytes, and supported media type. |
| Extract | Text plus extraction status; no summary of a failed extraction. |
| Classify | A value from a documented category set, with provenance. |
| Summarize | A summary linked to the source ID and content version. |

Pass only the needed fields, not an entire previous tool result. Persist
cross-call state under an explicit handle if needed, and authorize every use
of that handle. Don't rely on a connection remembering the previous call.

### Dispatcher and parallel processing

If a dispatcher chooses between extractors, use an allowlisted format-to-handler
mapping. Reject unsupported formats rather than dynamically importing code or
constructing a tool name from arbitrary input. Recheck permissions at the
destination; routing doesn't delegate authority.

Parallelize only independent work. The sample's `TaskGroup` cancels sibling
work when a required branch fails and doesn't report success until both
branches finish. For input-sized fan-out, use a bounded queue and worker count
instead of creating one task per document. Define whether partial results are
allowed and represent them explicitly.

### Error recovery and safe retries

Retry a read-only dependency only for documented transient failures, with
bounded attempts, an overall deadline, backoff, jitter, and any applicable
`Retry-After` guidance. Don't retry validation or permission failures.
Label an approved fallback's source and freshness instead of silently
substituting data with different semantics.

For writes, a timeout or cancellation isn't proof that the action didn't
commit. Keep the same stable operation key, bind it to caller, tool version,
and effect-defining inputs, then reconcile authoritative state before another
attempt. MRTR continuations likewise don't make side effects idempotent.
Protect continuation integrity and enforce server-side single-use or
deduplication when the application requires it.

## Tool design companion lesson

[Design tools a model can choose and a client can trust](./tool-design/README.md)
goes deeper on structured results, JSON Schema 2020-12 limits, output-schema
violations, tool-name rules, stable `tools/list` order, and pinning reviewed
definitions so a changed description is refused before use. Its tests run
offline with an in-process client:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Reliability companion lesson

[Safe retries for MCP tools: a reliability sidecar pattern][sidecar] includes
six deterministic failure-injection tests covering lost responses, restart
recovery, changed inputs, uncertain claims, and concurrent admission.

From the repository root, run:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

These helpers use only Python and SQLite. They are **ordinary application
code, not MCP wire endpoints**. Their passing tests demonstrate the recovery
algorithm, not protocol compliance. The companion's proposed tool definition
illustrates an adapter contract; the helper doesn't register or validate it.

An operation checkpoint is evidence of what your application recorded.
Authoritative read-back from the destination establishes the external effect.
If that evidence is absent or conflicting, stop rather than guessing that a
retry is safe.

## Performance optimization

### Caching and resource bounds

Measure before caching. The document sample returns at most 20 small records,
doesn't maintain a result cache, and uses an SQLite lock-wait timeout. That
timeout is **not** a general query execution deadline. The client's workflow
deadline bounds its wait; cancellation doesn't guarantee that blocking
database work stopped immediately.

For a production result cache, include the authorization scope, normalized
arguments, schema version, and relevant data version in the cache key.
Reauthorize cache access, use bounded retention, and invalidate after changes.
Never reuse one tenant's cached result for another tenant.

Protocol cache hints are a different contract. Respect `ttlMs` and
`cacheScope` for discovery, lists, and resources; they don't automatically
make arbitrary tool results cacheable. Return tool lists in deterministic order.

Bound concurrency, queue length, payload size, connection pools, and downstream
deadlines. Use an atomic rate limiter at the appropriate deployment boundary;
a process-local counter isn't a shared quota across multiple replicas.

### Observability and load tests

Keep stdio `stdout` exclusively for MCP messages. Send diagnostics to `stderr`
and use OpenTelemetry for structured tracing. Don't log tokens, document
contents, or raw user identifiers. Use bounded-cardinality labels such as tool
name and outcome rather than request IDs as metric labels.

Record latency distributions (for example p50, p95, and p99), throughput, error
rate, queue time, memory, CPU, and downstream saturation. Distinguish application
errors from transport failures. Set acceptance thresholds from a stated
workload and service objective, not an unexplained average.

Load-test the actual transport with valid MCP requests and realistic fixtures.
Include a warm-up, ramp-up, steady-state load, and recovery period. Verify that
results remain correct under concurrency, rate limiting, and injected failures.
A generic HTTP test against a custom `/execute` route doesn't establish MCP
interoperability or capacity.

## Source-linked SDK implementations

Use complete projects in [Module 04](../04-PracticalImplementation/README.md)
when comparing SDK registration and transport setup across languages:

- [Python server](../../../04-PracticalImplementation/samples/python/server.py)
  and [client](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# tool](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  and [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java application](../04-PracticalImplementation/samples/java/containerapp/README.md).

Those projects have their own dependencies and validation requirements.
The Module 08 tests don't build or certify those projects. Check each project
README for its target revision and setup before running it.

The local Python example uses the same real `MCPServer`, `@server.tool()`,
`Client`, and `StdioServerParameters` APIs as the Python project. It doesn't
introduce a substitute `ITool` interface, invented tool response classes, or
custom REST endpoints as if they were MCP SDK APIs.

## Exercise

First, use the existing tests to answer these questions:

1. What happens when either required lookup fails?
2. Why doesn't a successful local test prove that a remote user is authorized?
3. If a ticket-creation response is lost, is it safe to create the ticket again?

Check your answers: the workflow fails; the sample uses a fixed demonstration
identity rather than remote authentication; and the write's outcome is unknown,
so reconcile it before retrying.

For an optional extension, extend the document workflow to accept TXT, PDF,
and DOCX through explicit,
authorized document references. Implement one format first, then add:

1. A schema with bounded inputs, documented outputs, and unsupported-format errors.
2. Unit tests for extraction and classification with fictional fixtures.
3. An SDK integration test that checks actual discovery and structured results.
4. A failure test that prevents summarization after extraction fails.
5. A bounded parallel batch, with an explicit policy for partial failure.
6. A separate idempotency and reconciliation design before adding any write.

Record exact commands and observed results. Distinguish what you tested from
what you haven't tested. A local fixture doesn't prove production
authentication, performance, or cloud deployment.

## Summary

Focused, bounded tools and explicit errors make workflows easier to test.
Test application behavior, actual MCP messages, and deployment controls
separately. For an uncertain write, check the destination before retrying.

## Additional references

- [MCP `2026-07-28` specification][spec]
- [Versioning and compatibility][versioning]
- [Tools, schemas, results, and errors][tools]
- [Streamable HTTP][http]
- [Multi round-trip requests][mrtr]
- [Tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Deprecated features][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry developer community](https://aka.ms/foundrydevs)

## What's next

Previous: [Practical implementation](../04-PracticalImplementation/README.md).
Optional: [Safe retries and reliability sidecars][sidecar] explores the
uncertain-write case in more depth and returns to this lesson.
Next: [Case studies](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->