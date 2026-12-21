# Low-level tool handlers

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local server wey get typed tool registry and low-level request handlers.

## Wetin you go learn

List tools and check say dem get correct arguments before you call handler.

## Wetin you need before you start

Use Node.js 26.14.0 LTS and modular SDK 2.4.0. Dis example keep typed
tool registry and install low-level string-method handlers for `tools/list`
and `tools/call` via `McpServer.server`. Zod dey check arguments before
callbacks run; SDK dey add the modern request and response envelope.
Read di [advanced server lesson](../../README.md) first.

## Install, build, and run

From dis directory:

```sh
npm ci
npm run build
npm start
```

Di server dey write startup diagnostics go stderr and wait for JSON-RPC for
stdin. If stdout no get anything, e no mean say e fail. Stop am wit **Ctrl+C**.

## Test

```sh
npm test
```

Di test dey build di sample, check arithmetic callbacks and JSON schemas,
and call both tools through the official SDK client wey dem pin to `2026-07-28`.

Wit Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Di list get `add` and `subtract`, and each one need numeric `a` and `b`.
Di call dey return text result wey contain di callback answer `3`.
Di tool result still get di arguments wey you supply; use values wey no sensitive
when you dey try di example.

Use `--tool-name add2` to try tool wey no dey, or `--tool-arg a=1 c=2`
to leave out required `b`. Inspector fit reject names wey no dey before dispatch;
direct call go reach server `isError: true` result. If
arguments no correct, e go return tool error wit di Zod diagnostic, no be successful
arithmetic result.

See di [shared protocol suite](../../../tests/javascript/README.md) for
raw wire checks and di official-source Inspector fallback wen registry
no get di pinned release.

## Troubleshooting

If command no fit find built file or package, run `npm ci` and
`npm run build` for dis directory before you try again.

## Check wetin you don understand

Wetin go happen if caller no include required argument? Di validator go report
tool error instead of returning arithmetic result.

## Summary

Di registry dey describe tools and check dia arguments before dispatch.

## Wetin to do next

Go back to di [advanced server lesson](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->