# TypeScript stdio server

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local MCP server wey dey communicate through standard input and output.
Di host dey start di server as subprocess and dey exchange structured JSON-RPC
requests and responses through dose streams.

## Wetin you go learn

Discover and call tools using di stdio transport.

## Wetin you need first

Use Node.js 26.14.0 LTS and di modular SDK 2.4.0.
Dis sample dey go with di [stdio lesson](../../README.md).

## Set am up and run am

From dis directory:

```sh
npm ci
npm run build
npm run inspector
```

Select di modern protocol era for Inspector. For CLI-only check:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Di tool list get `add`, `multiply`, `get_greeting`, plus `get_server_info`.
For example, `add` wey `a` set to `2` and `b` set to `3` dey return
`2 + 3 = 5`.

If your package registry no fit find Inspector 2.18.0, use di
[instructions to build from source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for CLI-only alternative.

Call `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, plus `get_server_info()`.
`serveStdio(createServer)` dey handle discovery and modern request envelopes
(di information wey come with each request). SDK dey add wire `resultType`
and cache fields to show whether response don complete and fit reuse am; callers no
dey initialize MCP session. Startup diagnostics go to stderr, never stdout.

`npm start` dey wait for JSON-RPC input and no dey open HTTP port. A host
normally dey start dis process by itself. Use host wey support `2026-07-28`
discovery and pin dat version instead of assuming say SDK default go work.

## Troubleshooting

If Inspector no fit start di server, check say `npm ci` and `npm run build`
don finish for dis directory before you try again.

## Check wetin you don understand

E dey `npm start` open HTTP port? No. Di server dey wait for stdio messages.

## Summary

MCP host dey start di server as subprocess and dey exchange messages through stdio.

## Wetin next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->