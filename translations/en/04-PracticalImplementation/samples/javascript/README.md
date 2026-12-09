# JavaScript practical server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` and test client `2.4.0`,
and Zod `4.6.7`. This is one option in the
[practical implementation lesson](../../README.md), estimated at 60–120
minutes excluding setup and downloads. Know basic JavaScript and MCP tools.
You'll run the server, exercise a tool and resource, and identify which
responses are simulated.
The SDK is the library used to build the server. A resource template defines
addresses with a variable part; schema validation checks that tool arguments
have the expected shape. A monitoring event is a message the program emits
to record what happened.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstrates a completion tool, a templated
`search://{query}` resource, schema validation, and local monitoring events.
The model identifier is `demo-model`: responses, token counts, and delays are
simulated. No AI or search provider is contacted, and this isn't a streaming
generation example. Tokens are pieces of text used by a model; this example's
token counts are simulated, not measurements of model usage.

## Install and run

From this directory:

```powershell
npm ci
npm start
```

The server waits for a client over standard input/output (stdio). Don't type
shell commands into it. Logs go to standard error (stderr); standard output
(stdout) is reserved for MCP messages.
Press Ctrl+C to stop the server. To exercise it without Inspector, stop it
and run the shared test suite below; the suite launches its own server.

The implementation uses the SDK's `registerTool` and `registerResource`
methods. `serveStdio` starts communication using the current protocol and
rejects older connection openings. A list of supported versions alone
doesn't select how messages are sent.

## Run the shared protocol tests

The suite launches both this server and the built TypeScript variant:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Discovery lets a client learn what the server supports. The four tests
exercise actual discovery, the completion tool, invalid model
input, resource templates and reads, consistent tool listing, request and
cache metadata, unsupported versions, and absence of older handshakes. Cache
metadata describes whether a result may be stored and reused.
They use the real official SDK and raw stdio messages, not a mock protocol.
Expect four passing tests and no failures. If `npm ci` fails, check Node's
version and the package registry connection. If the suite can't find the
TypeScript build, repeat its install and build steps before running `npm test`.

## Inspect the server

Follow the [Inspector CLI setup](../../README.md#inspector-cli-setup) first.
From this directory:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ad-hoc Inspector commands otherwise default to the legacy protocol era.
This sample has no remote listener or OAuth implementation. OAuth is a
framework for granting access to services; here, the trust boundary is the
local process that launches the server.

## Check and continue

Find the `completion` registration in [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). What does it
return without contacting a model?

The server validates tool inputs and provides a resource template; both its
completion and search responses are simulated. Return to the
[lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->