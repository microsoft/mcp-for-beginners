# Production-gap brief: implementation report

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Report date:** 2026-12-05.
**Brief:** "MCP for Beginners: where the current course stops short of production",
audited at `063e064` against the stable revision 2026-07-28.
**Branch base:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Scope:** English sources in modules 00–12, root documents and CI. No file under
`translations/` or `translated_images/` was edited.

> [!NOTE]
> This report supersedes the open-gap statements in
> [the 2026-07-28 migration inventory](mcp-2026-07-28-migration.md) where the two
> disagree. That inventory is kept unchanged as dated audit history.

## How to read the results

**The missing client/server gate is now implemented.** Plan reconciliation
on December 5 found that the original gate tested servers only. The follow-up
adds all 32 required upstream client scenarios and a negative client, with
retained evidence. The 36 matrix rows are OK under the teaching/fixture
criteria below, not a production-readiness certification. Five canonical
server failures were repaired; **29 remain explicitly baselined as not
implemented in lesson scope**.

- **Tested** means a checked-in test exercises the behavior and passed in the
  environment below.
- **Taught** means a lesson explains the rule, but no course sample has an
  executable surface for it. The reason is stated.
- **UNVERIFIED** means a check that wasn't run, with the reason.
- An OK status in the gap matrix means the brief's recommended action was
  carried out and its fixture or test passed. It does not certify every
  implementation in the course.

## Environment

| Tool | Version used | Repository target |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (not available on the build machine; UNVERIFIED on the exact patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream conformance | `@modelcontextprotocol/conformance@0.2.0-alpha.12` at `c37eec8` | See [conformance pin](#open-decisions-and-defaults) |

All local runs were on Windows 11. Package restores used an internal mirror, so a
public npm or PyPI restore is UNVERIFIED.

The local environment above is distinct from the
[observed GitHub Actions runs](#observed-github-actions). The
[dated remote observations](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
used the same Python client, without credentials or tool calls.

## Section 10 reproduction

| Command | Result |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tests OK, including localhost/127.0.0.1 Origin acceptance and external-Origin rejection |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 passed |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 passed |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 passed |

All five commands were rerun on December 5 after the remote-observation changes.
After the loopback-Origin change, the 3.17 protocol tests and both upstream
server runs were rerun: the lesson server has 29 known, 0 unexpected and 0 stale
baseline checks, and the reference fixture passes all 37 required scenarios
without a baseline. The extended migration suite separately passed **25 tests,
21 subtests**; its five observation tests use only loopback or frozen frames.

The 3.18 HTTP readiness probe no longer times out on a cold first run. The fix
is in [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
no assertion was weakened.

### Sample CI and language suites

The sample runner is [`samples_ci.py`](../../../.github/scripts/samples_ci.py), driven
by [`samples.json`](../../../.github/samples.json). Its own unit tests pass (55 OK,
including selection of the offline migration suite when a remote capture changes).
These are per-suite results, not a course-wide pass rate.

| Ecosystem | Result | Not run, and why |
| --- | --- | --- |
| npm (TypeScript) | Pass | None |
| pip (Python) | Pass | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UNVERIFIED (needs the AI Toolkit host). Module 05's suite command passes (33 passed), but its CI install is UNVERIFIED because the mirror lags `openai==3.61.0`, an upstream Dependabot pin |
| NuGet (.NET) | Pass | None |
| Maven (Java) | Pass | None |
| Cargo (Rust) | Pass | `03-llm-client` and the `06-http-streaming` HTTP server need a C compiler for `ring`/`aws-lc-sys`; UNVERIFIED on this machine |
| Upstream conformance | Follow-up local runs: 32 required client scenarios pass (402 checks); 37 required fixture-server scenarios pass; both negative controls fail exactly as expected; canonical server has 29 known, 0 unexpected, 0 stale failures | Earlier GitHub Actions at `def2bac38` covered only servers and 34 canonical failures; it does not attest the follow-up |

A bare `pytest` in `05-AdvancedTopics` used to collect the lab folders
recursively, where `client.py` and `server.py` names collide.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) now limits it
to the module suite, matching the CI command. The labs keep their own
`unittest` commands.

### Observed GitHub Actions

The [conformance run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
completed successfully on **2026-12-05 at 01:58:02 UTC** for
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Its logs show:

- Canonical server: 34 baselined known failures, 0 unexpected, 0 stale.
- Fixture server: no failed required checks.
- Negative fixture: exit 1 on exactly the three expected version checks.

The [sample CI run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
for that same revision completed successfully on **2026-12-05 at 02:08:12 UTC**:
all **58 jobs** succeeded (selection plus 57 sample jobs). This includes the
TypeScript auth tests, wire drivers, Python/.NET contracts and Java/Rust suites.
The workflow ran on `ubuntu-24.04`; the five lesson 3.20 language jobs, including
the new offline remote-observation tests, passed. These are workflow-job
results, not a course-wide test-case pass rate.

These runs supersede the earlier evidence at `da9ffd081`, including the report's
former pending-Linux-verification caveat. They attest only the stated revision;
neither a queued job nor an earlier revision's pass certifies a newer commit.

### Conformance follow-up, December 5

The new [client gate](../.github/conformance/README.md#sdk-client-and-negative-client)
has no failure baseline. All 32 required scenarios pass, including the
issuer-negative cases, scope step-up, metadata, header mirroring and MRTR.
Seven additional informational scenarios are explicitly unsupported by this
driver, with their upstream failures retained separately.

The missing-metadata client fails only
`request-metadata:sep-2575-client-populates-meta`. Seven runner tests cover
missing results, unexpected passes and wrong failures. Two real-gateway tests
cover the repaired subscription stream and identity metadata. All five §10
commands retain their recorded pass counts after the changes.

The canonical baseline shrank from 34 to 29 after repairing buffered listen
responses, adding replica version metadata, and allowing loopback-only Origins
in the 3.17 HTTP language ports.
Each remaining entry is labelled `not implemented in lesson scope`; the
two-tool basket sample does not expose those upstream fixture capabilities.
Separately, the full reference fixture passes all 37 required server scenarios
without a baseline. That fixture result does not certify the lesson sample.

The pinned `json-schema-ref-no-deref` client mock requires an explicitly
selected older lifecycle. Its pass proves safe `$ref` handling, not July wire
support. The driver records that exception alongside its other wire evidence.

## Updated gap matrix

Each row keeps the brief's wording for the area. Line numbers in the brief refer
to the audited commit.

| Spec area | Was | Now | Evidence | Residual or blocker |
| --- | --- | --- | --- | --- |
| Modern request envelope and version errors | OK | OK | Annotated envelope in [first server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) checks `-32022` with `supported`/`requested` | None |
| Must the client discover first? | INCORRECT | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) now says "this client discovers first" and shows two valid first requests; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) sends `tools/list` as the first modern request in five languages | None |
| Identity fields versus authentication | INCONSISTENT | OK | [Security](../02-Security/README.md) and [Core Concepts](../01-CoreConcepts/README.md) agree: identity is a SHOULD and a sample convention. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | None |
| Stdio compatibility and fallback | SHALLOW | OK | Frozen peers in [lesson 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tests, including remote-observation safeguards) plus TypeScript, C#, Rust and Java ports. Permission errors are kept separate from fallback | Remote observations don't certify hosted July support |
| No sessions; server-issued handles | OK | OK | "Claim ticket" wording in [3.17](../03-GettingStarted/17-stateless-core/README.md); caller A's handle denied to caller B in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | None |
| Required HTTP headers and obsolete GET | OK | OK | Negative header cases reused in [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), including `test_tools_list_without_mcp_name_passes` | None |
| Custom parameter mirroring and gateway policy | SHALLOW | OK | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): annotated non-secret `region`, valid/invalid annotations, body mismatch; Python (44 tests) and [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | The optional APIM policy is not applied to a live gateway (UNVERIFIED; no paid resources) |
| Dropped SSE response, retries | SHALLOW | OK | Gateway dropped-response tests (a new request ID doesn't repeat the write); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtime traces](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtime traces use in-memory transports |
| Subscriptions versus request notifications | SHALLOW | OK | [Lesson 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, sever and re-listen, `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python only |
| Cache fields and stable tools order | OK | OK | 3.17 checks; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | None |
| Private cache, pagination, prompt-cache economics | SHALLOW | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: cold/warm/expired counts, distinct cursors, caller switch, one `listChanged` invalidation, MRTR never cached, prompt-prefix stability measured separately); [TypeScript port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix stability is measured in bytes, not provider cache hits |
| Resource and reserved errors | OK | OK | Error quick reference in [the 2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) covers `-32021`, old-server `-32002` and the reserved range | None |
| Removed methods and deprecated Logging | OK | OK | Log-level note on the reference card; `ping` and `logging/setLevel` return `404` with `-32601` in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | None |
| Trace propagation on the MCP hop | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` assertions in the gateway tests; correlated traces across two processes in [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | No exporter backend is run |
| MRTR and `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rejects an unknown value and scopes "absent means complete" to earlier peers | None |
| URL-mode elicitation | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): exact destination, consent, no prefetch, no secret in frames, retry for the outcome, no `elicitation/complete`; Java parity [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | No browser is launched; the destination is a loopback fixture |
| Roots/Sampling as compatibility concepts | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) keeps its URL and redirect; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) leads with explicit arguments; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) is "Call a model directly" | None |
| Generic extension negotiation | SHALLOW | OK | Same request with and without the extension in [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) and [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); the EMA non-support fallback | None |
| Extension release policy | OUTDATED | OK | Experimental, Beta and Stable, and package vs wire vs host support, in [the 2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | None |
| Async Tasks | SHALLOW | OK | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, immediate vs task, restart, polling with jitter, `tasks/update`, terminal result, cancel intent, wrong caller; Python (21 tests) and C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks spec pinned at `ext-tasks@cc9aaac`; no TypeScript or Rust Tasks lab |
| MCP Apps | OK | OK | Host-without-UI comparison in [3.15](../03-GettingStarted/15-mcp-apps/README.md) | None |
| Enterprise managed auth and M2M extension | MISSING | OK | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md): seven HTTP transcripts, Python (33 tests) and TypeScript (13); three distinct audiences, wrong-audience rejection and a non-support fallback | Local issuers only: real Entra and Okta, SAML assertions and the fixture's `server/discover` are UNVERIFIED |
| Skills, Server Cards, Events | MISSING | OK | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) with stage and date; one bounded elective in [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tests); card and skill checks in [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills are tested host-side only |
| OAuth, resource metadata, CIMD/DCR | OK | OK | Registration order stated in [Security](../02-Security/README.md); the DCR fallback test is kept | None |
| RFC 9207 mix-up checks | OK | OK | The lesson links the `flow.test.ts` case and names the three issuers | None |
| Scopes and step-up | SHALLOW | OK | Union of scopes, bounded retries, refusal keeps existing access: gateway step-up tests | No PKCE browser flow (UNVERIFIED) |
| Refresh tokens and path-based issuer discovery | SHALLOW | OK | Pathful issuer discovery order and a declined refresh token in the enterprise tests; neither broadens access | None |
| Token passthrough, deputy, SSRF, handle theft | OK | OK | "State-handle hijacking" for modern endpoints in [Security](../02-Security/README.md) | None |
| Tool poisoning, injected tool output, supply chain | SHALLOW | OK | Offline gate in [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): changed description requires fresh approval, output stays data; tool-design checks | None |
| Registry/discovery/publishing | SHALLOW | OK | Local `server.json` validated against a pinned schema; package identity and namespace reconciled; no public submission | None |
| Inspector, contracts and regression | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) now includes 32 required SDK client scenarios and 37 required fixture-server scenarios, retained wire records, and exact-failure negative controls for both roles; [follow-up results](#conformance-follow-up-december-5) | Canonical server retains 29 checks labelled `not implemented in lesson scope`; the fixture's clean result does not certify it. One upstream client mock is explicitly legacy; seven informational scenarios are unsupported by this driver. Inspector 2.17.0 remains UNVERIFIED |
| Scale-out, serverless and cost/latency | SHALLOW | OK | [Two-replica lab](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate processes, shared store, recycled replica, latency and correlated traces (7 tests) | The ACA deployment is an optional elective, not run (UNVERIFIED; paid) |
| Tool design and structured results | SHALLOW | OK | [Tool design](../08-BestPractices/tool-design/README.md) (37 tests): array and scalar outputs, schema failure, bounded composition, local-only `$ref` | Model tool choice uses a deterministic stub, not a live model |
| Empty pagination cursor | OK | OK | Empty and omitted cursors tested separately in [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | None |
| Migration across languages | INCONSISTENT | OK | One [shared wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [cards](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per language; [capability matrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) with [dated Learn captures](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) and an expected unsupported modern probe | Go and Ruby are reference notes only; Foundry hosted revisions remain UNVERIFIED |
| Contributor guidance and evidence freshness | OUTDATED | OK | [AGENTS.md](../AGENTS.md) uses 00–12, the C# 2.4.1 row and an explicit supersession rule | None |

## Coverage of the normative checklist

| Checklist item | Lesson | Test | Result |
| --- | --- | --- | --- |
| M1 No sessions; handles aren't authorization | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B denied caller A's handle); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tested |
| M2 No initialize; per-request `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [first server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Tested |
| M3 `server/discover`; stdio probe rules | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) and ports | Tested |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tested (Python) |
| M5 No `ping`/`logging/setLevel`; per-request `logLevel` | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Tested |
| M6 Tasks opt-in; get/update/cancel | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tested |
| M7 MRTR `input_required`, fresh ID, opaque bound state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Tested |
| M8 `resultType`; unknown rejected; absent only for older peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Tested |
| M9 No SSE resumption; new ID; app-level replay safety | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tested |
| m1 Extension negotiation | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta elective](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Tested |
| m2 W3C trace keys in `_meta` | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [two replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tested |
| m3 Deterministic `tools/list` order | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tested |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; not credentials | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Tested |
| m5 `ttlMs`/`cacheScope`; private caches; TTL isn't polling | [Caching lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Tested |
| m6 Missing resource `-32602`; accept old `-32002` | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` tested; accepting `-32002` is taught (no old resource server fixture) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise tests | Tested |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [enterprise transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested |
| m9 Credentials keyed by issuer | [Security](../02-Security/README.md) | `flow.test.ts`; enterprise Python and TypeScript tests | Tested |
| m10 JSON Schema 2020-12; any JSON value; no network `$ref`; bounded composition | [Tool design](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 output-schema tests | Tested |
| m11 No `elicitation/complete`; URL mode for sensitive input | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Tested |
| m12 Error allocation | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Tested; "never emit `-32002` or `-32042`" is taught |
| D1 Roots, Sampling, protocol Logging | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Replacements tested: explicit handle denial in `test_advanced.py`; per-request `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Tested replacements; the 2027-07-28 eligibility date is taught, not a removal promise |
| D2 Old HTTP+SSE | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy bare `404` in `05-AdvancedTopics/tests/conftest.py` | Tested |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | None | Taught: no current sample sends Sampling |
| D4 DCR compatibility-only | [Security](../02-Security/README.md) | DCR fallback test kept | Tested |
| PR 2710 numeric bounds | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | None | Taught: a schema generator fix with no runtime surface |
| SEP-2596 lifecycle, SEP-1850 process | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | None | Taught as process, not RPCs |
| SEP-2207 refresh tokens | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Declined refresh token test | Tested |
| SEP-2350 scope accumulation | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up tests | Tested |
| SEP-2351 AS metadata order | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pathful issuer test | Tested |
| PR 2463 list = authorized set, may be empty | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md), [caching lab](../04-PracticalImplementation/caching/README.md) | Caller switch in `test_caching.py` | Taught; per-caller lists are exercised, an empty authorized list isn't |
| Pagination: empty cursor, one scope, jitter/backoff | [Pagination](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Tested |
| Cancellation and HTTP framing | [Protocol features](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` empty) | Tested |
| SSE keep-alives, `X-Accel-Buffering: no` | [Protocol features](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Tested |
| stdio lifetime, shutdown, request-ID uniqueness | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-close tests; request-ID test in [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Tested |
| No secrets in forms; Roots don't enforce; completions capped at 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Secret-in-frame tests in `test_url_mode.py` | Forms tested; the 100 cap is taught (no course sample implements completion) |
| SEP-2484 is a SEP gate | [Conformance README](../.github/conformance/README.md) | None | Taught |
| Extension: Apps (Stable) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Existing Apps host project | Taught with host-without-UI comparison |
| Extension: EMA, Client Credentials (Stable) | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested (local issuers) |
| Extension: Tasks (Beta) | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` is the task ID; cancel isn't completion | Tested |
| Extension: Skills, Server Cards, Events (Beta) | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Tested (elective) |
| Extension: Experimental | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | None | Taught: pin revisions, electives only |

## Summary of changes

| Brief section | Item | What changed | Files | Tests | Result |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Gap 1: private caching | Two-principal cache client; one `listChanged` invalidation; MRTR never cached | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Pass |
| §1, §6.2 | Gap 2: listen and recover | Lesson 3.19 with two captured streams, re-listen and an operation key | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Pass |
| §1, §6.3 | Gap 3: durable Tasks | Tasks lab in Python and C# (2.4.1 Tasks package) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Pass |
| §1, §6.5 | Gap 4: gateway | `x-mcp-header` mirroring, authenticated policy, step-up and W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Pass |
| §1, §6.7 | Gap 5: migration gate | Lesson 3.20 with frozen peers in five languages | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Pass |
| §2 | SDK migration cards | TypeScript, Python, C#, Rust and Java cards; Go/Ruby reference note; tier and tooling notes | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Lesson 3.20 suites | Pass |
| §2, §4 | C# 2.4.1 | Pins moved from 2.4.0 after regression runs; Tasks package added | `.csproj` files under modules 03–05 | NuGet suites | Pass |
| §3 | Gap matrix rows | All 36 rows now OK with residual notes | See [gap matrix](#updated-gap-matrix) | As listed | Pass |
| §4 | 3.18 readiness probe | Probe waits for a real response; no assertion weakened | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 run | Pass |
| §4 | Java and Rust parity | Core-only Java 3.17/3.18 fixtures and the Java 3.20 old-peer port; Rust 3.17 with the Discover selection | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven and Cargo suites | Pass |
| §4 | Hosted caveats | Foundry pages state that a hosted endpoint's revision isn't attested | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | None (prose) | Done |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Old navigation labels retired, URLs kept; lifecycle sentences rewritten | Lesson READMEs | None (prose) | Done |
| §5 | Realtime and sidecars | "Ask again later", "tell me when it changes", "tell me how it's going" side by side, one failure trace each | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Pass |
| §6.4 | URL-mode consent | Form vs URL mode, exact destination, consent, no prefetch, retry for outcome | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Pass |
| §6.6 | Discover isn't trust | Registry, Server Cards, `server/discover` and `tools/list` compared; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Pass |
| §6.8 | Enterprise elective | User delegation, M2M, EMA ID-JAG, three audiences, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Pass |
| §6.9 | Two replicas | Separate processes, shared store, recycled replica, latency and traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Pass; ACA UNVERIFIED |
| §3 | Tool design | Structured results and schema safety | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Pass |
| §3 | Beta extensions | Stage-labelled comparison and one Events elective | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Pass |
| §3, §7 | Conformance gate | Pinned client and server suites; negative controls; streaming/identity/origin repair in canonical server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 client scenarios, 37 fixture-server scenarios, both negative controls and gateway regression tests | Fixture passes cleanly; lesson sample retains 29 explicitly scoped baseline checks |
| §7 Later | Dated remote observations | Captured a refused July discovery probe and an independently chosen legacy connection negotiating 2025-06-18; no credentials or tool calls | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Five `RemoteObservationTests` in the 25-test migration suite; local peers and retained frames only | Pass; no assertion of remote July support |
| §8 | Coverage | Every checklist item mapped | See [coverage](#coverage-of-the-normative-checklist) | As listed | Done |
| §0.7 | Contributor guidance | 00–12 scope, dated SDK table, supersession rule | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | None (prose) | Done |
| §10 | Collection fix | Bare `pytest` in module 05 runs only the module suite | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 passed | Pass |

## Roadmap definitions of done

| Phase | Definition of done | Status |
| --- | --- | --- |
| Now | No universal handshake or first-call claim on the learner path | Met: Inspector and client lessons rewritten; shared transcript sends `tools/list` first |
| Now | The cache test fails if keys cross principals | Met: `test_caching.py` partition and caller-switch tests |
| Now | CI names the exact upstream version, revision and scenario; a negative fixture makes the job fail | Met: `conformance.yml` pins version, revision and requirement set; `broken_server.py` fails `sep-2575`. [GitHub Actions evidence](#observed-github-actions) at the stated revision |
| Now | .NET patch evaluated | Met: 2.4.1 reviewed and pins updated |
| Next | Two separate streams captured | Met: 3.19 wire recorder |
| Next | A task survives a client restart; Tasks unused without opt-in | Met: `test_tasks.py` |
| Next | Header/body consistency and identity verified | Met: gateway tests |
| Next | No test needs production credentials | Met: local issuers, loopback peers and frozen data only |
| Later | Capability matrix with evidence or an UNVERIFIED reason for every cell | Met: [capability matrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Later | Dated remote observations | Met for the public Learn endpoint: [UTC-dated frames and reproduction](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separate the expected unsupported July probe from a 2025-06-18 catalog. Foundry and interactive hosts remain UNVERIFIED |
| Later | Recheck Beta extensions and the March 2027 target after publication | Deferred until a tagged stable revision exists, as the brief requires |

### Reconciled implementation acceptance

The Now-phase server smoke gate was not the whole §3 recommendation. The
follow-up supplies the scenario-aware SDK client, all 32 required client
scenarios, a separate client CI job and retained results. The
[conformance limitations](../.github/conformance/README.md#read-the-results-with-care)
still separate full-fixture coverage from the canonical basket server, and
unsupported informational scenarios from required failures.

Previously open implementation entries were reconciled against their commits
and execution evidence. Translation tracking is excluded at the user's request
because translations are generated automatically.

## Open decisions and defaults

Maintainers should confirm these defaults.

1. **Required interoperability gate:** Python plus TypeScript. The canonical
   conformance target is the lesson 3.17 Python server.
2. **Guaranteed extensions:** Apps (Stable) and Tasks (Beta). Everything else is
   an elective.
3. **Paid cloud deployment:** optional elective, not an assessed outcome.
4. **No promise for every cell:** Java's extension limits, the two hosted
   caveats and the missing Go module are stated in the capability matrix.
5. **Conformance pin:** the brief named v0.1.16, which predates the July
   requirement set. The gate pins `0.2.0-alpha.12` at `c37eec8` with
   `--requirements 2026-07-28`. Replace it with the first stable release that
   carries the July set.

### Maintainer notes

- TypeScript, C# and Rust `Auto` fall back to `initialize` after a stdio
  `-32010`. The labs guard against that downgrade; this guard is practice, not a
  spec rule. No upstream issue has been filed yet.
- The internal npm proxy appears in some lockfiles' `resolved` URLs.
- Aspire and Foundry samples still pull older MCP packages transitively.
- `openai==3.61.0` (an upstream Dependabot pin) wasn't on the build machine's
  mirror; module 05's CI install couldn't be reproduced locally.
- markdownlint (default rules) shows no new rule hits compared with the base
  commit except line length (MD013, the existing baseline) and one MD034 in
  `08-BestPractices/tool-design/README.md`. That bare email is kept on purpose:
  `test_lesson_readme_lists_every_fixture_request` checks that the README
  contains each fixture request verbatim.

## UNVERIFIED items

| Item | Reason |
| --- | --- |
| Local Windows runs on Python 3.13.17 | Only 3.13.14 was available locally; the observed Linux workflow is configured for 3.13.17 |
| Public npm and PyPI restores | Restores used an internal mirror |
| Client gate informational scenarios | Seven unimplemented extension/post-release cases are retained as unsupported, not scored for July. The required scenarios are exercised |
| Inspector 2.17.0 | Requires an interactive browser session |
| APIM policy | Not applied; would need a paid gateway |
| ACA two-replica deployment | Optional paid elective |
| Real Entra or Okta, SAML, PKCE browser flow | Local issuers only, by design |
| Local Windows Rust samples that need a C compiler | No compiler on the local machine; their sample CI jobs passed on Linux at the stated revision |
| Module 10 AI Toolkit host integration | Its offline sample CI job passed; that doesn't exercise the real AI Toolkit host |
| Foundry hosted revisions and interactive-host interoperability | The dated remote observation covers only the public Learn endpoint and the Python SDK client; no tenant endpoint, real credential, Inspector or VS Code was used |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` from a real peer | The suite uses the SDK directly; no frozen peer sends those errors, so a stub transport covers them |
| Tasks spec beyond `ext-tasks@cc9aaac` | Beta extension may change |
| TypeScript or Rust Tasks; Rust 3.18; non-Python subscriptions | Out of the brief's required languages |

## Translation follow-up

Excluded at the user's request: translations are generated automatically.
No translated files or translation configuration were changed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->