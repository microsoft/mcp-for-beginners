# .NET sample: hosted agent with Foundry Toolbox

**Optional – cloud required.** This sample belongs to
[lesson 5.18](../README.md), which is outside the free beginner track.

> [!WARNING]
> **Requires Azure (paid resources).** You need an Azure subscription, a
> Microsoft Foundry project with a toolbox, and a deployed model. These
> resources can cost money while they exist. Follow
> [Clean up](#clean-up) when you finish.

<!-- Separate callouts. -->

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint caveat:** That target applies to this course's local code
and tooling, not to the hosted Foundry Toolbox endpoint. This sample doesn't
attest which MCP revision that endpoint speaks. Read the caveat in
[lesson 5.18](../README.md) before you rely on any `2026-07-28` behavior, and
track progress in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## What's here

| Project | Purpose |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hosted agent on `http://localhost:8088`. Gets its tools from a toolbox with `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Sends a question to the agent and asks you before any tool that needs approval runs. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | The approval check. No package dependencies, so it's easy to test. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline smoke tests of the approval check. No Azure needed. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Template for your settings. Copy it to `.env`; never commit `.env`. |

`HostedAgent` uses `Microsoft.Agents.AI.Foundry` and
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, which are
prerelease packages.

## Prerequisites

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- An Azure subscription, a Foundry project, a deployed chat model and a
  toolbox. For the approval demo, mark one toolbox tool
  `require_approval=always`. See
  [Get the toolbox endpoint](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  signed in with `az login`, with access to the project.

## Set up

Run these commands from this `dotnet` folder:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` and set:

- `FOUNDRY_PROJECT_ENDPOINT`: your project endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: your model deployment name.
- `TOOLBOX_NAME`: your toolbox name.

The agent stops with an error if any of these is missing. `AddFoundryToolboxes`
connects to the toolbox's consumer endpoint, so this sample always follows the
toolbox's default version. To use a new version, promote it; see
[Pin a toolbox version](../README.md#pin-a-toolbox-version).

## Run the offline tests

```bash
dotnet run --project tests
```

The run prints `PASS` for each check and exits with a non-zero code if any
check fails.

## Run the agent and the caller

1. Start the hosted agent in one terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. In a second terminal, ask a question that needs your approval tool:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. When the agent wants a tool that needs approval, the caller shows the tool
   name and arguments and asks `Approve this MCP tool call? (y/N):`. Type `n`
   (or press Enter) and confirm the tool doesn't run. Run the caller
   again and type `y` to let it run.

If you redirect input into the caller, it denies every approval request
without asking. The caller never sends `"store": false`, because the host needs
stored state to match your answer to its request. See
[Approval is your code's job](../README.md#approval-is-your-codes-job).

## Clean up

1. Stop the agent with Ctrl+C and delete `.env`.
2. Delete the toolbox and any other resources you created. Follow
   [Clean up when you finish](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->