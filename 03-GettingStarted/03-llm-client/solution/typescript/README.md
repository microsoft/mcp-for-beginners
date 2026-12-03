# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample has a large language model (LLM) on the client: it lists the MCP
server's tools, passes them to the model, and calls the tool the model picks.
You need [Node.js](https://nodejs.org/) 26.14.0 LTS and a model deployment in
Microsoft Foundry (Azure OpenAI). Use a supported Node.js LTS release.

## -1- Install the dependencies

```bash
npm ci
```

## -2- Configure Microsoft Foundry

For an offline check, run `npm test`. It builds the sample, mocks the model
endpoint on localhost, and verifies that the OpenAI client calls an MCP tool.
This does not verify a live Microsoft Foundry deployment.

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

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Calling tool add with args "{\"a\":2,\"b\":3}"
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

## Troubleshooting

If the client reports that `AZURE_OPENAI_ENDPOINT` and
`AZURE_OPENAI_API_KEY` are required, set both in the terminal where you run
the client. If the deployment can't be found, check the endpoint and
`AZURE_OPENAI_DEPLOYMENT` against your Foundry deployment.

## Check your understanding

Does the offline test prove your Foundry deployment works? No. It mocks the
model endpoint and doesn't check cloud authorization.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).
