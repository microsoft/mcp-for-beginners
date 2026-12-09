# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This client uses a large language model (LLM) from a provider: it lists the
MCP server's tools, passes them to the model, and calls the tool the model picks.

## What you'll learn

Pass MCP tool definitions to a model and execute its selected tool.

## Prerequisites

You need [Node.js](https://nodejs.org/) 26.14.0 LTS and a model deployment in
Microsoft Foundry (Azure OpenAI). Use a supported Node.js LTS release.
Run the commands below from this directory. Provider requests may incur charges.

## -1- Install the dependencies

```bash
npm ci
```

## -2- Configure Microsoft Foundry

For an offline check, run `npm test`. It builds the sample, mocks the model
endpoint on localhost, and tests approval and non-interactive denial. This
does not verify a live Microsoft Foundry deployment.

Deploy an active model such as `gpt-5.1` in Microsoft Foundry, then set:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

In PowerShell, set the same values with:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Replace the placeholders with your own values. `AZURE_OPENAI_DEPLOYMENT` is
the deployment name, which may differ from the model name. Don't commit keys.
The provider receives the prompt and tool descriptions. Use non-sensitive
examples and review your provider's data-handling policies.

## -3- Build the sample

```bash
npm run build
```

## -4- Run the client

```sh
npm run client
```

The client starts the server (`build/index.js`) over standard input and
output (stdio) and exits when it's done. You should see a result similar to:
If the model selects a tool, review its name and arguments and enter `y` to
approve it. A denial or non-interactive input fails closed. The model may
respond without selecting a tool.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

This sample prints the tool result; it doesn't send that result back to the
model for a final answer. Logs include tool arguments and results, so use
non-sensitive inputs and review logs before sharing them.

## Troubleshooting

If the client reports that `AZURE_OPENAI_ENDPOINT` and
`AZURE_OPENAI_API_KEY` are required, set both in the terminal where you run
the client. If the deployment can't be found, check the endpoint and
`AZURE_OPENAI_DEPLOYMENT` against your Foundry deployment.

## Check your understanding

Does the offline test prove your Foundry deployment works? No. It mocks the
model endpoint and doesn't check cloud authorization.

## Summary

The model selects a tool and the MCP client executes it.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->