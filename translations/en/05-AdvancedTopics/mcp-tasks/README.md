# Tasks extension: return a task, not a promise

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Some tool calls take longer than a client should wait. With the Tasks
extension, a server can answer a `tools/call` with a task handle instead of
a result. Your client saves that handle, disconnects, and asks again later.
It can still ask after it restarts.

Think of a task like a coat-check ticket. You hand over your coat and get a
ticket instead of waiting at the counter. You can leave, come back with only
the ticket, and ask whether your coat is ready. The ticket doesn't prove that
the coat is yours, though, so the attendant still checks who you are.

> [!IMPORTANT]
> Tasks is an official MCP **extension**, not part of the core protocol. The
> [extensions overview](https://modelcontextprotocol.io/extensions/overview)
> lists it as **Beta**, on the way to Core (checked 2026-12-04; the page
> doesn't give a date for the stage). Clients and servers use it only after
> they negotiate it. Python SDK 2.3.0 has no built-in Tasks implementation.
> Its only task types are the older 2025-11-25 experimental ones. This lab
> implements the extension's wire contract itself, using the SDK's extension
> hooks: `Extension` and `MethodBinding` on the server, and `ClientExtension`
> and `ResultClaim` on the client.

## Learning objectives

- Opt in to `io.modelcontextprotocol/tasks` per request, and show that a
  server never uses Tasks for a client that didn't opt in.
- Handle both result shapes from one tool: an immediate `CallToolResult` and
  a `CreateTaskResult` with `resultType: "task"`.
- Save a task handle, restart the client and the server, and poll the same
  handle to completion with `tasks/get`.
- Honor the server's suggested `pollIntervalMs`, and fall back to backoff
  with jitter when the server doesn't suggest one.
- Answer a task's mid-flight input request with `tasks/update`.
- Read terminal results and errors, and treat `tasks/cancel` as a request
  rather than a guarantee.
- Deny a task handle to a different caller.
- Apply the general extension negotiation rules from SEP-2133 to any
  extension, not only Tasks.

## Prerequisites

Complete [stateless requests](../../03-GettingStarted/17-stateless-core/README.md),
[multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md),
and [advanced protocol features](../mcp-protocol-features/README.md). The
multi round-trip lesson explains `inputRequests` and `inputResponses`, which
Tasks reuses.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |

No cloud resources or model credentials are required. The demo uses the
stdio transport. The tests also run the server over Streamable HTTP, in
memory, with two demo callers. Allow about 60 to 75 minutes.

## Know when to use a task

Several MCP features deal with "this takes a while." They answer different
questions.

| Mechanism | The question it answers | How long it lasts |
| --- | --- | --- |
| Progress notifications | "How is this request going?" | Only while the request's response stream is open. See [advanced protocol features](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subscriptions | "Tell me when the catalog changes." | Only while a `subscriptions/listen` stream is open. See [subscriptions](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "I'll ask again later." | The server holds the task's state, so it survives a disconnect, until its TTL ends. |
| Idempotency key or operation key | "Did you already do this?" | As long as your application stores it. It's an application design choice, not an MCP feature. |

An idempotency key stops a retried call from repeating a side effect. A job
ID that a tool returns as text is just content in an ordinary result. In both
cases, a generic MCP client can't poll for the outcome, and the server never
returns `resultType: "task"`. With Tasks, the protocol itself defines the
handle, the polling method, the input exchange, and the terminal states, so
any client that supports the extension can follow the task.

## Negotiate an extension

Extensions follow the same rules no matter which one you use. The
[versioning page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
says:

- Extension identifiers **MUST** follow the `_meta` key naming rules, with a
  mandatory prefix. An identifier like `tasks` on its own isn't valid.
- If one party supports an extension and the other doesn't, the supporting
  party **MUST** either revert to core protocol behavior or reject the
  request with an appropriate error.
- Extensions **SHOULD** document their expected fallback behavior.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) adds that
the vendor prefix **SHOULD** be a reversed domain name, such as
`io.modelcontextprotocol` or `com.example`. Official extensions use the
`io.modelcontextprotocol` prefix.

In 2026-07-28 there's no handshake, so negotiation happens on every request.
A client declares the extension in the request's `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

The server advertises the same identifier under `capabilities.extensions` in
its `server/discover` result. The value `{}` means "supported, no settings."

This lab documents its fallback like this:

| The client doesn't declare Tasks and calls... | The server... | Why |
| --- | --- | --- |
| `generate_report` | Runs the report synchronously and returns an ordinary complete result. | Reverting to core behavior works, so the server degrades gracefully. |
| `generate_report` with `require_approval: true` | Returns error `-32021` with `data.requiredCapabilities.extensions`. | Mid-flight approval needs a task, so the server must reject the request. |
| `tasks/get`, `tasks/update`, or `tasks/cancel` | Returns error `-32021`. | The Tasks spec requires this for clients that didn't declare the extension. |

The SDK also enforces the prefix rule. Defining an `Extension` subclass with
an unprefixed identifier raises a `TypeError` as soon as Python reads the
class.

## How a task works

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

A task is always in one of five states.

| Status | Terminal | What `tasks/get` includes |
| --- | --- | --- |
| `working` | No | `pollIntervalMs` when the server suggests one |
| `input_required` | No | `inputRequests`, holding every outstanding request |
| `completed` | Yes | `result`, the original request's result, even when it has `isError: true` |
| `failed` | Yes | `error`, the JSON-RPC error that ended the task |
| `cancelled` | Yes | Nothing extra |

## Run the lab

Set up the [Python solution](solution/python/README.md), then run this from
`solution/python`:

```powershell
python -W error client.py
```

The client starts three separate server processes over stdio. All three use
the same SQLite file. You see output like this:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Output | What it shows |
| --- | --- |
| `protocolVersion` | The client and server used 2026-07-28. |
| `withoutExtension` | Without opting in, the same tool returned an ordinary result. No task was created. |
| `approvalWithoutExtension` | A call that can't finish without a task was rejected with `-32021`. |
| `handle` | After opting in, the server returned a task handle. The client saved it and disconnected. |
| `input requested` | A new client, talking to a new server process, polled the saved handle and found that the task needed approval. |
| `resumed` | After the approval, the task completed with the same report text. |

### Read the wire trace

A run over Streamable HTTP is saved in
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
It shows eight exchanges: `server/discover`, the `tools/call` that returns a
task, four `tasks/get` polls, a `tasks/update`, and the final `tasks/get`.
Every request carries `io.modelcontextprotocol/protocolVersion: 2026-07-28`
in `_meta`. Task IDs are replaced with `<taskId>`. Here's the poll that finds
the task waiting for input:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

This excerpt leaves out a few fields, such as `createdAt`, `ttlMs`, the
elicitation's `requestedSchema`, and the server's `_meta`. Notice that the
`tasks/get` result uses `resultType: "complete"`. Only the `CreateTaskResult`
from `tools/call` uses `"task"`.

To check the committed trace, run `python -W error wire_trace.py --check`
from `solution/python`.

## Know the rules

These rules come from the
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
unless the table says otherwise. The keywords match the spec exactly.

| Rule | Keyword | Where you see it in the lab | Source |
| --- | --- | --- | --- |
| A server returns `CreateTaskResult` to a client that didn't include the extension on that request | **MUST NOT** | `intercept_tool_call` checks the request's declared extensions first. | [Capability negotiation][spec-negotiation] |
| A server returns `CreateTaskResult` at its own discretion, per request | **MAY** | `word_count` always answers immediately. `generate_report` returns a task. | [Capability negotiation][spec-negotiation] |
| A declaring client is prepared to handle either `CallToolResult` or `CreateTaskResult` | **MUST** | `TasksClientExtension` claims `resultType: "task"`. | [Capability negotiation][spec-negotiation] |
| A server that can't serve a non-declaring client without a task returns `-32021` and names the extension | **MUST** | `require_approval` without opt-in | [Capability negotiation][spec-negotiation] |
| `resultType` is `"task"` on `CreateTaskResult` and never on any other result | **MUST**, **MUST NOT** | Handles use `"task"`. `tasks/*` results use `"complete"`. | [Polymorphic results][spec-polymorphic] |
| A server returns `CreateTaskResult` only after the task is durably created | **MUST NOT** | The SQLite insert commits before the handle is returned. | [Task creation][spec-creation] |
| Clients respect `pollIntervalMs`, which can change during a task | **SHOULD**, **MAY** | `TaskClient.wait` uses the latest interval: 250 ms while working, 1000 ms while waiting for input. | [Task polling][spec-polling] |
| Clients persist task IDs so polling can resume after a restart | **SHOULD** | `save_handle` and `load_handle` | [Task polling][spec-polling] |
| For `input_required`, `inputRequests` contains every outstanding request | **MUST** | `tasks/get` returns `approval-1` until it's answered. | [Task polling][spec-polling] |
| Clients treat each `inputRequests` entry like the equivalent standalone request | **MUST** | The default answer policy, `decline_all`, refuses anything a person hasn't reviewed. | [Task update requests][spec-update] |
| Each `inputRequests` key is unique over the task's lifetime | **MUST** | `approval-1` is issued once. The client answers each key once. | [Task update requests][spec-update] |
| A server acknowledges `tasks/update` with an empty result, and ignores keys that aren't outstanding | **MUST**, **SHOULD** | Unknown and repeated keys are acknowledged but have no effect. | [Task update requests][spec-update] |
| Cancellation uses `tasks/cancel`, never `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Task cancellation][spec-cancel] |
| After a cancel acknowledgment, the status can stay `working` and can end in a state other than `cancelled` | **MAY** | A working task stops at its next step. A completed task stays `completed`. | [Task cancellation][spec-cancel] |
| `failed` is never used for a tool result with `isError: true`. A failed task includes `error`, and should include `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | A declined approval is `completed` with `isError`. A renderer fault is `failed` with `-32603`. | [Task execution errors][spec-exec-errors] |
| On Streamable HTTP, the client sets `Mcp-Name` to `params.taskId` for `tasks/get`, `tasks/update`, and `tasks/cancel` | **MUST** | The request models set `name_param = "taskId"`, so the SDK fills in the header. | [Routing headers][spec-routing] |
| An invalid or unknown `taskId` returns `-32602` | **MUST** for `tasks/get`, **SHOULD** for update and cancel | All three methods return `-32602` "Failed to retrieve task: Task not found". | [Protocol errors][spec-protocol-errors] |
| A non-declaring client that sends `tasks/get`, `tasks/update`, or `tasks/cancel` gets `-32021` | **MUST** | `_load` calls the SDK's `require_client_extension`. | [Protocol errors][spec-protocol-errors] |
| Task IDs have enough entropy that a third party can't guess them | **MUST** | `secrets.token_urlsafe(32)` | [Security considerations][spec-security] |
| A server authenticates and authorizes every task request | **MUST** | Each task is stored with its owner and loaded only for that owner. | [Security considerations][spec-security] |
| After the TTL, a server can mark a task `failed` and delete it | **MAY** | The lab deletes an expired task and returns `-32602` "Task has expired". | [Task polling][spec-polling] |
| On HTTP, a server rejects an `Mcp-Name` header that doesn't match the body with HTTP 400 and `-32020` | **MUST** (core) | `check_routing_header` | [Streamable HTTP server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Practice in this lab

These choices aren't spec requirements. They're engineering practice that
makes the lab safer or easier to follow.

- **Same error for another caller's task.** The spec requires an
  authorization check on every task request but doesn't define an error for a
  wrong caller. The lab returns the same `-32602` "Task not found" error as
  for a missing task, so a caller can't learn whether someone else's task
  exists.
- **Backoff with jitter.** When the server suggests an interval, the client
  waits that long plus up to 10% random jitter, which spreads out many
  clients. Without a suggestion, it backs off from 1 second to at most 30
  seconds.
- **`Mcp-Name` validation for `tasks/*`.** The core header table lists
  `Mcp-Name` only for `tools/call`, `resources/read`, and `prompts/get`, and
  the SDK checks only those methods. Because the Tasks spec makes clients
  send `Mcp-Name` for routing, the lab applies the core Server Validation
  rule to `tasks/*` too, so a router and the server never disagree about
  which task a request is for.
- **A lazy worker.** The simulated report advances one step each time the
  task is loaded, based on the clock. This keeps the tests deterministic.
  A real server runs the work in the background or on a queue.
- **SQLite storage.** SQLite is enough to prove that a task survives a
  restart. A deployment with several server instances needs shared storage,
  or routing by `Mcp-Name` to the instance that holds the task.
- **A local principal on stdio.** Stdio has no authentication, so every
  stdio task belongs to the local user. Over HTTP, tasks belong to the
  authenticated caller.
- **Fixed demo tokens.** The HTTP tests accept `alice-token` and
  `bob-token`. A real server validates tokens that an authorization server
  issues.

> [!WARNING]
> A task ID isn't proof that the caller is allowed to see the task. The spec
> lets a server treat task IDs as bearer tokens for its own stored state, but
> it still requires an authentication and authorization check on every task
> request. Bind each task to the caller that created it.

## Understand the server

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) defines one extension class.
`intercept_tool_call` runs before the SDK's normal tool handling, so it can
pick the result shape:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` registers `tasks/get`, `tasks/update`, and `tasks/cancel` as
`MethodBinding` objects that the SDK serves only at protocol version
2026-07-28. Every task method loads the task the same way, in this order:

1. Check that `Mcp-Name` matches `params.taskId` on HTTP.
2. Check that this request declared the extension.
3. Load the task only for the caller that owns it.
4. Delete the task and return an error if its TTL has passed.
5. Advance the simulated work to the current time.

`tasks/cancel` only records the intent. A working task stops at its next
step boundary. A task waiting for input has no work in flight, so it's
cancelled at once. A task that already ended keeps its terminal state.

The lab doesn't implement `tasks/result` or `tasks/list`. They belong to the
older experimental tasks API and don't exist in the extension.

## Understand the client

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) gives you two ways to use a task.

- **Transparent.** `TasksClientExtension` declares the extension and claims
  results with `resultType: "task"`. `Client.call_tool` then polls the task
  for you and returns the final `CallToolResult`, so your code looks the same
  as a call that never used a task.
- **Explicit.** `session.call_tool(..., allow_claimed=True)` returns the raw
  handle. Save it, and later pass it to `TaskClient.wait`, which polls, answers
  each input request once, and returns the terminal state.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` turns a terminal task into what `tools/call` would have
returned. It raises `MCPError` for `failed` and `TaskCancelledError` for
`cancelled`.

> [!NOTE]
> The demo approves the input request automatically so it can run without
> you. In a real host, show the elicitation to a person, just as you would a
> direct `elicitation/create` request. A task isn't a higher-trust channel.

## Verify the behavior

From [`solution/python`](solution/python/README.md), run the 21 tests in
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Most tests also check a negative case, so they fail for the right reason if
the behavior breaks.

| Test | What it proves |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Without opt-in, the call returns a complete result and the task store stays empty. The same call with opt-in creates one task. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, and `tasks/cancel` from a non-declaring client return `-32021` and name the extension. The rejected cancel has no effect. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | A call that can't run without a task is rejected, and no task is created. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` advertises the extension at 2026-07-28. An unprefixed identifier is refused. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | An opted-in client gets an immediate result from `word_count` and a task from `generate_report`. Invalid arguments return a tool error, not a task. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returns the final result of a task. |
| `test_task_survives_client_and_server_restart` | A new server and a new client on the same SQLite file resume the saved handle to completion. The saved handle holds no owner. An empty store returns "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | With jitter turned off and a fake clock, the client waits exactly the suggested intervals (250 ms, then 1000 ms while waiting for input). Every `tasks/*` request carries its task ID in `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Practice: jitter only adds time and stays under 10%. Without a suggestion, the delay doubles up to 30 seconds. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | A wrong or missing `Mcp-Name` returns HTTP 400 and `-32020`. The right one returns the task. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` answers `approval-1`, and the task resumes and completes. Unknown and repeated keys are ignored. |
| `test_declined_input_completes_with_tool_error_not_failed` | A declined approval ends as `completed` with `isError: true`, not `failed`. |
| `test_completed_task_carries_the_tool_result` | A completed task carries the tool result. A working task has no result yet. |
| `test_failed_task_carries_the_json_rpc_error` | A failed task carries `-32603` and a status message. `final_result` raises it. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | After the cancel acknowledgment, the task is still `working`. It's `cancelled` only after its next step. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Cancelling a finished task leaves it `completed`. A task waiting for input is cancelled at once. |
| `test_different_principal_is_denied_the_handle` | A different caller with the right task ID gets "Task not found" from all three task methods. The owner's task still completes. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Unknown and expired task IDs return `-32602`, and an expired task is deleted. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | The committed trace sent 2026-07-28 on every request. A downgraded version or a missing `Mcp-Name` is detected. |
| `test_fresh_capture_matches_the_committed_trace` | A fresh capture matches the committed trace. |
| `test_documented_client_resumes_in_new_processes` | `client.py` runs in real subprocesses, prints the report shown earlier, and removes its state directory. |

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `-32021` "Client did not declare required extension" | The request didn't declare `io.modelcontextprotocol/tasks`. Pass `extensions=[TasksClientExtension()]` to `Client`. The declaration is per request, so every task request must include it. |
| `-32602` "Failed to retrieve task: Task not found" | The ID is wrong, the task belongs to another caller, or the server was started with a different `--db` file. |
| `-32602` "Failed to retrieve task: Task has expired" | The task's 15-minute TTL passed. Start a new task. |
| HTTP 400 with `-32020` | `Mcp-Name` doesn't match `params.taskId`. Send the task request models from `client.py`, which set the header for you. |
| `UnexpectedClaimedResult` | You called `session.call_tool` on a task result without `allow_claimed=True`. Use `Client.call_tool`, or pass `allow_claimed=True` and handle the handle yourself. |
| `test_fresh_capture_matches_the_committed_trace` fails after an SDK upgrade | The trace records the SDK's client name and version. Regenerate it with `python -W error wire_trace.py` and review the diff. |

## What this replaces

The 2025-11-25 specification had an experimental
[tasks utility](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
in the core protocol. It used a `task` parameter on the request, a blocking
`tasks/result` method, and `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) moved
tasks into this extension and changed the design:

- The server decides, per request, whether to return a task. The client only
  declares that it can handle one.
- `tasks/get` returns the final result inline, so there's no `tasks/result`.
- There's no `tasks/list`, so one caller can't discover another caller's
  tasks.
- Mid-flight input uses `inputRequests` and `tasks/update`, the same shapes
  as multi round-trip requests.

The extension isn't wire-compatible with the experimental version. Don't
copy older `tasks/result` or `tasks/list` examples into a current
implementation. This lab's server answers both methods with `-32601` Method
not found.

This lab is the hands-on follow-up to the Tasks paragraph in
[advanced protocol features](../mcp-protocol-features/README.md#logging-and-extensions),
which deliberately doesn't advertise Tasks. For other Beta extensions, see
[Beta extensions](../mcp-beta-extensions/README.md).

## Limitations

These parts weren't exercised. Treat them as **UNVERIFIED**.

- Other languages. Only the Python solution is documented here.
- Real OAuth, TLS, and network listeners. The HTTP tests use an in-memory
  ASGI transport and fixed demo tokens.
- `notifications/tasks` over `subscriptions/listen`. A server **MAY** push
  task status this way, but this lab only polls.
- Server-side rate limiting of clients that poll faster than
  `pollIntervalMs`.
- Routing by `Mcp-Name` across several server instances.
- The `-32601` responses for `tasks/result` and `tasks/list` were checked
  with a manual request, not by a test.

## Source provenance

- [Tasks extension overview](https://modelcontextprotocol.io/extensions/tasks/overview)
  and [extensions overview](https://modelcontextprotocol.io/extensions/overview),
  which gives the Beta stage. Stages are defined by
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks specification and schema, pinned to `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  and
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  and [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 pages:
  [extension negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [error codes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  and [Streamable HTTP server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installed wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` handling),
  `mcp/server/request_state.py` (`authenticated_principal`), and
  `mcp_types/_types.py` (the 2025-11-25-only task types).

Return to the [module learning path](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->