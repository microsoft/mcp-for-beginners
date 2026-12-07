# Local bearer authentication

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local server protected by a bearer credential.

## What you'll learn

Send a teaching token with a request and observe a rejected invalid token.

## Prerequisites

Use Node.js 26.14.0 LTS. This is a local teaching credential, not an OAuth
authorization server or a production authentication design. Remote deployments
require HTTPS and the specification's authorization flow.
Review the [authentication lesson](../../../README.md) first.

## Set up and run

From this directory, install the dependencies and build the sample:

```sh
npm ci
npm run build
```

In PowerShell, generate a random teaching token and start the server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copy the displayed token privately; don't commit it or share terminal output.
In a second PowerShell terminal in this directory, set
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` and run
`npm run client`.
The pinned client discovers the server and calls `get-current-time`.
The output lists that tool and includes the current UTC time; the time varies.
The server binds only to `127.0.0.1:8000`, checks Host and Origin, and validates
the bearer credential on every request. It doesn't create an MCP session.

Change the client's environment value to verify `401 Unauthorized`. Missing
credentials and credentials without the `Bearer` prefix are rejected too.

## Concepts

A bearer credential grants access to whoever presents it. Keep it private.
This sample compares a local token; it doesn't issue or validate OAuth tokens.

## Troubleshooting

If the client can't connect, check that the server is still running, both
terminals use the same token, and port 8000 isn't occupied by another process.

## Check your understanding

Is the teaching token a production OAuth implementation? No. This example
uses a local bearer credential and doesn't implement an authorization server.

## Summary

The client sends a local teaching token with each request to the server.

## What's next

Continue with the [authentication solution](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->