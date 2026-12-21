# Route MCP tool requests

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0** wey dey for di module ein
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare di [local test environment](../README.md#run-and-validate).
Routing dey choose di place wey go handle request.
Backpressure dey slow down or reject new work wen service reach im capacity.
You fit repeat idempotent operation without causing any extra effect.

## Wetin you go learn

- Implement content-based routing to services wey don already dey known.
- Know di difference between application routing and HTTP method/name routing.
- Plan load balancing wit deadlines, health checks, and backpressure.
- Apply authorization before you choose backend.

## Run di example

Di [advanced server](../../../../05-AdvancedTopics/samples/advanced_server.py) dey expose di
`route_query` tool through di official MCP SDK. Im topic enum dey choose
one out of two known backends, `weather` or `security`, and e dey return both text and
one source identifier. Destinations wey no dey supported go fail schema validation.

From `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Di client dey print protocol discovery and di fixture documents; e no
call `route_query`. Di test dey call dat tool wit `security` and check say
di result ein `source` na `security`; e still check say any URL wey no dey allowed
go get rejected. Expect pytest ein pass/fail summary. If `mcp` no fit import
activate di environment wey dey inside di [module setup](../README.md#run-and-validate).

Di [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
dey show model wey dey select dis tool, wit clear allowlist and approval
before di host make di call. Di model no fit provide any
destination URL or change di tools wey dem permit.

## Routing layers

| Layer | Responsibility |
| --- | --- |
| MCP HTTP transport | Match `Mcp-Method`/`Mcp-Name` to di operation |
| Application policy | Check identity, permissions, inputs, and destinations |
| Content router | Choose backend wey fit handle di topic wey dem request |
| Load balancer | Choose healthy replica inside di backend wey authorization don allow |
| Provider client | Put limit for requests; use credentials wey fit dat service |

Routing headers no be proof of identity. No use headers wey model generate
to bypass policy. Topic or document name dey choose context, no be privileges.

## Scale di decision safely

Use clear routing rules before you bring in classifier wey dey based on model.
Measure classifier error, latency, and cost wit labeled queries. If
classifier no fit choose wit confidence, return clear unsupported request
or ask make dem clarify through
[request wey get multiple round trips (MRTR)](../mcp-protocol-features/README.md). For
MRTR, di server dey ask for input and di client dey try again wit di response.
No send sensitive data go another provider without telling anybody.

Inside backend wey authorization don allow, use measured queue depth, latency, and health
for balancing. Put limit on concurrency and retries; tool invocation wey get external
side effects need idempotency before failover. Circuit breakers must report
di service wey no dey available, no be results wey dem make up.

MCP no longer dey provide protocol session for affinity. Put any state wey need to last
across calls inside shared backend wey authorization don allow, then pass
[handle wey server create](../mcp-root-contexts/README.md). Discovery and tool
catalogs must no change based on connection.

## Try am

Add third topic wey dey on di allowlist, then test im route and make sure say e reject
any URL. Design backend wit two replicas and state im deadline,
concurrency cap, health policy, and retry rules. Di local example no
measure load or test distributed failover; test dem against your
deployment before you rely on dem.

## Check and recap

Model fit choose any backend URL for dis example? No. Di tool
dey accept only di `weather` and `security` topics. Routing dey choose
destination after policy checks; di routing choice itself no be authorization.

## Wetin come next

**Previous:** [clear context](../mcp-root-contexts/README.md) ·
**Next:** [call model directly](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->