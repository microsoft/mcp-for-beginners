# Run dis sample

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis client dey use one large language model (LLM) from one provider: e dey list di
MCP server tools, send dem give di model, and call di tool wey di model choose.

## Wetin you go learn

Send MCP tool definitions give one model and run di tool wey e choose.

## Wetin you need before you start

You need [Node.js](https://nodejs.org/) 26.14.0 LTS and one model deployment for
Microsoft Foundry (Azure OpenAI). Use one supported Node.js LTS release.
Run di commands wey dey below from dis directory. Requests to provider fit cost money.

## -1- Install di dependencies

```bash
npm ci
```

## -2- Set up Microsoft Foundry

To check am offline, run `npm test`. E go build di sample, fake di model
endpoint for localhost, and test approval and denial wey no dey interactive. Dis
no dey verify any live Microsoft Foundry deployment.

Deploy one active model like `gpt-5.1` for Microsoft Foundry, den set:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

For PowerShell, set di same values wit:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Change di placeholders to your own values. `AZURE_OPENAI_DEPLOYMENT` na
di deployment name, wey fit different from di model name. No commit keys.
Di provider go receive di prompt and tool descriptions. Use examples wey no
get sensitive information and check your provider data-handling policies.

## -3- Build di sample

```bash
npm run build
```

## -4- Run di client

```sh
npm run client
```

Di client go start di server (`build/index.js`) through standard input and
output (stdio) and e go stop wen e don finish. You suppose see result wey resemble dis:
If di model choose one tool, check di name and arguments, den enter `y` to
approve am. If you deny am or di input no dey interactive, e go fail safely. Di model fit
answer without choosing any tool.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Dis sample dey print di tool result; e no send dat result back to di
model to give final answer. Logs dey include tool arguments and results, so use
inputs wey no get sensitive information and check logs before you share dem.

## How to fix wahala

If di client talk say `AZURE_OPENAI_ENDPOINT` and
`AZURE_OPENAI_API_KEY` na required, set both for di terminal wey you dey use to run
di client. If e no fit find di deployment, check di endpoint and
`AZURE_OPENAI_DEPLOYMENT` against your Foundry deployment.

## Check wetin you don understand

Di offline test prove say your Foundry deployment dey work? No. E dey fake di
model endpoint and e no check authorization for cloud.

## Summary

Di model dey choose one tool and di MCP client dey run am.

## Wetin to do next

Continue wit [using one server for VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->