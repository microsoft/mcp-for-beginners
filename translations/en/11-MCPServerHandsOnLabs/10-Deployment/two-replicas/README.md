# Run the same call on two real replicas

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This elective extends [lab 10, deployment strategies](../README.md). You start
two MCP servers as separate operating-system processes, put a round-robin proxy
in front of them, and give them one shared store. Then you break one of them on
purpose and check that your caller doesn't notice.

Think of a coat check with two attendants and one rack. Your ticket number is
on the rack, not in an attendant's memory, so either attendant can fetch your
coat. The attendant still checks that the ticket is yours. If one attendant
goes on a break, the other keeps working from the same rack.

Allow 45–60 minutes for the local part. The Azure part is optional.

## What you'll learn

- Why a 2026-07-28 server needs no session affinity, and what replaces it.
- How a server-issued handle stays bound to the caller that created it, on
  every replica.
- How to retry safely when a replica dies after it commits: a new JSON-RPC
  `id`, the same application operation key, and no duplicate side effect.
- How a W3C `traceparent` in `_meta` lets you join spans from different
  replicas.
- How to measure cold and warm latency, calls per replica, and store
  operations, then turn the counts into a cost *estimate*.
- Why a long `subscriptions/listen` stream and serverless time limits pull in
  different directions.

## Prerequisites

- Complete [stateless requests and explicit handles](../../../03-GettingStarted/17-stateless-core/README.md).
  This lab moves its in-process replicas into real processes.
- Read [subscriptions and change events](../../../03-GettingStarted/19-subscriptions/README.md)
  for the contrast table later in this lab.
- CPython 3.13.17 (the course target) and `mcp==2.3.0`. The recorded runs
  below used CPython 3.13.14 on Windows.
- No Docker, cloud account, model API, or credentials for the local part.

## How the fixture fits together

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| File | Role |
| --- | --- |
| `server.py` | One replica. Stateless Streamable HTTP `MCPServer` with JSON responses. Tools `create_basket`, `add_item`, and `view_basket`. Maps a bearer token to a principal, adds `x-replica` and `x-replica-pid` response headers, and exposes `/healthz`. |
| `balancer.py` | A small round-robin reverse proxy. It never pins a caller to a replica. If it can't connect, it tries the next replica. If a replica dies after the request was sent, it returns `502` with `x-upstream-error: after-send`, because it can't know whether the tool committed. |
| `fleet.py` | Starts both replicas and the balancer on ephemeral loopback ports, waits for `/healthz` with a deadline, and kills or restarts a replica. |
| `client.py` | Runs the scenario, records which replica served each request, retries safely, and prints the measurements. |
| `cost_estimate.py` | Turns measured counts into a labeled cost estimate. |
| `test_two_replicas.py` | Seven tests that prove the invariants. |
| `Dockerfile`, `../infra/` | Optional Azure Container Apps deployment. Not run by the course authors. |

The balancer is a separate process rather than a client-side round robin. A
client-side loop could pick replicas itself, but then your client would know
about replicas, which is exactly what a real load balancer hides. With a proxy,
the client sees one URL, like it would in Azure.

## Run it

From the repository root:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

On macOS or Linux, use `python3` if `python` isn't on your path.

### Expected output

Process IDs, ports, trace IDs, and timings differ on every run. The replica
order can start with `B`. This is from a recorded run:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Each `[A#9:502 -> B#10:200]` trail lists the replica, the JSON-RPC `id`, and
the HTTP status for every attempt. The Windows exit code for a killed process is
`1`. Exit code `70` comes from the test hook that crashes a replica after it
commits.

## Why no session affinity is needed

The specification makes MCP a stateless protocol. In
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servers **SHOULD NOT** require that a client reuse the same connection or
process, and state that spans requests **MUST** be referenced by an explicit
identifier the client passes on each request. The
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
removed protocol-level sessions, so there's no `Mcp-Session-Id` to route on.

That leaves two jobs for your code:

1. **Keep state outside the process.** Both replicas open the same SQLite file.
   Every tool call opens its own short transaction, and writes use
   `BEGIN IMMEDIATE`, so the two processes never interleave half a write.
2. **Authorize every use of a handle.** `create_basket` returns an
   unpredictable `basket_id`, and the store records the principal that owns
   it. `view_basket` and `add_item` look up the basket *and* the owner. bob
   gets the same `Basket unavailable` answer for someone else's basket as for a
   basket that doesn't exist, so the error doesn't confirm that a handle is
   real.

Because both jobs live in code and data, the Azure Container Apps setting for
[session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
stays at its default, `none`.

## Recycle a replica and keep state

`fleet.kill("A")` ends replica A's process. The balancer's connection attempt
fails, so it sends the request to B, which reads the basket from the store.
`fleet.restart("A")` starts a new process with a new process ID and a new
port, and the balancer is told the new address. The restarted A then serves a
basket it never saw being created. That's the scale-out property: no replica
owns anything.

## Retry without a duplicate side effect

The dangerous failure is a replica that commits and then dies before it
answers. The test hook does exactly that for the `cheese` call:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Two rules make the retry safe:

- **A new JSON-RPC `id` for each attempt.** The `id` only pairs a response
  with its request. The specification requires it to differ from any request
  the sender is still waiting on, and it says nothing about whether the work
  already happened. The SDK allocates a fresh `id` for every attempt, so don't
  use the `id` to detect duplicates.
- **The same operation key for the same intent.** `add_item` and
  `create_basket` require an `operation_key`. The store saves each key, per
  principal, with a fingerprint of the arguments and the result, in the same
  transaction as the change. A repeat with the same arguments returns the
  stored result with `replayed: true`. A repeat with *different* arguments is
  refused with `Operation key already used for a different request`.

`client.py` retries only read-only tools or calls that carry an operation key.
Keys and baskets expire, so the store stays bounded.

## Correlate traces across replicas

The specification reserves the `traceparent`, `tracestate`, and `baggage` keys
in [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
for W3C Trace Context. `client.py` sends one trace ID for the whole `cheese`
operation and a new span ID for each attempt:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

The balancer logs the trace ID it forwarded, and each replica writes a JSON
`tool_call` log line with `trace_id`, `parent_span_id`, `jsonrpc_id`, and
`operation_key`. In the expected output, replica A logged the committed
attempt and replica B logged the replay, both under trace
`ba68082fee58d280957fa593d06a6a0d`. Search for that ID and you get both spans.
A malformed `traceparent` is ignored, and the replica starts a new trace.

This lab writes log lines rather than exporting OpenTelemetry spans, so you
can read them without a collector. The field names line up with what an
exporter would send.

## Measure latency, calls, and store operations

The latency table has one row per replica *process*, so a restarted replica
gets a new row:

- **Startup ms**: from spawning the process to a healthy `/healthz`.
- **Cold ms**: the first MCP request that process served.
- **Warm p50 ms**: the median of the rest.
- **Requests** and **store operations**: counted by the client, by each
  replica's `/stats` route, and by the log lines. The tests check that the
  three agree.

These are loopback measurements on one machine. They show where time goes,
such as interpreter startup, but they aren't cloud latency. The tests check
invariants, not timing thresholds: both replicas served, and state survived.

## Estimate cost from what you measured

`cost_estimate.py` is an **estimate**, labeled as engineering practice. It
isn't a bill, a price list, or a protocol requirement:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

The course doesn't ship prices, because they change and depend on region and
currency. Copy `prices.example.json` to `prices.json`, fill in the unit
prices from the linked Azure pricing pages, and run:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

The estimate uses vCPU and memory sizes that match `infra/main.bicep`. It
doesn't subtract the monthly free grant, because that grant is shared by every
app in your subscription. Linear scaling overstates compute for a busy app and
understates it when `minReplicas` keeps idle replicas running, so compare it
with real numbers if you deploy.

## Long-lived streams versus hosting limits

Short tool calls fit almost any host. A `subscriptions/listen` stream is
different: it's one request whose response stays open.

| Question | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| How long can one request last? | No protocol maximum. The stream stays open until the client cancels, the server ends it, or the transport closes. | Ingress [request timeout is 240 seconds](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium ingress, which runs on a billed dedicated workload profile, adds an [idle request timeout of 4–30 minutes](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (default 4). | An HTTP-triggered function must respond within [230 seconds](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) on every plan. After that the caller gets `502` while the function keeps running. |
| Separate execution limit | None. | None per request beyond ingress. Replicas run until they scale in. | Function timeout: Consumption 5 minutes by default, 10 maximum. Flex Consumption, Premium, and Dedicated: 30 minutes by default. |
| What happens when the stream ends unexpectedly? | The [transport closes without a completion result](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). The client may reconnect, must send `subscriptions/listen` again, and should fetch current state, because missed notifications aren't replayed. | Same protocol rules. A scale-in or a new revision can also end open streams. | Same protocol rules, hit far more often. |
| Fit for this lab | Not used. This lab's tools are short calls. | Good fit for short calls. Long streams need a reconnect-and-refetch client. | Short calls fit. A long-lived listen stream doesn't fit the HTTP limit. |

Hosting limits are platform facts. Whether to accept frequent reconnects is
engineering practice, not a protocol requirement. Whether the 240-second
Container Apps limit cuts a stream that keeps sending events isn't verified
here. Test it on your own deployment before you rely on it.

## Optional: deploy to Azure Container Apps on a budget

> [!IMPORTANT]
> **UNVERIFIED deployment.** The course authors compiled and linted
> `infra/main.bicep` with Bicep CLI 0.49.2, but didn't build the image or
> deploy it. The steps create billable resources: a Basic
> container registry, a storage account, a Log Analytics workspace, and a
> container app. A budget sends alerts but doesn't stop spending, and cost
> data can lag by 8–24 hours. Tear everything down when you finish.

`infra/main.bicep` keeps the deployment small:

- `minReplicas: 0` by default, so the app [scales to zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  and has no usage charges while idle.
- `maxReplicas: 2`, the most the template allows.
- Session affinity `none`, single revision mode, and 0.25 vCPU with 0.5 GiB per
  replica.
- A Log Analytics daily ingestion cap and 30-day retention.
- A monthly budget with alerts at 50% and 90% of actual cost and at 100% of
  forecast cost.
- The image pulled with a managed identity, and random bearer tokens passed as
  a secret. The server refuses to start off loopback with the public fixture
  tokens.

> [!WARNING]
> The template mounts the SQLite file from an Azure Files share. That keeps
> this exercise to one moving part, but SQLite over a network file system is
> only safe for low concurrency, per
> [SQLite's own guidance](https://www.sqlite.org/useovernet.html). For real
> traffic, put the same store contract in a managed database.

Deploy with PowerShell 7 and the Azure CLI. `az acr build` builds the image in
Azure, so you don't need Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

The script prints the MCP URL and sets `TWO_REPLICAS_TOKEN` and
`TWO_REPLICAS_BOB_TOKEN` in your PowerShell session without printing them.

To measure two warm replicas, raise the floor only while you measure:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

To measure a cold start, wait until the app has scaled to zero. Scale-in
happens after a cooldown, so check with
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Then run the client again. Its first request includes replica startup.

Replica names come from the `CONTAINER_APP_REPLICA_NAME` environment variable.
Store operations and trace correlation come from
[console logs in Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Measure real cost in the Azure portal: open **Cost Management** > **Cost
analysis**, set the scope to your resource group, group by **Meter**, and use
daily granularity. Compare it with your `cost_estimate.py` output and adjust
your assumptions. Allow a day for the data to arrive.

Tear everything down:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

The second command prints `false` when deletion finishes.

## Verify

Run the tests from `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Expected result: `7 passed`. Each test starts its own pair of replicas, so the
suite takes a minute or two. Add `-s` to see the latency table.

| Criterion | Test |
| --- | --- |
| Calls alternate between two processes, and a handle from one replica works on the other with no session header | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Another principal is denied on both replicas, and a request with no token gets `401` | `test_other_principal_is_denied_on_either_replica` |
| Kill the replica that created a handle, keep working on the other, restart it, and read the same state on both; bob is still denied | `test_recycling_a_replica_preserves_authorized_state` |
| A crash after commit is retried with a new JSON-RPC `id` and the same operation key, with no duplicate item; reusing the key for different arguments is refused | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| One trace ID links the balancer and both replicas; a malformed `traceparent` starts a new trace | `test_traceparent_correlates_spans_across_replicas` |
| Cold and warm latency, requests per replica, and store operations are measured, counted three ways, and fed into a labeled estimate | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| A replica bound beyond loopback refuses the public fixture tokens | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Check yourself:

- Why can the balancer fail over on a connection error but not after it has
  sent the request?
- What would go wrong if the retry reused the operation key but changed the
  item?
- Which numbers in the table would change on Azure, and which would stay the
  same?

## Source provenance

Specification (2026-07-28):

- [Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  and [`_meta` trace context](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Subscriptions and cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, and `streamable_http_app()` with
  `stateless_http=True` and `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` carries the client's `_meta`, including
  `traceparent`: `src/mcp/server/mcpserver/context.py` and
  `src/mcp/server/context.py`.
- A new JSON-RPC `id` per request: `src/mcp/shared/jsonrpc_dispatcher.py`.
- A `502` from the balancer surfaces as `MCPError` with code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, on Microsoft Learn:

- [Ingress overview](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  and [environment ingress settings](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Scaling rules and replica limits](https://learn.microsoft.com/azure/container-apps/scale-app),
  [health probes](https://learn.microsoft.com/azure/container-apps/health-probes),
  and [Azure Files storage mounts](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Billing and free grant](https://learn.microsoft.com/azure/container-apps/billing)
  and [built-in environment variables](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions timeouts](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  and [HTTP trigger limits](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Create budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  and [Log Analytics daily cap](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Prices: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), and
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

The course authors compiled and linted `infra/main.bicep` (Bicep CLI 0.49.2,
no warnings) and parsed `infra/deploy.ps1` without errors. Not verified: a
deployment of the template, the image build, a run of the deployment script,
SQLite locking on Azure Files, budget deletion, the KQL queries, real cost,
and how Container Apps or Functions treat a long `subscriptions/listen`
stream.

## What's next

Return to [lab 10, deployment strategies](../README.md), or read
[scale a stateless MCP application](../../../05-AdvancedTopics/mcp-scaling/README.md)
for production patterns.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->