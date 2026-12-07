# Protocol features in a stateless MCP application

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
All executable Python examples use **3.13.17** and the official `mcp` SDK
**2.3.0**. Install [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) for
`pytest` **9.2.0** and the pinned dependency set.

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md),
then prepare the [local test environment](../README.md#run-and-validate).
Time to live (TTL) indicates how long a cached result may be reused.
JSON-RPC is the message format used for requests, responses, and errors.
Server-sent events (SSE) carry server events over HTTP.

## Learning objectives

- Discover server capabilities without an initialization handshake.
- Exercise tools, resources, resource templates, and prompts.
- Report request-scoped progress and clean up cancelled work.
- Complete a multi round-trip request (MRTR).
- Distinguish protocol errors from tool execution failures.
- Apply current cache hints, logging rules, and extension boundaries.

## Run the real examples

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

The [server](../../../../05-AdvancedTopics/samples/advanced_server.py) and
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) are the executable source for this
lesson. The client launches a real stdio subprocess with `sys.executable`,
uses `Client(..., mode="2026-07-28")`, and calls discovery, tool listing,
resource reading, prompt retrieval, and an eliciting tool. It doesn't call
`initialize()` or advertise Roots, Sampling, or Logging.

The client prints `Protocol: 2026-07-28 complete`, a tool list, the resource,
and results from the brief and observation tools. The test command reports a
pass/fail summary. If the `mcp` import fails, activate the environment from
the [module setup](../README.md#run-and-validate) and run the commands again.

## Discovery and request metadata

`server/discover` advertises supported versions, capabilities, and server
identity. Each request independently carries its version and client
capabilities in `_meta`; identifying the client is recommended. The SDK
stamps these fields. Discovery isn't an authenticated session or permission
grant. Don't trust client identity metadata as proof of the caller.

The client explicitly calls `client.session.send_discover("2026-07-28")`,
validates the returned `DiscoverResult`, and adopts it. In SDK 2.3.0, forcing a
modern mode can prepopulate synthetic discovery; merely calling
`session.discover()` afterward doesn't prove that a wire probe occurred.
Adopting the real result updates local metadata without creating a protocol
session.

Successful ordinary results carry `resultType: "complete"`. Discovery,
listings, resource reads, and resource-template listings also carry `ttlMs`
and `cacheScope`. A zero TTL means no freshness reuse. Private cached data
must remain scoped to its authorized caller, even if a resource URI matches.
Return a deterministic tool ordering; it needn't be alphabetical.

## MRTR

The `prepare_brief` tool needs a non-sensitive audience choice:

1. The client calls the tool with a topic.
2. The server checks the client's elicitation capability and returns an
   `InputRequiredResult` with an `elicitation/create` request and object schema.
3. The client gathers the audience and retries the same tool with
   `inputResponses`, using a new JSON-RPC request ID.
4. The server reads `ctx.input_responses`, validates the answer, and returns
   the completed brief.

The high-level `Client` handles retries through its callback. The test also
uses `client.session.call_tool(..., allow_input_required=True)` to inspect the
interim result and supply the response explicitly. SDK 2.3.0's legacy
`ctx.elicit()` back-channel helper is deliberately **not** used by the modern
server. No work with side effects happens before the answer is validated.

An opaque `requestState`, when present, must be echoed unchanged. Protect
server state that affects access or business logic with integrity, principal,
request-parameter, and expiry binding. One-time actions also need server-side
replay protection. This read-only audience example needs no continuation
state and doesn't treat elicitation as authentication or action approval.

## Progress and cancellation

`stream_observations` processes a bounded synthetic batch. Each completed
record produces `ctx.report_progress(...)`; the result is returned only when
the batch is complete. A client supplies a progress callback to receive these
request-scoped notifications.

Use cancellation-aware awaits, bounded batches, deadlines, and `finally`
cleanup. Don't catch `BaseException` or suppress cancellation. Cancelling an
MCP request doesn't roll back a downstream write. Before retrying a broken
request, decide whether the application needs an idempotency key.

Long-lived change notifications belong to `subscriptions/listen`, an opted-in
POST-response stream, not a standalone GET or a session-wide SSE channel.
Progress for one operation stays on that operation's response stream.

## Resources, prompts, and errors

The server provides `lesson://catalog`, the template
`lesson://documents/{document}`, and `review_evidence`. The document parameter
is allowlisted rather than interpreted as a filesystem path. A prompt
creates suggested model input; it isn't executable authorization policy.

| Failure | Current handling |
| --- | --- |
| Unsupported version | JSON-RPC `-32022`, with supported versions |
| HTTP routing/header mismatch | JSON-RPC `-32020` |
| Missing required capability | JSON-RPC `-32021` |
| Missing resource or invalid parameters | JSON-RPC `-32602` |
| Unknown method | JSON-RPC `-32601` |
| Tool validation/provider failure | Tool result with `isError: true` |

Over Streamable HTTP, the status code carries part of the answer:

- An unsupported method, such as the removed `ping`, returns HTTP `404` with
  `-32601`. That differs from a bare `404` from an endpoint that doesn't speak
  MCP at all.
- An accepted notification POST returns `202 Accepted` with no body. July core
  defines no client notification an HTTP client needs to send; to cancel an
  HTTP request, close its response.
- When a call emits progress before it finishes, the server commits a
  `text/event-stream` response. Servers SHOULD send `X-Accel-Buffering: no` so
  proxies don't buffer it, and periodic SSE comments keep it alive. A call that
  emits nothing returns plain JSON.

`test_http_request_contract_and_boundary` and
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
in [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) check each case.

Raise the SDK's `ToolError` for expected tool failures; don't return an
apparently successful string beginning with "Error". Don't expose provider
URLs containing keys, tokens, or raw exception payloads.

## Logging and extensions

Write operational logs to stderr for stdio, never stdout. Prefer
OpenTelemetry for deployed telemetry. Protocol Logging is deprecated; if
maintaining it, set `io.modelcontextprotocol/logLevel` on **each** requesting
call and emit no protocol message for calls that omit it. `logging/setLevel`
and `ping` are removed.

Long-running Tasks moved out of the core into the
[Tasks extension](https://modelcontextprotocol.io/extensions/tasks).
Negotiate extension support explicitly. Don't copy former experimental
`tasks/result` or `tasks/list` examples into a current implementation. This
bounded core sample doesn't advertise Tasks.

## Exercise

Inspect the raw MRTR result in the test. Decline the elicitation and confirm
that no brief is returned. Add a cancellation test around a provider operation
you control, including its resource cleanup, rather than assuming cancellation
undoes an external action.

## Check and recap

Does an `input_required` result authorize a side effect? No. It requests
additional input; authorization and any required approval remain separate.
Discovery describes capabilities, and each current request carries its own
metadata rather than relying on a protocol session.

## References

- [Revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK source at v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## What's next

**Previous:** [custom transport](../mcp-transport/README.md) ·
**Next:** [adversarial multi-agent reasoning](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->