# Build a hosted agent with Foundry Toolbox

**Optional – cloud required.** This lesson is outside the free beginner track.

**Stage 5 · Advanced · Optional.** **Planning estimate:** 60–90 minutes,
excluding cloud provisioning. **Prerequisite:**
[What is Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lesson 3.16) and
[Integrate MCP with Foundry agents](../mcp-foundry-agent-integration/README.md)
(lesson 5.13).

> [!WARNING]
> **Requires Azure (paid resources).** You need an Azure subscription, a
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project with a toolbox, and a deployed model. These resources can cost money
> while they exist. Skip this lesson if you're following the free beginner
> track; nothing later in the course depends on it. When you finish, follow
> [Clean up when you finish](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint caveat:** That target applies to this course's local code and
tooling, not to Microsoft's hosted service. This lesson doesn't attest which MCP
revision the hosted Foundry Toolbox endpoint speaks, and the course hasn't
tested that endpoint against `2026-07-28`. The samples here call the toolbox
through Microsoft's agent libraries, so they don't print a protocol version.
Before you rely on any `2026-07-28` behavior, check the
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
and run the
[lesson 3.16 list script](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
which prints the version your toolbox negotiates. Track progress in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## What you'll learn

By the end of this lesson, you'll be able to:

- Run a hosted agent in Python or .NET that gets its tools from a Foundry
  toolbox.
- Show that `require_approval=always` doesn't stop a tool call by itself, and
  add a caller-side approval check that asks the user first.
- Pin an agent to one toolbox version, and explain how promotion works.
- Explain when to turn on tool search for a large toolbox.
- Describe how a toolbox signs in to a downstream tool on a user's behalf.

## Toolkit, Toolbox and bridge are different things

**Foundry Toolkit** is a VS Code extension that can generate starter code for a
toolbox. **Foundry Toolbox** is the managed MCP endpoint this lesson uses. The
**MCP bridge** in [lesson 5.13](../mcp-foundry-agent-integration/README.md) is
a course pattern in which your own code passes MCP tools to an agent. See the
[comparison table](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
and the glossary entries for
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) and
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## How the sample fits together

Each sample has two programs:

- A **hosted agent** that serves the Responses protocol on
  `http://localhost:8088`. It connects to your toolbox over MCP with a
  Microsoft Entra token and lets the model choose tools.
- A small **caller** that sends a question to the agent. When the agent wants
  to run a tool that needs approval, the caller shows the tool name and
  arguments and asks you `y/N` before anything runs.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Text alternative:* you ask the caller a question, and the caller sends it to
the hosted agent. The agent lists the toolbox's tools. When the model picks a
tool that needs approval, the agent returns an approval request instead of
calling it. The caller shows you the tool name and arguments and asks for `y`.
It sends your answer back in the same conversation. The agent calls the tool
only if you approved; otherwise it answers without the tool.

| Language | Hosted agent | Caller | Approval check |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Setup and run steps are in the [Python README](python/README.md) and the
[.NET README](dotnet/README.md).

## Approval is your code's job

In a toolbox, you can mark a tool `require_approval=always`
([Configure require_approval on a tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
That setting is **metadata**. The toolbox MCP endpoint **doesn't block**
`tools/call` for that tool, so an agent can still call it without anyone being
asked. A sentence in the system prompt such as "always ask first" doesn't
enforce anything either. The code that runs the agent has to pause, ask the
user, and resume only after a yes. See
[Enforce tool approval](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

The agent frameworks help, but they aren't the check:

- In Python, `FoundryToolbox` reads the tool's `require_approval` metadata
  when you don't set `approval_mode`, and turns a call to that tool into an
  `mcp_approval_request`.
- In .NET, `AddFoundryToolboxes` wraps `always` tools so that they produce an
  approval request instead of running.

Both only **create** the request. Something still has to show it to a person
and send back an answer. In these samples that's the caller, and the decision
is made by one small function you can test:

- It approves only when you type `y` or `yes`.
- It **denies** anything else, including an empty line.
- It **denies** when there's no one to ask (for example, input is piped or the
  program runs in CI).
- It **denies** a request it didn't receive, or one with a missing tool name or
  arguments that aren't a JSON object.
- It sends the answer as an `mcp_approval_response` with the matching
  `approval_request_id`, in the same conversation (`previous_response_id`).

Python (`approval.py`, abridged; the full version also prints why it denied):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) follows the same rules in `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Don't turn off response storage.** The hosted agent keeps each pending
> approval request so it can match your answer to it. If the caller sends
> `"store": false`, the Python host doesn't save that state, and your
> `mcp_approval_response` can't be matched. The samples never set `store`.

Learn recommends using `require_approval: never` unless your runtime can pause,
collect an answer and resume. These samples can, which is why they keep
`always`. Compare this with the course's other approval material:

- The approval guidance in [Add an LLM to your client](../../03-GettingStarted/03-llm-client/README.md).
- The typed-`yes` approval in [lesson 5.13](../mcp-foundry-agent-integration/README.md).
- [Approval is your agent's job](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  in lesson 3.16.
- The [security module](../../02-Security/README.md).

## Pin a toolbox version

Every change to a toolbox creates a new, immutable **version**
([Manage toolbox versions](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
The first version becomes the toolbox's `default_version`. Later versions don't
reach agents until you
[promote one to default](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

A toolbox has two endpoints
([Get the toolbox MCP endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Role | Endpoint | Behavior |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Always serves the current `default_version` |
| Developer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Serves exactly that version |

Choose the one that fits
([Choose the toolbox endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Follow the default** (consumer endpoint). Promoting a new version changes
  your agent's tools without a redeploy. Both samples do this by default.
- **Pin a version** (developer endpoint). Your agent keeps the same tools
  until you change its configuration. Use this to test a version before you
  promote it, or to roll out changes one agent at a time.

In the Python sample, pin a version by setting `TOOLBOX_ENDPOINT` to the
developer endpoint; it takes priority over `TOOLBOX_NAME`. The .NET sample
uses `AddFoundryToolboxes` with a toolbox name, which connects to the consumer
endpoint and follows the default version.

## Find tools in a large toolbox

When a toolbox holds many tools, sending all their descriptions to the model
wastes context and makes wrong choices more likely.
[Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
fixes this. Add `{"type": "toolbox_search"}` to the toolbox, or select **Tool
search** in Foundry Toolkit. Then `tools/list` hides the toolbox's tools and
returns two helper tools instead
([How tool search works](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` takes a natural-language `query` and an optional `limit`
  (default 5, maximum 10) and returns the best-matching tool definitions,
  ranked with BM25.
- `call_tool` runs a discovered tool by name.

Learn suggests tool search when a toolbox has more than 10–15 tools. To keep
important tools easy to find, set `pin` or `additional_search_text` on a tool
([Fine-tune tool discovery](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Approval still applies: the caller's check sees the **real** tool name and
arguments in the approval request, so read them carefully before you approve a
`call_tool` request. The samples need no code changes to use tool search.

## Sign in on the user's behalf

Your agent always signs in to the toolbox with its own Entra identity (your
developer credential when you run locally). Some downstream tools also need to
know **which user** is asking, for example to read only that user's mail or
files. You set that up on the tool's **project connection**, not in the agent
code ([Configure Microsoft Entra user delegation](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Pick an authentication type for the connection
([Choose an authentication type](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Authentication type | Who acts | Notes |
| --- | --- | --- |
| `UserEntraToken` | Foundry or the agent identity, on behalf of the user | Uses the user context from the incoming agent request |
| `AgentOnBehalfOfUser` (**Preview**) | The agent identity, on behalf of the user | Requires the `AgentBlueprint` endpoint scheme |
| `OAuth2` | The user signs in to the tool during the conversation | The user completes a separate OAuth consent |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Text alternative:* the user signs in to the client app, which sends the
request to the hosted agent. The agent calls the toolbox with its own token and
the request's call ID. The toolbox looks up the tool's connection, gets a
delegated token for that user, and calls the downstream tool. The tool returns
only data that user may see.

Keep these rules in mind:

- The hosted-agent integrations pass the request's call ID to the toolbox for
  you (the `x-agent-foundry-call-id` header). Never hard-code it or reuse one
  from another request.
- [OpenAPI tools don't support OAuth identity passthrough](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  even in a toolbox. Use anonymous, key-based or managed identity
  authentication for them.
- Test with two different users and confirm each one sees only their own data.
  Don't log tokens or consent links.

For the concepts, see
[User delegation options](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
and
[Connect the agent to the toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Preview features

These toolbox features are in **Preview**. They can change, and they might not
be available in every region:

- **Skills** (**Preview**):
  [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Managed connectors** (**Preview**): managed MCP servers powered by
  [connector namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Long-running tasks** (**Preview**):
  [Long-running operations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn links this feature to MCP specification `2025-11-25`. This course
  hasn't tested it against `2026-07-28`; see
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** authentication (**Preview**): see
  [Sign in on the user's behalf](#sign-in-on-the-users-behalf).

The samples don't depend on any Preview feature.

## Run the samples

1. Create or reuse a toolbox with at least one tool. To see the approval check
   work, mark one tool `require_approval=always`. Follow
   [Get the toolbox endpoint](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   in lesson 3.16.
2. Follow the [Python README](python/README.md) or the
   [.NET README](dotnet/README.md) to set up `.env`, start the agent and run
   the caller.
3. Ask a question that needs the approval tool. Answer `n` first and confirm the
   tool doesn't run. Then ask again and answer `y`.
4. Run the offline tests. They check the approval rules without Azure.

## Other languages

Microsoft maintains toolbox integrations for **Python and .NET** only, so this
lesson doesn't include TypeScript, Java or Rust samples. Another language
would need a plain MCP Streamable HTTP client, its own Entra sign-in for
`https://ai.azure.com/.default`, and its own implementation of the hosted-agent
runtime contract
([Use a toolbox with a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Samples for other languages are planned. They're waiting on testing against
MCP specification `2026-07-28`; track progress in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Clean up when you finish

Delete what you created so you stop paying for it. Use the
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 or later with the `microsoft.foundry` extension):

1. Stop the local agent (Ctrl+C) and delete your `.env`
   file. If you ran the Python host, you can also delete its local state folder
   (`~/.agentserver/state_stores`, or the folder in `AGENTSERVER_STATE_ROOT`).
2. Delete the toolbox. Its endpoint stops working afterwards:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   If the toolbox is declared in your `azure.yaml`, `azd deploy --all`
   creates it again; remove it from `azure.yaml` too.
3. Delete any connections you created only for this lesson:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. If `azd` created the Foundry project for this lesson, run `azd down` from
   that folder. It permanently deletes the project's resource group and
   everything in it, so don't run it against a shared project. If you selected
   an **existing** project, `azd down` leaves the project, its resource group
   and any hosted agent you deployed in place; delete those you no longer need
   separately (for example, in the Foundry portal).
5. If you created a resource group just for this lesson, you can delete it in
   the Azure portal instead.

See [Clean up resources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The agent exits with a missing-setting error | Copy `.env.example` to `.env` and fill in every value. |
| HTTP 401 or 403 from the toolbox | Sign in again with `az login`, and check your role on the project. See [Authenticate the agent to the toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| The agent starts but has no tools | Check `TOOLBOX_NAME` and that the default version has tools. See [Troubleshoot the connection](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| No approval prompt appears | The tool isn't marked `require_approval=always` in the version your agent uses. Check the version, or pin it. |
| The approval answer is rejected | The caller sent the answer in a new conversation, or storage was off. Send it with `previous_response_id` and don't set `store` to `false`. |
| The caller denies without asking | Input isn't interactive (piped or CI). Run the caller in a terminal. |
| Anything else | See [lesson 3.16 troubleshooting](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) and [Troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Never include tokens in support requests. |

## Check your understanding

1. A tool is marked `require_approval=always`. What stops an unapproved call?
   *Your code: the caller asks the user and only an explicit yes approves it.
   The toolbox endpoint doesn't block the call.*
2. Your caller runs in CI with no terminal. What should the approval check do?
   *Deny the call.*
3. You created version 3 of a toolbox, but agents still use version 2. Why?
   *Version 3 isn't promoted to default. Promote it, or pin agents to the
   version 3 developer endpoint.*
4. When should you turn on tool search? *When a toolbox has many tools (Learn
   suggests more than 10–15).*

## Summary and next step

You ran a hosted agent that gets its tools from a Foundry toolbox, and you
added an approval check in your own code because the toolbox doesn't enforce
`require_approval`. You also saw how to pin versions, search large toolboxes,
and sign in on a user's behalf. Remember to [clean up](#clean-up-when-you-finish),
then return to the [Advanced Topics overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->