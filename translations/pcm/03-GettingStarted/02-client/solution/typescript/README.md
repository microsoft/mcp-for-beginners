# Run dis sample

Dis lesson dey follow [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run one client wey dey start one local MCP server and dey communicate wit am.

## Wetin you go learn

Get one prompt, read one resource, and call one tool.

## Wetin you need first

You need [Node.js](https://nodejs.org/) 26.14.0 LTS. Use one LTS release wey dem still support.
Dis sample dey go wit di [client lesson](../../README.md).
Run di commands wey dey below from dis directory.

## -1- Install di dependencies

```bash
npm ci
```

## -2- Build di sample

```bash
npm run build
```

Dis go compile di server (`src/index.ts`) and di client (`src/client.ts`)
go inside `build/`.

## -3- Run di client

```sh
npm run client
```

Di client dey start di server through standard input and output (stdio), so you
no need another server terminal. E go get one prompt (one message wey you fit use again),
dey list resource templates (patterns for resource addresses)dey read di
`greeting://hello` resource, dey call di `add` tool, den e go comot.

You suppose see result wey resemble dis:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Di tool result fit get extra metadata.

## How to fix problem

If di client no fit find di server, run `npm ci` and `npm run build` for dis
directory first. Di client dey launch `build/index.js` itself.

## Check wetin you don understand

You need another server terminal? No. Di client dey start di stdio server.

## Summary

Di client dey start one server, use im prompt, resource, and tool, den e go close am.

## Wetin to do next

Continue wit di [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->