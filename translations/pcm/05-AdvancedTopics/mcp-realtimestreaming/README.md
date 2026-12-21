# Process real-time data through MCP

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Examples wey person fit run dey use Python **3.13.17** and `mcp` **2.3.0** from
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
Broker na service wey dey receive and distribute events between applications.
Pulsar subscription dey define how consumers share and acknowledge messages.
Server-sent events (SSE) na one way wey server fit use send events over HTTP.

## Wetin you go learn

- Know the difference between broker data streaming and MCP response streaming.
- Process event batch wey get limit, with progress wey dey apply to one request.
- Use backpressure, cancellation, ordering, and replay policies.
- Choose between task handle, subscription, and request progress, and
  recover from the failure wey each one fit get.
- Design Kafka/Pulsar integration behind MCP endpoint wey different systems fit work with.

## Run the example

Start with `stream_observations` inside
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). E dey process 1-10
synthetic observations, report progress after each one, and return final
structured result. The synthetic values na fixtures wey dem set clearly, no be
production fallback when broker fail.

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

The test dey call through the official SDK, check say observation order and the
three progress updates correct, and check the final `resultType: "complete"`.
For the client output, look for result wey get three observations with
sequence values `0`, `1`, and `2`. If Python import fail, activate the
environment from the [module setup](../README.md#run-and-validate).
The [queue adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) dey show bounded
one-message queues and transport cleanup wey dey happen in predictable way.

## Three different streams

| Stream | Purpose | How long e last |
| --- | --- | --- |
| Broker topic | Durable events and checkpoints | E dey independent from MCP |
| Tool response/progress | Report the work for one operation | That request |
| `subscriptions/listen` | Change notifications wey person opt into | One POST stream |

No send random telemetry as MCP resource-change notifications or keep
tool request open forever as general broker subscription. Expose bounded
queries, snapshots, or cursor handles wey server create, as the
application need am. Handles gats expire, fit revoke, and authorization gats happen every time dem use am.

MCP no get initialization or protocol session wey cover the whole connection. If
response stream break, the request wey dey happen at that time go lost; current Streamable HTTP no
resume through SSE event IDs or `Last-Event-ID`. Application cursor fit
support replay wey person choose to do, but e no mean say transport fit resume.

## Ask again later, tell me when e change, or tell me how e dey go

When client no fit just wait for reply, e dey ask one of three
questions. MCP 2026-07-28 answer each one with different mechanism, and each
one fit fail for different way. Choose based on the question wey you dey ask, no be based on the word
“streaming”:

| Pattern | MCP mechanism | Stream wey e use | Who start am | Wetin go happen if e fail | Wetin the client go do next | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Ask again later** | The Tasks extension, `io.modelcontextprotocol/tasks`. Na Beta extension wey you gats opt into, e no be core protocol. A call dey return task handle; then you go use `tasks/get`, `tasks/update`, and `tasks/cancel`. | No stream dey stay open. Each poll na short request with im own response. | The client declare the extension. The server decide, for each request, whether to return handle. | Another caller im `tasks/get` dey get `-32602`. A `tasks/cancel` dey get acknowledgment while the task still dey `working`. | Keep the task ID for durable storage, and poll at `pollIntervalMs` until the task reach final status. | [Tasks lab](../mcp-tasks/README.md#run-the-lab) |
| **Tell me when the catalog change** | Core `subscriptions/listen`, with filters like `toolsListChanged` or `resourceSubscriptions`, acknowledgment, and notifications wey get the subscription ID. | The listen request im own response stream wey stay open for long. | The client, by naming the notification types wey e want. | The stream end without `subscriptions/listen` result. Change wey happen while the client no dey connected no go replay. | Listen again with new request ID, wait for the new acknowledgment, then read again wetin you depend on. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Tell me how this request dey go** | Core `notifications/progress`, matched by the `progressToken` wey the request send inside `_meta`. | The response stream for that one request. | The client, by sending a `progressToken`. The server choose whether to report am. | The reply lost after progress reach 2 of 2. Nothing go resume the stream or send the reply again. | Read again to know wetin happen, or send new request with new request ID. Send operation key with any write. | [Subscriptions lab, call stream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

You fit use dem together. The subscriptions lab keep one listen stream open
while e dey call tool wey dey report progress, and the client fit tell the two
apart through `subscriptionId` and `progressToken`.

### Capture and check the traces

Each failure trace wey follow come from real run of the labs' own server code,
no be example wey person write by hand. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) dey run
each scenario for separate Python process, record every message, and cause
one failure. From `05-AdvancedTopics/mcp-realtimestreaming/traces`, run:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` dey run both labs again and compare fresh capture with the saved
fixtures. E dey print `Checked 3 fixtures: a fresh capture of each lab matches.`
Run the script without `--check` to rewrite the fixtures after lab change.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) dey read only the saved fixtures, so e
no need network. E end with `Ran 19 tests` and `OK`, and each test get
name wey show the claim wey e dey check, like
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Each excerpt don reduce to one line for each message:

- `->` na client-to-server, `<-` na server-to-client, and `XX` na server
  message wey the test relay drop.
- `#` lines show wetin the client app see, or step wey the lab take.
- The excerpts no include `jsonrpc`, the per-request `_meta` (protocol version,
  client info, and capabilities), cache hints, TTLs, task timestamps,
  `isError: false`, content `type`, and resource `uri` and `mimeType` for
  read results. Dem also no include the `server/discover` and `tools/list`
  exchanges. Dem keep `progressToken` and the subscription ID. The fixtures
  get every message, and `test_readme_excerpts_come_from_the_fixtures`
  dey check every excerpt line against dem.

### Failure trace: ask again later

Source: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
wey dem capture from the [Python Tasks lab](../mcp-tasks/solution/python/README.md)
over Streamable HTTP wey dey run in memory. Each `->` and `<-` pair na one POST and im
HTTP response. Alice and Bob na separate clients with their own bearer
tokens, so each one start at request ID 1 with `server/discover`. `<taskId>`
dey replace the random task ID, and the fixture no ever record the `Authorization`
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

**Wetin e show:** task handle no be credential, and cancel
acknowledgment no mean say the work don finish. Bob no get permission, and Alice im task
remain `working` until later poll show `cancelled`.

Inside `tasks/get` reply, `resultType: "complete"` dey describe the reply itself,
and `status` dey describe the task. These rules come from the
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Task cancellation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “If e succeed, the server **MUST** acknowledge the request with empty
  result.” The task status wey people fit see "**MAY** remain `working` (or some
  other status wey no be final) after the ack.” “Cancellation na
  **cooperative**: The request show say person get the intention, and the server decide whether
  and when to follow am.”
- [Security considerations](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “Servers **MUST** do authentication and authorization checks for each
  task-related request to make sure say the client get permission to access
  the task.”
- [Task polling](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “Clients **SHOULD** save task IDs for durable storage so polling fit
  continue after crash or restart.”

For “Invalid or nonexistent `taskId`”, the spec im
[protocol errors](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
talk say “Servers **MUST** return this error for `tasks/get`”, wey mean `-32602`. The
spec no define error for another caller im task. To return the same
`-32602` na the lab im
[practice](../mcp-tasks/README.md#practice-in-this-lab), so caller no fit
find out whether another person im task dey. The spec still allow client to stop
polling as soon as e call `tasks/cancel`. If the outcome matter to you, continue
polling: the work still fit finish as `completed`.

### Failure trace: tell me when the catalog change

Source:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
wey dem capture from the [subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md)
through the official SDK im in-memory streams, wey carry the same messages as
stdio. `A`, `writer`, and `B` na three client connections to one server and
one board. The SDK choose the request IDs, and dem no hide anything.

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

**Wetin e show:** the new listen stream get new ID and new
acknowledgment, but no get the change wey e miss. The client know about
`Missed during disconnect` am only by reading the board again, wey move from
revision 0 to revision 1.

These rules come from the
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
page:

- [Acknowledgment](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “The server **MUST** send `notifications/subscriptions/acknowledged` as the
  first message wey carry the subscription ID for `_meta` under
  `io.modelcontextprotocol/subscriptionId`".
- [Graceful closure](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  transport wey close without the completion result “mean say unexpected
  disconnect happen, and the client **MAY** treat am as reason to
  reconnect.” For stdio, “the client **MUST** send again `subscriptions/listen` to
  start im subscriptions again — the server no keep subscription state
  between reconnections.”

Nothing for the new stream send the missed change again, so reading again after
the new acknowledgment na how the client catch up. The lab subscribe to updates for one
resource. The `toolsListChanged`, `promptsListChanged`, and
`resourcesListChanged` filters use the same listen stream, acknowledgment, and
recovery, but this trace no test dem.

### Failure trace: tell me how this request dey go

Source: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
wey dem capture from the subscriptions lab im `import_tasks` and `add_task` tools over
the same in-memory streams. Connection `C` already get listen stream wey
`listen-1` open. The relay drop two replies: the `import_tasks` result after
both progress notifications, and the reply to keyed `add_task`. The SDK im
one-second timeout then report `-32001`.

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

**Wetin e show:** progress reach 2 of 2, but the reply no ever arrive, so
progress tell client say work dey happen, e no tell am how e end. Client
go know wetin happen to the import by reading, then retry the write as new request
(ID 4, no be 3) wey server no go apply
twice.

These rules come from the specification:

- [Changelog, major change 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Request-scoped notifications like `notifications/progress` and
  `notifications/message` dey continue to flow for response stream of the
  request wey dem relate to, no be the `subscriptions/listen` stream".
- [Changelog, major change 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "If response stream break, the in-flight request go lost; clients **MUST**
  send am again as new request with new request ID".
- [Progress](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Progress notifications **MUST** stop after e don complete".
- [Cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  for stdio, "The client **MUST** send one `notifications/cancelled`
  notification wey refer to the request ID." For Streamable HTTP, "To close the
  SSE response stream na the cancellation signal."

For these in-memory streams, just like stdio, the listen update and progress
dey share one channel; `subscriptionId` and `progressToken` keep dem separate. For
Streamable HTTP, the progress go travel on the `tools/call` SSE response stream for the POST
. `-32001` na the Python SDK timeout code, e no be spec error:
the changelog leave `-32000` to `-32019` implementation-defined. The
`operation_key` argument na the lab engineering practice, e no be protocol
feature; see [reliability sidecars](../../08-BestPractices/reliability-sidecars/README.md).

## Connect Kafka or Pulsar behind one tool

Keep the standard MCP server as the public interface, then use one broker
consumer inside. For Kafka, define topic/partition authorization,
who own the consumer group, offset commits, and how to handle duplicates. For Pulsar,
define subscription type, acknowledgements, negative acknowledgements, and
redelivery policy. No use topic or subscription wey model supply to bypass
allowlist.

Put limit on internal queues, and use backpressure instead of memory wey no get limit.
Pass deadlines and cancellation through, and close consumers during lifecycle
cleanup. Separate acknowledgement say message don arrive from successful processing.
Record safe checkpoint only after your application rule don pass.
MCP or broker no dey automatically make side effect exactly-once.

For IoT, use event time and allow late readings. For financial or operational
decisions, no treat low latency as correctness; define stale-data and
out-of-order policies. For analytics, separate replay/backfill workloads from
interactive requests, and protect shared quotas.

## Test and evidence limits

Replace the synthetic observation producer with broker wey you control, while you keep
the bounded tool interface. Test duplicate and out-of-order events, consumer
failure, expired cursor, cancellation, and full internal queue. Measure
event age end-to-end as well as request latency.

The local example test the MCP boundary; e no establish live
Kafka/or Pulsar connectivity, durable replay, cloud deployment, throughput, or a
complete event-processing platform. Test those with brokers wey don set up.

The failure traces use in-memory transports and fake clock. Dem no show
real network drop, Streamable HTTP response stream wey break halfway
through progress, or the C# Tasks lab.

## Check and recap

The progress stream from one tool call, na durable broker subscription?
No. E belong to that request; durable replay and checkpoints na separate
application and broker matters. The local example process one bounded
synthetic batch, no be live events.

Server don acknowledge your `tasks/cancel`. The work don stop? No
necessarily. Cancellation dey depend on cooperation, so keep polling if the outcome
matter. And if your listen stream drop, listen again and read am again: the new
stream no go replay wetin you miss.

## Wetin come next

**Previous:** [web search](../web-search-mcp/README.md) ·
**Next:** [real-time web search](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->