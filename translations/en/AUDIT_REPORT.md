# MCP curriculum validation audit

> **Historical baseline, December 2, 2026:** This partial report preserves the
> original audit snapshots and sample outcomes; it is not a current migration
> status report or a security clearance. See the
> [remediation report](./REMEDIATION_REPORT.md) for subsequent changes, current
> verification coverage, and remaining blockers. That companion is being
> delivered separately in [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> its relative link requires that PR to be integrated.
>
> **Correction, December 3, 2026:** The coordinating audit's inspection of
> each record's actual state found that both 185-record exports contained
> **184 open alerts** (21 critical, 45 high, 96 medium, 22 low) and one medium
> alert already fixed on October 23, before this audit. An independent
> paginated query confirmed these states. The 184-count push banner was
> correct; 185 returned records did not mean 185 open alerts. No live closure
> is credited to the proposed patches. The original counts below are retained
> as historical reporting, not corrected current-state totals; see the
> [remediation report](./REMEDIATION_REPORT.md) for the final reconciliation.
> Dismissed Dependabot
> alerts, open code-scanning alerts, and repository advisories each returned
> zero; these counts do not establish scanner coverage. Secret scanning
> returned HTTP 404, and security settings returned HTTP 403/404, so those
> remain **UNVERIFIED**. Patches in open PRs are not live alert closures.

## Executive summary

**Status: partial; not a security clearance.** This audit started from
`main` at `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` on December 2,
2026. Generated translations and translated images were excluded.
Fix descriptions refer to the prepared pull requests, not changes already
merged into `main`.

The current specification is still **2026-07-28**. Several tested examples
use that revision; eight tested JavaScript/TypeScript servers still negotiate
2025-11-25. Those are legacy compatibility examples, not current-protocol
implementations.

Both paginated GitHub snapshots contain **185 open Dependabot alerts**.
No alerts were dismissed, no pull requests were merged, and no secret was
rotated. Secret scanning was inaccessible; an empty code-scanning alert
response does not establish that CodeQL covers the repository.

| Severity | Live before | Live after | Newly outside original range locally | Already clear in audited main | Still affected or not upgraded locally |
|---|---:|---:|---:|---:|---:|
| Critical | 21 | 21 | 4 | 2 | 15 |
| High | 45 | 45 | 36 | 0 | 9 |
| Medium | 97 | 97 | 89 | 1 | 7 |
| Low | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

These are **alert-instance counts**, not unique vulnerabilities. Local
range comparisons are not GitHub resolutions, a fresh comprehensive advisory
scan, or proof of exploitability. GitHub counts remain unchanged until
maintainers merge applicable changes and GitHub recalculates alerts.

The restricted companion report contains the 185-row Alert Register, original
and final version comparisons, advisory identifiers, fix groups, individual
blockers, and the complete inventory. Raw authenticated alert exports and
redacted secret-scan candidates are deliberately **not committed to this
public repository**, in accordance with [SECURITY.md](./SECURITY.md).
The companion and command evidence are retained with the audit session.

## Baseline

Official sources were checked on **2026-12-02 UTC**. A package version is not a
protocol version, and a release announcement does not prove a sample builds.

| Component | Latest stable observed | Source and qualification |
|---|---|---|
| MCP specification | 2026-07-28 | [Specification](https://modelcontextprotocol.io/specification), [release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Complete paginated release history contained no newer release or RC; 2026-07-28-RC precedes the final release. |
| Python `mcp` | 2.3.0 | [Official release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 or later. |
| TypeScript split SDK | 2.4.0 | [Official release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, and server-legacy have separate packages. Node adapter release is 2.1.2. |
| TypeScript monolithic `@modelcontextprotocol/sdk` | 1.32.2 | [Official release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Do not install a nonexistent monolithic SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Official release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Runtime execution remains unverified here. |
| Java SDK | 2.2.0 | [Official release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Official release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI and the underlying Java SDK have different version numbers. |
| Rust `rmcp` | 3.12.1 | [Official release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Not present | No tracked Go dependency manifests found in the audited English modules. |
| MCP Inspector | 2.17.0 release | [Official release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). The configured npm mirror reported 2.16.0; publication parity and Inspector 2.17.0 execution are **UNVERIFIED**. |
| Authorization | 2026-07-28 | [Official authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Security best practices | 2026-07-28 | [Official security guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Alert Register

The restricted register has one row for every live alert, including source,
number, GHSA/CVE, severity and supplied CVSS score, package, ecosystem, manifest,
module, affected range, patched version, dependency relationship and scope,
Dependabot PR, age in UTC days, baseline versions, final versions, and disposition.
Missing fields are labeled **UNVERIFIED**, not inferred.

The export includes all pages of open and dismissed Dependabot alerts, open
code-scanning alerts, and repository advisories. Both snapshots returned:

| Source | Observed result |
|---|---|
| Open Dependabot alerts | 185: 179 npm, 2 pip, 4 Rust |
| Dismissed Dependabot alerts | 0 |
| Open code-scanning alerts | 0; scanner enablement and language coverage unverified |
| Open secret-scanning alerts | **UNVERIFIED: HTTP 404**, disabled or inaccessible |
| Repository security advisories | 0 |
| Open Dependabot PRs | 0; no Dependabot PRs to review or merge |

Three live alerts are stale relative to the audited `main` lockfiles. The
restricted appendix records exact evidence and recommends recalculation before
considering an `inaccurate` dismissal. They are not credited to these fixes.
The other unresolved groups have a named owner role, an explicit blocker, and
an interim mitigation; no individual owner has been assigned by the repository.

### Prepared pull requests

| Scope | Pull request | Newly addressed original alert instances | Limits |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | All 12 auth tests pass; this is not a clean npm-audit claim. |
| Module 03 npm and calculators | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Two placeholder test commands fail; basic-host clean installation is blocked; legacy SDK migration is incomplete. |
| Module 10 lab locks | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Two already-patched orphan lock entries were also removed; external Git/desktop actions were not executed. |

Native package-manager resolution was used. Existing SHA512 integrity values
were retained for unchanged npm artifacts. Python locks preserve their original
public artifact URLs and hashes; their dependency graphs match native `uv`
regeneration. No mirror-specific registry URLs were intentionally introduced.
Module 04 has no net dependency change: the attempted update did not resolve
its remaining alerts.

## Inventory

The static inventory contains **77 candidate sample/lab roots** and **46
dependency manifests** across modules 00 through 12. Some roots are umbrella
lessons or embedded-code labs; this is not a claim of 77 independently runnable
applications or exhaustive enumeration of every fenced snippet.

<!-- audit:inventory-summary -->

| Detected type | Candidate roots |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/embedded snippets | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

The restricted inventory provides the requested per-root fields: module, path,
language, declared runtime, MCP SDK declaration and resolved version when
available, mentioned and observed protocol versions, transport signals, auth
review status, test detection, README/run-step review status, and alert counts
by severity. Keyword matches are explicitly not proof of correct authorization
or transport behavior.

### Pins and compatibility decisions

- Current modular TypeScript packages in the auth sample resolve to SDK 2.4.0;
  its manifest ranges are compatible with that stable line.
- Tested monolithic SDK 1.x examples remain legacy. Keep their labels until
  imports, APIs, manifests, clients, and protocol checks migrate together; a
  passing TypeScript build alone is insufficient.
- The case-study Python `<2` cap protects Chainlit/Semantic Kernel
  compatibility. A fresh constrained resolution passed `pip-audit`. Removing
  the cap without exercising the integration is **UNVERIFIED**.
- Rust `rmcp` 2.1.0 declarations lag stable 3.12.1. Java examples using Spring
  AI 2.0.2 lag 2.1.0. Compatibility and remediation under those constraints
  require their missing toolchains; no untested major upgrade was applied.
- C# declarations at 2.4.0 match the observed SDK baseline, but package restore,
  builds, tests, and protocol execution remain **UNVERIFIED**.
- Inspector dependencies include older and prerelease SDK components. The
  mirror discrepancy prevents asserting that the latest Inspector was installed.

The restricted appendix includes the source-line pin index and decisions.
Prose mentions are not automatically treated as enforced dependency caps.

## Specification conformance

Statuses below apply to the **cited evidence**, not every occurrence in the
repository. Correct documentation is distinct from runtime conformance.

<!-- audit:conformance -->

| Requirement | Assessment | File/line evidence | Qualification |
|---|---|---|---|
| Stateless core and request metadata | Correct in guide; legacy code remains | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seven modern Python discovery checks passed; eight tested JS/TS targets still use the legacy handshake. |
| Discovery and version errors | Correct in guide and tested modern subset | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seven targets rejected an unsupported version with -32022. |
| Routing headers and removed GET/resumability | Correct in guide; other HTTP samples UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP tests pass; no repository-wide HTTP conformance assertion. |
| MRTR input requests and responses | Wrong example corrected | `01-CoreConcepts/mcp-2026-07-28.md:106` | Example now uses method/params and an object schema; InputRequiredResult validated against MCP 2.3.0 types. |
| Required resultType | Missing explanation added; tested subset correct | `01-CoreConcepts/mcp-2026-07-28.md:135` | All observed successful modern smoke responses carry complete. |
| Removed ping and logging/setLevel | Missing explanation added | `01-CoreConcepts/mcp-2026-07-28.md:151` | Per-request log level documented; absence of these methods was not exhaustively tested. |
| Tasks and extensions | Correct in guide; study-guide labels corrected | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimental Tasks integrations were not fully executed. |
| Cache fields and deterministic lists | Incomplete explanation corrected; tested subset observed | `01-CoreConcepts/mcp-2026-07-28.md:144` | Modern cacheable smoke responses inspected; repeated tool lists retained order within each process. |
| Missing-resource error -32602 | Correct in guide; runtime error coverage UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:225` | No claim that every server's missing-resource branch was exercised. |
| 3.14 Sampling | Correct deprecation notice and replacement | `03-GettingStarted/14-sampling/README.md:4` | Provider-backed replacement calls UNVERIFIED without credentials. |
| 5.4 Roots | Correct deprecation notice and replacement | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots explicitly not an access-control mechanism. |
| 5.6 Sampling | Correct deprecation notice and replacement | `05-AdvancedTopics/mcp-sampling/README.md:4` | Tuning/provider examples not exhaustively executed. |
| Explicit cross-call handles | Correct in guide; authorization clarification added | `01-CoreConcepts/mcp-2026-07-28.md:93` | Caller binding, per-operation authorization, expiry and revocation documented. |
| Host/client/server/model terminology | Correct in sampled core definitions; global review UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | A host creates client components; model intent does not itself constitute an MCP transport implementation. |

<!-- /audit:conformance -->

Seven Python targets accepted 2026-07-28 discovery and rejected an unsupported
version with `-32022`; eight JavaScript/TypeScript targets negotiated the legacy
equivalent instead. Repeated `tools/list` requests had stable ordering within
each tested process. This does not prove cross-instance ordering or all
conformance-suite scenarios.

## Sample results

**PASS** below means the named check passed, not that every requested
end-to-end scenario passed. **FIXED** identifies a reproduced and corrected
defect. **FAIL** means an executed check failed. **BLOCKED** means required
coverage is incomplete. The complete per-root matrix follows.

<!-- audit:sample-results -->

| Root | Executed checks | Status | Qualification |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `03-GettingStarted/01-first-server/solution/dotnet` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/01-first-server/solution/java` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/01-first-server/solution/rust` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/02-client` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/dotnet` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/java` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/rust` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/server` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/03-llm-client/solution/java` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/03-llm-client/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/03-llm-client/solution/rust` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/06-http-streaming/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Build passed; declared test is a failing placeholder |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `03-GettingStarted/11-simple-auth/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `03-GettingStarted/14-sampling/code/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/14-sampling/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Build passed; declared test is a failing placeholder |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | Clean install blocked by unavailable required mirror artifact |
| `03-GettingStarted/samples/csharp/src` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/samples/java/calculator` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Reproduced stdout protocol failure corrected; arithmetic and division-by-zero regression passes |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 pytest tests and direct protocol/function checks PASS | PASS | Calculator stdio checks passed; not a general conformance certification |
| `03-GettingStarted/samples/rust` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `03-GettingStarted/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Reproduced stdout protocol failure corrected; arithmetic and division-by-zero regression passes |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `04-PracticalImplementation/samples/java/containerapp` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `05-AdvancedTopics` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `05-AdvancedTopics/mcp-oauth2-demo` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `05-AdvancedTopics/web-search-mcp` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest cases PASS | PASS | Documented local reliability exercise tested; no hosted-service integration claimed |
| `09-CaseStudy/docs-mcp/solution/python` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke passed; not a full README/cloud/HTTP validation |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Discovery/mock weather passed; external Git and VS Code tools deliberately not invoked |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Build/install checks passed; full sample/integration coverage remains incomplete |
| `11-MCPServerHandsOnLabs/00-Introduction` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/01-Architecture` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/02-Security` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/03-Setup` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/04-Database` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/06-Tools` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/08-Testing` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/09-VS-Code` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/10-Deployment` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/11-Monitoring` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | UNVERIFIED runtime; static inventory only | BLOCKED | Required clean README-only setup, runtime/tool calls, or integrations not fully exercised |

<!-- /audit:sample-results -->

### Commands and observed output

| Check | Commands | Observed evidence |
|---|---|---|
| npm project checks | In each of 17 projects: `npm ci --ignore-scripts --no-audit --no-fund`, declared build, declared tests where present | 14 command bundles passed, 3 failed. Most projects do not have tests. Lifecycle scripts were deliberately disabled, so this is not literal execution of every README setup procedure. |
| Calculator regression | JavaScript `npm test`; TypeScript `npm test` builds then runs the shared test | Both passed. Before the fix, stdout startup text caused JSON parsing to fail. All four arithmetic tools and division by zero are checked. |
| TypeScript auth | `npm run build` and `npm test` | Build and 12 tests passed. External authorization-provider sign-in was not exercised. |
| Python calculator | `python -m pytest -q`; existing `test_calculator.py` | Two pytest tests and direct protocol/function checks passed. |
| Reliability sidecar | `python -m unittest discover` in its example directory | Six tests passed, including failure/restart/concurrency cases. |
| Stdio protocol smoke | Session-local `smoke-stdio.py` starts each server and sends JSON-RPC | 14 PASS, 1 BLOCKED. Discovery or legacy initialization, repeated tool listing, reviewed safe tool calls, exposed resources/templates and prompts were exercised. Required modern `resultType` and cache fields were inspected. |
| Python syntax | Parse all tracked English Python files with `ast.parse` | 39 files parsed. This does not establish runtime correctness. |
| Lab lock restore | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Both final canonical locks restored; 38 packages each. Smoke checks used these exact lab environments. |

The advanced TypeScript and MCP Apps my-app projects build, but their declared
test scripts are failing placeholders. Basic-host cannot complete clean
installation because the configured mirror returns 404 for a required artifact.
Do not silently remove these failures or call the samples fully tested.

Node 24.23.0 and Python 3.13.14 were used in isolated audit tooling. The host
had a .NET runtime but no .NET SDK, and no Java/Maven or Rust/Cargo toolchain.
Those builds, tests, native scanners, and live protocol checks are **UNVERIFIED**.
No global runtime changes were made on the shared machine.

Cloud-backed code, model retirement/deployment availability, Azure
configuration, live OAuth-provider flows, database RLS isolation, VS Code
interaction, and HTTP behavior outside the auth tests remain **UNVERIFIED**.
No credentials were supplied. Deployment aliases must not be assumed to be
canonical model IDs. Not every README snippet was compiled or compared with
its implementation, and missing smoke tests were not added across all labs.

## Security findings

### Content review

The [source security guide](./02-Security/mcp-security-best-practices.md)
already covers token audience validation, no passthrough, caller-bound handles,
least privilege, input boundaries, tool-definition changes, and proxy consent.
The [auth sample](./02-Security/samples/cimd-dcr-auth/README.md) distinguishes
resource-server validation from client/authorization-server responsibilities,
prefers CIMD, documents PKCE and SSRF controls, and has exercised JWT and
scope tests. These observations are not a full review of every security snippet.

<!-- audit:security-coverage -->

| Topic | Assessment | File/line evidence |
|---|---|---|
| OAuth 2.1 / PKCE | Present in auth setup; live provider flow UNVERIFIED | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Protected-resource metadata and resource indicators | Present in auth guidance; cross-provider interoperability UNVERIFIED | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audience validation / no passthrough | Present; JWT/scope tests pass in auth sample | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 issuer validation | Conditional missing-issuer rule corrected; client browser flow UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferred / DCR deprecated | Present; mechanism classification tested | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Present; complete proxy implementation UNVERIFIED | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documented as authorization-server responsibility; implementation breadth UNVERIFIED | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Session and handle hijacking | Present for handles; all retained legacy sessions UNVERIFIED | `02-Security/mcp-security-best-practices.md:56` |
| Prompt injection, poisoning and rug pulls | Boundaries/metadata-change controls present; efficacy UNVERIFIED | `02-Security/mcp-security-best-practices.md:76` |
| Least privilege and input validation | Present; not proof every embedded example enforces them | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | UNVERIFIED across all HTTP examples | `03-GettingStarted/11-simple-auth/README.md:235` |
| Secret handling and token/PII logging | Partial scanner coverage; history and all logging paths UNVERIFIED | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID and database RLS | Selected text inspected; tenant isolation and live identity flow UNVERIFIED | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Corrected teaching text explains conditional missing-`iss` rejection,
integrity-protected MRTR state, and authorization on every handle operation.
The database, advanced OAuth, Entra ID, and other large embedded examples
still need runtime and line-by-line semantic review. No claim is made that
all authorization, shell, SQL, file-path, Origin, token logging, or PII handling
is secure.

### Code-review coverage

The security-review helper available in this environment only accepted changed
files and declined baseline review when the initial diff was empty. Therefore
its empty-diff response is **not** a baseline vulnerability assessment.
No independently confirmed new baseline source vulnerability is asserted here.

| # | Severity | File | Lines | Vulnerability | Confidence |
|---|----------|------|-------|---------------|------------|

An empty table records **incomplete baseline review**, not zero repository risk.
Known dependency alerts are fully enumerated in the restricted Alert Register.
Potentially sensitive source findings must follow MSRC, not public issues.

### Dependency and secret scanners

| Scanner | Result | Coverage limits |
|---|---|---|
| `npm audit --package-lock-only --json` | Attempted for all 17 npm manifests; broadly blocked by HTTP 429 at the configured audit service | A later successful auth-project audit still reports an unresolved known advisory. Direct registry access failed TLS. Failure is not a zero-vulnerability result; new-advisory coverage remains unverified. |
| `pip-audit` | No known vulnerabilities in all five Python manifest/resolution targets reviewed | Calculator environment, advanced requirements, constrained case-study requirements, and both exact frozen lab environments. Tooling's initially outdated pip was upgraded inside the isolated environment and re-audited. These are fresh resolutions or exact environment checks as identified, not a scan of all historical locks. |
| NuGet native scan | **UNVERIFIED** | `dotnet list package --vulnerable --include-transitive` requires the absent SDK. |
| OWASP dependency-check | **UNVERIFIED** | Java/Maven tooling absent. |
| `cargo audit` | **UNVERIFIED** | Rust/Cargo tooling absent. Four Rust alerts remain documented. |
| `govulncheck` | Not applicable | No Go manifests detected. |
| Gitleaks 8.30.1 | Three redacted working-tree candidates | Private triage identified one non-secret shell substitution and two expired documentation JWTs. Signature validity and current acceptance of those tokens remain unverified; none is confirmed as a live credential. Generated translations, dependencies, and builds excluded. Git history was not scanned. |

No confirmed new application advisory was established beyond the live register
by the completed supplementary scans. Incomplete native scans mean this is not
proof that GitHub found every issue. If a candidate is a real credential, treat
it as compromised: the owner must rotate it immediately and decide on history
rewriting. Do not copy token values into issues, PRs, or this report.

### Repository security settings

Settings were inspected only; none were changed.

| Setting | Observation | Recommended action |
|---|---|---|
| Dependabot alerts | Working read access to 185 live alerts; settings endpoint HTTP 404 | An administrator should confirm settings and allow recalculation after merges. |
| Security updates | **UNVERIFIED: HTTP 404** | Administrator verification required; no open Dependabot PRs is not evidence that updates are disabled. |
| Version updates | No tracked `.github/dependabot.yml` or `.yaml` found | Add coverage for every manifest directory and ecosystem after maintainer review. |
| CodeQL default setup/languages | **UNVERIFIED: HTTP 403**, admin authorization required; no tracked CodeQL workflow found | Confirm actual configuration and coverage for languages present. |
| Secret scanning/push protection | **UNVERIFIED**: alert endpoint 404, repository security settings absent from response | Administrator must distinguish disabled features from insufficient access. |
| Private vulnerability reporting | API explicitly returned `enabled: false` | Confirm policy with maintainers; MSRC is the documented reporting route. Do not enable a competing reporting path without approval. |

## Documentation issues

The link checker parsed **158 English Markdown files**, finding **599 local
link occurrences** and **601 unique external targets** before the new report.
It found 583 existing local paths and 16 missing-path occurrences. External
results were 530 reachable, 34 HTTP 404/410 candidates confirmed with GET,
27 unverified HTTP responses, 9 network failures, and 1 skipped example/local URL.
An authenticated or context-dependent 404 may not indicate a retired resource.

<!-- audit:links -->

| Source | Target | Finding |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Missing path (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Missing path (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Missing path (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Missing path (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Missing path (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Missing path (2 occurrences) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; replacement UNVERIFIED |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; replacement UNVERIFIED |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; replacement UNVERIFIED |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; replacement UNVERIFIED |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; replacement UNVERIFIED |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; replacement UNVERIFIED |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; replacement UNVERIFIED |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; replacement UNVERIFIED |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; replacement UNVERIFIED |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; replacement UNVERIFIED |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; replacement UNVERIFIED |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; replacement UNVERIFIED |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; replacement UNVERIFIED |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; replacement UNVERIFIED |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; replacement UNVERIFIED |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; replacement UNVERIFIED |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; replacement UNVERIFIED |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; replacement UNVERIFIED |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; replacement UNVERIFIED |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; replacement UNVERIFIED |

<!-- /audit:links -->

Raw HTML links, heading anchors, dynamically generated URLs, and URLs inside
fenced examples were not exhaustively checked. The restricted evidence retains
all URL/source mappings. No replacement URL was guessed merely to silence a
check.

The root README and study guide now link this audit and distinguish legacy
samples from current SDK availability. The changelog records these corrections.
The two calculator READMEs document their actual legacy protocol, testing, and
stderr requirements. Other snippets and the full curriculum table have not
been exhaustively reconciled against every changed dependency.

PR #1279 raises the first-server, client, and LLM-client TypeScript README
minimums to Node.js 20, matching the locked Hono adapter rather than promising
Node.js 18 compatibility. All locked Node engine ranges in those projects
accept 20.0.0; this is a metadata check, not execution on Node.js 20.

## Prioritized remediation

| Priority | Action | Owner module/role | Effort |
|---|---|---|---|
| Critical | Review and merge the three scoped PRs, then query alerts again; do not assume automatic closure | Modules 02, 03, 10 maintainers | M |
| Critical | Resolve remaining advisory groups and validate every affected path; blockers are in the restricted register | Modules 03, 04, 10 and Rust sample maintainers | L |
| High | Privately triage secret candidates and inaccessible secret-scanning alerts; rotate only when a real credential is identified | Repository security owner, credential owners | M |
| High | Complete baseline source-security review, native ecosystem scans, HTTP checks, cloud/database checks, and README-only clean installs | All sample owners | L |
| High | Migrate legacy SDK samples with protocol-level regression tests; preserve explicit legacy labels until verified | Modules 03, 04, 09, 10 | L |
| Medium | Replace failing placeholder tests and add missing smoke tests; complete per-sample execution evidence | Module 03 and remaining labs | L |
| Medium | Reconcile three stale alerts with default-branch dependency graphs before any justified dismissal | Repository security administrator | S |
| Medium | Confirm security settings and add version-update coverage under maintainer review | Repository administrators | M |
| Low | Repair confirmed local links and verify replacements for external 404 candidates | Modules 02 through 12 and root navigation | M |
| Low | Regenerate translations after approved English source changes merge | Translation automation owners | S |

## Human decisions

- Assign accountable owners to unresolved alert groups and incomplete sample
  execution; owner roles in this report are not named-person assignments.
- Decide whether to retain legacy lessons or fund fully validated SDK migrations.
- Restore access to unavailable patched artifacts, or choose supported
  replacements after compatibility review. Do not bypass certificate checks.
- Decide on alert dismissals only after inspecting the restricted applicability
  evidence; none were performed here.
- If any secret candidate is genuine, rotate it and decide whether history needs
  rewriting. No credential rotation or destructive history operation was attempted.
- Have an administrator verify inaccessible scanner settings and decide whether
  disabled private reporting is intentional under the MSRC policy.
- Provide approved cloud/database test environments and credentials through
  secure channels for the remaining live validations.

## Evidence and verdict

The audit session retains timestamped before/after alert exports, API errors,
official release metadata, inventory and pin JSON, npm command logs,
`pip-audit` outputs, exact stdio request-check results, link results, and a
redacted Gitleaks report. The restricted companion references these artifacts
without committing credentials or raw authenticated security records.

**Current with the latest MCP specification: partially. All samples working:
not established. Secure: not established.** The baseline is current and
specific teaching and calculator defects are corrected, but eight observed
servers remain on a legacy protocol and substantial execution/security coverage
is unverified. The last live query still has **185 open Dependabot alerts:
21 critical, 45 high, 97 medium, and 22 low**. Three PRs newly move 149 original
alert instances outside their reported ranges locally; three other live alerts
were already clear in audited main, and 33 remain affected or unremediated
locally. Secret-scanning counts are unknown, not zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->