# Change transport without changing MCP

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and di official `mcp` SDK **2.3.0**, wey dem pin for
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, wey no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare di [local test environment](../README.md#run-and-validate).
Transport dey carry MCP messages between client and server.
Poison message dey fail processing again and again, so e need deliberate
handling policy instead of retry wey no go ever end.
You fit repeat idempotent operation without e causing any extra effect.
Server-sent events (SSE) na one way wey server fit use send events over HTTP.
JSON-RPC na di message format wey dem dey use for requests and responses.
Request wey get plenty round trips (MRTR) dey allow server ask for input before client
try di operation again with response.

## Wetin you go learn

- Separate JSON-RPC/MCP meaning from how transport dey deliver messages.
- Build bounded queues, response correlation, and cancellation cleanup.
- Keep metadata for each request and di current discovery behavior.
- Assess Event Grid/and Event Hubs designs without making up SDK interfaces.
- Prefer standard transports when client wey fit work with different systems need connect.

## Run di example

Di [queue transport](../../../../05-AdvancedTopics/samples/queue_transport.py) dey show
di adapter boundary. E dey use public low-level `Server` callbacks,
official SDK memory streams, and `ClientSession`.

From `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Di queue example dey show one `echo` tool and print `Bounded queue transport`.
Di tests dey report summary of wetin pass/and fail. If `mcp` no fit import, activate
di environment from di [module setup](../README.md#run-and-validate).

Two bounded queues wey carry one message each dey move `SessionMessage` objects between di
client and server. Di SDK dey handle request IDs, discovery, version metadata,
schemas, and response envelopes. Di adapter dey start di server inside task
group and cancel am, then/join am when di connection close. Payload validation
dey limit di echo input to 1,000 characters.

Dis na **teaching transport wey dey run inside one process**, no be broker wire format,
durable queue, or distributed authorization mechanism. E no claim say e fit connect to
Event Grid, Event Hubs, Kafka, or Pulsar. Real network adapter
must serialize and validate frames and authenticate di people wey connect to am separately.

## Keep di current agreement

Each request dey stand by itself; discovery no dey create session.
Use `server/discover`, version and client capabilities for each request, and
`resultType` for results. Stable lists include current cache hints. Keep di
transport message identity separate from JSON-RPC request ID.

Send progress and diagnostic notifications for each request together with di
operation wey start am. Return MRTR `input_required` results and process di
client retry instead of making reverse RPCs wey nobody ask for. Validate any
continuation state and no assume say queue partition mean authorization.

At-least-once delivery from durable broker no mean say tool wey cause side effect go run
exactly-once. Define application idempotency, duplicate suppression, bounded
retention, deadlines, cancellation, and how to handle poison messages. Redelivery
after outcome wey no clear must no quietly run paid operation two times.

## Standard HTTP alternative

Di [HTTP sample](../../../../05-AdvancedTopics/samples/http_server.py) dey use official Streamable HTTP
transport and loopback Host/Origin checks. Run am from di module directory:

```powershell
python samples\http_server.py
```

Current POST requests carry `Mcp-Method` and `Mcp-Name` where e dey required.
`MCP-Protocol-Version` and body metadata suppose agree. GET streams, SSE event
IDs, `Last-Event-ID` redelivery, and protocol session headers no dey part of
di current transport. Change notifications wey last long dey use
`subscriptions/listen` POST stream wey dem opt into.

Di local arithmetic server no get authentication by design and e no contain
protected data. Use di [OAuth example](../mcp-oauth2-demo/README.md) before
you design remote deployment wey need protection.

## Event Grid and Event Hubs design exercise

Keep standard MCP endpoint for di edge and use di broker behind one tool,
unless client and server both plan to implement di same custom
transport. Dis dey keep client interoperability and separate broker
delivery semantics from protocol behavior.

For Event Grid, decide how webhook go confirm say e receive event separately from
tool completion, how dem go detect duplicate events, and where person fit
get reply. For Event Hubs, define partition keys, consumer checkpoints,
ordering, and retention. For both designs, use managed credentials, least
privilege, encryption, safe telemetry, and authorization for each operation.

Test delivery wey no follow order, duplicate delivery, messages wey too big,
cancellation, requests wey don expire, and replies wey lost. Measure latency and queue
depth under workload wey get limit. Di queue sample tests no prove say live
Azure broker delivery, deployment, or performance dey work; you need provisioned
resources and separate tests for those ones.

## Check and recap

Di in-process queue example dey provide durable delivery? No. E get bounded
queues wey dey show message exchange and cleanup inside one process. Adapter wey dey distributed
need authentication, delivery, and replay behavior wey dem verify separately,
while e dey keep di MCP request and response agreement.

## References

- [Transport requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wetin dey come next

**Previous:** [context engineering](../mcp-contextengineering/README.md) ·
**Next:** [protocol features](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->