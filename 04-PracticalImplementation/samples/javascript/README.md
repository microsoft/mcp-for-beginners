# JavaScript practical server

**Targets, checked 2026-12-03:** MCP `2026-07-28`, Node.js `26.14.0`,
`@modelcontextprotocol/server` and test client `2.4.0`, Zod `4.6.7`.

[index.js](index.js) demonstrates a completion tool, a templated
`search://{query}` resource, schema validation, and local monitoring events.
The model identifier is `demo-model`: responses, token counts, and delays are
simulated. No AI or search provider is contacted, and this isn't a streaming
generation example.

## Install and run

From this directory:

```powershell
npm ci
npm start
```

The stdio server waits for a client. Don't type shell commands into it.
Logging goes to stderr; stdout is reserved for MCP messages.

The implementation uses modular SDK imports, `registerTool` and
`registerResource`. `serveStdio` selects the current wire format and rejects
legacy openings. Setting a supported-version list alone isn't a replacement
for this transport entrypoint.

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

The four tests exercise actual discovery, the completion tool, invalid model
input, resource templates and reads, deterministic tool listing, per-request
metadata, cache fields, unsupported versions, and absence of legacy handshakes.
They use the real official SDK and raw stdio messages, not a mock protocol.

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
This sample has no remote listener or OAuth implementation; local subprocess
launch is its trust boundary.
