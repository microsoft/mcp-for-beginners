# Runnable advanced MCP examples

These samples target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, and
`azure-ai-ml` **1.35.2**, with the complete pins in
[requirements.txt](../requirements.txt). Tests use `pytest` **9.2.0**.

From `05-AdvancedTopics`, create and activate a virtual environment, then:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Source | Lesson | External service |
| --- | --- | --- |
| [advanced_server.py](./advanced_server.py) and [client](./advanced_client.py) | Context handles, routing, media, progress, resources, prompts, MRTR | None; public synthetic fixtures |
| [http_server.py](./http_server.py) | Stateless Streamable HTTP, Host/Origin checks | None; arithmetic only, local and unauthenticated |
| [queue_transport.py](./queue_transport.py) | Bounded stream adapter and cleanup | None; in-process SDK queues |
| [generation_server.py](./generation_server.py) | Direct provider replacement for Sampling | Configured Foundry model deployment |
| [ml_server.py](./ml_server.py) | Reviewed Azure ML job and registered-model tool | Configured workspace, job, and model |
| [debate.py](./debate.py) | Two opposing agents plus judge over shared MCP evidence | Injected provider client |
| [Search server](../web-search-mcp/server.py) | Four SerpAPI tools | SerpAPI key for live execution |
| [Foundry bridge](../mcp-foundry-agent-integration/foundry_bridge.py) | Approved agent function calls through modern MCP | Configured Foundry project |

Tests mock paid/cloud providers at their boundary, never as a production
fallback. **Live Azure/Foundry, SerpAPI, and distributed brokers are UNVERIFIED
without provisioned resources and credentials.** No passing local test is a
cloud authorization or capacity claim.

The context server's identity binding is the launching OS user, suitable
only for local stdio. Don't expose it as a shared HTTP service. Use the
[OAuth example](../mcp-oauth2-demo/README.md) and
[security guidance](../mcp-security/README.md) for protected remote resources.

## Source provenance

SDK patterns were checked against
`modelcontextprotocol/python-sdk@v2.3.0:README.md`, the installed 2.3.0 public
types, `Context.input_responses`, `ClientSession.call_tool`, and low-level
`Server` callback signatures. MRTR is implemented explicitly, not through
the legacy `Context.elicit()` back-channel. Foundry request shapes follow
the official [function-calling sample](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
and current installed Azure/OpenAI types. Azure ML uses the
[official SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

These repository-local samples replace unsupported inline implementations;
lesson READMEs link to tested source instead of maintaining divergent code
copies. No separate samples repository is configured.
