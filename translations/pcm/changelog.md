# Changelog: MCP Curriculum for Beginners

Dis document na record of all important changes wey dem make to Model Context Protocol (MCP) for Beginners curriculum. Dem arrange changes from newest to oldest (newest changes first).

## December 10, 2026

### Refresh tooling, model examples, and dependencies

- Dem add one optional [local code-lookup exercise](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  wey dey use disposable repository and Python stdio client and server. E
  explain process permissions, local caches, and how model data fit expose.
- Dem update current Inspector guidance and runnable commands to patched
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  The earlier 2.17.0 release get one
  [upstream advisory](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historical validation records still dey show the versions wey dem test.
- Dem replace the deprecated-model examples for Foundry Toolbox configuration
  and [direct generation lesson](./05-AdvancedTopics/mcp-sampling/README.md)
  with `gpt-5.6-sol`. The generation sample dey use Responses API reasoning
  effort instead of temperature, and e explain output-token limits.
- Dem update OpenAI, httpx2, and Azure Identity dependencies for affected samples.
  Module 10 now dey check lockfile consistency and validate frozen `uv` and
  hash-checked `pip` installations for CI.
- Dem pin Module 11's `httpx2` to `2.17.1`, wey compatible with the documented
  Python 3.13 runtime, and dem add `aiohttp`, wey async Azure Identity need.
- Dem fix the [C# client lesson's](./03-GettingStarted/02-client/README.md)
  links to official prompt and resource examples.

## December 5, 2026

### Address findings about readiness for public use

- Dem update the immutable `cross-spawn` override to upstream 7.1.1 release
  commit and refresh affected npm lockfiles for
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Dis one replace the earlier 7.1.0 mitigation for the new advisory wey dem publish;
  the dated migration record remain as e be.
- Dem remove unapproved baggage properties before forwarding provider requests,
  and reject multiple client authentication methods for both local token
  endpoints. Python and TypeScript regression cases cover the fixes.
- Dem refresh the Microsoft security-reporting template and ignore local
  environment variants, nested build output, and pytest caches, while dem keep
  environment templates.
- Dem remove three generated MCP Apps files from source control. The sample's
  instructions now dey build its UI bundle before startup; the clean build and
  SDK-backed resource test regenerate the required output.
- Dem correct current conformance summaries, refresh the README's sample-CI
  evidence to the latest 37/37 main-branch run, and replace two broken Watch
  and Star badge destinations. Earlier dated audit results remain as dem be.

### Complete the client/server conformance gate

- Dem add loopback-only Python SDK driver for all 32 required upstream client
  scenarios, without failure baseline, and keep wire records for each scenario.
- Dem add negative client wey must fail the exact missing-metadata check.
  Runner tests dey reject missing evidence, unexpected passes, and unrelated failures.
- Dem fix how the canonical Python gateway dey buffer subscription replies, and add
  replica identity metadata. Four checks now dey pass, so its baseline drop from
  34 to 30; the remaining gaps dey stated clearly, no claim say e fully conform.
- The loopback-Origin fix wey follow dey reduce that baseline to 29 checks,
  each one labelled `not implemented in lesson scope`. The separate reference
  fixture dey pass 37/37 required server scenarios without a baseline; its
  result no certify the basket lesson sample.
- Dem update the [gate documentation](./.github/conformance/README.md), testing
  lesson, capability matrix, and implementation report. Dis one replace the
  earlier server-only gate claim; historical results still dey Git history.

### Keep dated evidence of remote interoperability

- Dem add [Microsoft Learn wire observations](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  one July discovery probe wey dem refuse, and one separate, explicit legacy connection
  wey negotiate 2025-06-18 and list tools. No tool calls or credentials.
- Dem add one opt-in observer and five offline tests wey reject silent downgrade,
  separate authorization failures, and stop anybody from describing legacy catalog
  as July evidence. Sample CI dey run dem again when capture change too.
- Dem update the capability matrix and implementation report, while dem keep the
  Foundry hosted-endpoint caveats and the December 3 observation.

## December 4, 2026

### Close the production gaps for the decision brief

- Dem add practical labs, each with local fixtures and negative tests:
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md): opt-in,
    persisted handles, `tasks/update` input, cancellation intent, and one
    different caller wey no get access.
  - [Gateway policy](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    routing and `Mcp-Param-*` headers wey dem check against the body, scope step-up,
    and W3C trace context.
  - [Enterprise auth elective](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    user delegation, client credentials, and the EMA ID-JAG exchange, with
    three separate audiences.
  - [Discover no mean trust](./06-CommunityContributions/discover-vs-trust/README.md):
    local `server.json` validation, Beta extensions wey dem label by stage, and one
    Skills elective wey compare trusted skill with one wey don change.
  - [Migrate one November peer](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    old and new traces, one failure when silent downgrade happen, and one migration card
    for each language. Python, TypeScript, C#, Rust, and Java solutions dey run the
    same frozen peers with their own SDK, and each one prove say permission
    error no ever select the older revision.
  - [Two real replicas](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    and [tool design](./08-BestPractices/tool-design/README.md).
- Dem extend lessons wey already dey:
  - 3.18 now get URL-mode consent flow.
  - 3.19 now get application-level deduplication and wire recorder.
  - 5.4 now start with explicit arguments, resource URIs, and authorization.
  - Dem rename 5.6 to "Call a model directly".
  - The lifecycle sentences for 3.2 and 3.13 no longer claim say every
    request na the first one.
- Dem port the stateless core lesson to Java and Rust, and the multi-round-trip
  lesson to Java. All five languages now dey replay one shared wire transcript for
  sample CI.
- Dem discover say TypeScript SDK 2.4.0's `serveStdio` stop checking the protocol
  version after the first modern request. The TypeScript stateless core sample
  add one labelled check for each request wey return `-32022`, and the
  [TypeScript migration card](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explain the reason.
- Dem update the C# samples and tests from `ModelContextProtocol` 2.4.0 to 2.4.1.
- Dem add upstream conformance workflow wey dem pin to
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. E dey run lesson 3.17
  server against recorded baseline of known failures, require fixture
  server to pass every required scenario, and require one server wey dem break on purpose
  to fail the version checks.
- Dem update `AGENTS.md`: the 00–12 scope, dated SDK matrix, and the
  difference between Inspector, package restore, and conformance results.
- Dem add TypeScript ports of the
  [caching lab](./04-PracticalImplementation/caching/typescript/README.md),
  the [gateway policy lab](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  and the core contract for the
  [enterprise auth elective](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Each one dey run for sample CI.
- Dem add captured traces to [real-time streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  and [reliability sidecars](./08-BestPractices/reliability-sidecars/README.md):
  "ask again later", "tell me when the catalog change", and "tell me how this
  request dey go", side by side, with one failure trace for each.
- Dem add one [capability matrix](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  wey state the evidence, or UNVERIFIED reason, for every language cell.

### Add subscription and caching labs

- Dem add [lesson 3.19](./03-GettingStarted/19-subscriptions/README.md) for
  Python: one `subscriptions/listen` stream with resource filter, the
  filter wey dem acknowledge and subscription ID, cache eviction when `ResourceUpdated`,
  server close gracefully, and listening again with refetch because missed
  events no dey replay. Eight SDK tests dey run for CI, including abrupt transport
  EOF, new connection, stale-cache reconciliation, and updates after recovery.
- Dem add the [caching lab](./04-PracticalImplementation/caching/README.md) to
  module 4: `ttlMs` and `cacheScope` hints, `use`/`refresh`/`bypass` cache
  modes, stale-cursor eviction, and shared stores wey dem partition. Private cache
  partitions include the credential wey dem validate and effective authorization
  context, no be only user ID. Regression tests cover reduced scopes, token rotation,
  policy changes, and tenant changes for the same subject.
- Dem correct the Inspector message log (example wey start with discovery, no be
  handshake wey everybody must do), the client lesson's `ping` and discovery notes, the
  security lesson's `_meta` requirements and OAuth hardening items, and the
  subscription recovery wording and extension stages for the 2026-07-28 guide.
  Best practices now list the `task` result type for the Tasks extension.

### Forward chunked requests through the new gateway

- Dem fix lesson 3.17's TypeScript gateway wey dey return HTTP 500 for valid chunked
  requests by removing the incoming transfer-encoding header before e forward
  the buffered body. Cross-replica tests now send chunked requests straight
  through each language's gateway, without the test recorder.

### Patch the process-spawning dependency for new samples

- Dem pin the transitive `cross-spawn` dependency for both new TypeScript samples to
  the verified upstream 7.1.0 release commit, same as existing samples.
  Dis one fix [Windows batch-file command injection](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  and [Windows argument injection](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  without changing the MCP SDK pins.

### Add multi-round-trip elicitation samples

- Dem add [lesson 3.18](./03-GettingStarted/18-multi-round-trip/README.md) for
  Python, TypeScript, and C#: non-sensitive style selection with explicit user
  decisions, protected state, fresh retry IDs, and exact state echo.
- Dem add capability, accept/decline/cancel, malformed input, tampering, expiry,
  caller/argument binding, and replay checks against real SDK servers and
  clients. The preview na read-only; state protection no mean say dem enforce single-use.
- Dem link the new elicitation and explicit-context lessons from the
  [Sampling replacement note](./03-GettingStarted/14-sampling/README.md).
  Direct-provider examples still be the recommended generation replacement.

### Add modern stateless samples

- Dem add [lesson 3.17](./03-GettingStarted/17-stateless-core/README.md) for Python,
  TypeScript, and C#: real discovery, independent request metadata, explicit
  basket handles bound to caller, allowlisted documents, and two SDK listeners
  behind round-robin gateway.
- Dem add wire and SDK-client tests for cross-replica continuation, ownership,
  header consistency, version errors, and private cache hints. The example dey use
  loopback teaching identities and shared storage inside the process, no be production
  authentication or distributed persistence.

### Patch vulnerable dotenv dependencies

- Dem update Python model-client and scoped-auth solutions from
  `python-dotenv==1.2.1` to `1.2.2`, the first patched release for
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  The advisory concern symlink following while `.env` rewriting; these
  samples dey load environment files instead of calling the affected write APIs.
- The other two dotenv alerts point to lesson 3.14 manifests wey dem delete in the
  removal layer. GitHub now dey report say alerts 1602/and 1603 don fix after the removals
  reach the default branch; nobody dismiss dem by hand.

### Remove invalid standalone MCP samples

- Dem remove the orphan Rust client listing: dem replace its legacy lifecycle and nonexistent
  sibling path with the runnable
  [modern Rust client](./03-GettingStarted/02-client/solution/rust/README.md).
- Dem remove lesson 3.14's standalone Sampling code, product assignment, and
  duplicate direct-provider comparison. Sampling still deprecated even
  inside MRTR; [wetin replace am](./03-GettingStarted/14-sampling/README.md)
  link to direct-provider clients, direct generation, and current elicitation.
- Navigation wey update and sample-suite membership. Continuation integrity,
  expiry, request/caller binding, and replay checks still dey inside an
  elicitation-only test fixture; no deprecated Sampling payload dey needed.
- We keep the [what's-changed lesson](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05 lessons about explicit context and direct generation, plus historical
  entries wey dey below. No SDK versions change and we no add any new curriculum sample.
- Dem no edit translation files. Exact removals, replacement links,
  validation limits, and regeneration sources dey recorded for the
  [migration ledger](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 sample migration audit

Audit of every sample against [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
show say repository don already dey on the target SDKs, so the migration small. The
full inventory and results dey for
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Database labs server (`11-MCPServerHandsOnLabs/solution`)** no dey call
  the SDK deprecated protocol log helper again. The report tool dey log sanitized
  row count go stderr through Python `logging` module, because dem don deprecate the Logging
  capability for 2026-07-28. Dem update the wire tests and English lab
  text to match, and the suite now dey pass with deprecation
  warnings treated as errors.
- **TypeScript stdio server (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  package description don name specification 2026-07-28 instead of 2025-11-25.
  The code don already dey use the modern `serveStdio` entry point.
- No SDK versions change; the existing pins already match the current targets.

## December 3, 2026

Entries for this date dey listed from newest reach oldest.

### Microsoft Foundry Toolbox coverage (phases 1–3)

Dem merge am on December 3, 2026 as three PRs stacked on top each other:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (phase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (phase 2) and
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (phase 3),
each one dey build on the one wey come before am.

- **Dem explain Foundry Toolkit vs Toolbox vs the MCP bridge** for lesson 3.7 and
  lesson 5.13. Dem add glossary entries wey link to each other for Foundry Toolkit, Foundry
  Toolbox and MCP bridge, wey bring the
  [glossary](./00-Introduction/glossary.md) reach 45 terms (#1335).
- **Dem add optional lesson 3.16,
  [Wetin be Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  wey dem mark *Optional – cloud dey needed*. E dey list the tools wey toolbox get using MCP
  Inspector and Python client, e explain say `require_approval=always`
  no dey block call for the endpoint, and e include cleanup steps. Offline
  tests dey for `03-GettingStarted/tests/python/test_toolbox.py`; dem no do live runs
  against real toolbox (#1336).
- **Dem add optional lesson 5.18,
  [Hosted agent with Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  wey dem mark *Optional – cloud dey needed*, with Python and .NET samples only. One
  caller dey ask user before any tool wey need approval and e dey deny am if nobody
  fit answer. The lesson still cover version pinning, tool search and
  signing in on behalf of user, e label Preview features, and e include
  cleanup steps. CI dey run offline approval tests (pytest for Python and
  .NET smoke runner); dem no do live runs against real toolbox
  (#1337).
- **Dem list both lessons as *Optional – cloud dey needed*** for root README,
  the study guide and Module 03 and Module 05 lesson lists. Each listing
  talk say the lesson need Azure (paid resources). The sample validation registry
  (`.github/samples.json`) now include lesson 3.16 Python sample and
  lesson 5.18 .NET projects, and Dependabot dey check NuGet packages under
  `05-AdvancedTopics`.
- **Main branch validation:** For `main` commit `8c13e61`, the
  [Sample validation run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  pass all 31 jobs (one selection job and 30 sample-project jobs). These
  include Module 03 Python tests, wey cover lesson 3.16, and the 5.18
  Python and .NET jobs. The
  [CodeQL run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  pass all six language analyses. Dem cancel sample validation runs for the two earlier
  merge commits because the workflow dey cancel run wey still dey go when newer push
  arrive. The sample tests dey run offline; none use live
  toolbox, Azure resources or deployed model.
- Dem never test Toolbox compatibility with MCP `2026-07-28` for this
  course. Dem close the tracking issue,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), with
  note say dem dey follow up validation with the Toolbox
  team. No compatibility test result dey recorded here.
- English source changes need automatic retranslation, including the new
  lesson and sample READMEs. Dem no edit generated translations and translated images
  at all.

### Beginner learning journey and current status

Dem merge am in PRs [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
through [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), one
PR for each area. Na mostly documentation change, but four of the PRs still
change code, notebooks, or tests (we list below).

- **Dem refocus the root README** on quick start, learning goals, five-stage
  learning journey, level and time estimates, and important background.
  Maintainer-status information don move out from learner text go this
  changelog and the [remediation report](./REMEDIATION_REPORT.md).
- **Dem add glossary** of 42 core terms for
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) and update
  the [study guide](./study_guide.md) with learning paths, including
  fast-track route (00, 01, 03.01, 03.02, 03.13, then 02) with time estimates.
- **Dem revise all 13 modules (00-12)** for beginners, with clearer goals,
  prerequisites, and next steps. Each module PR list the English sources we change
  for am.
- **Dem change code and tests together with the lessons:**
  - For all five languages, model-suggested tool calls now need approval inside the LLM-client solutions
    and the MCP Apps lesson dey label its controls
    (#1332).
  - The simple-auth TypeScript solution dey handle token files inside one dedicated
    module and e get token tests (#1332).
  - Dem add Python calculator test
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) and
    database-lab document test
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Dem revise two Module 05 notebooks (#1323) and update the sample validation
    registry (`.github/samples.json`) and the tests wey e get (#1332).
- **Main branch validation:** For `main` commit `5fea3b7`, the
  [Sample validation run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  pass all 29 jobs (one selection job and 28 sample-project jobs), and the
  [CodeQL run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  pass all six language analyses. Na only those workflows these counts cover.
  Dem no prove say every lesson snippet dey run, and dem no cover live
  providers, graphical tools or assistive technology, Windows token-file
  privacy, or whether dem close any security alert.
- English source changes need automatic retranslation. No translation changes
  don land since December 2, so translated copies fit dey behind these
  updates. Dem no edit generated translations and translated images.

### MCP 2026-07-28 migration, CI coverage, and dependency updates

Dem merge am on December 3, 2026 in PRs
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) through
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Dem migrate first-party lessons and samples for modules 00-12** go MCP
  `2026-07-28`: stateless requests, `server/discover`, request metadata,
  `resultType`, and the updated authorization and security guidance. Module
  PRs: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), and
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Dem replace obsolete or unsupported examples** (for made-up APIs, old
  backchannels, and unsupported statistics and compliance claims) with
  current ones wey fit run.
- **Dem merge the dependency updates scoped to modules** 02, 03, 04, and
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), and
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Module 04
  full migration for #1301 replace the small #1282 update.
- **Dem add sample validation and update coverage** inside
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): e include
  sample registry, path-filtered native validation, manifest discovery, and
  Dependabot coverage. E still add the [remediation report](./REMEDIATION_REPORT.md).
  Missing commands, nonzero exits, and empty test discovery dey fail instead of
  skip.
- **Dem merge the historical-document updates** inside
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Dem merge routine dependency updates:** `@modelcontextprotocol/node` 2.1.0 inside
  the CIMD/DCR auth sample (#1304), Spring Boot starter parent 4.2.0 (#1313),
  and pydantic, httpx, and python-dotenv (#1314 through #1317).
- Merged patches no prove say GitHub security alerts don close.
  Maintainers suppose use authorized Security-tab access confirm alert states, secret scanning, and effective
  CodeQL settings. Make the details stay out of this
  public file.

### Historical baseline and remediation navigation

- Dem mark the [audit report](./AUDIT_REPORT.md) as historical December 2
  baseline, without changing the original counts or sample results.
- Dem link the [remediation report](./REMEDIATION_REPORT.md) for changes wey happen after,
  current verification coverage, and blockers wey remain. Dem merge this
  companion in
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Dem clarify host, client, server, and model responsibilities inside root
  README and study guide. SDK versions by themselves no prove conformance.
- Dem record the early December 3 snapshot of paginated Dependabot alerts (185
  returned records, and dem don already fix one of them) as historical, e no show the current
  alert state. Open patches no mean say dem don close am for real; secret-scanning
  and security settings wey nobody fit access still never get verified.

## December 2, 2026

### Validation audit and protocol clarifications

- Dem add dated [audit report](./AUDIT_REPORT.md) with official-source
  baseline, sample inventory, command results wey dem observe, coverage gaps, and
  follow-up work wey dem prioritize. Na partial audit be this, e no be security clearance
  or claim say every sample dey work.
- Dem correct the `2026-07-28` MRTR example, required result and cache fields,
  transport removals, discovery requirements, and authorization-response issuer
  checks. Dem clarify integrity protection and caller binding for echoed state.
- Dem separate legacy SDK examples wey dem keep on purpose from current SDK
  availability, and correct the Tasks and SSE labels for the study guide.
- Dem prepare separate fixes for dependencies and calculators wey belong to different modules; dem
  verification and merge status dey inside audit report and, for the
  migration wey come later, inside the [remediation report](./REMEDIATION_REPORT.md).
- Dem still merge am on December 2: the Python client don dey follow tool-catalog
  pagination ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  dem fix broken advanced-security resource links
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), dem align Python
  examples with MCP SDK versions wey dem support
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), and
  dem merge routine dependency updates (#1257 go #1269 and #1273 go
  #1276).
- Dem need to automatically translate the English source changes again. Dem no edit generated translations
  and translated images.

## September 9th, 2026

### MCP 2026-07-28 Final Specification Alignment

Dem update the English curriculum from release-candidate and `2025-11-25`
baseline guidance go the final MCP `2026-07-28` specification.

- **Updated**: references to the current version, specification links, stateless
  request guidance, `server/discover`, Streamable HTTP headers, and the Tasks
  extension lifecycle across 38 English documentation files.
- **Corrected**: Elicitation now dey use `elicitation/create`, Sampling dey use
  `sampling/createMessage`, and `InputRequiredResult.resultType` dey use
  `"input_required"`.
- **Replaced**: The Root Context lesson about conversation state wey no correct with a
  Roots lesson wey follow the protocol, and e cover informational filesystem hints, the
  current multi-round-trip flow, security boundaries, and migration options.
- **Clarified**: Roots, Sampling, Logging, and Dynamic Client Registration don
  deprecated for `2026-07-28`, and dem document the recommended replacements and earliest
  removal date.
- **Labeled**: Samples wey still depend on MCP `2025-11-25`, HTTP+SSE,
  initialization handshakes, or protocol sessions remain as legacy
  compatibility examples, instead of dem presenting dem as current implementations.
- **Security guidance**: Dem update the standalone security guides make dem use
  authorization for each request and clear application state handles instead of
  protocol session IDs wey dem don remove. Client ID Metadata Documents na now the
  registration path wey dem prefer, while dem document DCR as compatibility-only.
- **Supporting material**: Dem update the study guide, contributor checklist,
  Publora case study, and APIM case study. The APIM walkthrough now dey recommend
  im current Streamable HTTP `/mcp` endpoint instead of the one wey dem don deprecate `/sse`.
- **Canonical links**: Dem replace retired and draft specification URLs for English
  source Markdown with versioned `2026-07-28` links, while dem keep clear
  links to legacy versions where one sample still dey pinned to older tools.
- **Stable filenames**: Dem rename the final specification guide and two security
  guides to remove release-candidate and year suffixes, then dem update all English
  hyperlinks make dem point to their stable paths.
- **New authorization sample**: Dem add one tested
  [TypeScript MCP `2026-07-28` resource server](./02-Security/samples/cimd-dcr-auth/README.md)
  wey compare preferred Client ID Metadata Documents with deprecated Dynamic
  Client Registration fallback. The sample get RFC 9728 discovery, JWKS
  validation, scopes for each tool, twelve tests, and one Auth0 setup walkthrough.
- **Translation scope**: Dem edit only English source files; generated
  translations and translated images remain unchanged because na automatic translation dey handle dem.

## July 29th, 2026

### New Module 08 Companion: Reliability Sidecars and Safe Retries

Dem add one vendor-neutral companion lesson for MCP tools wey dey cause real-world
effects, aligned with the final `2026-07-28` specification.

- **New**: The [reliability sidecar companion lesson][reliability-sidecar]
  dey use one support-ticket story, two Mermaid diagrams, and one retry decision
  flow to explain stable operation keys, atomic duplicate admission,
  reconciliation, evidence, and the Tasks extension boundary.
- **New**: One Python and SQLite failure-injection exercise wey use standard-library tools
  dey use separate operation and ticket stores to show say response fit lost
  after external effect don commit. Six deterministic tests cover naive
  duplication, guarded restart recovery, payload conflicts, cached results,
  active claims, and concurrent duplicate admission.
- **Updated**: Module 08 don link the companion lesson, identify the
  final `2026-07-28` stateless request model, distinguish OpenTelemetry
  observability from the deprecated MCP logging feature, and limit im
  general retry example to read-only operations.
- **Optional**: The lesson connect im portable concepts to one tagged community
  implementation without making the hosted service or network call part of
  the exercise.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## July 2nd, 2026

### New Lesson: The 2026-07-28 MCP Specification Release Candidate

Dem add coverage of the upcoming `2026-07-28` MCP specification release candidate (wey dem announce on May 21, 2026; dem schedule the final release for July 28, 2026), based on summary from the [official announcement blog post](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). The curriculum baseline still be **MCP Specification 2025-11-25** until the new version come out, so dem present this as guidance for wetin dey come, no be rewrite of existing lessons.

- **New**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — one full lesson wey cover the stateless protocol core (removal of the `initialize` handshake and `Mcp-Session-Id`), the new `Mcp-Method`/`Mcp-Name` routing headers, `ttlMs`/`cacheScope` caching metadata, W3C Trace Context inside `_meta`, the formal Extensions framework (MCP Apps and the new Tasks extension), six SEPs wey harden authorization, and deprecation of Roots/Sampling/Logging, plus the move to full JSON Schema 2020-12 for tool schemas.
- **Updated** am with forward-looking callouts wey link to the new lesson:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): note about protocol version, plus Sampling/Roots/Logging/Tasks sections, and "What's next"
  - [02-Security/README.md](./02-Security/README.md): callout about hardening authorization
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): callout about stateless transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): callout about Sampling deprecation
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): callout about Logging deprecation and Tasks extension
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): callout about stateless/session-routing
  - [README.md](./README.md): "Looking ahead" note for the specification section and one new `1.1` entry for the curriculum module table
  - [study_guide.md](./study_guide.md): forward-looking bullet for the Core Concepts overview and one dated addendum note
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): callout about the `mcp-session-id` transport map before the stateless request model
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): module overview callout about Root Contexts/Sampling deprecations and the Tasks extension
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): callout about hardening authorization

## June 24th, 2026

### New Lesson: Using MCP in Copilot app

- [Tooling section](./12-tooling/README.md) Dem add tooling section.
- [MCP in Copilot app](./12-tooling/01-copilot-app/README.md)

## June 16, 2026

### MCP Specification Alignment & Sample Validation

Dem check the curriculum against the current **MCP Specification 2025-11-25** and the latest official SDKs, then dem correct the remaining old specification references and confirm say the core samples still dey build and run.

#### Specification Version Corrections (2025-06-18 / 2025-03-26 → 2025-11-25)

Dem update English content anywhere wey e still claim say older spec revision na the *current/latest* standard, and dem change the links make dem point to the canonical `modelcontextprotocol.io` spec paths:
- **05-AdvancedTopics/mcp-security/README.md**: Dem update the "Current Standard" banner, introduction, heading for core security principles, heading for mandatory requirements, Microsoft Entra ID section, References & Resources links, and closing security notice (8 references) go 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Dem update the Additional Resources spec link and the "Current Standard" banner to 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Dem replace the old `2025-03-26` security-and-trust link with the current 2025-11-25 security best practices page
- **03-GettingStarted/14-sampling/README.md**: Dem update the official sampling docs link to 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Dem update the present-tense reference to "current MCP specification" and the Additional Resources spec link to 2025-11-25 (Dem leave historical notes about SSE deprecation as dem be for accuracy)

#### Sample Validation Against Current SDKs

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` resolve `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` pass without any type errors — the existing `McpServer`/`StdioServerTransport` APIs still valid
- **Python (03-GettingStarted/01-first-server/solution/python)**: Dem validate am inside one isolated `.venv` wey get `mcp[cli]` (1.27.2); `py_compile` pass and `FastMCP.list_tools()` return the `add` correctly `subtract` tools
- Confirm say all sample `@modelcontextprotocol/sdk` version ranges (`>=1.26.0` / `^1.26.0` / `^1.27.0`) resolve cleanly to the current `1.29.0` without any breaking API changes

#### Dependency Pin Alignment (closing version gaps)

Dem bump outdated SDK pins so every sample dey follow the current MCP release, according to the repo-wide convention:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Dem bump `@modelcontextprotocol/sdk` from `^1.8.0` → `>=1.26.0` and update the old `"updated for MCP 2025-06-18"` package description to `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** and **lab4/code/github_mcp_server/pyproject.toml**: Dem bump the exact pin `mcp==1.23.0` → `mcp>=1.26.0`; regenerate both `uv.lock` files (`uv lock`) make the lockfiles resolve to the current `mcp 1.27.2` and remain in sync with the manifests

#### Curriculum Gap Analysis — Latest Spec Feature Coverage

Dem verify say the curriculum already cover all primitives wey dem introduce/and expand for MCP 2025-11-25, so no content gaps remain:
- **Sampling**: Lesson 03-GettingStarted/14-sampling plus 05-AdvancedTopics/mcp-sampling
- **Elicitation (including URL mode)**: Dem document am for 01-CoreConcepts and 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dem document am for 00-Introduction, 01-CoreConcepts, and 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimental, long-running operations)**: Dem document am for 01-CoreConcepts and 05-AdvancedTopics/mcp-protocol-features
- **Tool Annotations** (`readOnlyHint` / `destructiveHint`): Dem document am for 01-CoreConcepts and 05-AdvancedTopics/mcp-protocol-features

### Security Hardening & Dependency Vulnerability Remediation

Dem do full security check across every dependency manifest and the sample source code, then fix all reported npm advisories and one finding for code level. After dem fix am, `npm audit` reports **0 vulnerabilities** for every directory wey dem audit.

#### npm Dependency Vulnerabilities (transitive) — Dem fix

Dem audit all 15 committed `package-lock.json` files. The vulnerabilities dey only inside transitive dependencies wey the MCP Inspector dev tool, OpenAI client, and MCP SDK bring in; dem don resolve all of dem now without breaking the samples:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** and **lab3/code/weather_mcp/inspector**: We don upgrade `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), wey clear the bundled `ajv`, `brace-expansion`, `diff`, `path-to-regexp` and `ws` advisories. We add an npm `overrides` entry wey force the patched `shell-quote@1.8.4` to remove the remaining critical advisory wey `concurrently`; we generate both lockfiles again (now no vulnerability dey)
- **03-GettingStarted/samples/typescript**: `npm audit fix` update the transitive dependency `qs` (moderate vulnerability) to one wey get patch
- **03-GettingStarted/samples/javascript**: `npm audit fix` update the transitive dependency `hono` (moderate vulnerability) to one wey get patch
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` update the transitive dependency `form-data` (high vulnerability) to one wey get patch
- **03-GettingStarted/11-simple-auth/solution/typescript**: Generate the missing `package-lock.json` so the project fit dey reproducible and easy to audit (no vulnerability)

#### Security Fix for Code (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Comot `shell=True` from the `open_in_vscode` tool. The old `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` fit make shell metacharacters for folder path run as `cmd.exe` (command-injection risk). E now dey start the resolved `Code.exe` directly, with the folder as argument — no shell — so e still work the same way and safe

#### Python Dependency Audit

- Check every Python requirements set with `pip-audit`. `05-AdvancedTopics` and `03-GettingStarted/samples/python` report say **no known vulnerability dey** (their `mcp` / `httpx` / `pydantic` / `python-dotenv` ranges resolve to patched releases wey dey current)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` flag the transitive dependency **`werkzeug` 3.1.1** wey get three `safe_join` Windows device-name DoS advisories — `CVE-2025-66221`, `CVE-2026-21860`, and `CVE-2026-27199` (all don get fix for 3.1.6). We add security pin wey clear `werkzeug>=3.1.6` so e go resolve to the patched release; we verify say the constraint resolve well with the `chainlit` / `mcp` / `semantic-kernel` stack

### Product Name Rebranding

We update all curriculum content to match the way Microsoft don rebrand the product:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: We update the Discord community link
- **AGENTS.md**: We update the Discord server reference
- **README.md**: We update technology ecosystem references
- **study_guide.md**: We update case study references
- **05-AdvancedTopics/README.md**: We update Module 5.13 title and description
- **05-AdvancedTopics/mcp-integration/README.md**: We update section heading and description
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Full module title and content update
- **05-AdvancedTopics/mcp-security-entra/README.md**: We update cross-reference link
- **07-LessonsfromEarlyAdoption/README.md**: We update case study references
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: We update Section 9 heading, badges, and capabilities
- **08-BestPractices/README.md**: We update the Discord community link
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: We update the Discord channel reference
- **09-CaseStudy/docs-mcp/solution/python/README.md**: We update model deployment reference
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: We update AI Services table
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: We update resource references

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: We update main curriculum references
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: We update module title, overview, and all module headings
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: We update title, learning objectives, setup instructions, and resources
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: We update title, learning objectives, MCP hosts table, and cross-references
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: We update title, badges, prerequisites, and resources
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: We update Agent Builder references and feedback link
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: We update prerequisites and extension references

---

## April 11, 2026

### New Lesson, Documentation Fixes, and Dependency Updates

#### New Curriculum Content Added

**Module 05 - Advanced Topics**
- **Lesson 5.17: Adversarial Multi-Agent Reasoning with MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): New full guide wey cover adversarial debate pattern for multi-agent systems
  - Mermaid architecture diagram: two agents → shared MCP server → debate transcript → judge → verdict
  - Shared MCP tool server (`web_search` + `run_python`) wey dem implement for Python and TypeScript
  - Opposing system prompts (FOR / AGAINST / Judge) wey get clear tool-use requirements
  - Debate orchestrator for Python, TypeScript, and C# wey dey manage rounds and route arguments
  - MCP `ClientSession` wiring wey connect the orchestrator to real tool calls
  - Use-case table (hallucination detection, threat modeling, API design review, factual verification, tech selection)
  - Security considerations: sandboxed execution, tool-call validation, rate limiting, audit logging
  - Structured exercise with three practical scenarios (code review, architecture decision, content moderation)

#### Documentation Fixes

**Module 03 - Getting Started**
- **05-stdio-server/README.md**: Fix incomplete TypeScript stdio server example — add missing transport instantiation (`new StdioServerTransport()`) and `server.connect(transport)` call make am match the Python and .NET examples for the same section
- **14-sampling/README.md**: Fix typo — correct `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Curriculum Updates

**Main README.md**
- Add entry 5.17 (Adversarial Multi-Agent Reasoning with MCP) to the curriculum table, with direct link go the new lesson

**05-AdvancedTopics/README.md**
- Add Lesson 5.17 row to the lessons table

**study_guide.md**
- Add Adversarial Multi-Agent Reasoning topic to the mind-map and written description of Advanced Topics

#### Code and Security Fixes

**Module 05 - Adversarial Agents (`mcp-adversarial-agents`)**
- **Security fix — command injection**: Replace `execSync` shell interpolation with `execFile` + `promisify` inside the TypeScript `run_python` tool, wey remove the command injection risk (Now, we dey pass LLM-controlled code as literal argv element without shell involvement)
- **MCP tool loop wiring**: Update the Python debate orchestrator make e use `AsyncAnthropic` client (instead of blocking sync `Anthropic`), pass live `ClientSession` directly to each agent turn, fetch tool definitions with `session.list_tools()` each turn, and dispatch `tool_use` blocks with `session.call_tool()` inside a loop until the model return final text response

#### Dependency Updates

- Upgrade `hono` to 4.12.12 across plenty packages (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Upgrade `@hono/node-server` from 1.19.11 to 1.19.13 for TypeScript packages
- Upgrade `cryptography` from 46.0.5 to 46.0.7 for Python packages (10-StreamliningAIWorkflows labs 3 and 4)
- Upgrade `lodash` from 4.17.23 to 4.18.1 for 10-StreamliningAIWorkflows inspector

#### Translations

- Sync translations for over 48 languages with the latest source changes (i18n update)

---

## February 5, 2026

### Repository-Wide Validation and Navigation Improvements

#### New Curriculum Content Added

**Module 03 - Getting Started**
- **12-mcp-hosts/README.md**: New full guide on how to set up MCP hosts
  - Configuration examples for Claude Desktop, VS Code, Cursor, Cline, and Windsurf
  - JSON configuration templates for all major hosts
  - Table wey compare transport types (stdio, SSE/HTTP, WebSocket)
  - Troubleshooting common connection issues
  - Security best practices for host configuration

- **13-mcp-inspector/README.md**: New guide for debugging with MCP Inspector
  - Installation methods (npx, npm global, from source)
  - Connect to servers with stdio and HTTP/SSE
  - Test tools, resources, and prompts workflows
  - VS Code integration with MCP Inspector
  - Common debugging scenarios with solutions

**Module 04 - Practical Implementation**
- **pagination/README.md**: New guide for pagination implementation
  - Cursor-based pagination patterns for Python, TypeScript, and Java
  - Client-side pagination handling
  - Cursor design strategies (opaque vs. structured)
  - Performance optimization recommendations

**Module 05 - Advanced Topics**
- **mcp-protocol-features/README.md**: New deep dive into protocol features
  - How to implement progress notifications
  - Request cancellation patterns
  - Resource templates with URI patterns
  - Server lifecycle management
  - Logging level control
  - Error handling patterns with JSON-RPC codes

#### Navigation Fixes (We update over 24 files)

**Main Module READMEs**
 Now e get links to both the first lesson AND the next module

**02-Security Sub-files**
- All 5 extra security documents now get "What's Next" navigation:

**09-CaseStudy Files**
- All case study files now get navigation in the correct order:

**10-StreamliningAI Labs**
Add What's Next section to Module 10 overview and Module 11

#### Code and Content Fixes

**SDK and Dependency Updates**
Fix empty openai version, set am to `^4.95.0`
Update SDK from `^1.8.0` to `>=1.26.0`
Update mcp version pins to `>=1.26.0`

**Code Fixes**
Fix invalid model `gpt-4o-mini` to `gpt-4.1-mini`

**Content Fixes**
Fix broken link `READMEmd` → `README.md`, fix curriculum heading `Module 1-3` → `Module 0-3`, fix path wey case dey matter
Remove corrupted duplicate Case Study 5 content

**Beginner Guidance Improvements**
Add correct introduction, learning objectives, and prerequisites for beginners

#### Curriculum Updates

**Main README.md**
- Add entries 3.12 (MCP Hosts), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Protocol Features) to the curriculum table

**Module READMEs**
Add lessons 12 and 13 to the lesson list
Add Practical Guides section with pagination link
Add lessons 5.15 (Custom Transport) and 5.16 (Protocol Features)

**study_guide.md**
- Update mindmap with all new topics: MCP Hosts Setup, MCP Inspector, Pagination Strategies, Protocol Features Deep Dive

## Jan 28, 2026

### MCP Specification 2025-11-25 Compliance Review

#### Core Concepts Enhancement (01-CoreConcepts/)
- **New Client Primitive - Roots**: Add complete documentation on Roots client primitive, wey allow servers understand filesystem boundaries and access permissions
- **Tool Annotations**: Add documentation on tool behavior annotations (`readOnlyHint`, `destructiveHint`) so e go help make better decisions when running tools
- **Tool Calling in Sampling**: Update Sampling documentation make e include `tools` and `toolChoice` parameters for model-driven tool invocation during sampling requests
- **URL Mode Elicitation**: Add documentation on URL-based elicitation for server-initiated external web interactions
- **Tasks (Experimental)**: Don add new section wey dey explain experimental Tasks feature for durable execution wrappers and how to collect result later
- **Icons Support**: Don note say tools, resources, resource templates, and prompts fit get icons as extra metadata now

#### Documentation Updates
- **README.md**: Don add MCP Specification 2025-11-25 version reference and explanation of versioning wey dey use date
- **study_guide.md**: Don update curriculum map make e include Tasks and Tool Annotations for Core Concepts section; don update document timestamp

#### Specification Compliance Verification
- **Protocol Version**: Don check say all documentation references dey point to current MCP Specification 2025-11-25
- **Architecture Alignment**: Don confirm the two-layer architecture (Data Layer + Transport Layer) documentation accuracy
- **Primitives Documentation**: Don validate server primitives (Resources, Prompts, Tools) and client primitives (Sampling, Elicitation, Logging, Roots)
- **Transport Mechanisms**: Don check say STDIO and Streamable HTTP transport documentation correct
- **Security Guidance**: Don confirm say e align with current MCP Security Best Practices documentation

#### Key MCP 2025-11-25 Features Documented
- **OpenID Connect Discovery**: How to discover auth server through OIDC
- **OAuth Client ID Metadata Documents**: Recommended way to register client
- **JSON Schema 2020-12**: Default dialect for MCP schema definitions
- **SDK Tiering System**: Formalized requirements for SDK feature support and maintenance
- **Governance Structure**: Don formalize Working Groups and Interest Groups for MCP governance

### Big Update to Security Documentation (02-Security/)

#### MCP Security Summit Workshop (Sherpa) Integration
- **New Hands-On Training Resource**: Don add full integration with the [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) throughout all security documentation
- **Expedition Route Coverage**: Don document the complete camp-to-camp journey from Base Camp reach Summit
- **OWASP Alignment**: All security guidance dey map to risks for OWASP MCP Azure Security Guide now

#### OWASP MCP Top 10 Integration
- **New Section**: Don add table of OWASP MCP Top 10 Security Risks and Azure mitigations to main Security README
- **Risk-Based Documentation**: Don update mcp-security-controls-2025.md with OWASP MCP risk references for each security domain
- **Reference Architecture**: Don link to OWASP MCP Azure Security Guide reference architecture and implementation patterns

#### Security Files Wey Dem Update
- **README.md**: Don add Sherpa Workshop overview, expedition route table, OWASP MCP Top 10 risks summary, and hands-on training section
- **mcp-security-controls-2025.md**: Don update header to February 2026, add OWASP risk references (MCP01-MCP08), and fix spec version mismatch
- **mcp-security-best-practices-2025.md**: Don add Sherpa and OWASP resources section, and update timestamp
- **mcp-best-practices.md**: Don add hands-on training section with Sherpa and OWASP links
- **azure-content-safety-implementation.md**: Don add OWASP MCP06 reference, Sherpa Camp 3 alignment, and extra resources section

#### New Resource Links Wey Dem Add
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Individual OWASP MCP risk pages (MCP01-MCP10)

### Align MCP Specification 2025-11-25 Across the Whole Curriculum

#### Module 03 - Getting Started
- **SDK Documentation**: Don add Go SDK to official SDK list; update all SDK references to align with MCP Specification 2025-11-25
- **Transport Clarification**: Don update STDIO and HTTP Streaming transport descriptions with clear spec references

#### Module 04 - Practical Implementation
- **SDK Updates**: Don add Go SDK; update SDK list with specification version reference
- **Authorization Spec**: Don update MCP Authorization specification link to current 2025-11-25 version

#### Module 05 - Advanced Topics
- **New Features**: Don add note about new features for MCP Specification 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Security Resources**: Don add OWASP MCP Top 10 and Sherpa workshop links to extra references

#### Module 06 - Community Contributions
- **SDK List**: Don add Swift and Rust SDKs; update specification link to 2025-11-25
- **Spec Reference**: Don update MCP Specification link make e go straight to specification URL

#### Module 07 - Lessons from Early Adoption
- **Resource Updates**: Don add MCP Specification 2025-11-25 link and OWASP MCP Top 10 to extra resources

#### Module 08 - Best Practices
- **Spec Version**: Don update MCP Specification reference to 2025-11-25
- **Security Resources**: Don add OWASP MCP Top 10 and Sherpa workshop to extra references

#### Module 10 - Streamlining AI Workflows
- **Badge Update**: Don change MCP version badge from SDK version (1.9.3) to specification version (2025-11-25)
- **Resource Links**: Don update MCP Specification link; add OWASP MCP Top 10

#### Module 11 - MCP Server Hands-On Labs
- **Spec Reference**: Don update MCP Specification link to 2025-11-25 version
- **Security Resources**: Don add OWASP MCP Top 10 to official resources

## December 18, 2025

### Security Documentation Update - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - Specification Version Update
- **Protocol Version Update**: Don update am make e reference the latest MCP Specification 2025-11-25 (wey dem release November 25, 2025)
  - Don update all specification version references from 2025-06-18 to 2025-11-25
  - Don update document date references from August 18, 2025 to December 18, 2025
  - Don confirm say all specification URLs dey point to current documentation
- **Content Validation**: Full check of security best practices against the latest standards
  - **Microsoft Security Solutions**: Don check current terms and links for Prompt Shields (wey dem bin call "Jailbreak risk detection" before), Azure Content Safety, Microsoft Entra ID, and Azure Key Vault
  - **OAuth 2.1 Security**: Don confirm say e align with the latest OAuth security best practices
  - **OWASP Standards**: Don validate say references to OWASP Top 10 for LLMs still current
  - **Azure Services**: Don check all Microsoft Azure documentation links and best practices
- **Standards Alignment**: Don confirm say all security standards wey dem reference dey current
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - OAuth 2.1 Security Best Practices
  - Azure security and compliance frameworks
- **Implementation Resources**: Don check all implementation guide links and resources
  - Azure API Management authentication patterns
  - Microsoft Entra ID integration guides
  - Azure Key Vault secrets management
  - DevSecOps pipelines and monitoring solutions

### Documentation Quality Assurance
- **Specification Compliance**: Don make sure say all compulsory MCP security requirements (MUST/MUST NOT) dey align with the latest specification
- **Resource Currency**: Don check all external links to Microsoft documentation, security standards, and implementation guides
- **Best Practices Coverage**: Don confirm say authentication, authorization, AI-specific threats, supply chain security, and enterprise patterns dey fully covered

## October 6, 2025

### Getting Started Section Expansion – Advanced Server Usage & Simple Authentication

#### Advanced Server Usage (03-GettingStarted/10-advanced)
- **New Chapter Added**: Don add full guide for advanced MCP server usage, wey cover both regular and low-level server architectures.
  - **Regular vs. Low-Level Server**: Detailed comparison and code examples for both methods in Python and TypeScript.
  - **Handler-Based Design**: Explanation of handler-based tool/resource/and prompt management for server implementations wey fit scale and change easily.
  - **Practical Patterns**: Real-life situations wey low-level server patterns dey useful for advanced features and architecture.

#### Simple Authentication (03-GettingStarted/11-simple-auth)
- **New Chapter Added**: Step-by-step guide to implement simple authentication for MCP servers.
  - **Auth Concepts**: Clear explanation of authentication vs. authorization, and how to handle credentials.
  - **Basic Auth Implementation**: Authentication patterns wey use middleware in Python (Starlette) and TypeScript (Express), with code samples.
  - **Moving On to Advanced Security**: Guidance on how to start with simple auth then move to OAuth 2.1 and RBAC, with references to advanced security modules.

These additions give practical, hands-on guidance for building MCP server implementations wey strong, secure, and flexible, and connect basic ideas with advanced production patterns.

## September 29, 2025

### MCP Server Database Integration Labs - Full Hands-On Learning Path

#### 11-MCPServerHandsOnLabs - New Complete Database Integration Curriculum
- **Complete 13-Lab Learning Path**: Don add full hands-on curriculum for building production-ready MCP servers wey integrate PostgreSQL database
  - **Real-World Implementation**: Zava Retail analytics use case wey show enterprise-grade patterns
  - **Structured Learning Progression**:
    - **Labs 00-03: Foundations** - Introduction, Core Architecture, Security & Multi-Tenancy, Environment Setup
    - **Labs 04-06: Building the MCP Server** - Database Design & Schema, MCP Server Implementation, Tool Development  
    - **Labs 07-09: Advanced Features** - Semantic Search Integration, Testing & Debugging, VS Code Integration
    - **Labs 10-12: Production & Best Practices** - Deployment Strategies, Monitoring & Observability, Best Practices & Optimization
  - **Enterprise Technologies**: FastMCP framework, PostgreSQL with pgvector, Azure OpenAI embeddings, Azure Container Apps, Application Insights
  - **Advanced Features**: Row Level Security (RLS), semantic search, multi-tenant data access, vector embeddings, real-time monitoring

#### Make Terminology Standard - Change Module to Lab
- **Full Documentation Update**: Don update all README files inside 11-MCPServerHandsOnLabs systematically to use "Lab" instead of "Module"
  - **Section Headers**: Don change "What This Module Covers" to "What This Lab Covers" for all 13 labs
  - **Content Description**: Don change "This module provides..." to "This lab provides..." throughout the documentation
  - **Learning Objectives**: Don change "By the end of this module..." to "By the end of this lab..." 
  - **Navigation Links**: Don change all "Module XX:" references to "Lab XX:" for cross-references and navigation
  - **Completion Tracking**: Don change "After completing this module..." to "After completing this lab..."
  - **Keep Technical References**: Don keep Python module references inside configuration files (for example, `"module": "mcp_server.main"`)

#### Study Guide Improvement (study_guide.md)
- **Visual Curriculum Map**: Don add new "11. Database Integration Labs" section with clear diagram of the full lab structure
- **Repository Structure**: Don expand from ten to eleven main sections and add detailed description of 11-MCPServerHandsOnLabs
- **Learning Path Guidance**: Don improve navigation instructions to cover sections 00-11
- **Technology Coverage**: Don add details about FastMCP, PostgreSQL, and Azure services integration
- **Learning Outcomes**: Don put more emphasis on production-ready server development, database integration patterns, and enterprise security

#### Improve Main README Structure
- **Lab-Based Terminology**: Don update main README.md inside 11-MCPServerHandsOnLabs make e use "Lab" structure consistently
- **Learning Path Organization**: Clear progression from basic concepts, pass advanced implementation, reach production deployment
- **Real-World Focus**: Emphasis on practical, hands-on learning with enterprise-grade patterns and technologies

### Improve Documentation Quality and Consistency
- **Hands-On Learning Emphasis**: Don strengthen the practical, lab-based approach throughout the documentation
- **Enterprise Patterns Focus**: Don highlight production-ready implementations and enterprise security matters
- **Technology Integration**: Full coverage of modern Azure services and AI integration patterns
- **Learning Progression**: Clear, structured path from basic concepts to production deployment

## September 26, 2025

### Improve Case Studies - GitHub MCP Registry Integration

#### Case Studies (09-CaseStudy/) - Focus on Ecosystem Development
- **README.md**: Big expansion with full GitHub MCP Registry case study
  - **GitHub MCP Registry Case Study**: New full case study wey examine how GitHub launch MCP Registry for September 2025
    - **Problem Analysis**: Detailed examination of challenges wey fragmented MCP server discovery and deployment dey cause
    - **Solution Architecture**: GitHub centralized registry approach with one-click VS Code installation
    - **Business Impact**: Measurable improvement for developer onboarding and productivity
    - **Strategic Value**: Focus on modular agent deployment and how different tools fit work together
    - **Ecosystem Development**: Position am as foundational platform for agentic integration
  - **Better Case Study Structure**: Don update all seven case studies with consistent formatting and full descriptions
    - Azure AI Travel Agents: More focus on multi-agent orchestration
    - Azure DevOps Integration: Focus on workflow automation
    - Real-Time Documentation Retrieval: Python console client implementation
    - Interactive Study Plan Generator: Chainlit conversational web app
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Complete Conclusion**: Conclusion section wey dem rewrite to highlight seven case studies across different MCP implementation dimensions
    - Enterprise Integration, Multi-Agent Orchestration, Developer Productivity
    - Ecosystem Development, Educational Applications categorization
    - Better insight into architecture patterns, implementation strategies, and best practices
    - Emphasis say MCP na mature protocol wey ready for production

#### Study Guide Updates (study_guide.md)
- **Visual Curriculum Map**: Update mindmap make e include GitHub MCP Registry for Case Studies section
- **Case Studies Description**: Improve am from general descriptions to detailed breakdown of seven complete case studies
- **Repository Structure**: Update section 10 make e show the complete case study coverage and specific implementation details
- **Changelog Integration**: Add September 26, 2025 entry to document GitHub MCP Registry addition and case study improvements
- **Date Updates**: Update footer timestamp to show the latest revision (September 26, 2025)

### Documentation Quality Improvements
- **Consistency Enhancement**: Make case study formatting and structure consistent across all seven examples
- **Comprehensive Coverage**: Case studies don cover enterprise, developer productivity, and ecosystem development scenarios
- **Strategic Positioning**: Put more focus on MCP as foundational platform for deploying agentic systems
- **Resource Integration**: Update additional resources make dem include GitHub MCP Registry link

## September 15, 2025

### Expansion of Advanced Topics - Custom Transports & Context Engineering

#### MCP Custom Transports (05-AdvancedTopics/mcp-transport/) - New Advanced Implementation Guide
- **README.md**: Complete implementation guide for custom MCP transport mechanisms
  - **Azure Event Grid Transport**: Complete serverless, event-driven transport implementation
    - C#, TypeScript, and Python examples wey integrate with Azure Functions
    - Event-driven architecture patterns for scalable MCP solutions
    - Webhook receivers and push-based message handling
  - **Azure Event Hubs Transport**: High-throughput streaming transport implementation
    - Real-time streaming capabilities for situations wey need low latency
    - Partitioning strategies and checkpoint management
    - Message batching and performance optimization
  - **Enterprise Integration Patterns**: Architecture examples wey ready for production
    - Distributed MCP processing across plenty Azure Functions
    - Hybrid transport architectures wey combine different transport types
    - Message durability, reliability, and error handling strategies
  - **Security & Monitoring**: Azure Key Vault integration and observability patterns
    - Managed identity authentication and least privilege access
    - Application Insights telemetry and performance monitoring
    - Circuit breakers and fault tolerance patterns
  - **Testing Frameworks**: Complete testing strategies for custom transports
    - Unit testing with test doubles and mocking frameworks
    - Integration testing with Azure Test Containers
    - Things to consider for performance and load testing

#### Context Engineering (05-AdvancedTopics/mcp-contextengineering/) - New AI Field
- **README.md**: Complete exploration of context engineering as a field wey dey emerge
  - **Core Principles**: Complete context sharing, awareness of action decisions, and context window management
  - **MCP Protocol Alignment**: How MCP design dey address context engineering challenges
    - Context window limits and progressive loading strategies
    - Relevance determination and dynamic context retrieval
    - Multi-modal context handling and security considerations
  - **Implementation Approaches**: Single-threaded vs. multi-agent architectures
    - Context chunking and prioritization techniques
    - Progressive context loading and compression strategies
    - Layered context approaches and retrieval optimization
  - **Measurement Framework**: New metrics for evaluating context effectiveness
    - Things to consider for input efficiency, performance, quality, and user experience
    - Experimental approaches to context optimization
    - Failure analysis and improvement methodologies

#### Curriculum Navigation Updates (README.md)
- **Better Module Structure**: Update curriculum table make e include new advanced topics
  - Add Context Engineering (5.14) and Custom Transport (5.15) entries
  - Formatting and navigation links wey consistent across all modules
  - Update descriptions make dem show the current content scope

### Directory Structure Improvements
- **Naming Standardization**: Rename "mcp transport" to "mcp-transport" to make the name consistent with other advanced topic folders
- **Content Organization**: All 05-AdvancedTopics folders dey follow the same naming pattern now (mcp-[topic])

### Documentation Quality Enhancements
- **MCP Specification Alignment**: All new content dey refer to the current MCP Specification 2025-06-18
- **Multi-Language Examples**: Complete code examples in C#, TypeScript, and Python
- **Enterprise Focus**: Production-ready patterns and Azure cloud integration throughout
- **Visual Documentation**: Mermaid diagrams to show architecture and flow

## August 18, 2025

### Complete Documentation Update - MCP 2025-06-18 Standards

#### MCP Security Best Practices (02-Security/) - Complete Modernization
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Complete rewrite wey align with MCP Specification 2025-06-18
  - **Mandatory Requirements**: Add clear MUST/MUST NOT requirements from the official specification, with clear visual indicators
  - **12 Core Security Practices**: Restructure am from a list of 15 items into complete security areas
    - Token Security & Authentication with external identity provider integration
    - Session Management & Transport Security with cryptographic requirements
    - AI-Specific Threat Protection with Microsoft Prompt Shields integration
    - Access Control & Permissions with principle of least privilege
    - Content Safety & Monitoring with Azure Content Safety integration
    - Supply Chain Security with complete component verification
    - OAuth Security & Confused Deputy Prevention with PKCE implementation
    - Incident Response & Recovery with automated capabilities
    - Compliance & Governance with regulatory alignment
    - Advanced Security Controls with zero trust architecture
    - Microsoft Security Ecosystem Integration with complete solutions
    - Continuous Security Evolution with adaptive practices
  - **Microsoft Security Solutions**: Better integration guidance for Prompt Shields, Azure Content Safety, Entra ID, and GitHub Advanced Security
  - **Implementation Resources**: Complete resource links wey dem arrange by Official MCP Documentation, Microsoft Security Solutions, Security Standards, and Implementation Guides

#### Advanced Security Controls (02-Security/) - Enterprise Implementation
- **MCP-SECURITY-CONTROLS-2025.md**: Complete overhaul with enterprise-grade security framework
  - **9 Complete Security Areas**: Expand am from basic controls to detailed enterprise framework
    - Advanced Authentication & Authorization with Microsoft Entra ID integration
    - Token Security & Anti-Passthrough Controls with complete validation
    - Session Security Controls with hijacking prevention
    - AI-Specific Security Controls to prevent prompt injection and tool poisoning
    - Confused Deputy Attack Prevention with OAuth proxy security
    - Tool Execution Security with sandboxing and isolation
    - Supply Chain Security Controls with dependency verification
    - Monitoring & Detection Controls with SIEM integration
    - Incident Response & Recovery with automated capabilities
  - **Implementation Examples**: Add detailed YAML configuration blocks and code examples
  - **Microsoft Solutions Integration**: Complete coverage of Azure security services, GitHub Advanced Security, and enterprise identity management

#### Advanced Topics Security (05-AdvancedTopics/mcp-security/) - Implementation Wey Ready for Production
- **README.md**: Complete rewrite for enterprise security implementation
  - **Current Specification Alignment**: Update am to MCP Specification 2025-06-18 with mandatory security requirements
  - **Better Authentication**: Microsoft Entra ID integration with complete .NET and Java Spring Security examples
  - **AI Security Integration**: Microsoft Prompt Shields and Azure Content Safety implementation with detailed Python examples
  - **Advanced Threat Mitigation**: Complete implementation examples for
    - Confused Deputy Attack Prevention with PKCE and user consent validation
    - Token Passthrough Prevention with audience validation and secure token management
    - Session Hijacking Prevention with cryptographic binding and behavioral analysis
  - **Enterprise Security Integration**: Azure Application Insights monitoring, threat detection pipelines, and supply chain security
  - **Implementation Checklist**: Clear difference between mandatory and recommended security controls, plus benefits of Microsoft security ecosystem

### Documentation Quality & Standards Alignment
- **Specification References**: Update all references to the current MCP Specification 2025-06-18
- **Microsoft Security Ecosystem**: Better integration guidance across all security documentation
- **Practical Implementation**: Add detailed code examples in .NET, Java, and Python with enterprise patterns
- **Resource Organization**: Complete categorization of official documentation, security standards, and implementation guides
- **Visual Indicators**: Clear marking of mandatory requirements and recommended practices


#### Core Concepts (01-CoreConcepts/) - Complete Modernization
- **Protocol Version Update**: Update am to refer to current MCP Specification 2025-06-18 with date-based versioning (YYYY-MM-DD format)
- **Architecture Refinement**: Better descriptions of Hosts, Clients, and Servers to reflect current MCP architecture patterns
  - Hosts don get clear definition as AI applications wey dey coordinate multiple MCP client connections
  - Clients na protocol connectors wey dey maintain one-to-one server relationships
  - Servers don improve to cover local and remote deployment situations
- **Primitive Restructuring**: Complete overhaul of server and client primitives
  - Server Primitives: Resources (data sources), Prompts (templates), Tools (executable functions) with detailed explanations and examples
  - Client Primitives: Sampling (LLM completions), Elicitation (user input), Logging (debugging/monitoring)
  - Update am with current discovery (`*/list`), retrieval (`*/get`), and execution (`*/call`) method patterns
- **Protocol Architecture**: Introduce two-layer architecture model
  - Data Layer: JSON-RPC 2.0 foundation with lifecycle management and primitives
  - Transport Layer: STDIO (local) and Streamable HTTP with SSE (remote) transport mechanisms
- **Security Framework**: Complete security principles wey include clear user consent, data privacy protection, tool execution safety, and transport layer security
- **Communication Patterns**: Update protocol messages to show initialization, discovery, execution, and notification flows
- **Code Examples**: Refresh multi-language examples (.NET, Java, Python, JavaScript) to reflect current MCP SDK patterns

#### Security (02-Security/) - Complete Security Overhaul  
- **Standards Alignment**: Full alignment with MCP Specification 2025-06-18 security requirements
- **Authentication Evolution**: Document the move from custom OAuth servers to delegation to external identity providers (Microsoft Entra ID)
- **AI-Specific Threat Analysis**: More complete coverage of modern AI attack vectors
  - Detailed prompt injection attack situations with real-world examples
  - How tool poisoning works and "rug pull" attack patterns
  - Context window poisoning and model confusion attacks
- **Microsoft AI Security Solutions**: Complete coverage of Microsoft security ecosystem
  - AI Prompt Shields with advanced detection, spotlighting, and delimiter techniques
  - Azure Content Safety integration patterns
  - GitHub Advanced Security for supply chain protection
- **Advanced Threat Mitigation**: Detailed security controls for
  - Session hijacking with MCP-specific attack situations and cryptographic session ID requirements
  - Confused deputy problems in MCP proxy situations with clear consent requirements
  - Token passthrough vulnerabilities with mandatory validation controls
- **Supply Chain Security**: More coverage of AI supply chain, including foundation models, embeddings services, context providers, and third-party APIs
- **Foundation Security**: Better integration with enterprise security patterns, including zero trust architecture and Microsoft security ecosystem
- **Resource Organization**: Complete resource links wey dem arrange by type (Official Docs, Standards, Research, Microsoft Solutions, Implementation Guides)

### Documentation Quality Improvements
- **Structured Learning Objectives**: Better learning objectives with specific outcomes wey person fit act on 
- **Cross-References**: Add links between related security and core concept topics
- **Current Information**: Update all date references and specification links to current standards
- **Implementation Guidance**: Add specific implementation guidelines wey person fit act on across both sections

## July 16, 2025

### README and Navigation Improvements
- Redesign the curriculum navigation for README.md completely
- Replace `<details>` tags with table-based format wey people fit access more easily
- Create alternative layout options inside new "alternative_layouts" folder
- Add card-based, tabbed-style, and accordion-style navigation examples
- Update repository structure section to include all the latest files
- Improve "How to Use This Curriculum" section with clear recommendations
- Update MCP specification links to point to the correct URLs
- Add Context Engineering section (5.14) to the curriculum structure

### Study Guide Updates
- Revise the study guide completely to match the current repository structure
- Add new sections for MCP Clients and Tools, and Popular MCP Servers
- Update the Visual Curriculum Map to show all topics correctly
- Improve Advanced Topics descriptions to cover all specialized areas
- Update Case Studies section to show the actual examples
- Add this complete changelog

### Community Contributions (06-CommunityContributions/)
- Add detailed information about MCP servers for image generation
- Add complete section about how to use Claude in VSCode
- Add setup and usage instructions for Cline terminal client
- Update MCP client section to include all popular client options
- Improve contribution examples with more accurate code samples

### Advanced Topics (05-AdvancedTopics/)
- Arrange all specialized topic folders with consistent names
- Add context engineering materials and examples
- Add Foundry agent integration documentation
- Improve Entra ID security integration documentation

## June 11, 2025

### First Creation
- Dem release di first version of di MCP for Beginners curriculum
- Dem create basic structure for all 10 main sections
- Dem add Visual Curriculum Map make navigation easy
- Dem add first sample projects for different programming languages

### How to Start (03-GettingStarted/)
- Dem create examples for di first server implementation
- Dem add guide for client development
- Dem include instructions for LLM client integration
- Dem add documentation for VS Code integration
- Dem set up Server-Sent Events (SSE) server examples

### Main Concepts (01-CoreConcepts/)
- Dem add detailed explanation of client-server architecture
- Dem create documentation about important protocol components
- Dem document messaging patterns for MCP

## May 23, 2025

### Repository Structure
- Dem start di repository wit basic folder structure
- Dem create README files for each main section
- Dem set up translation infrastructure
- Dem add image assets and diagrams

### Documentation
- Dem create first README.md wit overview of di curriculum
- Dem put CODE_OF_CONDUCT.md and SECURITY.md
- Dem set up SUPPORT.md wit guide on how to get help
- Dem create first structure for di study guide

## April 15, 2025

### Planning and Framework
- First planning for di MCP for Beginners curriculum
- Dem define learning objectives and di people wey di curriculum target
- Dem outline di curriculum structure of 10 sections
- Dem develop conceptual framework for examples and case studies
- Dem create first prototype examples for important concepts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->