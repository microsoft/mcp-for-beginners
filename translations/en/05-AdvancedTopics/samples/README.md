# Runnable advanced MCP examples

These samples target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, and
`azure-ai-ml` **1.35.2**, with the complete pins in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Tests use `pytest` **9.2.0**.
Multi-round-trip requests (MRTR) let a server request input before a client
retries an operation with the response.

Follow the [module setup](../README.md#run-and-validate) to create and activate
a virtual environment. From `05-AdvancedTopics`, run:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Source | Lesson | External service |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) and [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Context handles, routing, media, progress, resources, prompts, MRTR | None; public synthetic fixtures |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Stateless Streamable HTTP, Host/Origin checks | None; arithmetic only, local and unauthenticated |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Bounded stream adapter and cleanup | None; in-process SDK queues |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direct provider replacement for Sampling | Configured Foundry model deployment |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Reviewed Azure ML job and registered-model tool | Configured workspace, job, and model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Two opposing agents plus judge over shared MCP evidence | Injected provider client |
| [Search server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Four SerpAPI tools | SerpAPI key for live execution |
| [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Approved agent function calls through modern MCP | Configured Foundry project |

Tests mock paid/cloud providers at their boundary, never as a production
fallback. The local tests don't exercise live Azure/Foundry, SerpAPI, or
distributed brokers; those require provisioned resources and credentials. No
passing local test is a cloud authorization or capacity claim.

The context server's identity binding is the launching OS user, suitable
only for local stdio. Don't expose it as a shared HTTP service. Use the
[OAuth example](../mcp-oauth2-demo/README.md) and
[security guidance](../mcp-security/README.md) for protected remote resources.

For the underlying SDK APIs, see the
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
and [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Return to the [module index](../README.md) to choose a lesson and its exercise.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->