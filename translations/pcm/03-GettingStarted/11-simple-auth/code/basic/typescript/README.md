# Bearer authentication for local use

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local server wey bearer credential dey protect.

## Wetin you go learn

Send teaching token wit request and see say e reject invalid token.

## Wetin you need first

Use Node.js 26.14.0 LTS. Na local teaching credential be dis, e no be OAuth
authorization server or production authentication design. Remote deployments
need HTTPS and the authorization flow wey the specification describe.
First, check [the authentication lesson](../../../README.md) .

## Set am up and run am

From dis directory, install the dependencies and build the sample:

```sh
npm ci
npm run build
```

For PowerShell, generate random teaching token and start the server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copy the token wey e display, keep am private; no commit am or share wetin terminal display.
For another PowerShell terminal for dis directory, set
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` and run
`npm run client`.
The client wey dem pin go find the server and call `get-current-time`.
The output go list that tool and include the current UTC time; the time fit change.
The server dey bind only to `127.0.0.1:8000`, check Host and Origin, and validate
the bearer credential for every request. E no create MCP session.

Change the client's environment value to confirm say `401 Unauthorized`. If
credentials no dey, or credentials no get the `Bearer` prefix, the server go reject dem too.

## Key ideas

Bearer credential give access to anybody wey present am. Keep am private.
Dis sample dey compare local token; e no issue or validate OAuth tokens.

## How to troubleshoot

If the client no fit connect, check say the server still dey run, both
terminals dey use the same token, and another process no dey use port 8000.

## Check wetin you don understand

Be the teaching token production OAuth implementation? No. Dis example
dey use local bearer credential and no implement authorization server.

## Summary

The client dey send local teaching token wit every request to the server.

## Wetin next

Continue with the [authentication solution](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->