# .NET example: hosted agent wey get Foundry Toolbox

**Optional – cloud dey required.** Dis example dey part of
[lesson 5.18](../README.md), wey no dey inside free beginner track.

> [!WARNING]
> **E need Azure (wey get paid resources).** You go need Azure subscription, a
> Microsoft Foundry project wey get toolbox, and one deployed model. Dis
> resources fit cost money as long as dem dey. Follow
> [Clear am](#clean-up) when you finish.

<!-- Separate callouts. -->

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint matter:** Dat target na for this course local code
and tools, no be for the hosted Foundry Toolbox endpoint. Dis example no
confirm which MCP revision dat endpoint dey use. Read the matter for
[lesson 5.18](../README.md) before you trust any `2026-07-28` behavior, and
follow progress for [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Wetin dey here

| Project | Wetin e dey do |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hosted agent wey dey on `http://localhost:8088`. E dey get im tools from toolbox wey get `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | E send question give the agent and ask you before e run any tool wey need approval. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | The approval check. E no get package dependencies, so e easy to test. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline smoke tests for the approval check. Azure no dey needed. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Template for your settings. Copy am go `.env`; no ever commit am `.env`. |

`HostedAgent` dey use `Microsoft.Agents.AI.Foundry` and
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, wey be
prerelease packages.

## Wetin you need first

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure subscription, Foundry project, deployed chat model and one
  toolbox. For the approval demo, mark one toolbox tool as
  `require_approval=always`. See
  [Get the toolbox endpoint](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  wey you don sign in with `az login`, and get access to the project.

## Set am up

Run dese commands from dis `dotnet` folder:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` and set:

- `FOUNDRY_PROJECT_ENDPOINT`: your project endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: your model deployment name.
- `TOOLBOX_NAME`: your toolbox name.

The agent go stop wit error if any of dese no dey. `AddFoundryToolboxes`
dey connect to the toolbox consumer endpoint, so dis example always dey use the
toolbox default version. To use new version, promote am; see
[Pin one toolbox version](../README.md#pin-a-toolbox-version).

## Run the offline tests

```bash
dotnet run --project tests
```

The run go show `PASS` for each check and go exit wit non-zero code if any
check fail.

## Run the agent and the caller

1. Start the hosted agent for one terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. For second terminal, ask question wey need your approval tool:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. When the agent wan use tool wey need approval, the caller go show the tool
   name and arguments, then e go ask `Approve this MCP tool call? (y/N):`. Type `n`
   (or press Enter) and confirm say the tool no run. Run the caller
   again and type `y` make e run.

If you redirect input enter the caller, e go deny every approval request
without asking. The caller no dey ever send `"store": false`, because the host need
stored state to match your answer with the request. See
[Na your code suppose handle approval](../README.md#approval-is-your-codes-job).

## Clear am

1. Stop the agent with Ctrl+C and delete `.env`.
2. Delete the toolbox and any other resources wey you create. Follow
   [Clear am when you finish](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->