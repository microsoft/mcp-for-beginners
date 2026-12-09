# Scale a stateless MCP application

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Runnable examples use Python **3.13.17**, `mcp` **2.3.0**, and the module's
[pinned dependencies](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
Scaling increases capacity by adding resources or service copies (replicas).
For example, p95 latency is the response time at or below which 95% of the
measured requests completed.
Time to live (TTL) is the interval for which a cached result can be reused.
An idempotent operation can be repeated without causing an additional effect.
Server-sent events (SSE) carry server events over HTTP. JSON-RPC is the
message format used for requests and responses.

## Learning objectives

- Scale replicas without relying on MCP connection state.
- Bound CPU, I/O, concurrency, and provider cost.
- Use cache hints without crossing authorization boundaries.
- Design failure handling and measure throughput and tail latency.

## Start with the actual protocol

Use [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). It exposes an arithmetic
tool, uses Streamable HTTP, and
binds only to loopback with Host and Origin checks.

From `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

The server listens on `http://127.0.0.1:8000` and stays running until you
press Ctrl+C. A running process alone doesn't demonstrate scaling. If the
port is already in use, stop the other local service or choose a free port in
a copy of the example before retrying.

This is a public-data **local fixture**, not an authenticated deployment.
For protected workloads, start from the
[OAuth sample](../mcp-oauth2-demo/README.md) and
[security requirements](../mcp-security/README.md) before exposing a service.

## Horizontal and vertical scaling

Each current request carries protocol version and client capabilities;
there is no initialization handshake or `Mcp-Session-Id`. Stateless
replicas can serve independent requests. Discovery isn't sticky session
creation, and catalog lists don't vary by connection.

Keep application state in an authorized shared service, referenced by
explicit server-minted handles. The
[context fixture](../../../../05-AdvancedTopics/samples/advanced_server.py) deliberately stores its
short-lived handles in one process: it demonstrates ownership and expiry,
**not** a distributed store. Moving it behind a load balancer without
replacing that storage would make handles unavailable on other replicas.

For vertical scaling, reuse provider connections, make I/O cancellation-aware,
avoid blocking the event loop, and bound work per call. The search server
reuses one HTTP client; `stream_observations` accepts only 1-10 records.
Use a bounded worker pool for CPU-heavy work rather than creating unlimited
tasks.

## Caching

Discovery, lists, and resource reads include `ttlMs` and `cacheScope`.
Honor a zero TTL and the distinction between public and private cache data.
Cache keys for protected content must include the authorization context and
relevant parameters; a shared URI alone isn't enough.

Return tools in a stable order and invalidate cached data deliberately.
Never cache an upstream timeout or authorization failure as an empty
successful result. Respect provider freshness and licensing constraints.

## Reliability and observability

Set end-to-end deadlines and per-provider timeouts. Bound retries, add jitter
where appropriate, and require application idempotency for retried side
effects. A disconnected response isn't proof that an operation didn't run.
SSE event IDs and `Last-Event-ID` redelivery aren't part of the current
transport; reissue an appropriate request with a new JSON-RPC ID.

Measure request rate, error rate, queue depth, resource use, and p50/p95/p99
latency. Keep tokens and private tool data out of telemetry. Separate
admission failures, provider failures, and protocol errors.

## Exercise and evidence

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

These are functional checks, not a capacity benchmark. Design a load test
with a fixed workload, concurrency limit, target latency, and failure budget.
Run it against two protected replicas and a shared context store. The local
checks don't establish distributed load, autoscaling, or cloud failover; those
require a provisioned deployment and measurements.

## Check and recap

Can two replicas safely share this fixture's context handles as written? No.
The handles live in one process. A multi-replica deployment needs an
authorized shared store, per-use checks, and measured capacity rather than
assuming that functional tests establish a throughput target.

## What's next

**Previous:** [call a model directly](../mcp-sampling/README.md) ·
**Next:** [security](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->