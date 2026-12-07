# Adapt a transport without changing MCP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and the official `mcp` SDK **2.3.0**, pinned in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
A transport carries MCP messages between a client and server.
A poison message repeatedly fails processing and requires a deliberate
handling policy rather than an endless retry loop.
An idempotent operation can be repeated without causing an additional effect.
Server-sent events (SSE) are a way for a server to send events over HTTP.
JSON-RPC is the message format used for requests and responses.
A multi-round-trip request (MRTR) lets a server ask for input before the client
retries the operation with a response.

## Learning objectives

- Separate JSON-RPC/MCP semantics from a transport's delivery mechanism.
- Implement bounded queues, response correlation, and cancellation cleanup.
- Preserve per-request metadata and current discovery behavior.
- Evaluate Event Grid/Event Hubs designs without inventing SDK interfaces.
- Prefer standard transports when an interoperable client needs to connect.

## Run the example

The [queue transport](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrates
the adapter boundary. It uses public low-level `Server` callbacks,
official SDK memory streams, and `ClientSession`.

From `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

The queue example lists an `echo` tool and prints `Bounded queue transport`.
The tests report their pass/fail summary. If `mcp` can't be imported, activate
the environment from the [module setup](../README.md#run-and-validate).

Two bounded one-message queues carry `SessionMessage` objects between the
client and server. The SDK handles request IDs, discovery, version metadata,
schemas, and response envelopes. The adapter starts the server in a task
group and cancels/joins it when the connection closes. Payload validation
limits the echo input to 1,000 characters.

This is an **in-process teaching transport**, not a broker wire format,
durable queue, or distributed authorization mechanism. It doesn't claim
Event Grid, Event Hubs, Kafka, or Pulsar connectivity. A real network adapter
must serialize and validate frames and authenticate its peers independently.

## Preserve the current contract

Every request is self-contained; discovery doesn't create a session.
Use `server/discover`, per-request version and client capabilities, and
`resultType` on results. Stable lists include current cache hints. Keep the
transport's message identity distinct from the JSON-RPC request ID.

Deliver request-scoped progress and diagnostic notifications with the
originating operation. Return MRTR `input_required` results and process the
client's retry instead of making unsolicited reverse RPCs. Validate any
continuation state and don't infer authorization from a queue partition.

A durable broker's at-least-once delivery doesn't make a side-effecting tool
exactly-once. Define application idempotency, duplicate suppression, bounded
retention, deadlines, cancellation, and poison-message handling. Redelivery
after an uncertain outcome must not silently execute a paid operation twice.

## Standard HTTP alternative

The [HTTP sample](../../../../05-AdvancedTopics/samples/http_server.py) uses the official Streamable HTTP
transport and loopback Host/Origin checks. Run it from the module directory:

```powershell
python samples\http_server.py
```

Current POST requests carry `Mcp-Method` and `Mcp-Name` where required.
`MCP-Protocol-Version` and body metadata must agree. GET streams, SSE event
IDs, `Last-Event-ID` redelivery, and protocol session headers aren't part of
the current transport. Long-lived change notifications use an opted-in
`subscriptions/listen` POST stream.

The local arithmetic server is deliberately unauthenticated and contains no
protected data. Use the [OAuth example](../mcp-oauth2-demo/README.md) before
designing a protected remote deployment.

## Event Grid and Event Hubs design exercise

Keep a standard MCP endpoint at the edge and use the broker behind a tool
unless both client and server intentionally implement the same custom
transport. This preserves client interoperability and isolates broker
delivery semantics from protocol behavior.

For Event Grid, decide how a webhook acknowledges receipt separately from
tool completion, how duplicate events are detected, and where a reply can be
retrieved. For Event Hubs, define partition keys, consumer checkpoints,
ordering, and retention. In both designs, use managed credentials, least
privilege, encryption, safe telemetry, and per-operation authorization.

Test out-of-order delivery, duplicate delivery, oversized messages,
cancellation, expired requests, and lost replies. Measure latency and queue
depth under a bounded workload. The queue sample's tests don't establish live
Azure broker delivery, deployment, or performance; those require provisioned
resources and separate tests.

## Check and recap

Does the in-process queue example provide durable delivery? No. Its bounded
queues demonstrate message exchange and cleanup in one process. A distributed
adapter needs independently verified authentication, delivery, and replay
behavior, while preserving the MCP request and response contract.

## References

- [Transport requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## What's next

**Previous:** [context engineering](../mcp-contextengineering/README.md) ·
**Next:** [protocol features](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->