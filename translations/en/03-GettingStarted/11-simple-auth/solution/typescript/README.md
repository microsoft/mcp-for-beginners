# Local JWT authorization

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local server that checks a signed teaching token and its scope.

## What you'll learn

Generate a token, call a protected tool, and explore a rejected scope.

## Prerequisites

Use Node.js 26.14.0 LTS. This local HS256 exercise teaches token validation and
scope checks, not production OAuth. Don't expose it publicly or reuse its
teaching tokens.
Review the [authentication lesson](../../README.md) first.

## Set up and run

From this directory, install dependencies and build:

```sh
npm ci
npm run build
```

Generate a signing secret in PowerShell, then a short-lived token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

The generator stores the token in the ignored `.env.token` file without
printing it or changing `.env`. Generating another token replaces `.env.token`.
Don't share the token or commit the file. Restrict access to the file using
your operating system's permissions. The token expires after one hour.
On POSIX systems, the generator sets owner-only permissions before writing,
including when replacing an existing file. On Windows, configure the file's ACL
yourself; POSIX mode bits don't provide Windows ACL protection.
In a second terminal in this directory, run `npm run client`. The client reads
this token and pins `2026-07-28`;
the server verifies HS256, expiry, issuer, audience, user, and `User.Read` scope
on every request. Set the same `JWT_SECRET` when restarting the server.

The server binds to `127.0.0.1:8000/mcp`, rejects untrusted Host/Origin values,
and does not maintain session transports. `process-files` receives its file
list explicitly rather than persisting hidden per-session state. The client
reports `Files processed: 3`: the example counts the supplied names; it doesn't
read those files. In `src/server.ts`, change the required scope from `User.Read`
to `User.Write`, rebuild, and restart to observe a `403`. Restore the original
scope and rebuild when finished.

## Concepts

A JSON Web Token (JWT) contains claims such as its issuer and audience.
HS256 signs the token using a shared secret; a scope identifies a permission.
This local exercise isn't an OAuth authorization server.

## Troubleshooting

If the client or token-check script reports `Run npm run generate first`,
run `npm run generate` from this directory to create `.env.token`, then retry.

If the client receives `401`, generate a new token with the same `JWT_SECRET`
used by the running server. Check that the server is running if the connection
is refused.

## Run the regression tests

Run `npm test` from this directory for the token-generation and token-file
regressions. The shared JavaScript validation suite also runs these tests.
The POSIX permission test is skipped on Windows and doesn't validate Windows ACLs.

## Check your understanding

Does a valid signature alone grant access? No. This server also checks
the token's claims and required scope.

## Summary

The server checks a token's signature, claims, and required scope.

## What's next

Continue to [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->