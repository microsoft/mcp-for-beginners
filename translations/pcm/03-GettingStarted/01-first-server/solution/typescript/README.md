# Run dis sample

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wetin you go learn

Start server and check im tool, resource, and prompt.

## Wetin you need

You need [Node.js](https://nodejs.org/) 26.14.0 LTS, wey get `npm` and `npx`. Use LTS release wey dem still support.
Dis sample go wit [your first server](../../README.md). E get
addition tool, greeting resource, and code-review prompt. Run di commands
wey dey below from dis directory.

## Concepts

Tool dey do action, resource dey provide data, and prompt dey give
message wey you fit use again. Stdio dey carry MCP messages through process standard
input and output.

## -1- Install di dependencies

```bash
npm ci
```

## -2- Build di sample

```bash
npm run build
```

Dis dey compile `src/index.ts` go inside `build/index.js`.

## -3- Run di sample

```bash
npm start
```

Di server dey use stdio transport, so e no dey print anything and e dey wait for client for stdin. Press `Ctrl+C` to stop am.

## -4- Test di sample

You no need make di server from step 3 dey run: di inspector go start im own copy of di server. Run dis command:

```bash
npm run inspector
```

Dis suppose start web server wey get visual interface wey you fit use test di sample.

Once di server don connect:

- try list tools and run `add`, with args 2 and 4, you suppose see 6 for di result.
- go to resources and resource templates, then select `greeting`, type name and you suppose see greeting wey get di name wey you provide.
- go to prompts and select `review-code`, type some code and you suppose see prompt wey dey ask you to review am.

### Testing for CLI mode

Di inspector wey you run na Node.js app. You fit launch am for CLI mode too by running dis command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Dis dey list di server tools. Di output get one `add` tool wey get numeric
`a` and `b` inputs, like di one wey dey below; extra metadata fit show:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

To call tool, type:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Di returned text get `3`, like di one wey dey below; extra metadata
fit show:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

To read greeting resource, type:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Di returned content get greeting, like di one wey dey below; extra
metadata fit show:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Read more about [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Troubleshooting

If your npm registry no fit find Inspector 2.18.0, use di
[instructions to build from source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
to build im CLI instead. Di CLI wey dem build from source dey separate from di web UI.

## Check wetin you don understand

Inspector need di server from step 3 to keep running? No. Inspector
dey start im own server.

## Summary

Di server dey make tool, resource template, and prompt available through stdio.

## Wetin to do next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->