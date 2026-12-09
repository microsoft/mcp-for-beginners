# Python sample: hosted agent with Foundry Toolbox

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

| File | Purpose |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hosted agent on `http://localhost:8088`. Gets its tools from a toolbox with `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Sends a question to the agent and asks you before any tool that needs approval runs. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | The approval check: standard library only, so it's easy to test. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline tests of the approval check. No Azure needed. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Template for your settings. Copy it to `.env`; never commit `.env`. |

## Prerequisites

- Python 3.13 or later.
- An Azure subscription, a Foundry project, a deployed chat model and a
  toolbox. For the approval demo, mark one toolbox tool
  `require_approval=always`. See
  [Get the toolbox endpoint](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  signed in with `az login`, with access to the project.

## Set up

Run these commands from this `python` folder:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` and set:

- `FOUNDRY_PROJECT_ENDPOINT`: your project endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: your model deployment name.
- `TOOLBOX_NAME`: your toolbox name. The agent follows the toolbox's default
  version.
- Optional `TOOLBOX_ENDPOINT`: set it to a versioned endpoint
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) to pin one
  version. It takes priority over `TOOLBOX_NAME`.

## Run the offline tests

These tests check the approval rules without Azure:

```bash
python -m pytest -q
```

## Run the agent and the caller

1. Start the hosted agent in one terminal:

   ```bash
   python main.py
   ```

2. In a second terminal (with the same virtual environment active), ask a
   question that needs your approval tool:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. When the agent wants a tool that needs approval, the caller shows the tool
   name and arguments and asks `Approve this MCP tool call? (y/N):`. Type `n`
   (or press Enter) and confirm the tool doesn't run. Run the caller
   again and type `y` to let it run.

If you pipe input into the caller or run it without a terminal, it denies every
approval request without asking. The caller never sends `"store": false`,
because the host needs stored state to match your answer to its request. See
[Approval is your code's job](../README.md#approval-is-your-codes-job).

## Clean up

1. Stop the agent with Ctrl+C, delete `.env`, and
   deactivate and delete `.venv` if you don't need it.
2. Delete the toolbox and any other resources you created. Follow
   [Clean up when you finish](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->