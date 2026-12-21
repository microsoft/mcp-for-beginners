# Tasks extension: return task, no be promise

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Some tool calls dey take pass wetin client suppose wait for. With the Tasks
extension, server fit answer `tools/call` with task handle instead of
result. Your client save the handle, disconnect, then ask again later.
E fit still ask after e restart.

Think of task like ticket wey dem give you when you drop coat for safekeeping. You collect
ticket instead of waiting for counter. You fit comot, come back with only
the ticket, then ask whether your coat don ready. But the ticket no prove say
the coat na your own, so the attendant still check who you be.

> [!IMPORTANT]
> Tasks na official MCP **extension**, wey no dey inside the core protocol. The
> [extensions overview](https://modelcontextprotocol.io/extensions/overview)
> list am as **Beta**, wey dey move towards Core (checked 2026-12-04; the page
> no give date for the stage). Clients and servers use am only after
> dem don negotiate am. Python SDK 2.3.0 no get built-in Tasks implementation.
> Na only the older 2025-11-25 experimental task types e get. Dis lab
> implement the extension wire contract by itself, using the SDK extension
> hooks: `Extension` and `MethodBinding` for server, and `ClientExtension`
> and `ResultClaim` for client.

## Wetin you go learn

- Opt in to `io.modelcontextprotocol/tasks` per request, and show say
  server no dey use Tasks for client wey no opt in.
- Handle both result shapes from one tool: immediate `CallToolResult` and
  and `CreateTaskResult` with `resultType: "task"`.
- Save task handle, restart the client and server, then poll the same
  handle reach completion with `tasks/get`.
- Follow the server suggested `pollIntervalMs`, and use backoff as fallback
  with jitter when server no suggest one.
- Answer task mid-flight input request with `tasks/update`.
- Read terminal results and errors, and treat `tasks/cancel` as request
  no be guarantee.
- No allow different caller use task handle.
- Apply the general extension negotiation rules from SEP-2133 to any
  extension, no be only Tasks.

## Wetin you need before you start

Complete [stateless requests](../../03-GettingStarted/17-stateless-core/README.md),
[multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md),
and [advanced protocol features](../mcp-protocol-features/README.md). The
multi round-trip lesson explain `inputRequests` and `inputResponses`, wey
Tasks dey use again.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |

You no need cloud resources or model credentials. The demo dey use
stdio transport. The tests dey run the server over Streamable HTTP too, in
memory, with two demo callers. Set aside about 60 to 75 minutes.

## Know when to use task

Several MCP features dey handle "this one go take time." Each one answer different
questions.

| Mechanism | The question e dey answer | How long e dey last |
| --- | --- | --- |
| Progress notifications | "How this request dey go?" | Only while request response stream dey open. See [advanced protocol features](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subscriptions | "Tell me when the catalog change." | Only while `subscriptions/listen` stream dey open. See [subscriptions](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "I go ask again later." | The server hold the task state, so e survive disconnection until the TTL end. |
| Idempotency key or operation key | "You don do this already?" | As long as your application store am. Na application design choice, no be MCP feature. |

Idempotency key dey stop retried call from repeating side effect. Job
ID wey tool return as text na just content for ordinary result. For both
cases, generic MCP client no fit poll to check the outcome, and server no
return `resultType: "task"`. With Tasks, the protocol itself define the
handle, polling method, input exchange, and terminal states, so
any client wey support the extension fit follow the task.

## Negotiate extension

Extension rules dey the same no matter which one you use. The
[versioning page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
talk say:

- Extension identifiers **MUST** follow the `_meta` key naming rules, with
  mandatory prefix. Identifier like `tasks` by itself no valid.
- If one party support extension and the other no support am, the party wey
  support am **MUST** either return to core protocol behavior or reject the
  request with appropriate error.
- Extensions **SHOULD** document the fallback behavior dem expect.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) add say
the vendor prefix **SHOULD** be reversed domain name, like
`io.modelcontextprotocol` or `com.example`. Official extensions use the
`io.modelcontextprotocol` prefix.

For 2026-07-28, no handshake dey, so negotiation happen for every request.
Client declare the extension inside the request `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Server advertise the same identifier under `capabilities.extensions` inside
the `server/discover` result. The value `{}` mean "supported, no settings."

Dis lab describe the fallback like this:

| Client no declare Tasks, then call... | Server... | Why |
| --- | --- | --- |
| `generate_report` | Run the report synchronously, then return ordinary complete result. | Returning to core behavior work, so server dey fall back gracefully. |
| `generate_report` with `require_approval: true` | Return error `-32021` with `data.requiredCapabilities.extensions`. | Mid-flight approval need task, so server must reject the request. |
| `tasks/get`, `tasks/update`, or `tasks/cancel` | Return error `-32021`. | The Tasks spec require this for clients wey no declare the extension. |

The SDK enforce the prefix rule too. Defining `Extension` subclass with
identifier wey no get prefix dey raise `TypeError` as soon as Python read the
class.

## How task dey work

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

Task dey always stay in one of five states.

| Status | Terminal | Wetin `tasks/get` include |
| --- | --- | --- |
| `working` | No | `pollIntervalMs` when server suggest one |
| `input_required` | No | `inputRequests`, holding every request wey still dey outstanding |
| `completed` | Yes | `result`, the original request result, even when e get `isError: true` |
| `failed` | Yes | `error`, the JSON-RPC error wey end the task |
| `cancelled` | Yes | Nothing extra |

## Run the lab

Set up the [Python solution](solution/python/README.md), then run this from
`solution/python`:

```powershell
python -W error client.py
```

The client start three different server processes over stdio. All three use
the same SQLite file. You go see output like this:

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

| Output | Wetin e show |
| --- | --- |
| `protocolVersion` | The client and server use 2026-07-28. |
| `withoutExtension` | Without opting in, the same tool return ordinary result. No task create. |
| `approvalWithoutExtension` | Dem reject call wey no fit finish without task with `-32021`. |
| `handle` | After opting in, the server return task handle. The client save am and disconnect. |
| `input requested` | New client, wey dey talk to new server process, poll the saved handle and find say the task need approval. |
| `resumed` | After approval, the task complete with the same report text. |

### Read the wire trace

Dem save one Streamable HTTP run for
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
E show eight exchanges: `server/discover`, the `tools/call` wey return
task, four `tasks/get` polls, one `tasks/update`, and the final `tasks/get`.
Every request carry `io.modelcontextprotocol/protocolVersion: 2026-07-28`
inside `_meta`. Dem replace task IDs with `<taskId>`. Na here be the poll wey find say
the task dey wait for input:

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

Dis excerpt leave out some fields, like `createdAt`, `ttlMs`, the
elicitation `requestedSchema`, and the server `_meta`. Notice say the
`tasks/get` result use `resultType: "complete"`. Na only the `CreateTaskResult`
from `tools/call` use `"task"`.

To check the trace wey dem commit, run `python -W error wire_trace.py --check`
from `solution/python`.

## Know the rules

These rules come from the
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
unless the table talk otherwise. The keywords match the spec exactly.

| Rule | Keyword | Where you go see am for the lab | Source |
| --- | --- | --- | --- |
| Server return `CreateTaskResult` to client wey no include the extension for that request | **MUST NOT** | `intercept_tool_call` check the extensions wey the request declare first. | [Capability negotiation][spec-negotiation] |
| Server return `CreateTaskResult` as e choose, for each request | **MAY** | `word_count` always answer straight away. `generate_report` return task. | [Capability negotiation][spec-negotiation] |
| Client wey declare am ready to handle either `CallToolResult` or `CreateTaskResult` | **MUST** | `TasksClientExtension` claim `resultType: "task"`. | [Capability negotiation][spec-negotiation] |
| Server wey no fit serve client wey no declare am without task return `-32021` and name the extension | **MUST** | `require_approval` without opt-in | [Capability negotiation][spec-negotiation] |
| `resultType` dey `"task"` on `CreateTaskResult` and no dey on any other result | **MUST**, **MUST NOT** | Handles use `"task"`. `tasks/*` results use `"complete"`. | [Polymorphic results][spec-polymorphic] |
| Server return `CreateTaskResult` only after e don create the task durably | **MUST NOT** | The SQLite insert commit before the handle return. | [Task creation][spec-creation] |
| Clients follow `pollIntervalMs`, wey fit change while task dey run | **SHOULD**, **MAY** | `TaskClient.wait` use the latest interval: 250 ms while e dey work, 1000 ms while e dey wait for input. | [Task polling][spec-polling] |
| Clients save task IDs so dem fit continue polling after restart | **SHOULD** | `save_handle` and `load_handle` | [Task polling][spec-polling] |
| For `input_required`, `inputRequests` get every request wey still dey outstanding | **MUST** | `tasks/get` return `approval-1` until dem answer am. | [Task polling][spec-polling] |
| Clients treat each `inputRequests` entry like the matching standalone request | **MUST** | The default answer policy, `decline_all`, dey reject anything wey person never review. | [Task update requests][spec-update] |
| Each `inputRequests` key dey unique throughout the task lifetime | **MUST** | `approval-1` dey issue once. Client dey answer each key once. | [Task update requests][spec-update] |
| Server dey acknowledge `tasks/update` wit empty result, and e dey ignore keys wey no dey outstanding | **MUST**, **SHOULD** | Dem dey acknowledge unknown and repeated keys, but dem no get effect. | [Task update requests][spec-update] |
| Cancellation dey use `tasks/cancel`never `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Task cancellation][spec-cancel] |
| After dem acknowledge cancellation, di status fit remain `working` and fit end for state wey no be `cancelled` | **MAY** | Task wey dey work go stop for e next step. Task wey don complete go remain `completed`. | [Task cancellation][spec-cancel] |
| `failed` no dey use for tool result wey get `isError: true`. Task wey fail get `error`, and e suppose get `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Approval wey dem decline na `completed` wit `isError`. Renderer fault na `failed` wit `-32603`. | [Task execution errors][spec-exec-errors] |
| For Streamable HTTP, di client dey set `Mcp-Name` to `params.taskId` for `tasks/get`, `tasks/update`, and `tasks/cancel` | **MUST** | Di request models dey set `name_param = "taskId"`, so SDK go fill di header. | [Routing headers][spec-routing] |
| Invalid or unknown `taskId` dey return `-32602` | **MUST** for `tasks/get`, **SHOULD** for update and cancel | All three methods dey return `-32602` "Failed to retrieve task: Task not found". | [Protocol errors][spec-protocol-errors] |
| Client wey no declare am but e send `tasks/get`, `tasks/update`, or `tasks/cancel` dey get `-32021` | **MUST** | `_load` call di SDK own `require_client_extension`. | [Protocol errors][spec-protocol-errors] |
| Task IDs get enough entropy, so third party no fit guess dem | **MUST** | `secrets.token_urlsafe(32)` | [Security considerations][spec-security] |
| Server dey authenticate and authorize every task request | **MUST** | Dem dey store each task wit e owner, and dem dey load am only for dat owner. | [Security considerations][spec-security] |
| After TTL, server fit mark task `failed` and delete am | **MAY** | Di lab dey delete expired task and return `-32602` "Task has expired". | [Task polling][spec-polling] |
| For HTTP, server dey reject `Mcp-Name` header wey no match di body wit HTTP 400 and `-32020` | **MUST** (core) | `check_routing_header` | [Streamable HTTP server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Practice for dis lab

Dese choices no be spec requirements. Na engineering practice wey
dey make di lab safer or easier to follow.

- **Same error for another caller own task.** Di spec require
  authorization check for every task request, but e no define error for
  caller wey no get permission. Di lab dey return di same `-32602` "Task not found" error wey e dey return
  for task wey no dey, so caller no fit know whether another person own task
  dey exist.
- **Backoff wit jitter.** When server suggest interval, di client
  dey wait dat long plus up to 10% random jitter, wey dey spread out plenty
  clients. If no suggestion dey, e dey increase wait from 1 second reach maximum of 30
  seconds.
- **`Mcp-Name` validation for `tasks/*`.** Di core header table list
  `Mcp-Name` only for `tools/call`, `resources/read`, and `prompts/get`, and
  SDK dey check only those methods. Since di Tasks spec make clients
  send `Mcp-Name` for routing, di lab dey apply core Server Validation
  rule to `tasks/*` too, so router and server no go get different idea about
  which task di request dey refer to.
- **Worker wey lazy.** Di simulated report dey move forward one step every time dem
  load di task, based on di clock. Dis dey make tests deterministic.
  Real server dey run di work for background or for queue.
- **SQLite storage.** SQLite dey enough to prove say task dey survive
  restart. Deployment wit plenty server instances need shared storage,
  or routing by `Mcp-Name` go to di instance wey hold di task.
- **Local principal for stdio.** Stdio no get authentication, so every
  stdio task belong to di local user. For HTTP, tasks belong to di
  caller wey dem don authenticate.
- **Fixed demo tokens.** Di HTTP tests dey accept `alice-token` and
  `bob-token`. Real server dey validate tokens wey authorization server
  dey issue.

> [!WARNING]
> Task ID no prove say caller get permission to see di task. Di spec
> allow server to treat task IDs as bearer tokens for e own stored state, but
> e still require authentication and authorization check for every task
> request. Connect each task to di caller wey create am.

## Understand di server

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) dey define one extension class.
`intercept_tool_call` dey run before SDK normal tool handling, so e fit
choose di result shape:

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

`methods()` dey register `tasks/get`, `tasks/update`, and `tasks/cancel` as
`MethodBinding` objects wey SDK dey serve only for protocol version
2026-07-28. Every task method dey load di task di same way, for dis order:

1. Check say `Mcp-Name` match `params.taskId` for HTTP.
2. Check say dis request declare di extension.
3. Load di task only for di caller wey own am.
4. Delete di task and return error if e TTL don pass.
5. Move di simulated work forward reach di current time.

`tasks/cancel` only dey record di intention. Task wey dey work go stop for e next
step boundary. Task wey dey wait for input no get work wey still dey run, so dem go
cancel am immediately. Task wey don end already go keep e terminal state.

Di lab no dey implement `tasks/result` or `tasks/list`. Dem belong to di
older experimental tasks API, and dem no dey inside di extension.

## Understand di client

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) dey give you two ways to use task.

- **Transparent.** `TasksClientExtension` dey declare di extension and request
  results wit `resultType: "task"`. `Client.call_tool` then dey poll di task
  for you and return di final `CallToolResult`, so your code go look di same
  as call wey no use task at all.
- **Explicit.** `session.call_tool(..., allow_claimed=True)` dey return di raw
  handle. Save am, then later pass am to `TaskClient.wait`, wey dey poll, answer
  each input request once, and return di terminal state.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` dey turn terminal task into wetin `tools/call` go don
return. E dey raise `MCPError` for `failed` and `TaskCancelledError` for
`cancelled`.

> [!NOTE]
> Di demo dey approve di input request automatically so e fit run without
> you. For real host, show di elicitation to person, just as you go show
> direct `elicitation/create` request. Task no be channel wey get higher trust.

## Verify di behavior

From [`solution/python`](solution/python/README.md), run di 21 tests for
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Plenty tests still check negative case, so dem go fail for correct reason if
di behavior break.

| Test | Wetin e prove |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | If dem no opt in, di call dey return complete result and task store remain empty. Di same call wit opt-in dey create one task. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, and `tasks/cancel` from client wey no declare am dey return `-32021` and name di extension. Di rejected cancel no get effect. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Dem dey reject call wey no fit run without task, and dem no dey create task. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` dey advertise di extension for 2026-07-28. Dem dey reject identifier wey no get prefix. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Client wey opt in dey get immediate result from `word_count` and task from `generate_report`. Invalid arguments dey return tool error, no be task. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` dey return di final result of task. |
| `test_task_survives_client_and_server_restart` | New server and new client for di same SQLite file dey resume di saved handle reach completion. Di saved handle no hold any owner. Empty store dey return "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | If jitter dey off and fake clock dey on, di client dey wait exactly di intervals wey dem suggest (250 ms, then 1000 ms while e dey wait for input). Every `tasks/*` request dey carry e task ID inside `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Practice: jitter dey only add time and no dey pass 10%. If no suggestion dey, di delay dey double reach 30 seconds. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Wrong or missing `Mcp-Name` dey return HTTP 400 and `-32020`. Di correct one dey return di task. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` dey answer `approval-1`, and di task dey resume and complete. Dem dey ignore unknown and repeated keys. |
| `test_declined_input_completes_with_tool_error_not_failed` | Approval wey dem decline dey end as `completed` wit `isError: true`, no be `failed`. |
| `test_completed_task_carries_the_tool_result` | Task wey don complete dey carry di tool result. Task wey still dey work never get result. |
| `test_failed_task_carries_the_json_rpc_error` | Task wey fail dey carry `-32603` and status message. `final_result` dey raise am. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | After dem acknowledge cancellation, di task still dey `working`. Na `cancelled` only after e next step. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | If dem cancel task wey don finish, e go remain `completed`. Dem dey cancel task wey dey wait for input immediately. |
| `test_different_principal_is_denied_the_handle` | Another caller wey get di correct task ID go receive "Task not found" from all three task methods. Di owner task go still complete. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Unknown and expired task IDs dey return `-32602`, and dem dey delete expired task. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Di committed trace send 2026-07-28 for every request. Dem dey detect downgraded version or missing `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Fresh capture dey match di committed trace. |
| `test_documented_client_resumes_in_new_processes` | `client.py` dey run for real subprocesses, print di report wey dem show earlier, and remove e state directory. |

## Troubleshooting

| Problem | Cause and how to fix am |
| --- | --- |
| `-32021` "Client did not declare required extension" | Di request no declare `io.modelcontextprotocol/tasks`. Pass `extensions=[TasksClientExtension()]` to `Client`. Declaration dey apply to each request, so every task request must include am. |
| `-32602` "Failed to retrieve task: Task not found" | Di ID no correct, di task belong to another caller, or dem start di server wit different `--db` file. |
| `-32602` "Failed to retrieve task: Task has expired" | Di task 15-minute TTL don pass. Start new task. |
| HTTP 400 wit `-32020` | `Mcp-Name` no match `params.taskId`. Send di task request models from `client.py`, wey dey set di header for you. |
| `UnexpectedClaimedResult` | You call `session.call_tool` on task result wey no get `allow_claimed=True`. Use `Client.call_tool`, or pass `allow_claimed=True` and handle di handle by yourself. |
| `test_fresh_capture_matches_the_committed_trace` e dey fail afta SDK upgrade | Trace dey record di client name and version wey SDK use. Generate am again wit `python -W error wire_trace.py` and check di diff. |

## Wetin dis one dey replace

Di 2025-11-25 specification get one experimental
[Tasks utility](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
for di core protocol. E use one `task` parameter for di request, one blocking
`tasks/result` method, and `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) move
Tasks enter dis extension and change di design:

- Di server dey decide for each request whether to return one task. Di client just
  talk say e fit handle one.
- `tasks/get` e dey return di final result inline, so no `tasks/result`.
- No `tasks/list`, so one caller no fit discover another caller own
  Tasks.
- Input wey come during di process dey use `inputRequests` and `tasks/update`, di same shapes
  as requests wey need multiple round trips.

Dis extension no dey wire-compatible wit di experimental version. No
copy old `tasks/result` or `tasks/list` examples enter current
implementation. Server for dis lab dey answer both methods wit `-32601` Method
not found.

Dis lab na di practical follow-up to di Tasks paragraph inside
[advanced protocol features](../mcp-protocol-features/README.md#logging-and-extensions),
wey no intentionally advertise Tasks. To see oda Beta extensions, check
[Beta extensions](../mcp-beta-extensions/README.md).

## Wetin no dey included

Dem no test dis parts. Treat dem as **UNVERIFIED**.

- Oda languages. Na only di Python solution dem document here.
- Real OAuth, TLS, and network listeners. Di HTTP tests dey use one in-memory
  ASGI transport and fixed demo tokens.
- `notifications/tasks` ova `subscriptions/listen`. Server **MAY** push
  task status dis way, but dis lab only dey poll.
- Server-side rate limiting for clients wey dey poll faster dan
  `pollIntervalMs`.
- Routing by `Mcp-Name` across plenty server instances.
- Di `-32601` responses for `tasks/result` and `tasks/list` dem check
  wit one manual request, no be wit test.

## Source provenance

- [Tasks extension overview](https://modelcontextprotocol.io/extensions/tasks/overview)
  and [extensions overview](https://modelcontextprotocol.io/extensions/overview),
  wey show di Beta stage. Dem define stages for
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks specification and schema, wey dem pin to `modelcontextprotocol/ext-tasks`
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
  `mcp_types/_types.py` (di task types wey only dey for 2025-11-25).

Go back to di [module learning path](../README.md#lessons-and-sample-projects).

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
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->