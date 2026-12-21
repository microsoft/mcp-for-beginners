# Build one hosted agent wit Foundry Toolbox

**Optional – cloud dey needed.** Dis lesson no dey inside free beginner track.

**Stage 5 · Advanced · Optional.** **Estimated time:** 60–90 minutes,
no count cloud setup. **Prerequisite:**
[Wetin be Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lesson 3.16) and
[Connect MCP wit Foundry agents](../mcp-foundry-agent-integration/README.md)
(lesson 5.13).

> [!WARNING]
> **Azure dey needed (paid resources).** You need Azure subscription, one
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project wey get toolbox, and one deployed model. These resources fit cost money
> as long as dem dey available. Skip dis lesson if you dey follow free beginner
> track; nothing for later part of the course depend on am. When you finish, follow
> [Clean up when you finish](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint caveat:** That target na for local code and
tools for dis course, no be Microsoft's hosted service. Dis lesson no confirm which MCP
revision the hosted Foundry Toolbox endpoint dey use, and the course never
test that endpoint against `2026-07-28`. The samples for here dey call the toolbox
through Microsoft's agent libraries, so dem no dey print protocol version.
Before you depend on any `2026-07-28` behavior, check the
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
and run the
[lesson 3.16 list script](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
wey dey print the version wey your toolbox negotiate. Track progress for
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Wetin you go learn

By the end of dis lesson, you go fit:

- Run hosted agent for Python or .NET wey dey get im tools from Foundry
  toolbox.
- Show say `require_approval=always` no dey stop tool call by itself, and
  add caller-side approval check wey go ask user first.
- Lock agent to one toolbox version, and explain how promotion dey work.
- Explain when to turn on tool search for big toolbox.
- Describe how toolbox dey sign in to downstream tool for user behalf.

## Toolkit, Toolbox and bridge no be the same thing

**Foundry Toolkit** na VS Code extension wey fit generate starter code for
toolbox. **Foundry Toolbox** na the managed MCP endpoint wey dis lesson dey use. The
**MCP bridge** for [lesson 5.13](../mcp-foundry-agent-integration/README.md) na
course pattern wey your own code dey pass MCP tools give agent. Check the
[comparison table](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
and the glossary entries for
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) and
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## How the sample dey work

Each sample get two programs:

- One **hosted agent** wey dey serve Responses protocol for
  `http://localhost:8088`. E dey connect to your toolbox through MCP wit
  Microsoft Entra token and allow the model choose tools.
- One small **caller** wey dey send question give the agent. When the agent wan
  run tool wey need approval, caller go show the tool name and
  arguments and ask you `y/N` before anything run.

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

*Text alternative:* you ask caller question, and caller send am to
hosted agent. The agent list the toolbox tools. When model choose
tool wey need approval, the agent return approval request instead of
calling am. Caller show you the tool name and arguments and ask you to `y`.
E go send your answer back for the same conversation. The agent go call the tool
only if you approve; if not, e go answer without the tool.

| Language | Hosted agent | Caller | Approval check |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

You fit find setup and run instructions for the [Python README](python/README.md) and the
[.NET README](dotnet/README.md).

## Na your code responsibility to approve tools

For toolbox, you fit mark tool `require_approval=always`
([Configure require_approval for one tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
That setting na **metadata**. The toolbox MCP endpoint **no dey block**
`tools/call` for that tool, so agent fit still call am without anybody
asking. Sentence for system prompt like "always ask first" no dey
enforce anything too. The code wey run agent gats pause, ask
user, and continue only after dem say yes. Check
[Enforce tool approval](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

The agent frameworks dey help, but dem no be the check:

- For Python, `FoundryToolbox` dey read the tool `require_approval` metadata
  when you no set `approval_mode`, and e turn call to that tool into
  `mcp_approval_request`.
- For .NET, `AddFoundryToolboxes` dey wrap `always` tools so dem go produce
  approval request instead of running.

Both only dey **create** the request. Person still gats show am to somebody
and send answer back. For these samples na the caller dey do am, and one small function
dey make the decision, wey you fit test:

- E approve only when you type `y` or `yes`.
- E **reject** anything else, including empty line.
- E **reject** when nobody dey to ask (for example, when input dey piped or the
  program dey run for CI).
- E **reject** request wey e never receive, or one wey no get tool name or
  arguments wey no be JSON object.
- E send the answer as `mcp_approval_response` wit the matching
  `approval_request_id`, for the same conversation (`previous_response_id`).

Python (`approval.py`, short version; the full one dey also print why e reject):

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

.NET (`ApprovalGate.cs`) dey follow the same rules for `ApprovalGate.Decide`.

> [!IMPORTANT]
> **No turn off response storage.** The hosted agent dey keep each pending
> approval request so e fit match your answer to am. If caller send
> `"store": false`, the Python host no dey save that state, and your
> `mcp_approval_response` no fit match am. The samples no dey set `store`.

Learn dey recommend make you use `require_approval: never` unless your runtime fit pause,
collect answer and continue. These samples fit, na why dem keep
`always`. Compare dis wit the course other approval materials:

- The approval guidance for [Add LLM to your client](../../03-GettingStarted/03-llm-client/README.md).
- The typed-`yes` approval for [lesson 5.13](../mcp-foundry-agent-integration/README.md).
- [Approval na your agent responsibility](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  for lesson 3.16.
- The [security module](../../02-Security/README.md).

## Lock one toolbox version

Every change to toolbox dey create new, immutable **version**
([Manage toolbox versions](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
The first version dey become the toolbox `default_version`. Later versions no dey
reach agents until you
[promote one to default](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox get two endpoints
([Get the toolbox MCP endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Role | Endpoint | How e dey work |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | E dey always serve the current `default_version` |
| Developer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | E dey serve exactly that version |

Choose the one wey suit you
([Choose the toolbox endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Follow the default** (consumer endpoint). When you promote new version, e dey change
  your agent tools without redeploy. Both samples dey do this by default.
- **Lock one version** (developer endpoint). Your agent go keep the same tools
  until you change im configuration. Use am to test version before you
  promote am, or roll out changes to one agent at a time.

For Python sample, lock version by setting `TOOLBOX_ENDPOINT` to the
developer endpoint; e dey take priority over `TOOLBOX_NAME`. The .NET sample
dey use `AddFoundryToolboxes` wit toolbox name, wey dey connect to consumer
endpoint and follow the default version.

## Find tools for big toolbox

When toolbox get plenty tools, sending all their descriptions give model
dey waste context and make wrong choices more likely.
[Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
dey solve this. Add `{"type": "toolbox_search"}` to the toolbox, or choose **Tool
search** for Foundry Toolkit. Then `tools/list` dey hide the toolbox tools and
dey return two helper tools instead
([How tool search dey work](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` dey take natural-language `query` and optional `limit`
  (default na 5, maximum na 10) and return the tool definitions wey match best,
  ranked with BM25.
- `call_tool` dey run tool wey dem discover by name.

Learn dey suggest tool search when toolbox get more than 10–15 tools. To make
important tools easy to find, set `pin` or `additional_search_text` for one tool
([Fine-tune tool discovery](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Approval still dey apply: the caller check dey see the **real** tool name and
arguments for the approval request, so read dem well before you approve
`call_tool` request. The samples no need code changes to use tool search.

## Sign in for the user

Your agent dey always sign in to toolbox wit im own Entra identity (your
developer credential when you dey run am locally). Some downstream tools still need to
know **which user** dey ask, for example, to read only that user mail or
files. You set am up for the tool **project connection**, no be inside agent
code ([Configure Microsoft Entra user delegation](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Choose authentication type for the connection
([Choose authentication type](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Authentication type | Who dey act | Notes |
| --- | --- | --- |
| `UserEntraToken` | Foundry or agent identity, for the user | E dey use user context from incoming agent request |
| `AgentOnBehalfOfUser` (**Preview**) | Agent identity, for the user | E need the `AgentBlueprint` endpoint scheme |
| `OAuth2` | The user dey sign in to the tool during the conversation | The user dey complete separate OAuth consent |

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

*Text alternative:* the user dey sign in to client app, wey dey send the
request to hosted agent. The agent dey call toolbox wit im own token and
the request call ID. The toolbox dey look up the tool connection, get
delegated token for that user, and call the downstream tool. The tool dey return
only data wey that user fit see.

Keep these rules for mind:

- The hosted-agent integrations dey pass the request call ID to toolbox for
  you (the `x-agent-foundry-call-id` header). No ever hard-code am or reuse one
  from another request.
- [OpenAPI tools no support OAuth identity passthrough](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  even inside toolbox. Use anonymous, key-based or managed identity
  authentication for dem.
- Test wit two different users and confirm say each person dey see only im own data.
  No log tokens or consent links.

For the concepts, check
[User delegation options](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
and
[Connect the agent to the toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Preview features

These toolbox features dey for **Preview**. Dem fit change, and dem fit no
dey available for every region:

- **Skills** (**Preview**):
  [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Managed connectors** (**Preview**): na managed MCP servers wey
  [connector namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Long-running tasks** (**Preview**):
  [Long-running operations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Dis lesson connect dis feature to MCP specification `2025-11-25`. Dis course
  never test am against `2026-07-28`; see
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** authentication (**Preview**): see
  [Sign in on behalf of di user](#sign-in-on-the-users-behalf).

Di samples no depend on any Preview feature.

## Run di samples

1. Create or reuse one toolbox wey get at least one tool. To see whether di approval check
   go work, mark one tool `require_approval=always`. Follow
   [Get di toolbox endpoint](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   for lesson 3.16.
2. Follow di [Python README](python/README.md) or di
   [.NET README](dotnet/README.md) to set am up `.env`, start di agent and run
   di caller.
3. Ask question wey need di approval tool. Answer `n` am first and confirm say di
   tool no run. Then ask again and answer `y`.
4. Run di offline tests. Dem check di approval rules without Azure.

## Other languages

Microsoft dey maintain toolbox integrations for **Python and .NET** only, so dis
lesson no get TypeScript, Java or Rust samples. Another language
go need plain MCP Streamable HTTP client, im own Entra sign-in for
`https://ai.azure.com/.default`, and im own implementation of di hosted-agent
runtime contract
([Use toolbox wey get hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Dem plan to make samples for other languages. Dem dey wait to test am against
MCP specification `2026-07-28`; follow progress for
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Clean up wen you finish

Delete wetin you create make you stop to pay for am. Use di
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 or later wit di `microsoft.foundry` extension):

1. Stop di local agent (Ctrl+C) and delete your `.env`
   file. If you run di Python host, you fit also delete im local state folder
   (`~/.agentserver/state_stores`, or di folder for `AGENTSERVER_STATE_ROOT`).
2. Delete di toolbox. Im endpoint no go work again after dat:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   If di toolbox dey declared for your `azure.yaml`, `azd deploy --all`
   go create am again; remove am from `azure.yaml` too.
3. Delete any connections wey you create only for dis lesson:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. If `azd` create di Foundry project for dis lesson, run `azd down` from
   dat folder. E go permanently delete di project resource group and
   everything wey dey inside, so no run am against shared project. If you select
   an **existing** project, `azd down` e go leave di project and im resource group
   and any hosted agent wey you deploy as dem be; delete di ones wey you no need again
   separately (for example, for di Foundry portal).
5. If you create resource group just for dis lesson, you fit delete am for
   di Azure portal instead.

See [Clean up resources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Troubleshooting

| Symptom | Wetin to check |
| --- | --- |
| Di agent close with missing-setting error | Copy `.env.example` go `.env` and fill every value. |
| HTTP 401 or 403 from di toolbox | Sign in again wit `az login`, and check your role for di project. See [Authenticate di agent to di toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Di agent start but e no get tools | Check `TOOLBOX_NAME` and make sure say di default version get tools. See [Troubleshoot di connection](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| No approval prompt show | Di tool no get mark `require_approval=always` for di version wey your agent dey use. Check di version, or pin am. |
| Dem reject di approval answer | Di caller send di answer for new conversation, or storage no dey on. Send am wit `previous_response_id` and no set `store` to `false`. |
| Di caller deny am without asking | Input no dey interactive (piped or CI). Run di caller for terminal. |
| Any oda thing | See [lesson 3.16 troubleshooting](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) and [Troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). No ever put tokens for support requests. |

## Check wetin you understand

1. Dem mark one tool `require_approval=always`. Wetin go stop call wey no get approval?
   *Na your code: di caller go ask di user, and na only clear yes go approve am.
   Di toolbox endpoint no dey block di call.*
2. Your caller dey run for CI wey no get terminal. Wetin di approval check suppose do?
   *Deny di call.*
3. You create version 3 of one toolbox, but agents still dey use version 2. Why?
   *Dem never promote version 3 make e be di default. Promote am, or pin agents to di
   version 3 developer endpoint.*
4. Wen you suppose turn on tool search? *Wen toolbox get plenty tools (Learn
   dey suggest say make e pass 10–15).*

## Summary and next step

You run hosted agent wey dey get im tools from Foundry toolbox, and you
add approval check for your own code because di toolbox no dey enforce
`require_approval`. You also see how to pin versions, search big toolboxes,
and sign in on behalf of user. Remember to [clean up](#clean-up-when-you-finish),
then go back to di [Advanced Topics overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->