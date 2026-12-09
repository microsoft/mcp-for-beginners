# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a client that starts and communicates with a local MCP server.

## What you'll learn

Get a prompt, read a resource, and call a tool.

## Prerequisites

You need [Node.js](https://nodejs.org/) 26.14.0 LTS. Use a supported LTS release.
This sample accompanies the [client lesson](../../README.md).
Run the commands below from this directory.

## -1- Install the dependencies

```bash
npm ci
```

## -2- Build the sample

```bash
npm run build
```

This compiles the server (`src/index.ts`) and the client (`src/client.ts`)
into `build/`.

## -3- Run the client

```sh
npm run client
```

The client starts the server over standard input and output (stdio), so you
don't need a separate server terminal. It gets a prompt (a reusable message),
lists resource templates (patterns for resource addresses), reads the
`greeting://hello` resource, calls the `add` tool, and then exits.

You should see a result similar to:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

The tool result can include additional metadata.

## Troubleshooting

If the client can't find the server, run `npm ci` and `npm run build` in this
directory first. The client launches `build/index.js` itself.

## Check your understanding

Do you need a separate server terminal? No. The client starts the stdio server.

## Summary

The client starts a server, uses its prompt, resource, and tool, then closes it.

## What's next

Continue with the [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->