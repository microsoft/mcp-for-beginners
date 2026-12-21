# Enterprise auth lab: TypeScript solution

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis port dey run di lab core contract inside one process, wit di same local issuers,
audiences, and client IDs wey di [Python solution](../python/README.md). E
no need MCP SDK, because e dey cover token issuing and checks, no be
MCP transport. Each run dey generate im signing keys, so di repository no get
keys.

## Wetin you need first

- Node.js 26.14.0
- No cloud resources, accounts, or network access needed

## Run am

From dis folder, run:

```powershell
npm ci
npm run build
npm test
```

Expect `tests 13`, `pass 13`, and `fail 0`. To print each scenario
token-free summary, run `npm start`.

## Wetin di tests prove

Each test dey end wit one audit, inside `src/audit.ts`, wey dey verify each token
wey dem issue or accept, and e go throw error if any flow open access wider. Any flow wey suppose
stop no get token response or tool result too.

| Criterion | Test |
| --- | --- |
| Three different audiences dey for di ID-JAG exchange, and di MCP server dey reject ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Client credentials token no get user subject, and e no fit call tool wey user delegation dey need | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Dem dey reject token wey get wrong audience, wit one control wey get correct audience | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Fallback go user delegation wen dem no advertise EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| One clean failure wen EMA dey required or no fallback dey | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| One RFC 9207 `iss` mismatch dey stop di client before e make any token request | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| If dem decline refresh token, e go lead to re-authorization wit di same scopes | `handles a declined refresh token by re-authorizing with the same scopes` |
| No `offline_access` request wen di AS no list am | `doesn't ask for offline_access when the AS doesn't list it` |
| Refresh no dey add scopes | `never lets a refresh add scopes` |
| Metadata URLs wey get path, for SEP-2351 order | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Credentials dey key by issuer | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| User delegation wit PKCE, `resource`, and step-up | `user delegation steps up to notes:write and acts for Alice` |

If you remove di `iss` comparison from `checkAuthorizationResponse` inside
`src/client.ts`, di two RFC 9207 tests go fail.

## Wetin dis port no cover again

Di Python lab dey cover these too, but dis port no cover dem:

- Di MCP Python SDK auth providers against di fixtures
- CIMD and DCR registration after di server move, and DCR `application_type`
- Di tables of ID-JAG claim violations and IdP group policy
- One test wey dey send mismatched `Mcp-Method` or `Mcp-Name` headers. Di
  resource server dey check dem, but no test for dis port dey send mismatch.
- Di transcript and README consistency checks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->