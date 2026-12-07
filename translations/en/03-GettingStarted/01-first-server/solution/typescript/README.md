# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## What you'll learn

Start a server and inspect its tool, resource, and prompt.

## Prerequisites

You need [Node.js](https://nodejs.org/) 26.14.0 LTS, which includes `npm` and `npx`. Use a supported LTS release.
This sample accompanies [your first server](../../README.md). It provides an
addition tool, a greeting resource, and a code-review prompt. Run the commands
below from this directory.

## Concepts

A tool performs an action, a resource provides data, and a prompt supplies a
reusable message. Stdio transports MCP messages over a process's standard
input and output.

## -1- Install the dependencies

```bash
npm ci
```

## -2- Build the sample

```bash
npm run build
```

This compiles `src/index.ts` into `build/index.js`.

## -3- Run the sample

```bash
npm start
```

The server uses the stdio transport, so it prints nothing and waits for a client on stdin. Press `Ctrl+C` to stop it.

## -4- Test the sample

You don't need to keep the server from step 3 running: the inspector starts its own copy of the server. Run the following command:

```bash
npm run inspector
```

This should start a web server with a visual interface allowing you to test the sample.

Once the server is connected:

- try listing tools and run `add`, with args 2 and 4, you should see 6 in the result.
- go to resources and resource templates and select `greeting`, type in a name and you should see a greeting with the name you provided.
- go to prompts and select `review-code`, type in some code and you should see a prompt asking to review it.

### Testing in CLI mode

The inspector you ran is a Node.js app. You can also launch it in CLI mode by running the following command:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

This lists the server's tools. The output includes an `add` tool with numeric
`a` and `b` inputs, similar to the following; additional metadata may appear:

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

To invoke a tool type:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

The returned text includes `3`, similar to the following; additional metadata
may appear:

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

To read the greeting resource type:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

The returned content includes a greeting, similar to the following; additional
metadata may appear:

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
> Read more about the [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Troubleshooting

If your npm registry can't find Inspector 2.17.0, use the
[source-build instructions](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
to build its CLI instead. The source-built CLI is separate from the web UI.

## Check your understanding

Does Inspector need the server from step 3 to keep running? No. Inspector
starts its own server.

## Summary

The server exposes a tool, a resource template, and a prompt over stdio.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->