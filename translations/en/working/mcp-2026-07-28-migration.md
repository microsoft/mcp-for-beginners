# MCP 2026-07-28 migration inventory

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventory date:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**State:** inventory with layer 1 migration, layer 2 removal, and layer 3 sample outcomes;
not a repository-wide completion certificate.
Layer 1 (migration) outcomes are recorded in
[Layer 1 outcomes](#layer-1-outcomes-migration-pr). Actual deletions are recorded
in the [removal ledger](#removal-ledger) and
[Layer 2 outcomes](#layer-2-outcomes-removal-pr). New runnable examples and
remaining gaps are recorded in [Layer 3 outcomes](#layer-3-outcomes-feature-pr).

## Scope and method

Before any repository file was edited, all 13,887 tracked paths were enumerated.
Text files, including every tracked translation, were searched for the requested
version, lifecycle, Roots, Sampling, Logging, transport, Tasks, and progress
patterns. Dependency manifests were inventoried independently of keyword hits.
The inventory found 77 manifests, 160 English lesson/sample README or module
Markdown entries, 156 English files matching old or new protocol terms, and
2,896 matching translated files in 55 language directories.
These are file counts, not counts of broken samples.

The searches included `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, session stores,
sticky routing, `roots/list`, `list_roots`, `listRoots`, roots callbacks/change
notifications, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resource subscriptions, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, and client-to-server progress.
The extension set also included notebooks, scripts, manifests, and lockfiles.

Most samples have already been ported in earlier changes. A matching word is not
proof of legacy wire behavior. For example, negative tests assert that a removed
header is absent; the Apps lesson has an ordinary tool named `ping`; and Java
uses `initialize` for a key generator. None is a protocol keep-alive.

## Authoritative sources and differences from the request

Read before classifying samples:

- [Final changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Release-candidate blog](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK deprecations](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Existing migration lesson](../01-CoreConcepts/mcp-2026-07-28.md)
- [Final versioning rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Final MRTR rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks extension](https://modelcontextprotocol.io/extensions/tasks)

| Requested feature group | Verified status and implementation consequence |
| --- | --- |
| Handshake, protocol session header, protocol keep-alive | Removed from modern core; preserve negative tests and intentional compatibility documentation, not active recommended use. |
| Roots, Sampling, Logging capabilities | Deprecated, not removed; earliest eligible removal is a revision on or after 2027-07-28. Do not introduce them in new examples. |
| Sampling replacement | The normative registry recommends direct provider APIs. MRTR changes delivery of the still-deprecated Sampling payload; it does not make Sampling an active, non-deprecated feature. Prefer existing direct-provider examples. |
| Elicitation | Use MRTR. Final `inputRequests` values contain `method` and `params`; do not copy the RC blog's obsolete `type`/`schema` shape. |
| Roots replacement | Use explicit tool arguments, resource URIs, or server configuration. An embedded Roots request is compatibility support, not the preferred new design. |
| Request metadata | Protocol version and client capabilities are required; client identity is SHOULD, not MUST. Send identity in these examples. It is not authentication. |
| Discovery and HTTP routing | Implement discovery; mirror method and protocol version in HTTP headers. `Mcp-Name` applies to named operations, not indiscriminately to every RPC. |
| Results and cache hints | Ordinary core results use `complete`; MRTR uses `input_required`. Cacheable completed discovery/list/read results require `ttlMs` and `cacheScope`; not every result is cacheable. |
| Tasks | The extension introduces `resultType: "task"`. Preserve it rather than forcing every response to `complete`. Use get/update/cancel; removed list/result operations are not replacements. |
| Notifications and streaming | Use opted-in POST-response subscriptions for changes. Progress is server-to-client and request-scoped. No standalone GET or event replay/resumption. |
| Logs | Prefer language logging to stderr and OpenTelemetry. Per-request protocol logging remains deprecated compatibility behavior, not a new observability example. |
| Authorization and schemas | Validate a present issuer before code redemption; bind credentials to issuer; prefer CIMD/pre-registration over DCR. Use actual JSON Schema 2020-12 support, including local references and bounded validation. |
| Literal zero-match audit | Incompatible with retained translations, the required historical migration report/callouts, negative tests, and valid embedded compatibility payloads. Report raw matches and classify each exception; do not delete useful tests or rewrite history to manufacture zero. |

The deprecated registry's statement that no features have been removed *under
the lifecycle policy* does not negate the breaking removals in the changelog.
The final specification, not the historical release-candidate blog, governs.

## SDK support

Release notes were checked rather than inferring protocol support from a major
version. The support floor and the repository's tested/pinned target are separate.
Retain the current targets required by [AGENTS.md](../AGENTS.md), rather than
downgrading already-migrated samples to a first supporting release.
No sample is LEGACY merely because a local compiler or package mirror is missing.

| SDK | First stable support established by release evidence | Existing repository target | Caveats |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Use `MCPServer` and modern `Client`; inspect actual discovery traffic. |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) and matching modular packages | 2.4.0; Node adapter 2.1.2 | Old monolithic/legacy adapter is not the target. Packages have independent adapter versions. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verify discovery/per-request negotiation, not just package references. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Use `io.modelcontextprotocol.modern`. Release notes explicitly say modern client extensions are not yet supported. |
| Spring AI | [2.1.0 verified supporting release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicit `MODERN` is present in server configurations. Earliest supporting release not independently established. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` alone still selects the legacy lifecycle; use explicit discovery lifecycle. |
| Inspector | [2.17.0 current stable](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | The release includes security fixes. Do not substitute an older mirror default. |

## Sample inventory and decisions

Paths with braces enumerate sibling folders, not additional unexamined projects.
`ok` means no active forbidden use identified in the static inventory; execution
remains **UNVERIFIED** until recorded below. A supporting SDK version is not a
claim that every optional extension is implemented. Shared test manifests inherit
their owning sample's SDK; cloud SDK-only examples are not MCP server SDKs.

| file/folder | lesson | language/SDK | features used | status (removed/deprecated/ok) | does the SDK support 2026-07-28? (Y/N + version) | decision (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Security | TypeScript modular SDK | Modern HTTP, CIMD, issuer checks, explicit DCR compatibility | ok | Y, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | First server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ok | Y, 2.4.0 / 2.1.0 with Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Modern discovery and calculator calls | ok | Y, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Client listings | C#, Java, Python, TypeScript | Modern client examples covered by suites | ok | Y, owning suite pins | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Orphan client listing | Rust | Legacy `serve()` and nonexistent sibling calculator path | removed | Y, rmcp 3.12.1 supports replacement | REMOVE: done in layer 2; duplicate of runnable Rust solution |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model client | C#, Java, Python, Rust, TypeScript | Direct provider integration and tool dispatch | ok | Y, owning manifests use current targets | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Host configuration | Launch local calculator | ok | Y, referenced modern servers; host support separate | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern local transport | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Current modular server but obsolete package description | ok | Y, 2.4.0 | MIGRATE: correct specification label and verify executable. **Done in layer 1:** `package.json` description now says 2026-07-28; build, raw stdio wire and Inspector 2.17.0 verified (see outcomes) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Request-scoped progress and stateless calls | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Modern client, MODERN server, progress | ok | Y, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicit discovery, stateless HTTP | ok | Y, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Toolkit assignment | Python listing | Calculator square-root tool | ok | Y, referenced Python 2.3.0 solution | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Advanced server | Python/TypeScript | Schemas and low-level tool handlers | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Local bearer auth | Python/TypeScript | Protected modern endpoint | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT lab | JWT libraries, no MCP SDK | Token verification exercises | ok | Y via accompanying modern auth samples; no standalone MCP dependency | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Scoped authentication | Python/TypeScript | JWT access tokens and modern tools | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Client-owned model requests | Python | MRTR embedding deprecated Sampling, provider callback, direct-LLM comparison | deprecated | Y, 2.3.0; not an unsupported-SDK exception | REMOVE: done in layer 2; direct-provider and elicitation replacements linked |
| `03-GettingStarted/14-sampling/solution/python` | Product-description assignment | Python | Same deprecated Sampling payload via MRTR | deprecated | Y, 2.3.0 | REMOVE: done in layer 2; useful learning points retained in replacement note |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI resources, sandboxed host, app tool calls | ok | Y, core 2.4.0; ext-apps 2.0.4 | KEEP; distinguish application tool name from removed core RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps launcher | npm wrapper | Launch child project | ok | Y through child manifest | KEEP |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | Toolbox discovery against external service | ok | Y, MCP 2.3.0; live service unverified | KEEP |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculators | All six main languages | Tools, discovery, modern transports | ok | Y, current target pins | KEEP |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Shared checks | C#, Node, Python | Positive modern behavior and negative removed-method assertions | ok | Y, owning sample pins | MIGRATE only tests coupled to changed/removed samples; retain negative assertions |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Practical deployment | C#/Aspire | Modern HTTP and service defaults | ok | Y, MCP 2.4.0; infrastructure projects have no MCP dependency | KEEP |
| `04-PracticalImplementation/samples/java/containerapp` | Content safety | Java/LangChain4j | Modern tool calls and external safety provider | ok | Y, modern client configured; provider requires credentials | KEEP |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Practical servers | JavaScript, TypeScript, Python | Modern tools/resources/prompts | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `04-PracticalImplementation/pagination` | Pagination | Python | Bounded listing and cursors | ok | Y, shared Python 2.3.0 suite | KEEP |
| `05-AdvancedTopics/samples` and root requirements | Shared advanced suite | Python | Explicit handles, MRTR elicitation, progress, direct provider, queue transport | ok | Y, 2.3.0 | KEEP; extend language coverage separately |
| `05-AdvancedTopics/mcp-root-contexts` | Explicit context | Python shared suite | Explicit arguments/resources and authorized handles, not Roots capability | ok | Y, 2.3.0 | KEEP: already a useful replacement |
| `05-AdvancedTopics/mcp-sampling` | Direct provider generation | Python shared suite | Provider Responses API, not protocol Sampling | ok | Y, 2.3.0 | KEEP: registry-recommended replacement |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERN protected server | ok | Y, 2.2.0 / 2.1.0 | KEEP |
| `05-AdvancedTopics/web-search-mcp` | Web search | Python shared suite | Search tools and direct provider calls | ok | Y, 2.3.0 | KEEP |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent integration | Python/notebook | Local MCP bridge and cloud boundary | ok | Y, shared 2.3.0 pin; live service unverified | KEEP |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosted agent | Provider/agent SDKs | External toolbox approval and tool search | ok | No direct MCP server SDK; external protocol unverified | KEEP, explicitly retain service-version caveats |
| `06-CommunityContributions/samples/python` | CSV contribution | Python | Modern tools and bounded CSV input | ok | Y, 2.3.0 | KEEP |
| `07-LessonsfromEarlyAdoption/samples/python` | Early adoption scenarios | Python | Modern tools and provider-isolated tests | ok | Y, 2.3.0 | KEEP |
| `08-BestPractices/samples/python` | Best practices | Python | Tool validation, bounded behavior, modern metadata | ok | Y, 2.3.0 | KEEP |
| `08-BestPractices/reliability-sidecars/python` | Reliability sidecar | Python, no MCP dependency | Application-level retries and idempotency | ok | No wire SDK; usable alongside modern servers | KEEP |
| `09-CaseStudy/docs-mcp/solution/python` | Documentation retrieval | Python | Modern documentation tools and study plans | ok | Y, 2.3.0 | KEEP |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor docs | Host configuration | External server in VS Code | ok | External host/server behavior unverified | KEEP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` and root pyproject | Workflow labs | Python | Browser/weather/GitHub tools, discovery, explicit approvals | ok | Y, 2.3.0 | KEEP |
| `11-MCPServerHandsOnLabs/solution` and requirements-test | Database/RAG labs | Python | Modern tools, MRTR, deprecated protocol logging call | deprecated | Y, 2.3.0 | MIGRATE log emission to stderr and update dependent checks/docs. **Done in layer 1:** `sales_summary` logs to stderr via `logging`; wire test, five lab READMEs and `VALIDATION.md` updated (see outcomes) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` English lesson prose | Curriculum | Documentation and inline snippets | Current explanations plus historical/deprecation references | ok | Apply owning SDK table to snippets | MIGRATE residual recommendations/navigation only; preserve accurate warnings |
| `01-CoreConcepts/mcp-2026-07-28.md` | What's changed | Historical comparison | Intentional before/after wire examples | ok | Not an executable legacy sample | KEEP; never delete |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historical evidence | Documentation | Earlier revisions and recorded limitations | ok | Not runnable samples | KEEP history; append current outcomes |
| `translations/**`, `translated_images/**` | Generated curriculum | Generated copies | Older protocol references, including already-removed English lessons | deprecated/removed references | Do not infer SDK support from translated prose | KEEP untouched; regenerate from affected English sources |

There are no confirmed unsupported-SDK LEGACY samples in this initial inventory.
Do not add a false legacy banner to a modern-capable SDK because execution fails
on this machine. Missing feature support belongs in the gap table.

## Removal ledger

Layer 2 deletes the following files from the layer 1 base. Paths below are
historical records, not links to files that no longer exist. The protected
what's-changed lesson and generated translations are unchanged.

| Actual removal or retained area | Reason | What replaces it |
| --- | --- | --- |
| DELETE `03-GettingStarted/02-client/client_example_rust.rs` | Legacy lifecycle; duplicates the runnable, modern Rust client and has no independent manifest/test entry; references a nonexistent sibling server | [Modern Rust solution](../03-GettingStarted/02-client/solution/rust/README.md); client lesson retains that link and adds a replacement note |
| DELETE `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport is modern but Sampling remains deprecated; the direct-provider comparison duplicates existing generation teaching | [Direct-provider model clients](../03-GettingStarted/03-llm-client/README.md), [direct generation](../05-AdvancedTopics/mcp-sampling/README.md), and [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| DELETE `03-GettingStarted/14-sampling/solution/README.md` and `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Product assignment repeats the same deprecated capability and depends on the deleted provider helper | [Lesson replacement note](../03-GettingStarted/14-sampling/README.md); no duplicate assignment or broken future sample link |
| REMOVE tutorial sections and snippets from `03-GettingStarted/14-sampling/README.md` | The old text incorrectly presented MRTR as making Sampling current | Short replacement note at the existing route, with direct-provider/current elicitation and normative deprecation/changelog links |
| DELETE `03-GettingStarted/tests/python/test_sampling.py`; replace only capability-independent protection checks | Sample-specific catalog/provider checks no longer have an owning sample; deleting unrelated continuation protection would regress coverage | [Test-only elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regressions](../../../03-GettingStarted/tests/python/test_mrtr.py), and existing [direct-provider tests](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` retains authenticated-subject binding |
| Standalone Roots/Sampling lesson folder names in Module 05 | Not removal candidates: content already teaches explicit context/direct APIs | Keep current replacements and clarify deprecation notes |
| Apps application tool named `ping` | Not a removed core RPC; ordinary `tools/call` names are application-defined | Keep Apps functionality; clarify or rename only if needed to avoid confusion |

Removed 15 files in total: the Rust listing, 13 lesson-14 code/documentation
files, and the Sampling test file. The lesson route remains a short note.
No SDK versions changed; removing two obsolete manifests isn't a version bump.

Inbound navigation repairs cover root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, the client and advanced-server lessons, Apps
navigation, shared Python test documentation, and the current `changelog.md`
entry. Historical changelog/audit path mentions remain as history, not active
links or instructions. `.github/samples.json` no longer registers either
deleted sample, documentation snippet checks no longer expect Python fences
in the replacement note, and CI selection regressions reject retired roots.

Continuation integrity, expiry, request/caller binding, and identical replay
remain covered through real SDK elicitation. The test-only fixture isn't a
new gap sample, production approval system, or replacement for layer 3.

## Curriculum map

Languages describe runnable source or demonstrated snippets, not translations.
Module 03 normally supports Python, TypeScript, C#, Java, and Rust; its JavaScript
calculator is also a first-class example. Module 05 is mostly Python plus Java
OAuth and Python/C# hosted agents. Language omissions below are not SDK failures.

| Module/lesson | Concepts | Languages or form |
| --- | --- | --- |
| 00 Introduction; glossary | Hosts, clients, servers, terminology | Conceptual |
| 01 Core concepts; what's changed | Tools/resources/prompts, metadata, discovery, historical diff | Python, JavaScript, C#, Java snippets; migration diagrams |
| 02 Security; security controls; best-practices and quick-reference pages | Authorization boundaries, prompt injection, trust, scopes | Concepts, TypeScript CIMD sample |
| 02 Azure Content Safety and implementation guide | Provider safety boundary | Concepts linked to practical samples |
| 03.01 First server | Tools and transports | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Discovery, tool listing/calling | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Client-owned direct provider integration | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host configuration | JSON and runnable server links |
| 03.05 Stdio | Local process transport, stderr discipline | Python, TypeScript, C# |
| 03.06 HTTP streaming | Stateless HTTP, request-scoped progress | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/model experiments | Python assignment and host guidance |
| 03.08 Testing | Wire assertions and provider mocks | Shared Python, Node, C#, Java, Rust suites |
| 03.09 Deployment | Stateless deployment and authorization | Conceptual |
| 03.10 Advanced | Low-level tools and validation | Python, TypeScript |
| 03.11 Simple auth | Bearer/JWT access tokens, scopes | Python, TypeScript |
| 03.12 Hosts | Host-specific configuration | JSON and guidance |
| 03.13 Inspector | Tool discovery, execution, debugging | Inspector commands |
| 03.14 Sampling replacement note | Direct-provider and elicitation pointers; deprecated tutorial removed in layer 2 | Reference only; no runnable Sampling demo |
| 03.15 Apps | UI resource, tools, sandboxed host | TypeScript only |
| 03.16 Foundry Toolbox | External toolbox tools | Python; cloud required |
| 03.17 Stateless core | Discovery, metadata, explicit handles, round-robin listeners, private cache hints | Python, TypeScript, C# |
| 03.18 Multi-round-trip input | Elicitation, user decisions, protected state, retry IDs, replay limits | Python, TypeScript, C# |
| 03 Calculators | Tool implementations, errors, modern wire checks | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Practical implementation; pagination | Tools/resources/prompts, content safety, deployment, paging | Python, TypeScript, JavaScript, C#, Java; paging in Python |
| 05.01 Integration | Provider boundaries | Shared Python |
| 05.02 Multimodal | Typed image/audio/text content | Shared Python |
| 05.03 OAuth | OAuth-protected modern MCP | Java/Spring AI |
| 05.04 Explicit context | Allowlisted arguments, resource URIs, expiring handles | Shared Python |
| 05.05 Routing | Application routing; header guidance | Shared Python; no runnable header gateway |
| 05.06 Direct generation | Direct provider API, budgets, failure handling | Shared Python |
| 05.07 Scaling | Replicas and application state | Conceptual; no runnable round-robin example |
| 05.08 Security | Per-operation authorization | Python links and guidance |
| 05.09 Web search | Provider-backed tools | Python |
| 05.10 Real-time streaming | Bounded progress/cancellation | Shared Python; no runnable subscription example |
| 05.11 Real-time search | Context-aware queries | Shared Python |
| 05.12 Entra | Identity and authorization | Guidance; cloud boundary |
| 05.13 Foundry agent integration | MCP bridge and provider isolation | Python/notebook |
| 05.14 Context engineering | Context budgets and retrieval | Shared Python |
| 05.15 Custom transport | In-process queue carrying actual MCP messages | Python |
| 05.16 Protocol features | Discovery, MRTR elicitation, progress, cache hints | Shared Python |
| 05.17 Adversarial agents | Shared tools, opposing reasoning roles | Shared Python |
| 05.18 Hosted agent | Toolbox discovery, approvals, tool search | Python, C#; cloud required |
| 06 Community | Contribution design and bounded CSV tools | Python |
| 07 Early adoption; Microsoft servers | Scenario tradeoffs and host/service boundaries | Python scenarios and conceptual guidance |
| 08 Best practices; reliability sidecars | Validation, retries, idempotency, cancellation | Python |
| 09 Case-study index | Production patterns and caveats | Conceptual |
| 09 Azure DevOps/YouTube | External automation and write approval | Conceptual/external |
| 09 API Management | API-to-tool gateway | External/cloud guidance |
| 09 Docs MCP, scenarios 1-3 | Retrieval, study plans, editor integration | Python and host configuration |
| 09 Publora | Remote publishing and authorization | External service guidance |
| 09 Travel agents | Agent orchestration | External sample guidance |
| 10 Lab 1 | Models and hosts | Toolkit configuration |
| 10 Lab 2 | Browser tools and model client | Python |
| 10 Lab 3 | Weather server and Inspector | Python |
| 10 Lab 4 | Authorized GitHub/VS Code automation | Python |
| 11.00 Introduction | Database integration | Python shared retail solution |
| 11.01 Architecture | Repository/provider boundaries | Python shared retail solution |
| 11.02 Security | Store authorization and tenancy | Python shared retail solution |
| 11.03 Setup | Dependencies and local services | Python, SQL, containers |
| 11.04 Database | Schema, row security, vectors | SQL |
| 11.05 MCP server | Modern lifecycle and MRTR | Python |
| 11.06 Tools | Bounded retail queries | Python |
| 11.07 Semantic search | Embedding boundary and retrieval | Python, PostgreSQL/pgvector |
| 11.08 Testing | Protocol and database integration | Python |
| 11.09 VS Code | Local host configuration | JSON |
| 11.10 Deployment | Protected remote boundary | Guidance; local sample is stdio |
| 11.11 Monitoring | Application logs and metrics | Python; protocol logging needs migration |
| 11.12 Best practices | Authorization, failure handling, operations | Python shared solution |
| 12 Tooling; 12.01 Copilot app | Host setup and tool approval | Configuration and guidance |

## Gap analysis

P1 is core server/client correctness and replacement of removed teaching.
P2 is optional extensions, operational depth, and additional language parity.
P3 is supplementary pedagogy. Proposed paths are not links until they exist.
A whole-repository source search found no explicit runnable `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, or JSON Schema `2020-12` exercise.
Implicit SDK support is not the same as a lesson exercising that feature.

| concept | currently covered? (where) | gap | proposed sample | target module | languages | priority (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Stateless requests and explicit handles | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages; distributed persistence remains out of scope | Shared application store, explicit basket handle, two listeners, no affinity | 03 | Python, TypeScript, C# | P1 |
| Discovery and version selection | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages; exact Python pins verified in CI | Real STDIO discovery, unsupported opening-version errors, HTTP recovery, modern-only SDK clients | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), added in layer 3 | Closed for three languages; exact Python pins verified in CI | Non-sensitive user input, accept/decline/cancel, protected state, exact echo and fresh IDs | 03 | Python, TypeScript, C# | P1 |
| Roots replacement | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages | Allowlisted document keys as ordinary arguments; no arbitrary paths or Roots capability | 03 | Python, TypeScript, C# | P1 |
| Sampling replacement | Direct provider clients in 03.03; generation in 05.06; [replacement note](../03-GettingStarted/14-sampling/README.md) | Closed by reuse and new cross-language user-input/context links | No duplicate Sampling payload sample; MRTR doesn't undeprecate Sampling | 03 and 05 | Existing Python, TypeScript, C#, Java, Rust clients | P1 |
| Change subscriptions | Prose in protocol/streaming lessons | No runnable opt-in stream, acknowledgement, notification tagging, disconnect cleanup | `mcp-subscriptions` | 05 | Python, TypeScript, C# after source verification | P2 |
| Tasks extension | Core-concepts and migration lesson prose | No runnable durable task/get/update/cancel lifecycle | `mcp-tasks` with explicit extension negotiation and terminal errors | 05 | Python, TypeScript, C# after source verification; Java 2.2 modern client extension gap confirmed | P2 |
| MCP Apps | Runnable TypeScript server/host in 03.15 | Python/C# parity and host matrix | Extend existing lesson, not another TypeScript copy | 03.15 | Python, C# only if extension SDK APIs verified | P2 |
| Cache scope and routing headers | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway and wire checks | Header consistency/private zero-TTL hints covered; cache-hit isolation still deferred | No cache implementation or claim of tested cache reuse | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry and stderr | Stderr loggers and monitoring prose | No trace-context propagation exercise; retail still emits deprecated protocol logs | `mcp-observability`, explicit `_meta` context plus stderr capture | 05 | Python, TypeScript, C# after source verification | P2 |
| Authorization hardening | TypeScript CIMD sample and issuer tests | Additional language parity; external auth service cannot be assumed tested | Extend existing auth lesson rather than duplicate it | 02 | Python, C# after verified auth SDK support | P2 |
| Full JSON Schema 2020-12 | Ordinary generated schemas | No focused `$defs`/`$ref`/composition and non-object output demonstration | `mcp-json-schema` with local-only reference resolution and validation bounds | 05 | Python, TypeScript, C# after source verification | P2 |
| Before/after migration | Protected 01 what's-changed lesson | No runnable side-by-side migration diff | Add annotated diff to existing lesson after replacement examples are proven | 01 | Python first; do not revive legacy recommendations | P3 |

## Verification plan and evidence

**Inventory completed:** full tracked-file scan, SDK manifests, English topic map,
official specification comparison, and release-note support checks.
**Layer 1 execution evidence:** recorded in
[Layer 1 outcomes](#layer-1-outcomes-migration-pr). Samples that layer 1 did not
change were not re-executed, and previous repository test claims are not fresh
evidence.

Initial environment discovery found only a Windows Store Python launcher, no
Node/npm/Java/Maven/Rust commands on PATH, and a .NET launcher with no installed
SDK reported. The Python inventory attempt did not start a Python process and
was stopped; the completed inventory used PowerShell/.NET instead.
Try isolated tool provisioning after concrete missing-tool failures, without
changing shared machine settings. Do not blame an unavailable runtime on a
sandbox or mislabel the sample LEGACY.

For each changed/new sample record: exact SDK/runtime, build/test command,
exit code, protocol/version errors, request metadata, `resultType`, cache hints,
its exposed features, and Inspector 2.17.0 outcome. Fail on deprecation warnings.
For raw HTTP validate the required headers and absence of protocol session state.
Mock provider boundaries only in tests; report live-provider checks separately.
Clean up every process started for verification.

Run local link-target and fragment validation across English and translations,
separating pre-existing translated failures from regressions. Translation files
cannot be repaired manually. External link availability is a separate network
check; a syntax-only Markdown grep is not a link checker.
Do not claim zero broken links while any category remains unchecked or failing.

## Layer 1 outcomes (migration PR)

Date: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Changes made

| Path | Change | Reason |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logs `sales_summary row_count=<n>` through Python `logging` (stderr) instead of `ctx.session.send_log_message` | The protocol Logging capability is deprecated in 2026-07-28; the SDK helper raised `MCPDeprecationWarning` (4 warnings in the baseline run) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Calls `logging.basicConfig(level=logging.INFO)` in the test server entry point | Make the stderr line observable in the wire test |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture captures stderr; `test_wire_mrtr_and_stderr_logging` asserts no `notifications/message` even with `io.modelcontextprotocol/logLevel: info`, asserts the stderr line, and asserts the retry sends no log notification | Replaces the assertion that a protocol log notification arrives |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Lesson text now says operator logs go to stderr and that protocol log notifications are not emitted; `08-Testing` shows a `-W error` pytest command | Keep the English lessons consistent with the code |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Updated rows plus a "2026-12-04 re-validation" subsection | Record the deviation and evidence |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` says 2026-07-28 (was 2025-11-25) | Stale label; the code already used `serveStdio` with `legacy: "reject"` |
| `changelog.md` | New "December 4, 2026" entry | Repository convention for significant changes |

### SDK version bumps

None. Every manifest already matches the AGENTS.md target pins (Python `mcp`
2.3.0, TypeScript 2.4.0 with Node adapter 2.1.2, C# 2.4.0 on net10.0, Java SDK
2.2.0 with Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Support floors in
the SDK table above are reported separately and nothing was downgraded.

### Entry points verified (static review, no change needed)

| Area | Evidence | Result |
| --- | --- | --- |
| TypeScript/JavaScript clients | `versionNegotiation` pinned to 2026-07-28 | Modern; no change |
| TypeScript/JavaScript stdio servers | `serveStdio(..., { legacy: "reject" })` | Modern; no change |
| TypeScript/JavaScript HTTP servers | `createMcpHandler` per-request transport | Modern; no change |
| C# | Every client sets `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP servers use `WithHttpTransport(o => o.Stateless = true)` | Modern; no change |
| Java | Every import is `io.modelcontextprotocol.modern.*`; Spring AI servers select `MODERN` | Modern; no change |
| Rust stdio servers (`01-first-server/solution/rust`, `samples/rust`) | They call `.serve(stdio())` but override `supported_protocol_versions()` to `[V_2026_07_28]` only. In rmcp 3.12.1 `serve_server_with_ct_inner` answers `server/discover`, accepts the first request with complete inline `_meta`, and rejects `initialize` because `negotiate_protocol_version` finds no version with a handshake. The inventory caution about `serve()` applies to the client side. | Modern by source reading; **UNVERIFIED by execution** (no Rust toolchain provisioned; no Rust file changed) |
| Python `docs_client.py` | Default is `PROTOCOL_VERSION` with a real `send_discover`; `--legacy-server` is opt-in for an explicit external endpoint, prints a stderr notice and is rejected for the bundled demo | Intentional compatibility option; no change |
| Python `ClientSession(*streams)` in `05-AdvancedTopics/samples/queue_transport.py` | Ran with `python -W error`: discovery lists 2026-07-28, `tools/list` and `tools/call` succeed, exit 0 | Modern; no change |
| Orphan `client_example_rust.rs`, lesson-14 Sampling folders | Not touched | Belong to the removal layer |

### Validation evidence

Host runtimes were provisioned in an isolated session folder; no shared
environment was changed. Python 3.13.17 (official NuGet package), Node 26.14.0
(SHA-256 verified against the official `SHASUMS256.txt`) and npm 11.21.3.

| Check | Command (from the stated directory) | Result |
| --- | --- | --- |
| Labs baseline before the fix | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` in `11-MCPServerHandsOnLabs/solution` | 39 passed, 1 skipped, 4 `MCPDeprecationWarning` from `server.py:99` |
| Filter catches the old code | Same command with the old `server.py` restored | 4 failed |
| Labs after the fix | Same command | 39 passed, 1 skipped, no warnings (final run 2026-12-04 16:42 UTC) |
| Labs install and compile (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | No broken requirements; exit 0 |
| TypeScript stdio build | `npm ci` then `npm run build` in `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio wire | Raw JSON-RPC over stdio | `server/discover` returns `resultType: "complete"` with `supportedVersions: ["2026-07-28"]`; `tools/list` and `tools/call` succeed; `ping` and `initialize` return -32601; stdout is pure JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` and `tools/call` | Succeeds |
| Queue transport sample | `python -W error queue_transport.py` in `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` on the 7 changed Markdown files, compared with the base | 351 findings before and after; no new findings (all pre-existing, mainly MD013/MD022/MD032 in old `changelog.md` entries) |
| Local links and fragments | Script over the 7 changed Markdown files | 80 local links checked, 0 missing, 0 bad fragments |

### UNVERIFIED items and blockers

- **Labs database tests.** One test is skipped because `TEST_DATABASE_URL` is unset. No live PostgreSQL/pgvector was available.
- **Local `httpx2` pin.** `requirements-test.txt` pins 2.17.0; the only reachable index (a stale Microsoft package proxy) tops out at 2.16.2 and `files.pythonhosted.org` fails the TLS handshake from this host. The local labs suite ran with 2.16.2. No TLS-bypass flags and no global installs were used. **Upstream CI update reported by the coordinator:** [layer 1 Linux labs job](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) installed exact `mcp==2.3.0` and `httpx2==2.17.0`; `python -m pytest -q` returned `39 passed, 1 skipped in 3.00s` at `2026-12-04T16:51:34.6614726Z`. This resolves exact-pin offline labs execution in CI, not the local mirror limitation.
- **Inspector for the labs server.** Not re-run for this change; the earlier recorded run is in `VALIDATION.md`. The stdio wire test exercises the same behavior.
- **Inspector web mode.** Inspector 2.17.0 defaults to the legacy protocol era, so ad-hoc CLI runs against modern-only servers are rejected unless `--protocol-era modern` is passed. The existing `npm run inspector` scripts and READMEs were not changed; users select the modern era in the UI. Recorded as an observation only.
- **TypeScript stdio version pinning.** `serveStdio` pins the connection to the first request's version. An invalid `protocolVersion` as the first request returns -32022, but a different version after a valid first request is not rejected. This matches the TypeScript SDK 2.4.0 migration note and is not a defect in the sample.
- **Not executed in layer 1:** Java, C# and Rust samples (no JDK/Maven, .NET SDK or Rust toolchain provisioned, and none of that code changed), plus the sample suites that layer 1 did not touch. Do not read these as support gaps or LEGACY status.
- **Repository link baseline (reported by the coordinator).** 8,375 tracked Markdown files and 36,470 local-target candidates were examined, with 56 inline-code false positives filtered. Missing local targets: English 0, generated translations 2,413 (for example `translations/ar/01-CoreConcepts/README.md:71` to `./mcp-2026-07-28-release-candidate.md`, and `translations/ar/02-Security/README.md:492` to `./mcp-security-best-practices-2025.md`). These predate this work and cannot be edited by hand. External HTTP links (54,630 occurrences) and 973 fragment-bearing links were not checked, so a repository-wide "zero broken links" claim is not made.

### Classified grep exceptions

A literal zero-match grep is intentionally not produced. Remaining hits outside
the protected migration lesson are:

- Negative assertions that `Mcp-Session-Id` is absent: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, and the Java and Rust tests.
- `05-AdvancedTopics/tests/test_advanced.py:195`, which asserts `ping` and `logging/setLevel` are rejected.
- Historical or explanatory `2025-11-25` text in `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` and `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` and `03-GettingStarted/tests/python/test_sampling.py` were present at layer 1; both are removed in layer 2.
- All `translations/` content, which is regenerated rather than edited.

### English files needing translation regeneration

Only Markdown is translated. `translations/` was not modified.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Non-Markdown changes (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) and this working report need no regeneration.

## Layer 2 outcomes (removal PR)

Date: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` at
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

The [removal ledger](#removal-ledger) records each actual deletion and its
replacement. No SDK bump, new curriculum sample, or manual translation edit.

### Validation evidence for removals

Local runtime: isolated CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, and httpx2 **2.16.2**.
The provider version is a diagnostic substitute, not the repository's
OpenAI 3.61.0 pin; see the limitation below. No manifest was downgraded.
Node 26.14.0 runs the cached Inspector 2.17.0 launcher directly, with
`MCP_CATALOG_PATH` scoped to session artifacts rather than the user's home.
All commands below run from the repository root unless stated otherwise.

| Check | Command or evidence | Result |
| --- | --- | --- |
| Targeted continuation/auth regressions | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 passed in 4.20s; no warnings |
| Surviving Module 03 Python suite | Same warning flags with `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 passed in 39.72s; real SDK stdio/HTTP, direct-provider boundary mocked, no warnings |
| Collection, dependencies, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 collected; no broken requirements; exit 0 |
| Suite selection and registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 passed; 30 executable suite roots selected; no retired sample root |
| Existing current MRTR replacement | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, seven tools, resource/prompt results, `beginner brief about weather`, three observations |
| Inspector, test-only fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repeat with `--method tools/call --tool-name list_records` | Lists `record` and `list_records`; returns an empty list, `isError: false`; exit 0 |
| Inspector, surviving MRTR server | Same `tools/list` command with `05-AdvancedTopics/samples/advanced_server.py` | Seven current tools; exit 0. Interactive elicitation was exercised by the SDK client/tests, not this CLI call |
| All English local links and anchors | Read-only `md_link_audit.py --english` from the layer 1 session, with JSON report in this session | 177 English Markdown files, 1,696 local links, 0 missing targets, 0 bad fragments; 1,061 external links not fetched |
| Whole-repository local targets | Coordinator's inline/reference PowerShell audit, after staging deletions | 8,372 Markdown files, 36,370 local destination candidates, English 0 missing; generated translations 2,468 missing |
| Protected files and deletions | `git diff --cached --exit-code` for translations, translated images, the what's-changed lesson, and both Module 05 replacement lessons; filesystem existence checks for all deleted paths | Unchanged protected content; deleted targets absent |

Coverage retained: interim `input_required` and completed results, discovery,
cache hints, unsupported-version errors, missing elicitation capability,
tampered/expired state, changed arguments, wrong-tool reuse, authenticated
subject binding, accepted/declined/cancelled input, and identical replay.
The raw authorization retries now use fresh JSON-RPC IDs. Existing negative
wire assertions for removed headers/methods remain intact.

### Remaining limits for removals

- **Markdown lint is not clean.** Default `markdownlint-cli2` on the ten
  changed Markdown files reports 757 findings versus 747 at the layer 1
  base. Only MD013 (80-column line length) appears on added lines, chiefly
  the required inventory/evidence tables; no new non-length rule failures.
  The repository requests reasonable lengths, not a hard limit. Existing
  formatting wasn't rewritten as part of this removal layer.
- **Exact local dependency set: UNVERIFIED.** The configured package proxy
  has OpenAI only through 3.60.0, so installing the unchanged
  `openai==3.61.0` requirement fails. Direct PyPI fails the TLS handshake to
  `files.pythonhosted.org`. The 47-test run uses diagnostic OpenAI 3.60.0;
  it doesn't establish the exact provider pin. No insecure TLS override,
  shared-machine setting change, or repository pin change was used.
- **Generated translations need regeneration.** The 2,468 missing local
  targets comprise the 2,413-target baseline plus **55 new stale links**:
  `translations/<language>/03-GettingStarted/02-client/README.md` still links
  to `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  The English client source now points to the runnable solution. Regenerate
  all 55 counterparts rather than hand-editing or retaining a bogus code shim.
- **Link scope.** The whole-repository regex audit does not fetch its 54,491
  external-link candidates or validate its 981 fragment-bearing candidates.
  The separate English audit validates local Markdown fragments, not all
  translated anchors or a full rendered site. Candidate counts differ from
  the initial audit because inline-code false positives are filtered earlier.
  This is zero broken English local references, not repository-wide zero.
- **Unchanged sample runtimes.** Rust, Java, and C# weren't executed locally;
  no corresponding SDK is installed and their source was not changed.
  Live provider calls and cloud authorization remain **UNVERIFIED** without
  credentials. The new fixture is test-only, not a deployable new lesson.
- **Literal zero-grep is intentionally not claimed.** Removed feature words
  survive in negative tests, historical records, deprecation explanations,
  the protected what's-changed lesson, immutable translations, and the Apps
  tool name. Active lesson-14 Sampling implementations are deleted; names
  were not obscured to manufacture a zero count.

### English sources for layer 2 regeneration

Regenerate these changed English sources in the generated languages listed
below; don't hand-edit translated files:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Reconcile or remove stale generated counterparts of these deleted sources
through the translation workflow:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

This working report and non-Markdown fixture/configuration/test files don't
need translation regeneration. Existing generated links can remain stale
until that workflow runs; they aren't disguised as fixed in this PR.

### Translation cleanup request: blocked

A follow-up requested deletion of stale translations. A tracked-path check
found **165 genuinely orphaned translated files**: the three deleted English
README paths above each have counterparts in all 55 generated languages.
The 55 translated lesson-14 root READMEs still have an English source (now
the replacement note), as do the 55 client lessons containing stale Rust
links. Those 110 files need regeneration, not whole-file deletion.

The documented Co-op Translator workflow isn't present on this branch:
`.github/workflows/` contains only `samples-ci.yml`. The repository's live
workflow list also has no translation/cleanup workflow. Consequently,
automated cleanup couldn't be run. No manual generated-file edits or
deletion-script workaround was used. Repository maintainers need to restore
the approved translation process to reconcile the 165 orphaned files and
regenerate the affected sources; this PR doesn't claim that happened.

## Layer 3 outcomes (feature PR)

Date: 2026-12-04. New samples use the existing repository target pins rather
than downgrading to first-support floors. No generated translations are edited.

### Stateless core sample

Added [03.17](../03-GettingStarted/17-stateless-core/README.md) with Python,
TypeScript, and C# servers and SDK clients. Two independent HTTP listeners
share a bounded in-process store; a third listener forwards round-robin.
This proves cross-listener handles, not separate-process durable storage.
All listeners are loopback-only. Public teaching credentials aren't real
authentication, and `clientInfo` never supplies the owner.

| Implementation | New pins | Build/run evidence | Inspector 2.17.0, modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Five tests passed on Python 3.13.17 with `-W error`; local httpx2 was 2.16.2, so exact-pin HTTP validation is **UNVERIFIED** | `tools/list` and `tools/call create_basket` passed in the same diagnostic environment |
| TypeScript | modular client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; five tests passed on Node 26.14.0 | `tools/list` and `tools/call create_basket` passed |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 build: zero warnings/errors; five tests passed | `tools/list` and `tools/call create_basket` passed |

Commands are in each language README. The common standard-library test driver
executes actual SDK implementations and records actual SDK-client HTTP
traffic. It verifies discovery, metadata on every request, matching routing
headers, `complete`, private/zero-TTL tool-list hints, stable tool ordering,
unsupported version (`-32022`), missing metadata (`-32602`), named-header
mismatch (`-32020`), cross-replica continuation, wrong-owner denial, disallowed
document keys, idempotent additions, and local HTTP boundary rejection.
Fresh STDIO processes exercise opening-version rejection independently.

Review identified a TypeScript gateway bug masked by the test recorder's
header normalization. Direct chunked requests reproduced HTTP 500 before
the fix. The gateway now removes the incoming `Transfer-Encoding` header
alongside `Content-Length` before forwarding its buffered body with `fetch`.
The shared cross-replica test sends real chunked creation and continuation
requests directly through all three gateways, without the recorder.

Python exact-pin restore failed against the configured proxy because it stops
at httpx2 2.16.2. A secure retry against PyPI located 2.17.0 but failed the TLS
handshake to files.pythonhosted.org. Pins were not lowered and TLS verification
was not disabled. Exact-pin CI subsequently passed, as recorded below. Inspector's C# shutdown logs
include cancellation of its automatic subscription; commands exit zero.
This isn't a deprecation warning or a tested subscriptions lesson.

### Multi-round-trip sample

Added [03.18](../03-GettingStarted/18-multi-round-trip/README.md) in the same three
languages with the same SDK/runtime pins. The read-only `preview_note` tool
requests a non-sensitive style choice. Python/TypeScript show explicit retries;
C# uses the SDK's input handler. All clients wait for a decision.

| Implementation | State protection and capability handling | Build/run evidence | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, random key, caller/request binding, ten-minute TTL; explicit form-capability gate | Five tests passed with `-W error`; local httpx2 2.16.2 means exact 2.17.0 validation is **UNVERIFIED** | Modern STDIO discovery and `tools/list` passed |
| TypeScript | SDK signed codec, random key, caller/method binding, checked tool/topic, TTL; SDK gates each new input request | Build passed; five tests passed | Modern STDIO discovery and `tools/list` passed |
| C# | Ephemeral time-limited data protection, caller/method/tool/topic binding; explicit capability exception | Build: zero warnings/errors; five tests passed | Modern STDIO discovery and `tools/list` passed |

Coverage includes raw `input_required` and `complete` results, missing/URL-only
form capability, re-prompt capability checks, accept/decline/cancel, invalid
style, missing answer, modified state, expiry, different caller/topic, and
safe replay of the read-only preview. Actual SDK clients are exercised over
STDIO and HTTP, including decline/cancel/unrecognized input. Recorded HTTP
traffic proves fresh retry IDs, exact state echo, unchanged arguments,
`inputResponses`, form capabilities, metadata, and routing headers.
The Inspector runs establish discovery only, **not** interactive completion.

Python and C# reject missing form capability on every tool call. TypeScript
gates a new input request; a complete result after an existing answer doesn't
need another input capability check. No language treats state integrity as
single-use enforcement. TypeScript tokens are signed, not encrypted. All keys
are process-local; no production identity, durable nonce store, distributed
key service, or external provider is claimed tested.

### Remaining gaps and validation boundaries

- P1 implementation and primary-language parity are present. Python exact
  dependency execution remains a local environment blocker, not an SDK gap;
  exact-pin Linux CI for both new Python samples subsequently passed.
  Layer 2's Linux CI separately installed mcp 2.3.0 and passed 47 shared tests
  ([run 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  that isn't evidence for these new samples or httpx2 2.17.0.
- P2 subscriptions, Tasks, OpenTelemetry propagation, advanced JSON Schema
  exercises, cache-hit isolation, and additional Apps/auth language parity
  are deferred. Existing TypeScript Apps/CIMD examples aren't duplicated.
  Java 2.2's modern-client extension limitation remains the separately
  established release-note gap; no new unsupported-SDK claims were inferred.
- Both families are registered in the existing sample CI mechanism. Shared
  driver changes select all six samples; lesson-specific tests select the
  corresponding three language variants. The selector suite passes 53 tests.
- All eight new READMEs pass markdownlint-cli2 0.24.2 with MD013 disabled
  because this repository doesn't impose a hard line limit. Dependencies'
  `node_modules` documentation is excluded.
- English local targets and heading fragments are checked separately from
  external URLs and generated translations. The staged-source audit checked
  185 English files and 1,748 local links: zero missing targets and zero bad
  fragments; 1,087 external links weren't fetched. External HTTP availability and
  generated-translation repair remain **UNVERIFIED** here; the layer-2 cleanup
  blocker still applies. No repository-wide zero-broken-link claim is made.
- The repeated tracked-file pattern audit still finds historical explanations,
  negative tests, existing compatibility content, and generated translations.
  New servers don't implement removed operations; absence assertions in the
  shared driver are intentional. The historical inventory isn't erased to
  manufacture a literal zero-match result.

### Security follow-up

The open-issue triage found no ordinary open issue reporting a security defect.
Dependabot alerts 1599/1601 identify `python-dotenv==1.2.1` in the Python
model-client and scoped-auth solutions. A separate commit pins both to 1.2.2,
the first patched release for
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
The six focused model-client/auth tests passed with warnings as errors.
These samples load dotenv files; use of the advisory's affected rewrite APIs
wasn't found, so sample exploitability isn't asserted.

Live GitHub checks report 1599/1601 still open until this fix reaches the default
branch and is rescanned. Alerts 1602/1603 are now fixed after the lesson-14
removal reached main; 1310 is already fixed. No alerts were manually dismissed.

The final npm restore also exposed two transitive `cross-spawn` advisories in
both new TypeScript lockfiles: critical
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
and high [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Both affect the resolved 7.0.6 and are patched in 7.1.0. The sample clients
launch fixed executables rather than accepting arbitrary commands; the
dependency finding isn't a claim of a demonstrated sample exploit.

The configured npm mirror lacks 7.1.0 and direct npm registry TLS failed.
Following the existing lesson-3.05 convention, both new manifests now override
`cross-spawn` with the upstream 7.1.0 release archive at immutable commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. The annotated release tag was checked
through GitHub; its tag isn't GPG-verified. npm generated the lock entries and
SHA-512 integrity values, and `npm ci` verified the archive. `npm ls cross-spawn`
reports only 7.1.0 in each sample. Both builds and all ten TypeScript tests
passed again. MCP SDK pins are unchanged.

A subsequent `npm audit --json` failed with HTTP 429 at the configured audit
proxy. The second sample's duplicate audit wasn't attempted after that rate
limit. Therefore a fresh full npm audit is **UNVERIFIED**, not a zero-vulnerability
claim; the two specific advisory ranges and patched upstream version were
verified independently with GitHub.

### CI evidence after opening the feature PR

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
completed successfully at revision `271314b463f09e460101b68ab10130c1373491f5`,
before the separate cross-spawn follow-up. All six new sample jobs passed.
The Python stateless job `145239511138` installed `httpx2==2.17.0` and passed
five tests in 5.978s; MRTR job `145239511018` installed the same exact pin and
passed five tests in 9.536s. This resolves exact-pin execution for those
unchanged Python sources without disguising the local mirror limitation.
The shared Python job `145239515462` installed dotenv 1.2.2 and passed 47 tests.
The subsequent dependency-only TypeScript changes were rebuilt and retested
locally; this earlier CI run isn't evidence for their final lockfiles.

### English sources for layer 3 regeneration

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

The working report and code/configuration/test files don't require translation.
The removal layer has already merged via PR 1353; the feature PR targets main
without rebasing or including those deletions again.

## PR separation and translation regeneration

1. `chore(samples): migrate to MCP spec 2026-07-28`: this inventory, residual
   migrations, dependent tests/docs, and actual validation evidence.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: approved-scope
   removals, replacement notes, links and suite registrations; enumerate reasons.
3. `feat(samples): add MCP 2026-07-28 samples`: P1 samples first, one commit per
   new sample, runnable language parity, then P2 only where supported and verified.

Each PR must include its relevant tables, actual version changes (including
"none" if pins already match), execution evidence, unresolved gaps, and the
exact English files requiring translation regeneration.
Later PRs depend on the preceding layer; do not land new content before the
removal layer is reviewed. Do not merge any PR automatically.

Layer 1's actual English-source list is under
[Layer 1 outcomes](#english-files-needing-translation-regeneration); layer 2's
list is under [Layer 2 outcomes](#english-sources-for-layer-2-regeneration).
Layer 3 must add its own `git diff --name-only` list. The matching generated
languages are: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Regeneration may also be needed for English migrations predating this snapshot:
2,896 matching translations still contain protocol terminology. That number is
an inventory flag, not proof that all those translations are incorrect.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->