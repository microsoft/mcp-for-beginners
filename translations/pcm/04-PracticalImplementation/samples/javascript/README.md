# Server JavaScript wey you fit use for practice

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` and client wey dey test `2.4.0`,
and Zod `4.6.7`. Dis na one option for di
[lesson wey show practical implementation](../../README.md), wey go take about 60–120
minutes, no count setup and downloads. Know basic JavaScript and MCP tools.
You go run di server, test one tool and resource, and identify which
responses na simulation.
SDK na di library wey dem dey use build di server. Resource template dey define
addresses wey get one variable part; schema validation dey check say tool arguments
get di expected shape. Monitoring event na message wey di program dey send
to record wetin happen.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) dey show one completion tool, one template
`search://{query}` resource, schema validation, and local monitoring events.
Di model identifier na `demo-model`: responses, token counts, and delays na
simulation. E no contact any AI or search provider, and dis no be example of streaming
generation. Tokens na pieces of text wey model dey use; di token counts for dis example
na simulation, dem no measure how model dey use tokens.

## Install and run am

From dis directory:

```powershell
npm ci
npm start
```

Di server dey wait make client connect through standard input/and output (stdio). No type
shell commands inside am. Logs dey go standard error (stderr); standard output
(stdout) na only for MCP messages.
Press Ctrl+C to stop di server. To test am without Inspector, stop am
and run di shared test suite wey dey below; di suite go start its own server.

Di implementation dey use di SDK `registerTool` and `registerResource`
methods dem. `serveStdio` dey start communication wit di current protocol and
dey reject older connection openings. Just list supported versions no
mean say e don choose how to send messages.

## Run di shared protocol tests

Di suite dey start both dis server and di TypeScript version wey dem build:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Discovery dey help client find out wetin di server fit do. Di four tests
dey test real discovery, di completion tool, invalid model
input, resource templates and reads, consistent tool listing, request and
cache metadata, unsupported versions, and say older handshakes no dey. Cache
metadata dey describe whether dem fit store one result and use am again.
Dem dey use di real official SDK and raw stdio messages, no be mock protocol.
Expect four tests to pass and no failures. If `npm ci` fail, check Node
version and connection to di package registry. If di suite no fit find di
TypeScript build, repeat di install and build steps before you run `npm test`.

## Check di server

Follow di [Inspector CLI setup](../../README.md#inspector-cli-setup) first.
From dis directory:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector commands wey you run anyhow go use di old protocol era by default.
Dis sample no get remote listener or OAuth implementation. OAuth na
framework for giving access to services; for dis case, di trust boundary na
di local process wey dey start di server.

## Check am and continue

Find di `completion` registration for [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Wetin e
dey return without contacting any model?

Di server dey validate tool inputs and provide resource template; both di
completion and search responses na simulation. Go back to di
[lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->