# TypeScript practical server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, and Zod
`4.6.7`. This is one option in the
[practical implementation lesson](../../README.md), estimated at 60–120
minutes excluding setup and downloads. Know basic TypeScript and MCP tools.
You'll build and run the server, exercise its typed tool and resource, and
identify which responses are simulated.
The SDK is the library used to build the server. A resource template defines
addresses with a variable part, and validation checks tool argument types.
Monitoring events are messages the program emits to record what happened.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstrates typed tool registration, validation,
monitoring events, and the `test://{query}` resource template. Its `demo-model`
completion and search results are simulated; no provider credentials are
required. Completion options don't constitute a real streaming or model
generation implementation.

## Install, build, and run

From this directory:

```powershell
npm ci
npm run build
npm start
```

The server waits for a client over standard input/output (stdio). It uses
`serveStdio` to start the current protocol and reject older connection
openings. Logs go to standard error (stderr), not standard output (stdout),
which carries protocol messages.
Press Ctrl+C to stop it. To exercise it without Inspector, stop it and run
the shared tests below; they launch their own server.

## Test both Node implementations

The shared suite lives in
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Install its client dependency as well:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Discovery lets a client learn what the server supports. The four checks start
both servers and cover discovery, tool and resource operations, invalid models,
and unsupported versions. They also inspect
result and cache metadata: cache metadata describes whether a result may be
stored and reused.
Expect four passing tests and no failures. If a dependency is missing, check
that `npm ci` succeeded in both directories. If the build is missing, rerun
`npm run build` in this directory.

## Inspect the compiled server

Follow the [Inspector CLI setup](../../README.md#inspector-cli-setup) first:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

The sample has no HTTP listener or OAuth implementation. OAuth is a
framework for granting access to services. Don't expose this subprocess
transport as an unauthenticated remote service.

## Check and continue

Find the typed `completion` registration in [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
What does it return without contacting a model?

The server uses typed tool registration and validates inputs. Its completion
and resource results are simulated; no provider is contacted. Return to the
[lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->