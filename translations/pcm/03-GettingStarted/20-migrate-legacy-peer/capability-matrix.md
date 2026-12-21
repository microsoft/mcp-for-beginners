# Capability matrix: wetin each language dey prove

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis page show which MCP `2026-07-28` behaviors dis course dey prove for each
language, and how. Each cell na one of dese:

- **Tested**: test for sample CI dey check the behavior and fail for the
  correct reason. The cell name the test.
- **Expected unsupported**: the pinned SDK no get the feature. Na
  known limit, no be failure.
- **No build am**: the course no get sample for dis pair. The cell give the
  reason.
- **UNVERIFIED**: sample or snippet dey, but no test for dis repository
  run the behavior. The cell give the reason.

Go na reference column only. The course no get Go track, so nobody
assess any Go cell. See the [Go and Ruby reference notes](cards/reference-go-ruby.md).

Last check na 2026-12-05 against the pinned versions for [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 with Node adapter 2.1.2, C# 2.4.1, Java
2.2.0, and Rust `rmcp` 3.12.1. All the "Tested" cells pass for local sample CI
run on 2026-12-04 and 2026-12-05.

> [!IMPORTANT]
> Dis matrix no promise say every cell go work. Java 2.2.0 modern API no get Tasks
> support, two hosted Foundry endpoints no confirm wire revision, and the
> course no get Go module. Re-baseline dis page only against tagged stable
> MCP revision.

## Core protocol

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| Shared nine-step wire transcript: discovery, `_meta`, `-32022`, `tools/list` as the first modern request, identity optional | Tested: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) against `solution/python` | Tested: `npm test` runs `test_transcript.py` against `solution/typescript` | Tested: `test_transcript.py` against `solution/dotnet` | Tested: `test_transcript.py` against `solution/java` | Tested: `test_transcript.py` against `solution/rust` | Reference only |
| Stateless handles wey stay tied to caller across replicas (M1) | Tested: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Tested: same script through `npm test` | Tested: same script against `solution/dotnet` | Tested: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Tested: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Reference only |
| Check version for every request on stdio (M2) | Tested: `17 test_protocol.py` | Tested, with workaround wey get label: SDK 2.4.0 `serveStdio` check only the first request. See the [TypeScript card](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Tested: `17 test_protocol.py` | Tested: `17 test_protocol.py` | Tested: `17 test_protocol.py` | Reference only |
| SDK client pin the revision (`ProtocolVersion`, nullable structured output, content with annotation) | Tested: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Tested: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Tested: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | UNVERIFIED: the Java card show the modern client, but na only the server and URL client get tests | Tested: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Reference only |
| Fallback for old peer, guard against silent downgrade, unsupported versus failed (lesson 3.20) | Tested: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tests, including checks for dated remote evidence | Tested: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` cases, including permission error wey no ever downgrade and bad `structuredContent` | Tested: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 checks; the SDK fallback on stdio `-32010` probe error, so the lab wrapper no gree am | Tested: [`solution/java`](solution/java/README.md), 19 JUnit tests on SDK 2.2.0 modern API; no automatic fallback, so na explicit opt-in for downgrade and strict client go fail loudly | Tested: [`solution/rust`](solution/rust/README.md), 13 `cargo test` cases; `Discover` no gree `-32010`, `Auto` fallback | Reference only |
| Upstream conformance, `0.2.0-alpha.12` for `c37eec8` | Tested: 32 required SDK client scenarios and negative controls for both roles for [`conformance.yml`](../../../../.github/workflows/conformance.yml). The reference fixture pass 37/37 required server scenarios without baseline; dis no certify canonical basket server, wey still get 29 checks labelled `not implemented in lesson scope`. [One client harness mock na explicitly legacy](../../.github/conformance/README.md#sdk-client-and-negative-client) | No build am: na design choice to use one canonical language | No build am: na design choice to use one canonical language | No build am: na design choice to use one canonical language | No build am: na design choice to use one canonical language | Reference only |

## Interaction patterns

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, fresh request ID, opaque state wey dey tied (M7) | Tested: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Tested: `npm test` runs `18 test_protocol.py` | Tested: `18 test_protocol.py` against `solution/dotnet` | No build am: the Java 3.18 sample na URL-mode client only | No build am: no Rust 3.18 sample; the [Rust card](cards/rust.md) name the MRTR-aware response types | Reference only |
| Unknown `resultType` reject am; if e no dey, e mean complete only for earlier peers (M8) | Tested: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | No build am | No build am | Tested: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) rewrite one `resultType` | No build am | Reference only |
| URL-mode elicitation: exact destination, consent, no prefetch, retry to get the outcome (m11) | Tested: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | No build am | No build am | Tested (client parity): `UrlClientTest` and `parity_check.py` | No build am | Reference only |
| `subscriptions/listen`: ack, filter, listen again, no replay; progress for the call stream (M4, M9) | Tested: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | No build am: the brief ask for TS or Python | No build am | No build am | No build am | Reference only |
| Private cache across authorization contexts; `listChanged` invalidate am once (m5) | Tested: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Tested: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | No build am | No build am | No build am | Reference only |

## Extensions

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stable) with text fallback | No build am | Tested: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | No build am | No build am | No build am | Reference only |
| Tasks (Beta): opt-in, poll, `tasks/update`, cancel, caller binding, restart (M6) | Tested: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | No build am | Tested: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) with `ModelContextProtocol.Extensions.Tasks` | Expected unsupported: Java SDK 2.2.0 modern API no get Tasks | No build am | Reference only |
| Extension negotiation with and without the extension (m1) | Tested: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | No build am | Tested: `SelfTest.cs` | Expected unsupported: no Java extension test am | No build am | Reference only |
| Events (Beta) optional | Tested: `test_events.py` | No build am | No build am | No build am | No build am | Reference only |
| Enterprise-Managed Authorization and client credentials (Stable) | Tested: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), core contract only | No build am | No build am | No build am | Reference only |

## Transport, gateway, and authorization

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` match the body; `400` with `-32020` (m4) | Tested: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Tested: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | No build am | No build am | No build am | Reference only |
| Projected headers no fit authorize; scope denial and step-up | Tested: `test_gateway.py` | Tested: `gateway.test.ts` | No build am | No build am | No build am | Reference only |
| W3C trace context through the hop (m2) | Tested: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tested: `gateway.test.ts` | No build am | No build am | No build am | Reference only |
| RFC 9207 `iss` check before token request (m7) | Tested: `test_gateway.py` step-up tests; `test_enterprise_auth.py` | Tested: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | No build am | No build am | No build am | Reference only |
| CIMD first, DCR as compatibility fallback (D4, m8) | Tested: `test_enterprise_auth.py` registration tests | Tested: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | No build am | No build am | No build am | Reference only |

## Remote observations

On **2026-12-05 at 01:47 UTC**, Python `mcp==2.3.0` observe the public Microsoft
Learn endpoint. The [dated captures and reproduction](remote-observations/README.md)
separate a failed modern probe from a legacy connection selected explicitly.

| Remote behavior | Evidence and status |
| --- | --- |
| July `server/discover` | Observed unsupported: HTTP 200 carry `-32601`. The strict client refuse downgrade; no evidence confirm July support. |
| Legacy initialization and catalog listing | Observed: separate connection negotiate **2025-06-18** and list three public tools. No tool get called. |
| Authorization, subscriptions, extensions and tool execution | UNVERIFIED: na metadata only; nobody test advertised capabilities. |
| Foundry Toolbox hosted endpoints | UNVERIFIED: nobody use project endpoint or credentials. [3.16](../16-foundry-toolbox/README.md) and [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) still get their caveats; their clients use local fixtures for CI. |
| Inspector, VS Code and other interactive hosts | UNVERIFIED by dis observation: e use Python SDK client, no be those hosts. |

The local `RemoteObservationTests` check dese captures without contacting
Microsoft Learn, even include one negative claim wey no prove say July
support. One hosted endpoint fit change by itself, separate from im SDK or these
snapshots; no turn wetin you observe into protocol guarantee.

## How to update dis page

1. Add or change one cell only if sample CI runs one test, or if you state one
   UNVERIFIED reason.
2. Record the date and the SDK pins wey you check.
3. If one SDK add feature wey **dem expect say e no go support**, change the cell
   only after one test pass.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->