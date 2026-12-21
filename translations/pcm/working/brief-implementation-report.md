# Report about production gap: implementation report

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Report date:** 2026-12-05.
**Brief:** "MCP for Beginners: where the current course stops short of production",
wey dem audit `063e064` against the stable revision 2026-07-28.
**Branch base:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Scope:** English sources for modules 00–12, root documents and CI. Dem no edit any file inside
`translations/` or `translated_images/` .

> [!NOTE]
> Dis report replace the open-gap statements wey dey inside
> [the 2026-07-28 migration inventory](mcp-2026-07-28-migration.md) for where the two
> no agree. Dem leave dat inventory as e be to keep the audit history for dat date.

## How to read the results

**The missing client/server gate don implement now.** Plan reconciliation
on December 5 show say the original gate test servers only. The follow-up
add all 32 required upstream client scenarios and one negative client, with
evidence wey dem keep. The 36 matrix rows dey OK under the teaching/fixture
criteria wey dey below; e no be production-readiness certification. Dem repair five canonical
server failures; **29 still dey explicitly baselined as not
implemented for lesson scope**.

- **Tested** mean say test wey dey checked in dey exercise the behaviour and e pass for the
  environment wey dey below.
- **Taught** mean say lesson explain the rule, but no course sample get an
  executable surface for am. Dem state the reason.
- **UNVERIFIED** mean say dem no run the check, and dem give the reason.
- OK status for the gap matrix mean say dem carry out the action wey the brief recommend and e pass for fixture or test. E no certify every
  implementation for the course.
  Environment

## Environment

| Tool | Version wey dem use | Repository target |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (no dey available for the build machine; UNVERIFIED for the exact patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream conformance | `@modelcontextprotocol/conformance@0.2.0-alpha.12` for `c37eec8` | See [conformance pin](#open-decisions-and-defaults) |

All local runs happen for Windows 11. Package restores use internal mirror, so
public npm or PyPI restore dey UNVERIFIED.

The local environment wey dey above no be the same as
[observed GitHub Actions runs](#observed-github-actions). The
[dated remote observations](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
use the same Python client, without credentials or tool calls.

## Section 10 reproduction

| Command | Result |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tests OK, including localhost/127.0.0.1 Origin acceptance and rejection of external Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 pass |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 pass |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 pass |

Dem run all five commands again on December 5 after the remote-observation changes.
After the loopback-Origin change, dem run the 3.17 protocol tests and both upstream
server runs again: the lesson server get 29 known, 0 unexpected and 0 stale
baseline checks, and the reference fixture pass all 37 required scenarios
without baseline. The extended migration suite pass separately **25 tests,
21 subtests**; the five observation tests use loopback or frozen frames only.

The 3.18 HTTP readiness probe no dey time out again for cold first run. The fix
dey inside [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
dem no weaken any assertion.

### Sample CI and language suites

The sample runner dey [`samples_ci.py`](../../../.github/scripts/samples_ci.py), and
by [`samples.json`](../../../.github/samples.json). The runner own unit tests pass (55 OK,
including choosing the offline migration suite when remote capture change).
Dis na result for each suite, e no be pass rate for the whole course.

| Ecosystem | Result | Wetin dem no run, and why |
| --- | --- | --- |
| npm (TypeScript) | Pass | Nothing |
| pip (Python) | Pass | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UNVERIFIED (e need the AI Toolkit host). The suite command for Module 05 pass (33 pass), but the CI install dey UNVERIFIED because the mirror dey behind `openai==3.61.0`, one upstream Dependabot pin |
| NuGet (.NET) | Pass | Nothing |
| Maven (Java) | Pass | Nothing |
| Cargo (Rust) | Pass | `03-llm-client` and the `06-http-streaming` HTTP server need C compiler for `ring`/`aws-lc-sys`; UNVERIFIED for dis machine |
| Upstream conformance | Follow-up local runs: all 32 required client scenarios pass (402 checks); all 37 required fixture-server scenarios pass; both negative controls fail exactly as expected; canonical server get 29 known, 0 unexpected, 0 stale failures | Earlier GitHub Actions for `def2bac38` only cover servers and 34 canonical failures; e no verify the follow-up |

A plain `pytest` inside `05-AdvancedTopics` wey dem use collect the lab folders
recursively, where `client.py` and `server.py` names clash.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) now restrict am
to the module suite, matching the CI command. The labs keep their own
`unittest` commands.

### Observed GitHub Actions

The [conformance run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
finish successfully on **2026-12-05 at 01:58:02 UTC** for
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. The logs show say:

- Canonical server: 34 known failures wey dem baseline, 0 unexpected, 0 stale.
- Fixture server: no required checks fail.
- Negative fixture: exit 1 for exactly the three version checks wey dem expect.

The [sample CI run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
for that same revision finish successfully on **2026-12-05 at 02:08:12 UTC**:
all **58 jobs** pass (selection plus 57 sample jobs). Dis include the
TypeScript auth tests, wire drivers, Python/.NET contracts and Java/Rust suites.
The workflow run on `ubuntu-24.04`; the five lesson 3.20 language jobs, including
the new offline remote-observation tests, pass. Dis na results for workflow jobs,
e no be test-case pass rate for the whole course.

Dis runs replace the earlier evidence wey dey for `da9ffd081`, including the report
old pending-Linux-verification caveat. Dem verify only the revision wey dem state;
queued job or pass for older revision no fit certify newer commit.

### Conformance follow-up, December 5

The new [client gate](../.github/conformance/README.md#sdk-client-and-negative-client)
no get failure baseline. All 32 required scenarios pass, including the
issuer-negative cases, scope step-up, metadata, header mirroring and MRTR.
Dem explicitly no support seven extra informational scenarios for dis
driver, and dem keep their upstream failures separate.

The client wey get missing metadata fail only
`request-metadata:sep-2575-client-populates-meta`. Seven runner tests cover
missing results, unexpected passes and wrong failures. Two real-gateway tests
cover the repaired subscription stream and identity metadata. All five §10
commands still get their recorded pass counts after the changes.

The canonical baseline drop from 34 to 29 after dem repair buffered listen
responses, add replica version metadata, and allow loopback-only Origins
for the 3.17 HTTP language ports.
Dem label each remaining entry `not implemented in lesson scope`; the
two-tool basket sample no show those upstream fixture capabilities.
Separately, the full reference fixture pass all 37 required server scenarios
without baseline. That fixture result no certify the lesson sample.

The pinned `json-schema-ref-no-deref` client mock need dem select one older lifecycle explicitly. E pass show safe
handling, no support for July wire `$ref` support. The driver record that exception with the other wire evidence.
Updated gap matrix

## Each row keep the brief wording for that area. Line numbers for the brief refer

to the commit wey dem audit.
Spec area

| Was | Now | Evidence | Wetin remain or blocker | Modern request envelope and version errors |
| --- | --- | --- | --- | --- |
| OK | OK | Annotated envelope dey for | first server [checks](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) with `-32022` Nothing `supported`/`requested` | Does the client need discover first? |
| INCORRECT | OK | Inspector | [now talk say "dis client discover first" and show two valid first requests;](../03-GettingStarted/13-mcp-inspector/README.md) send [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) as the first modern request for five languages `tools/list` Nothing | Identity fields versus authentication |
| INCONSISTENT | OK | Security | [and](../02-Security/README.md) Core Concepts [agree: identity na SHOULD and sample convention.](../01-CoreConcepts/README.md) Nothing [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Stdio compatibility and fallback |
| SHALLOW | OK | Frozen peers for | lesson 3.20 [25 tests, including safeguards for remote observation](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (plus TypeScript, C) , Rust and Java ports. Dem keep permission errors separate from fallback#Remote observations no certify hosted July support | No sessions; server-issued handles |
| OK | OK | "Claim ticket" wording dey for | ; caller A handle deny to caller B for [3.17](../03-GettingStarted/17-stateless-core/README.md)Nothing [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Required HTTP headers and obsolete GET |
| OK | OK | Dem use negative header cases again for | , including [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)Nothing `test_tools_list_without_mcp_name_passes` | Custom parameter mirroring and gateway policy |
| SHALLOW | OK | Gateway lab | [: annotated non-secret](../05-AdvancedTopics/mcp-gateway-policy/README.md), valid `region`invalid annotations, body mismatch; Python/44 tests (and) TypeScript [The optional APIM policy no dey apply to live gateway](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | UNVERIFIED; no paid resources (Dropped SSE response, retries) |
| SHALLOW | OK | Gateway dropped-response tests | new request ID no repeat the write (realtime traces); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [Realtime traces use in-memory transports](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Subscriptions versus request notifications |
| SHALLOW | OK | Lesson 3.19 | [: ack, filter, subscription ID, sever and re-listen,](../03-GettingStarted/19-subscriptions/README.md)wire recorder `test_graceful_close_then_relisten_and_refetch`; [Python only](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Cache fields and stable tools order |
| OK | OK | 3.17 checks; | Nothing [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Private cache, pagination, prompt-cache economics |
| SHALLOW | OK | Caching lab | [13: cold](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (warm/expired counts, different cursors, caller switch, one/invalidation, MRTR no dey cached, dem measure prompt-prefix stability separately `listChanged` TypeScript port); [Dem measure prompt-prefix stability in bytes, no be provider cache hits](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix stability dey measured in bytes, no be provider cache hits |
| Resource and reserved errors | OK | OK | Quick reference for errors in [di 2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) dey cover `-32021`, old-server `-32002` and di reserved range | Nothing |
| Removed methods and deprecated Logging | OK | OK | Log-level note for di reference card; `ping` and `logging/setLevel` return `404` with `-32601` inside [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nothing |
| Trace propagation for di MCP hop | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` assertions for di gateway tests; traces wey dem correlate across two processes for [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | No exporter backend dey run |
| MRTR and `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) e reject unknown value and limit "absent means complete" to earlier peers | Nothing |
| URL-mode elicitation | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): exact destination, consent, no prefetch, no secret for frames, retry for di outcome, no `elicitation/complete`; Java parity [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Dem no launch browser; di destination na loopback fixture |
| Roots/Sampling as compatibility concepts | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) e keep im URL and redirect; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) e start with explicit arguments; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) na "Call a model directly" | Nothing |
| Generic extension negotiation | SHALLOW | OK | Same request with and without di extension for [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) and [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); di EMA non-support fallback | Nothing |
| Extension release policy | OUTDATED | OK | Experimental, Beta and Stable, and package vs wire vs host support, for [di 2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | Nothing |
| Async Tasks | SHALLOW | OK | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, immediate vs task, restart, polling with jitter, `tasks/update`, terminal result, cancel intent, wrong caller; Python (21 tests) and C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks spec wey dem pin for `ext-tasks@cc9aaac`; no TypeScript or Rust Tasks lab |
| MCP Apps | OK | OK | Host-without-UI comparison for [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nothing |
| Enterprise managed auth and M2M extension | MISSING | OK | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md): seven HTTP transcripts, Python (33 tests) and TypeScript (13); three different audiences, rejection for wrong audience and non-support fallback | Na local issuers only: real Entra and Okta, SAML assertions and di fixture `server/discover` dem be UNVERIFIED |
| Skills, Server Cards, Events | MISSING | OK | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) with stage and date; one limited elective for [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tests); card and skill checks for [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Dem test Skills only for host side |
| OAuth, resource metadata, CIMD/DCR | OK | OK | Registration order wey dem state for [Security](../02-Security/README.md); dem keep di DCR fallback test | Nothing |
| RFC 9207 mix-up checks | OK | OK | Di lesson link di `flow.test.ts` case and name di three issuers | Nothing |
| Scopes and step-up | SHALLOW | OK | Union of scopes, limited retries, refusal keep existing access: gateway step-up tests | No PKCE browser flow (UNVERIFIED) |
| Refresh tokens and path-based issuer discovery | SHALLOW | OK | Pathful issuer discovery order and declined refresh token for di enterprise tests; none of dem increase access | Nothing |
| Token passthrough, deputy, SSRF, handle theft | OK | OK | "State-handle hijacking" for modern endpoints for [Security](../02-Security/README.md) | Nothing |
| Tool poisoning, injected tool output, supply chain | SHALLOW | OK | Offline gate for [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): changed description need fresh approval, output remain data; tool-design checks | Nothing |
| Registry/discovery/publishing | SHALLOW | OK | Local `server.json` wey dem validate against pinned schema; dem reconcile package identity and namespace; no public submission | Nothing |
| Inspector, contracts and regression | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) now e include 32 required SDK client scenarios and 37 required fixture-server scenarios, retained wire records, and exact-failure negative controls for both roles; [follow-up results](#conformance-follow-up-december-5) | Canonical server still get 29 checks wey dem label `not implemented in lesson scope`; fixture result wey clean no certify am. Dem explicitly mark one upstream client mock as legacy; dis driver no support seven informational scenarios. Inspector 2.17.0 still dey UNVERIFIED |
| Scale-out, serverless and cost/latency | SHALLOW | OK | [Two-replica lab](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate processes, shared store, recycled replica, latency and correlated traces (7 tests) | Di ACA deployment na optional elective; dem no run am (UNVERIFIED; paid) |
| Tool design and structured results | SHALLOW | OK | [Tool design](../08-BestPractices/tool-design/README.md) (37 tests): array and scalar outputs, schema failure, limited composition, local-only `$ref` | Model tool choice dey use deterministic stub, no be live model |
| Empty pagination cursor | OK | OK | Dem test empty and omitted cursors separately for [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nothing |
| Migration across languages | INCONSISTENT | OK | One [shared wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [cards](../../../03-GettingStarted/20-migrate-legacy-peer/cards) for each language; [capability matrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) with [dated Learn captures](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) and expected unsupported modern probe | Go and Ruby na reference notes only; Foundry hosted revisions still dey UNVERIFIED |
| Contributor guidance and evidence freshness | OUTDATED | OK | [AGENTS.md](../AGENTS.md) dey use 00–12, di C# 2.4.1 row and clear supersession rule | Nothing |

## Coverage for di normative checklist

| Checklist item | Lesson | Test | Result |
| --- | --- | --- | --- |
| M1 No sessions; handles no be authorization | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B no get permission to use caller A handle); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tested |
| M2 No initialize; for each request `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [first server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Tested |
| M3 `server/discover`; stdio probe rules | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) and ports | Tested |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tested (Python) |
| M5 No `ping`/`logging/setLevel`; for each request `logLevel` | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Tested |
| M6 Tasks opt-in; get/update/cancel | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tested |
| M7 MRTR `input_required`, fresh ID, opaque bound state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Tested |
| M8 `resultType`; reject unknown; absent na only for older peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Tested |
| M9 No SSE resumption; new ID; app-level replay safety | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tested |
| m1 Extension negotiation | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta elective](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Tested |
| m2 W3C trace keys for `_meta` | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [two replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tested |
| m3 Deterministic `tools/list` order | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tested |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; no be credentials | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Tested |
| m5 `ttlMs`/`cacheScope`; private caches; TTL no be polling | [Caching lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Tested |
| m6 Missing resource `-32602`; accept old `-32002` | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` tested; accepting `-32002` dem teach (no old resource server fixture) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise tests | Tested |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [enterprise transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested |
| m9 Credentials keyed by issuer | [Security](../02-Security/README.md) | `flow.test.ts`; enterprise Python and TypeScript tests | Tested |
| m10 JSON Schema 2020-12; any JSON value; no network `$ref`; bounded composition | [Tool design](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 output-schema tests | Tested |
| m11 No `elicitation/complete`; URL mode for sensitive input | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Tested |
| m12 Error allocation | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Tested; dem teach say “never emit `-32002` or `-32042`” |
| D1 Roots, Sampling, protocol Logging | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Dem test replacements: explicit handle denial inside `test_advanced.py`; for each request `logLevel` inside [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Dem test replacements; dem teach eligibility date 2027-07-28, no be promise say dem go remove am |
| D2 Old HTTP+SSE | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy bare `404` inside `05-AdvancedTopics/tests/conftest.py` | Tested |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | None | Dem teach say no current sample dey send Sampling |
| D4 DCR compatibility-only | [Security](../02-Security/README.md) | Dem keep DCR fallback test | Tested |
| PR 2710 numeric bounds | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | None | Dem teach am as schema generator fix wey no get runtime surface |
| SEP-2596 lifecycle, SEP-1850 process | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md) | None | Dem teach am as process, no be RPCs |
| SEP-2207 refresh tokens | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Dem reject refresh token test | Tested |
| SEP-2350 scope accumulation | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up tests | Tested |
| SEP-2351 AS metadata order | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pathful issuer test | Tested |
| PR 2463 list = authorized set, e fit empty | [2026-07-28 guide](../01-CoreConcepts/mcp-2026-07-28.md), [caching lab](../04-PracticalImplementation/caching/README.md) | Caller switch for `test_caching.py` | Dem teach am; dem test lists for each caller, but no be empty authorized list dem test |
| Pagination: empty cursor, one scope, jitter/backoff | [Pagination](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Tested |
| Cancellation and HTTP framing | [Protocol features](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` empty) | Tested |
| SSE keep-alives, `X-Accel-Buffering: no` | [Protocol features](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Tested |
| stdio lifetime, shutdown, request-ID uniqueness | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-close tests; dem test request-ID inside [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Tested |
| No secrets inside forms; Roots no dey enforce am; completions get limit of 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Dem test secret-in-frame inside `test_url_mode.py` | Dem test forms; dem teach the 100 limit (no course sample dey implement completion) |
| SEP-2484 na SEP gate | [Conformance README](../.github/conformance/README.md) | None | Dem teach am |
| Extension: Apps (Stable) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Existing Apps host project | Dem teach am with comparison to host wey no get UI |
| Extension: EMA, Client Credentials (Stable) | [Enterprise elective](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested (local issuers) |
| Extension: Tasks (Beta) | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` na task ID; cancel no be completion | Tested |
| Extension: Skills, Server Cards, Events (Beta) | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Tested (elective) |
| Extension: Experimental | [Comparison page](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | None | Dem teach say make you pin revisions, electives only |

## Summary of changes

| Brief section | Item | Wetin change | Files | Tests | Result |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Gap 1: private caching | Cache client for two principals; one `listChanged` invalidation; dem no dey cache MRTR | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Pass |
| §1, §6.2 | Gap 2: listen and recover | Lesson 3.19 with two recorded streams, listen again and operation key | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Pass |
| §1, §6.3 | Gap 3: durable Tasks | Tasks lab for Python and C# (2.4.1 Tasks package) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Pass |
| §1, §6.5 | Gap 4: gateway | `x-mcp-header` mirroring, authenticated policy, step-up and W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Pass |
| §1, §6.7 | Gap 5: migration gate | Lesson 3.20 with peers wey dem freeze for five languages | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Pass |
| §2 | SDK migration cards | TypeScript, Python, C#, Rust and Java cards; Go/Ruby reference note; tier and tooling notes | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Lesson 3.20 suites | Pass |
| §2, §4 | C# 2.4.1 | Dem change pins from 2.4.0 after regression runs; dem add Tasks package | `.csproj` files under modules 03–05 | NuGet suites | Pass |
| §3 | Gap matrix rows | All 36 rows don dey OK now, with residual notes | See [gap matrix](#updated-gap-matrix) | As listed | Pass |
| §4 | 3.18 readiness probe | Probe dey wait for real response; dem no weaken any assertion | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 run | Pass |
| §4 | Java and Rust parity | Java 3.17 wey cover core only/3.18 fixtures and Java 3.20 old-peer port; Rust 3.17 with the Discover selection | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven and Cargo suites | Pass |
| §4 | Hosted caveats | Foundry pages talk say dem no attest revision for hosted endpoint | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | None (prose) | Done |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Dem retire old navigation labels, keep URLs; rewrite lifecycle sentences | Lesson READMEs | None (prose) | Done |
| §5 | Realtime and sidecars | “Ask again later”, “tell me when it changes”, “tell me how it's going” dey side by side, one failure trace each | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Pass |
| §6.4 | URL-mode consent | Form vs URL mode, exact destination, consent, no prefetch, retry for outcome | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Pass |
| §6.6 | Discover no be trust | Registry, Server Cards, `server/discover` and `tools/list` dem compare; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Pass |
| §6.8 | Enterprise elective | User delegation, M2M, EMA ID-JAG, three audiences, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Pass |
| §6.9 | Two replicas | Separate processes, shared store, recycled replica, latency and traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Pass; ACA UNVERIFIED |
| §3 | Tool design | Structured results and schema safety | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Pass |
| §3 | Beta extensions | Comparison with stage labels and one Events elective | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Pass |
| §3, §7 | Conformance gate | Pinned client and server suites; negative controls; streaming/identity/origin repair for canonical server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 client scenarios, 37 fixture-server scenarios, both negative controls and gateway regression tests | Fixture pass clean; lesson sample keep 29 baseline checks with clear scope |
| §7 Later | Dated remote observations | Captured one refused July discovery probe and one independently selected legacy connection wey negotiate 2025-06-18; no credentials or tool calls | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Five `RemoteObservationTests` inside the 25-test migration suite; na only local peers and retained frames | Pass; no claim say remote support for July dey |
| §8 | Coverage | Dem map every checklist item | See [coverage](#coverage-of-the-normative-checklist) | As listed | Done |
| §0.7 | Contributor guidance | 00–12 scope, dated SDK table, supersession rule | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | None (prose) | Done |
| §10 | Collection fix | Bare `pytest` inside module 05 dey run only the module suite | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 passed | Pass |

## Roadmap definitions of done

| Phase | Definition of done | Status |
| --- | --- | --- |
| Now | No claim say handshake or first-call dey universal for learner path | Met: dem rewrite Inspector and client lessons; shared transcript dey send `tools/list` first |
| Now | The cache test go fail if keys cross principals | Met: `test_caching.py` partition and caller-switch tests |
| Now | CI name exact upstream version, revision and scenario; negative fixture dey make the job fail | Met: `conformance.yml` dem pin version, revision and requirement set; `broken_server.py` fail `sep-2575`. [GitHub Actions evidence](#observed-github-actions) for the revision wey dem state |
| Now | Don evaluate .NET patch | Don meet: dem review 2.4.1 and update pins |
| Next | Capture two separate streams | Don meet: 3.19 wire recorder |
| Next | Task dey survive client restart; Tasks no dey used unless person opt in | Don meet: `test_tasks.py` |
| Next | Header/body consistency and identity don verify | Gateway tests don pass |
| Next | No test need production credentials | Na local issuers, loopback peers and frozen data dem use only |
| Later | Capability matrix wey get evidence or UNVERIFIED reason for every cell | Don meet: [capability matrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Later | Remote observations wey get date | Don meet for public Learn endpoint: [Frames wey get UTC date and reproduction](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) dem separate the July probe wey dem expect no support from 2025-06-18 catalog. Foundry and interactive hosts still UNVERIFIED |
| Later | Check Beta extensions and March 2027 target again after publication | Dem defer am until tagged stable revision dey, as brief require |

### Acceptance for reconciled implementation

The Now-phase server smoke gate no be the whole §3 recommendation. The
follow-up add SDK client wey sabi scenarios, all 32 required client
scenarios, separate client CI job and results wey dem keep. The
[conformance limitations](../.github/conformance/README.md#read-the-results-with-care)
still separate full-fixture coverage from the canonical basket server, and
informational scenarios wey no get support from required failures.

Dem reconcile implementation entries wey dey open before with their commits
and evidence from execution. Translation tracking no dey inside because user ask
am, since dem dey generate translations automatically.

## Decisions and defaults wey dey open

Maintainers suppose confirm these defaults.

1. **Interoperability gate wey dem require:** Python plus TypeScript. The canonical
   conformance target na the lesson 3.17 Python server.
2. **Extensions wey dem guarantee:** Apps (Stable) and Tasks (Beta). Everything else na
   something wey person fit choose.
3. **Paid cloud deployment:** optional choice, no be outcome wey dem assess.
4. **No promise for every cell:** Java extension limits, the two hosted
   caveats and the Go module wey no dey, dem state am for capability matrix.
5. **Conformance pin:** the brief name v0.1.16, wey come before the July
   requirement set. The gate pin am `0.2.0-alpha.12` for `c37eec8` with
   `--requirements 2026-07-28`. Replace am with the first stable release wey
   get the July set.

### Notes for maintainers

- TypeScript, C# and Rust `Auto` go back to `initialize` after stdio
  `-32010`. The labs guard against that downgrade; this guard na practice, no be
  spec rule. Dem never file any upstream issue yet.
- The internal npm proxy dey show for some lockfiles' `resolved` URLs.
- Aspire and Foundry samples still dey pull older MCP packages transitively.
- `openai==3.61.0` (upstream Dependabot pin) no dey for the build machine
  mirror; dem no fit reproduce module 05 CI install locally.
- markdownlint (default rules) no dey show any new rule hits compare to the base
  commit, apart from line length (MD013, the existing baseline) and one MD034 for
  `08-BestPractices/tool-design/README.md`. Dem keep that email address as e be on purpose:
  `test_lesson_readme_lists_every_fixture_request` e check say README
  get every fixture request word for word.

## Items wey UNVERIFIED

| Item | Reason |
| --- | --- |
| Local Windows runs for Python 3.13.17 | Na only 3.13.14 dey available locally; the Linux workflow wey dem observe na 3.13.17 dem configure am for |
| Public npm and PyPI restores | Dem use internal mirror for the restores |
| Client gate informational scenarios | Seven extension cases wey dem never implement/after release, dem keep am as unsupported, dem no score am for July. Dem test the required scenarios |
| Inspector 2.17.0 | E need interactive browser session |
| APIM policy | Dem no apply am; e go need paid gateway |
| ACA deployment with two replicas | Optional paid choice |
| Real Entra or Okta, SAML, PKCE browser flow | Na local issuers only, by design |
| Local Windows Rust samples wey need C compiler | No compiler dey for local machine; their sample CI jobs pass for Linux for the revision wey dem state |
| Module 10 AI Toolkit host integration | E offline sample CI job pass; that one no test the real AI Toolkit host |
| Foundry hosted revisions and interoperability with interactive host | The remote observation wey get date cover only the public Learn endpoint and Python SDK client; dem no use tenant endpoint, real credential, Inspector or VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` from real peer | The suite dey use SDK directly; no frozen peer dey send those errors, so stub transport cover dem |
| Tasks spec beyond `ext-tasks@cc9aaac` | Beta extension fit change |
| TypeScript or Rust Tasks; Rust 3.18; subscriptions wey no be Python | No dey among the languages wey brief require |

## Translation follow-up

Dem exclude am because user ask: translations dey generated automatically.
Dem no change any translated files or translation configuration.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->