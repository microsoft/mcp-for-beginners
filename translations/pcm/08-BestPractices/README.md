# Best practice for MCP development

[![Video lesson on best practice for MCP development](../../../translated_images/pcm/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Di video na extra. Use di guidance wey get version number and examples wey you fit run
wey dey below for di current protocol.

## Overview

Build reliable Model Context Protocol (MCP) tools by checking three things:
di messages wey dey pass between client and server, how your application dey behave, and di
external services wey e dey call. One unit test wey pass no prove by itself say di
client and server fit communicate or say deployment ready for production.

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
E include local Python MCP server and client, plus optional SQLite
reliability exercise. Di examples use made-up data and no need for cloud
account or model API key.

**Level:** Intermediate. **Time:** 20–40 minutes, no include setup and downloads.

## Before you start

Complete [Practical implementation](../04-PracticalImplementation/README.md)
or similar first MCP server and client exercise. You suppose sabi
Python functions, JSON objects, command-line tools, and MCP terms
*client*, *server*, and *tool*. You no need experience to deploy for production.

Start with di document lookup wey dey below, then use di tests to connect each
practice to result wey you fit observe. After di knowledge check, choose di
optional reliability lesson or continue go di case studies.

## Learning objectives

By di time you finish dis lesson, you go fit:

- Design focused tools wey get limited inputs and structured outputs.
- Tell protocol errors apart from tool execution failures.
- Join tools together without hiding failures or repeating writes wey no sure say dem happen.
- Test application behavior, communication between client and server, and raw messages
  one by one.
- Plan access controls, monitoring, caching, and performance tests without
  mixing up exercise with deployment for production.

## Main MCP principles

MCP dey use JSON-RPC 2.0 (requests dey name method and get ID wey dem use match
di response), e no be standard collection of REST routes like
`GET /tools` or `POST /mcp/execute`. For Streamable HTTP, send JSON-RPC methods
go di server MCP POST endpoint. For stdio, exchange messages wey each end with newline
with di server process through its standard input and output streams.

An SDK (software development kit) dey provide code to build client or
server. Schema dey describe di shape and limits for input or output.
Authorization dey decide whether caller wey dem identify fit do an action.
Operation na *idempotent* if repeating am no repeat di effect.

### Start with discovery and one tool call

Di local example later for dis lesson follow dis steps:

1. Di client ask di server which protocol versions and capabilities e
   get. Dem dey call dis step *discovery* and e use `server/discover`.
2. Di client check say di server get `2026-07-28` and e call
   `search_documents`. Di tests dey check di available tools too.
3. Di server return result; di client check whether tool error dey and
   e validate di result before e use am.

Each request carry di protocol version, client identity, and client
capabilities inside metadata object wey dem name `_meta`. Dis metadata no be proof of
identity: protected operations still need authentication and authorization.
For dis revision, requests no depend on MCP handshake or protocol session.

For Streamable HTTP, send di `MCP-Protocol-Version` and `Mcp-Method` headers.
Also send `Mcp-Name` for `tools/call`, `resources/read`, and `prompts/get`.
Each header value suppose match di corresponding field for request body.
Di local exercise dey use stdio, so e no test dis HTTP headers.

### Features to check when you need dem

Di sample dey use small part of MCP. When your application add other
features, test dem separately:

| If your application need... | Check dis behavior |
| --- | --- |
| Results or responses wey you fit reuse | `resultType` na `"complete"` or `"input_required"`, or `"task"` when dem don negotiate di Tasks extension. Reject value wey you no recognize. Discovery, lists, and resource reads get cache hints: `ttlMs` dey describe how long person fit reuse response, and `cacheScope` dey describe where person fit reuse am. |
| Change notifications | Opt in with `subscriptions/listen`. Change notification dey separate from progress updates for one request. |
| More than one exchange to finish request | Request wey need many round trips (MRTR) dey continue with di same `requestState` and new JSON-RPC ID. Before e trust dat state, di server verify say e intact, who call am, di request wey start am, and when e go expire. |
| Work wey take long time | Use optional Tasks extension instead of experimental Tasks API from `2025-11-25`. Task ID no stop duplicate writes. |

Use SDK wey implement di revision wey you choose, then test di messages wey e send
through di transport wey you go really use. Import wey succeed or version setting by itself
no prove say e compatible. Support for older clients na separate
choice wey need im own tests. Di [versioning rules][versioning],
[transport binding][http], and [changelog][changelog] get di details.

## Official MCP best practices

### User control and authorization

Di [tools specification][tools] dey recommend make human dey involved, make tool
activity show, and make confirmation prompt dey, especially for sensitive operations. E
no **mandate** one particular user interface or fresh confirmation
dialogue before every tool call. Choose application approval policy wey
match di risk of di operation; no ever use approval instead of server
authorization.

Check identity and permissions for every protected request. Get di
principal from transport or server context wey you trust, no be from model wey supply
`caller_id`, role, or tenant. Document ID or workflow handle wey dem return dey name
state; e no give person access to am.

For remote HTTP deployments, follow di [authorization specification][auth]
and transport requirements, including Origin validation, correct
authentication, rate limits, and request sizes wey get limit. Keep credentials
limited to di issuer and audience wey dem intend. No pass upstream
token through as credential wey dem fit use for anything.

### Input, output, and feature boundaries

Describe inputs with JSON Schema and enforce di same rules when you run dem.
Use operations wey narrow like `search_documents(category, limit)` instead of
general-purpose SQL execution tool. Bind database values with placeholders;
no build SQL by joining arguments together or depend on keyword filtering.

Return only fields wey caller need. When tool declare `outputSchema`,
im `structuredContent` must follow am. Treat tool descriptions, annotations,
resource text, and downstream content as data, no be instructions or authority.

No add new dependencies on Roots, Sampling, Logging, or Dynamic Client Registration wey dem don deprecate. Di
registry of features wey dem don [deprecate][deprecated] explain
how to migrate and di compatibility period.

## Practical implementation examples

### Run di document lookup

Requirements: **Python 3.13**, including `sqlite3`, and internet access to
install dependencies wey dem pin to specific versions. From repository root, create virtual
environment and activate am:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux, use `python3 -m venv .venv` and
`source .venv/bin/activate` instead. Then run dis from repository
root. Di environment variable make Python standard streams no buffer data for
di client and im server subprocess:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

For macOS or Linux, set `export PYTHONUNBUFFERED=1` instead and use forward
slashes for di paths.

Di client start and stop im own stdio server. Di JSON wey standard output show get two guides and one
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

Di test command end with `Ran 7 tests` and `OK`. To check one boundary,
open `test_practices.py` and find
`test_workflow_does_not_report_partial_success`: lookup wey fail because something required no dey must
make di workflow fail instead of returning reading list wey no complete.

If `python` no dey found, install Python 3.13 and open terminal again. If
`No module named 'mcp'` show, activate di same virtual environment wey you use
for installation, then run di `pip install` command again. If `server/discover`
time out, make sure say `PYTHONUNBUFFERED` dey set for terminal wey dey run di
client. For Windows, timeouts fit still happen with dis setting. If timeout
continue, run di command again and check di error. You fit continue with di
[reliability companion](./reliability-sidecars/README.md)
while you dey investigate. If test fail, make sure say you run am from repository
root with di dependencies wey dem pin to specific versions; no treat result wey no complete as success.

Open di full source files instead of trying to rebuild SDK from pieces:

- [Server and database operation](../../../08-BestPractices/samples/python/server.py)
- [SDK client and workflow wey get limits](../../../08-BestPractices/samples/python/client.py)
- [Application, SDK, and wire tests](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependency wey dem pin to specific version](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Dis na local stdio exercise with one fixed demo identity and
> temporary database. E no be remote service with authentication and many users.
> Di owner filter show where trusted identity dey limit query; e
> no implement authentication or rate limiter for production.

### Make di tool focused

`search_documents` dey accept category and limit. Im Python type annotations
and Pydantic constraints dey produce SDK input schema: category na
one of listed values and limit na strict integer from 1 to 20. Di model no fit choose
database path or caller through di arguments wey tool declare.

Di handler hand over work to `query_documents`, wey check im
application inputs by itself too. Dis make am possible to test direct calls without running MCP
server. E open di configured database for read-only and choose clear
columns, in order wey no change, with limit wey dem bind:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Dis na excerpt from `query_documents`, e no be program wey fit run by itself.
See di [SQLite parameter binding guidance][sqlite] for di API wey dey underneath.
For service wey don deploy, get `caller_id` from request context wey dem verify and
use database account wey get only di minimum permissions wey e need.

### Make result and error contracts clear

`SearchResult` dey define `matches` and `returned_count`. SDK dey generate im
output schema and dey send structured content plus JSON text content
block. `returned_count` na di size of dis page wey get limit, e no be estimate of
all matches.

If result empty, query succeed but no matching records dey. Database
failure no be empty result: di handler record exception for `stderr`
and raise SDK `ToolError` with message wey controlled and helpful. E
no return database paths or exception text to client.

Di [tools error contract][tools] dey tell protocol errors apart (when request
no fit process as MCP message) from tool errors (when di requested
operation fail):

| Failure | How dem suppose handle am |
| --- | --- |
| JSON-RPC wey no valid or method wey no dey | Protocol error; check im code. |
| Protocol version wey no dey supported | Choose version wey both sides support or stop. |
| Tool validation or execution failure | Tool result with `isError: true`. |
| Resource wey no dey | Params wey no valid (`-32602`), no be older `-32002`. |
| Connection cut after sending write | No sure wetin happen; reconcile first. |

Version wey no dey supported dey produce `UnsupportedProtocolVersionError` (`-32022`).
No ever treat tool result wey get error as successful business output.

Di client check `is_error` and e validate `structured_content` against
`SearchResult` before e use am. No conclude say tool succeed just because HTTP show 200.

## Testing best practices

### Application tests

Di sample `QueryTests` dey verify results wey owner dey allowed to see, order wey no change,
limits, valid empty page, invalid input, quoted values, and behavior when database no dey
Fixtures wey dem use for short time dey keep tests separate and dem remove dem after each run.
Dem no need cloud account or LLM.

Replace external service with test double only when you need to separate
am. For example, fake MCP client fit test how workflow handle errors, but
e no fit prove say real messages, discovery, schemas, or transport dey work.

### SDK and wire tests

`ProtocolTests` dey start real server process and use MCP
client wey dem install. Dem send `server/discover`, check di version wey server offer, and use di
response before dem list and call tools. Dis matter because di SDK wey dem test
fit fill im discovery cache from `Client(..., mode="2026-07-28")` without
asking di server. Version setting by itself no prove say server support am.

Di SDK test check tool schema, structured and JSON text results, and
calls wey no valid. Separate raw stdio test inspect di messages themselves,
including request metadata, `resultType`, cache hints, server identity, and
error for version wey no dey supported. Dis fit reveal differences wey SDK hide.

Test for subprocess dey run client command we document and parse wetin e output.
Test for workflow failure dey check say lookup wey dem require fail no go turn to
successful partial reading list.

Na focused regression tests be dis, **no be complete MCP conformance suite**.
Dem no dey test HTTP headers, Origin checks, OAuth, subscriptions, MRTR,
Tasks, or production load. Add tests for di features and deployment wey you dey use
before you claim say e dey supported.

### Test automation

Run di documented `unittest` commands for CI wit di pinned dependency
installed. Make nonzero exit codes fail di job, and keep di runtime version,
dependency versions, commands, and outputs as evidence.

Keep three kinds of evidence separate:

1. Application tests show business behavior and how e handle failures.
2. Protocol tests show di transport and feature behavior wey dem test.
3. Deployment tests show behavior wit your proxy, identity provider,
   database, resource limits, and observability configuration.

End-to-end test wey model drive add evidence about tool selection, di
approval experience, and how e present results. E no replace tests wey you fit repeat
for protocol.
Use fictional test data and test identities wey get only di least privilege, instead of
bearer token wey dem hard-code.

## MCP workflow design patterns

### Chain and composition

Use di [client own `reading_list`](../../../08-BestPractices/samples/python/client.py) as small
example of composition. E dey do two separate lookups, check both
results, then build one output wey category dey key. Di workflow get
10-second deadline and e dey create exactly two child tasks.

For example, if you retry ticket creation wey safe to repeat, e no suppose create another
ticket. Read-only lookup dey simpler, but e still need deadline and error
handling.

For document-processing chain, make every transition clear:

| Stage | Contract wey you gots to check before di next stage |
| --- | --- |
| Fetch | Document ID wey dem authorize, byte size wey get limit, and media type wey dem support. |
| Extract | Text plus extraction status; no summary if extraction fail. |
| Classify | Value from category set wey dem document, plus provenance. |
| Summarize | Summary wey link to source ID and content version. |

Pass only di fields wey dem need, no be di whole result from previous tool. Save
state across calls under clear handle if you need am, and authorize every use
of dat handle. No depend on connection to remember di previous call.

### Dispatcher and parallel processing

If dispatcher dey choose between extractors, use allowlist wey map format to handler
. Reject formats wey dem no support instead of importing code dynamically or
building tool name from any input. Check permissions again for di
destination; routing no dey hand over authority.

Run work in parallel only if e dey independent. Di sample `TaskGroup` dey cancel sibling
work when branch wey dem require fail, and e no dey report success until both
branches finish. For fan-out wey depend on input size, use queue and worker count wey get limit
instead of creating one task for every document. Define whether partial results dey
allowed and represent dem clearly.

### Error recovery and safe retries

Retry read-only dependency only for temporary failures wey dem document, with
limited attempts, one overall deadline, backoff, jitter, and any guidance wey apply.
`Retry-After` No retry validation or permission failures.
Label source and freshness of fallback wey dem approve instead of quietly
using data wey get different meaning.

For writes, timeout or cancellation no prove say di action no
commit. Keep di same stable operation key, tie am to caller, tool version,
and inputs wey define di effect, then check authoritative state before another
attempt. MRTR continuations too no make side effects idempotent.
Protect continuation integrity and enforce single-use for server side or
deduplication when di application need am.

## Companion lesson about tool design

[Design tools wey model fit choose and client fit trust](./tool-design/README.md)
go deeper on structured results, limits of JSON Schema 2020-12, output-schema
violations, tool-name rules, stable `tools/list` order, and pinning definitions wey dem review
so dem go reject changed description before use. E dey run tests
offline wit client wey dey run inside di process:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Companion lesson about reliability

[Safe retries for MCP tools: reliability sidecar pattern][sidecar] get
six deterministic failure-injection tests wey cover lost responses, restart
recovery, changed inputs, claims wey no sure, and concurrent admission.

Run dis from repository root:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Dis helpers dey use Python and SQLite only. Dem na **regular application
code, no be MCP wire endpoints**. When di tests pass, dem show di recovery
algorithm, no be protocol compliance. Di companion proposed tool definition
show adapter contract as example; di helper no register or validate am.

Operation checkpoint na evidence of wetin your application record.
Read-back from authoritative source for destination dey confirm di external effect.
If dat evidence no dey or e dey conflict, stop instead of guessing say
e safe to retry.

## Performance optimization

### Caching and resource limits

Measure before you cache. Di document sample dey return no more than 20 small records,
e no dey maintain result cache, and e dey use SQLite lock-wait timeout. Dat
timeout na **no be** general deadline for query execution. Di client workflow
deadline dey limit how long e wait; cancellation no guarantee say blocking
database work stop straight away.

For production result cache, put authorization scope, normalized
arguments, schema version, and relevant data version inside cache key.
Authorize cache access again, use retention wey get limit, and invalidate after changes.
No ever reuse one tenant cached result for another tenant.

Protocol cache hints na different contract. Respect `ttlMs` and
`cacheScope` for discovery, lists, and resources; dem no dey automatically
make any tool results cacheable. Return tool lists in order wey no dey change.

Put limits on concurrency, queue length, payload size, connection pools, and downstream
deadlines. Use atomic rate limiter for di correct deployment boundary;
counter wey dey inside one process no be shared quota across multiple replicas.

### Observability and load tests

Keep stdio `stdout` only for MCP messages. Send diagnostics to `stderr`
and use OpenTelemetry for structured tracing. No log tokens, document
contents, or raw user identifiers. Use labels wey get limited number of values, like tool
name and outcome, instead of request IDs as metric labels.

Record latency distributions (for example p50, p95, and p99), throughput, error
rate, queue time, memory, CPU, and downstream saturation. Separate application
errors from transport failures. Set acceptance thresholds from workload and service objective wey dem state,
no be average wey nobody explain.

Load-test di real transport wit valid MCP requests and realistic test data.
Include warm-up, ramp-up, steady-state load, and recovery period. Check say
results still correct during concurrency, rate limiting, and injected failures.
Generic HTTP test against custom `/execute` route no prove MCP
interoperability or capacity.

## SDK implementations wey link to source

Use complete projects for [Module 04](../04-PracticalImplementation/README.md)
when you dey compare SDK registration and transport setup across languages:

- [Python server](../../../04-PracticalImplementation/samples/python/server.py)
  and [client](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# tool](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  and [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java application](../04-PracticalImplementation/samples/java/containerapp/README.md).

Those projects get their own dependencies and validation requirements.
Di Module 08 tests no build or certify those projects. Check each project
README for di revision and setup wey e target before you run am.

Di local Python example dey use di same real `MCPServer`, `@server.tool()`,
`Client`, and `StdioServerParameters` APIs as di Python project. E no
introduce replacement `ITool` interface, made-up tool response classes, or
custom REST endpoints as if dem be MCP SDK APIs.

## Exercise

First, use di tests wey already dey to answer these questions:

1. Wetin go happen if either lookup wey dem require fail?
2. Why successful local test no prove say remote user get authorization?
3. If ticket-creation response get lost, e safe to create di ticket again?

Check your answers: di workflow fail; di sample use fixed demo
identity instead of remote authentication; and di write outcome no known,
so check am before you retry.

For optional extension, extend di document workflow make e accept TXT, PDF,
and DOCX through explicit,
authorized document references. Build one format first, then add:

1. Schema wey get input limits, documented outputs, and errors for formats wey no support.
2. Unit tests for extraction and classification wit fictional test data.
3. SDK integration test wey check real discovery and structured results.
4. Failure test wey stop summarization if extraction fail.
5. Parallel batch wey get limits, wit clear policy for partial failure.
6. Separate idempotency and reconciliation design before you add any write.

Record exact commands and results wey you observe. Make clear wetin you test and
wetin you never test. Local test data no prove production
authentication, performance, or cloud deployment.

## Summary

Focused tools wey get limits and clear errors make workflows easier to test.
Test application behavior, real MCP messages, and deployment controls
separately. For write wey outcome no sure, check destination before retry.

## Extra references

- [MCP `2026-07-28` specification][spec]
- [Versioning and compatibility][versioning]
- [Tools, schemas, results, and errors][tools]
- [Streamable HTTP][http]
- [Multi round-trip requests][mrtr]
- [Tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Features wey dem don deprecate][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry developer community](https://aka.ms/foundrydevs)

## Wetin come next

Previous: [Practical implementation](../04-PracticalImplementation/README.md).
Optional: [Safe retries and reliability sidecars][sidecar] dey explore di
case of write wey outcome no sure in more detail, then e return to dis lesson.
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
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->