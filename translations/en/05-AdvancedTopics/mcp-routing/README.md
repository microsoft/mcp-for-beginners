# Route MCP tool requests

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0** from the module's
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
Routing chooses the destination that handles a request.
Backpressure slows or rejects new work when a service reaches its capacity.
An idempotent operation can be repeated without causing an additional effect.

## Learning objectives

- Implement content-based routing to known services.
- Distinguish application routing from HTTP method/name routing.
- Plan load balancing with deadlines, health checks, and backpressure.
- Apply authorization before selecting a backend.

## Run the example

The [advanced server](../../../../05-AdvancedTopics/samples/advanced_server.py) exposes the
`route_query` tool through the official MCP SDK. Its topic enum selects
one of two known backends, `weather` or `security`, and returns both text and
a source identifier. Unsupported destinations fail schema validation.

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

The client prints protocol discovery and the fixture documents; it doesn't
call `route_query`. The test calls that tool with `security` and checks that
the result's `source` is `security`; it also checks that an arbitrary URL is
rejected. Expect pytest's pass/fail summary. If `mcp` can't be imported,
activate the environment in the [module setup](../README.md#run-and-validate).

The [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
shows a model selecting this tool, with an explicit allowlist and approval
before the host performs the call. The model can't supply an arbitrary
destination URL or change which tools are permitted.

## Routing layers

| Layer | Responsibility |
| --- | --- |
| MCP HTTP transport | Match `Mcp-Method`/`Mcp-Name` to the operation |
| Application policy | Check identity, permissions, inputs, and destinations |
| Content router | Select an eligible backend for the requested topic |
| Load balancer | Choose a healthy replica within the authorized backend |
| Provider client | Bound requests; use service-specific credentials |

Routing headers aren't identity assertions. Don't use model-generated headers
to bypass policy. A topic or document name selects context, not privileges.

## Scale the decision safely

Use explicit routing rules before introducing a model-based classifier.
Measure classifier error, latency, and cost against labeled queries. If a
classifier can't choose confidently, return an explicit unsupported request
or ask for clarification through a
[multi-round-trip request (MRTR)](../mcp-protocol-features/README.md). In an
MRTR, the server asks for input and the client retries with the response.
Don't silently send sensitive data to a different provider.

Within an authorized backend, use measured queue depth, latency, and health
for balancing. Bound concurrency and retries; a tool invocation with external
side effects needs idempotency before failover. Circuit breakers must report
the unavailable service, not return invented results.

MCP no longer supplies a protocol session for affinity. Put required
cross-call state in an authorized shared backend and pass a
[server-minted handle](../mcp-root-contexts/README.md). Discovery and tool
catalogs must not vary with a connection.

## Exercise

Add a third allowlisted topic, then test its route and rejection of an
arbitrary URL. Design a two-replica backend and specify its deadline,
concurrency cap, health policy, and retry rules. The local example doesn't
measure load or exercise distributed failover; test those against your
deployment before relying on them.

## Check and recap

Can a model select an arbitrary backend URL in this example? No. The tool
accepts only the `weather` and `security` topics. Routing chooses a
destination after policy checks; the routing choice itself isn't authorization.

## What's next

**Previous:** [explicit context](../mcp-root-contexts/README.md) ·
**Next:** [call a model directly](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->