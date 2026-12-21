# MCP for Beginners study guide

Follow five stages from understanding MCP to building, securing, and applying
your own integration. Start from the [main README](./README.md), use the lesson
map below to plan your study, and keep the
[glossary](./00-Introduction/glossary.md) nearby for terms wey you no sabi.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Dem check the specification and linked curriculum entry points on
December 3, 2026. The revision wey one lesson target no guarantee say every
external host or service support am; follow the compatibility notes for that lesson.

## Choose your path

- **You new to MCP:** Start for [Understand](#stage-1-understand), then finish
  [Build](#stage-2-build), [Secure](#stage-3-secure), and
  [Apply](#stage-4-apply) before you choose one [Go further](#stage-5-go-further) topic.
- **Optional fast track:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Estimated 180-345 minutes (around 3-6 hours), setup no dey inside.** Dis route
  skip Build lessons; come back to dem from [Stage 2](#stage-2-build) before you
  depend on LLM clients, host integrations, or remote transports.
- **You don build local server already:** Check the Understand and Build milestones,
  then start for Secure. Choose one language, no be every implementation.
- **You dey explore without cloud access:** Follow Understand and the local
  server/and client exercises for Build. Model-provider, identity-provider, and
  deployment exercises get different prerequisites; no provision services
  just to read the curriculum.

## Before you start

You no need MCP experience or cloud account for Understand. For Build, you gats sabi
edit file and run terminal command for one supported language.
Use [Getting started](./03-GettingStarted/README.md) to prepare the runtime,
package manager, and editor for that language. Each sample README get its own
dependencies and commands.

A [host](./00-Introduction/glossary.md#host) manage model access and permissions;
im [clients](./00-Introduction/glossary.md#client) dey communicate with
[servers](./00-Introduction/glossary.md#server). The model fit suggest one
[tool](./00-Introduction/glossary.md#tool) call, but e no be the MCP client.
Start with local calculator before you connect real data or tools wey fit write.

**Levels dey describe the skills you need to start:** Beginner mean say you never do MCP work before;
intermediate mean say you fit build and inspect local tool; advanced mean say you
fit test am too and explain the authorization boundaries.

**All times na planning estimates, no be time wey dem measure for finishing.** Allow
20-40 minutes for concept or case-study reading, 45-90 minutes for normal
hands-on lesson, and 60-120 minutes for advanced integration. Dem show
exceptions below. Times no include runtime installation, downloads, cloud provisioning,
and troubleshooting. Navigation indexes and alternative language solutions
no be extra lessons wey get time estimate.

## Five-stage learning path

| Stage | Goal | You fit move on when you fit... |
| --- | --- | --- |
| [1. Understand](#stage-1-understand) | Explain the protocol and where e end | Tell the difference between host, client, server, tool, resource, and prompt. |
| [2. Build](#stage-2-build) | Run and inspect local server and client | Call one tool, inspect im arguments and result, and explain the transport. |
| [3. Secure](#stage-3-secure) | Protect access before you share integration | Tell the difference between authentication and authorization and reject operation wey no get permission. |
| [4. Apply](#stage-4-apply) | Test and use the integration for real situation | Show say one test pass, explain one failure, and justify the deployment controls. |
| [5. Go further](#stage-5-go-further) | Choose specialization or contribute | Finish one branch wey you choose and document im assumptions and limitations. |

Each lesson get one **main stage** wey dey below. Folder numbers remain the same:
the learning order no be just the directory order. Supporting sample and solution
READMEs dey the same stage as the lesson wey dem belong to. You fit come back to references and the
glossary for any stage.

## Stage 1: Understand

**Entry:** You never get MCP experience. **Level:** Beginner.
Read am in dis order; use the glossary to check meaning, no be to memorize am.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [00 Introduction](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Core concepts](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [The 2026-07-28 specification](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Checkpoint:** Describe how host dey use client to call server, and give
one example each of [resource](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), and tool. Explain why tool
description no give permission to run am. Continue to Build.

## Stage 2: Build

**Entry:** Understand checkpoint and one programming environment wey you don configure.
**Level:** Beginner. Start with the
[environment setup](./03-GettingStarted/README.md), then follow the main order.
The LLM client need the provider configuration wey that lesson describe;
no put credentials inside source files.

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
| Optional – cloud dey required | [03.16 What is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, paid resources) | 30-45 min |

For 03.02, the [complete client examples](./03-GettingStarted/02-client/complete_examples.md)
na optional supporting material, no be another timed main step.

The optional lessons na alternative host/tooling practice, no be prerequisite
for every lesson wey come later. Use the editor and account requirements wey dem list.
If you no get model-provider account, finish the local server/and client
and transport work first, then come back to the LLM exercise later.

For Inspector, use the patched 2.18.0 release and choose the modern protocol.
If your registry no get that version, the
[Inspector guide](./03-GettingStarted/13-mcp-inspector/README.md) get link to a
CLI alternative wey dem build from source. No use the affected 2.17.0 release instead.

**Checkpoint:** Make calculator call through your client, inspect the result,
and explain [stdio](./00-Introduction/glossary.md#stdio) against
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Practice the local checks from [03.08 Testing](./03-GettingStarted/08-testing/README.md)
now if you want; im main stage na Apply. Keep examples wey no get authentication local,
then continue to Secure before you use sensitive data or share server.

## Stage 3: Secure

**Entry:** Build checkpoint. **Level:** Intermediate for hands-on work;
the security overview dey easy for beginner to understand. Supporting readings
get their own levels below.
Read the overview before you add credentials to your application.

| Order | Lesson | Estimated time |
| --- | --- | --- |
| 1 | [02 Security overview](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Simple authentication](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 OAuth authorization](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

The Entra exercise need the tenant/application configuration wey dey explained for im
README. Read about the design without provisioning if you no get that access.
Basic authentication or standalone
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstration no fit replace
the MCP HTTP authorization flow.

Use these supporting readings when you need dem; all of dem dey under Secure. Enterprise
checklists na optional references, no be prerequisite for first local server.

| Reading or exercise | Level | Estimated time |
| --- | --- | --- |
| [Security best practices](./02-Security/mcp-security-best-practices.md) | Intermediate to advanced | 30 min |
| [Security controls](./02-Security/mcp-security-controls.md) | Advanced | 40 min |
| [Best-practices quick reference](./02-Security/mcp-best-practices.md) | Intermediate | 30 min |
| [Azure Content Safety concepts](./02-Security/azure-content-safety.md) | Beginner to intermediate | 20 min |
| [Azure Content Safety implementation](./02-Security/azure-content-safety-implementation.md) (design reference) | Intermediate | 20 min |
| [CIMD and legacy DCR comparison](./02-Security/samples/cimd-dcr-auth/README.md) | Advanced | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) dey describe
client metadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
na the old registration alternative wey dem don deprecate.

**Checkpoint:** Explain [authentication](./00-Introduction/glossary.md#authentication)
against [authorization](./00-Introduction/glossary.md#authorization), identify
the service wey access token dey meant for, and show say unauthorized request go fail for your
local exercise. The OAuth and Entra lessons dey here even though dem dey inside module 05. Come back to dem before the
deployment lesson and any Go further integration wey depend on identity.
Review dem before the deployment lesson and any identity-dependent Go further integration.

## Stage 4: Apply

**Entry:** Secure checkpoint. **Level:** Intermediate.
Go back to module 03 for testing and deployment, then use those skills for
module 04, check reliability for 08, and choose case study from 09.
Deployment need the platform-specific prerequisites wey dey for im lesson and fit
cost money; deployment design no prove say environment dey ready.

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

Choose case study after the main practice. Dem na different options, no be
requirement to deploy every service wey dem mention:

| Case study | Estimated time |
| --- | --- |
| [Travel agents](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps and YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Documentation retrieval, study plans, and editor integration](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Social publishing](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Checkpoint:** Run checks for the sample wey you choose, explain one expected
failure, and identify the external service and permission wey e need.
Before you share am, go back to Secure and repeat Testing after configuration
changes. Continue to one Go further branch; you no need complete every branch.

## Stage 5: Go further

**Entry:** Apply checkpoint, plus the branch prerequisites wey dey below.
Choose topics wey support your goal instead of reading all advanced lessons
for directory order. The [advanced-topic index](./05-AdvancedTopics/README.md)
and [sample index](./05-AdvancedTopics/samples/README.md) connect readings to
their implementations. OAuth and Entra still dey under Secure.

### Extend your implementation

**Level:** Advanced. Use your tested local server as starting point.
Topics wey use provider need the credentials and resources wey each lesson
name; direct provider generation no be the deprecated MCP Sampling feature.
For the direct generation exercise, choose a supported deployment wey dey compatible
with the Responses API and reasoning-effort settings. Check the lesson prerequisites
and costs; local tests no need cloud account.

| Lesson | Extra prerequisite or focus | Estimated time |
| --- | --- | --- |
| [03.10 Advanced server usage](./03-GettingStarted/10-advanced/README.md) | Tools, resources, and prompts | 60-120 min |
| [03.14 Ask a user or a model (moved)](./03-GettingStarted/14-sampling/README.md) | Keep am for old bookmarks; e point to 3.18 (ask a user) and 5.6 or 3.3 (ask a model) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Host wey support Apps and dey compatible | 60-120 min |
| [03.16 What is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (optional – cloud required) | Azure subscription and Foundry project wey get toolbox (paid resources) | 30-45 min |
| [03.17 Stateless requests and explicit handles](./03-GettingStarted/17-stateless-core/README.md) | First server/client lessons; Python, TypeScript, or C# (Java and Rust ports cover only the main exchange); no cloud dependency | 45-60 min |
| [03.18 Multi-round-trip user input](./03-GettingStarted/18-multi-round-trip/README.md) | Stateless requests; Python, TypeScript, or C#; non-sensitive local input; URL mode for Python, with Java URL-mode parity client | 45-60 min |
| [03.19 Subscriptions and change events](./03-GettingStarted/19-subscriptions/README.md) | Stateless requests and caching lab; Python only; no cloud dependency | 30-45 min |
| [03.20 Migrate a November peer and prove which protocol run](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Stateless requests; Python lab, with migration cards for Python, TypeScript, C#, Java, and Rust; no cloud dependency | 60-75 min |
| [05 Azure integration](./05-AdvancedTopics/mcp-integration/README.md) | Azure configuration for live work | 60-120 min |
| [05 Multimodality](./05-AdvancedTopics/mcp-multi-modality/README.md) | Model/provider support for the media wey you choose | 60-120 min |
| [05 OAuth deployment design appendix](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (optional) | [Local OAuth lesson](./05-AdvancedTopics/mcp-oauth2-demo/README.md) and [case studies](./09-CaseStudy/README.md) | 60-120 min |
| [05 Explicit context](./05-AdvancedTopics/mcp-root-contexts/README.md) | Resource URIs and authorization | 60-120 min |
| [05 Routing](./05-AdvancedTopics/mcp-routing/README.md) | Request handling and tool schemas | 60-120 min |
| [05 Call a model directly](./05-AdvancedTopics/mcp-sampling/README.md) | Clear model-provider configuration, cost limits, and consent | 60-120 min |
| [05 Scaling](./05-AdvancedTopics/mcp-scaling/README.md) | Apply reliability and deployment lessons | 60-120 min |
| [05 Security hardening](./05-AdvancedTopics/mcp-security/README.md) | First, go over Secure again | 60-120 min |
| [05 Web-search tool sample](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI credentials for live search | 60-120 min |
| [05 Real-time streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP and cancellation | 60-120 min |
| [05 Real-time search](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Search workflow and result handling | 60-120 min |
| [05 Foundry agent integration](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry configuration for live integration | 60-120 min |
| [05 Context engineering](./05-AdvancedTopics/mcp-contextengineering/README.md) | Clear context and tool results | 60-120 min |
| [05 Custom transports](./05-AdvancedTopics/mcp-transport/README.md) | Standard transports and JSON-RPC | 60-120 min |
| [05 Protocol features](./05-AdvancedTopics/mcp-protocol-features/README.md) | Discovery, metadata, and errors | 60-120 min |
| [05 Adversarial multi-agent reasoning](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agent orchestration and limited tool access | 60-120 min |
| [05.18 Hosted agent with Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (optional – cloud required) | Lesson 03.16; Azure subscription, Foundry project wey get toolbox, and deployed model (paid resources); Python or .NET only | 60-90 min |
| [05.19 Beta extensions: Skills, Server Cards, and Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (elective) | Protocol features; Python only; local poll-mode Events fixture | 45-60 min |
| [05.20 Tasks extension: return a task, no be promise](./05-AdvancedTopics/mcp-tasks/README.md) | Protocol features; Python or C#; local task store | 60-75 min |
| [05.21 Gateway policy: authorize the request wey gateway really forward](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Stateless requests and OAuth basics; Python or TypeScript; local issuer; optional APIM policy no dey applied | 75-90 min |
| [05.22 Enterprise auth: who issue this token, and for who?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth basics and the [security lesson](./02-Security/README.md); Python or TypeScript; local issuers only, no Entra or Okta tenant | 60-90 min |

### Learn from the community

**Level:** Intermediate. Come with one clear question or small change to discuss.
Read 06, then 07; use the server guide as reference, no be endorsement
of every integration wey dem list.

| Lesson | Estimated time |
| --- | --- |
| [06 Community contributions](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Discover no be the same as trust](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Lessons from early adoption](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Microsoft MCP server guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Build one complete workflow

**Level:** Intermediate. Follow the
[module 10 prerequisites](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
for Python, Git, the editor, and the browser wey you choose/model exercises.
Complete these labs in this order:

| Lab | Estimated time |
| --- | --- |
| [10.1 Explore models and agents](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Connect a browser agent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Build a weather server](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automate a development workflow](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Add database retrieval

**Level:** Advanced. Use the
[database and RAG lab overview](./11-MCPServerHandsOnLabs/README.md)
to choose offline exercises or PostgreSQL wey don configure/Azure work.
Learn [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
and [embeddings](./00-Introduction/glossary.md#embedding) as application concepts,
no be extra MCP primitives. Follow the labs in order; dem dey build one application.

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
[tooling overview](./12-tooling/README.md) and check the host supported
protocol revision and permission model before you connect server.

| Lesson | Estimated time |
| --- | --- |
| [12.01 MCP in the GitHub Copilot app](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Checkpoint:** Explain wetin the branch wey you choose add, repeat its local
exercise where e dey available, and tell the difference between local fixtures and live provider
behavior. Go back to Testing and Secure anytime you change transports,
credentials, data access, or side effects.

## Continue to learn

Use the [glossary](./00-Introduction/glossary.md) for definitions,
[official MCP documentation](https://modelcontextprotocol.io/) for protocol
guidance, and the [MCP GitHub organization](https://github.com/modelcontextprotocol)
for SDK and specification development.

To contribute one small improvement, follow
[Community contributions](./06-CommunityContributions/README.md).
The curriculum get samples for different languages, source illustrations, and
translations wey dem generate automatically; use the English lesson and its sample
README as starting point for source change.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->