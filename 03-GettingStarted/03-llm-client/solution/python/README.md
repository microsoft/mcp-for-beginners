# Connect a model to MCP tools

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, **mcp==2.3.0**, and **openai==3.44.0**.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

On macOS or Linux, use `source .venv/bin/activate` and `cp .env.example .env`.
Fill in `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in `.env`.
Use an OpenAI-compatible endpoint, such as your Azure OpenAI resource's
`https://<resource>.openai.azure.com/openai/v1/`, and your deployed model name.
Never commit `.env` or send the provider credential to the MCP server.

```powershell
python client.py
```

The client starts `server.py` over stdio, explicitly discovers the modern
server, advertises its tool schemas to the model, executes the selected MCP
tool, and returns the tool result to the provider for a final answer.
Unknown tool names and malformed JSON arguments fail explicitly.

## What you learn and verify

The model selects the tool; the MCP client executes it. Keeping the original
assistant tool call and its `tool_call_id` in the provider conversation lets
the model use the result instead of guessing it.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. The offline provider mock requests `add(2, 20)` through a
real SDK client and verifies that `22` returns to the provider.
Live cloud execution requires provider credentials and a deployed model.

Source pattern: [official SDK client](https://py.sdk.modelcontextprotocol.io/client/).

## Check your understanding

Who executes the tool the model selects? The MCP client calls the MCP server,
then returns the result to the model.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).
