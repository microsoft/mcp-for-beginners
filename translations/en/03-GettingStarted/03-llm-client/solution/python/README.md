# Connect a model to MCP tools

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connect a model to a local MCP calculator through a Python client.

## What you'll learn

Let the model select a tool and return its result for a final answer.

## Prerequisites

Use CPython **3.13.17**, **mcp==2.3.0**, and **openai==3.44.0**.
You need an OpenAI-compatible provider and a configured model.
Review the [Python client example](../../../02-client/solution/python/README.md)
for discovery and stdio (standard input and output).

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

On macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. The copy step preserves an existing
`.env` file.
Fill in `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in `.env`.
Use an OpenAI-compatible endpoint, such as your Azure OpenAI resource's
`https://<resource>.openai.azure.com/openai/v1/`, and your deployed model name.
Never commit `.env` or send the provider credential to the MCP server.
Keep the file private; provider requests may incur charges.
The provider receives the prompt, tool descriptions and tool results. Use
non-sensitive examples and review your provider's data-handling policies.

```powershell
python client.py
```

Review the proposed tool name and arguments, then enter `y` to approve the
call. A denial or a non-interactive input fails closed without calling the
tool. The client prints the model's final answer to `Add 2 to 20`. The correct
arithmetic result is `22`, but the model's wording and behavior can vary.

The client starts `server.py` over stdio, explicitly discovers the modern
server, advertises its tool schemas to the model, asks before executing the selected MCP
tool, and returns the tool result to the provider for a final answer.
Unknown tool names and malformed JSON arguments fail explicitly.

## Troubleshooting

If a required `OPENAI_` variable is missing, check that `.env` is in this
directory and contains the endpoint, API key, and deployed model name. If
the provider rejects a request, check those values and the deployment's
availability without sharing your key.

## What you learn and verify

The model selects the tool; the MCP client executes it. A tool schema describes
its input parameters. Keeping the original assistant tool call and its
`tool_call_id` (the identifier linking a result to the call) in the provider
conversation lets the model use the result instead of guessing it.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. The offline provider mock requests `add(2, 20)` through a
real SDK client and verifies that `22` returns to the provider.
Live cloud execution requires provider credentials and a deployed model.

Source pattern: [official SDK client](https://py.sdk.modelcontextprotocol.io/client/).

## Check your understanding

Who executes the tool the model selects? The MCP client calls the MCP server,
then returns the result to the model.

## Summary

The client executes the model-selected tool and returns its result to the model.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->