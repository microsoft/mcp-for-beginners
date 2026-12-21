# Connect model make e use MCP tools

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connect model to local MCP calculator through Python client.

## Wetin you go learn

Make model choose tool and return wetin e get for final answer.

## Wetin you need before you start

Use CPython **3.13.17**, **mcp==2.3.0**, and **openai==3.44.0**.
You need OpenAI-compatible provider and model wey you don configure.
Check [Python client example](../../../02-client/solution/python/README.md)
for discovery and stdio (standard input and output).

## Set am up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

For macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. The copy step no go replace
`.env` file wey don dey there.
Put your details for `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` inside `.env`.
Use OpenAI-compatible endpoint, like the one for your Azure OpenAI resource
`https://<resource>.openai.azure.com/openai/v1/`, and the name of your deployed model.
No ever commit `.env` or send the provider credential go MCP server.
Keep the file private; provider requests fit cost money.
The provider go receive the prompt, tool descriptions and tool results. Use
examples wey no get sensitive information, and check your provider data-handling policies.

```powershell
python client.py
```

Check the tool name and arguments wey dem propose, then enter `y` to approve the
call. If you deny am or the input no dey interactive, e go fail safely without calling the
tool. The client go print the model final answer to `Add 2 to 20`. The correct
arithmetic result na `22`, but the model fit use different wording and behave differently.

The client start `server.py` through stdio, find the modern
server, show the model the tool schemas, ask before e run the MCP tool wey dem choose,
and return the tool result go the provider for final answer.
If tool name no dey known or JSON arguments no correct, e go show error clearly.

## How to solve wahala

If one `OPENAI_` variable wey dem need no dey, check say `.env` dey inside dis
directory and get the endpoint, API key, and deployed model name. If
the provider reject request, check those values and whether the deployment dey
available, without sharing your key.

## Wetin you don learn and confirm

The model choose the tool; na the MCP client dey run am. Tool schema describe
the input parameters. If you keep the original assistant tool call and its
`tool_call_id` (identifier wey connect result to the call) inside the provider
conversation, the model fit use the result instead of guess am.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. The offline provider mock send requests `add(2, 20)` through one
real SDK client and confirm say `22` go back to the provider.
To run am live for cloud, you need provider credentials and deployed model.

Source pattern: [official SDK client](https://py.sdk.modelcontextprotocol.io/client/).

## Check wetin you understand

Who dey run the tool wey the model choose? The MCP client dey call the MCP server,
then e return the result to the model.

## Summary

The client dey run the tool wey the model choose, then e return the result to the model.

## Wetin come next

Continue with [using server for VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->