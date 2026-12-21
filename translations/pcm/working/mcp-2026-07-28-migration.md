# MCP 2026-07-28 inventory for migration

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventory date:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**State:** inventory wey get layer 1 migration, layer 2 removal, and layer 3 sample results;
e no be certificate say dem don finish am for di whole repository.
Layer 1 (migration) results dey recorded for
[Layer 1 results](#layer-1-outcomes-migration-pr). Actual deletions dey recorded
for di [removal ledger](#removal-ledger) and
[Layer 2 results](#layer-2-outcomes-removal-pr). New examples wey fit run and
di remaining gaps dey recorded for [Layer 3 results](#layer-3-outcomes-feature-pr).

## Scope and method

Before dem edit any repository file, dem list all 13,887 tracked paths.
Dem search text files, including every tracked translation, for di requested
version, lifecycle, Roots, Sampling, Logging, transport, Tasks, and progress
patterns. Dem make separate inventory of dependency manifests, no matter whether keywords show for dem.
Di inventory find 77 manifests, 160 English lesson/sample README or module
Markdown entries, 156 English files wey match old or new protocol terms, and
2,896 matching translated files for 55 language directories.
Na file counts be dis, no be number of samples wey spoil.

Di searches include `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, session stores,
sticky routing, `roots/list`, `list_roots`, `listRoots`, Roots callbacks/change
notifications, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resource subscriptions, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, and progress from client go server.
Di extension set still include notebooks, scripts, manifests, and lockfiles.

Dem don port most samples for earlier changes. If word match, e no
prove say dem dey use legacy wire behavior. For example, negative tests check say dem remove one
header; di Apps lesson get normal tool wey dem name `ping`; and Java
dey use `initialize` for key generator. None of dem na protocol keep-alive.

## Authoritative sources and how dem differ from di request

Read dis before you classify samples:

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
| Handshake, protocol session header, protocol keep-alive | Dem don remove am from modern core; keep negative tests and compatibility docs wey get clear reason, no be active recommended use. |
| Roots, Sampling, Logging capabilities | Dem don deprecate am, but dem never remove am; di earliest eligible removal na revision on or after 2027-07-28. No put dem for new examples. |
| Sampling replacement | Di normative registry recommend direct provider APIs. MRTR change how dem deliver di Sampling payload wey still dey deprecated; e no make Sampling active or stop am from being deprecated. Prefer existing direct-provider examples. |
| Elicitation | Use MRTR. Final `inputRequests` values get `method` and `params`; no copy di old `type`/`schema` shape wey dey RC blog. |
| Roots replacement | Use explicit tool arguments, resource URIs, or server configuration. Roots request wey dey embedded na compatibility support, no be di preferred new design. |
| Request metadata | Protocol version and client capabilities na required; client identity na SHOULD, no be MUST. Send identity for these examples. E no be authentication. |
| Discovery and HTTP routing | Implement discovery; put di same method and protocol version for HTTP headers. `Mcp-Name` dey apply to named operations, no be indiscriminately to every RPC. |
| Results and cache hints | Normal core results dey use `complete`; MRTR dey use `input_required`. Discovery wey finish and fit cache/list/read results need `ttlMs` and `cacheScope`; no be every result fit cache. |
| Tasks | Di extension bring in `resultType: "task"`. Keep am instead of forcing every response to `complete`Use get/update/cancel; list operations wey dem remove/for results no be replacements. |
| Notifications and streaming | Use POST-response subscriptions wey person choose to get changes. Progress dey go from server to client, and e dey tied to request. No standalone GET or event replay/resumption. |
| Logs | Prefer language logging to stderr and OpenTelemetry. Per-request protocol logging still dey as deprecated compatibility behavior; e no be new observability example. |
| Authorization and schemas | Check any issuer wey dey present before you redeem code; tie credentials to issuer; prefer CIMD/pre-registration pass DCR. Use actual JSON Schema 2020-12 support, including local references and validation wey get limits. |
| Audit wey expect zero matches | E no work with translations wey dem keep, di required historical migration report/callouts, negative tests, and valid embedded compatibility payloads. Report raw matches and classify every exception; no delete useful tests or rewrite history just to force zero. |

Di deprecated registry talk say dem never remove any features *under
di lifecycle policy* no cancel di breaking removals wey dey changelog.
Na di final specification, no be di historical release-candidate blog, get authority.

## SDK support

Dem check release notes instead of guessing protocol support from major
version. Di support floor and di repository/pinned target wey dem test na two separate things.
Keep di current targets wey [AGENTS.md](../AGENTS.md)require, instead of
downgrading samples wey dem don migrate already to di first release wey support am.
No sample be LEGACY just because local compiler or package mirror no dey.

| SDK | First stable support wey release evidence confirm | Existing repository target | Caveats |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Use `MCPServer` and modern `Client`; check di actual discovery traffic. |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) and matching modular packages | 2.4.0; Node adapter 2.1.2 | Old monolithic/legacy adapter no be di target. Packages get adapter versions wey dey separate. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Check discovery/per-request negotiation, no be package references only. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Use `io.modelcontextprotocol.modern`. Release notes talk clearly say dem never support modern client extensions yet. |
| Spring AI | [2.1.0 release wey dem verify say e support am](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicit `MODERN` dey server configurations. Dem never confirm di earliest supporting release independently. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` by itself still choose di legacy lifecycle; use explicit discovery lifecycle. |
| Inspector | [2.17.0 current stable](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Di release get security fixes. No use older mirror default instead. |

## Sample inventory and decisions

Paths wey get braces list sibling folders, no be extra projects wey dem never examine.
`ok` mean say static inventory no identify active forbidden use; execution
still dey **UNVERIFIED** until dem record am below. SDK version wey support am no mean say
every optional extension dey implemented. Shared test manifests inherit SDK from di sample wey own dem; examples wey only use cloud SDK no be MCP server SDKs.
Shared test manifests inherit SDK from di sample wey own dem; examples wey only use cloud SDK no be MCP server SDKs.

| file/folder | lesson | language/SDK | features wey dem use | status (removed/deprecated/ok) | SDK support 2026-07-28? (Y/N + version) | decision (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Security | TypeScript modular SDK | Modern HTTP, CIMD, issuer checks, explicit DCR compatibility | ok | Y, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | First server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ok | Y, 2.4.0 / 2.1.0 with Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Modern discovery and calculator calls | ok | Y, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Client listings | C#, Java, Python, TypeScript | Modern client examples wey test suites cover | ok | Y, owning suite pins | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Orphan client listing | Rust | Legacy `serve()` and calculator path for sibling wey no dey | removed | Y, rmcp 3.12.1 support replacement | REMOVE: dem don do am for layer 2; duplicate of Rust solution wey fit run |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model client | C#, Java, Python, Rust, TypeScript | Direct provider integration and tool dispatch | ok | Y, owning manifests dey use current targets | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Host configuration | Launch local calculator | ok | Y, modern servers wey dem reference; host support na separate matter | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern local transport | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Current modular server but package description don old | ok | Y, 2.4.0 | MIGRATE: correct specification label and check executable. **Dem don finish am for layer 1:** `package.json` description don talk 2026-07-28 now; dem verify build, raw stdio wire and Inspector 2.17.0 (see results) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Request-scoped progress and stateless calls | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Modern client, MODERN server, progress | ok | Y, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicit discovery, stateless HTTP | ok | Y, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Toolkit assignment | Python listing | Calculator square-root tool | ok | Y, Python 2.3.0 solution wey dem reference | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Advanced server | Python/TypeScript | Schemas and low-level tool handlers | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Local bearer auth | Python/TypeScript | Protected modern endpoint | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT lab | JWT libraries, no MCP SDK | Token verification exercises | ok | Y through modern auth samples wey accompany am; no standalone MCP dependency | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Scoped authentication | Python/TypeScript | JWT access tokens and modern tools | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Client-owned model requests | Python | MRTR wey embed deprecated Sampling, provider callback, direct-LLM comparison | deprecated | Y, 2.3.0; dis no be exception for unsupported SDK | REMOVE: dem don do am for layer 2; direct-provider and elicitation replacements dey linked |
| `03-GettingStarted/14-sampling/solution/python` | Assign product description | Python | Same deprecated Sampling payload through MRTR | deprecated | Y, 2.3.0 | REMOVE: dem don do am for layer 2; useful learning points remain for replacement note |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI resources, sandboxed host, app tool calls | okay | Y, core 2.4.0; ext-apps 2.0.4 | KEEP; make difference between application tool name and removed core RPC clear |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps launcher | npm wrapper | Launch child project | okay | Y through child manifest | KEEP |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | Toolbox discovery for external service | okay | Y, MCP 2.3.0; nobody don verify live service | KEEP |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculators | All six main languages | Tools, discovery, modern transports | okay | Y, current target pins | KEEP |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Shared checks | C#, Node, Python | Positive modern behavior and negative assertions for removed methods | okay | Y, owning sample pins | MIGRATE only tests wey change/because samples don remove; keep negative assertions |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Practical deployment | C#/Aspire | Modern HTTP and service defaults | okay | Y, MCP 2.4.0; infrastructure projects no get MCP dependency | KEEP |
| `04-PracticalImplementation/samples/java/containerapp` | Content safety | Java/LangChain4j | Modern tool calls and external safety provider | okay | Y, modern client don configure; provider need credentials | KEEP |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Practical servers | JavaScript, TypeScript, Python | Modern tools/resources/prompts | okay | Y, 2.4.0 / 2.3.0 | KEEP |
| `04-PracticalImplementation/pagination` | Pagination | Python | Bounded listing and cursors | okay | Y, shared Python 2.3.0 suite | KEEP |
| `05-AdvancedTopics/samples` and root requirements | Shared advanced suite | Python | Explicit handles, MRTR elicitation, progress, direct provider, queue transport | okay | Y, 2.3.0 | KEEP; add language coverage separately |
| `05-AdvancedTopics/mcp-root-contexts` | Explicit context | Python shared suite | Explicit arguments/resources and authorized handles, no be Roots capability | okay | Y, 2.3.0 | KEEP: e don already be useful replacement |
| `05-AdvancedTopics/mcp-sampling` | Direct provider generation | Python shared suite | Provider Responses API, no be protocol Sampling | okay | Y, 2.3.0 | KEEP: replacement wey registry recommend |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERN protected server | okay | Y, 2.2.0 / 2.1.0 | KEEP |
| `05-AdvancedTopics/web-search-mcp` | Web search | Python shared suite | Search tools and direct provider calls | okay | Y, 2.3.0 | KEEP |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent integration | Python/notebook | Local MCP bridge and cloud boundary | okay | Y, shared 2.3.0 pin; nobody don verify live service | KEEP |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosted agent | Provider/agent SDKs | External toolbox approval and tool search | okay | No direct MCP server SDK; dem never verify external protocol | KEEP, make service-version caveats clear and keep dem |
| `06-CommunityContributions/samples/python` | CSV contribution | Python | Modern tools and bounded CSV input | okay | Y, 2.3.0 | KEEP |
| `07-LessonsfromEarlyAdoption/samples/python` | Early adoption scenarios | Python | Modern tools and tests wey isolate provider | okay | Y, 2.3.0 | KEEP |
| `08-BestPractices/samples/python` | Best practices | Python | Tool validation, bounded behavior, modern metadata | okay | Y, 2.3.0 | KEEP |
| `08-BestPractices/reliability-sidecars/python` | Reliability sidecar | Python, no MCP dependency | Application-level retries and idempotency | okay | No wire SDK; e fit work alongside modern servers | KEEP |
| `09-CaseStudy/docs-mcp/solution/python` | Documentation retrieval | Python | Modern documentation tools and study plans | okay | Y, 2.3.0 | KEEP |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor docs | Host configuration | External server for VS Code | okay | External host/nobody don verify server behavior | KEEP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` and root pyproject | Workflow labs | Python | Browser/weather/GitHub tools, discovery, explicit approvals | okay | Y, 2.3.0 | KEEP |
| `11-MCPServerHandsOnLabs/solution` and requirements-test | Database/RAG labs | Python | Modern tools, MRTR, deprecated protocol logging call | deprecated | Y, 2.3.0 | MIGRATE log output go stderr and update checks wey depend on am/docs. **Don do am for layer 1:** `sales_summary` logs go stderr through `logging`; wire test, five lab READMEs and `VALIDATION.md` updated (see results) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` English lesson text | Curriculum | Documentation and snippets inside text | Current explanations plus history/deprecation references | okay | Use SDK table wey own am for snippets | MIGRATE recommendations wey remain/navigation only; keep warnings wey correct |
| `01-CoreConcepts/mcp-2026-07-28.md` | Wetin don change | Historical comparison | Deliberate before/after wire examples | okay | E no be runnable legacy sample | KEEP; no ever delete |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historical evidence | Documentation | Earlier versions and limitations wey dem record | okay | E no be runnable samples | KEEP history; add current results |
| `translations/**`, `translated_images/**` | Generated curriculum | Generated copies | Older protocol references, including English lessons wey don remove already | deprecated/references wey don remove | No assume SDK support based on translated text | KEEP as dem be; generate again from English sources wey don change |

No confirmed unsupported-SDK LEGACY samples dey this first inventory.
No add fake legacy banner to modern-capable SDK because execution fail
for this machine. If feature support no dey, put am for gap table.

## Removal ledger

Layer 2 delete these files from layer 1 base. Paths wey dey below na
historical records, no be links to files wey don disappear. The protected
what's-changed lesson and generated translations no change.

| Area wey dem remove or keep | Reason | Wetin replace am |
| --- | --- | --- |
| DELETE `03-GettingStarted/02-client/client_example_rust.rs` | Legacy lifecycle; e repeat runnable, modern Rust client and e no get independent manifest/test entry; e point to sibling server wey no dey | [Modern Rust solution](../03-GettingStarted/02-client/solution/rust/README.md); client lesson keep that link and add replacement note |
| DELETE `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport na modern but Sampling still dey deprecated; direct-provider comparison repeat teaching about existing generation | [Direct-provider model clients](../03-GettingStarted/03-llm-client/README.md), [direct generation](../05-AdvancedTopics/mcp-sampling/README.md), and [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| DELETE `03-GettingStarted/14-sampling/solution/README.md` and `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Product assignment repeat the same deprecated capability and depend on provider helper wey dem delete | [Lesson replacement note](../03-GettingStarted/14-sampling/README.md); no duplicate assignment or broken link to future sample |
| REMOVE tutorial sections and snippets from `03-GettingStarted/14-sampling/README.md` | The old text talk say MRTR make Sampling current, but na wrong | Short replacement note for the route wey dey already, with direct-provider/current elicitation and normative deprecation/changelog links |
| DELETE `03-GettingStarted/tests/python/test_sampling.py`; replace only protection checks wey no depend on capability | Sample-specific catalog/provider checks no get sample wey own dem again; deleting unrelated continuation protection go reduce coverage | [Test-only elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regressions](../../../03-GettingStarted/tests/python/test_mrtr.py), and existing [direct-provider tests](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` still tie authenticated subject to the right one |
| Standalone Roots/Sampling lesson folder names for Module 05 | No be removal candidates: the content already teach explicit context/direct APIs | Keep current replacements and make deprecation notes clear |
| Apps application tool named `ping` | E no be removed core RPC; normal `tools/call` names na application-defined | Keep Apps functionality; make am clear or rename only if e need to avoid confusion |

Dem remove 15 files altogether: Rust listing, 13 lesson-14 code/documentation
files, and Sampling test file. The lesson route still be short note.
No SDK versions change; removing two old manifests no mean say version don bump.

Inbound navigation repairs cover root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, client and advanced-server lessons, Apps
navigation, shared Python test documentation, and current `changelog.md`
entry. Historical changelog/audit path mentions remain as history, no be active
links or instructions. `.github/samples.json` no longer register either
documentation snippet checks no longer expect Python fences
inside replacement note, and CI selection regressions reject old roots.

Continuation integrity, expiry, request/caller binding, and identical replay
still get coverage through real SDK elicitation. Test-only fixture no be
new gap sample, production approval system, or replacement for layer 3.

## Curriculum map

Languages mean runnable source or snippets wey dem demonstrate, no be translations.
Module 03 normally support Python, TypeScript, C#, Java, and Rust; e also get JavaScript
calculator as proper example. Module 05 na mostly Python plus Java
OAuth and Python/C# hosted agents. If language no dey below, e no mean say SDK fail.

| Module/lesson | Concepts | Languages or format |
| --- | --- | --- |
| 00 Introduction; glossary | Hosts, clients, servers, terminology | Conceptual |
| 01 Core concepts; what's changed | Tools/resources/prompts, metadata, discovery, historical diff | Python, JavaScript, C#, Java snippets; migration diagrams |
| 02 Security; security controls; best-practices and quick-reference pages | Authorization boundaries, prompt injection, trust, scopes | Concepts, TypeScript CIMD sample |
| 02 Azure Content Safety and implementation guide | Provider safety boundary | Concepts wey practical samples link to |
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
| 03.14 Sampling replacement note | Direct-provider and elicitation pointers; dem remove deprecated tutorial for layer 2 | Reference only; no runnable Sampling demo |
| 03.15 Apps | UI resource, tools, sandboxed host | TypeScript only |
| 03.16 Foundry Toolbox | External toolbox tools | Python; cloud dey necessary |
| 03.17 Stateless core | Discovery, metadata, explicit handles, round-robin listeners, private cache hints | Python, TypeScript, C# |
| 03.18 Multi-round-trip input | Elicitation, user decisions, protected state, retry IDs, replay limits | Python, TypeScript, C# |
| 03 Calculators | Tool implementations, errors, modern wire checks | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Practical implementation; pagination | Tools/resources/prompts, content safety, deployment, paging | Python, TypeScript, JavaScript, C#, Java; paging for Python |
| 05.01 Integration | Provider boundaries | Shared Python |
| 05.02 Multimodal | Typed image/audio/text content | Shared Python |
| 05.03 OAuth | OAuth-protected modern MCP | Java/Spring AI |
| 05.04 Explicit context | Allowlisted arguments, resource URIs, handles wey dey expire | Shared Python |
| 05.05 Routing | Application routing; header guidance | Shared Python; no runnable header gateway |
| 05.06 Direct generation | Direct provider API, budgets, failure handling | Shared Python |
| 05.07 Scaling | Replicas and app state | Conceptual; no runnable round-robin example |
| 05.08 Security | Authorization for each operation | Python links and guidance |
| 05.09 Web search | Tools wey provider dey back | Python |
| 05.10 Real-time streaming | Progress wey get limit/cancellation | Shared Python; no runnable subscription example |
| 05.11 Real-time search | Queries wey sabi context | Shared Python |
| 05.12 Entra | Identity and authorization | Guidance; cloud boundary |
| 05.13 Foundry agent integration | MCP bridge and provider isolation | Python/notebook |
| 05.14 Context engineering | Context budgets and retrieval | Shared Python |
| 05.15 Custom transport | Queue wey dey inside process and dey carry real MCP messages | Python |
| 05.16 Protocol features | Discovery, MRTR elicitation, progress, cache hints | Shared Python |
| 05.17 Adversarial agents | Shared tools, opposing reasoning roles | Shared Python |
| 05.18 Hosted agent | Toolbox discovery, approvals, tool search | Python, C#; cloud dey required |
| 06 Community | Contribution design and CSV tools wey get limit | Python |
| 07 Early adoption; Microsoft servers | Scenario tradeoffs and host/service boundaries | Python scenarios and conceptual guidance |
| 08 Best practices; reliability sidecars | Validation, retries, idempotency, cancellation | Python |
| 09 Case-study index | Production patterns and caveats | Conceptual |
| 09 Azure DevOps/YouTube | External automation and approval before write | Conceptual/external |
| 09 API Management | API-to-tool gateway | External/cloud guidance |
| 09 Docs MCP, scenarios 1-3 | Retrieval, study plans, editor integration | Python and host configuration |
| 09 Publora | Remote publishing and authorization | External service guidance |
| 09 Travel agents | Agent orchestration | External sample guidance |
| 10 Lab 1 | Models and hosts | Toolkit configuration |
| 10 Lab 2 | Browser tools and model client | Python |
| 10 Lab 3 | Weather server and Inspector | Python |
| 10 Lab 4 | GitHub wey get authorization/VS Code automation | Python |
| 11.00 Introduction | Database integration | Shared Python retail solution |
| 11.01 Architecture | Repository/provider boundaries | Shared Python retail solution |
| 11.02 Security | Store authorization and tenancy | Shared Python retail solution |
| 11.03 Setup | Dependencies and local services | Python, SQL, containers |
| 11.04 Database | Schema, row security, vectors | SQL |
| 11.05 MCP server | Modern lifecycle and MRTR | Python |
| 11.06 Tools | Retail queries wey get limit | Python |
| 11.07 Semantic search | Embedding boundary and retrieval | Python, PostgreSQL/pgvector |
| 11.08 Testing | Protocol and database integration | Python |
| 11.09 VS Code | Local host configuration | JSON |
| 11.10 Deployment | Remote boundary wey get protection | Guidance; local sample na stdio |
| 11.11 Monitoring | App logs and metrics | Python; protocol logging need migration |
| 11.12 Best practices | Authorization, failure handling, operations | Shared Python solution |
| 12 Tooling; 12.01 Copilot app | Host setup and tool approval | Configuration and guidance |

## Gap analysis

P1 na core server/client correctness and replacement of teaching wey dem don remove.
P2 na optional extensions, operational depth, and more language parity.
P3 na extra teaching material. Proposed paths no be links until dem dey exist.
Source search for the whole repository no find any explicit runnable `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, or JSON Schema `2020-12` exercise.
Say SDK support dey implicit no mean say any lesson dey exercise that feature.

| concept | wey dem cover now? (where) | gap | sample wey dem propose | target module | languages | priority (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Stateless requests and handles wey get clear meaning | [03.17](../03-GettingStarted/17-stateless-core/README.md), dem add am for layer 3 | Done for three languages; distributed persistence no dey inside scope | Shared application store, explicit basket handle, two listeners, no affinity | 03 | Python, TypeScript, C# | P1 |
| Discovery and version selection | [03.17](../03-GettingStarted/17-stateless-core/README.md), dem add am for layer 3 | Done for three languages; CI don verify exact Python pins | Real STDIO discovery, errors for unsupported opening versions, HTTP recovery, SDK clients wey only support modern version | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), dem add am for layer 3 | Done for three languages; CI don verify exact Python pins | User input wey no sensitive, accept/decline/cancel, state wey get protection, exact echo and fresh IDs | 03 | Python, TypeScript, C# | P1 |
| Roots replacement | [03.17](../03-GettingStarted/17-stateless-core/README.md), dem add am for layer 3 | Done for three languages | Document keys wey dey allowlist as ordinary arguments; no arbitrary paths or Roots capability | 03 | Python, TypeScript, C# | P1 |
| Sampling replacement | Direct provider clients for 03.03; generation for 05.06; [replacement note](../03-GettingStarted/14-sampling/README.md) | Done by reusing am and new cross-language user-input/context links | No duplicate Sampling payload sample; MRTR no mean say Sampling don stop being deprecated | 03 and 05 | Existing Python, TypeScript, C#, Java, Rust clients | P1 |
| Change subscriptions | Prose inside protocol/streaming lessons | No runnable opt-in stream, acknowledgement, notification tagging, disconnect cleanup | `mcp-subscriptions` | 05 | Python, TypeScript, C# after source verification | P2 |
| Tasks extension | Prose for core concepts and migration lesson | No runnable durable task/get/update/cancel lifecycle | `mcp-tasks` with explicit extension negotiation and terminal errors | 05 | Python, TypeScript, C# after source verification; Java 2.2 modern client extension gap confirmed | P2 |
| MCP Apps | Runnable TypeScript server/host for 03.15 | Python/C# parity and host matrix | Extend the lesson wey dey already, no make another TypeScript copy | 03.15 | Python, C# only if dem verify extension SDK APIs | P2 |
| Cache scope and routing headers | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway and wire checks | Header consistency/private zero-TTL hints don cover; cache-hit isolation still dey wait | No cache implementation or claim say dem test cache reuse | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry and stderr | Stderr loggers and monitoring prose | No trace-context propagation exercise; retail still dey emit protocol logs wey don deprecated | `mcp-observability`, explicit `_meta` context plus stderr capture | 05 | Python, TypeScript, C# after source verification | P2 |
| Authorization hardening | TypeScript CIMD sample and issuer tests | More language parity; no fit assume dem test external auth service | Extend auth lesson wey dey already, no duplicate am | 02 | Python, C# after verified auth SDK support | P2 |
| Full JSON Schema 2020-12 | Ordinary generated schemas | No focused `$defs`/`$ref`/composition and non-object output demonstration | `mcp-json-schema` with local-only reference resolution and validation bounds | 05 | Python, TypeScript, C# after source verification | P2 |
| Before/after migration | Protected 01 what's-changed lesson | No runnable side-by-side migration diff | Add annotated diff to lesson wey dey already after dem prove replacement examples | 01 | Python first; no bring back legacy recommendations | P3 |

## Verification plan and evidence

**Inventory don complete:** full tracked-file scan, SDK manifests, English topic map,
official specification comparison, and release-note support checks.
**Layer 1 execution evidence:** dem record am for
[Layer 1 outcomes](#layer-1-outcomes-migration-pr). Dem no run samples wey layer 1 no change again, and previous repository test claims no be fresh
evidence.
Initial environment discovery find only Windows Store Python launcher, no

Node
npm/Java/Maven/Rust commands for PATH, and .NET launcher wey no get installed/SDK. The Python inventory attempt no start any Python process
and dem stop am; the inventory wey finish use PowerShell
.NET instead./Try isolated tool provisioning after specific missing-tool failures, without
changing shared machine settings. No blame unavailable runtime on
sandbox or call the sample LEGACY by mistake.
For every changed

new sample, record: exact SDK/runtime, build/test command,/exit code, protocol
version errors, request metadata,/, cache hints, `resultType`the features am expose, and Inspector 2.17.0 outcome. Fail when deprecation warnings show.
For raw HTTP, validate required headers and make sure protocol session state no dey.
Mock provider boundaries only inside tests; report live-provider checks separately.
Clean up every process wey start for verification.
Run local link-target and fragment validation across English and translations,

and separate translation failures wey don dey from regressions. Dem no fit
repair translation files manually. External link availability na separate network
check; grep wey only check Markdown syntax no be link checker.
No claim say broken links dey zero while any category never get checked or still dey fail.
Layer 1 outcomes

## Layer 1 outcomes (migration PR)

Date: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Changes wey dem make

| Path | Change | Reason |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logs `sales_summary row_count=<n>` through Python `logging` (stderr) instead of `ctx.session.send_log_message` | Protocol Logging capability don deprecated on 2026-07-28; SDK helper raise `MCPDeprecationWarning` (4 warnings for baseline run) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Calls `logging.basicConfig(level=logging.INFO)` for test server entry point | Make stderr line show for wire test |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture capture stderr; `test_wire_mrtr_and_stderr_logging` assert say no `notifications/message` even with `io.modelcontextprotocol/logLevel: info`, assert stderr line, and assert say retry no send log notification | E replace the assertion say protocol log notification go arrive |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Lesson text now talk say operator logs dey go stderr and dem no dey emit protocol log notifications; `08-Testing` e show one `-W error` pytest command | Make the English lessons match the code |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Updated rows plus one "2026-12-04 re-validation" subsection | Record the difference and evidence |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` talk say na 2026-07-28 (na 2025-11-25) | Stale label; the code don already use `serveStdio` with `legacy: "reject"` |
| `changelog.md` | New "December 4, 2026" entry | Repository convention for changes wey matter |

### SDK version bumps

None. Every manifest already match the AGENTS.md target pins (Python `mcp`
2.3.0, TypeScript 2.4.0 with Node adapter 2.1.2, C# 2.4.0 on net10.0, Java SDK
2.2.0 with Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Support floors for
the SDK table above dem report separately and dem no downgrade anything.

### Entry points wey dem verify (static review, no need to change anything)

| Area | Evidence | Result |
| --- | --- | --- |
| TypeScript/JavaScript clients | `versionNegotiation` pinned to 2026-07-28 | Modern; no change |
| TypeScript/JavaScript stdio servers | `serveStdio(..., { legacy: "reject" })` | Modern; no change |
| TypeScript/JavaScript HTTP servers | `createMcpHandler` per-request transport | Modern; no change |
| C# | Every client dey set `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP servers dey use `WithHttpTransport(o => o.Stateless = true)` | Modern; no change |
| Java | Every import na `io.modelcontextprotocol.modern.*`; Spring AI servers dey select `MODERN` | Modern; no change |
| Rust stdio servers (`01-first-server/solution/rust`, `samples/rust`) | Dem dey call `.serve(stdio())` but dem override `supported_protocol_versions()` to `[V_2026_07_28]` only. For rmcp 3.12.1 `serve_server_with_ct_inner` answers `server/discover`, accept the first request wey get complete inline `_meta`, and reject `initialize` because `negotiate_protocol_version` no find any version with handshake. The inventory caution about `serve()` na for client side. | Modern based on source reading; **UNVERIFIED by execution** (dem no provision Rust toolchain; dem no change any Rust file) |
| Python `docs_client.py` | Default na `PROTOCOL_VERSION` wey get real `send_discover`; `--legacy-server` na opt-in if person explicitly choose external endpoint, e dey print notice for stderr and dem dey reject am for bundled demo | Compatibility option wey dem choose on purpose; no change |
| Python `ClientSession(*streams)` for `05-AdvancedTopics/samples/queue_transport.py` | Run with `python -W error`: discovery dey list 2026-07-28, `tools/list` and `tools/call` succeed, exit 0 | Modern; no change |
| Orphan `client_example_rust.rs`, lesson-14 Sampling folders | No touch | Dey belong to removal layer |

### Validation evidence

Dem set up host runtimes for isolated session folder; dem no change any shared
environment. Python 3.13.17 (official NuGet package), Node 26.14.0
(SHA-256 wey dem verify against the official `SHASUMS256.txt`) and npm 11.21.3.

| Check | Command (from the directory wey dem state) | Result |
| --- | --- | --- |
| Labs baseline before the fix | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` for `11-MCPServerHandsOnLabs/solution` | 39 pass, 1 skip, 4 `MCPDeprecationWarning` from `server.py:99` |
| Filter catch the old code | Same command with the old `server.py` restored | 4 fail |
| Labs after the fix | Same command | 39 pass, 1 skip, no warnings (final run 2026-12-04 16:42 UTC) |
| Labs install and compile (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | No broken requirements; exit 0 |
| TypeScript stdio build | `npm ci` then `npm run build` for `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio wire | Raw JSON-RPC over stdio | `server/discover` return `resultType: "complete"` with `supportedVersions: ["2026-07-28"]`; `tools/list` and `tools/call` succeed; `ping` and `initialize` return -32601; stdout na pure JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` and `tools/call` | E work |
| Queue transport sample | `python -W error queue_transport.py` for `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` for the 7 changed Markdown files, compared with the base | 351 findings before and after; no new findings (all don dey there before, mostly MD013/MD022/MD032 for old `changelog.md` entries) |
| Local links and fragments | Script wey run on the 7 changed Markdown files | 80 local links checked, 0 missing, 0 bad fragments |

### UNVERIFIED items and blockers

- **Labs database tests.** One test skip because `TEST_DATABASE_URL` no set. No live PostgreSQL/or pgvector dey available.
- **Local `httpx2` pin.** `requirements-test.txt` pin 2.17.0; the only index wey fit reach (na stale Microsoft package proxy) e reach only 2.16.2 and `files.pythonhosted.org` TLS handshake fail from this host. Local labs suite run with 2.16.2. Dem no use TLS-bypass flags or global installs. **Upstream CI update wey coordinator report:** [layer 1 Linux labs job](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) install exact `mcp==2.3.0` and `httpx2==2.17.0`; `python -m pytest -q` return `39 passed, 1 skipped in 3.00s` for `2026-12-04T16:51:34.6614726Z`. This settle exact-pin offline labs execution for CI, no be the local mirror limitation.
- **Inspector for the labs server.** Dem no run am again for this change; the earlier recorded run dey `VALIDATION.md`. The stdio wire test dey test the same behaviour.
- **Inspector web mode.** Inspector 2.17.0 default to the old protocol era, so dem dey reject ad-hoc CLI runs against modern-only servers unless dem pass `--protocol-era modern` . Dem no change the existing `npm run inspector` scripts and READMEs; users choose the modern era for the UI. Dem record am as observation only.
- **TypeScript stdio version pinning.** `serveStdio` pin the connection to the version wey the first request get. Invalid `protocolVersion` as the first request dey return -32022, but dem no reject different version after valid first request. This match the TypeScript SDK 2.4.0 migration note and e no be defect for the sample.
- **Dem no run am for layer 1:** Java, C# and Rust samples (no JDK/Maven, .NET SDK or Rust toolchain set up, and dem no change any of that code), plus the sample suites wey layer 1 no touch. No read these as support gaps or LEGACY status.
- **Repository link baseline (wey coordinator report).** Dem check 8,375 tracked Markdown files and 36,470 possible local targets, and filter 56 inline-code false positives. Missing local targets: English 0, generated translations 2,413 (for example `translations/ar/01-CoreConcepts/README.md:71` to `./mcp-2026-07-28-release-candidate.md`, and `translations/ar/02-Security/README.md:492` to `./mcp-security-best-practices-2025.md`). These don dey before this work and nobody fit edit dem by hand. Dem no check external HTTP links (54,630 occurrences) and 973 links wey get fragments, so dem no claim say "zero broken links" for the whole repository.

### Classified grep exceptions

Dem no produce literal zero-match grep on purpose. The remaining hits outside
the protected migration lesson na:

- Negative assertions wey `Mcp-Session-Id` no dey: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, and the Java and Rust tests.
- `05-AdvancedTopics/tests/test_advanced.py:195`, wey assert say `ping` and `logging/setLevel` dem dey reject.
- Historical or explanatory `2025-11-25` text for `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` and `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` and `03-GettingStarted/tests/python/test_sampling.py` dey there for layer 1; dem remove both for layer 2.
- All `translations/` content, wey dem regenerate instead of edit.

### English files wey need translation regeneration

Na Markdown dem translate. `translations/` dem no modify am.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Non-Markdown changes (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) and this working report no need regeneration.

## Layer 2 outcomes (removal PR)

Date: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` for
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

The [removal ledger](#removal-ledger) record each deletion wey really happen and wetin replace am.
No SDK bump, new curriculum sample, or manual translation edit.

### Validation evidence for removals

Local runtime: isolated CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, and httpx2 **2.16.2**.
The provider version na diagnostic substitute, no be the repository
OpenAI 3.61.0 pin; see the limitation below. Dem no downgrade any manifest.
Node 26.14.0 run the cached Inspector 2.17.0 launcher directly, with
`MCP_CATALOG_PATH` we set for session artifacts instead of the user home folder.
All commands below run from repository root unless dem state otherwise.

| Check | Command or evidence | Result |
| --- | --- | --- |
| Targeted continuation/auth regressions | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 pass for 4.20s; no warnings |
| Surviving Module 03 Python suite | Same warning flags with `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 pass for 39.72s; real SDK stdio/HTTP, direct-provider boundary mocked, no warnings |
| Collection, dependencies, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 collect; no broken requirements; exit 0 |
| Suite selection and registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 pass; dem select 30 executable suite roots; no retired sample root |
| Existing current MRTR replacement | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, seven tools, resource/prompt results, `beginner brief about weather`, three observations |
| Inspector, test-only fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repeat with `--method tools/call --tool-name list_records` | Lists `record` and `list_records`; return empty list, `isError: false`; exit 0 |
| Inspector, surviving MRTR server | Same `tools/list` command with `05-AdvancedTopics/samples/advanced_server.py` | Seven current tools; exit 0. SDK client tests test interactive elicitation/no be this CLI call |
| All English local links and anchors | Read-only `md_link_audit.py --english` from the layer 1 session, with JSON report for this session | 177 English Markdown files, 1,696 local links, 0 missing targets, 0 bad fragments; dem no fetch 1,061 external links |
| Whole-repository local targets | Coordinator inline/reference PowerShell audit, after dem stage the deletions | 8,372 Markdown files, 36,370 possible local destinations, English 0 missing; generated translations 2,468 missing |
| Protected files and deletions | `git diff --cached --exit-code` for translations, translated images, the what's-changed lesson, and both Module 05 replacement lessons; filesystem existence checks for all deleted paths | Protected content no change; deleted targets no dey |

Coverage wey remain: interim `input_required` and completed results, discovery,
cache hints, unsupported-version errors, missing elicitation capability,
tampered/expired state, changed arguments, wrong-tool reuse, authenticated
subject binding, accepted/declined/cancelled input, and identical replay.
The raw authorization retries now dey use fresh JSON-RPC IDs. Existing negative
wire assertions for removed headers/methods still dey intact.

### Remaining limits for removals

- **Markdown lint no clean.** Default `markdownlint-cli2` for the ten
  changed Markdown files report 757 findings, compared with 747 for the layer 1
  base. Na MD013 only (80-column line length) show for added lines, mostly
  the required inventory/evidence tables; no new failure for non-length rules.
  The repository ask for reasonable line lengths, no be hard limit. Dem no rewrite existing
  formatting as part of this removal layer.
- **Exact local dependency set: UNVERIFIED.** The configured package proxy
  get OpenAI only up to 3.60.0, so installation of the unchanged
  `openai==3.61.0` requirement fail. Direct PyPI TLS handshake to
  `files.pythonhosted.org`fail. The 47-test run use diagnostic OpenAI 3.60.0;
  e no confirm the exact provider pin. Dem no use insecure TLS override,
  change shared-machine settings, or change repository pin.
- **Generated translations need regeneration.** The 2,468 missing local
  targets include the 2,413-target baseline plus **55 new stale links**:
  `translations/<language>/03-GettingStarted/02-client/README.md` still link
  to `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  The English client source now point to the runnable solution. Regenerate
  all 55 counterparts instead of hand-editing or keeping fake code shim.
- **Link scope.** The whole-repository regex audit no fetch its 54,491
  external-link candidates or validate its 981 fragment-bearing candidates.
  The separate English audit check local Markdown fragments, no be all
  translated anchors or full rendered site. Candidate counts differ from
  the first audit because dem filter inline-code false positives earlier.
  This na zero broken English local references, no be zero for the whole repository.
- **Sample runtimes we no change.** Rust, Java, and C# dem no run locally;
  no matching SDK dey installed and dem no change their source.
  Live provider calls and cloud authorization still **UNVERIFIED** without
  credentials. The new fixture na test-only, no be deployable new lesson.
- **Dem no intentionally claim say literal zero-grep don happen.** Words wey dem remove from feature
  still dey inside negative tests, old records, explanation about deprecation,
  the protected what's-changed lesson, translations wey no fit change, and the Apps
  tool name. Dem don delete active lesson-14 Sampling implementations; dem no hide the names
  to force zero count.

### English sources wey need layer 2 regeneration

Regenerate these changed English sources for the generated languages wey dem list
for down here; no edit translated files by hand:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Use the translation workflow to reconcile or remove old generated versions of these deleted sources:
through the translation workflow:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

This working report and non-Markdown fixture/configuration/test files no
need translation regeneration. Existing generated links fit remain outdated
until that workflow run; this PR no pretend say dem don fix am.

### Translation cleanup request: blocked

One follow-up ask make dem delete outdated translations. A tracked-path check
find **165 translated files wey truly no get source**: each of the three deleted English
README paths above get matching files for all 55 generated languages.
All 55 translated lesson-14 root READMEs still get English source (wey now get
the replacement note), and the 55 client lessons wey get old Rust
links too. These 110 files need regeneration, no be make dem delete the whole files.

The documented Co-op Translator workflow no dey for this branch:
`.github/workflows/` get only `samples-ci.yml`. The repository live
workflow list no get translation/cleanup workflow too. So,
dem no fit run automated cleanup. Dem no edit generated files by hand or use
a workaround script to delete dem. Repository maintainers need to bring back
the approved translation process to reconcile the 165 orphaned files and
regenerate the affected sources; this PR no claim say e don happen.

## Layer 3 results (feature PR)

Date: 2026-12-04. New samples use the repository target pins wey already dey, instead
of downgrade to the first-support floors. Dem no edit generated translations.

### Stateless core sample

Dem add am [03.17](../03-GettingStarted/17-stateless-core/README.md) with Python,
TypeScript, and C# servers and SDK clients. Two separate HTTP listeners
share one bounded in-process store; third listener dey forward round-robin.
This show say handles fit work across listeners, no be durable storage across separate processes.
All listeners dey loopback only. Public teaching credentials no be real
authentication, and `clientInfo` no ever provide the owner.

| Implementation | New pins | Build/run evidence | Inspector 2.17.0, modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Five tests pass on Python 3.13.17 with `-W error`; local httpx2 na 2.16.2, so HTTP validation with exact pin still be **NOT VERIFIED** | `tools/list` and `tools/call create_basket` e pass for the same diagnostic environment |
| TypeScript | modular client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; five tests pass on Node 26.14.0 | `tools/list` and `tools/call create_basket` e pass |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 build: zero warnings/errors; five tests pass | `tools/list` and `tools/call create_basket` e pass |

Commands dey for each language README. The shared standard-library test driver
run real SDK implementations and record real SDK-client HTTP
traffic. E check discovery, metadata for every request, matching routing
headers, `complete`, private/zero-TTL tool-list hints, steady tool order,
version wey no support (`-32022`), metadata wey no dey (`-32602`), named-header
mismatch (`-32020`), continuation across replicas, denial for wrong owner, keys for
documents wey no allow, additions wey no duplicate, and rejection for local HTTP boundary.
Fresh STDIO processes test rejection of opening version on their own.

Review find TypeScript gateway bug wey the test recorder hide because of
header normalization. Direct chunked requests show HTTP 500 before
the fix. The gateway now remove the incoming `Transfer-Encoding` header
together with `Content-Length` before e forward the buffered body with `fetch`.
The shared cross-replica test send real chunked creation and continuation
requests direct through all three gateways, without the recorder.

Restore of Python exact pin fail against the configured proxy because e stop
at httpx2 2.16.2. Secure retry against PyPI find 2.17.0 but TLS
handshake to files.pythonhosted.org fail. Dem no lower the pins or turn off TLS verification.
CI later pass with exact pin, as e dey recorded below. Inspector C# shutdown logs
include cancellation of e automatic subscription; commands exit zero.
This no be deprecation warning or lesson about subscriptions wey dem test.

### Multi-round-trip sample

Dem add am [03.18](../03-GettingStarted/18-multi-round-trip/README.md) for the same three
languages with the same SDK/runtime pins. The read-only `preview_note` tool
ask for a style choice wey no sensitive. Python/and TypeScript show clear retries;
C# use the SDK input handler. All clients wait for decision.

| Implementation | State protection and capability handling | Build/run evidence | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, random key, caller/request binding, ten-minute TTL; clear form-capability gate | Five tests pass with `-W error`; local httpx2 2.16.2 mean validation of exact 2.17.0 still be **NOT VERIFIED** | Modern STDIO discovery and `tools/list` e pass |
| TypeScript | SDK signed codec, random key, caller/method binding, checked tool/topic, TTL; SDK gate every new input request | Build pass; five tests pass | Modern STDIO discovery and `tools/list` e pass |
| C# | Short-time data protection, caller/method/tool/topic binding; clear capability exception | Build: zero warnings/errors; five tests pass | Modern STDIO discovery and `tools/list` e pass |

Coverage include raw `input_required` and `complete` results, missing/URL-only
form capability, checks for capability when prompting again, accept/decline/cancel, invalid
style, answer wey no dey, changed state, expiry, different caller/topic, and
safe replay of the read-only preview. Dem test actual SDK clients over
STDIO and HTTP, including decline/cancel/unrecognized input. Recorded HTTP
traffic show fresh retry IDs, exact state echo, arguments wey no change,
`inputResponses`, form capabilities, metadata, and routing headers.
The Inspector runs only show discovery, **no be** interactive completion.

Python and C# reject missing form capability for every tool call. TypeScript
gate new input requests; complete result after existing answer no
need another input capability check. No language treat state integrity as
single-use enforcement. TypeScript tokens get signature, dem no encrypt am. All keys
dey inside process; dem no claim say dem test production identity, durable nonce store, distributed
key service, or external provider.

### Remaining gaps and validation limits

- P1 implementation and parity for main languages dey. Python exact
  dependency execution still get local environment blocker, no be SDK gap;
  exact-pin Linux CI for both new Python samples pass later.
  Layer 2 Linux CI separately install mcp 2.3.0 and pass 47 shared tests
  ([run 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  but this no be evidence for these new samples or httpx2 2.17.0.
- P2 subscriptions, Tasks, OpenTelemetry propagation, advanced JSON Schema
  exercises, cache-hit isolation, and more Apps/auth parity across languages
  dem defer am. Dem no duplicate existing TypeScript Apps/CIMD examples.
  Java 2.2 limit for modern-client extension still be the separately
  established release-note gap; dem no infer any new unsupported-SDK claims.
- Both families dey registered for existing sample CI mechanism. Changes to shared
  driver select all six samples; lesson-specific tests select the
  matching three language versions. Selector suite pass 53 tests.
- All eight new READMEs pass markdownlint-cli2 0.24.2 with MD013 turned off
  because this repository no set hard line limit. Dem no include documentation from
  `node_modules` dependencies.
- Dem check English local targets and heading fragments separate from
  external URLs and generated translations. The staged-source audit check
  185 English files and 1,748 local links: no missing targets and no bad
  fragments; dem no fetch 1,087 external links. External HTTP availability and
  repair of generated translations still be **NOT VERIFIED** here; layer-2 cleanup
  blocker still apply. Nobody dey claim say all repository links dey work.
- The repeated tracked-file pattern audit still find old explanations,
  negative tests, existing compatibility content, and generated translations.
  New servers no implement operations wey dem remove; assertions of absence inside the
  shared driver dey there intentionally. Dem no erase the historical inventory to
  force literal zero-match result.

### Security follow-up

The open-issue review no find any ordinary open issue reporting security defect.
Dependabot alerts 1599/1601 identify `python-dotenv==1.2.1` for the Python
model-client and scoped-auth solutions. Separate commit pin both to 1.2.2,
the first fixed release for
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
The six focused model-client/auth tests pass with warnings treated as errors.
These samples load dotenv files; dem no find use of the advisory affected rewrite APIs,
so dem no claim say the samples fit be exploited.

Live GitHub checks report alerts 1599/1601 still open until this fix reach the default
branch and dem scan am again. Alerts 1602/1603 don dey fixed now after the lesson-14
removal reach main; 1310 don already dey fixed. Nobody dismiss any alert by hand.

The final npm restore also expose two transitive `cross-spawn` advisories inside
both new TypeScript lockfiles: critical
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
and high [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Both affect the resolved 7.0.6 and dem fix am for 7.1.0. The sample clients
launch executables wey dem don fix instead of accepting any command; the
dependency finding no mean say anybody show exploit for the sample.

The configured npm mirror no get 7.1.0 and direct npm registry TLS fail.
Following the existing lesson-3.05 convention, both new manifests now override am
`cross-spawn` with the upstream 7.1.0 release archive for immutable commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Dem check the annotated release tag
through GitHub; nobody GPG-verify the tag. npm generate the lock entries and
SHA-512 integrity values, and `npm ci` verify the archive. `npm ls cross-spawn`
report only 7.1.0 for each sample. Both builds and all ten TypeScript tests
pass again. MCP SDK pins no change.

One later `npm audit --json` fail with HTTP 429 for the configured audit
proxy. Dem no try the duplicate audit for the second sample after that rate
limit. So a fresh full npm audit still be **NOT VERIFIED**, and e no mean say zero vulnerability dey
claim; dem independently verify the two specific advisory ranges and patched upstream version
with GitHub.

### CI evidence after opening the feature PR

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
finish successfully for revision `271314b463f09e460101b68ab10130c1373491f5`,
before the separate cross-spawn follow-up. All six new sample jobs pass.
The Python stateless job `145239511138` install `httpx2==2.17.0` and pass
five tests in 5.978s; MRTR job `145239511018` install the same exact pin and
pass five tests in 9.536s. This settle exact-pin execution for those
Python sources wey no change, without hiding the local mirror limitation.
The shared Python job `145239515462` install dotenv 1.2.2 and pass 47 tests.
Dem rebuild and test the later TypeScript changes wey only affect dependencies
locally; this earlier CI run no be evidence for their final lockfiles.

### English sources wey need layer 3 regeneration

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

Di work report and code/configuration/test files no need make dem translate.
Di removal layer don merge already through PR 1353; di feature PR dey target main
without rebasing or putting those deletions inside again.

## How to separate PRs and regenerate translations

1. `chore(samples): migrate to MCP spec 2026-07-28`: dis inventory, wetin remain
   migrations, tests wey depend on dem/docs, and real evidence say dem don validate am.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: wetin dem approve
   removals, replacement notes, links and suite registrations; list di reasons.
3. `feat(samples): add MCP 2026-07-28 samples`: P1 samples first, one commit for each
   new sample, runnable language parity, then P2 only where dem support and verify am.

Each PR must include di tables wey concern am, real version changes (including
"none" if di pins don already match), evidence say dem run am, gaps wey never resolve, and di
exact English files wey need translation regeneration.
Later PRs depend on di layer before dem; no land new content before dem
review di removal layer. No merge any PR automatically.

Di actual English-source list for Layer 1 dey under
[wetin Layer 1 do](#english-files-needing-translation-regeneration); Layer 2 own
list dey under [wetin Layer 2 do](#english-sources-for-layer-2-regeneration).
Layer 3 must add its own `git diff --name-only` list. Di matching generated
languages na: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

E fit still need regenerate translations for English migrations wey come before dis snapshot:
2,896 matching translations still get protocol terminology. Dat number na
inventory flag; e no prove say all dose translations get mistake.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->