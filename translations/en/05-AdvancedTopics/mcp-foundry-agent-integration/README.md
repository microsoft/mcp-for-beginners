# Connect Microsoft Foundry agents to current MCP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, and `openai` **3.44.0**, pinned in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and the [Stage 3 Entra lesson](../mcp-security-entra/README.md). The offline
tests don't require a Foundry project; the live bridge does.
Role-based access control (RBAC) grants permissions through assigned roles.

## Learning objectives

- Discover a real MCP server and make its tools available to a Foundry agent.
- Configure a project endpoint and an existing model deployment.
- Route agent function calls through an official, version-pinned MCP client.
- Require approval, preserve source data, and surface tool failures.
- Clean up conversations and agent versions created by the application.

## Why use a host-side bridge

This example uses **Foundry function tools plus the official MCP client**
to orchestrate tools, request approval, and handle responses. It doesn't
assume that a hosted native-MCP connector supports the target revision.

The [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) creates a `PromptAgentDefinition` with
`FunctionTool` schemas discovered from the MCP server. The local host executes
approved function calls using `Client(..., mode="2026-07-28")`, then sends
`function_call_output` items back through the Foundry Responses API. The
allowlist contains only the read-only `route_query` tool.

Microsoft Foundry is the product name; the Python package remains
`azure-ai-projects`. The installed SDK uses `agents.create_version` and
`get_openai_client()`, not threads/runs from the older Persistent Agents API.
Each Responses request includes an `AgentReference` pinned to the created
version. The bridge doesn't use the preview-only agent endpoint or silently
switch to the newest version created by another process.

## Bridge vs Toolkit vs Toolbox

This lesson's bridge is a course pattern, not a Microsoft product: your host
code offers MCP tools to a Foundry agent as function tools and approves each
call. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
is different: a managed MCP endpoint in a Foundry project. A Toolbox tool
marked `require_approval=always` doesn't block `tools/call`, so agent code
must still ask the user first, as this bridge does. Toolbox compatibility with
MCP 2026-07-28 **hasn't been tested**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) is the
VS Code extension. Compare all three in
[Toolkit vs Toolbox vs bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Run the bridge

Creating an agent and invoking a model can incur charges; use an authorized
project with a budget.

From `05-AdvancedTopics`, install the pinned requirements, sign in with
`az login`, and use the endpoint shown by **your** Foundry project:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Grant your identity the required project and model permissions. Model,
tool, and regional availability vary; verify them in your project rather
than relying on a fixed list of regions or a hardcoded model name.

The bridge launches [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) as a
local stdio subprocess. For each requested tool, inspect its exact arguments
and type `yes` to approve. Any other input denies the operation. The agent
can't expand the allowlist. The loop stops after at most six responses.

Tool results preserve a `source` field for provenance. A source label isn't
an external citation; when using web search instead, preserve URLs and dates
and verify claims independently. Tool output isn't a trusted instruction.

## Notebooks

Use the [Python notebook](./mcp_support_python.ipynb) to run the same bridge.
The [offline notebook](./mcp_support_local.ipynb) exercises discovery, tools,
resources, prompts, and MRTR without Azure credentials.

The local notebook teaches the connection and tool-orchestration boundary
before you invoke Foundry.

## Test boundaries

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

The tests instantiate current Foundry SDK model types, mock the cloud client,
and connect an actual modern MCP client to the lesson server. They cover
approval and denial, result submission, unknown-tool rejection, and cleanup.
The program deletes only the conversation and agent version it created.
Errors remain visible, including cleanup failures.

The offline tests don't exercise live Foundry agent creation, model invocation,
billing, or Entra authorization; those require configured resources and
credentials. The tests also don't establish native hosted MCP adapter
compatibility. Don't replace the bridge
with a hosted MCP tool until you verify its discovery, version negotiation,
HTTP routing, [multi-round-trip requests](../mcp-protocol-features/README.md#mrtr)
(MRTR), and authorization behavior. An MRTR lets a server ask for input
before the client retries an operation with the response.

## Deployment security

For stdio, retrieve provider credentials from the environment or managed
identity. Never send the Foundry token as an MCP token. A remote MCP resource
needs its own audience-bound credential, protected-resource metadata, and
authorization checks; see [Entra ID](../mcp-security-entra/README.md).
Don't use unrestricted custom Authorization headers or automatic approvals as
a shortcut.

## Exercise

Replace the allowlisted fixture tool with one of the tested
[search tools](../web-search-mcp/README.md). Preserve its schema and source
URLs, require approval, and add tests for denied calls and rate-limit
failures. Run the cloud exercise only with an authorized project and budget.

## Check and recap

Does a model's tool request automatically run a tool? No. The bridge checks
its allowlist and asks the user to approve the exact arguments. It sends a
separate result back to Foundry and cleans up the resources it created.

## References

- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry prompt agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## What's next

**Previous:** [real-time web search](../mcp-realtimesearch/README.md) ·
**Next:** [context engineering](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->