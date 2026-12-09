# Module 02 migration evidence

Observed on **December 3, 2026 (UTC)**. This report covers the English
Module 02 lessons and `samples/cimd-dcr-auth`, not the whole curriculum.
The migration builds on the separate dependency update in
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
It doesn't merge, modify, or replace that pull request.

## Target and provenance

- Protocol: [MCP `2026-07-28`][spec], the latest official stable revision
  observed on the validation date.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Official TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, built from the official release source at commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  The built CLI's `--version` returns `2.17.0`.

The sample follows verified SDK declarations and these upstream sources:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modern serving factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitive registration and scope challenges][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth orchestration and issuer binding][oauth]).

These are source references, not claims that the course sample is copied
from an upstream sample. The course tests are original integration code.

## Native command results

Run from `02-Security/samples/cimd-dcr-auth` with the runtime above:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Check | Observed result |
| --- | --- |
| Clean lockfile installation | Pass |
| TypeScript strict build | Pass |
| Native tests | 21 passed, including the original 12 tests |
| Real Inspector CLI integration | 1 passed: list tools, call both tools |
| Earlier native npm audit | Exit 0; zero findings returned |
| Final audit refresh | UNVERIFIED: HTTP 429; direct registry TLS failure |

`test:inspector` requires `INSPECTOR_CLI` to name the installed or
source-built 2.17.0 CLI entry point. It runs that file with the same Node
executable as the test runner. It doesn't install Inspector globally or
use a person's saved OAuth credentials.

Inspector's npm artifact was not validated: the configured registry
didn't provide the 2.17.0 artifact during audit preparation. Successful
execution here is evidence for the official **source build**, not proof
that `npx` resolves that release in every registry.

The final advisory refresh against the configured registry returned HTTP
`429 Too Many Requests`. A separate request to `registry.npmjs.org` failed
its TLS handshake; TLS verification wasn't disabled. An earlier successful
audit returned zero findings, but neither failed refresh is a clean audit.

## What the tests exercise

The resource server uses the same application factory and JWT verifier in
tests and normal startup. There is no production authentication bypass.
The isolated issuer exists only under `test/` and generates fresh signing
keys for each fixture.

- Actual HTTP `server/discover`, `tools/list`, and both `tools/call`
  operations; modern request metadata and mirrored headers.
- `resultType: "complete"`, private discovery/list cache hints, unsupported
  version `-32022`, rejection of legacy initialization, and `405` for
  session-style GET/DELETE operations.
- JWT verification, missing and malformed authorization, expiry, issuer,
  audience, client identity, scopes, Host, and Origin behavior.
- `403 insufficient_scope` with a discoverable scope challenge before
  `greet` runs; `registration-info` remains available to verified callers.
- Official SDK S256 authorization-code exchange with resource indicators.
  The test issuer binds the code to its challenge, client, redirect URI,
  and resource, then issues a real JWT accepted by the resource server.
- RFC 9207 issuer checks before exchange, exact issuer comparison, and
  issuer-keyed registration when selecting another authorization server.
- DCR request/response compatibility, CIMD identifier/document shape, and
  preservation of service failures as errors rather than authentication
  success or an invalid-user-token fallback.

No resources, prompts, subscriptions, application state handles, or MRTR
interactions are advertised by this sample. Their security requirements
are explained in the lessons, not presented as implemented test coverage.

## Documentation and coverage limits

All six English security lessons and the sample README identify the target
revision and current authorization/security sources. The supplied reference
link repairs are included. Translations and translated images are unchanged;
the translation workflow must regenerate them from these English sources.

Translation sources, relative to `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standard scoped Markdown lint remains **failing** on existing formatting:
659 findings versus 666 on the unchanged security baseline, across the
original seven documents. A separate comparison excluding line length
finds 272 versus 278 findings. The migration doesn't claim a clean lint
result or suppress repository-wide lint rules.

The scoped Markdown link audit resolved all 37 local file links and checked
the new request-model anchors. Of 77 distinct external URLs, 75 responded
successfully. The ISO 27001 page returned HTTP 403, and the linked Microsoft
Tech Community API Management article returned HTTP 400; both are
**unverified**, not confirmed broken or silently counted as passing.
Raw HTML links, URLs inside code blocks, and unrelated anchors weren't
part of this check.

The OAuth tests simulate consent and redirects with a loopback issuer.
They aren't a real identity-provider/browser test. Public HTTPS CIMD
hosting and fetching, real user consent, provider dashboard settings,
refresh-token policy, cloud deployment, and production SSRF/egress
enforcement remain **unverified**. Use a maintained authorization provider
and apply the [current authorization][auth] and [security guidance][security]
before deploying.

The dependency audit is a point-in-time package-manager result, not a
security clearance, a resolution of GitHub alerts, or an audit of every
tool's behavior. Raw alert records and private audit data aren't included
in this public report.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->