# Process real-time data through MCP

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Runnable examples use Python **3.13.17** and `mcp` **2.3.0** from
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
A broker is a service that receives and distributes events between applications.
A Pulsar subscription defines how consumers share and acknowledge messages.
Server-sent events (SSE) are a way for a server to send events over HTTP.

## Learning objectives

- Distinguish broker data streaming from MCP response streaming.
- Process a bounded event batch with request-scoped progress.
- Apply backpressure, cancellation, ordering, and replay policies.
- Choose between a task handle, a subscription, and request progress, and
  recover from each one's failure.
- Design a Kafka/Pulsar integration behind an interoperable MCP endpoint.

## Run the example

Start with `stream_observations` in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). It processes 1-10
synthetic observations, reports progress after each one, and returns a final
structured result. The synthetic values are explicit fixtures, not a
production fallback when a broker fails.

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

The test calls through the official SDK, verifies observation order and the
three progress updates, and checks the final `resultType: "complete"`.
In the client output, look for a result containing three observations with
sequence values `0`, `1`, and `2`. If the Python import fails, activate the
environment from the [module setup](../README.md#run-and-validate).
The [queue adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrates bounded
one-message queues and deterministic transport cleanup.

## Three different streams

| Stream | Purpose | Lifetime |
| --- | --- | --- |
| Broker topic | Durable events and checkpoints | Independent of MCP |
| Tool response/progress | Report work for one operation | That request |
| `subscriptions/listen` | Opted-in change notifications | One POST stream |

Don't send arbitrary telemetry as MCP resource-change notifications or keep
a tool request open forever as a generic broker subscription. Expose bounded
queries, snapshots, or server-minted cursor handles appropriate to the
application. Handles must expire, be revocable, and be authorized on every use.

MCP has no connection-wide initialization or protocol session. A broken
response stream loses its in-flight request; current Streamable HTTP doesn't
resume through SSE event IDs or `Last-Event-ID`. An application cursor can
support deliberate replay, but it isn't transport resumability.

## Ask again later, tell me when it changes, or tell me how it's going

When a client can't simply wait for a reply, it's asking one of three
questions. MCP 2026-07-28 answers each one with a different mechanism, and each
one fails differently. Choose by the question you're asking, not by the word
"streaming":

| Pattern | MCP mechanism | Stream it uses | Who starts it | What happens on failure | What the client does next | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Ask again later** | The Tasks extension, `io.modelcontextprotocol/tasks`. It's a Beta extension that you opt into, not core protocol. A call returns a task handle; you then use `tasks/get`, `tasks/update`, and `tasks/cancel`. | None held open. Each poll is a short request with its own response. | The client declares the extension. The server decides, per request, whether to return a handle. | Another caller's `tasks/get` gets `-32602`. A `tasks/cancel` is acknowledged while the task is still `working`. | Keep the task ID in durable storage, and poll at `pollIntervalMs` until the task reaches a terminal status. | [Tasks lab](../mcp-tasks/README.md#run-the-lab) |
| **Tell me when the catalog changes** | Core `subscriptions/listen`, with filters such as `toolsListChanged` or `resourceSubscriptions`, an acknowledgment, and notifications tagged with the subscription ID. | The listen request's own long-lived response stream. | The client, by naming the notification types it wants. | The stream ends without a `subscriptions/listen` result. A change made while it was down isn't replayed. | Listen again with a new request ID, wait for the new acknowledgment, then re-read what you depend on. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Tell me how this request is going** | Core `notifications/progress`, matched by the `progressToken` that the request sent in `_meta`. | The response stream of that one request. | The client, by sending a `progressToken`. The server chooses whether to report. | The reply is lost after progress reached 2 of 2. Nothing resumes the stream or redelivers the reply. | Re-read to learn the outcome, or send a new request with a new request ID. Send an operation key with a write. | [Subscriptions lab, call stream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

You can use them together. The subscriptions lab keeps a listen stream open
while it calls a tool that reports progress, and the client tells the two
apart by `subscriptionId` and `progressToken`.

### Capture and check the traces

Each failure trace below comes from a real run of the labs' own server code,
not a hand-written example. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) runs
each scenario in a separate Python process, records every message, and injects
one failure. From `05-AdvancedTopics/mcp-realtimestreaming/traces`, run:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` reruns both labs and compares a fresh capture with the saved
fixtures. It prints `Checked 3 fixtures: a fresh capture of each lab matches.`
Run the script without `--check` to rewrite the fixtures after a lab changes.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) reads only the saved fixtures, so it
needs no network. It ends with `Ran 19 tests` and `OK`, and each test is
named for the claim it checks, such as
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Each excerpt is condensed to one line per message:

- `->` is client to server, `<-` is server to client, and `XX` is a server
  message that the test relay dropped.
- `#` lines show what the client app saw, or a step the lab took.
- The excerpts omit `jsonrpc`, the per-request `_meta` (protocol version,
  client info, and capabilities), cache hints, TTLs, task timestamps,
  `isError: false`, content `type`, and a resource's `uri` and `mimeType` in
  read results. They also omit the `server/discover` and `tools/list`
  exchanges. They keep `progressToken` and the subscription ID. The fixtures
  have every message, and `test_readme_excerpts_come_from_the_fixtures`
  checks every excerpt line against them.

### Failure trace: ask again later

Source: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
captured from the [Python Tasks lab](../mcp-tasks/solution/python/README.md)
over Streamable HTTP in memory. Each `->` and `<-` pair is one POST and its
HTTP response. Alice and Bob are separate clients with their own bearer
tokens, so each one starts at request ID 1 with `server/discover`. `<taskId>`
replaces the random task ID, and the fixture never records the `Authorization`
header.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**What it shows:** a task handle isn't a credential, and a cancel
acknowledgment isn't the end of the work. Bob is refused, and Alice's task
stays `working` until a later poll shows `cancelled`.

In a `tasks/get` reply, `resultType: "complete"` describes the reply itself,
and `status` describes the task. These rules come from the
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Task cancellation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "On success, the server **MUST** acknowledge the request with an empty
  result." The task's observable status "**MAY** remain `working` (or some
  other non-terminal status) after the ack". "Cancellation is
  **cooperative**: The request signals intent, and the server decides whether
  and when to honor it."
- [Security considerations](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "Servers **MUST** perform authentication and authorization checks on each
  task-related request to ensure that the client has permission to access a
  task."
- [Task polling](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "Clients **SHOULD** persist task IDs to durable storage so that polling can
  resume after a crash or restart."

For an "Invalid or nonexistent `taskId`", the spec's
[protocol errors](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
say "Servers **MUST** return this error for `tasks/get`", meaning `-32602`. The
spec doesn't define an error for another caller's task. Returning that same
`-32602` is the lab's
[practice](../mcp-tasks/README.md#practice-in-this-lab), so a caller can't
learn whether someone else's task exists. The spec also lets a client stop
polling once it invokes `tasks/cancel`. If the outcome matters to you, keep
polling: the work can still finish as `completed`.

### Failure trace: tell me when the catalog changes

Source:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
captured from the [subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md)
over the official SDK's in-memory streams, which carry the same messages as
stdio. `A`, `writer`, and `B` are three client connections to one server and
one board. The request IDs are the SDK's own, and nothing is masked.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**What it shows:** the new listen stream gets a new ID and a new
acknowledgment, but not the change it missed. The client learns about
`Missed during disconnect` only by re-reading the board, which moved from
revision 0 to revision 1.

These rules come from the
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
page:

- [Acknowledgment](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "The server **MUST** send `notifications/subscriptions/acknowledged` as the
  first message carrying the subscription's ID in `_meta` under
  `io.modelcontextprotocol/subscriptionId`".
- [Graceful closure](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  a transport that closes without the completion result "indicates an
  unexpected disconnect, which the client **MAY** treat as a trigger to
  reconnect." On stdio, "the client **MUST** re-send `subscriptions/listen` to
  re-establish its subscriptions — the server holds no subscription state
  across reconnections."

Nothing on the new stream redelivers the missed change, so re-reading after
the new acknowledgment is how the client catches up. The lab subscribes to one
resource's updates. The `toolsListChanged`, `promptsListChanged`, and
`resourcesListChanged` filters use the same listen stream, acknowledgment, and
recovery, but this trace doesn't exercise them.

### Failure trace: tell me how this request is going

Source: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
captured from the subscriptions lab's `import_tasks` and `add_task` tools over
the same in-memory streams. Connection `C` already has listen stream
`listen-1` open. The relay drops two replies: the `import_tasks` result after
both progress notifications, and the reply to a keyed `add_task`. The SDK's
one-second timeout then reports `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**What it shows:** progress reached 2 of 2, but the reply never arrived, so
progress told the client that work was happening, not how it ended. The client
learns the import's outcome by reading, and retries the write as a new request
(ID 4, not 3) with the same operation key, which the server doesn't apply
twice.

These rules come from the specification:

- [Changelog, major change 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Request-scoped notifications such as `notifications/progress` and
  `notifications/message` continue to flow on the response stream of the
  request they relate to, not the `subscriptions/listen` stream".
- [Changelog, major change 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "A broken response stream loses the in-flight request; clients **MUST**
  re-issue it as a new request with a new request ID".
- [Progress](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Progress notifications **MUST** stop after completion".
- [Cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  on stdio, "The client **MUST** send a `notifications/cancelled`
  notification referencing the request ID." On Streamable HTTP, "Closing the
  SSE response stream is the cancellation signal."

On these in-memory streams, as on stdio, the listen update and the progress
share one channel; `subscriptionId` and `progressToken` keep them apart. On
Streamable HTTP, the progress would travel on the `tools/call` POST's own SSE
response stream. `-32001` is the Python SDK's timeout code, not a spec error:
the changelog leaves `-32000` to `-32019` implementation-defined. The
`operation_key` argument is the lab's engineering practice, not a protocol
feature; see [reliability sidecars](../../08-BestPractices/reliability-sidecars/README.md).

## Connect Kafka or Pulsar behind a tool

Keep the standard MCP server as the public interface and use a broker
consumer internally. For Kafka, define topic/partition authorization,
consumer-group ownership, offset commits, and duplicate handling. For Pulsar,
define subscription type, acknowledgements, negative acknowledgements, and
redelivery policy. Don't use a model-supplied topic or subscription to escape
an allowlist.

Bound internal queues and use backpressure rather than unbounded memory.
Propagate deadlines and cancellation, and close consumers in lifecycle
cleanup. Separate receipt acknowledgement from successful processing.
Record a safe checkpoint only after your application invariant is satisfied.
Neither MCP nor a broker automatically makes a side effect exactly-once.

For IoT, use event time and tolerate late readings. For financial or operational
decisions, don't equate low latency with correctness; define stale-data and
out-of-order policies. For analytics, separate replay/backfill workloads from
interactive requests and protect shared quotas.

## Exercise and evidence limits

Replace the synthetic observation producer with a broker you control, keeping
the bounded tool interface. Test duplicate and out-of-order events, consumer
failure, an expired cursor, cancellation, and a full internal queue. Measure
end-to-end event age as well as request latency.

The local example exercises the MCP boundary; it doesn't establish live
Kafka/Pulsar connectivity, durable replay, cloud deployment, throughput, or a
complete event-processing platform. Test those with provisioned brokers.

The failure traces use in-memory transports and a fake clock. They don't show
a real network drop, a Streamable HTTP response stream breaking partway
through progress, or the C# Tasks lab.

## Check and recap

Is the progress stream from one tool call a durable broker subscription?
No. It belongs to that request; durable replay and checkpoints are separate
application and broker concerns. The local example processes a bounded
synthetic batch, not live events.

A server acknowledged your `tasks/cancel`. Has the work stopped? Not
necessarily. Cancellation is cooperative, so keep polling if the outcome
matters. And if your listen stream drops, listen again and re-read: the new
stream won't replay what you missed.

## What's next

**Previous:** [web search](../web-search-mcp/README.md) ·
**Next:** [real-time web search](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->