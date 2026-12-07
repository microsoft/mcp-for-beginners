# Capability matrix: what each language proves

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This page shows which MCP `2026-07-28` behaviors this course proves in each
language, and how. Every cell is one of these:

- **Tested**: a test in sample CI exercises the behavior and fails for the
  right reason. The cell names the test.
- **Expected unsupported**: the pinned SDK doesn't offer the feature. That's a
  known limit, not a failure.
- **Not built**: the course has no sample for this pair. The cell gives the
  reason.
- **UNVERIFIED**: there's a sample or snippet, but no test in this repository
  executes the behavior. The cell gives the reason.

Go is a reference column only. The course has no Go track, so no Go cell is
assessed. See the [Go and Ruby reference notes](cards/reference-go-ruby.md).

Last checked on 2026-12-05 against the pins in [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 with Node adapter 2.1.2, C# 2.4.1, Java
2.2.0, and Rust `rmcp` 3.12.1. All "Tested" cells passed in a local sample CI
run on 2026-12-04 and 2026-12-05.

> [!IMPORTANT]
> This matrix doesn't promise every cell. Java 2.2.0's modern API has no Tasks
> support, two hosted Foundry endpoints don't attest a wire revision, and the
> course has no Go module. Re-baseline this page only against a tagged stable
> MCP revision.

## Core protocol

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| Shared nine-step wire transcript: discovery, `_meta`, `-32022`, `tools/list` as the first modern request, identity optional | Tested: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) against `solution/python` | Tested: `npm test` runs `test_transcript.py` against `solution/typescript` | Tested: `test_transcript.py` against `solution/dotnet` | Tested: `test_transcript.py` against `solution/java` | Tested: `test_transcript.py` against `solution/rust` | Reference only |
| Stateless handles bound to the caller across replicas (M1) | Tested: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Tested: same script through `npm test` | Tested: same script against `solution/dotnet` | Tested: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Tested: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Reference only |
| Per-request version check on stdio (M2) | Tested: `17 test_protocol.py` | Tested, with a labelled workaround: SDK 2.4.0 `serveStdio` checks only the first request. See the [TypeScript card](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Tested: `17 test_protocol.py` | Tested: `17 test_protocol.py` | Tested: `17 test_protocol.py` | Reference only |
| SDK client pins the revision (`ProtocolVersion`, nullable structured output, annotated content) | Tested: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Tested: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Tested: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | UNVERIFIED: the Java card shows the modern client, but only the server and the URL client have tests | Tested: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Reference only |
| Old-peer fallback, silent-downgrade guard, unsupported versus failed (lesson 3.20) | Tested: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tests including dated remote-evidence checks | Tested: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` cases, including a permission error that never downgrades and a bad `structuredContent` | Tested: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 checks; the SDK falls back on a stdio `-32010` probe error, so the lab wrapper refuses it | Tested: [`solution/java`](solution/java/README.md), 19 JUnit tests on SDK 2.2.0's modern API; no automatic fallback, so the downgrade is an explicit opt-in and a strict client fails loudly | Tested: [`solution/rust`](solution/rust/README.md), 13 `cargo test` cases; `Discover` refuses `-32010`, `Auto` falls back | Reference only |
| Upstream conformance, `0.2.0-alpha.12` at `c37eec8` | Tested: 32 required SDK client scenarios and negative controls for both roles in [`conformance.yml`](../../../../.github/workflows/conformance.yml). The reference fixture passes 37/37 required server scenarios without a baseline; this does not certify the canonical basket server, which retains 29 checks labelled `not implemented in lesson scope`. [One client harness mock is explicitly legacy](../../.github/conformance/README.md#sdk-client-and-negative-client) | Not built: one canonical language by design | Not built: one canonical language by design | Not built: one canonical language by design | Not built: one canonical language by design | Reference only |

## Interaction patterns

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, fresh request ID, opaque bound state (M7) | Tested: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Tested: `npm test` runs `18 test_protocol.py` | Tested: `18 test_protocol.py` against `solution/dotnet` | Not built: the Java 3.18 sample is a URL-mode client only | Not built: no Rust 3.18 sample; the [Rust card](cards/rust.md) names the MRTR-aware response types | Reference only |
| Unknown `resultType` rejected; absent means complete only for earlier peers (M8) | Tested: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Not built | Not built | Tested: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) rewrites one `resultType` | Not built | Reference only |
| URL-mode elicitation: exact destination, consent, no prefetch, retry for the outcome (m11) | Tested: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Not built | Not built | Tested (client parity): `UrlClientTest` and `parity_check.py` | Not built | Reference only |
| `subscriptions/listen`: ack, filter, re-listen, no replay; progress on the call stream (M4, M9) | Tested: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Not built: the brief asks for TS or Python | Not built | Not built | Not built | Reference only |
| Private cache across authorization contexts; `listChanged` invalidates once (m5) | Tested: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Tested: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Not built | Not built | Not built | Reference only |

## Extensions

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stable) with a text fallback | Not built | Tested: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Not built | Not built | Not built | Reference only |
| Tasks (Beta): opt-in, poll, `tasks/update`, cancel, caller binding, restart (M6) | Tested: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Not built | Tested: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) with `ModelContextProtocol.Extensions.Tasks` | Expected unsupported: Java SDK 2.2.0's modern API has no Tasks | Not built | Reference only |
| Extension negotiation with and without the extension (m1) | Tested: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Not built | Tested: `SelfTest.cs` | Expected unsupported: no Java extension exercises | Not built | Reference only |
| Events (Beta) elective | Tested: `test_events.py` | Not built | Not built | Not built | Not built | Reference only |
| Enterprise-Managed Authorization and client credentials (Stable) | Tested: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tested: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), core contract only | Not built | Not built | Not built | Reference only |

## Transport, gateway, and authorization

| Behavior | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` match the body; `400` with `-32020` (m4) | Tested: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Tested: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Not built | Not built | Not built | Reference only |
| Projected headers never authorize; scope denial and step-up | Tested: `test_gateway.py` | Tested: `gateway.test.ts` | Not built | Not built | Not built | Reference only |
| W3C trace context through the hop (m2) | Tested: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tested: `gateway.test.ts` | Not built | Not built | Not built | Reference only |
| RFC 9207 `iss` check before the token request (m7) | Tested: `test_gateway.py` step-up tests; `test_enterprise_auth.py` | Tested: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Not built | Not built | Not built | Reference only |
| CIMD first, DCR as a compatibility fallback (D4, m8) | Tested: `test_enterprise_auth.py` registration tests | Tested: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Not built | Not built | Not built | Reference only |

## Remote observations

On **2026-12-05 at 01:47 UTC**, Python `mcp==2.3.0` observed the public Microsoft
Learn endpoint. The [dated captures and reproduction](remote-observations/README.md)
separate a failed modern probe from an explicitly selected legacy connection.

| Remote behavior | Evidence and status |
| --- | --- |
| July `server/discover` | Observed unsupported: HTTP 200 carried `-32601`. The strict client refused a downgrade; July support was not established. |
| Legacy initialization and catalog listing | Observed: a separate connection negotiated **2025-06-18** and listed three public tools. No tool was called. |
| Authorization, subscriptions, extensions and tool execution | UNVERIFIED: metadata only; advertised capabilities were not exercised. |
| Foundry Toolbox hosted endpoints | UNVERIFIED: no project endpoint or credentials used. [3.16](../16-foundry-toolbox/README.md) and [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) retain their caveats; their clients use local fixtures in CI. |
| Inspector, VS Code and other interactive hosts | UNVERIFIED by this observation: it uses the Python SDK client, not those hosts. |

The local `RemoteObservationTests` checks these captures without contacting
Microsoft Learn, including a negative assertion that neither proves July
support. A hosted endpoint can change independently of its SDK or these
snapshots; don't promote an observation into a protocol guarantee.

## How to update this page

1. Add or change a cell only with a test that sample CI runs, or with a stated
   UNVERIFIED reason.
2. Record the date and the SDK pins you checked.
3. If an SDK adds a feature that was **Expected unsupported**, change the cell
   only after a test passes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->