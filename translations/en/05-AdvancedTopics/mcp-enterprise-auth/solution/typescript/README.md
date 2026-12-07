# Enterprise auth lab: TypeScript solution

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This port runs the lab's core contract in-process, with the same local issuers,
audiences, and client IDs as the [Python solution](../python/README.md). It
needs no MCP SDK, because it covers token issuance and checks rather than an
MCP transport. Each run generates its signing keys, so the repository holds no
keys.

## Prerequisites

- Node.js 26.14.0
- No cloud resources, accounts, or network access

## Run it

From this folder, run:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 13`, `pass 13`, and `fail 0`. To print each scenario's
token-free summary, run `npm start`.

## What the tests prove

Every test ends with an audit, in `src/audit.ts`, that verifies each token
issued or accepted and throws if any flow widened access. A flow that must
stop also has no token response and no tool result.

| Criterion | Test |
| --- | --- |
| Three distinct audiences in the ID-JAG exchange, and the MCP server rejects an ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| A client credentials token has no user subject and can't call a user-delegated tool | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| A wrong-audience token is rejected, with a correctly audienced control | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Fallback to user delegation when EMA isn't advertised | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| A clean failure when EMA is required or there's no fallback | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| An RFC 9207 `iss` mismatch stops the client before any token request | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| A declined refresh token leads to re-authorization with the same scopes | `handles a declined refresh token by re-authorizing with the same scopes` |
| No `offline_access` request when the AS doesn't list it | `doesn't ask for offline_access when the AS doesn't list it` |
| A refresh never adds scopes | `never lets a refresh add scopes` |
| Pathful metadata URLs in SEP-2351 order | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Credentials are keyed by issuer | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| User delegation with PKCE, `resource`, and step-up | `user delegation steps up to notes:write and acts for Alice` |

If you remove the `iss` comparison from `checkAuthorizationResponse` in
`src/client.ts`, the two RFC 9207 tests fail.

## What this port doesn't repeat

The Python lab also covers these, and this port doesn't:

- The MCP Python SDK auth providers against the fixtures
- CIMD and DCR registration after the server moves, and DCR `application_type`
- The tables of ID-JAG claim violations and IdP group policy
- A test that sends mismatched `Mcp-Method` or `Mcp-Name` headers. The
  resource server checks them, but no test in this port sends a mismatch.
- The transcript and README consistency checks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->