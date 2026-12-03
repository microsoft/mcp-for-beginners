# Local bearer authentication

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js 26.14.0 LTS. This is a local teaching credential, not an OAuth
authorization server or a production authentication design. Remote deployments
require HTTPS and the specification's authorization flow.

```sh
npm ci
npm run build
```

In PowerShell, generate a random teaching token and start the server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm start
```

In a second terminal, set `MCP_TOKEN` to the same value and run `npm run client`.
The pinned client discovers the server and calls `get-current-time`.
The server binds only to `127.0.0.1:8000`, checks Host and Origin, and validates
the bearer credential on every request. It doesn't create an MCP session.

Change the client's environment value to verify `401 Unauthorized`. Missing
credentials and credentials without the `Bearer` prefix are rejected too.

## Check your understanding

Is the teaching token a production OAuth implementation? No. This example
uses a local bearer credential and doesn't implement an authorization server.

## What's next

Continue with the [authentication solution](../../../solution/README.md).
