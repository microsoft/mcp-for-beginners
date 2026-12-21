# Python sample: hosted agent wey dey use Foundry Toolbox

**Optional – cloud dey needed.** Dis sample dey inside
[lesson 5.18](../README.md), wey dey outside free beginner track.

> [!WARNING]
> **E need Azure (resources wey dem charge money for).** You go need Azure subscription, one
> Microsoft Foundry project wey get toolbox, and one deployed model. Dis
> resources fit cost money as long as dem dey. Follow
> [Clear resources](#clean-up) wen you don finish.

<!-- Separate callouts. -->

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint warning:** Dat target na for dis course local code
and tools, no be for hosted Foundry Toolbox endpoint. Dis sample no
confirm which MCP revision dat endpoint dey use. Read the warning inside
[lesson 5.18](../README.md) before you rely on any `2026-07-28` behavior, and
check your progress for [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Wetin dey here

| File | Wetin e do |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hosted agent for `http://localhost:8088`. E dey get im tools from toolbox wey get `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | E dey send question give agent and ask you before e run any tool wey need approval. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | The approval check: na standard library only, so e easy to test. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline tests for the approval check. Azure no dey needed. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Template for your settings. Copy am go `.env`; no ever commit am `.env`. |

## Wetin you need before you start

- Python 3.13 or newer.
- Azure subscription, Foundry project, deployed chat model, and one
  toolbox. For the approval demo, mark one toolbox tool
  `require_approval=always`. Check
  [Get the toolbox endpoint](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  wey don sign in with `az login`, and wey get access to the project.

## Set am up

Run dese commands from dis `python` folder:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` and set:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint for your project,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: name of your model deployment.
- `TOOLBOX_NAME`: name of your toolbox. The agent dey follow the toolbox default
  version.
- Optional `TOOLBOX_ENDPOINT`: set am to endpoint wey get version
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) to lock one
  version. E get priority pass `TOOLBOX_NAME`.

## Run the offline tests

Dese tests check the approval rules without Azure:

```bash
python -m pytest -q
```

## Run the agent and the caller

1. Start the hosted agent for one terminal:

   ```bash
   python main.py
   ```

2. For another terminal (wey get the same virtual environment active), ask one
   question wey need your approval tool:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. When the agent want use tool wey need approval, the caller go show the tool
   name and arguments, then ask `Approve this MCP tool call? (y/N):`. Type `n`
   (or press Enter) and confirm say the tool no run. Run the caller
   again and type `y` to make am run.

If you pipe input into the caller or run am without terminal, e go deny every
approval request without asking. The caller no dey send `"store": false`,
because the host need stored state to match your answer with im request. Check
[Na your code dey handle approval](../README.md#approval-is-your-codes-job).

## Clear resources

1. Stop the agent with Ctrl+C, delete `.env`, and
   deactivate and delete `.venv` if you no need am.
2. Delete the toolbox and any other resources wey you create. Follow
   [Clear resources wen you finish.](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->