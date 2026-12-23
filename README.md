# Model Context Protocol (MCP) for beginners

![MCP-for-beginners](./images/mcp-beginners.png) 

[![GitHub contributors](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub issues](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub pull-requests](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub watchers](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub forks](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub stars](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

This open-source curriculum introduces the fundamentals of the Model Context Protocol (MCP) through real-world, cross-language examples in .NET (C#), Java, TypeScript, JavaScript, Rust, and Python. It's designed for developers and focuses on practical techniques for building modular, scalable, and secure AI workflows, from your first request-based server to discovery, authorization, testing, deployment, routing, and scaling.

## What you'll learn

- Explain MCP hosts, clients, servers, and their capabilities.
- Explain how MCP's stateless, request-based model works: there's no session to set up, servers describe themselves with `server/discover`, and each request carries its own metadata.
- Build and test an MCP server and connect a client.
- Apply security practices to MCP applications.
- Use MCP in practical projects and explore advanced patterns.

## Quick start

You'll need basic programming knowledge, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), and [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), which includes npm.

1. Clone the repository and open it in VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   To download without translations, use the sparse-checkout instructions in [Multi-language support](#multi-language-support).
2. Install and build the [TypeScript first-server sample](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Run `npm run inspector` as described in the sample. Use the patched Inspector 2.18.0 release, select the modern protocol, connect, and invoke `add` with `1` and `2`; the result should be `3`. The [Inspector guide](./03-GettingStarted/13-mcp-inspector/README.md) explains the tool and the 2.17.0 security advisory.

   If the Inspector package isn't available from your registry, follow the [source-build instructions](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), then run this command from the sample directory, replacing `<inspector-cli-path>` with the built CLI path:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continue with the [first-server lesson](./03-GettingStarted/01-first-server/README.md) and the [learning journey](#your-learning-journey). To use another language, choose a [calculator sample](#basic-mcp-calculator-samples), such as the [Python calculator](./03-GettingStarted/samples/python/README.md).

## MCP version

This curriculum targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP uses date-based protocol versions; see [specification versioning](https://modelcontextprotocol.io/specification/versioning) and [What's changed in MCP](https://github.com/microsoft/mcp-for-beginners/blob/main/01-CoreConcepts/mcp-2026-07-28.md) for details.

Version `2026-07-28` removes the `initialize` handshake and the `Mcp-Session-Id` protocol session. You don't open a session before calling a tool: each request includes the protocol version and client capabilities, and a client can call `server/discover` first to learn what a server supports. Applications can still keep their own state; MCP just doesn't require the protocol to carry it. Lessons that deliberately keep older behavior label it as legacy.

## Current status

As of December 4, 2026, the lessons and first-party samples in modules 00-12 target MCP `2026-07-28`. External servers, hosts, and providers that lessons mention might support other revisions.

- **Automated checks:** The [Sample validation workflow](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definition](./.github/workflows/samples-ci.yml)) passed 60 jobs on `main` at commit `7977ad14`; one conditional job was skipped. It includes Rust, Java, JavaScript and TypeScript, .NET, and Python. Some jobs are shared test suites that cover several samples. Later changes are validated in their own pull requests.
- **What the checks don't prove:** They run offline builds and tests. They don't run every code snippet in the lessons, and they don't exercise live model or cloud providers, sign-in flows, or graphical tools. Check each lesson's prerequisites for steps that need your own accounts or resources.
- **Details and history:** The [changelog](./changelog.md) lists curriculum changes by date. The [remediation report](./REMEDIATION_REPORT.md) records verification scope and remaining gaps, and the [audit report](./AUDIT_REPORT.md) is the historical December 2 baseline.
- **Translations:** Only the English files are updated by hand. Translated copies are generated and might lag behind recent English changes.

## Your learning journey

Follow these stages in order, or use the curriculum table to choose a topic.

1. **Understand:** Start with [introduction](./00-Introduction/README.md) and [core concepts](./01-CoreConcepts/README.md).
2. **Build:** Create a [first server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), and [LLM client](./03-GettingStarted/03-llm-client/README.md). Then explore [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), and the [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Optionally, try the [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) and other [MCP hosts](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Secure:** Study [security](./02-Security/README.md), [simple auth](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), and [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Apply:** Explore [testing](./03-GettingStarted/08-testing/README.md), [deployment](./03-GettingStarted/09-deployment/README.md), [practical implementation](./04-PracticalImplementation/README.md), [best practices](./08-BestPractices/README.md), and [case studies](./09-CaseStudy/README.md).
5. **Go further:** Choose from the remaining [advanced topics](./05-AdvancedTopics/README.md), [community contributions](./06-CommunityContributions/README.md), [early adoption lessons](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [database labs](./11-MCPServerHandsOnLabs/README.md), and [tooling](./12-tooling/README.md). Optionally, explore [advanced server usage](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md), and [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Complete curriculum

Times are approximate planning estimates, not measured durations, and exclude setup, downloads, and cloud provisioning. Indexes are for navigation, not extra timed lessons. **Beginner** assumes no MCP experience; **intermediate** assumes you can build a local tool; **advanced** assumes you can secure and test one. Each linked lesson provides its own prerequisites.

| Module | Topic | Description | Link | Level | Estimated time |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introduction to MCP | Overview of the Model Context Protocol and its significance in AI pipelines | [Read more](./00-Introduction/README.md) | Beginner | 20–40 min |
| 0.1 | MCP glossary | Plain-language definitions of hosts, clients, servers, discovery, authorization, and other core terms | [Glossary](./00-Introduction/glossary.md) | Beginner | Reference |
| 01 | Core Concepts Explained | In-depth exploration of core MCP concepts | [Read more](./01-CoreConcepts/README.md) | Beginner | 20–40 min |
| 1.1 | What's Changed in MCP (2026-07-28) | Stateless protocol, Extensions framework, and feature deprecations in the current specification | [Guide](https://github.com/microsoft/mcp-for-beginners/blob/main/01-CoreConcepts/mcp-2026-07-28.md) | Beginner | 20–40 min |
| 02 | Security in MCP | Security threats and best practices; enterprise checklists are optional | [Read more](./02-Security/README.md) | Beginner | 20–40 min |
| 2.1 | CIMD and DCR Authorization | Compare preferred CIMD registration with deprecated DCR fallback using a protected MCP server | [Sample](./02-Security/samples/cimd-dcr-auth/README.md) | Advanced | 60–120 min |
| 03 | Getting Started with MCP | Environment setup, basic servers/clients, integration | [Read more](./03-GettingStarted/README.md) | Beginner | Navigation |
| 3.1 | First Server | Create your first MCP server | [Guide](./03-GettingStarted/01-first-server/README.md) | Beginner | 45–90 min |
| 3.2 | First Client | Develop a basic MCP client | [Guide](./03-GettingStarted/02-client/README.md) | Beginner | 45–90 min |
| 3.3 | Client with LLM | Integrate large language models | [Guide](./03-GettingStarted/03-llm-client/README.md) | Beginner | 45–90 min |
| 3.4 | VS Code Integration | Consume MCP servers in VS Code | [Guide](./03-GettingStarted/04-vscode/README.md) | Beginner | 45–90 min |
| 3.5 | stdio Server | Create servers using stdio transport | [Guide](./03-GettingStarted/05-stdio-server/README.md) | Beginner | 45–90 min |
| 3.6 | HTTP Streaming | Implement HTTP streaming in MCP | [Guide](./03-GettingStarted/06-http-streaming/README.md) | Beginner | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Use Microsoft Foundry Toolkit with MCP | [Guide](./03-GettingStarted/07-aitk/README.md) | Beginner | 45–90 min |
| 3.8 | Testing | Test your MCP server implementation | [Guide](./03-GettingStarted/08-testing/README.md) | Intermediate | 45–90 min |
| 3.9 | Deployment | Deploy MCP servers to production | [Guide](./03-GettingStarted/09-deployment/README.md) | Intermediate | 60–120 min |
| 3.10 | Advanced server usage | Use advanced servers for advanced feature usage and improved architecture | [Guide](./03-GettingStarted/10-advanced/README.md) | Advanced | 60–120 min |
| 3.11 | Simple auth | A chapter showing you auth from the beginning and RBAC | [Guide](./03-GettingStarted/11-simple-auth/README.md) | Intermediate | 60–120 min |
| 3.12 | MCP Hosts | Configure Claude Desktop, Cursor, Cline, and other MCP hosts | [Guide](./03-GettingStarted/12-mcp-hosts/README.md) | Beginner | 45–90 min |
| 3.13 | MCP Inspector | Debug and test MCP servers with the Inspector tool | [Guide](./03-GettingStarted/13-mcp-inspector/README.md) | Beginner | 30–45 min |
| 3.14 | Ask a user or a model (moved) | Kept for old bookmarks: ask a user in 3.18, ask a model in 5.6 or 3.3 | [Where to go now](./03-GettingStarted/14-sampling/README.md) | Reference | 5 min |
| 3.15 | MCP Apps | Build MCP Apps | [Guide](./03-GettingStarted/15-mcp-apps/README.md) | Advanced | 60–120 min |
| 3.16 | What is Foundry Toolbox? | **Optional – cloud required.** List the tools in a Microsoft Foundry toolbox with MCP Inspector and Python; needs Azure (paid resources) | [Guide](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediate | 30–45 min |
| 3.17 | Stateless requests and explicit handles | Discovery, metadata, caller-bound baskets, and two replicas behind round-robin routing; Python, TypeScript, C#, plus Java and Rust ports of the core exchange | [Guide](./03-GettingStarted/17-stateless-core/README.md) | Intermediate | 45–60 min |
| 3.18 | Multi-round-trip user input | Elicitation, explicit consent, protected continuation state, and safe retries; URL mode asks in the browser without exposing credentials; Python, TypeScript, C#, plus a Java URL-mode parity client | [Guide](./03-GettingStarted/18-multi-round-trip/README.md) | Intermediate | 45–60 min |
| 3.19 | Subscriptions and change events | Listen for changes, acknowledge, filter, re-listen after a dropped stream, and dedupe retries with an operation key; Python | [Guide](./03-GettingStarted/19-subscriptions/README.md) | Intermediate | 30–45 min |
| 3.20 | Migrate a November peer | Probe old and new peers, fall back only when allowed and never on an authorization error, and prove which revision ran with a wire trace; Python lab with migration cards for Python, TypeScript, C#, Java, and Rust | [Guide](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Advanced | 60–75 min |
| 04 | Practical Implementation | SDKs, debugging, testing, reusable prompt templates | [Read more](./04-PracticalImplementation/README.md) | Intermediate | 60–120 min |
| 4.1 | Pagination | Handle large result sets with cursor-based pagination | [Guide](./04-PracticalImplementation/pagination/README.md) | Intermediate | 45–90 min |
| 4.2 | Caching | Cache a catalog without sharing a tenant's data: `ttlMs`, `cacheScope`, private caches per authorization context, and invalidation on change | [Guide](./04-PracticalImplementation/caching/README.md) | Intermediate | 30–45 min |
| 05 | Advanced Topics in MCP | Multi-modal AI, scaling, enterprise use | [Read more](./05-AdvancedTopics/README.md) | Advanced | Navigation |
| 5.1 | Azure Integration | MCP Integration with Azure | [Guide](./05-AdvancedTopics/mcp-integration/README.md) | Advanced | 60–120 min |
| 5.2 | Multi-modality | Working with multiple modalities | [Guide](./05-AdvancedTopics/mcp-multi-modality/README.md) | Advanced | 60–120 min |
| 5.3 | OAuth2 Demo | Implement OAuth2 authentication | [Guide](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermediate | 60–120 min |
| 5.4 | Explicit context | Use arguments, resource URIs, and server-minted handles; legacy Roots are deprecated in MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-root-contexts/README.md) | Advanced | 60–120 min |
| 5.5 | Routing | MCP routing strategies | [Guide](./05-AdvancedTopics/mcp-routing/README.md) | Advanced | 60–120 min |
| 5.6 | Call a model directly | Generate with a model provider directly, with cost limits and separate consent; legacy Sampling is deprecated in MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-sampling/README.md) | Advanced | 60–120 min |
| 5.7 | Scaling | Scale MCP implementations | [Guide](./05-AdvancedTopics/mcp-scaling/README.md) | Advanced | 60–120 min |
| 5.8 | Security | Advanced security considerations | [Guide](./05-AdvancedTopics/mcp-security/README.md) | Advanced | 60–120 min |
| 5.9 | Web Search | Implement web search capabilities | [Guide](./05-AdvancedTopics/web-search-mcp/README.md) | Advanced | 60–120 min |
| 5.10 | Realtime Streaming | Build realtime streaming functionality | [Guide](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Advanced | 60–120 min |
| 5.11 | Realtime Search | Implement realtime search | [Guide](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Advanced | 60–120 min |
| 5.12 | Entra ID Auth | Authentication with Microsoft Entra ID | [Guide](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermediate | 60–120 min |
| 5.13 | Foundry Integration | Integrate with Microsoft Foundry | [Guide](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Advanced | 60–120 min |
| 5.14 | Context Engineering | Techniques for effective context engineering | [Guide](./05-AdvancedTopics/mcp-contextengineering/README.md) | Advanced | 60–120 min |
| 5.15 | MCP Custom Transport | Custom Transport implementations | [Guide](./05-AdvancedTopics/mcp-transport/README.md) | Advanced | 60–120 min |
| 5.16 | Protocol Features | Progress notifications, cancellation, resource templates | [Guide](./05-AdvancedTopics/mcp-protocol-features/README.md) | Advanced | 60–120 min |
| 5.17 | Adversarial Multi-Agent Reasoning | Two agents argue opposite sides using shared MCP tools, evaluated by a judge agent | [Guide](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Advanced | 60–120 min |
| 5.18 | Hosted Agent with Foundry Toolbox | **Optional – cloud required.** Python or .NET hosted agent that uses a Foundry toolbox, with a caller-side approval check, version pinning and tool search; needs Azure (paid resources) | [Guide](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Advanced | 60–90 min |
| 5.19 | Beta extensions | **Elective.** Compare Skills, Server Cards and Events by lifecycle stage; run a local poll-mode Events fixture | [Guide](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Advanced | 45–60 min |
| 5.20 | Tasks extension | Return a task, not a promise: opt in, poll, supply input, cancel, and resume after a restart (Beta extension); Python, C# | [Guide](./05-AdvancedTopics/mcp-tasks/README.md) | Advanced | 60–75 min |
| 5.21 | Gateway policy | Authorize the request a gateway actually forwards: check routing and `Mcp-Param-*` headers against the body, authorize from the token, step up scopes, propagate W3C trace context, and retry lost writes safely; Python, TypeScript; optional APIM policy | [Guide](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Advanced | 75–90 min |
| 5.22 | Enterprise auth (elective) | Who issued this token, and for whom? Compare user delegation, client credentials (M2M) and the Enterprise-Managed Authorization ID-JAG exchange by issuer and audience, with local issuers only; Python, TypeScript | [Guide](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Advanced | 60–90 min |
| 06 | Community Contributions | How to contribute to the MCP ecosystem | [Guide](./06-CommunityContributions/README.md) | Intermediate | 20–40 min |
| 6.1 | Discover is not the same as trust | Validate a registry listing, pin tool definitions, and keep discovery separate from permission | [Guide](./06-CommunityContributions/discover-vs-trust/README.md) | Intermediate | 45–60 min |
| 07 | Insights from Early Adoption | Real-world implementation stories | [Guide](./07-LessonsfromEarlyAdoption/README.md) | Intermediate | 20–40 min |
| 7.1 | Microsoft MCP servers | Explore Microsoft MCP server examples | [Guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermediate | 20–40 min |
| 08 | Best Practices for MCP | Performance, fault-tolerance, resilience | [Guide](./08-BestPractices/README.md) | Intermediate | 20–40 min |
| 8.1 | Reliability sidecars | Explore reliability patterns | [Guide](./08-BestPractices/reliability-sidecars/README.md) | Intermediate | 60–120 min |
| 8.2 | Tool design | Design tools a model can choose and a client can trust: structured results, schema limits, pinned definitions | [Guide](./08-BestPractices/tool-design/README.md) | Intermediate | 60–90 min |
| 09 | MCP Case Studies | Practical implementation examples | [Guide](./09-CaseStudy/README.md) | Intermediate | 20–40 min |
| 9.1 | Documentation MCP case study | Explore a documentation server scenario | [Guide](./09-CaseStudy/docs-mcp/README.md) | Intermediate | 45–90 min |
| 10 | Hands-on Workshop | Building an MCP Server with Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermediate | Navigation |
| 10.1 | Models and agents | Explore models and agents | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermediate | 45–90 min |
| 10.2 | Browser agent | Connect a browser agent | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermediate | 45–90 min |
| 10.3 | Weather server | Build a weather server | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermediate | 45–90 min |
| 10.4 | Development workflow | Automate a Git and editor workflow | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermediate | 45–90 min |
| 11 | MCP Server Database Integration | Comprehensive 13-lab hands-on learning path for PostgreSQL integration | [Labs](./11-MCPServerHandsOnLabs/README.md) | Advanced | Navigation |
| 11.1 | Introduction | Overview of MCP with database integration and retail analytics use case | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Advanced | 45–90 min each |
| 11.2 | Core Architecture | Understanding MCP server architecture, database layers, and security patterns | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Advanced | 45–90 min each |
| 11.3 | Security & Multi-Tenancy | Row Level Security, authentication, and multi-tenant data access | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Advanced | 45–90 min each |
| 11.4 | Environment Setup | Setting up development environment, Docker, Azure resources | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Advanced | 45–90 min each |
| 11.5 | Database Design | PostgreSQL setup, retail schema design, and sample data | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Advanced | 45–90 min each |
| 11.6 | MCP Server Implementation | Building a server with database integration | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Advanced | 45–90 min each |
| 11.7 | Tool Development | Creating database query tools and schema introspection | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Advanced | 45–90 min each |
| 11.8 | Semantic Search | Implementing vector embeddings with Azure OpenAI and pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Advanced | 45–90 min each |
| 11.9 | Testing & Debugging | Testing strategies, debugging tools, and validation approaches | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Advanced | 45–90 min each |
| 11.10 | VS Code Integration | Configuring VS Code MCP integration and AI Chat usage | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Advanced | 45–90 min each |
| 11.11 | Deployment Strategies | Docker deployment, Azure Container Apps, and scaling considerations | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Advanced | 45–90 min each |
| 11.11a | Two real replicas | **Elective.** Run the same call on two replica processes with a shared store, recycle one, retry safely, and correlate traces; optional budget-capped Azure template | [Guide](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Advanced | 45–60 min |
| 11.12 | Monitoring | Application Insights, logging, performance monitoring | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Advanced | 45–90 min each |
| 11.13 | Best Practices | Performance optimization, security hardening, and production tips | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Advanced | 45–90 min each |
| 12 | Tooling | Connect MCP servers to host applications | [Guide](./12-tooling/README.md) | Intermediate | 20–40 min |
| 12.1 | Copilot app | Use MCP servers in the Copilot app | [Guide](./12-tooling/01-copilot-app/README.md) | Intermediate | 45–90 min |

## Sample code projects

Choose a calculator sample to start, then explore the practical implementations.

### Basic MCP calculator samples

| Language | Description | Link |
|----------|-------------|------|
| C# | MCP Server Example | [View Code](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP Calculator | [View Code](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP Demo | [View Code](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP Server | [View Code](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP Example | [View Code](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP Example | [View Code](./03-GettingStarted/samples/rust/README.md) |

### Advanced MCP implementations

| Language | Description | Link |
|----------|-------------|------|
| C# | Advanced Sample | [View Code](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | Container App Example | [View Code](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Advanced Sample | [View Code](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Complex Implementation | [View Code](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Container Sample | [View Code](./04-PracticalImplementation/samples/typescript/README.md) |

## Essential background

MCP is a protocol: a shared set of rules for exchanging information. An MCP **host** is an application that manages interactions with a model and creates an MCP **client** for each MCP **server** it connects to. Each client communicates with exactly one server. Servers expose capabilities such as tools, resources, and prompts. The model itself isn't the MCP client.

## Help and resources

- Use the [study guide](./study_guide.md) for a visual map and suggested learning paths, the [glossary](./00-Introduction/glossary.md) for unfamiliar terms, and the [changelog](./changelog.md) for curriculum updates.
- Join the [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) to discuss MCP, or visit the [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) for product feedback and errors.
- Explore the [MCP documentation](https://modelcontextprotocol.io/) and [MCP community](https://modelcontextprotocol.io/community/communication).

### Multi-language support

#### Translations maintained with [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](./translations/ar/README.md) | [Bengali](./translations/bn/README.md) | [Bulgarian](./translations/bg/README.md) | [Burmese (Myanmar)](./translations/my/README.md) | [Chinese (Simplified)](./translations/zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](./translations/zh-HK/README.md) | [Chinese (Traditional, Macau)](./translations/zh-MO/README.md) | [Chinese (Traditional, Taiwan)](./translations/zh-TW/README.md) | [Croatian](./translations/hr/README.md) | [Czech](./translations/cs/README.md) | [Danish](./translations/da/README.md) | [Dutch](./translations/nl/README.md) | [Estonian](./translations/et/README.md) | [Finnish](./translations/fi/README.md) | [French](./translations/fr/README.md) | [German](./translations/de/README.md) | [Greek](./translations/el/README.md) | [Hebrew](./translations/he/README.md) | [Hindi](./translations/hi/README.md) | [Hungarian](./translations/hu/README.md) | [Indonesian](./translations/id/README.md) | [Italian](./translations/it/README.md) | [Japanese](./translations/ja/README.md) | [Kannada](./translations/kn/README.md) | [Khmer](./translations/km/README.md) | [Korean](./translations/ko/README.md) | [Lithuanian](./translations/lt/README.md) | [Malay](./translations/ms/README.md) | [Malayalam](./translations/ml/README.md) | [Marathi](./translations/mr/README.md) | [Nepali](./translations/ne/README.md) | [Nigerian Pidgin](./translations/pcm/README.md) | [Norwegian](./translations/no/README.md) | [Persian (Farsi)](./translations/fa/README.md) | [Polish](./translations/pl/README.md) | [Portuguese (Brazil)](./translations/pt-BR/README.md) | [Portuguese (Portugal)](./translations/pt-PT/README.md) | [Punjabi (Gurmukhi)](./translations/pa/README.md) | [Romanian](./translations/ro/README.md) | [Russian](./translations/ru/README.md) | [Serbian (Cyrillic)](./translations/sr/README.md) | [Slovak](./translations/sk/README.md) | [Slovenian](./translations/sl/README.md) | [Spanish](./translations/es/README.md) | [Swahili](./translations/sw/README.md) | [Swedish](./translations/sv/README.md) | [Tagalog (Filipino)](./translations/tl/README.md) | [Tamil](./translations/ta/README.md) | [Telugu](./translations/te/README.md) | [Thai](./translations/th/README.md) | [Turkish](./translations/tr/README.md) | [Ukrainian](./translations/uk/README.md) | [Urdu](./translations/ur/README.md) | [Vietnamese](./translations/vi/README.md)

> **Prefer to Clone Locally?**
>
> This repository includes 50+ language translations which significantly increases the download size. To clone without translations, use sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> This gives you everything you need to complete the course with a much faster download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contributing to the Learning Community

This curriculum grows stronger with contributions from learners like you! Whether you're fixing a typo, suggesting a clearer explanation, or adding a new example, your contributions help other beginners succeed.

Thanks to Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) for contributing code samples.

The contribution process is designed to be welcoming and supportive. Most contributions require a Contributor License Agreement (CLA), but the automated tools will guide you through the process smoothly.

## 📜 Open Source Learning

This entire curriculum is available under the MIT [LICENSE](./LICENSE), meaning you can use, modify, and share it freely. This supports our mission of making MCP knowledge accessible to developers everywhere.
## 🤝 Contribution Guidelines

This project welcomes contributions and suggestions.  Most contributions require you to agree to a
Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us
the rights to use your contribution. For details, visit <https://cla.opensource.microsoft.com>.

When you submit a pull request, a CLA bot will automatically determine whether you need to provide
a CLA and decorate the PR appropriately (e.g., status check, comment). Simply follow the instructions
provided by the bot. You will only need to do this once across all repos using our CLA.

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or
contact [opencode@microsoft.com](mailto:opencode@microsoft.com) with any additional questions or comments.

---

*Ready to start your MCP journey? Begin with [Module 00 - Introduction to MCP](./00-Introduction/README.md) and take your first steps into the world of Model Context Protocol development!*



## 🎒 Other Courses
Our team produces other courses! Check out:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for Beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for Beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for Beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD for Beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for Beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for Beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents for Beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI Series
[![Generative AI for Beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Core Learning
[![ML for Beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science for Beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for Beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity for Beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web Dev for Beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for Beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR Development for Beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Series
[![Copilot for AI Paired Programming](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
