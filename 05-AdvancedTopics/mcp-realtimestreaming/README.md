# Process real-time data through MCP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Runnable examples use Python **3.13.17** and `mcp` **2.3.0** from
[requirements.txt](../requirements.txt).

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
- Design a Kafka/Pulsar integration behind an interoperable MCP endpoint.

## Run the example

Start with `stream_observations` in
[advanced_server.py](../samples/advanced_server.py). It processes 1-10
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
The [queue adapter](../samples/queue_transport.py) demonstrates bounded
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

## Check and recap

Is the progress stream from one tool call a durable broker subscription?
No. It belongs to that request; durable replay and checkpoints are separate
application and broker concerns. The local example processes a bounded
synthetic batch, not live events.

## What's next

**Previous:** [web search](../web-search-mcp/README.md) ·
**Next:** [real-time web search](../mcp-realtimesearch/README.md).
