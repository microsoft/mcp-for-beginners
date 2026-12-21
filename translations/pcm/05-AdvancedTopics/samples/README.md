# MCP examples wey advanced fit run

Dis samples dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, and
`azure-ai-ml` **1.35.2**, wey get all pinned versions inside
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Tests dey use `pytest` **9.2.0**.
Requests wey go round trip plenty times (MRTR) make server fit request input before client
try operation again with the response.

Follow [module setup](../README.md#run-and-validate) to create and activate
virtual environment. From `05-AdvancedTopics`, run:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Source | Lesson | External service |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) and [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Context handles, routing, media, progress, resources, prompts, MRTR | None; public synthetic fixtures |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Stateless Streamable HTTP, Host/Origin checks | None; na arithmetic only, local and no authentication |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Bounded stream adapter and cleanup | None; queues inside process for SDK |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direct provider replacement for Sampling | Configured Foundry model deployment |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Reviewed Azure ML job and registered-model tool | Configured workspace, job, and model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Two agents wey dey oppose each other plus judge using shared MCP evidence | Injected provider client |
| [Search server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Four SerpAPI tools | SerpAPI key for live execution |
| [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Approved agent function calls through modern MCP | Configured Foundry project |

Tests dey mock paid/cloud providers for their boundary; dem no ever use am as production
fallback. Local tests no test Azure live/Foundry, SerpAPI, or
distributed brokers; dem need resources and credentials wey don provision. No
local test wey pass mean say cloud don authorize am or say e get capacity.

The context server dey use the identity of the OS user wey launch am, so e suit
only for local stdio. No expose am as shared HTTP service. Use
[OAuth example](../mcp-oauth2-demo/README.md) and
[security guidance](../mcp-security/README.md) for remote resources wey get protection.

For SDK APIs wey dey underneath, see
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
and [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Go back to [module index](../README.md) to choose lesson and the exercise wey go with am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->