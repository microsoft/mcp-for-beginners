<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP report for how dem fix curriculum gaps

## Verdict and wetin e cover

**Status update for December 3, 2026, based on `main` for
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** The migration PRs we describe below
(#1277 reach #1302) and the beginner-journey PRs (#1318 reach #1332) don
merge enter `main`; no other PR dey open when dem check this status. First-party
examples target MCP `2026-07-28`, with native offline execution evidence for the
scopes we list below. This one **no be security clearance or certification for every
SDK, deployment, external integration, or documentation snippet**.

The first audit start for `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. The
combined source-validation revision na
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dem record evidence below for each module
against those revisions before dem merge, and e **na history**; the current
hosted evidence dey for [CI, update coverage and
reproduction](#ci-update-coverage-and-reproduction). This report replace the
claims about migration status wey dey inside the dated [historical audit](AUDIT_REPORT.md); e
no change the original results for that audit.

Modules **00 reach 12** get coverage. Dem no edit or count generated `translations/` and
`translated_images/` as first-party programs.
Raw authenticated security exports, the full alert register, source security
evidence, and detailed command logs dey inside restricted session artifacts, no be for
this public repository.

## Official baseline

Dem check official release/specification sources on December 2-3, 2026. The
full specification release history no get any newer stable revision or
newer RC. The older `2026-07-28-RC` no be the final revision.

| Component                            | Target wey dem observe                                          | Official evidence                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Specification][spec], [release][spec-release], [changelog][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| TypeScript SDK                       | Modular client/server/core `2.4.0`; Node adapter `2.1.2` | [Release][typescript-release]                                                              |
| Legacy monolithic TypeScript package | `@modelcontextprotocol/sdk` release `1.32.2`             | [Release][legacy-typescript-release]; e no be monolithic SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | E no apply                                           | No Go source or `go.mod` dey inside scope                                                  |
| MCP Inspector                        | Official source release `2.17.0`                         | [Release][inspector-release]; dem run the source, dem no install npm artifact successfully |
| Security / authorization             | Revision `2026-07-28`                                    | [Security guidance][security-spec], [authorization][authorization-spec]                    |

Dem test these toolchains: Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, and Rust `1.100.1`.
These na **versions wey dem test**, no be proof say every minimum runtime wey dem declare
go work. Dem isolate tools and environments; dem no change global runtimes, credentials,
security settings, or certificate validation.

## Historical security-alert snapshot and wetin apply locally

> **Historical snapshot, no be current alert status.** Dem collect everything for this section
> on December 3, 2026, from about 02:00 reach 02:32 UTC, before the
> migration PRs merge. Dem never check the current alert state again for this
> report, and we no dey claim anything about am here. The merged changes no prove say any
> GitHub alert don close. An authorized maintainer suppose check the Security
> tab and run the paginated queries again (see [remaining work for operator
> to do](#documentation-and-remaining-operator-work)).

The final paginated API collection on **December 3, 2026, around 02:00
UTC**, at first return the same **185 record IDs** wey the original
collection return. Dem collect all pages. Important, the endpoint wey dem query with
`state=open` get **one record wey don already mark fixed on October 23**. One
separate repeat query confirm this difference. When dem count the real record
states, dem get **184 open alerts**, no be 185. Dem keep the historical export
without quietly deleting the fixed record. One final query for **02:32 UTC**
return **182 open records plus that record wey don already fix**. Direct individual
API reads confirm say the other two critical records wey stale for the baseline don become fixed
for 02:28 UTC. We no attribute any closure to the migration PRs, because dem still never
merge at that time.

| Severity  | Open before | Open for final check | Newly outside original range locally | Baseline-stale fixed during audit | Still inside original range locally |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critical  |           21 |         19 |                                   19 |                                 2 |                               0 |
| High      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Medium    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Low       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

These na **counts of alert instances**, no be unique advisories or confirmed exploit
paths. Dem compare each advisory range with the original
and committed integration lockfiles:

- **75** instances still get packages outside their original ranges.
- **98** instances get packages wey no dey inside regenerated dependency trees.
- **9** instances concern bundled dependency manifests wey dem remove as obsolete.
- **Two records wey first dey open** don already clear for the baseline, and GitHub
  mark dem fixed during the snapshot.
- **One extra fixed record** don already clear for the baseline too.

No dey mean say dem test am: dem record evidence for replacement programs
separately. Local range comparison no be fresh scan of all advisories, alert
dismissal, or GitHub closure. Push-banner counts match the real
open states, no be the unfiltered number of rows wey return.

| Source or setting                  | Wetin dem observe (for snapshot)                   | Wetin remain to do                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Open Dependabot / dismissed        | `182` / `0`; e return one extra fixed record | Run the paginated query again and check the states now wey the PRs don merge                  |
| Open code-scanning alerts          | `0`                                          | No conclude say scanner configuration complete just because the list empty                            |
| Repository advisories              | `0`                                          | E no prove say no undisclosed defects dey                                               |
| Secret-scanning alerts             | **UNVERIFIED**, HTTP `404`                   | Administrator need tell whether access no dey available or scanning dey disabled                  |
| Open PRs wey Dependabot open       | `0`                                          | Dem prepare the remediation PRs by hand; dem no be bot PRs                                   |
| CodeQL default-setup configuration | **UNVERIFIED**, HTTP `403`                   | Administrator need check the settings wey dey take effect                                             |
| Security updates / alerts settings | **UNVERIFIED**, HTTP `404`                   | Dem no change any settings                                                                  |
| Private reporting                  | API return `enabled: false`                | Follow [SECURITY.md](SECURITY.md) and MSRC; no enable another option without approval |

The private **185-row Alert Register** keep all 182 records wey dey open for
the snapshot, plus the three baseline-stale records wey don fix. E get source/ID,
GHSA/CVE, CVSS, package/ecosystem, manifest and baseline lines, sample, affected
range, first patched version, dependency relationship, bot-PR status, age in UTC,
baseline/current versions, GitHub state, fix group, and disposition. If API
data no dey, dem clearly mark am **UNVERIFIED**. Dem no credit these three baseline-stale entries to the changes, and dem no dismiss dem. We no credit any
live closure to
this work.

### Dependency-remediation groups

Dem merge all eight PRs below enter `main` on December 3, 2026.

| Scope                     | Original instances wey dem newly address | Security PR     | Current migration |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, including Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

The full migration for Module 04 (#1301) replace the small legacy dependency
update (#1282); dem merge both. The instance counts na the original-range
reconciliation wey dem record for the snapshot above, dem no be current alert count.

## Migration and native execution tracker

All PRs for this table don merge enter `main` (December 3, 2026). Dem record local
evidence for each PR source before merge, no be on `main`; the later
hosted run on `main` dey under [CI, update coverage and
reproduction](#ci-update-coverage-and-reproduction). **PASS** mean say the named
local check pass on the source wey dem record. Provider mocks test SDK
integration, but dem no prove say live provider access dey. No add shared suites and overlapping
native/Inspector checks together like say dem na separate application
counts.

| Module | Action and evidence                                                                                                                                                                                                                   | Merged PR       | Clear boundary                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Corrected host/client/model roles, discovery, MRTR, federation and data-control claims; four local references and scoped Markdown lint pass                                                                                           | [#1293][pr1293] | Dem review three diagram sources, but dem no render dem                                                                                  |
| 01     | Remove fake/old four-language APIs; C#/Java compile, Python/JS load/syntax pass; 36 bounded real-wire exchanges; final JSON schema checks                                                                                | [#1302][pr1302] | Dem test inline examples one by one; dem no certify full upstream conformance                                                    |
| 02     | Current OAuth/security lessons and protected official-SDK sample; clean npm install/build, 21 tests, separate protected Inspector list/two calls                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/cloud integration and final advisory refresh remain unverified                                          |
| 03     | All 14 npm roots restore; 13 builds plus JS syntax, six focused suites and 14 central protocol checks; seven .NET builds/shared smoke; six Java roots/19 tests; six Rust native groups; 46 Python checks                              | [#1289][pr1289] | One Python child-startup timeout happen; unchanged full rerun pass; live models/identity/editor/deployment unverified |
| 04     | JS/TS four real protocol tests; Python/pagination five tests and both documented clients; .NET standalone and Aspire-managed HTTP smoke; Java three tests and clean verify; eight Inspector operations                                | [#1301][pr1301] | Completion data na simulation; cloud deployment and final npm-audit refresh remain unverified                              |
| 05     | Replace old backchannels with clear current flows, calls wey provider own and executable examples; 31 Python checks, four Java tests, notebook offline checks and five Inspector operations                                      | [#1285][pr1285] | Live Azure/Foundry/search/brokers/quality and NVD scan unverified                                                             |
| 06     | Replace invented standard-library/contribution APIs with bounded real CSV server; six tests, documented client and Inspector list/filter call pass                                                                                   | [#1296][pr1296] | No URL/file access; publishing and other platforms unverified                                                                 |
| 07     | Replace unsupported APIs/statistics/compliance claims wit three synthetic, source-grounded scenarios; nine tests, client and Inspector list/decimal-loss call pass                                                                  | [#1298][pr1298] | No clinical validity or live EHR/finance/provider claim; external server revision support no verify                          |
| 08     | Replace incomplete pseudocode wit current document lookup and client workflow; seven new tests, six retained SQLite-sidecar tests and Inspector list/lookup call pass                                                               | [#1297][pr1297] | Sidecar na ordinary Python helper, e no be MCP endpoint                                                                     |
| 09     | Remove Chainlit/Semantic Kernel `mcp<2` blocker; current local stdio/HTTP default and bounded study-plan CLI; 11 unittest checks, compilation and documented commands pass                                                           | [#1286][pr1286] | Public Learn endpoint reject modern discovery; optional explicit legacy interoperability dey separate                        |
| 10     | Join current SDK labs together and remove obsolete bundled Inspector trees; 17 tests for hash-locked pip and frozen uv environments; real listeners, Chromium, temporary Git and captured editor launch; CLI and actual Inspector GUI proof | [#1290][pr1290] | Live inference, authenticated Toolkit/Copilot UI, external clone and actual editor GUI no verify                             |
| 11     | Add one canonical database/RAG app for the 13 lessons; 39 tests pass, one live-database skip; actual-discovery regression and Inspector tool checks                                                                                 | [#1283][pr1283] | Live PostgreSQL/RLS, identity, embeddings, deployment and load no verify                                                     |
| 12     | Correct tooling setup and compatibility/security boundaries; local and external destinations pass; existing calculator and raw modern checks pass                                                                                   | [#1288][pr1288] | Current app UI/OAuth/cloud steps no run                                                                                 |

The limited current inventory add to the original 77 candidate roots
wit newly introduced shared suites and replacement examples. E record
declared dependencies separately from tested runtimes and observed wire
behavior. Documentary lessons, aggregate roots, notebooks, helpers, clients, and
removed launch bundles no report as servers wey dey run independently.
Current SDK declarations and lockfiles remain for reproducibility against
the native evidence wey dem record, no be permanent compatibility guarantees. The
old constraint for Module 09 default `mcp<2` don remove. No retained declaration
block fix for the original alert ranges; that conclusion no replace
blocked fresh advisory scans. The private pin-decision inventory
separate actual SDK declarations from broad-search hits on project names or
properties.

## Protocol and security-guidance changes

| Requirement             | Wetin dem implement or test                                                                                                             | Limit                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Stateless core          | Real discovery; request `_meta`, server identity, complete results; no legacy handshake/session header for tested modern paths        | E no be complete upstream SDK conformance suite                                                            |
| Transport               | Native stdio and Streamable HTTP clients/servers; modern HTTP routing/result checks                                                  | Production proxy, browser, deployment and origin policies need validation wey match the environment              |
| MRTR                    | Actual client-owned input resolution/provider integration, typed responses and protected state for applicable samples                 | Integrity no mean say na single-use consumption or effect idempotency; exact authorized replay fit repeat an effect |
| Discovery evidence      | Python clients explicitly send discovery, validate `DiscoverResult`, then use am                                                   | Forced-mode `discover()` alone fit return synthetic cached data and no be wire proof                       |
| Result/cache behavior   | Raw checks cover `resultType`, cache fields, server identity, deterministic listing and invalid/missing inputs for named suites       | Inspector normalization no be evidence for every raw field                                                 |
| Pagination              | Immutable catalog of 12 resources, pages of four items, cursor validation, readable entries and stale/invalid cursor errors                  | No claim say production multi-writer snapshot semantics dey work                                                      |
| Deprecated features     | Sampling/Roots/Logging differences, current replacements, subscriptions wey person choose/progress and Tasks-extension labeling                | No claim say every optional extension don deploy or test                                            |
| OAuth and authorization | Responsibilities of resource-server versus client/provider, audience/issuer/scope checks, no token passthrough, CIMD/PKCE/SSRF guidance | Interactive issuer integration and production multi-tenant controls no verify                              |
| Trust and side effects  | Caller-bound authorization, bounded inputs, least privilege, untrusted tool content and reconciliation guidance                      | No general claim say handles, annotations or content filters enforce authorization                         |

A search for stale patterns in tracked source produce **19** matches, wey dem classify instead of
removing anyhow: four valid C# stdio-builder calls, six assertions wey
session headers no dey, one embedded MRTR sampling-method assertion, one RSA
key-generator initialization, and seven uses/of the SDK class inside tests. These no prove legacy wire behavior. Historical comparisons, `ClientSession`
explicit external compatibility modes, CLI aliases, and explanations for
deprecated features still get clear labels on purpose.
A focused independent static review of changed production trust boundaries

report
say e find **no new high-confidence source vulnerability inside the scope wey dem review
. E no be baseline-wide, runtime, dependency, deployment, or formal**. security assessment. Limited evidence still get SDK edge-case limitations; dem no
publish any sensitive finding as public advisory.
Scanner evidence and gaps

## Check

| Current evidence                           | Qualification                                                                                                              | Original GitHub alert ranges                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| All 185 original IDs reconcile with the Dec 3 snapshot: 182 open and three baseline-stale fixed; 182 don clear locally    | Na historical state, no be current alert status, new-advisory coverage or live closure wey this work deserve credit for       | npm audits         |
| Several audits for specific scopes pass; many final refreshes return HTTP                      | ; dem keep direct endpoint TLS failures on record `429`UNVERIFIED            | **where e fail; earlier security-only graphs no be audit results for modern migration** NuGet             |
| Twelve project scans report no known vulnerabilities for the compiled-owner checks                           | This no prove security for every application                                           | Cargo                                                                        |
| Six native audits pass after remediation; informational maintenance warnings remain                           | Advisory matches and GitHub alert-instance counts na different measurements                                       | Java dependency-check                                     |
| NVD database           | API access no complete/UNVERIFIED                                                                                            | **no be clean scan**, Python                                                                             |
| Earlier native audit evidence remain; new pinned environments restore and pass                          | Dependency consistency no be vulnerability scanning; earlier results no certify every final environment `pip check`                                  | Inspector optional source build |
| Module 10's explicit overrides: root, web and launcher audits return zero; separate CLI subproject refresh fail | TLS `429`/Source release, npm publication, CLI, GUI and whole-tree audit na separate claims | CodeQL                           |
| Module 03 PR checks pass five language analyses; the                          | run at [`main` pass all six `5fea3b7`][main-codeql] add Actions (Observed runs no prove repository-wide configuration; default-setup settings dey)   | UNVERIFIED **Secrets**       |
| Final redacted working-tree scan find one unchanged, expired lab JWT; no confirmed live credential; API no accessible                         | This no be live credential-validity or complete history scan; no rotation or history rewrite         | Inspector CLI checks use official source commit                      |

. Dem establish version
`2069a1a4d8c777360621f4c90c04017012bd5fae`execution from that source. npm publication parity remain unavailable. `2.17.0` Module 10 document narrow, reproducible optional-tool overrides and separate
GUI proof; those results no certify the untouched CLI tree wey dem use elsewhere.
CI, update coverage and reproduction
PR

## add path-filtered native validation, manifest discovery,

[shared-suite dependency edges, and Dependabot coverage. Dem don merge am into #1281][pr1281] Current hosted evidence on
At
`main`.

### commit `main`

, wey include all `main` migration and beginner-journey PRs: `5fea3b7f8d0919dd089a52c916daa0c89d44602c`The
Sample validation run

- push event; [workflow][main-ci] (definition [succeed: 29 out of 29 jobs
  pass](.github/workflows/samples-ci.yml)) **These include the selection job plus
  28 native execution units**. 6 Cargo, 8 Maven, 3 npm, 2 NuGet and 9 pip **. Dem no skip any one.**
  (The)CodeQL run
- pass all [six][main-codeql] analysis jobs: Rust, **Actions, Python, JavaScript** TypeScript, Java
  Kotlin and C/. GitHub report say/the event na#; the effective default-setup configuration still be
  UNVERIFIED `dynamic`see
  **the settings table** (Local rerun for the same commit pass [infrastructure regressions](#historical-security-alert-snapshot-and-local-applicability)).
- the earlier snapshot wey follow record 49 **50** . The full selection report again
  (discover)ecosystem
  directory entries wey cover **71** tracked/manifest and lock files, **99** executable units and
  members wey shared suite cover. **28** The later beginner-journey PRs na mostly documentation, but four of dem **43** 1329 and
  also change notebooks, code or tests, and

PR
(#1323, #1325, #1332 change the sample registry. Those changes happen after the module #1332) tracker's pre-merge evidence; the successful hosted run on
cover dem. #That run no prove live provider access, graphical-tool or
assistive-technology behavior, Windows token-file privacy, or every inline `main` documentation example.
Modules 00, 01 and 12 no get hosted execution unit; their evidence na the
earlier local and inline checks wey dem record above, no be the hosted matrix.
Historical pre-merge evidence
At the earlier integrated source snapshot
original audit candidates still get clear classifications.

### discover

ecosystem (`a76d99d1…`):

- **77** directory entries cover
- **71** tracked manifest/and lock files. **99** native execution units cover themselves and
  shared-suite
- **28** members; nobody silently throw away any of those 71 entries. **43** infrastructure regressions pass, including real Dependabot-YAML
  coverage, standalone-client
- **49** pagination
  helper routing and tracked solution/paths./The regenerated static inventory find
  dependency declarations and
- parsed **72** Python files. Syntax parsing no be program execution.
  The counts use different, clear denominators. Dem no repeat one shared suite **96** for every production project. Workflow no execute all inline Markdown examples;

no represent Module 01's separate four-language evidence as hosted matrix coverage.
Dem maintain exact install
build
test argument arrays for each unit inside

the sample registry/and explain dem in/the runner documentation
[. Missing commands, nonzero](../../.github/samples.json) exits and empty test discovery fail instead of becoming skips.
[The command above create a local selection report; no commit generated logs](.github/scripts/README.md)or authenticated exports. Python syntax compilation no be packaging build,
and selector wey succeed no mean application matrix succeed.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

The
first integration run
fail because Module 04 solution

path wrong and earlier Module 08 [10 manifests missing. Their migrations provide the latter. A second run confirm the solution-path defect. Dem][initial-ci] correct am inside PR
1281, wit regression wey fail before the correction. The/second run pass its other 28 jobs, including Module 08
10 replacements.
The #corrected combined-source run
validate the pre-merge revision/SUCCESS, 29 out of 29 jobs pass
These include the discovery [and infrastructure job plus all][final-ci] 28 native execution units
`a76d99d1…`: **No job dey**. pending, cancelled, failed or skipped when dem read the final result. Documented
test-case skips, like the live-database case, still apply; successful jobs no **prove live integration coverage or every inline documentation example.**. Integration history
Dem prepare the module PRs as native stacks and independent PRs, then merge dem
into
on December 3, 2026. Dem retain the former review order for

### reference:

Native stack
then `main` Native stack
, then

- Module 04's .NET suite use Module 03's helper. **1287**: [#1278][pr1278] Native stack [#1284][pr1284].
- then **1299**: [#1279][pr1279], [#1289][pr1289]The other module PRs dey independent. Root historical-document updates [#1301][pr1301];
  dey inside
- ; this report and the CI infrastructure dey inside **1300**: [#1277][pr1277] Stack base [#1290][pr1290].
- order
  head [#1280][pr1280]dem check queue guards before registration and verify exact
  [#1281][pr1281].

postconditions after. Stack registration no/mean say e/merge/PRs, turn on auto-merge, dismiss alerts, rebase other owners' branches, or change
anything else **by itself** the
PRs, enable auto-merge, dismiss alerts, rebase other owners' branches, or change
settings. Dem merges wey come after dey recorded for PR history.

## Documentation and di operator work wey remain

Di original confirmed say local references wey no dey and destinations wey don retire
na dem repair or remove through di PRs of di modules wey own dem. Dem check replacement links,
dem no guess. Destinations wey access restrict/and wey depend on condition remain
clearly unverified. Evidence from scoped lint no mean say di whole repository clean
from findings: formatting findings wey remain, especially long lines for Modules 01/02/04 and
some advanced material, dey disclosed for di individual PRs. One complete
pre-merge Markdown-link check resolve **818 local references** for **174
documents**. Out of **449 external targets**, **441** respond successfully; eight still remain
unverified because dem deny/conditional responses, network timeouts, or two
GitHub social-navigation pages wey return anonymous HTTP 404. Dem no certify anchors, raw HTML,
runtime URLs and how signed-in UI dey behave. Another local-only
check of di English documents for dis refresh (outside `translations/` and
`translated_images/`) find **1,520 local file references** for **175 documents**
and no target wey truly miss; na code-fence
false positive for `03-GettingStarted/10-advanced/README.md`. E use different
way to count from di historical figures wey dey above, so di two sets no
fit compare, and e no check external links again, wey still **UNVERIFIED**
for di merged state.

Dem need translate every changed English Markdown source again after review. Each
module and beginner-journey PR list its exact source paths; di restricted
final `retranslation-paths.json` get di combined list for di migration PRs. Dis
refresh change `README.md`, `changelog.md` and `REMEDIATION_REPORT.md`.
No edit generated translations by hand. For `main` commit `5fea3b7`, no commit
don touch `translations/` am since December 2, 2026, so translated copies no catch up with
di merged English changes. Na only `samples-ci.yml` dey tracked under
`.github/workflows/`; di translation workflow wey `AGENTS.md` refer to
no dey for dis checkout. Maintainers gats confirm di Co-op
Translator process wey dem dey maintain, no be to assume say e run regeneration.

Di actions wey remain need authorized maintainer or approved environment:

1. Now wey dem don merge di PRs, run all paginated alert exports and fresh
   native advisory scans again, then compare dem with di historical snapshot wey dey above.
   No treat patches wey dem don merge as alerts wey dem don close. Reconcile di three
   records wey stale from di baseline before any dismissal.
2. Confirm secret scanning, push protection, security-update settings and
   CodeQL coverage wey dey effective. Follow MSRC for sensitive reporting.
3. Complete live issuer/PKCE/CIMD, database/RLS, model, cloud/proxy, UI and
   deployment checks with approved resources and credentials. No treat mocks
   or loopback fixtures as dose integrations.
4. Check upstream SDK limitations and blocked scanner evidence, and verify di
   full conformance suite before you claim say e fully conform.
5. Regenerate translations through di process wey dem dey maintain and confirm say e
   run, because di merged English changes never show for dem yet.

**Bottom line:** di migration and beginner-journey changes don merge into
`main`. For `5fea3b7`, di hosted Sample validation (29 of 29 jobs) and CodeQL
(six of six analyses) runs succeed, first-party teaching examples get current
working offline replacements, and gaps wey remain dey documented. Dem never
check Security-tab state again for dis report: di 182 open alerts
for di historical snapshot happen before di merges and no be current count.
Dem never establish full certification for deployment, scanner and protocol **.**.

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
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->