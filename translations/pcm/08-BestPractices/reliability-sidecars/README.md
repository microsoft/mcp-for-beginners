# Safe retry for MCP tools: sidecar pattern wey dey make am reliable

If response no show, e no mean say the action no happen. One support-ticket tool
fit create ticket `T-0001` then lose connection before client see
the result. If client retry anyhow, e fit create `T-0002`.

This lesson go show you how to recognize that uncertain result, keep one stable
identity for the action wey you intend, and check the ticket system before you try
again. The Python exercise wey come with am dey run locally with standard library
and SQLite.

> This lesson follow [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 60–120 minutes, no include setup and downloads.
This optional branch dey follow [MCP development best practices](../README.md);
finish the document lookup first. You suppose sabi read Python,
run commands, and recognize MCP tools and JSON objects. You no need cloud account
or model API key.

## Wetin you go learn

After this lesson, you go fit:

- Explain why lost response no prove say write fail.
- Know the difference between operation key and request, task, or ticket ID.
- Use the tests wey dem provide to compare blind retry with guarded retry.
- Decide when to reconcile result and when to stop instead of retrying.
- Know the difference between protocol recovery for tasks, subscriptions, and progress
  and your own sidecar recovery.

## Why timeout mean say “we no know wetin happen”

Suppose client call `create_support_ticket` with operation key
`op-login-ticket-0001`. Operation key na stable identifier for one
action wey dem intend to do, and dem reuse am if dem need retry that action:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Connection fail after ticket don save, but before result reach.
Client only know say reply no show. E no know whether
ticket no dey. If e reuse operation key, tool fit find and return
`T-0001` instead of creating `T-0002`.

## Wetin reliability sidecar dey do

Reliability sidecar na application code wey keep recovery state around one
tool. E fit be library, middleware, database-backed service, or just
part of the tool implementation. E no need be separate process,
and e no be MCP protocol feature.

The sidecar get four work:

1. save the action wey dem intend before e call external system;
2. make sure na one worker fit claim that action;
3. remember enough state to recover after crash; and
4. check external system when nobody sure wetin happen.

For MCP `2026-07-28`, MCP no get
protocol-level session, so operation key na ordinary tool argument
wey durable application state dey back. This same pattern dey work with earlier
MCP versions too.

## Four IDs wey solve different problems

These identifiers connect, but dem no mean the same thing:

| Identifier | Wetin e identify | E still dey after retry? |
| --- | --- | --- |
| JSON-RPC ID | One request and response | No; use new request ID |
| MCP Task ID | One task wey go take long | Yes; keep am for polling |
| Operation key | One action wey dem intend to do | Yes; reuse am for that action |
| Ticket ID | The result wey dem store | Yes; return am after verification |

Progress notifications and trace context help you monitor request.
Cancellation ask the work to stop. None of dem stop duplicate ticket from happening.

## Build the guard

Create operation key before the first tool call and save am with the
workflow. Every attempt to create the same intended ticket go use the same key:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Another intended ticket go get new key. For production, generate opaque,
hard-to-guess value instead of putting customer data inside the key.

Na so one proposed MCP tool definition for adapter around the helper fit look.
The exercise below dey call ordinary Python methods: e no register this
definition, validate these schemas, or expose MCP wire endpoint.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Authenticated caller identity dey come from server context, no be from
tool input wey model supply. Keep each stored operation for:

- that caller, tenant, or service account;
- the tool name and version; and
- hash of the normalized inputs wey define the external action.

Input hash answer simple question: “Na the same
ticket this retry dey ask for?” If key don already belong to another title, reject the call.
If you return old result for changed input, you go hide contract error.

Save the claim with one atomic database operation. “Atomic” mean two workers
no fit both see empty record and both become owner. Lock wey dey only inside one process
no enough if another server instance fit receive the retry.

Workflow create the key while the action dey `planned`. The sample then
save these states:

- `claimed`: one worker don reserve the operation;
- `completed`: ticket system don return result; and
- `verified`: read from ticket system don confirm the result.

Crash fit leave the stored state for `claimed` even after dem don
create the ticket. Treat every claim wey never reach final state as uncertain until evidence from outside
settle am. No assume say `claimed` mean “nothing happen.”

## Recover before you retry

When tool call fail, first decide wetin you know before you send another write to the
external system:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

If validation fail before ticket API get called, na known failure.
No retry the same invalid input: correct am first. If the correction change
the ticket wey dem intend, create new key for that new action.

If request fit don reach ticket system, reconcile am first.
Reconciliation mean say make you compare the saved claim with the authoritative ticket
record. Return the existing ticket if you find exactly one matching record.
Retry only if ticket no dey for sure and the downstream contract
make another attempt safe.

“No find am” no always mean say e no dey. Provider wey search result dey show later
fit need short wait and another check. If you no fit search the system, e give
result wey no agree, or you no fit safely stop duplicate for another
attempt, stop and report `outcome unknown`. People dey sometimes call stopping here
“failing closed”: the workflow refuse to guess.

## Evidence, Tasks, and cancellation

Tool response tell you wetin the tool report. Stored checkpoint tell you wetin the
workflow record. The strongest evidence dey come from the system wey own the
result: for this example, na read from ticket system wey find exactly one
matching ticket.

Match the evidence to the risk. Provider message ID fit enough for
notification wey no carry plenty risk. Payments, deployments, and actions wey destroy things fit
need provider status, ledger, or manual review evidence.

MCP Tasks extension dey complement this pattern for work wey take long. Task
ID let client continue polling after disconnect, but e no identify
or deduplicate the ticket itself. If dem use Tasks, the identities connect
like this:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Cancellation dey depend on cooperation; e no undo anything. Ticket fit still get created
after dem acknowledge cancellation, so uncertain result still need
reconciliation.

## Recover from each way of waiting

Sidecar answer one question: did my write happen? MCP 2026-07-28 give
client three other ways to wait for work, and each one fit fail differently. None
of dem go answer that question for you:

| Pattern | MCP mechanism | The stream wey e use | Who start am | Wetin happen if e fail | Wetin client do next | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Ask again later** | The Tasks extension, `io.modelcontextprotocol/tasks`: Beta extension wey you choose to use; e no be core protocol. One call return task ID wey you fit poll with `tasks/get`. | No stream stay open. Each poll na separate request. | Client declare the extension. Server decide, for each request, whether e go return task. | A `tasks/cancel` get acknowledged while task still dey `working`. | Keep task ID beside operation key. After cancellation, reconcile before you write again. | [Tasks lab](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Tell me when catalog change** | Core `subscriptions/listen`. | The long response stream for listen request. | Client, by naming the notification types wey e want. | The stream end without result. E no replay change wey happen while e no dey connected. | Listen again with new request ID, then read the record wey you depend on again. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Tell me how this request dey go** | Core `notifications/progress` for the request `progressToken`. | The response stream for that request. | Client, by sending one `progressToken`. Server choose whether e go report. | Reply get lost after the write don run. | Send new request with new request ID and the **same** operation key. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Keep the two layers separate:

- **Protocol mechanisms** decide which request, stream, or handle you go use next.
  You no fit continue from lost reply: “Broken response stream lose the request wey dey in flight; clients
  MUST **send am again as new request with new request** ID”
  changelog ([To keep receiving changes after listen stream drop, you open new one,](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  and task ID let you poll again.
  Recovery for local sidecar
- **na engineering practice: operation key, the** atomic claim, reconciliation with system of record, and stopping when
  nobody know the outcome. Na only this layer stop retry from creating
  . E dey run inside your code, no matter wetin protocol do.
  `T-0002`The traces below come from real runs of the labs over in-memory transports, so

dem no show real network drop. The
real-time streaming lesson
[show each one completely, together with commands wey capture and check dem.](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
Each excerpt show one line for each message, with
for client to server, `->` for server to client, `<-`
for reply wey test relay drop, and `XX` for wetin `#` client app see. The excerpts leave out
, request metadata, and `jsonrpc`some result fields; that lesson list every omission.
Cancel acknowledgment no mean say e undo the action

### From

tasks-ask-again-later.json [where](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
hide random ID: `<taskId>` Wetin e show

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**server acknowledge the cancel, but the next poll still:** show
. The `working`Tasks specification
[talk say the status](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
MAY "**still be** or another status wey never reach final state `working` (after the acknowledgment, and)
MAY **eventually reach final status wey no be** if the work finish before cancellation fit take effect.” If
`cancelled` that work na ticket write, you still need reconcile am.
Change wey you miss no go replay

### From

subscriptions-catalog-changes.json [after connection](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
's listen stream `A`drop: `listen-1` Wetin e show

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**new stream get new ID and new acknowledgment, but:** the write wey happen while no stream dey open only show up when you read.
Treat notification as hint to read the system of record, no be as change
log.
Lost reply need the same operation key

### From

progress-request-status.json [where test relay drop reply to keyed](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
Wetin e show `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**na the:** story inside real MCP messages. The write `T-0001` run before dem lose the reply. The retry na new request
ID 4 (with the same) operation key, so server return the original result instead of adding
second task.
na the Python SDK timeout code itself, no be spec error. `-32001` Run the failure-injection exercise

## The sample use two SQLite files: one represent the operation store and the

other represent the external ticket system. No transaction dey cover
both files. Dem inject the failure after ticket don save but before
sidecar record say e don finish.
The direct Python method accept

as stand-in for authenticated `caller_id` server context. No add
to the MCP input `caller_id` schema wey model control.
Predict the result before you run the tests:

Path

| Result after retry | Ticket count | Blind retry |
| --- | --- | --- |
| Create | after response get lost for `T-0002` . `T-0001` | 2 |
| Retry wey get protection | E find am and return am `T-0001` | 1 |

Install Python 3.13 wit im standard `sqlite3` module. From di repository
root, run:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

For Windows, di same commands go work for PowerShell; if e necessary, replace
`python` wit `py -3.13`. Di command end wit `Ran 6 tests` and `OK`.
E go create temporary SQLite files and remove dem afta di tests.

If e no find Python, install Python 3.13 and open di terminal again. If di
command report say `No module named 'sqlite3'`, use Python installation wey
get SQLite. If e no find any tests, check say na
`08-BestPractices/reliability-sidecars/python` you dey now, then run di command again.

Di six tests show say:

1. blind retry go create duplicate;
2. if response loss happen plus restart, e go recover one ticket from durable claim;
3. verified retry go use di saved result again;
4. e go reject changed input or conflicting external evidence;
5. if claim dey already but external evidence no dey, e go stop safely; and
6. concurrent claims go allow one owner, without making verified result go backward.

Open di sample:

- [Python implementation](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministic tests](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Follow di trace `test_guarded_retry_reconciles_after_response_loss` for di test file:
find where di first call lose im response, where di restarted sidecar
use di key again, and di assertions for ticket count and final state. Compare
am wit `test_naive_retry_repeats_a_committed_effect`. Then explain why one new
key for di same action go spoil di protection.

Check your explanation: di first call leave one durable `claimed` record
aft a dem create di ticket. Di restarted sidecar find di ticket wit di
same key, return `T-0001`, and record `verified`; di ticket count remain
one. New key mean say na different operation, so e no fit recover dat claim.

Now follow di trace for `test_existing_claim_without_evidence_does_not_repeat_effect` and
`test_same_key_with_different_input_is_rejected`. For each one, write down di
stored state or changed input, di exception wey happen, and whether dem create
second ticket. Compare your notes wit di assertions: uncertain claim
go raise `OperationInProgress`, changed input go raise `OperationKeyConflict`,
and none of di cases mean say dem suppose create another ticket. Di conflict test still
check say mismatched external evidence go raise `ReconciliationConflict`.

Last, draw how your own write operation fit look up di destination
record by operation key. If di destination no fit confirm whether e
commit di action, explain how you go show di uncertain outcome to one
operator instead of guessing.

Di sample leave out stale-claim leases on purpose. Production takeover
policy need one lease wey get time limit, atomic ownership transfer, and another external
check before execution.

## Optional community implementation

Agent Enhancer Utilities na one community implementation of dis
application-level pattern. Im planner choose one recovery approach, while im
checkpoint record claim and uncertain-result states. Di domain tool or MCP
server still perform and verify di real action. Dis service no be
part of di MCP specification, and you no need am for dis lesson.

| Lesson idea | Agent Enhancer part | Important limit |
| --- | --- | --- |
| Recovery plan | `workflow-guard-planner` | E no call di domain tool |
| Claim and recovery | `workflow-checkpoint` | `external_proof` remain `false` |
| Exact sidecar replay | `lab.invoke_tool` | E use separate idempotency key |
| Verify di real action | Destination search/read-back | Na Domain MCP get am |

For exact retry of one sidecar call, `lab.invoke_tool` accepts one outer
`idempotency_key`. Dat key identify di sidecar invocation; e no be di
business `operation_key` wey dem use for di ticket.

Di tagged public contract and one optional network example dey available
for here:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner and mock-domain example](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Dis links show di application pattern. Dem no claim say di
hosted service follow MCP `2026-07-28`, and checkpoint state no ever count
as external proof of di ticket.

## Production checklist

- [ ] Create and save di operation key before di first external attempt.
- [ ] Tie di key to caller, tool version, and normalized input hash.
- [ ] Reject changed input if dem use di same key.
- [ ] Allow one owner wit one atomic shared-store operation.
- [ ] Send di key to di downstream provider if e support idempotency.
- [ ] Check uncertain outcomes before any other write.
- [ ] Keep verified results and evidence for di whole retry window.
- [ ] Stop for review if dem no fit safely confirm di external outcome.

## Summary and wetin to do next

Timeout fit make di outcome of one write unknown. Keep di operation key di same,
verify di destination record, and stop if evidence no dey or
e conflict. Di local sample show application recovery, no be MCP
endpoint or complete production implementation.

Previous: [MCP development best practices](../README.md).
Next: [Case studies](../../09-CaseStudy/README.md).

## References

- [MCP Specification `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` tool guidance](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->