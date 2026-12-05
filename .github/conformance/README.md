# Upstream MCP conformance gate

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This folder runs the official
[MCP conformance suite](https://github.com/modelcontextprotocol/conformance)
in CI ([`conformance.yml`](../workflows/conformance.yml)) at a pinned version,
against a Python SDK client and three servers:

1. **Canonical:** the lesson 3.17 Python stateless server,
   [`03-GettingStarted/17-stateless-core/solution/python/server.py`](../../03-GettingStarted/17-stateless-core/solution/python/server.py),
   unchanged, through [`canonical_adapter.py`](canonical_adapter.py). It must
   pass, apart from the per-check known failures in
   [`canonical-expected-failures.yml`](canonical-expected-failures.yml). Any
   other failure, and any listed check that starts passing, fails the job.
2. **Fixture:** [`fixture_server.py`](fixture_server.py), a small
   `mcp==2.3.0` `MCPServer` with the tools, resources and prompts that the
   upstream scenarios call. It must pass every required scenario with no
   baseline.
3. **Negative:** [`broken_server.py`](broken_server.py), the fixture with a
   deliberate protocol-version bug. It must fail on exactly three named
   checks. If it passes, or fails on anything else, the job fails.

It closes the curriculum gap "no pinned upstream conformance suite run in
sample CI". It does not replace the repository's own tenant, failure, retry
and transcript tests, such as
[`17-stateless-core/test_protocol.py`](../../03-GettingStarted/17-stateless-core/test_protocol.py)
and
[`18-multi-round-trip/test_protocol.py`](../../03-GettingStarted/18-multi-round-trip/test_protocol.py).
Those keep running in the samples workflow.

The separate **Client conformance** job runs all 32 frozen required client
scenarios with [`client.py`](client.py), without a failure baseline. A negative
client omits mandatory request metadata; the job requires the exact upstream
failure rather than treating any crash as proof that the gate works.

## Pinned suite

- **Package:**
  [`@modelcontextprotocol/conformance`](https://www.npmjs.com/package/@modelcontextprotocol/conformance)
- **Version:** `0.2.0-alpha.12` (npm dist-tag `alpha`, published
  2026-10-01)
- **Revision:**
  [`c37eec888e1c6ff140af79987a40008548b7cc5f`](https://github.com/modelcontextprotocol/conformance/commit/c37eec888e1c6ff140af79987a40008548b7cc5f)
  ("chore: bump version to 0.2.0-alpha.12 (#503)"). The repository has no
  git tag for this version.
- **npm shasum:** `d6f5776dabbb55e76e58d964536fa399c266fbc2`
- **npm integrity:**
  `sha512-eXtZFgmtZiU5SsvXty+RGXGnyIqEVm3GLU/HZmg1wMjtKOocPZZgD9HQKd30oJhio5UB0wFJmsc6r8u48Q+EYA==`.
  CI compares this value with `npm view` before it runs anything.
- **Requirement set:** `--requirements 2026-07-28`, the frozen required
  server and client scenarios for this revision.
- **License:** `package.json` declares MIT. The repository `LICENSE`
  describes a move from MIT to Apache-2.0 for new contributions, and GitHub
  reports `NOASSERTION`. CI only runs the tool with `npx`; nothing from it is
  vendored here.

Why a prerelease: the npm `latest` tag (`0.1.16`) predates MCP 2026-07-28 and
has no 2026-07-28 requirement set. The `0.2.0` alpha line is the one that
tests the target revision; the MCP Python SDK v2.3.0 CI itself pins
`0.2.0-alpha.11`.

The version string lives in one place,
[`run_conformance.py`](run_conformance.py) (`CONFORMANCE_PACKAGE`). The
workflow repeats it in its `env` block for visibility and fails if the two
disagree.

## Required scenarios

This command lists the 37 required server scenarios:

```bash
npx --yes @modelcontextprotocol/conformance@0.2.0-alpha.12 \
  list --server --requirements 2026-07-28
```

[`required-server-scenarios.txt`](required-server-scenarios.txt) holds the
same list, and the runner stops with a setup error if the pinned package ever
reports a different one.

The [client requirement list](required-client-scenarios.txt) separately pins
32 scenarios: tool calls, metadata, standard/custom headers, MRTR request
state, safe schema handling and 25 OAuth cases. The runner verifies both
lists against the installed package, rejects missing or empty results, and
preserves nested names such as `auth/iss-wrong-issuer`.

```bash
npx --yes @modelcontextprotocol/conformance@0.2.0-alpha.12 \
  list --client --requirements 2026-07-28
```

### Stateless core (SEP-2575)

Covers `server/discover`, the `_meta` protocol version, version errors and
HTTP 400, header mismatch, capability checks and `subscriptions/listen`.
Related lessons:
[3.17 Stateless core](../../03-GettingStarted/17-stateless-core/README.md)
and [3.19 Subscriptions](../../03-GettingStarted/19-subscriptions/README.md).

- `server-stateless`

### Multi round-trip requests (SEP-2322)

Covers `resultType`, `inputRequests` and `requestState`. Related lesson:
[3.18 Multi round-trip](../../03-GettingStarted/18-multi-round-trip/README.md).

- `input-required-result-basic-elicitation`
- `input-required-result-basic-sampling`
- `input-required-result-basic-list-roots`
- `input-required-result-request-state`
- `input-required-result-multiple-input-requests`
- `input-required-result-multi-round`
- `input-required-result-missing-input-response`
- `input-required-result-non-tool-request`
- `input-required-result-result-type`
- `input-required-result-unsupported-methods`
- `input-required-result-tampered-state`
- `input-required-result-capability-check`
- `input-required-result-ignore-extra-params`
- `input-required-result-validate-input`

### Tools, resources, prompts and completion

Includes Invalid Params (`-32602`) for a missing resource (SEP-2164).
Related lesson:
[3.1 First server](../../03-GettingStarted/01-first-server/README.md).

- Tools: `tools-list`, `tools-call-simple-text`, `tools-call-image`,
  `tools-call-audio`, `tools-call-embedded-resource`,
  `tools-call-mixed-content`, `tools-call-error`, `tools-call-with-progress`
- Resources: `resources-list`, `resources-read-text`,
  `resources-read-binary`, `resources-templates-read`,
  `sep-2164-resource-not-found`
- Prompts and completion: `prompts-list`, `prompts-get-simple`,
  `prompts-get-with-args`, `prompts-get-embedded-resource`,
  `prompts-get-with-image`, `completion-complete`

### Caching and transport

- `caching`: caching hints. Related lesson:
  [3.17 Stateless core](../../03-GettingStarted/17-stateless-core/README.md).
- `server-sse-multiple-streams` and `dns-rebinding-protection`: Streamable
  HTTP and DNS rebinding protection. Related lesson:
  [3.6 HTTP streaming](../../03-GettingStarted/06-http-streaming/README.md).

### Not scored

The suite also runs scenarios that are **not scored** for 2026-07-28: the
`tasks-*` extension scenarios, `json-schema-2020-12`,
`http-custom-header-server-validation` and `http-header-validation`. Their
results are in the artifacts and printed as informational, but they never
change the verdict. Tasks is an extension, not core 2026-07-28.

## What the runs showed locally

Local runs used portable Node.js 26.14.0, Python 3.13.14 and `mcp==2.3.0` on
Windows. CI uses Python 3.13.17 on `ubuntu-24.04`.

### Canonical server: lesson 3.17

The suite cannot send the lesson's local teaching credential, so
`canonical_adapter.py` imports the lesson module unchanged, runs its
`serve_http` (gateway, both replicas, shared store and `LocalBoundary`) and
puts a loopback forwarder in front. The forwarder adds
`Authorization: Bearer local-alice` only when a request has none, forwards
every other header (including `Host`, `Origin` and `MCP-Protocol-Version`)
and streams replies back unchanged.

The December 5 repair reduces the earlier **34** known failures to **29**.
The earlier baseline remains in Git history; this result supersedes its
stream-buffering, missing-identity, and loopback-Origin findings.
Scenarios that pass with no baseline entry: `tools-list`,
`tools-call-simple-text`, `tools-call-error`, `server-sse-multiple-streams`,
`resources-list`, `sep-2164-resource-not-found`, `prompts-list`, `caching`,
`input-required-result-unsupported-methods` and
`input-required-result-ignore-extra-params`. In `server-stateless`, 26 checks
pass, including `_meta` validation, `server/discover`, the unsupported-version
error and HTTP 400, header mismatch, 404 for removed methods and the error
response id.

**Repaired:** the gateway now forwards response chunks immediately, with an
unbounded read timeout only for `subscriptions/listen`. Acknowledgement,
subscription-ID and filter checks pass. Giving each replica an explicit
version fixes its recommended `_meta["io.modelcontextprotocol/serverInfo"]`.
[`test_canonical.py`](test_canonical.py) exercises the real gateway with a
listen stream and a separate tool-list call, and keeps credential denial.
The old baseline correctly failed with four stale entries before removal.

**Loopback Origin policy:** the 3.17 HTTP samples accept `http` Origins whose
host is exactly `localhost` or `127.0.0.1`; they reject empty, malformed and
other origins. Host validation still restricts requests to loopback. The
shared protocol test exercises this policy across the language ports; the
upstream conformance run itself targets the canonical Python server.

**Remaining lesson-scope coverage:** all 29 baseline entries are explicitly
labelled `not implemented in lesson scope`. They call upstream
`test_*` tools, `test://` resources and `test_*` prompts, completion, and
SEP-2322 input-required tools by name. The lesson server is a two-tool basket
demo, so those checks fail; the fixture implements them and passes. Two
list-change warnings also need mutation hooks absent from the static basket
catalog. These 29 entries remain explicit gaps, not a clean conformance pass.

### Fixture server

**Reference fixture result (separate from the lesson server):** all 37 required
server scenarios `PASS` with 0 warnings: `Suite exit code: 0; failed required
checks: none` and `OK: fixture_server.py passed`. This fixture result does not
certify the 3.17 basket lesson server. The canonical lesson server is reported
separately above with its 29 scoped baseline checks.

### Negative fixture

`broken_server.py` silently swaps an unknown protocol version (in `_meta` or
the `MCP-Protocol-Version` header) for 2026-07-28, a plausible "be lenient"
bug. Every scenario passes except
`FAIL server-stateless: 27 passed, 3 failed, 0 warnings`, the suite exits
with `1`, and the runner reports `OK: broken_server.py failed as expected`
because the failing required checks are exactly:

- `server-stateless:sep-2575-server-unsupported-version-error`
- `server-stateless:sep-2575-http-server-unsupported-version-400`
  ("Expected HTTP 400 Bad Request, got status code 200")
- `server-stateless:sep-2575-http-server-header-mismatch-400`
  ("Expected HTTP 400 and JSON-RPC error -32020, got status 200 with code
  undefined"). The probe sends an unknown body version with a valid header;
  once the body is rewritten the two agree, so the mismatch disappears.

The runner also fails when the gate itself goes wrong. Running the broken
server with `--expect pass` exits with `1`, and running the fixture against
the canonical baseline exits with `1` because its entries are stale.

### SDK client and negative client

The new local run passes all **32 required scenarios: 402 successful checks,
no failures and no warnings**, without an expected-failure baseline.
The client is adapted from the MIT-licensed
[Python SDK v2.3.0 driver](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/.github/actions/conformance/client.py).
The original license is retained in the file.

Every outbound HTTP request is restricted to loopback, proxy environment
settings are ignored, and OAuth consent is simulated only against the local
issuer. Tokens stay in memory. No browser, real credentials or managed service
are used. Deprecated sampling/roots callbacks only exercise the harness's
capability checks; they are not recommendations for new applications.

Each scenario's `stdout.txt` retains JSON-RPC requests, response envelopes
when returned as JSON, and MCP headers. Authorization headers and token
responses are not recorded. Upstream `checks.json` retains the assertions.
The negative client produces exactly
`request-metadata:sep-2575-client-populates-meta`; the runner exits with `1`
if that failure disappears, changes identity, or produces no results.

**Pinned harness exception:** `json-schema-ref-no-deref` uses an older-lifecycle
mock even in the July requirement set. Like the tagged SDK driver, this one
scenario selects `legacy` explicitly and records that selection. Its pass
proves no network `$ref` dereference, **not July wire support**. Other required
scenarios use the SDK's modern automatic negotiation and retain the wire trace.

Seven informational scenarios are explicitly **unsupported by this driver**:
the six additional authorization-extension scenarios and
`json-schema-2020-12-preservation` (added after release). Their upstream failures
remain in the artifacts, separate from required failures; they aren't presented
as passes or silently added to a baseline.

## Read the results with care

- **Some passes are vacuous for the canonical server.** Upstream accepts an
  error result for an unknown tool in `tools-call-simple-text`,
  `tools-call-error`, `input-required-result-ignore-extra-params` and
  `input-required-result-validate-input`. The lesson server passes them by
  returning `Unknown tool: ...`, not by implementing the tool. Treat the
  fixture run as the evidence that those checks catch real behaviour.
- **A baselined entry is still a gap.** In baseline mode the suite treats
  both `FAILURE` and SHOULD-level `WARNING` results as failures, and it fails
  when a listed check starts passing, so the baseline must shrink as the
  lesson improves.
- **Client coverage is specific.** The scenario-aware Python SDK driver
  receives the server URL and `MCP_CONFORMANCE_SCENARIO`; its results don't
  certify every fixed demonstration client or another SDK language.
- **SEP-2484 gates specification changes, not every sample.**
  [SEP-2484](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2484)
  requires conformance tests before a Standards Track SEP reaches Final
  status. It does not require every sample in this course to pass the full
  suite. This gate runs the full required set against one canonical server
  and keeps the gaps visible.
- **Conformance, Inspector and package restore answer different questions.**
  A conformance pass shows that a server meets the checks in one pinned suite
  version. An
  [MCP Inspector](../../03-GettingStarted/13-mcp-inspector/README.md)
  session shows that a person could connect and exercise some features. A
  successful package restore shows only that dependencies resolve. None
  implies the others.

## Run it locally

You need Node.js 26.14.0 (for `npx`) and Python 3.10 or later. CI uses
3.13.17. The commands use ephemeral ports and write to `conformance-results/`.

```bash
python -m pip install -r .github/conformance/requirements.txt
python -m unittest discover -s .github/conformance -p "test_*.py" -v
python .github/conformance/run_conformance.py \
  --client .github/conformance/client.py --check-timeout-ms 60000 \
  --output-dir conformance-results/client
python .github/conformance/run_conformance.py \
  --client .github/conformance/broken_client.py --scenario request-metadata \
  --expect fail \
  --expect-failed-check request-metadata:sep-2575-client-populates-meta \
  --output-dir conformance-results/client-negative
python .github/conformance/run_conformance.py \
  --server .github/conformance/canonical_adapter.py \
  --expected-failures .github/conformance/canonical-expected-failures.yml \
  --output-dir conformance-results/canonical
python .github/conformance/run_conformance.py \
  --server .github/conformance/fixture_server.py --expect pass \
  --output-dir conformance-results/fixture
python .github/conformance/run_conformance.py \
  --server .github/conformance/broken_server.py --expect fail \
  --expect-failed-check \
    server-stateless:sep-2575-server-unsupported-version-error \
  --expect-failed-check \
    server-stateless:sep-2575-http-server-unsupported-version-400 \
  --expect-failed-check \
    server-stateless:sep-2575-http-server-header-mismatch-400 \
  --output-dir conformance-results/negative
```

On Windows PowerShell, use backslashes in paths and put each command on one
line, or replace the trailing `\` with a backtick.

Each run takes about one to three minutes. The runner exits with `0` when
the outcome matches the expectation, `1` when it does not, and `2` for a
setup error such as a missing `npx`, scenario-list drift, or a server that
does not start within 30 seconds.

## Read the output

Each `--output-dir` contains these files:

- `summary.json`: package, requirement set, expectation, suite exit code,
  per-scenario counts, `failed_required_checks`, `known_failures`,
  `unexpected_failures`, `stale_baseline_entries`, `problems` and
  not-scored results.
- `conformance.log`: the suite's own output, including the baseline report.
- `raw/server-<scenario>-<timestamp>/checks.json`: every check with its
  `id`, `status` (`SUCCESS`, `FAILURE`, `WARNING`, `INFO` or `SKIPPED`),
  `errorMessage` and details.
- `server.log`: standard error from the server under test.
- Client runs additionally retain `raw/<scenario>-<timestamp>/stdout.txt`
  (wire records) and `stderr.txt` (diagnostics). Auth scenarios use a nested
  `raw/auth/` directory. `unsupported_informational_scenarios` in the summary
  distinguishes deliberately unimplemented electives from required failures.

The console prints one line per required scenario: `PASS`, `FAIL`, or
`KNOWN-FAIL (n baselined)`. The workflow adds a results table to the job
summary and uploads every output directory as the `conformance-results`
artifact, even when a step fails. The client job uploads its separate
`client-conformance-results` artifact with the same retention behavior.

## Update the pin

Change these together in one pull request:

1. `CONFORMANCE_PACKAGE` in `run_conformance.py`, and
   `CONFORMANCE_VERSION`, `CONFORMANCE_REVISION` and `CONFORMANCE_INTEGRITY`
   in `../workflows/conformance.yml`.
2. `required-server-scenarios.txt` and `required-client-scenarios.txt`, from the `list` command in
   [Required scenarios](#required-scenarios).
3. `fixture_server.py` and `client.py`, if new scenarios need new fixture behavior.
4. `canonical-expected-failures.yml`, after a canonical run.
5. The "Pinned suite" and result sections of this README.
