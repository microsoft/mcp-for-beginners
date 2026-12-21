# MCP curriculum validation audit

> **Historical baseline, December 2, 2026:** Dis report wey no complete preserve di
> original audit snapshots and sample outcomes; e no be current migration
> status report or security clearance. See di
> [remediation report](./REMEDIATION_REPORT.md) for changes wey happen later, current
> verification coverage, and blockers wey still dey. Dem dey deliver dat companion
> separately inside [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> make dat relative link work, dem need integrate dat PR.
>
> **Correction, December 3, 2026:** Di coordinating audit check
> di real state of every record show say both 185-record exports get
> **184 open alerts** (21 critical, 45 high, 96 medium, 22 low) and one medium
> alert wey dem don fix already on October 23, before dis audit. Independent
> paginated query confirm dese states. Di push banner wey show 184 count na
> correct; 185 records wey dem return no mean say 185 open alerts dey. No live closure
> count as result of di patches wey dem propose. Dem keep di original counts below
> as historical report, no be corrected totals for current state; see di
> [remediation report](./REMEDIATION_REPORT.md) for di final reconciliation.
> Dependabot alerts wey dem dismiss
> open code-scanning alerts, and repository advisories each return
> zero; dese counts no prove say scanner coverage dey. Secret scanning
> return HTTP 404, and security settings return HTTP 403/404, so dem
> still remain **UNVERIFIED**. Patches wey dey inside open PRs no be live alert closures.

## Executive summary

**Status: partial; no be security clearance.** Dis audit start from
`main` for `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` on December 2,
2026. Dem no include generated translations and translated images.
Fix descriptions na about prepared pull requests, no be changes wey don
merge enter `main`.

Di current specification still dey **2026-07-28**. Some examples wey dem test
use dat revision; eight JavaScript/TypeScript servers wey dem test still negotiate
2025-11-25. Dem na legacy compatibility examples, no be current-protocol
implementations.

Both paginated GitHub snapshots get **185 open Dependabot alerts**.
Dem no dismiss any alert, merge any pull request, or rotate any secret.
Dem no fit access secret scanning; empty response from code-scanning alerts
no prove say CodeQL dey cover di repository.

| Severity | Live before | Live after | Newly outside original range locally | Already clear for audited main | Still affected or no upgrade locally |
|---|---:|---:|---:|---:|---:|
| Critical | 21 | 21 | 4 | 2 | 15 |
| High | 45 | 45 | 36 | 0 | 9 |
| Medium | 97 | 97 | 89 | 1 | 7 |
| Low | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Na **alert-instance counts**, no be unique vulnerabilities. Local
range comparisons no be GitHub resolutions, fresh comprehensive advisory
scan, or proof of exploitability. GitHub counts no go change until
maintainers merge applicable changes and GitHub calculate di alerts again.

Di restricted companion report get di 185-row Alert Register, original
and final version comparisons, advisory identifiers, fix groups, individual
blockers, and di complete inventory. Raw authenticated alert exports and
redacted secret-scan candidates no dey deliberately **committed to dis
public repository**, as SECURITY.md talk [SECURITY.md](./SECURITY.md).
Dem keep di companion and command evidence with di audit session.

## Baseline

Dem check official sources on **2026-12-02 UTC**. Package version no be
protocol version, and release announcement no prove say sample build successfully.

| Component | Latest stable version wey dem observe | Source and qualification |
|---|---|---|
| MCP specification | 2026-07-28 | [Specification](https://modelcontextprotocol.io/specification), [release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Complete paginated release history no get any newer release or RC; 2026-07-28-RC come before di final release. |
| Python `mcp` | 2.3.0 | [Official release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 or later. |
| TypeScript split SDK | 2.4.0 | [Official release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, and server-legacy get separate packages. Node adapter release na 2.1.2. |
| TypeScript monolithic `@modelcontextprotocol/sdk` | 1.32.2 | [Official release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). No install monolithic SDK 2.4.0 wey no dey exist. |
| C# `ModelContextProtocol` | 2.4.0 | [Official release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Runtime execution still no verify here. |
| Java SDK | 2.2.0 | [Official release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Official release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI and di Java SDK wey dey under am get different version numbers. |
| Rust `rmcp` | 3.12.1 | [Official release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | E no dey | No Go dependency manifests wey dey tracked show for di audited English modules. |
| MCP Inspector | 2.17.0 release | [Official release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Di configured npm mirror report 2.16.0; publication parity and execution of Inspector 2.17.0 dey **UNVERIFIED**. |
| Authorization | 2026-07-28 | [Official authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Security best practices | 2026-07-28 | [Official security guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Alert Register

Di restricted register get one row for every live alert, including source,
number, GHSA/CVE, severity and CVSS score wey dem provide, package, ecosystem, manifest,
module, affected range, patched version, dependency relationship and scope,
Dependabot PR, age in UTC days, baseline versions, final versions, and disposition.
Dem label fields wey missing as **UNVERIFIED**, no be something dem infer.

Di export include all pages of open and dismissed Dependabot alerts, open
code-scanning alerts, and repository advisories. Both snapshots return:

| Source | Result wey dem observe |
|---|---|
| Open Dependabot alerts | 185: 179 npm, 2 pip, 4 Rust |
| Dismissed Dependabot alerts | 0 |
| Open code-scanning alerts | 0; scanner enablement and language coverage no verify |
| Open secret-scanning alerts | **UNVERIFIED: HTTP 404**, e don disable am or dem no fit access am |
| Repository security advisories | 0 |
| Open Dependabot PRs | 0; no Dependabot PRs dey for review or merge |

Three live alerts don stale compared with di audited `main` lockfiles. Di
restricted appendix record exact evidence and recommend make dem recalculate before
dem consider `inaccurate` dismissal. Dem no count dem as result of dese fixes.
Di other unresolved groups get named owner role, clear blocker, and
interim mitigation; di repository never assign any individual owner.

### Prepared pull requests

| Scope | Pull request | Original alert instances wey dem newly address | Limits |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | All 12 auth tests pass; dis no be claim say npm audit clean. |
| Module 03 npm and calculators | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Two placeholder test commands fail; dem block basic-host clean installation; legacy SDK migration never complete. |
| Module 10 lab locks | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Dem remove two orphan lock entries wey don patch already too; dem no run external Git/desktop actions. |

Dem use native package-manager resolution. Dem preserve existing SHA512 integrity values
for npm artifacts wey no change. Python locks preserve dia original
public artifact URLs and hashes; dia dependency graphs match native `uv`
regeneration. Dem no intentionally add registry URLs wey depend on mirror.
Module 04 get no net dependency change: di update wey dem try no resolve
di alerts wey still remain.

## Inventory

Di static inventory get **77 candidate sample/lab roots** and **46
dependency manifests** across modules 00 through 12. Some roots na umbrella
lessons or embedded-code labs; dis no mean say 77 applications fit run independently
or say dem list every fenced snippet exhaustively.

<!-- audit:inventory-summary -->

| Type wey dem detect | Candidate roots |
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

Di restricted inventory get di per-root fields wey dem ask for: module, path,
language, declared runtime, MCP SDK declaration and resolved version wen
e dey available, protocol versions wey dem mention and observe, transport signals, auth
review status, test detection, README/run-step review status, and alert counts
by severity. Keyword matches no mean say authorization
or transport behaviour correct.

### Pins and compatibility decisions

- Current modular TypeScript packages for di auth sample resolve to SDK 2.4.0;
  im manifest ranges compatible with dat stable line.
- Tested monolithic SDK 1.x examples still be legacy. Keep dia labels until
  imports, APIs, manifests, clients, and protocol checks migrate together; passing
  TypeScript build by itself no enough.
- Di case-study Python `<2` cap protect Chainlit/Semantic Kernel
  compatibility. Fresh constrained resolution pass `pip-audit`. If dem remove
  di cap without testing di integration, na **UNVERIFIED**.
- Rust `rmcp` 2.1.0 declarations dey behind stable 3.12.1. Java examples wey use Spring
  AI 2.0.2 dey behind 2.1.0. Compatibility and remediation under those constraints
  need toolchains wey dey missing; dem no apply any major upgrade wey dem never test.
- C# declarations for 2.4.0 match di SDK baseline wey dem observe, but package restore,
  builds, tests, and protocol execution still dey **UNVERIFIED**.
- Inspector dependencies include older and prerelease SDK components. Di
  mirror discrepancy no allow dem claim say dem install di latest Inspector.

Di restricted appendix get source-line pin index and decisions.
Dem no automatically treat prose mentions as dependency caps wey dem enforce.

## Specification conformance

Di statuses below apply to di **evidence wey dem cite**, no be every occurrence inside di
repository. Correct documentation no be the same as runtime conformance.

<!-- audit:conformance -->

| Requirement | Assessment | File/line evidence | Qualification |
|---|---|---|---|
| Stateless core and request metadata | E correct for guide; legacy code still dey | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seven modern Python discovery checks pass; eight JavaScript/TS targets wey dem test still use legacy handshake. |
| Discovery and version errors | E correct for guide and modern subset wey dem test | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seven targets reject unsupported version with -32022. |
| Routing headers and removed GET/resumability | E correct for guide; other HTTP samples UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP tests pass; no repository-wide HTTP conformance assertion. |
| MRTR input requests and responses | Dem correct di wrong example | `01-CoreConcepts/mcp-2026-07-28.md:106` | Example now use method/params and object schema; dem validate InputRequiredResult against MCP 2.3.0 types. |
| Required resultType | Dem add missing explanation; tested subset correct | `01-CoreConcepts/mcp-2026-07-28.md:135` | All observed successful modern smoke responses carry complete. |
| Removed ping and logging/setLevel | Dem add missing explanation | `01-CoreConcepts/mcp-2026-07-28.md:151` | Dem document per-request log level; dem no test absence of dese methods exhaustively. |
| Tasks and extensions | E correct for guide; dem correct study-guide labels | `01-CoreConcepts/mcp-2026-07-28.md:170` | Dem never execute Experimental Tasks integrations fully. |
| Cache fields and deterministic lists | Dem correct incomplete explanation; tested subset observed | `01-CoreConcepts/mcp-2026-07-28.md:144` | Dem inspect modern cacheable smoke responses; repeated tool lists keep dia order inside each process. |
| Missing-resource error -32602 | E correct for guide; runtime error coverage UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:225` | No claim say dem exercise every server missing-resource branch. |
| 3.14 Sampling | Correct deprecation notice and replacement | `03-GettingStarted/14-sampling/README.md:4` | Provider-backed replacement calls UNVERIFIED without credentials. |
| 5.4 Roots | Correct deprecation notice and replacement | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots no be access-control mechanism at all. |
| 5.6 Sampling | Correct deprecation notice and replacement | `05-AdvancedTopics/mcp-sampling/README.md:4` | Tuning/No run all provider examples finish. |
| Explicit cross-call handles | Correct for guide; dem add authorization clarification | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dem document caller binding, per-operation authorization, expiry and revocation. |
| Host/client/server/model terminology | Correct for sampled core definitions; global review UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host dey create client components; model intention no mean say e be MCP transport implementation by itself. |

<!-- /audit:conformance -->

Seven Python targets accept 2026-07-28 discovery and reject unsupported
version wey get `-32022`; eight JavaScript/TypeScript targets negotiate the legacy
equivalent one instead. Repeated `tools/list` requests get stable order inside
each process wey dem test. This no prove order across instances or all
conformance-suite scenarios.

## Sample results

**PASS** for here mean say the named check pass, e no mean say every requested
end-to-end scenario pass. **FIXED** show say dem reproduce and correct
defect. **FAIL** mean say check wey dem run fail. **BLOCKED** mean say required
coverage never complete. Full per-root matrix dey follow.

<!-- audit:sample-results -->

| Root | Checks wey dem run | Status | Qualification |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `03-GettingStarted/01-first-server/solution/dotnet` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/01-first-server/solution/java` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/01-first-server/solution/rust` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/02-client` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/dotnet` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/java` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/rust` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/server` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/03-llm-client/solution/java` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/03-llm-client/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/03-llm-client/solution/rust` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/06-http-streaming/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Build pass; declared test na failing placeholder |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `03-GettingStarted/11-simple-auth/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `03-GettingStarted/14-sampling/code/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/14-sampling/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Build pass; declared test na failing placeholder |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | Clean install no fit happen because required mirror artifact no dey available |
| `03-GettingStarted/samples/csharp/src` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/samples/java/calculator` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Dem reproduce and correct stdout protocol failure; arithmetic and division-by-zero regression pass |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 pytest tests and direct protocol/function checks PASS | PASS | Calculator stdio checks pass; e no be general conformance certification |
| `03-GettingStarted/samples/rust` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `03-GettingStarted/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Dem reproduce and correct stdout protocol failure; arithmetic and division-by-zero regression pass |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `04-PracticalImplementation/samples/java/containerapp` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `05-AdvancedTopics` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `05-AdvancedTopics/mcp-oauth2-demo` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `05-AdvancedTopics/web-search-mcp` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest cases PASS | PASS | Dem test the documented local reliability exercise; dem no claim say e integrate with hosted service |
| `09-CaseStudy/docs-mcp/solution/python` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Stdio smoke pass; e no be full README/cloud/HTTP validation |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Discovery/Mock weather pass; dem deliberately no run external Git and VS Code tools |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Build/install checks pass; full sample/integration coverage still no complete |
| `11-MCPServerHandsOnLabs/00-Introduction` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/01-Architecture` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/02-Security` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/03-Setup` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/04-Database` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UNVERIFIED runtime; na static inventory dem do only | BLOCKED | Dem never fully test the required clean README-only setup, runtime/tool calls, or integrations |
| `11-MCPServerHandsOnLabs/06-Tools` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/08-Testing` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/10-Deployment` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Runtime NO VERIFY; na static inventory only | BLOCKED | Clean setup wey README require, runtime/tool calls, or integrations no test finish |

<!-- /audit:sample-results -->

### Commands and wetin we observe

| Check | Commands | Evidence wey we observe |
|---|---|---|
| npm project checks | For each of the 17 projects: `npm ci --ignore-scripts --no-audit --no-fund`, build wey dem declare, tests wey dem declare if e dey | 14 command bundles pass, 3 fail. Most projects no get tests. We purposely disable lifecycle scripts, so this no be literal execution of every README setup procedure. |
| Calculator regression | JavaScript `npm test`; TypeScript `npm test` builds, then e run the shared test | Both pass. Before the fix, startup text for stdout make JSON parsing fail. E check all four arithmetic tools and division by zero. |
| TypeScript auth | `npm run build` and `npm test` | Build and 12 tests pass. Dem no test sign-in with external authorization-provider. |
| Python calculator | `python -m pytest -q`; existing `test_calculator.py` | Two pytest tests and direct protocol/function checks pass. |
| Reliability sidecar | `python -m unittest discover` inside im example directory | Six tests pass, including failure/restart/and concurrency cases. |
| Stdio protocol smoke | Session-local `smoke-stdio.py` starts each server and sends JSON-RPC | 14 PASS, 1 BLOCKED. Dem test discovery or legacy initialization, listing tools again, safe tool calls we review, resources we expose/templates and prompts. Dem inspect required modern `resultType` and cache fields too. |
| Python syntax | Parse all tracked English Python files with `ast.parse` | Dem parse 39 files. This no prove say runtime dey correct. |
| Lab lock restore | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Dem restore both final canonical locks; 38 packages each. Smoke checks use these exact lab environments. |

The advanced TypeScript and MCP Apps my-app projects build, but their declared
test scripts na placeholders wey dey fail. Basic-host no fit finish clean
installation because the configured mirror return 404 for one artifact wey e need.
No quietly remove these failures or call the samples fully tested.

Dem use Node 24.23.0 and Python 3.13.14 inside isolated audit tooling. The host
get .NET runtime but no .NET SDK, and no Java/Maven or Rust/Cargo toolchain.
Dem no VERIFY those builds, tests, native scanners, and live protocol checks **UNVERIFIED**.
We no make any global runtime changes for the shared machine.

Code wey cloud back, model retirement/deployment availability, Azure
configuration, live OAuth-provider flows, database RLS isolation, VS Code
interaction, and HTTP behavior outside the auth tests still dey **UNVERIFIED**.
Nobody provide credentials. No assume say deployment aliases na
canonical model IDs. Dem no compile or compare every README snippet with
im implementation, and dem no add missing smoke tests across all labs.

## Security findings

### Content review

The [source security guide](./02-Security/mcp-security-best-practices.md)
don already cover token audience validation, no passthrough, caller-bound handles,
least privilege, input boundaries, tool-definition changes, and proxy consent.
The [auth sample](./02-Security/samples/cimd-dcr-auth/README.md) make distinction between
resource-server validation and client/authorization-server responsibilities,
prefer CIMD, document PKCE and SSRF controls, and dem don test JWT and
scope tests. These observations no be full review of every security snippet.

<!-- audit:security-coverage -->

| Topic | Assessment | File/line evidence |
|---|---|---|
| OAuth 2.1 / PKCE | E dey for auth setup; live provider flow NO VERIFY | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Protected-resource metadata and resource indicators | E dey for auth guidance; cross-provider interoperability NO VERIFY | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audience validation / no passthrough | E dey; JWT/scope tests pass for auth sample | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 issuer validation | Dem correct conditional missing-issuer rule; client browser flow NO VERIFY | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferred / DCR deprecated | E dey; dem test mechanism classification | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | E dey; complete proxy implementation NO VERIFY | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dem document am as authorization-server responsibility; implementation breadth NO VERIFY | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Session and handle hijacking | E dey for handles; all retained legacy sessions NO VERIFY | `02-Security/mcp-security-best-practices.md:56` |
| Prompt injection, poisoning and rug pulls | Boundaries/metadata-change controls dey; effectiveness NO VERIFY | `02-Security/mcp-security-best-practices.md:76` |
| Least privilege and input validation | E dey; e no prove say every embedded example enforce am | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | NO VERIFY across all HTTP examples | `03-GettingStarted/11-simple-auth/README.md:235` |
| Secret handling and token/PII logging | Scanner coverage partial; history and all logging paths NO VERIFY | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID and database RLS | Dem inspect selected text; tenant isolation and live identity flow NO VERIFY | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Corrected teaching text explain conditional missing-`iss` rejection,
MRTR state wey integrity protect, and authorization for every handle operation.
The database, advanced OAuth, Entra ID, and other large embedded examples
still need runtime and line-by-line semantic review. We no claim say
all authorization, shell, SQL, file-path, Origin, token logging, or PII handling
secure.

### Code-review coverage

The security-review helper wey dey available for this environment only accept changed
files and reject baseline review when the initial diff empty. So
im empty-diff response **no be** baseline vulnerability assessment.
We no claim say we independently confirm any new baseline source vulnerability for here.

| # | Severity | File | Lines | Vulnerability | Confidence |
|---|----------|------|-------|---------------|------------|

Empty table mean say **baseline review no complete,**, no be say repository risk na zero.
Dem list all known dependency alerts for the restricted Alert Register.
Potentially sensitive source findings must follow MSRC, no be public issues.

### Dependency and secret scanners

| Scanner | Result | Coverage limits |
|---|---|---|
| `npm audit --package-lock-only --json` | Dem try am for all 17 npm manifests; HTTP 429 from configured audit service block am broadly | A later successful auth-project audit still report one known advisory wey dem never resolve. Direct registry access fail TLS. Failure no mean say vulnerability count na zero; coverage for new advisories still no verify. |
| `pip-audit` | No known vulnerabilities for all five Python manifest/resolution targets wey dem review | Calculator environment, advanced requirements, constrained case-study requirements, and both exact frozen lab environments. Dem upgrade tooling pip wey don old inside the isolated environment, then audit am again. These na fresh resolutions or exact environment checks as dem identify, no be scan of all historical locks. |
| NuGet native scan | **NO VERIFY** | `dotnet list package --vulnerable --include-transitive` e need the SDK wey no dey. |
| OWASP dependency-check | **NO VERIFY** | Java/Maven tooling no dey. |
| `cargo audit` | **NO VERIFY** | Rust/Cargo tooling no dey. Dem don document four Rust alerts. |
| `govulncheck` | No apply | Dem no detect Go manifests. |
| Gitleaks 8.30.1 | Three candidates for working tree wey dem redact | Private triage identify one shell substitution wey no be secret and two expired documentation JWTs. Signature validity and whether people still accept those tokens no verify; nobody confirm say any one na live credential. Dem exclude generated translations, dependencies, and builds. Dem no scan Git history. |

The supplementary scans wey dem finish no establish any new application advisory wey dem don confirm, aside from the live register
. Native scans wey no complete mean say this no
prove say GitHub find every issue. If one candidate na real credential, treat
am as compromised: owner must rotate am sharp-sharp and decide about rewriting
history. No copy token values enter issues, PRs, or this report.

### Repository security settings

Dem only inspect settings; dem no change anything.

| Setting | Observation | Action we recommend |
|---|---|---|
| Dependabot alerts | Read access work for 185 live alerts; settings endpoint return HTTP 404 | Administrator suppose confirm settings and allow recalculation after merges. |
| Security updates | **NO VERIFY: HTTP 404** | Administrator must verify; no open Dependabot PRs no be evidence say updates don disable. |
| Version updates | No tracked `.github/dependabot.yml` or `.yaml` found | After maintainer review, add coverage for every manifest directory and ecosystem. |
| CodeQL default setup/languages | **NO VERIFY: HTTP 403**, e need admin authorization; no tracked CodeQL workflow found | Confirm actual configuration and coverage for the languages wey dey. |
| Secret scanning/push protection | **NO VERIFY**: alert endpoint 404, repository security settings no dey for response | Administrator must tell apart disabled features from access wey no sufficient. |
| Private vulnerability reporting | API clearly return `enabled: false` | Confirm policy with maintainers; MSRC na the reporting route wey dem document. No enable another reporting path wey fit compete without approval. |

## Documentation issues

The link checker parse **158 English Markdown files**, and find **599 local
link occurrences** and **601 unique external targets** before the new report.
E find 583 existing local paths and 16 missing-path occurrences. External
results na 530 reachable, 34 HTTP 404/410 candidates wey GET confirm,
27 HTTP responses wey no verify, 9 network failures, and 1 skipped example/local URL.
404 wey need authentication or depend on context no necessarily mean say dem retire the resource.

<!-- audit:links -->

| Source | Target | Finding |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Path no dey (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Path no dey (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Path no dey (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Path no dey (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Path no dey (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Path no dey (2 occurrences) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; replacement NO VERIFY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; replacement NO VERIFY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; replacement NO VERIFY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; replacement NO VERIFY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; replacement NO VERIFY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; replacement NO VERIFY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; replacement NO VERIFY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; replacement NO VERIFY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; replacement NO VERIFY |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; replacement NO VERIFY |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; replacement NO VERIFY |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; replacement NO VERIFY |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; replacement NO VERIFY |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; replacement NO VERIFY |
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

Dem no check all Raw HTML links, heading anchors, URLs wey dem generate automatically, and URLs wey dey inside
fenced examples. Evidence wey get restriction still keep
all URL/source mappings. Dem no guess any replacement URL just to make one
check pass.

Root README and study guide don link dis audit and explain di difference between old
samples and di SDKs wey dey available now. Changelog record dis corrections.
Di two calculator READMEs explain di real legacy protocol, testing, and
stderr requirements wey dem need. Dem never check all other snippets and di full curriculum table
against every dependency wey don change.

PR #1279 raise di minimum TypeScript version for di first-server, client, and LLM-client README files
go Node.js 20, to match di locked Hono adapter instead of promise say e go work with
Node.js 18. All locked Node engine ranges for those projects
accept 20.0.0; na metadata check be dis, no be execution for Node.js 20.

## Remediation wey get priority

| Priority | Wetin to do | Owner module/role | Effort |
|---|---|---|---|
| Critical | Review and merge di three scoped PRs, then check di alerts again; no assume say dem go close automatically | Maintainers for Modules 02, 03, 10 | M |
| Critical | Resolve di advisory groups wey remain and validate every affected path; blockers dey for di restricted register | Maintainers for Modules 03, 04, 10 and Rust sample | L |
| High | Triage secret candidates privately and check secret-scanning alerts wey no dey accessible; rotate only if dem identify real credential | Repository security owner, credential owners | M |
| High | Finish baseline source-security review, scans for native ecosystems, HTTP checks, cloud/database checks, and clean installs wey use README alone | All sample owners | L |
| High | Migrate legacy SDK samples and add regression tests for protocol level; keep clear legacy labels until dem verify am | Modules 03, 04, 09, 10 | L |
| Medium | Replace placeholder tests wey dey fail and add smoke tests wey dey miss; finish execution evidence for each sample | Module 03 and di labs wey remain | L |
| Medium | Check di three stale alerts against dependency graphs for di default branch before dismissing any one wey get good reason | Repository security administrator | S |
| Medium | Confirm security settings and add coverage for version updates with maintainer review | Repository administrators | M |
| Low | Fix local links wey don confirm no dey work and verify replacements for external 404 candidates | Modules 02 through 12 and root navigation | M |
| Low | Generate translations again after dem approve and merge changes to di English source | Translation automation owners | S |

## Decisions wey people need make

- Assign owners wey go answer for alert groups wey never resolve and sample execution wey never
  finish; di owner roles for dis report no be assignments to named people.
- Decide whether to keep legacy lessons or fund SDK migrations wey dem fully validate.
- Restore access to patched artifacts wey no dey available, or choose supported
  replacements after compatibility review. No bypass certificate checks.
- Decide whether to dismiss alerts only after checking di restricted evidence about whether dem apply;
  nobody dismiss any one here.
- If any secret candidate na real, rotate am and decide whether una need to rewrite
  history. Nobody try credential rotation or any destructive history operation.
- Make administrator verify scanner settings wey no dey accessible and decide whether
  disabled private reporting na intentional under di MSRC policy.
- Provide approved cloud/database test environments and credentials through
  secure channels for di live validations wey remain.

## Evidence and conclusion

Di audit session keep timestamped before/and after alert exports, API errors,
official release metadata, inventory and pin JSON, npm command logs,
`pip-audit` outputs, exact stdio request-check results, link results, and
Gitleaks report wey dem redact. Di restricted companion refer to these artifacts
without committing credentials or raw authenticated security records.

**Current under di latest MCP specification: partly. All samples working:
dem never establish am. Secure: dem never establish am.** Di baseline dey current and
dem don fix specific teaching and calculator defects, but eight servers wey dem observe
still dey use legacy protocol and plenty execution/security coverage
never get verified. Di last live query still show **185 open Dependabot alerts:
21 critical, 45 high, 97 medium, and 22 low**. Three PRs don newly move 149 original
alert instances outside their reported ranges for local environment; three other live alerts
don already clear for audited main, and 33 still dey affected or never remediate
for local environment. Secret-scanning counts no dey known; dem no be zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->