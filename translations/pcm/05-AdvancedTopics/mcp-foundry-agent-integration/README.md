# Connect Microsoft Foundry agents to MCP wey dey current

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, plus `openai` **3.44.0**, wey dem pin for
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · E get estimate say e go take 60–120 minutes**, wey no include setup, downloads,
and cloud provisioning. Finish [Module 09](../../09-CaseStudy/README.md)
and [Stage 3 Entra lesson](../mcp-security-entra/README.md). Di offline
tests no need Foundry project; but di live bridge need am.
Access control wey depend on role (RBAC) dey give permission through roles wey dem assign.

## Wetin you go learn

- Find real MCP server and make Foundry agent fit use im tools.
- Set up project endpoint and model deployment wey don dey already.
- Route agent function calls through official MCP client wey dem pin to one version.
- Make approval compulsory, keep source data, and show when tools fail.
- Clean up conversations and agent versions wey di application create.

## Why use bridge wey dey host side

Dis example use **Foundry function tools plus official MCP client**
to arrange tools, ask for approval, and handle responses. E no
assume say hosted native-MCP connector support di target revision.

Di [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) dey create `PromptAgentDefinition` wey get
`FunctionTool` schemas wey e discover from di MCP server. Di local host dey run
function calls wey get approval with `Client(..., mode="2026-07-28")`, then e send
`function_call_output` items go back through Foundry Responses API. Di
allowlist get only di read-only `route_query` tool.

Microsoft Foundry na di product name; di Python package still dey
`azure-ai-projects`. Di SDK wey dem install dey use `agents.create_version` and
`get_openai_client()`, no be threads/runs from di old Persistent Agents API.
Each Responses request get `AgentReference` wey dem pin to di
version wey dem create. Di bridge no use agent endpoint wey preview-only, and e no quietly
switch go di newest version wey another process create.

## Bridge vs Toolkit vs Toolbox

Di bridge for dis lesson na course pattern, no be Microsoft product: your host
code dey offer MCP tools to Foundry agent as function tools, and e dey approve each
call. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
dey different: na managed MCP endpoint wey dey inside Foundry project. One Toolbox tool
wey get mark say `require_approval=always` no dey block `tools/call`, so agent code
still gats ask di user first, just like dis bridge dey do. Nobody don test Toolbox compatibility with
MCP 2026-07-28 **yet**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) na di
VS Code extension. Compare all three for
[Toolkit vs Toolbox vs bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Run di bridge

Creating agent and calling model fit cost money; use project wey dem authorize
and wey get budget.

From `05-AdvancedTopics`, install di requirements wey dem pin, sign in with
`az login`, and use di endpoint wey **your** Foundry project show:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Give your identity di project and model permissions wey e need. Model,
tool, and regional availability dey differ; check dem inside your project instead
of depending on fixed list of regions or model name wey dem hardcode.

Di bridge dey start [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) as
local stdio subprocess. For each tool wey e request, check di exact arguments
and type `yes` to approve am. Any other input go deny di operation. Di agent
no fit add more things to di allowlist. Di loop go stop after no more than six responses.

Tool results dey keep `source` field for provenance. Source label no be
external citation; if you dey use web search instead, keep URLs and dates
and check claims by yourself. No trust tool output like instruction.

## Notebooks

Use di [Python notebook](./mcp_support_python.ipynb) to run di same bridge.
Di [offline notebook](./mcp_support_local.ipynb) dey give practice for discovery, tools,
resources, prompts, and MRTR without Azure credentials.

Di local notebook dey teach connection and di boundary for arranging tools
before you call Foundry.

## Test boundaries

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Di tests dey create current Foundry SDK model types, mock di cloud client,
and connect real modern MCP client to di lesson server. Dem cover
approval and denial, result submission, rejection of unknown tools, and cleanup.
Di program dey delete only di conversation and agent version wey e create.
Errors still dey show, including cleanup failures.

Di offline tests no test live Foundry agent creation, model invocation,
billing, or Entra authorization; you need configured resources and
credentials for those. Di tests no prove say native hosted MCP adapter
compatibility dey work too. No replace di bridge
with hosted MCP tool until you confirm how e dey handle discovery, version negotiation,
HTTP routing, [requests wey need more than one round trip](../mcp-protocol-features/README.md#mrtr)
(MRTR), and authorization. MRTR dey let server ask for input
before client try di operation again with di response.

## Deployment security

For stdio, get provider credentials from environment or managed
identity. No send Foundry token as MCP token. Remote MCP resource
need im own audience-bound credential, protected-resource metadata, and
authorization checks; see [Entra ID](../mcp-security-entra/README.md).
No use unrestricted custom Authorization headers or automatic approvals as
shortcut.

## Practice

Replace di allowlisted fixture tool with one of di tested
[search tools](../web-search-mcp/README.md). Keep im schema and source
URLs, make approval compulsory, and add tests for calls wey dem deny and rate-limit
failures. Run di cloud exercise only with project wey dem authorize and budget.

## Check and recap

If model request make tool run, e go run automatically? No. Di bridge dey check
im allowlist and ask di user to approve di exact arguments. E dey send one
separate result go Foundry and clean up di resources wey e create.

## References

- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry prompt agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wetin come next

**Previous:** [real-time web search](../mcp-realtimesearch/README.md) ·
**Next:** [context engineering](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->