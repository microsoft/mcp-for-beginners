# TypeScript server wey you fit try for practice

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, and Zod
`4.6.7`. Dis na one option for di
[practical implementation lesson](../../README.md), wey fit take 60–120
minutes, no include setup and downloads. Know basic TypeScript and MCP tools.
You go build and run di server, try out im typed tool and resource, and
identify which responses na simulation.
Di SDK na di library wey dem dey use build di server. Resource template dey define
addresses wey get variable part, and validation dey check tool argument types.
Monitoring events na messages wey di program dey send to record wetin happen.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) dey show typed tool registration, validation,
monitoring events, and di `test://{query}` resource template. Im `demo-model`
completion and search results na simulation; no provider credentials dey
needed. Completion options no mean say na real streaming or model
generation implementation.

## Install, build, and run

From dis directory:

```powershell
npm ci
npm run build
npm start
```

Di server dey wait make client connect through standard input/and output (stdio). E dey use
`serveStdio` to start di current protocol and reject older connection
openings. Logs dey go to standard error (stderr), no be standard output (stdout),
wey dey carry protocol messages.
Press Ctrl+C to stop am. To try am without Inspector, stop am and run
di shared tests below; dem go start their own server.

## Test both Node implementations

Di shared suite dey inside
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Install im client dependency too:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Discovery dey help client know wetin di server fit do. Di four checks dey start
both servers and cover discovery, tool and resource operations, invalid models,
and unsupported versions. Dem dey check
result and cache metadata too: cache metadata dey describe whether dem fit
store and reuse result.
Expect four tests to pass and no failure. If dependency dey missing, check
say `npm ci` don succeed for both directories. If build dey missing, run
`npm run build` am again for dis directory.

## Inspect di compiled server

Follow [Inspector CLI setup](../../README.md#inspector-cli-setup) first:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Di sample no get HTTP listener or OAuth implementation. OAuth na
framework wey dey give access to services. No expose dis subprocess
transport as remote service wey no get authentication.

## Check and continue

Find di typed `completion` registration inside [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Wetin e dey return without contacting any model?

Di server dey use typed tool registration and dey validate inputs. Im completion
and resource results na simulation; e no contact any provider. Go back to di
[lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->