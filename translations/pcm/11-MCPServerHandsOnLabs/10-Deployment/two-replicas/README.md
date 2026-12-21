# Run the same call for two real replicas

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis elective dey add to [lab 10, deployment strategies](../README.md). You go start
two MCP servers as separate operating-system processes, put round-robin proxy
for front of dem, and give dem one shared store. Then you go break one of dem on
purpose and check say your caller no notice.

Think of coat check wey get two attendants and one rack. Your ticket number dey
for rack, no be for attendant memory, so any attendant fit bring your
coat. The attendant still dey check say na your ticket. If one attendant
go take break, the other one go continue work from the same rack.

Make you keep 45–60 minutes for the local part. The Azure part no compulsory.

## Wetin you go learn

- Why server wey use 2026-07-28 no need session affinity, and wetin go replace am.
- How handle wey server issue stay tied to the caller wey create am, for
  every replica.
- How to retry safely if replica die after e commit: new JSON-RPC
  `id`, the same application operation key, and no duplicate side effect.
- How W3C `traceparent` inside `_meta` fit make you join spans from different
  replicas.
- How to measure cold and warm latency, calls for each replica, and store
  operations, then use the counts make cost *estimate*.
- Why long `subscriptions/listen` stream and serverless time limits dey pull for
  different directions.

## Wetín you need before you start

- Complete [stateless requests and explicit handles](../../../03-GettingStarted/17-stateless-core/README.md).
  Dis lab go move the replicas wey dey inside one process go real processes.
- Read [subscriptions and change events](../../../03-GettingStarted/19-subscriptions/README.md)
  make you see the contrast table wey dey later for dis lab.
- CPython 3.13.17 (the course target) and `mcp==2.3.0`. The recorded runs
  use CPython 3.13.14 for Windows.
- No Docker, cloud account, model API, or credentials dey needed for the local part.

## How the fixture join together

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
| `server.py` | One replica. Stateless Streamable HTTP `MCPServer` with JSON responses. Tools `create_basket`, `add_item`, and `view_basket`. E map bearer token to principal, add `x-replica` and `x-replica-pid` response headers, and expose `/healthz`. |
| `balancer.py` | Small round-robin reverse proxy. E no ever pin caller to any replica. If e no fit connect, e try the next replica. If replica die after dem send the request, e return `502` with `x-upstream-error: after-send`, because e no fit know whether the tool don commit. |
| `fleet.py` | E start both replicas and the balancer for temporary loopback ports, wait for `/healthz` with deadline, and kill or restart replica. |
| `client.py` | E run the scenario, record which replica serve each request, retry safely, and print the measurements. |
| `cost_estimate.py` | E turn measured counts into cost estimate with label. |
| `test_two_replicas.py` | Seven tests wey prove the invariants. |
| `Dockerfile`, `../infra/` | Optional Azure Container Apps deployment. The course authors no run am. |

The balancer na separate process instead of round robin for client side. A
client-side loop fit choose replicas by itself, but then your client go know
about replicas, na exactly wetin real load balancer dey hide. With proxy,
client go see one URL, just as e go be for Azure.

## Run am

From repository root:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

For macOS or Linux, use `python3` if `python` no dey your path.

### Wetin you suppose see

Process IDs, ports, trace IDs, and timings dey different every time wey you run am. The replica
order fit start with `B`. Na from one recorded run:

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

Each `[A#9:502 -> B#10:200]` trail list the replica, the JSON-RPC `id`, and
the HTTP status for every attempt. The Windows exit code for process wey dem kill na
`1`. Exit code `70` come from test hook wey crash replica after e
commit.

## Why session affinity no dey needed

The specification make MCP one stateless protocol. For
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servers **SHOULD NOT** require make client reuse the same connection or
process, and say state wey cross requests **MUST** get reference by explicit
identifier wey client pass for every request. The
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
remove protocol-level sessions, so no `Mcp-Session-Id` to route to.

Dat one leave two jobs for your code:

1. **Keep state outside the process.** Both replicas open the same SQLite file.
   Every tool call open e own short transaction, and writes use
   `BEGIN IMMEDIATE`, so the two processes no go mix half-finished writes.
2. **Authorize every time person use handle.** `create_basket` return
   unpredictable `basket_id`, and the store record the principal wey own
   am. `view_basket` and `add_item` check the basket *and* the owner. bob
   go get the same `Basket unavailable` answer for another person basket as for
   basket wey no dey, so the error no confirm say handle
   real.

Because both jobs dey inside code and data, the Azure Container Apps setting for
[session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
go remain for e default setting, `none`.

## Restart replica, state still dey

`fleet.kill("A")` end replica A process. The balancer connection attempt
go fail, so e send the request go B, wey go read the basket from store.
`fleet.restart("A")` start new process with new process ID and new
port, and dem tell the balancer the new address. The restarted A go then serve
basket wey e no ever see dem create. Na so scale-out work: no replica
own anything.

## Retry without duplicate side effect

The dangerous failure na when replica commit then die before e
answer. The test hook do exactly dat for the `cheese` call:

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

- **A new JSON-RPC `id` for every attempt.** The `id` only match response
  with e request. The specification require make e different from any request
  wey sender still dey wait for, and e no talk whether the work
  don happen already. The SDK assign fresh `id` for every attempt, so no
  use the `id` to find duplicate requests.
- **The same operation key for the same intention.** `add_item` and
  `create_basket` require an `operation_key`. The store save each key for each
  principal, with fingerprint of the arguments and result, for the same
  transaction as the change. If arguments repeat, e return the
  stored result with `replayed: true`. If e repeat with *different* arguments, e go
  refuse am with `Operation key already used for a different request`.

`client.py` retries only tools wey only read data or calls wey carry operation key.
Keys and baskets dey expire, so the store no go grow pass limit.

## Match traces across replicas

The specification reserve the `traceparent`, `tracestate`, and `baggage` keys
for [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context. `client.py` send one trace ID for the whole `cheese`
operation and new span ID for every attempt:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

The balancer log the trace ID wey e forward, and every replica write JSON
`tool_call` log line with `trace_id`, `parent_span_id`, `jsonrpc_id`, and
`operation_key`. For the expected output, replica A log the committed
attempt and replica B log the replay, both with trace
`ba68082fee58d280957fa593d06a6a0d`. Search for dat ID and you go see both spans.
Malformed `traceparent` no dey considered, and the replica start new trace.

Dis lab write log lines instead of exporting OpenTelemetry spans, so you
fit read dem without collector. The field names match wetin
exporter go send.

## Measure latency, calls, and store operations

The latency table get one row for every replica *process*, so replica wey dem restart
go get new row:

- **Startup ms**: from the time e start the process reach when e healthy `/healthz`.
- **Cold ms**: the first MCP request wey the process serve.
- **Warm p50 ms**: the middle value for the rest.
- **Requests** and **store operations**: wey client count, by each
  replica `/stats` route, and by the log lines. The tests check say all
  three agree.

Na loopback measurements for one machine. Dem show where time dey go,
like interpreter startup, but dem no be cloud latency. The tests check
invariants, no be timing limits: both replicas serve requests, and state remain.

## Estimate cost from wetin you measure

`cost_estimate.py` na **estimate**, wey dem label as engineering practice. E
no be bill, price list, or protocol requirement:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

The course no include prices, because dem dey change and depend on region and
currency. Copy `prices.example.json` go `prices.json`, fill in unit
prices from the Azure pricing pages wey link dey, then run:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

The estimate use vCPU and memory sizes wey match `infra/main.bicep`. E
no subtract the monthly free grant, because every
app for your subscription dey share dat grant. Linear scaling dey overestimate compute for busy app and
underestimate am when `minReplicas` keep idle replicas running, so compare am
with real figures if you deploy.

## Long-lived streams versus hosting limits

Short tool calls fit almost any host. But `subscriptions/listen` stream dey
different: na one request wey response remain open.

| Question | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| How long one request fit last? | No maximum for protocol. The stream remain open until client cancel am, server end am, or transport close. | Ingress [request timeout na 240 seconds](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium ingress, wey dey run for dedicated workload profile wey dem dey charge for, add [idle request timeout of 4–30 minutes](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (default na 4). | HTTP-triggered function gats respond within [230 seconds](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) for every plan. After dat, caller go get `502` while the function still dey run. |
| Separate execution limit | None. | No limit for each request apart from ingress. Replicas dey run until dem scale in. | Function timeout: Consumption default na 5 minutes, maximum na 10. Flex Consumption, Premium, and Dedicated: default na 30 minutes. |
| Wetin go happen if stream end unexpected? | The [transport close without completion result](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Client fit reconnect, gats send `subscriptions/listen` again, and suppose fetch current state, because missed notifications no dey play again. | Same protocol rules. Scale-in or new revision fit also end open streams. | Same protocol rules, but e happen plenty more. |
| How e fit work for dis lab | No use am. The tools for dis lab na short calls. | E good for short calls. Long streams need client wey fit reconnect and fetch data again. | Short calls dey fit. Long-lived listen stream no fit inside HTTP limit. |

Hosting limits na facts about platform. Whether to accept plenty reconnects na
engineering practice, no be protocol requirement. Whether the 240-second
Container Apps limit go cut stream wey dey send events nonstop no be verified
here. Test am for your own deployment before you depend on am.

## Optional: deploy to Azure Container Apps with small budget

> [!IMPORTANT]
> **DEPLOYMENT WEY DEM NO VERIFY.** The course authors compile and lint
> `infra/main.bicep` with Bicep CLI 0.49.2, but dem no build the image or
> deploy am. Di steps go create resources wey go cost money: one Basic
> container registry, one storage account, one Log Analytics workspace, and one
> container app. Budget go send alerts but e no go stop spending, and cost
> data fit delay for 8–24 hours. Delete everything wen you don finish.

`infra/main.bicep` dey keep di deployment small:

- `minReplicas: 0` by default, so di app [fit scale reach zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  and e no get usage charges wen e dey idle.
- `maxReplicas: 2`, na di highest wey di template allow.
- Session affinity `none`, single revision mode, and 0.25 vCPU with 0.5 GiB for each
  replica.
- One daily ingestion cap for Log Analytics and 30-day retention.
- One monthly budget wey get alerts for 50% and 90% of actual cost, and for 100% of
  forecast cost.
- Di image wey managed identity pull, and random bearer tokens wey dem pass as
  secret. Di server no go start outside loopback if e dey use di public fixture
  tokens.

> [!WARNING]
> Di template mount di SQLite file from Azure Files share. Dis one make
> dis exercise get just one moving part, but SQLite over network file system
> safe only when concurrency low, as e dey stated for
> [SQLite own guidance](https://www.sqlite.org/useovernet.html). For real
> traffic, put di same store contract inside managed database.

Deploy am with PowerShell 7 and Azure CLI. `az acr build` build di image for
Azure, so Docker no dey needed:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Di script go print MCP URL and set `TWO_REPLICAS_TOKEN` and
`TWO_REPLICAS_BOB_TOKEN` for your PowerShell session without printing dem.

To measure two warm replicas, raise di minimum only while you dey measure:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

To measure cold start, wait make di app scale reach zero. E scale down
after cooldown, so check with
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Then run di client again. E first request include replica startup.

Replica names come from di `CONTAINER_APP_REPLICA_NAME` environment variable.
Store operations and trace correlation come from
[console logs for Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Measure di real cost for Azure portal: open **Cost Management** > **Cost
analysis**, set di scope to your resource group, group am by **Meter**, and use
daily granularity. Compare am with your `cost_estimate.py` output and adjust
your assumptions. Give di data one day make e arrive.

Delete everything:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Di second command go print `false` wen deletion don finish.

## Check say e work

Run di tests from `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Wetin you suppose see: `7 passed`. Each test start e own pair of replicas, so di
test suite take one or two minutes. Add `-s` to see di latency table.

| Requirement | Test |
| --- | --- |
| Calls dey alternate between two processes, and handle from one replica dey work for di other without session header | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Another principal no get access for both replicas, and request wey no get token receive `401` | `test_other_principal_is_denied_on_either_replica` |
| Kill di replica wey create handle, continue work for di other one, restart am, then read di same state for both; bob still no get access | `test_recycling_a_replica_preserves_authorized_state` |
| Dem retry crash wey happen after commit with new JSON-RPC `id` and di same operation key, without duplicate item; if dem reuse di key with different arguments, e no go work | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| One trace ID connect di balancer and both replicas; malformed `traceparent` start new trace | `test_traceparent_correlates_spans_across_replicas` |
| Dem measure cold and warm latency, requests for each replica, and store operations, count dem three ways, then use dem for estimate wey get label | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replica wey dem bind beyond loopback no go accept di public fixture tokens | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Test yourself:

- Why fit di balancer fail over wen connection error happen, but no fit do am after e don
  send di request?
- Wetin fit go wrong if di retry use di same operation key but change di
  item?
- Which numbers for di table go change for Azure, and which ones go remain di
  same?

## Source details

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
- `Context.request_context.meta` carry di client own `_meta`, including
  `traceparent`: `src/mcp/server/mcpserver/context.py` and
  `src/mcp/server/context.py`.
- New JSON-RPC `id` for each request: `src/mcp/shared/jsonrpc_dispatcher.py`.
- One `502` from di balancer show as `MCPError` with code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, for Microsoft Learn:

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

Di course authors compile am and run lint on `infra/main.bicep` (Bicep CLI 0.49.2,
no warnings) and parse am `infra/deploy.ps1` without errors. Dem no verify:
deployment of di template, di image build, run of di deployment script,
SQLite locking for Azure Files, budget deletion, di KQL queries, real cost,
and how Container Apps or Functions handle long `subscriptions/listen`
stream.

## Wetin come next

Go back to [lab 10, deployment strategies](../README.md), or read
[scale a stateless MCP application](../../../05-AdvancedTopics/mcp-scaling/README.md)
for production patterns.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->