# What is Foundry Toolbox?

**Optional – cloud required.** This lesson is outside the free beginner track.

**Level:** Intermediate; optional. **Planning estimate:** 15 minutes for the
hands-on steps if you already have a toolbox, 30–45 minutes including the
reading. **Prerequisite:** [Create a client](../02-client/README.md),
[Inspect and debug a server](../13-mcp-inspector/README.md), and
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Optional path:** After [Inspect and debug a server](../13-mcp-inspector/README.md);
then return to [the learning path](../README.md#your-learning-path).

> [!WARNING]
> **Requires Azure (paid resources).** You need an Azure subscription, a
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project with a toolbox, and a deployed model. These resources can cost money
> while they exist. Skip this lesson if you're following the free beginner
> track; nothing later in the course depends on it.

<!-- Separate callouts. -->

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint caveat:** That target applies to this course's local code and
tooling, not to Microsoft's hosted service. This lesson doesn't attest which MCP
revision the hosted Foundry Toolbox endpoint speaks, and the course hasn't
tested that endpoint against `2026-07-28`. Before you rely on any `2026-07-28`
behavior, check the
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
and the protocol version your client actually negotiates; the
[Step 3 script](#step-3-list-tools-with-python) prints it. Track progress in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Clean up when you finish

This lesson only reads from a toolbox, so it doesn't create resources. If you
created a toolbox or project just for this lesson, delete it afterwards so you
stop paying for it:

1. Clear the access token from your shell (see [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` in PowerShell, or `unset TOKEN` in bash.
2. Delete the toolbox with the
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 or later with the `microsoft.foundry` extension), or delete it
   from the Toolboxes tab in Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   After you delete a toolbox, its endpoint stops working.
3. If you created a resource group only for this lesson, delete the resource
   group in the Azure portal, or run `azd down` from the project folder that
   created it. `azd down` permanently deletes everything in that resource
   group, so don't run it against a shared or existing project. See
   [Clean up resources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## What you'll learn

By the end of this lesson, you'll be able to:

- Explain what a Foundry toolbox is and which tool types it can group.
- Describe how agents connect to a toolbox.
- Sign in with Microsoft Entra ID and list a toolbox's tools with MCP Inspector
  and with a Python MCP client.
- Explain why `require_approval=always` doesn't stop a tool call on its own.

## Toolkit, Toolbox and bridge are different things

**Foundry Toolkit** is a VS Code extension. **Foundry Toolbox** is a managed
MCP endpoint in a Foundry project; it's what this lesson covers. The
**MCP bridge** in [lesson 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
is a course pattern in which your own code passes MCP tools to an agent. See
the [comparison table](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) and
the [glossary](../../00-Introduction/glossary.md#foundry-toolbox).

## What is a toolbox?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
is a curated set of tools that Foundry exposes through **one MCP-compatible
endpoint**. You build it once in a Foundry project, and any agent or MCP client
with access can discover and use its tools. The credentials for each tool live
in project connections, not in your agent's code.

Each change to a toolbox creates an immutable **version**. The first version
becomes the `default_version`; later versions must be promoted before agents
see them.

### Tool types a toolbox can group

According to the [supported tools list](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
one toolbox can combine:

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  including [managed MCP servers powered by connector namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Preview**)
- [OpenAPI tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ and the reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  which adds `tool_search` and `call_tool` helpers for large toolboxes
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Preview**)

Some agent tools can't go in a toolbox, including
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Not every tool type is available in every region or with every model.

## How a toolbox connects to agents

The toolbox is an MCP server reached over Streamable HTTP. Callers send a
Microsoft Entra bearer token for the scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Text alternative:* an agent or MCP client sends MCP requests with an Entra
token to one toolbox endpoint. The toolbox forwards each call to the matching
MCP server, OpenAPI tool, A2A agent, or built-in tool, using the credentials
stored in the project's connections.

Common ways to connect:

- **Hosted agents** with the Microsoft-maintained
  [Python and .NET integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (see [hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** with [Use Foundry Toolbox with LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Any MCP client**, such as MCP Inspector or the Python client in this
  lesson, for checking which tools a toolbox exposes.

A toolbox has two [endpoint patterns](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Role | Endpoint | Use it to |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Connect agents; always serves the `default_version` |
| Developer | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test a specific version before promoting it |

`{project_endpoint}` looks like
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Approval is your agent's job

A toolbox can mark a tool `require_approval=always`. The endpoint **doesn't
block** `tools/call` for that tool: an agent can still call it without anyone
being asked. Your agent's own code must show the user the tool name and
arguments, wait for a yes, and only then make the call. A system prompt alone
doesn't enforce this. See
[Enforce tool approval](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
the approval guidance in [Add an LLM to your client](../03-llm-client/README.md),
and the typed-`yes` approval in
[lesson 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Listing tools doesn't run them. The examples in this lesson only list tools.

## Before you start

You need:

- An existing Foundry project that already has a toolbox. To create one, follow
  [Create and manage a toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  or the [toolbox quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- The **Foundry User** role on the project
  ([prerequisites](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  signed in with `az login` to the tenant that owns the project.
- Node.js 26.14.0 LTS for MCP Inspector, and Python 3.13 for the Python client.

### Get the toolbox endpoint

Use the **consumer** endpoint. Either:

- In VS Code, select **Foundry Toolkit** in the Activity Bar. Under
  **My Resources**, expand your project, then **Tools**. On the **Toolboxes**
  tab, copy the value in the **Endpoint URL** column.
- Or run `azd ai toolbox show <toolbox-name>` and build the URL from the
  consumer pattern above.

Store it in an environment variable. In PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

In bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Step 1: Sign in and get a token

Inspector needs a bearer token. Get a short-lived Entra token for Foundry and
keep it in an environment variable. Never put a token in the URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Treat the token like a password. Don't print it, share it or commit it.
> Tokens typed on a command line can end up in shell history or process
> lists, so clear the variable when you finish (see
> [Clean up](#clean-up-when-you-finish)).

## Step 2: List tools with MCP Inspector

Run the pinned Inspector CLI against the toolbox. It sends `tools/list` and
prints the result.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Each tool in the result has a `name`, a `description`, an `inputSchema`, and,
for toolbox tools, a `_meta.tool_configuration.require_approval` value. The
Inspector redacts sensitive headers when it prints them. For more Inspector
options, see [Inspect and debug a server](../13-mcp-inspector/README.md).

## Step 3: List tools with Python

The [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script signs in with
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
which reuses your `az login` session. It connects to the toolbox, lists every
tool, and prints each tool's name, approval setting and description. It never
calls a tool and never prints the token.

From the `16-foundry-toolbox/python` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

The script reads `TOOLBOX_ENDPOINT` from the environment. You can instead copy
`.env.example` to `.env` and paste the endpoint there; `.env` is ignored by
Git. If the variable is missing, the script stops before signing in.

The core of the script sends the token as a header and asks for the tools:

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

`mode="auto"` lets the client fall back to the older connection handshake when
a server needs it. The script prints the protocol version the client actually
negotiated, so you can see what your toolbox used.

Example output (illustrative only; your tool names, version and descriptions
will differ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

If `send_email` were used by an agent, the agent's code would need to ask the
user before calling it.

## Other languages

Microsoft maintains toolbox integrations for **Python and .NET** only, so this
lesson doesn't include TypeScript, Java or Rust samples. To call a toolbox from
another language, you'd use a plain MCP Streamable HTTP client, get your own
Entra token for `https://ai.azure.com/.default`, and implement the hosted-agent
runtime contract yourself
([Use a toolbox with a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Samples for other languages are planned once that can be shown without
custom sign-in code.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| HTTP 401 | The token expired or used the wrong scope. Get a new token for `https://ai.azure.com/.default`. |
| HTTP 403 | There are two access checks: your identity calling the toolbox, and the toolbox calling each downstream tool. Check the project, version and your role first; see [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| No tools, or fewer than expected | Check the toolbox name and that the default version has the tools. For MCP, A2A or OpenAPI tools, check their connections and permissions. Built-in tools might still be provisioning; wait a few seconds and retry. |
| A new version's tools don't appear | The consumer endpoint serves only the default version. [Promote the version](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), or test it with the developer endpoint. |
| Anything else | Follow [Troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) and [Diagnose discovery failures](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Never include tokens in support requests. |

## Check your understanding

1. Which is the managed MCP endpoint: Foundry Toolkit or Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit is the VS Code extension.*
2. A tool is marked `require_approval=always`. Will the toolbox refuse a
   `tools/call` that nobody approved? *No. Your agent's code must ask the user
   first.*
3. Why use the consumer endpoint in agents? *It always serves the default
   version, so you can promote a new version without changing agent code.*

## Summary and next step

A Foundry toolbox puts many kinds of tools behind one MCP endpoint, signed in
with Microsoft Entra ID. You listed its tools with Inspector and Python
without running any of them. Remember to [clean up](#clean-up-when-you-finish),
then return to [the learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->