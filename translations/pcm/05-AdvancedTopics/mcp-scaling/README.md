# Scale one MCP application wey no dey keep state

Dis lesson dey focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Examples wey you fit run dey use Python **3.13.17**, `mcp` **2.3.0**, and the module
[dependencies wey dem pin down](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Time wey e go take na 60–120 minutes**, no count setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
Scaling dey increase capacity by adding resources or more copies of the service (replicas).
For example, p95 latency na the response time wey 95% of the
requests wey dem measure finish within
Time to live (TTL) na the time wey cached result fit dey reused.
You fit repeat idempotent operation without e causing another effect.
Events wey server send (SSE) carry server events through HTTP. JSON-RPC na the
message format wey dem use for requests and responses.

## Wetin you go learn

- Scale replicas without depending on MCP connection state.
- Set limit for CPU, I/O, concurrency, and provider cost.
- Use cache hints without crossing authorization boundaries.
- Plan how to handle failures and measure throughput and tail latency.

## Start with the real protocol

Use [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). E get one arithmetic
tool, e use Streamable HTTP, and e
bind only to loopback with Host and Origin checks.

From `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

The server dey listen on `http://127.0.0.1:8000` and e go keep running until you
press Ctrl+C. Process wey dey run no show by itself say e dey scale. If the
port don already dey use, stop the other local service or choose free port inside
one copy of the example before you try again.

Na public-data **local fixture**, no be authenticated deployment.
For workloads wey need protection, start with the
[OAuth sample](../mcp-oauth2-demo/README.md) and
[security requirements](../mcp-security/README.md) before you expose service.

## Horizontal and vertical scaling

Each request wey dey current carry protocol version and client capabilities;
no initialization handshake dey or `Mcp-Session-Id`. Replicas wey no dey keep state
fit handle separate requests. Discovery no dey create sticky session, and catalog lists no dey change from one connection to another.
Create session

Keep application state inside authorized shared service, and refer to am with
handles wey server mint explicitly. The
[context fixture](../../../../05-AdvancedTopics/samples/advanced_server.py) deliberately keep its
handles wey no last long for one process: e dey show ownership and expiry,
**no be** distributed store. If you move am behind load balancer without
replacing that storage, other replicas no go get the handles.

For vertical scaling, reuse provider connections, make I/O cancellation-aware,
no block the event loop, and limit the work for each call. The search server
dey reuse one HTTP client; `stream_observations` e only accept 1-10 records.
Use worker pool wey get limit for CPU-heavy work instead of creating unlimited
tasks.

## Caching

Discovery, lists, and resource reads include `ttlMs` and `cacheScope`.
Follow zero TTL and the difference between public and private cache data.
Cache keys for protected content must include the authorization context and
relevant parameters; URI by itself no dey enough.

Return tools in steady order and invalidate cached data on purpose.
Never cache upstream timeout or authorization failure as empty
successful result. Respect provider freshness and licensing rules.

## Reliability and observability

Set end-to-end deadlines and per-provider timeouts. Limit retries, add jitter
where e make sense, and require application idempotency for side
effects wey you retry. Response wey disconnect no prove say operation no run.
SSE event IDs and `Last-Event-ID` redelivery no dey part of the current
transport; send suitable request again with new JSON-RPC ID.

Measure request rate, error rate, queue depth, resource use, and p50/p95/p99
latency. No put tokens and private tool data inside telemetry. Separate
admission failures, provider failures, and protocol errors.

## Test am and gather evidence

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

These na functional checks, no be capacity benchmark. Plan load test
with fixed workload, concurrency limit, target latency, and failure budget.
Run am against two protected replicas and shared context store. The local
checks no prove distributed load, autoscaling, or cloud failover; those things
need deployment wey don provision and measurements.

## Check and recap

Two replicas fit safely share the context handles for this fixture as e be? No.
The handles dey inside one process. Deployment with many replicas need
authorized shared store, checks for every use, and measured capacity instead of
assuming say functional tests prove throughput target.

## Wetin come next

**Previous:** [call a model directly](../mcp-sampling/README.md) ·
**Next:** [security](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->