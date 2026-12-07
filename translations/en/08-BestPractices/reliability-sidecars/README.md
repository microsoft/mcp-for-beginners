# Safe retries for MCP tools: A reliability sidecar pattern

A missing response does not mean the action is missing. A support-ticket tool
may create ticket `T-0001` and then lose its connection before the client sees
the result. If the client retries blindly, it may create `T-0002`.

This lesson shows how to recognize that uncertain outcome, keep one stable
identity for the intended action, and check the ticket system before trying
again. The accompanying Python exercise runs locally with the standard library
and SQLite.

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 60–120 minutes, excluding setup and downloads.
This optional branch follows [MCP development best practices](../README.md);
complete its document lookup first. You should be comfortable reading Python,
running commands, and recognizing MCP tools and JSON objects. No cloud account
or model API key is needed.

## Learning objectives

After this lesson, you'll be able to:

- Explain why a lost response doesn't prove that a write failed.
- Distinguish an operation key from a request, task, or ticket ID.
- Use the supplied tests to compare a blind retry with a guarded retry.
- Decide when to reconcile a result and when to stop instead of retrying.
- Tell protocol recovery for tasks, subscriptions, and progress apart from
  your own sidecar recovery.

## Why a timeout means "outcome unknown"

Suppose the client calls `create_support_ticket` with operation key
`op-login-ticket-0001`. An operation key is a stable identifier for one
intended action, reused if that action must be retried:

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

The connection fails after the ticket commits but before the result arrives.
The client knows only that the reply is missing. It does not know whether the
ticket is missing. Reusing the operation key lets the tool find and return
`T-0001` instead of creating `T-0002`.

## What a reliability sidecar does

A reliability sidecar is application code that keeps recovery state around a
tool. It might be a library, middleware, a database-backed service, or simply
part of the tool implementation. It does not have to be a separate process,
and it is not an MCP protocol feature.

The sidecar has four jobs:

1. save the intended action before calling the external system;
2. let only one worker claim that action;
3. remember enough state to recover after a crash; and
4. check the external system when the outcome is uncertain.

In MCP `2026-07-28`, MCP has no
protocol-level session, so the operation key is an ordinary tool argument
backed by durable application state. The same pattern also works with earlier
MCP versions.

## Four IDs that solve different problems

These identifiers are related, but they are not interchangeable:

| Identifier | What it identifies | Survives a retry? |
| --- | --- | --- |
| JSON-RPC ID | One request and response | No; use a new request ID |
| MCP Task ID | One long-running task | Yes; keep it for polling |
| Operation key | One intended action | Yes; reuse it for that action |
| Ticket ID | The stored result | Yes; return it after verification |

Progress notifications and trace context help you observe a request.
Cancellation asks work to stop. None of them prevents a duplicate ticket.

## Build the guard

Create the operation key before the first tool call and save it with the
workflow. Every attempt to create the same intended ticket uses the same key:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

A different intended ticket gets a new key. In production, generate an opaque,
unguessable value instead of putting customer data into the key.

Here is a proposed MCP tool definition for an adapter around the helper.
The exercise below calls ordinary Python methods: it does not register this
definition, validate these schemas, or expose an MCP wire endpoint.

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

The authenticated caller identity comes from server context, not from
model-supplied tool input. Scope each stored operation to:

- that caller, tenant, or service account;
- the tool name and version; and
- a hash of the normalized inputs that define the external action.

The input hash answers a simple question: "Is this retry asking for the same
ticket?" If the key already belongs to a different title, reject the call.
Returning an earlier result for changed input would hide a contract error.

Save the claim with one atomic database operation. "Atomic" means two workers
cannot both observe an empty record and both become the owner. A process-local
lock is not enough when another server instance can receive the retry.

The workflow creates the key while the action is `planned`. The sample then
persists these states:

- `claimed`: one worker has reserved the operation;
- `completed`: the ticket system returned a result; and
- `verified`: a read from the ticket system confirms the result.

A crash can leave the stored state at `claimed` even after the ticket was
created. Treat every nonterminal claim as uncertain until external evidence
settles it. Do not assume that `claimed` means "nothing happened."

## Recover before you retry

When a tool call fails, decide what is known before sending another external
write:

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

Validation that fails before the ticket API is called is a known failure.
Don't retry the same invalid input: correct it first. If the correction changes
the intended ticket, create a new key for that new action.

If the request may have reached the ticket system, reconcile it first.
Reconciliation means comparing the saved claim with the authoritative ticket
record. Return the existing ticket when exactly one matching record is found.
Retry only when the ticket is conclusively absent and the downstream contract
makes another attempt safe.

"Not found" is not always conclusive. A provider with eventually consistent
search may need a bounded wait and another check. If the system cannot be
searched, gives conflicting results, or cannot safely deduplicate another
attempt, stop and report `outcome unknown`. Stopping here is sometimes called
"failing closed": the workflow refuses to guess.

## Evidence, Tasks, and cancellation

A tool response says what the tool reported. A stored checkpoint says what the
workflow recorded. The strongest evidence comes from the system that owns the
result: for this example, a read from the ticket system that finds exactly one
matching ticket.

Match the evidence to the risk. A provider message ID may be enough for a
low-risk notification. Payments, deployments, and destructive actions may
need provider status, ledger, or manual review evidence.

The MCP Tasks extension complements this pattern for long-running work. A Task
ID lets the client resume polling after a disconnect, but it does not identify
or deduplicate the ticket itself. When Tasks is used, the identities connect
like this:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Cancellation is cooperative, not a rollback. The ticket may still be created
after cancellation is acknowledged, so an uncertain result still needs
reconciliation.

## Recover from each way of waiting

A sidecar answers one question: did my write happen? MCP 2026-07-28 gives a
client three other ways to wait for work, and each one fails differently. None
of them answers that question for you:

| Pattern | MCP mechanism | Stream it uses | Who starts it | What happens on failure | What the client does next | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Ask again later** | The Tasks extension, `io.modelcontextprotocol/tasks`: a Beta extension that you opt into, not core protocol. A call returns a task ID to poll with `tasks/get`. | None held open. Each poll is its own request. | The client declares the extension. The server decides, per request, whether to return a task. | A `tasks/cancel` is acknowledged while the task is still `working`. | Keep the task ID next to the operation key. After a cancel, reconcile before you write again. | [Tasks lab](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Tell me when the catalog changes** | Core `subscriptions/listen`. | The listen request's long-lived response stream. | The client, by naming the notification types it wants. | The stream ends without a result. A change made while it was down isn't replayed. | Listen again with a new request ID, then re-read the record you depend on. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Tell me how this request is going** | Core `notifications/progress` for the request's `progressToken`. | That request's response stream. | The client, by sending a `progressToken`. The server chooses whether to report. | The reply is lost after the write ran. | Send a new request with a new request ID and the **same** operation key. | [Subscriptions lab](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Keep the two layers apart:

- **Protocol mechanisms** decide which request, stream, or handle you use next.
  A lost reply can't be resumed: "A broken response stream loses the in-flight
  request; clients **MUST** re-issue it as a new request with a new request
  ID" ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  To keep receiving changes after a listen stream drops, you open a new one,
  and a task ID lets you poll again.
- **Local sidecar recovery** is engineering practice: the operation key, the
  atomic claim, reconciliation with the system of record, and stopping when
  the outcome is unknown. Only this layer keeps a retry from creating
  `T-0002`. It runs in your code, whatever the protocol does.

The traces below come from real runs of the labs over in-memory transports, so
they don't show a real network drop. The
[real-time streaming lesson](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
shows each one in full, with the commands that capture and check them.
Each excerpt shows one line per message, with `->` for client to server, `<-`
for server to client, `XX` for a reply the test relay dropped, and `#` for what
the client app saw. The excerpts leave out `jsonrpc`, request metadata, and
some result fields; that lesson lists every omission.

### A cancel acknowledgment isn't a rollback

From [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
where `<taskId>` masks a random ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**What it shows:** the server acknowledged the cancel, and the next poll still
showed `working`. The
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
says the status "**MAY** remain `working` (or some other non-terminal status)
after the ack, and **MAY** ultimately reach a terminal status other than
`cancelled` if the work finished before cancellation could take effect." If
that work were a ticket write, you'd still reconcile.

### A missed change isn't replayed

From [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
after connection `A`'s listen stream `listen-1` dropped:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**What it shows:** the new stream has a new ID and a new acknowledgment, but
the write that landed while no stream was open arrives only through the read.
Treat a notification as a hint to read the system of record, not as a change
log.

### A lost reply needs the same operation key

From [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
where the test relay drops the reply to a keyed `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**What it shows:** this is the `T-0001` story in real MCP messages. The write
ran before the reply was lost. The retry is a new request (ID 4) with the same
operation key, so the server returns the original outcome instead of adding a
second task. `-32001` is the Python SDK's own timeout code, not a spec error.

## Run the failure-injection exercise

The sample uses two SQLite files: one represents the operation store and the
other represents the external ticket system. There is no transaction spanning
both files. The failure is injected after the ticket commits but before the
sidecar records completion.

The direct Python method accepts `caller_id` as a stand-in for authenticated
server context. Do not add `caller_id` to the model-controlled MCP input
schema.

Predict the result before running the tests:

| Path | Result after retry | Ticket count |
| --- | --- | --- |
| Blind retry | Creates `T-0002` after losing the response for `T-0001` | 2 |
| Guarded retry | Finds and returns `T-0001` | 1 |

Install Python 3.13 with its standard `sqlite3` module. From the repository
root, run:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

On Windows, the same commands work in PowerShell; if necessary, replace
`python` with `py -3.13`. The command ends with `Ran 6 tests` and `OK`.
It creates temporary SQLite files and removes them after the tests.

If Python isn't found, install Python 3.13 and reopen the terminal. If the
command reports `No module named 'sqlite3'`, use a Python installation that
includes SQLite. If no tests are found, check that your current directory is
`08-BestPractices/reliability-sidecars/python` and rerun the command.

The six tests show that:

1. a blind retry creates a duplicate;
2. response loss plus a restart recovers one ticket from a durable claim;
3. a verified retry reuses the saved result;
4. changed input or conflicting external evidence is rejected;
5. an existing claim without external evidence stops safely; and
6. concurrent claims admit one owner without regressing a verified result.

Open the sample:

- [Python implementation](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministic tests](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Trace `test_guarded_retry_reconciles_after_response_loss` in the test file:
identify where the first call loses its response, where the restarted sidecar
reuses the key, and the assertions for ticket count and final state. Compare
it with `test_naive_retry_repeats_a_committed_effect`. Then explain why a new
key for the same action would defeat the guard.

Check your explanation: the first call leaves a durable `claimed` record
after the ticket is created. The restarted sidecar finds the ticket by the
same key, returns `T-0001`, and records `verified`; the ticket count stays
one. A new key identifies a different operation and can't recover that claim.

Now trace `test_existing_claim_without_evidence_does_not_repeat_effect` and
`test_same_key_with_different_input_is_rejected`. For each, write down the
stored state or changed input, the exception raised, and whether a second
ticket is created. Compare your notes with the assertions: an uncertain claim
raises `OperationInProgress`, changed input raises `OperationKeyConflict`,
and neither case justifies another ticket creation. The conflict test also
checks that mismatched external evidence raises `ReconciliationConflict`.

Finally, sketch how your own write operation could look up the destination's
record by an operation key. If the destination can't establish whether it
committed the action, describe how you'll surface the uncertain outcome to an
operator instead of guessing.

The sample intentionally omits stale-claim leases. A production takeover
policy needs a bounded lease, atomic ownership transfer, and another external
check before executing.

## Optional community implementation

Agent Enhancer Utilities is one community implementation of this
application-level pattern. Its planner selects a recovery approach, while its
checkpoint records claim and uncertain-result states. The domain tool or MCP
server still performs and verifies the real action. This service is not part
of the MCP specification and is not required for this lesson.

| Lesson concept | Agent Enhancer piece | Important limit |
| --- | --- | --- |
| Recovery plan | `workflow-guard-planner` | Does not call the domain tool |
| Claim and recovery | `workflow-checkpoint` | `external_proof` stays `false` |
| Exact sidecar replay | `lab.invoke_tool` | Uses a separate idempotency key |
| Verify the real action | Destination search/read-back | Domain MCP owns it |

For an exact retry of one sidecar call, `lab.invoke_tool` accepts an outer
`idempotency_key`. That key identifies the sidecar invocation; it is not the
business `operation_key` used for the ticket.

The tagged public contract and an optional networked example are available
here:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner and mock-domain example](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

These links illustrate the application pattern. They do not claim that the
hosted service conforms to MCP `2026-07-28`, and checkpoint state never counts
as external proof of the ticket.

## Production checklist

- [ ] Create and save the operation key before the first external attempt.
- [ ] Bind the key to caller, tool version, and normalized input hash.
- [ ] Reject changed input under an existing key.
- [ ] Admit one owner with an atomic shared-store operation.
- [ ] Forward the key to the downstream provider when it supports idempotency.
- [ ] Reconcile uncertain outcomes before another write.
- [ ] Keep verified results and evidence for the full retry window.
- [ ] Stop for review when the external outcome cannot be established safely.

## Summary and next steps

A timeout leaves a write's outcome unknown. Keep the operation key stable,
verify the destination's record, and stop if evidence is missing or
conflicting. The local sample demonstrates application recovery, not an MCP
endpoint or a complete production implementation.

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
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->