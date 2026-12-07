# MCP for Beginners study guide

Follow five stages from understanding MCP to building, securing, and applying
your own integration. Start from the [main README](./README.md), use the lesson
map below to plan your study, and keep the
[glossary](./00-Introduction/glossary.md) nearby for unfamiliar terms.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The specification and linked curriculum entry points were checked on
December 3, 2026. A lesson's target revision isn't a guarantee that every
external host or service supports it; follow that lesson's compatibility notes.

## Choose your path

- **New to MCP:** Start at [Understand](#stage-1-understand), then complete
  [Build](#stage-2-build), [Secure](#stage-3-secure), and
  [Apply](#stage-4-apply) before choosing a [Go further](#stage-5-go-further) topic.
- **Optional fast track:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Estimated 180-345 minutes (about 3-6 hours), excluding setup.** This route
  skips Build lessons; revisit them from [Stage 2](#stage-2-build) before
  relying on LLM clients, host integrations, or remote transports.
- **Already built a local server:** Check the Understand and Build milestones,
  then start at Secure. Choose one language, not every implementation.
- **Exploring without cloud access:** Follow Understand and the local
  server/client exercises in Build. Model-provider, identity-provider, and
  deployment exercises have separate prerequisites; don't provision services
  just to read the curriculum.

## Before you begin

Understand needs no MCP experience or cloud account. For Build, be comfortable
editing a file and running a terminal command in one supported language.
Use [Getting started](./03-GettingStarted/README.md) to prepare that language's
runtime, package manager, and editor. Each sample README supplies its own
dependencies and commands.

A [host](./00-Introduction/glossary.md#host) manages model access and permissions;
its [clients](./00-Introduction/glossary.md#client) communicate with
[servers](./00-Introduction/glossary.md#server). The model can propose a
[tool](./00-Introduction/glossary.md#tool) call, but isn't the MCP client.
Start with a local calculator before connecting real data or write-capable tools.

**Levels describe entry skills:** Beginner means no previous MCP work;
intermediate means you can build and inspect a local tool; advanced means you
can also test it and explain its authorization boundaries.

**All times are planning estimates, not measured completion times.** Allow
20-40 minutes for a concept or case-study reading, 45-90 minutes for an ordinary
hands-on lesson, and 60-120 minutes for an advanced integration. Exceptions are
shown below. Times exclude runtime installation, downloads, cloud provisioning,
and troubleshooting. Navigation indexes and alternative language solutions
aren't extra timed lessons.

## Five-stage learning path

| Stage | Goal | Ready to move on when you can... |
| --- | --- | --- |
| [1. Understand](#stage-1-understand) | Explain the protocol and its boundaries | Distinguish host, client, server, tool, resource, and prompt. |
| [2. Build](#stage-2-build) | Run and inspect a local server and client | Invoke a tool, inspect its arguments and result, and explain the transport. |
| [3. Secure](#stage-3-secure) | Protect access before sharing an integration | Distinguish authentication from authorization and reject an unauthorized operation. |
| [4. Apply](#stage-4-apply) | Test and use the integration in a real scenario | Demonstrate a passing test, explain a failure, and justify the deployment controls. |
| [5. Go further](#stage-5-go-further) | Choose a specialization or contribute | Complete a selected branch and document its assumptions and limitations. |

Each lesson has one **home stage** below. Folder numbers remain stable:
learning order isn't simply directory order. Supporting sample and solution
READMEs belong to the same stage as their parent lesson. References and the
glossary can be revisited at any stage.

## Stage 1: Understand

**Entry:** No MCP experience. **Level:** Beginner.
Read in this order; use the glossary as a reference rather than a memorization task.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [00 Introduction](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Core concepts](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [The 2026-07-28 specification](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Checkpoint:** Describe how a host uses a client to call a server, and give
one example each of a [resource](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), and tool. Explain why a tool
description doesn't grant permission to execute it. Continue to Build.

## Stage 2: Build

**Entry:** Understand checkpoint and one configured programming environment.
**Level:** Beginner. Start with the
[environment setup](./03-GettingStarted/README.md), then follow the core order.
The LLM client requires the provider configuration described in that lesson;
don't place credentials in source files.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [03.01 Your first server](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Client with an LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 VS Code integration](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 stdio transport](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Optional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Optional | [03.12 Configure MCP hosts](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Optional – cloud required | [03.16 What is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, paid resources) | 30-45 min |

For 03.02, the [complete client examples](./03-GettingStarted/02-client/complete_examples.md)
are optional supporting material, not another timed core step.

The optional lessons are alternative host/tooling practice, not prerequisites
for every later lesson. Use their listed editor and account requirements.
If you don't have a model-provider account, complete the local server/client
and transport work first and return to the LLM exercise later.

**Checkpoint:** Make a calculator call through your client, inspect the result,
and explain [stdio](./00-Introduction/glossary.md#stdio) versus
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Practice the local checks from [03.08 Testing](./03-GettingStarted/08-testing/README.md)
now if helpful; its home stage is Apply. Keep unauthenticated examples local,
then continue to Secure before using sensitive data or sharing a server.

## Stage 3: Secure

**Entry:** Build checkpoint. **Level:** Intermediate for hands-on work;
the security overview is beginner-accessible. Supporting readings have
their own levels below.
Read the overview before adding credentials to your application.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [02 Security overview](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Simple authentication](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 OAuth authorization](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

The Entra exercise needs the tenant/application configuration described in its
README. Read the design without provisioning if you don't have that access.
Basic authentication or a standalone
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstration isn't a replacement
for the MCP HTTP authorization flow.

Use these supporting readings as needed; all belong to Secure. Enterprise
checklists are optional references, not prerequisites for a first local server.

| Reading or exercise | Level | Estimated time |
| --- | --- | --- |
| [Security best practices](./02-Security/mcp-security-best-practices.md) | Intermediate to advanced | 30 min |
| [Security controls](./02-Security/mcp-security-controls.md) | Advanced | 40 min |
| [Best-practices quick reference](./02-Security/mcp-best-practices.md) | Intermediate | 30 min |
| [Azure Content Safety concepts](./02-Security/azure-content-safety.md) | Beginner to intermediate | 20 min |
| [Azure Content Safety implementation](./02-Security/azure-content-safety-implementation.md) (design reference) | Intermediate | 20 min |
| [CIMD and legacy DCR comparison](./02-Security/samples/cimd-dcr-auth/README.md) | Advanced | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) describes
client metadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
is the deprecated registration alternative.

**Checkpoint:** Explain [authentication](./00-Introduction/glossary.md#authentication)
versus [authorization](./00-Introduction/glossary.md#authorization), identify
which service an access token is intended for, and demonstrate denial of an
unauthorized request in your local exercise. The OAuth and Entra lessons live
here even though they're stored in module 05. Revisit them before the
deployment lesson and any identity-dependent Go further integration.

## Stage 4: Apply

**Entry:** Secure checkpoint. **Level:** Intermediate.
Return to module 03 for testing and deployment, then apply those skills in
module 04, review reliability in 08, and choose a case study from 09.
Deployment needs the platform-specific prerequisites in its lesson and can
incur charges; a deployment design isn't proof that an environment is ready.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [03.08 Testing](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Deployment](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Practical implementation](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Pagination](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Optional practice | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Best practices](./08-BestPractices/README.md) | 20-40 min |
| Optional practice | [08 Reliability sidecars](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Optional practice | [08 Tool design](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Case-study overview](./09-CaseStudy/README.md) | 20-40 min |

Choose a case study after the core practice. These are alternatives, not a
requirement to deploy every referenced service:

| Case study | Estimated time |
| --- | --- |
| [Travel agents](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps and YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Documentation retrieval, study plans, and editor integration](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Social publishing](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Checkpoint:** Run the checks for your chosen sample, explain one expected
failure, and identify its external-service and permission requirements.
Before sharing it, return to Secure and repeat Testing after configuration
changes. Continue to a Go further branch; you don't need to complete every branch.

## Stage 5: Go further

**Entry:** Apply checkpoint, plus the branch prerequisites below.
Choose topics that support your goal rather than reading all advanced lessons
in directory order. The [advanced-topic index](./05-AdvancedTopics/README.md)
and [sample index](./05-AdvancedTopics/samples/README.md) connect readings to
their implementations. OAuth and Entra remain assigned to Secure.

### Extend your implementation

**Level:** Advanced. Use your tested local server as a starting point.
Provider-backed topics require the credentials and resources named in each
lesson; direct provider generation isn't the deprecated MCP Sampling feature.

| Lesson | Additional prerequisite or focus | Estimated time |
| --- | --- | --- |
| [03.10 Advanced server usage](./03-GettingStarted/10-advanced/README.md) | Tools, resources, and prompts | 60-120 min |
| [03.14 Ask a user or a model (moved)](./03-GettingStarted/14-sampling/README.md) | Kept for old bookmarks; points to 3.18 (ask a user) and 5.6 or 3.3 (ask a model) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Compatible host with Apps support | 60-120 min |
| [03.16 What is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (optional – cloud required) | Azure subscription and a Foundry project with a toolbox (paid resources) | 30-45 min |
| [03.17 Stateless requests and explicit handles](./03-GettingStarted/17-stateless-core/README.md) | First server/client lessons; Python, TypeScript, or C# (Java and Rust ports cover the core exchange only); no cloud dependency | 45-60 min |
| [03.18 Multi-round-trip user input](./03-GettingStarted/18-multi-round-trip/README.md) | Stateless requests; Python, TypeScript, or C#; non-sensitive local input; URL mode in Python, with a Java URL-mode parity client | 45-60 min |
| [03.19 Subscriptions and change events](./03-GettingStarted/19-subscriptions/README.md) | Stateless requests and the caching lab; Python only; no cloud dependency | 30-45 min |
| [03.20 Migrate a November peer and prove which protocol ran](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Stateless requests; Python lab, with migration cards for Python, TypeScript, C#, Java, and Rust; no cloud dependency | 60-75 min |
| [05 Azure integration](./05-AdvancedTopics/mcp-integration/README.md) | Azure configuration for live work | 60-120 min |
| [05 Multimodality](./05-AdvancedTopics/mcp-multi-modality/README.md) | Model/provider support for selected media | 60-120 min |
| [05 OAuth deployment design appendix](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (optional) | [Local OAuth lesson](./05-AdvancedTopics/mcp-oauth2-demo/README.md) and [case studies](./09-CaseStudy/README.md) | 60-120 min |
| [05 Explicit context](./05-AdvancedTopics/mcp-root-contexts/README.md) | Resource URIs and authorization | 60-120 min |
| [05 Routing](./05-AdvancedTopics/mcp-routing/README.md) | Request handling and tool schemas | 60-120 min |
| [05 Call a model directly](./05-AdvancedTopics/mcp-sampling/README.md) | Explicit model-provider configuration, cost limits, and consent | 60-120 min |
| [05 Scaling](./05-AdvancedTopics/mcp-scaling/README.md) | Apply reliability and deployment lessons | 60-120 min |
| [05 Security hardening](./05-AdvancedTopics/mcp-security/README.md) | Revisit Secure first | 60-120 min |
| [05 Web-search tool sample](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI credentials for live search | 60-120 min |
| [05 Real-time streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP and cancellation | 60-120 min |
| [05 Real-time search](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Search workflow and result handling | 60-120 min |
| [05 Foundry agent integration](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry configuration for live integration | 60-120 min |
| [05 Context engineering](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicit context and tool results | 60-120 min |
| [05 Custom transports](./05-AdvancedTopics/mcp-transport/README.md) | Standard transports and JSON-RPC | 60-120 min |
| [05 Protocol features](./05-AdvancedTopics/mcp-protocol-features/README.md) | Discovery, metadata, and errors | 60-120 min |
| [05 Adversarial multi-agent reasoning](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agent orchestration and bounded tool access | 60-120 min |
| [05.18 Hosted agent with Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (optional – cloud required) | Lesson 03.16; Azure subscription, a Foundry project with a toolbox, and a deployed model (paid resources); Python or .NET only | 60-90 min |
| [05.19 Beta extensions: Skills, Server Cards, and Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (elective) | Protocol features; Python only; local poll-mode Events fixture | 45-60 min |
| [05.20 Tasks extension: return a task, not a promise](./05-AdvancedTopics/mcp-tasks/README.md) | Protocol features; Python or C#; local task store | 60-75 min |
| [05.21 Gateway policy: authorize the request a gateway actually forwards](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Stateless requests and OAuth basics; Python or TypeScript; local issuer; optional APIM policy is not applied | 75-90 min |
| [05.22 Enterprise auth: who issued this token, and for whom?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth basics and the [security lesson](./02-Security/README.md); Python or TypeScript; local issuers only, no Entra or Okta tenant | 60-90 min |

### Learn from the community

**Level:** Intermediate. Bring a concrete question or a small change to discuss.
Read 06, then 07; use the server guide as a reference rather than an endorsement
of every listed integration.

| Lesson | Estimated time |
| --- | --- |
| [06 Community contributions](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Discover is not the same as trust](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Lessons from early adoption](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Microsoft MCP server guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Build a complete workflow

**Level:** Intermediate. Follow the
[module 10 prerequisites](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
for Python, Git, the editor, and the selected browser/model exercises.
Complete these labs in order:

| Lab | Estimated time |
| --- | --- |
| [10.1 Explore models and agents](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Connect a browser agent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Build a weather server](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automate a development workflow](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Add database retrieval

**Level:** Advanced. Use the
[database and RAG lab overview](./11-MCPServerHandsOnLabs/README.md)
to choose offline exercises or configured PostgreSQL/Azure work.
Learn [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
and [embeddings](./00-Introduction/glossary.md#embedding) as application concepts,
not extra MCP primitives. Follow the labs in order; they build one application.

| Lab | Estimated time |
| --- | --- |
| [11.00 Introduction](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Architecture](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Security](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Setup](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 MCP server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Tools](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Semantic search](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Testing](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Deployment](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Elective: two real replicas](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Monitoring](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Best practices](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Explore another host

**Level:** Intermediate. Use the
[tooling overview](./12-tooling/README.md) and check the host's supported
protocol revision and permission model before connecting a server.

| Lesson | Estimated time |
| --- | --- |
| [12.01 MCP in the GitHub Copilot app](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Checkpoint:** Explain what your selected branch adds, reproduce its local
exercise where available, and distinguish local fixtures from live provider
behavior. Return to Testing and Secure whenever you change transports,
credentials, data access, or side effects.

## Keep learning

Use the [glossary](./00-Introduction/glossary.md) for definitions,
[official MCP documentation](https://modelcontextprotocol.io/) for protocol
guidance, and the [MCP GitHub organization](https://github.com/modelcontextprotocol)
for SDK and specification development.

To contribute a small improvement, follow
[Community contributions](./06-CommunityContributions/README.md).
The curriculum includes language-specific samples, source illustrations, and
automatically generated translations; use the English lesson and its sample
README as the starting point for a source change.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->