# Protocol features wey dey inside stateless MCP application

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
All Python examples wey person fit run dey use **3.13.17** and di official `mcp` SDK
**2.3.0**. Install [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) for
`pytest` **9.2.0** and di dependency set wey dem pin.

**Stage 5 · Advanced · E go take about 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md),
then prepare di [local test environment](../README.md#run-and-validate).
Time to live (TTL) show how long person fit reuse one cached result.
JSON-RPC na di message format wey dem dey use for requests, responses, and errors.
Server-sent events (SSE) dey carry server events through HTTP.

## Learning objectives

- Find out wetin server fit do without initialization handshake.
- Try tools, resources, resource templates, and prompts.
- Report progress wey concern one request, and clean up work wey dem cancel.
- Complete request wey get plenty round trips (MRTR).
- Know di difference between protocol errors and tool execution failures.
- Use current cache hints, logging rules, and extension boundaries.

## Run di real examples

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Di [server](../../../../05-AdvancedTopics/samples/advanced_server.py) and di
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) na di executable source for dis
lesson. Di client dey start real stdio subprocess wey `sys.executable`,
dey use `Client(..., mode="2026-07-28")`, and e dey call discovery, tool listing,
resource reading, prompt retrieval, and one tool wey dey ask for more input. E no dey call
`initialize()` or advertise Roots, Sampling, or Logging.

Di client dey print `Protocol: 2026-07-28 complete`, one tool list, di resource,
and results from di brief and observation tools. Di test command dey show
pass/fail summary. If di `mcp` import no work, activate di environment from
di [module setup](../README.md#run-and-validate) and run di commands again.

## Discovery and request metadata

`server/discover` dey advertise supported versions, capabilities, and server
identity. Each request carry its version and client capabilities by itself
inside `_meta`; e good make di client identify itself. Di SDK
dey add these fields. Discovery no be authenticated session or permission
grant. No trust client identity metadata as proof of who dey make di call.

Di client call `client.session.send_discover("2026-07-28")`,
dey check di returned `DiscoverResult`, and e dey use am. For SDK 2.3.0, forcing
modern mode fit fill discovery data wey no be real; just calling
`session.discover()` after dat no prove say wire probe happen.
Using di real result dey update local metadata without creating protocol
session.

Normal successful results get `resultType: "complete"`. Discovery,
listings, resource reads, and resource-template listings too get `ttlMs`
and `cacheScope`. Zero TTL mean say make nobody reuse am as fresh. Private cached data
must remain tied to di caller wey get authorization, even if resource URI match.
Return tool order wey no dey change; e no need follow alphabet order.

## MRTR

Di `prepare_brief` tool need one choice of audience wey no sensitive:

1. Di client call di tool with one topic.
2. Di server check di client elicitation capability, then e return one
   `InputRequiredResult` with one `elicitation/create` request and object schema.
3. Di client collect di audience, then e call di same tool again with
   `inputResponses`, using new JSON-RPC request ID.
4. Di server read `ctx.input_responses`, check say di answer valid, then return
   di completed brief.

Di high-level `Client` dey handle retries through its callback. Di test too
dey use `client.session.call_tool(..., allow_input_required=True)` to inspect di
result wey no be final yet, and give di response directly. SDK 2.3.0 legacy
`ctx.elicit()` back-channel helper no dey **used** by di modern
server. No work wey get side effect happen before dem check di answer.

One opaque `requestState`, if e dey, must return exactly as e be. Protect
server state wey affect access or business logic with integrity, principal,
request-parameter, and expiry binding. Actions wey dem fit do only once need server-side
replay protection too. Dis read-only audience example no need continuation
state, and e no treat elicitation as authentication or approval to act.

## Progress and cancellation

`stream_observations` dey process one synthetic batch wey get limit. Each completed
record dey produce `ctx.report_progress(...)`; dem go return di result only when
di batch don complete. Client fit provide progress callback to receive these
notifications wey concern dat request.

Use awaits wey cancellation fit affect, batches wey get limits, deadlines, and `finally`
cleanup. No catch `BaseException` or suppress cancellation. Cancelling one
MCP request no dey undo one downstream write. Before you retry broken
request, decide whether di application need idempotency key.

Long-time change notifications belong to `subscriptions/listen`, one stream wey opt-in
after POST response, no be standalone GET or SSE channel wey cover whole session.
Progress for one operation dey stay on dat operation response stream.

## Resources, prompts, and errors

Di server dey provide `lesson://catalog`, di template
`lesson://documents/{document}`, and `review_evidence`. Dem dey allowlist di document parameter, instead of treating am like filesystem path. One prompt
dey create model input suggestions; e no be executable authorization policy.
Failure

| Handling wey dem dey use now | Unsupported version |
| --- | --- |
| JSON-RPC | , with versions wey dem support `-32022`HTTP routing |
| header no match/JSON-RPC | Required capability no dey `-32020` |
| JSON-RPC | Resource no dey or parameters no valid `-32021` |
| JSON-RPC | Method no dey known `-32602` |
| Tool validation | provider failure `-32601` |
| Tool result with/For Streamable HTTP, di status code carry part of di answer: | One method wey dem no support, like di removed `isError: true` |

, dey return HTTP

- with `ping`. Dis one different from just `404` from endpoint wey no support
  `-32601`MCP at all. `404` One notification POST wey dem accept dey return
  with no body. July core
- no define any client notification wey HTTP client need send; to cancel one `202 Accepted` HTTP request, close its response.
  When one call send progress before e finish, di server commit
  response. Servers SHOULD send
- so
  `text/event-stream` proxies no go hold am, and SSE comments wey dem send from time to time dey keep am alive. One call wey `X-Accel-Buffering: no` no send anything dey return plain JSON.
  and
  inside

`test_http_request_contract_and_boundary` tests
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
.py [dey check each case./test_advancedRaise di SDK](../../../../05-AdvancedTopics/tests/test_advanced.py) for tool failures wey dem expect; no return string wey look successful but start with "Error". No show provider

URLs wey get keys, tokens, or raw exception payloads. `ToolError` Logging and extensions
Write operational logs to stderr for stdio, no use stdout. For deployed telemetry, use
OpenTelemetry instead. Protocol Logging don deprecated; if

## you still dey maintain am, set

on
every
requesting `io.modelcontextprotocol/logLevel` call, and no send protocol message for calls wey no include am. **and** don remove dem.
Long-running Tasks don move from core go inside di `logging/setLevel`
Tasks extension `ping` Negotiate extension support directly. No copy former experimental

or
[examples enter current implementation. Dis](https://modelcontextprotocol.io/extensions/tasks).
sample wey get limit no advertise Tasks.
`tasks/result` Exercise `tasks/list` Inspect di raw MRTR result for di test. Decline di elicitation and confirm
say dem no return any brief. Add cancellation test around provider operation

## wey you control, including how e clean up its resources; no just assume say cancellation

go undo external action.
Check and recap
Does an
result give permission for side effect? No. E dey ask for

## more input; authorization and any approval wey dem need still dey separate.

Discovery dey describe capabilities, and each current request carry its own `input_required` metadata instead of depending on protocol session.
References
Revision changelog
MRTR

## Python SDK source at v2.3.0

- [Wetin come next](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Previous](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [custom transport](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Next

**adversarial multi-agent reasoning:** [Previous](../mcp-transport/README.md) ·
**custom transport:** [Next](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->