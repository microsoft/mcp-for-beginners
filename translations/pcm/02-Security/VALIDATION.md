# Module 02 migration proof

Dem observe am on **December 3, 2026 (UTC)**. Dis report cover di English
Module 02 lessons and `samples/cimd-dcr-auth`, no be di whole curriculum.
Di migration dey build on di separate dependency update wey dey inside
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
E no merge, change, or replace dat pull request.

## Target and where di information come from

- Protocol: [MCP `2026-07-28`][spec], di latest official stable version
  wey dem observe for di validation date.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Official TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, wey dem build from di official release source for commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Di CLI wey dem build `--version` dey return `2.17.0`.

Di sample follow SDK declarations wey dem verify and dis upstream sources:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modern serving factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitive registration and scope challenges][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth orchestration and issuer binding][oauth]).

Dis na source references; dem no mean say di course sample na copy
from any upstream sample. Di course tests na original integration code.

## Native command results

Run am from `02-Security/samples/cimd-dcr-auth` with di runtime wey dey above:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Check | Result wey dem observe |
| --- | --- |
| Clean lockfile installation | Pass |
| TypeScript strict build | Pass |
| Native tests | 21 pass, including di original 12 tests |
| Real Inspector CLI integration | 1 pass: list tools, call both tools |
| Earlier native npm audit | Exit 0; e return zero findings |
| Final audit refresh | NO VERIFY: HTTP 429; direct registry TLS failure |

`test:inspector` need `INSPECTOR_CLI` to show di installed or
source-built 2.17.0 CLI entry point. E run dat file with di same Node
executable wey di test runner dey use. E no install Inspector globally or
use anybody saved OAuth credentials.

Dem no validate Inspector npm artifact: di configured registry
no provide di 2.17.0 artifact during audit preparation. Di successful
execution here na evidence for di official **source build**, no be proof
say `npx` e dey resolve dat release for every registry.

Di final advisory refresh against di configured registry return HTTP
`429 Too Many Requests`. One separate request to `registry.npmjs.org` no succeed
for di TLS handshake; dem no disable TLS verification. One earlier successful
audit return zero findings, but none of di two failed refreshes count as clean audit.

## Wetin di tests dey check

Di resource server dey use di same application factory and JWT verifier for
tests and normal startup. No production authentication bypass dey.
Di isolated issuer dey only under `test/` and e dey generate fresh signing
keys for every fixture.

- Actual HTTP `server/discover`, `tools/list`, and both `tools/call`
  operations; modern request metadata and mirrored headers.
- `resultType: "complete"`, private discovery/list cache hints, unsupported
  version `-32022`, rejection of legacy initialization, and `405` for
  session-style GET/DELETE operations.
- JWT verification, missing and malformed authorization, expiry, issuer,
  audience, client identity, scopes, Host, and Origin behavior.
- `403 insufficient_scope` with scope challenge wey dem fit discover before
  `greet` dey run; `registration-info` still dey available to callers wey dem verify.
- Official SDK S256 authorization-code exchange with resource indicators.
  Di test issuer dey bind di code to its challenge, client, redirect URI,
  and resource, then e issue real JWT wey di resource server accept.
- RFC 9207 issuer checks before exchange, exact issuer comparison, and
  registration keyed by issuer wen dem select another authorization server.
- DCR request/response compatibility, CIMD identifier/document shape, and
  keeping service failures as errors instead of treating dem as authentication
  success or fallback for invalid user token.

Dis sample no advertise resources, prompts, subscriptions, application state handles, or MRTR
interactions. Di lessons explain their security requirements; dem no present dem as implemented test coverage.
—

## Documentation and wetin di tests no cover

All six English security lessons and di sample README identify di target
revision and current authorization/security sources. Dem include di reference
link fixes. Translations and translated images no change;
di translation workflow must regenerate dem from dis English sources.

Translation sources, relative to `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standard scoped Markdown lint still dey **fail** because of formatting wey already dey there:
659 findings compared with 666 for di unchanged security baseline, across di
original seven documents. One separate comparison wey no include line length
finds 272 compared with 278 findings. Di migration no claim say lint pass clean
or suppress repository-wide lint rules.

Di scoped Markdown link audit resolve all 37 local file links and check
di new request-model anchors. Out of 77 different external URLs, 75 respond
successfully. Di ISO 27001 page return HTTP 403, and di linked Microsoft
Tech Community API Management article return HTTP 400; dem both remain
**unverified**, — dem no confirm say dem break, and dem no quietly count dem as passing.
Raw HTML links, URLs inside code blocks, and unrelated anchors no dey
inside dis check.

Di OAuth tests simulate consent and redirects with loopback issuer.
Dem no be real identity-provider/browser test. Public HTTPS CIMD
hosting and fetching, real user consent, provider dashboard settings,
refresh-token policy, cloud deployment, and production SSRF/outbound
enforcement still dey **unverified**. Use authorization provider wey dem dey maintain
and follow di [current authorization][auth] and [security guidance][security]
before you deploy.

Di dependency audit na package-manager result for one point in time; e no be
security clearance, resolution of GitHub alerts, or audit of how every
tool dey behave. Raw alert records and private audit data no dey inside
dis public report.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->