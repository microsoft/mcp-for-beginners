# Wetin be Foundry Toolbox?

**Optional – cloud dey required.** Dis lesson no dey inside free beginner track.

**Level:** Intermediate; optional. **Estimated time:** 15 minutes for di
hands-on steps if you don already get toolbox, 30–45 minutes if you include di
reading. **Wetin you need before you start:** [Create a client](../02-client/README.md),
[Inspect and debug a server](../13-mcp-inspector/README.md), and
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Optional path:** After [Inspect and debug a server](../13-mcp-inspector/README.md);
den return to [di learning path](../README.md#your-learning-path).

> [!WARNING]
> **Azure dey required (paid resources).** You need Azure subscription, a
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project wey get toolbox, and one deployed model. These resources fit cost money
> as long as dem dey available. Skip dis lesson if you dey follow di free beginner
> track; nothing for di rest of di course depend on am.

<!-- Separate callouts. -->

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint warning:** Dat target apply to di local code and
tools for dis course, no be Microsoft's hosted service. Dis lesson no confirm which MCP
revision di hosted Foundry Toolbox endpoint dey use, and di course never
test dat endpoint against `2026-07-28`. Before you rely on any `2026-07-28`
behavior, check di
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
and di protocol version wey your client actually negotiate; di
[Step 3 script](#step-3-list-tools-with-python) go print am. Track your progress for
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Clean up when you finish

Dis lesson only read from toolbox, so e no create resources. If you
create toolbox or project just for dis lesson, delete am afterwards so you
go stop paying for am:

1. Clear di access token from your shell (see [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` for PowerShell, or `unset TOKEN` for bash.
2. Delete di toolbox with di
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 or later with di `microsoft.foundry` extension), or delete am
   from di Toolboxes tab for Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   After you delete toolbox, e endpoint go stop working.
3. If na resource group you create only for dis lesson, delete di resource
   group for di Azure portal, or run `azd down` from di project folder wey
   create am. `azd down` e go permanently delete everything for dat resource
   group, so no run am for shared or existing project. See
   [Clean up resources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Wetin you go learn

By di end of dis lesson, you go fit:

- Explain wetin Foundry toolbox be and di kinds of tools e fit group.
- Describe how agents dey connect to toolbox.
- Sign in with Microsoft Entra ID and list di tools wey toolbox get with MCP Inspector
  and with Python MCP client.
- Explain why `require_approval=always` no dey stop tool call by itself.

## Toolkit, Toolbox and bridge na different things

**Foundry Toolkit** na VS Code extension. **Foundry Toolbox** na managed
MCP endpoint for Foundry project; na dis one dis lesson dey cover. Di
**MCP bridge** for [lesson 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
na course pattern wey your own code dey pass MCP tools give agent. See
di [comparison table](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) and
di [glossary](../../00-Introduction/glossary.md#foundry-toolbox).

## Wetin be toolbox?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
na set of selected tools wey Foundry dey expose through **one MCP-compatible
endpoint**. You build am once inside Foundry project, and any agent or MCP client
wey get access fit discover and use di tools. Each tool credentials dey live
inside project connections, no be for your agent code.

Each change to toolbox dey create immutable **version**. Di first version
go become di `default_version`; you must promote later versions before agents
fit see dem.

### Kinds of tools wey toolbox fit group

According to di [list of supported tools](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
one toolbox fit combine:

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  including [managed MCP servers wey connector namespaces power](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Preview**)
- [OpenAPI tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ and reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  wey add `tool_search` and `call_tool` helpers for big toolboxes
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Preview**)

Some agent tools no fit enter toolbox, including
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
No be every tool type dey available for every region or with every model.

## How toolbox dey connect to agents

Toolbox na MCP server wey people reach through Streamable HTTP. Callers dey send
Microsoft Entra bearer token for di scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Text alternative:* agent or MCP client dey send MCP requests with Entra
token go one toolbox endpoint. Di toolbox dey forward each call go di matching
MCP server, OpenAPI tool, A2A agent, or built-in tool, using di credentials
wey dey stored for di project's connections.

Common ways to connect:

- **Hosted agents** with di Microsoft-maintained
  [Python and .NET integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (see [hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** with [Use Foundry Toolbox with LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Any MCP client**, like MCP Inspector or di Python client for dis
  lesson, to check which tools toolbox dey expose.

Toolbox get two [endpoint patterns](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Role | Endpoint | Wetin to use am for |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Connect agents; e always dey serve di `default_version` |
| Developer | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test one specific version before you promote am |

`{project_endpoint}` e look like
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Na your agent work to approve

Toolbox fit mark tool `require_approval=always`. Di endpoint **no dey
block** `tools/call` for dat tool: agent still fit call am without anybody
asking. Your agent own code must show di user di tool name and
arguments, wait for yes, and na only then make di call. System prompt by itself
no dey enforce dis. See
[Enforce tool approval](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
di approval guidance for [Add an LLM to your client](../03-llm-client/README.md),
and typed-`yes` approval for
[lesson 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Listing tools no dey run dem. Di examples for dis lesson only list tools.

## Before you start

You need:

- Existing Foundry project wey already get toolbox. To create one, follow
  [Create and manage a toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  or di [toolbox quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Di **Foundry User** role for di project
  ([prerequisites](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Di [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  wey don sign in with `az login` to di tenant wey own di project.
- Node.js 26.14.0 LTS for MCP Inspector, and Python 3.13 for Python client.

### Get di toolbox endpoint

Use di **consumer** endpoint. Either:

- For VS Code, select **Foundry Toolkit** for di Activity Bar. Under
  **My Resources**, expand your project, then **Tools**. For di **Toolboxes**
  tab, copy di value for di **Endpoint URL** column.
- Or run `azd ai toolbox show <toolbox-name>` and build di URL from di
  consumer pattern wey dey above.

Store am inside environment variable. For PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

For bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Step 1: Sign in and get token

Inspector need bearer token. Get short-lived Entra token for Foundry and
keep am inside environment variable. Never put token inside URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Treat di token like password. No print am, share am or commit am.
> Tokens wey you type for command line fit enter shell history or process
> lists, so clear di variable when you finish (see
> [Clean up](#clean-up-when-you-finish)).

## Step 2: List tools with MCP Inspector

Run di pinned Inspector CLI against di toolbox. E dey send `tools/list` and
print di result.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Each tool for di result get `name`, a `description`, an `inputSchema`, and,
for toolbox tools, a `_meta.tool_configuration.require_approval` value. Di
Inspector dey redact sensitive headers when e dey print dem. For more Inspector
options, see [Inspect and debug a server](../13-mcp-inspector/README.md).

## Step 3: List tools with Python

Di [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script dey sign in with
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
wey dey reuse your `az login` session. E dey connect to toolbox, list every
tool, and print each tool name, approval setting and description. E never
call any tool and e never print di token.

From di `16-foundry-toolbox/python` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Di script dey read `TOOLBOX_ENDPOINT` from environment. You fit copy instead
`.env.example` go `.env` and paste di endpoint there; `.env` Git dey ignore
. If di variable no dey set, di script go stop before e sign in.

Di main part of di script dey send token as header and ask for di tools:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` dey allow di client fall back to di older connection handshake when
server need am. Di script dey print di protocol version wey di client actually
negotiate, so you fit see wetin your toolbox use.

Example output (na only illustration; your tool names, version and descriptions
go different):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

If `send_email` agent use dem, di agent code go need ask di
user before e call am.

## Other languages

Microsoft dey maintain toolbox integrations for **Python and .NET** only, so dis
lesson no include TypeScript, Java or Rust samples. To call toolbox from
another language, you go use plain MCP Streamable HTTP client, get your own
Entra token for `https://ai.azure.com/.default`, and implement di hosted-agent
runtime contract by yourself
([Use toolbox with hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Dem plan samples for other languages once dem fit show am without
custom sign-in code.

## Troubleshooting

| Wetin you notice | Wetin to check |
| --- | --- |
| HTTP 401 | Di token don expire or e use wrong scope. Get new token for `https://ai.azure.com/.default`. |
| HTTP 403 | Two access checks dey: your identity wey dey call toolbox, and di toolbox wey dey call each downstream tool. Check di project, version and your role first; see [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| No tools, or tools no plenty as you expect | Check di toolbox name and make sure di default version get di tools. For MCP, A2A or OpenAPI tools, check their connections and permissions. Built-in tools fit still dey provision; wait small and try again. |
| Tools for one new version no dey show | Consumer endpoint dey serve only di default version. [Promote di version](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), or test am with developer endpoint. |
| Any other thing | Follow am [Troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) and [Diagnose discovery failures](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). No ever put tokens inside support requests. |

## Test wetin you don understand

1. Which one be di managed MCP endpoint: Foundry Toolkit or Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit na di VS Code extension.*
2. Dem mark one tool `require_approval=always`. Toolbox go refuse one
   `tools/call` wey nobody approve? *No. Code for your agent gats ask di user
   first.*
3. Why use consumer endpoint inside agents? *E dey always serve di default
   version, so you fit promote one new version without changing agent code.*

## Summary and next step

One Foundry toolbox dey put plenty kinds of tools behind one MCP endpoint, wey don sign in
with Microsoft Entra ID. You list im tools with Inspector and Python
without running any of dem. Remember to [clean am up](#clean-up-when-you-finish),
den go back to [di learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->