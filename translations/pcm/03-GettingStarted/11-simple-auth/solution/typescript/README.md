# Authorization for local JWT

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local server wey dey check signed teaching token and im scope.

## Wetin you go learn

Generate token, call tool wey get protection, and explore scope wey dem reject.

## Wetin you need before you start

Use Node.js 26.14.0 LTS. Dis local HS256 exercise dey teach token validation and
scope checks, no be production OAuth. No expose am to public or use im
teaching tokens again.
Read [authentication lesson](../../README.md) first.

## Set am up and run am

From dis directory, install dependencies and build am:

```sh
npm ci
npm run build
```

Generate signing secret for PowerShell, then short-lived token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

The generator dey store the token inside the ignored `.env.token` file without
printing am or changing `.env`. If you generate another token, e go replace `.env.token`.
No share the token or commit the file. Use your operating system permissions
to restrict who fit access the file. The token go expire after one hour.
For POSIX systems, the generator dey set permissions so na owner fit access am before e write,
even when e dey replace file wey don already dey. For Windows, configure the file ACL
by yourself; POSIX mode bits no dey protect Windows ACL.
For another terminal inside dis directory, run `npm run client`. The client dey read
dis token and pin `2026-07-28`;
the server dey verify HS256, expiry, issuer, audience, user, and `User.Read` scope
for every request. Set the same `JWT_SECRET` when you restart the server.

The server dey bind to `127.0.0.1:8000/mcp`, reject Host wey e no trust/and Origin values,
and e no dey maintain session transports. `process-files` dey receive im file
list directly instead of saving hidden per-session state. The client
dey report `Files processed: 3`: the example dey count the names wey you supply; e no dey
read those files. Inside `src/server.ts`, change the scope wey e require from `User.Read`
to `User.Write`, build am again, and restart to see `403`. Put back the original
scope and build again when you finish.

## Main ideas

A JSON Web Token (JWT) get claims like im issuer and audience.
HS256 dey sign the token with shared secret; scope dey identify permission.
Dis local exercise no be OAuth authorization server.

## How to fix common problems

If the client or token-check script report `Run npm run generate first`,
run `npm run generate` from dis directory to create `.env.token`, then try again.

If the client receive `401`, generate new token with the same `JWT_SECRET`
wey the server wey dey run dey use. Check say the server dey run if e refuse the connection.
If connection no gree, check say the server dey run.

## Run the regression tests

Run `npm test` from dis directory for the token-generation and token-file
regressions. The shared JavaScript validation suite dey run these tests too.
The POSIX permission test no dey run for Windows, and e no dey check Windows ACLs.

## Check wetin you don understand

If signature dey valid, that one alone mean say person get access? No. Dis server still dey check
the token claims and the scope wey e require.

## Summary

The server dey check token signature, claims, and the scope wey e require.

## Wetin next

Continue to [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->