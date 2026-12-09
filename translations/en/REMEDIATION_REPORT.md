<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP curriculum remediation report

## Verdict and scope

**Status refreshed December 3, 2026, against `main` at
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** The migration PRs described below
(#1277 through #1302) and the beginner-journey PRs (#1318 through #1332) are
merged into `main`; no other PRs were open when this status was checked. First-party
examples target MCP `2026-07-28`, with native offline execution evidence for the
scopes below. This is **not a security clearance or a certification of every
SDK, deployment, external integration, or documentation snippet**.

The original audit began at `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. The
combined source-validation revision is
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Per-module evidence below was
recorded against those pre-merge revisions and is **historical**; the current
hosted evidence is in [CI, update coverage and
reproduction](#ci-update-coverage-and-reproduction). This report supersedes the
migration-status claims in the dated [historical audit](AUDIT_REPORT.md); it
does not rewrite that audit's original results.

Modules **00 through 12** are covered. Generated `translations/` and
`translated_images/` were neither edited nor counted as first-party programs.
Raw authenticated security exports, the complete alert register, source security
evidence, and detailed command logs remain in restricted session artifacts, not
this public repository.

## Official baseline

Official release/specification sources were checked on December 2-3, 2026. The
complete specification release history contained no newer stable revision or
newer RC. The older `2026-07-28-RC` is not the final revision.

| Component                            | Observed target                                          | Official evidence                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Specification][spec], [release][spec-release], [changelog][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| TypeScript SDK                       | Modular client/server/core `2.4.0`; Node adapter `2.1.2` | [Release][typescript-release]                                                              |
| Legacy monolithic TypeScript package | `@modelcontextprotocol/sdk` release `1.32.2`             | [Release][legacy-typescript-release]; not a monolithic SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | Not applicable                                           | No tracked Go source or `go.mod` in scope                                                  |
| MCP Inspector                        | Official source release `2.17.0`                         | [Release][inspector-release]; source execution, not a successful npm-artifact installation |
| Security / authorization             | Revision `2026-07-28`                                    | [Security guidance][security-spec], [authorization][authorization-spec]                    |

Tested toolchains were Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, and Rust `1.100.1`.
These are **tested versions**, not evidence that every declared minimum runtime
works. Tools and environments were isolated; no global runtimes, credentials,
security settings, or certificate validation were changed.

## Historical security-alert snapshot and local applicability

> **Historical snapshot, not current alert status.** Everything in this section
> was collected on December 3, 2026, from about 02:00 to 02:32 UTC, before the
> migration PRs merged. The current alert state hasn't been re-queried for this
> report and isn't asserted here. The merged changes don't establish that any
> GitHub alert is closed. An authorized maintainer should inspect the Security
> tab and rerun the paginated queries (see [remaining operator
> work](#documentation-and-remaining-operator-work)).

The final paginated API collection on **December 3, 2026, approximately 02:00
UTC**, initially returned the same **185 record IDs** as the original
collection. All pages were collected. Importantly, the endpoint queried with
`state=open` included **one record already marked fixed on October 23**. An
independent repeated query confirmed this discrepancy. Counting actual record
states gave **184 open alerts**, not 185. The historical export is retained
without silently deleting the fixed record. A final query at **02:32 UTC**
returned **182 open records plus that already-fixed record**. Direct individual
API reads confirmed the other two baseline-stale critical records became fixed
at 02:28 UTC. No closure is attributed to the migration PRs, which were still
unmerged at that time.

| Severity  | Earlier open | Final open | Newly outside original range locally | Baseline-stale fixed during audit | Still in original range locally |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critical  |           21 |         19 |                                   19 |                                 2 |                               0 |
| High      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Medium    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Low       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

These are **alert-instance counts**, not unique advisories or proven exploit
paths. Reconciliation compared each advisory's supplied range with the original
and committed integration lockfiles:

- **75** instances have retained packages outside their original ranges.
- **98** instances have packages absent from regenerated dependency trees.
- **9** instances concern removed obsolete bundled dependency manifests.
- **2 initially open records** were already clear in the baseline and were
  marked fixed by GitHub during the snapshot.
- **1 additional fixed record** was also already clear in the baseline.

Absence is not a test result: replacement-program evidence is recorded
separately. A local range comparison is not a fresh all-advisory scan, an alert
dismissal, or GitHub closure. Push-banner counts agreed with the respective
actual open states, not the unfiltered returned-row counts.

| Source or setting                  | Observed result (snapshot)                   | Remaining action                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot open / dismissed        | `182` / `0`; one extra fixed record returned | Rerun the paginated query and inspect states now that the PRs are merged                  |
| Code-scanning open alerts          | `0`                                          | Do not infer complete scanner configuration from an empty list                            |
| Repository advisories              | `0`                                          | Not proof of absence of undisclosed defects                                               |
| Secret-scanning alerts             | **UNVERIFIED**, HTTP `404`                   | Administrator must distinguish unavailable access from disabled scanning                  |
| Open Dependabot-authored PRs       | `0`                                          | The remediation PRs were manually prepared, not bot PRs                                   |
| CodeQL default-setup configuration | **UNVERIFIED**, HTTP `403`                   | Administrator must inspect effective settings                                             |
| Security updates / alerts settings | **UNVERIFIED**, HTTP `404`                   | No settings were changed                                                                  |
| Private reporting                  | API returned `enabled: false`                | Follow [SECURITY.md](SECURITY.md) and MSRC; do not enable an alternative without approval |

The private **185-row Alert Register** retains all 182 records that were open at
the snapshot and the three baseline-stale fixed records. It includes source/ID,
GHSA/CVE, CVSS, package/ecosystem, manifest and baseline lines, sample, affected
range, first patched version, dependency relationship, bot-PR status, UTC age,
baseline/current versions, GitHub state, fix group, and disposition. Missing API
data is explicitly **UNVERIFIED**. The three baseline-stale entries are not
credited to these changes and were not dismissed. No live closure is credited to
this work.

### Dependency-remediation groups

All eight PRs below were merged into `main` on December 3, 2026.

| Scope                     | Newly addressed original instances | Security PR     | Current migration |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, including Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Module 04's complete migration (#1301) replaces the minimal legacy dependency
update (#1282); both merged. The instance counts are the original-range
reconciliation recorded in the snapshot above and aren't a current alert count.

## Migration and native execution tracker

All PRs in this table are merged into `main` (December 3, 2026). The local
evidence was recorded on each PR's pre-merge source, not on `main`; the later
hosted run on `main` is described under [CI, update coverage and
reproduction](#ci-update-coverage-and-reproduction). **PASS** means the named
local check passed on its recorded source. Provider mocks exercise SDK
integration without proving live provider access. Shared suites and overlapping
native/Inspector checks must not be added together as independent application
counts.

| Module | Action and evidence                                                                                                                                                                                                                   | Merged PR       | Explicit boundary                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Corrected host/client/model roles, discovery, MRTR, federation and data-control claims; four local references and scoped Markdown lint pass                                                                                           | [#1293][pr1293] | Three diagrams source-reviewed, not rendered                                                                                  |
| 01     | Replaced fabricated/obsolete four-language APIs; C#/Java compile, Python/JS load/syntax pass; 36 bounded real-wire exchanges; final JSON schema checks                                                                                | [#1302][pr1302] | Inline examples tested separately; full upstream conformance not certified                                                    |
| 02     | Current OAuth/security lessons and protected official-SDK sample; clean npm install/build, 21 tests, separate protected Inspector list/two calls                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/cloud integration and final advisory refresh remain unverified                                          |
| 03     | All 14 npm roots restore; 13 builds plus JS syntax, six focused suites and 14 central protocol checks; seven .NET builds/shared smoke; six Java roots/19 tests; six Rust native groups; 46 Python checks                              | [#1289][pr1289] | One Python child-startup timeout occurred; unchanged complete rerun passed; live models/identity/editor/deployment unverified |
| 04     | JS/TS four real protocol tests; Python/pagination five tests and both documented clients; .NET standalone and Aspire-managed HTTP smoke; Java three tests and clean verify; eight Inspector operations                                | [#1301][pr1301] | Completion data is explicitly simulated; cloud deployment and final npm-audit refresh unverified                              |
| 05     | Replaced legacy backchannels with explicit current flows, provider-owned calls and executable examples; 31 Python checks, four Java tests, notebook offline checks and five Inspector operations                                      | [#1285][pr1285] | Live Azure/Foundry/search/brokers/quality and NVD scan unverified                                                             |
| 06     | Replaced invented standard-library/contribution APIs with bounded real CSV server; six tests, documented client and Inspector list/filter call pass                                                                                   | [#1296][pr1296] | No URL/file access; publishing and other platforms unverified                                                                 |
| 07     | Replaced unsupported APIs/statistics/compliance claims with three synthetic, source-grounded scenarios; nine tests, client and Inspector list/decimal-loss call pass                                                                  | [#1298][pr1298] | No clinical validity or live EHR/finance/provider claim; external server revision support unverified                          |
| 08     | Replaced incomplete pseudocode with current document lookup and client workflow; seven new tests, six retained SQLite-sidecar tests and Inspector list/lookup call pass                                                               | [#1297][pr1297] | Sidecar is an ordinary Python helper, not an MCP endpoint                                                                     |
| 09     | Removed Chainlit/Semantic Kernel `mcp<2` blocker; current local stdio/HTTP default and bounded study-plan CLI; 11 unittest checks, compilation and documented commands pass                                                           | [#1286][pr1286] | Public Learn endpoint rejected modern discovery; optional explicit legacy interoperability is separate                        |
| 10     | Unified current SDK labs and removed obsolete bundled Inspector trees; 17 tests in hash-locked pip and frozen uv environments; real listeners, Chromium, temporary Git and captured editor launch; CLI and actual Inspector GUI proof | [#1290][pr1290] | Live inference, authenticated Toolkit/Copilot UI, external clone and actual editor GUI unverified                             |
| 11     | Added one canonical database/RAG app for the 13 lessons; 39 tests pass, one live-database skip; actual-discovery regression and Inspector tool checks                                                                                 | [#1283][pr1283] | Live PostgreSQL/RLS, identity, embeddings, deployment and load unverified                                                     |
| 12     | Corrected tooling setup and compatibility/security boundaries; local and external destinations pass; existing calculator and raw modern checks pass                                                                                   | [#1288][pr1288] | Current app UI/OAuth/cloud steps not executed                                                                                 |

The restricted current inventory supplements the original 77 candidate roots
with newly introduced shared suites and replacement examples. It records
declared dependencies separately from tested runtimes and observed wire
behavior. Documentary lessons, aggregate roots, notebooks, helpers, clients, and
removed launch bundles are not reported as independently running servers.
Current SDK declarations and lockfiles are retained for reproducibility against
the recorded native evidence, not as permanent compatibility guarantees. The
Module 09 default's old `mcp<2` constraint was removed. No retained declaration
blocks a fix for the original alert ranges; that conclusion does not substitute
for blocked fresh advisory scans. The private pin-decision inventory
distinguishes actual SDK declarations from broad-search hits on project names or
properties.

## Protocol and security-guidance changes

| Requirement             | Implemented or exercised                                                                                                             | Limit                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Stateless core          | Real discovery; request `_meta`, server identity, complete results; no legacy handshake/session header in tested modern paths        | Not an exhaustive upstream SDK conformance suite                                                            |
| Transport               | Native stdio and Streamable HTTP clients/servers; modern HTTP routing/result checks                                                  | Production proxy, browser, deployment and origin policies need environment-specific validation              |
| MRTR                    | Actual client-owned input resolution/provider integration, typed responses and protected state in applicable samples                 | Integrity is not single-use consumption or effect idempotency; exact authorized replay can repeat an effect |
| Discovery evidence      | Python clients explicitly send discovery, validate `DiscoverResult`, then adopt it                                                   | Forced-mode `discover()` alone can return synthetic cached data and is not wire proof                       |
| Result/cache behavior   | Raw checks cover `resultType`, cache fields, server identity, deterministic listing and invalid/missing inputs in named suites       | Inspector normalization is not evidence for every raw field                                                 |
| Pagination              | Immutable 12-resource catalog, four-item pages, cursor validation, readable entries and stale/invalid cursor errors                  | No claim of production multi-writer snapshot semantics                                                      |
| Deprecated features     | Sampling/Roots/Logging distinctions, current replacements, opt-in subscriptions/progress and Tasks-extension labeling                | No claim that every optional extension was deployed or exercised                                            |
| OAuth and authorization | Resource-server versus client/provider responsibilities, audience/issuer/scope checks, no token passthrough, CIMD/PKCE/SSRF guidance | Interactive issuer integration and production multi-tenant controls unverified                              |
| Trust and side effects  | Caller-bound authorization, bounded inputs, least privilege, untrusted tool content and reconciliation guidance                      | No generic claim that handles, annotations or content filters enforce authorization                         |

A tracked-source stale-pattern search produced **19** matches, classified rather
than blindly removed: four valid C# stdio-builder calls, six assertions that
session headers are absent, one embedded MRTR sampling-method assertion, one RSA
key-generator initialization, and seven uses/tests of the SDK `ClientSession`
class. These do not establish legacy wire behavior. Historical comparisons,
explicit external compatibility modes, CLI aliases, and deprecated-feature
explanations remain intentionally labeled.

A focused independent static review of changed production trust boundaries
reported **no new high-confidence source vulnerabilities in its reviewed
scope**. It was not a baseline-wide, runtime, dependency, deployment, or formal
security assessment. Restricted evidence retains SDK edge-case limitations; no
sensitive finding was published as a public advisory.

## Scanner evidence and gaps

| Check                           | Current evidence                                                                                                              | Qualification                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Original GitHub alert ranges    | All 185 original IDs reconciled at the Dec 3 snapshot: 182 open and three baseline-stale fixed; 182 newly clear locally       | Historical, not current alert state; not new-advisory coverage or live closure credited to this work         |
| npm audits                      | Several scoped audits passed; multiple final refreshes returned HTTP `429`; direct endpoint TLS failures preserved            | **UNVERIFIED** where failed; earlier security-only graphs are not modern-migration audit results             |
| NuGet                           | Twelve project scans reported no known vulnerabilities in the compiled-owner checks                                           | Not proof of all application security                                                                        |
| Cargo                           | Six native audits passed after remediation; informational maintenance warnings retained                                       | Advisory matches and GitHub alert-instance counts are different measures                                     |
| Java dependency-check           | NVD database/API access incomplete                                                                                            | **UNVERIFIED**, not a clean scan                                                                             |
| Python                          | Earlier native audit evidence retained; new pinned environments restore and pass `pip check`                                  | Dependency consistency is not vulnerability scanning; earlier results do not certify every final environment |
| Inspector optional source build | Module 10's explicit overrides: root, web and launcher audits returned zero; separate CLI subproject refresh failed `429`/TLS | Source release, npm publication, CLI, GUI and whole-tree audit are separate claims                           |
| CodeQL                          | Module 03 PR checks passed five language analyses; the [`main` run at `5fea3b7`][main-codeql] passed all six (adds Actions)   | Observed runs aren't proof of repository-wide configuration; default-setup settings are **UNVERIFIED**       |
| Secrets                         | Final redacted working-tree scan found one unchanged, expired lab JWT; no confirmed live credential; API inaccessible         | Not a live credential-validity or complete history scan; no rotation or history rewrite                      |

Inspector CLI checks used official source commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Version `2.17.0` execution was
established from that source. npm publication parity remained unavailable.
Module 10 documents narrow, reproducible optional-tool overrides and separate
GUI proof; those results do not certify the pristine CLI tree used elsewhere.

## CI, update coverage and reproduction

[PR #1281][pr1281] added path-filtered native validation, manifest discovery,
shared-suite dependency edges, and Dependabot coverage. It is merged into
`main`.

### Current hosted evidence on `main`

At `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, which includes all
migration and beginner-journey PRs:

- The [Sample validation run][main-ci] (push event; [workflow
  definition](.github/workflows/samples-ci.yml)) **succeeded: 29 of 29 jobs
  passed**. These comprise the selection job plus **28 native execution units**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet and 9 pip). None was skipped.
- The [CodeQL run][main-codeql] passed all **six** analysis jobs: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin and C#. GitHub reported
  its event as `dynamic`; the effective default-setup configuration remains
  **UNVERIFIED** (see [the settings table](#historical-security-alert-snapshot-and-local-applicability)).
- A local rerun at the same commit passed **50** infrastructure regressions
  (the earlier snapshot below recorded 49). The full selection report again
  discovered **71** ecosystem/directory entries covering **99** tracked
  manifest and lock files, **28** executable units and **43** members covered
  by a shared suite.

The later beginner-journey PRs are mostly documentation, but four of them
(#1323, #1325, #1329 and #1332) also changed notebooks, code or tests, and
PR #1332 changed the sample registry. Those changes postdate the module
tracker's pre-merge evidence; the successful hosted run on `main` covers them.
That run doesn't establish live provider access, graphical-tool or
assistive-technology behavior, Windows token-file privacy, or every inline
documentation example.
Modules 00, 01 and 12 have no hosted execution unit; their evidence is the
earlier local and inline checks recorded above, not the hosted matrix.

### Historical pre-merge evidence

At the earlier integrated source snapshot (`a76d99d1…`):

- **77** original audit candidates retain explicit classifications.
- **71** discovered ecosystem/directory entries cover **99** tracked manifest
  and lock files.
- **28** native execution units cover themselves and **43** shared-suite
  members; none of those 71 entries is silently discarded.
- **49** infrastructure regressions passed, including actual Dependabot-YAML
  coverage, standalone-client/pagination/helper routing and tracked solution
  paths.
- The regenerated static inventory found **72** dependency declarations and
  parsed **96** Python files. Syntax parsing is not program execution.

The counts use different, explicit denominators. A shared suite is not repeated
for each production project. Inline Markdown examples are not all executed by
the workflow; Module 01's separate four-language evidence must not be
represented as hosted matrix coverage.

Exact per-unit install/build/test argument arrays are maintained in
[the sample registry](../../.github/samples.json) and explained in
[the runner documentation](.github/scripts/README.md). Missing commands, nonzero
exits and empty test discovery fail rather than becoming skips.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

The command above creates a local selection report; do not commit generated logs
or authenticated exports. Python syntax compilation is not a packaging build,
and a successful selector is not a successful application matrix.

The [first integration run][initial-ci] failed an incorrect Module 04 solution
path and missing earlier Module 08/10 manifests. The latter were supplied by
their migrations. A second run confirmed the solution-path defect. It was
corrected in PR #1281, with a regression that fails before the correction. The
second run passed its other 28 jobs, including the Module 08/10 replacements.
The [corrected combined-source run][final-ci] validated the pre-merge revision
`a76d99d1…`: **SUCCESS, 29 of 29 jobs passed**. These comprised the discovery
and infrastructure job plus all **28 native execution units**. No job was
pending, cancelled, failed or skipped when the final result was read. Documented
test-case skips, such as the live-database case, still apply; successful jobs do
not establish live integration coverage or every inline documentation example.

### Integration history

The module PRs were prepared as native stacks and independent PRs, then merged
into `main` on December 3, 2026. The former review order is retained for
reference:

- Native stack **1287**: [#1278][pr1278] then [#1284][pr1284].
- Native stack **1299**: [#1279][pr1279], [#1289][pr1289], then [#1301][pr1301];
  Module 04's .NET suite uses Module 03's helper.
- Native stack **1300**: [#1277][pr1277] then [#1290][pr1290].
- The remaining module PRs were independent. Root historical-document updates
  are in [#1280][pr1280]; this report and the CI infrastructure are in
  [#1281][pr1281].

Stack base/order/head/queue guards were checked before registration and exact
postconditions verified afterward. Stack registration did **not** itself merge
PRs, enable auto-merge, dismiss alerts, rebase other owners' branches, or change
settings. The subsequent merges are recorded in the PR history.

## Documentation and remaining operator work

The original confirmed missing local references and retired destinations were
repaired or removed through their owning module PRs. Replacement links were
checked, not guessed. Access-restricted/conditional destinations remain
explicitly unverified. Scoped lint evidence is not a whole-repository clean
claim: retained formatting findings, notably long lines in Modules 01/02/04 and
some advanced material, are disclosed in the individual PRs. A complete
pre-merge Markdown-link pass resolved **818 local references** in **174
documents**. Of **449 external targets**, **441** returned success; eight remain
unverified because of denied/conditional responses, network timeouts, or two
GitHub social-navigation pages returning anonymous HTTP 404. Anchors, raw HTML,
runtime URLs and signed-in UI behavior were not certified. A separate local-only
pass over the English documents at this refresh (outside `translations/` and
`translated_images/`) found **1,520 local file references** in **175 documents**
and no genuinely missing target; its single flagged item is a code-fence
false positive in `03-GettingStarted/10-advanced/README.md`. It used a different
counting method from the historical figures above, so the two sets aren't
comparable, and it did not re-check external links, which remain **UNVERIFIED**
for the merged state.

Every changed English Markdown source requires retranslation after review. Each
module and beginner-journey PR lists its exact source paths; the restricted
final `retranslation-paths.json` provides the union for the migration PRs. This
refresh also changes `README.md`, `changelog.md` and `REMEDIATION_REPORT.md`.
Do not hand-edit generated translations. At `main` commit `5fea3b7`, no commit
has touched `translations/` since December 2, 2026, so translated copies lag
the merged English changes. Only `samples-ci.yml` is tracked under
`.github/workflows/`; the translation workflow that `AGENTS.md` references
isn't present in this checkout. Maintainers must confirm the maintained
Co-op Translator process rather than assume regeneration ran.

Remaining actions require an authorized maintainer or approved environment:

1. Now that the PRs are merged, rerun all paginated alert exports and fresh
   native advisory scans, and compare them with the historical snapshot above.
   Don't treat merged patches as closed alerts. Reconcile the three
   baseline-stale records before any dismissal.
2. Confirm secret scanning, push protection, security-update settings and
   effective CodeQL coverage. Follow MSRC for sensitive reporting.
3. Complete live issuer/PKCE/CIMD, database/RLS, model, cloud/proxy, UI and
   deployment checks with approved resources and credentials. Do not treat mocks
   or loopback fixtures as those integrations.
4. Inspect upstream SDK limitations and blocked scanner evidence, and verify the
   complete conformance suite before making a full-conformance claim.
5. Regenerate translations through the maintained process and confirm that it
   ran, because the merged English changes aren't yet reflected.

**Bottom line:** the migration and beginner-journey changes are merged into
`main`. At `5fea3b7`, the hosted Sample validation (29 of 29 jobs) and CodeQL
(six of six analyses) runs succeeded, first-party teaching examples have current
working offline replacements, and remaining gaps are recorded. The current
Security-tab state hasn't been re-queried for this report: the 182 open alerts
in the historical snapshot predate the merges and aren't a current count.
Complete deployment, scanner and protocol certification is **not established**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->