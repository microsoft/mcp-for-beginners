# Model Context Protocol (MCP) for people wey just dey start

![MCP-for-beginners](../../translated_images/pcm/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub contributors](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub issues](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub pull-requests](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub watchers](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub forks](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub stars](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Dis open-source curriculum dey introduce di basic tins for Model Context Protocol (MCP) through real-life examples wey use different programming languages for .NET (C#), Java, TypeScript, JavaScript, Rust, and Python. Dem design am for developers, and e focus on practical ways to build modular, scalable, and secure AI workflows, from your first request-based server reach discovery, authorization, testing, deployment, routing, and scaling.

## Wetin you go learn

- Explain MCP hosts, clients, servers, and wetin dem fit do.
- Explain how MCP stateless, request-based model dey work: no session to set up, servers dey describe demself with `server/discover`, and each request get im own metadata.
- Build and test MCP server, then connect client.
- Use security practices for MCP applications.
- Use MCP for practical projects and explore advanced patterns.

## Quick start

You go need basic programming knowledge, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), and [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), wey get npm inside.

1. Clone di repository and open am for VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   To download am without translations, use di sparse-checkout instructions for [Support for plenty languages](#multi-language-support).
2. Install and build di [TypeScript first-server sample](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Run `npm run inspector` as di sample explain. Use di patched Inspector 2.18.0 release, select di modern protocol, connect, and call `add` with `1` and `2`; di result suppose be `3`. Di [Inspector guide](./03-GettingStarted/13-mcp-inspector/README.md) explain di tool and di 2.17.0 security advisory.

   If your registry no get di Inspector package, follow di [instructions to build am from source](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), then run dis command from di sample directory, and replace `<inspector-cli-path>` with di built CLI path:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continue with di [first-server lesson](./03-GettingStarted/01-first-server/README.md) and di [learning journey](#your-learning-journey). To use another language, choose one [calculator sample](#basic-mcp-calculator-samples), like di [Python calculator](./03-GettingStarted/samples/python/README.md).

## MCP version

Dis curriculum dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP dey use protocol versions wey get date; see [how specification versions dey work](https://modelcontextprotocol.io/specification/versioning) and [Wetin change for MCP](./01-CoreConcepts/mcp-2026-07-28.md) for more details.

Version `2026-07-28` comot di `initialize` handshake and di `Mcp-Session-Id` protocol session. You no need open session before you call tool: each request get di protocol version and client capabilities, and client fit call `server/discover` first to find out wetin server fit do. Applications still fit keep dem own state; MCP just no require make protocol carry am. Lessons wey purposely keep old behavior go mark am as legacy.

## Current status

As of December 4, 2026, di lessons and first-party samples for modules 00-12 dey target MCP `2026-07-28`. External servers, hosts, and providers wey lessons mention fit support other versions.

- **Automatic checks:** Di [Sample validation workflow](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definition](../../.github/workflows/samples-ci.yml)) pass 60 jobs on `main` for commit `7977ad14`; dem skip one conditional job. E include Rust, Java, JavaScript and TypeScript, .NET, and Python. Some jobs na shared test suites wey cover several samples. Dem dey validate later changes inside their own pull requests.
- **Wetin di checks no prove:** Dem dey run offline builds and tests. Dem no dey run every code snippet for di lessons, and dem no dey test live model or cloud providers, sign-in flows, or graphical tools. Check each lesson prerequisites for steps wey need your own accounts or resources.
- **Details and history:** Di [changelog](./changelog.md) dey list curriculum changes by date. Di [remediation report](./REMEDIATION_REPORT.md) dey record wetin dem verify and di remaining gaps, while di [audit report](./AUDIT_REPORT.md) na di historical December 2 baseline.
- **Translations:** Na only English files dem dey update by hand. Dem dey generate translated copies, and dem fit no catch up with recent English changes.

## Your learning journey

Follow dis stages one by one, or use di curriculum table to choose topic.

1. **Understand:** Start with [introduction](./00-Introduction/README.md) and [main concepts](./01-CoreConcepts/README.md).
2. **Build:** Create [first server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), and [LLM client](./03-GettingStarted/03-llm-client/README.md). Then explore [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), and di [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). If you like, try di [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) and other [MCP hosts](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Secure:** Study [security](./02-Security/README.md), [simple auth](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), and [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Apply:** Explore [testing](./03-GettingStarted/08-testing/README.md), [deployment](./03-GettingStarted/09-deployment/README.md), [practical implementation](./04-PracticalImplementation/README.md), [best practices](./08-BestPractices/README.md), and [case studies](./09-CaseStudy/README.md).
5. **Go further:** Choose from di other [advanced topics](./05-AdvancedTopics/README.md), [contributions from di community](./06-CommunityContributions/README.md), [early adoption lessons](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [database labs](./11-MCPServerHandsOnLabs/README.md), and [tools](./12-tooling/README.md). If you like, explore [advanced server usage](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md), and [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Complete curriculum

Times na approximate estimates to help plan, no be measured durations, and dem no include setup, downloads, and cloud provisioning. Indexes na for navigation, dem no be extra timed lessons. **Beginner** assume say you never use MCP before; **intermediate** assume say you fit build local tool; **advanced** assume say you fit secure and test one. Each lesson wey you click get im own prerequisites.

| Module | Topic | Description | Link | Level | Estimated time |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introduction to MCP | Overview of Model Context Protocol and why e important for AI pipelines | [Read more](./00-Introduction/README.md) | Beginner | 20–40 min |
| 0.1 | MCP glossary | Simple definitions of hosts, clients, servers, discovery, authorization, and other main terms | [Glossary](./00-Introduction/glossary.md) | Beginner | Reference |
| 01 | Core Concepts Explained | Detailed explanation of main MCP concepts | [Read more](./01-CoreConcepts/README.md) | Beginner | 20–40 min |
| 1.1 | Wetin Change for MCP (2026-07-28) | Stateless protocol, Extensions framework, and features wey current specification don deprecate | [Guide](./01-CoreConcepts/mcp-2026-07-28.md) | Beginner | 20–40 min |
| 02 | Security for MCP | Security threats and best practices; enterprise checklists na optional | [Read more](./02-Security/README.md) | Beginner | 20–40 min |
| 2.1 | CIMD and DCR Authorization | Compare preferred CIMD registration with deprecated DCR fallback, using protected MCP server | [Sample](./02-Security/samples/cimd-dcr-auth/README.md) | Advanced | 60–120 min |
| 03 | Getting Started with MCP | Set up environment, basic servers/clients, integration | [Read more](./03-GettingStarted/README.md) | Beginner | Navigation |
| 3.1 | First Server | Create your first MCP server | [Guide](./03-GettingStarted/01-first-server/README.md) | Beginner | 45–90 min |
| 3.2 | First Client | Develop basic MCP client | [Guide](./03-GettingStarted/02-client/README.md) | Beginner | 45–90 min |
| 3.3 | Client with LLM | Connect large language models | [Guide](./03-GettingStarted/03-llm-client/README.md) | Beginner | 45–90 min |
| 3.4 | VS Code Integration | Use MCP servers inside VS Code | [Guide](./03-GettingStarted/04-vscode/README.md) | Beginner | 45–90 min |
| 3.5 | stdio Server | Create servers wey dey use stdio transport | [Guide](./03-GettingStarted/05-stdio-server/README.md) | Beginner | 45–90 min |
| 3.6 | HTTP Streaming | Set up HTTP streaming for MCP | [Guide](./03-GettingStarted/06-http-streaming/README.md) | Beginner | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Use Microsoft Foundry Toolkit with MCP | [Guide](./03-GettingStarted/07-aitk/README.md) | Beginner | 45–90 min |
| 3.8 | Testing | Test your MCP server implementation | [Guide](./03-GettingStarted/08-testing/README.md) | Intermediate | 45–90 min |
| 3.9 | Deployment | Deploy MCP servers to production | [Guide](./03-GettingStarted/09-deployment/README.md) | Intermediate | 60–120 min |
| 3.10 | Advanced server usage | Use advanced servers to work with advanced features and improve architecture | [Guide](./03-GettingStarted/10-advanced/README.md) | Advanced | 60–120 min |
| 3.11 | Simple auth | Chapter wey show you auth from di beginning and RBAC | [Guide](./03-GettingStarted/11-simple-auth/README.md) | Intermediate | 60–120 min |
| 3.12 | MCP Hosts | Configure Claude Desktop, Cursor, Cline, and other MCP hosts | [Guide](./03-GettingStarted/12-mcp-hosts/README.md) | Beginner | 45–90 min |
| 3.13 | MCP Inspector | Debug and test MCP servers with Inspector tool | [Guide](./03-GettingStarted/13-mcp-inspector/README.md) | Beginner | 30–45 min |
| 3.14 | Ask user or model (don move) | Keep am for old bookmarks: ask user for 3.18, ask model for 5.6 or 3.3 | [Wetin to do next](./03-GettingStarted/14-sampling/README.md) | Reference | 5 min |
| 3.15 | MCP Apps | Build MCP Apps | [Guide](./03-GettingStarted/15-mcp-apps/README.md) | Advanced | 60–120 min |
| 3.16 | Wetin be Foundry Toolbox? | **Optional – cloud dey required.** List di tools wey dey inside Microsoft Foundry toolbox with MCP Inspector and Python; Azure dey required (paid resources) | [Guide](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediate | 30–45 min |
| 3.17 | Requests wey no dey keep state and handles wey person specify | Discovery, metadata, caller-bound baskets, and two replicas wey round-robin routing dey use; Python, TypeScript, C#, plus Java and Rust ports for the core exchange | [Guide](./03-GettingStarted/17-stateless-core/README.md) | Intermediate | 45–60 min |
| 3.18 | User input wey need plenty round trips | Elicitation, clear consent, continuation state wey dem protect, and safe retries; URL mode dey ask for browser without showing credentials; Python, TypeScript, C#, plus Java URL-mode parity client | [Guide](./03-GettingStarted/18-multi-round-trip/README.md) | Intermediate | 45–60 min |
| 3.19 | Subscriptions and change events | Listen for changes, confirm say you don receive am, filter, listen again after stream drop, and use operation key to prevent duplicate retries; Python | [Guide](./03-GettingStarted/19-subscriptions/README.md) | Intermediate | 30–45 min |
| 3.20 | Migrate November peer | Check old and new peers, fall back only when dem allow am and never when na authorization error, and prove which revision run with wire trace; Python lab with migration cards for Python, TypeScript, C#, Java, and Rust | [Guide](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Advanced | 60–75 min |
| 04 | Practical Implementation | SDKs, debugging, testing, and prompt templates wey you fit reuse | [Read more](./04-PracticalImplementation/README.md) | Intermediate | 60–120 min |
| 4.1 | Pagination | Handle plenty results with cursor-based pagination | [Guide](./04-PracticalImplementation/pagination/README.md) | Intermediate | 45–90 min |
| 4.2 | Caching | Cache catalog without sharing one tenant data: `ttlMs`, `cacheScope`, private caches for each authorization context, and invalidate am when change happen | [Guide](./04-PracticalImplementation/caching/README.md) | Intermediate | 30–45 min |
| 05 | Advanced Topics in MCP | Multi-modal AI, scaling, enterprise use | [Read more](./05-AdvancedTopics/README.md) | Advanced | Navigation |
| 5.1 | Azure Integration | MCP Integration with Azure | [Guide](./05-AdvancedTopics/mcp-integration/README.md) | Advanced | 60–120 min |
| 5.2 | Multi-modality | Work with different modalities | [Guide](./05-AdvancedTopics/mcp-multi-modality/README.md) | Advanced | 60–120 min |
| 5.3 | OAuth2 Demo | Set up OAuth2 authentication | [Guide](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermediate | 60–120 min |
| 5.4 | Clear context | Use arguments, resource URIs, and handles wey server create; legacy Roots don dey deprecated for MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-root-contexts/README.md) | Advanced | 60–120 min |
| 5.5 | Routing | MCP routing strategies | [Guide](./05-AdvancedTopics/mcp-routing/README.md) | Advanced | 60–120 min |
| 5.6 | Call model directly | Generate directly with model provider, with cost limits and separate consent; legacy Sampling don dey deprecated for MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-sampling/README.md) | Advanced | 60–120 min |
| 5.7 | Scaling | Scale MCP implementations | [Guide](./05-AdvancedTopics/mcp-scaling/README.md) | Advanced | 60–120 min |
| 5.8 | Security | Advanced security matter wey you need consider | [Guide](./05-AdvancedTopics/mcp-security/README.md) | Advanced | 60–120 min |
| 5.9 | Web Search | Set up web search features | [Guide](./05-AdvancedTopics/web-search-mcp/README.md) | Advanced | 60–120 min |
| 5.10 | Realtime Streaming | Build realtime streaming functionality | [Guide](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Advanced | 60–120 min |
| 5.11 | Realtime Search | Set up realtime search | [Guide](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Advanced | 60–120 min |
| 5.12 | Entra ID Auth | Authentication with Microsoft Entra ID | [Guide](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermediate | 60–120 min |
| 5.13 | Foundry Integration | Integrate am with Microsoft Foundry | [Guide](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Advanced | 60–120 min |
| 5.14 | Context Engineering | Techniques for effective context engineering | [Guide](./05-AdvancedTopics/mcp-contextengineering/README.md) | Advanced | 60–120 min |
| 5.15 | MCP Custom Transport | Custom Transport implementations | [Guide](./05-AdvancedTopics/mcp-transport/README.md) | Advanced | 60–120 min |
| 5.16 | Protocol Features | Progress notifications, cancellation, resource templates | [Guide](./05-AdvancedTopics/mcp-protocol-features/README.md) | Advanced | 60–120 min |
| 5.17 | Adversarial Multi-Agent Reasoning | Two agents dey argue opposite sides with shared MCP tools, and judge agent dey evaluate dem | [Guide](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Advanced | 60–120 min |
| 5.18 | Hosted Agent with Foundry Toolbox | **Optional – cloud dey required.** Python or .NET hosted agent wey dey use Foundry toolbox, with caller-side approval check, version pinning and tool search; e need Azure (paid resources) | [Guide](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Advanced | 60–90 min |
| 5.19 | Beta extensions | **Elective.** Compare Skills, Server Cards and Events by lifecycle stage; run local poll-mode Events fixture | [Guide](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Advanced | 45–60 min |
| 5.20 | Tasks extension | Return task, no be promise: opt in, poll, provide input, cancel, and continue after restart (Beta extension); Python, C# | [Guide](./05-AdvancedTopics/mcp-tasks/README.md) | Advanced | 60–75 min |
| 5.21 | Gateway policy | Authorize the request wey gateway really dey forward: check routing and `Mcp-Param-*` headers against the body, authorize with token, step up scopes, pass W3C trace context, and safely retry writes wey get lost; Python, TypeScript; APIM policy optional | [Guide](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Advanced | 75–90 min |
| 5.22 | Enterprise auth (elective) | Who issue this token, and who e be for? Compare user delegation, client credentials (M2M) and the Enterprise-Managed Authorization ID-JAG exchange by issuer and audience, with local issuers only; Python, TypeScript | [Guide](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Advanced | 60–90 min |
| 06 | Community Contributions | How to contribute to MCP ecosystem | [Guide](./06-CommunityContributions/README.md) | Intermediate | 20–40 min |
| 6.1 | Discovery no be the same thing as trust | Check registry listing, pin tool definitions, and keep discovery separate from permission | [Guide](./06-CommunityContributions/discover-vs-trust/README.md) | Intermediate | 45–60 min |
| 07 | Things we learn from Early Adoption | Real-world implementation stories | [Guide](./07-LessonsfromEarlyAdoption/README.md) | Intermediate | 20–40 min |
| 7.1 | Microsoft MCP servers | Explore examples of Microsoft MCP servers | [Guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermediate | 20–40 min |
| 08 | Best Practices for MCP | Performance, fault-tolerance, resilience | [Guide](./08-BestPractices/README.md) | Intermediate | 20–40 min |
| 8.1 | Reliability sidecars | Explore reliability patterns | [Guide](./08-BestPractices/reliability-sidecars/README.md) | Intermediate | 60–120 min |
| 8.2 | Tool design | Design tools wey model fit choose and client fit trust: structured results, schema limits, definitions wey dem pin | [Guide](./08-BestPractices/tool-design/README.md) | Intermediate | 60–90 min |
| 09 | MCP Case Studies | Practical implementation examples | [Guide](./09-CaseStudy/README.md) | Intermediate | 20–40 min |
| 9.1 | Documentation MCP case study | Explore documentation server scenario | [Guide](./09-CaseStudy/docs-mcp/README.md) | Intermediate | 45–90 min |
| 10 | Hands-on Workshop | Build MCP Server with Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermediate | Navigation |
| 10.1 | Models and agents | Explore models and agents | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermediate | 45–90 min |
| 10.2 | Browser agent | Connect browser agent | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermediate | 45–90 min |
| 10.3 | Weather server | Build weather server | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermediate | 45–90 min |
| 10.4 | Development workflow | Automate Git and editor workflow | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermediate | 45–90 min |
| 11 | MCP Server Database Integration | Complete learning path with 13 hands-on labs for PostgreSQL integration | [Labs](./11-MCPServerHandsOnLabs/README.md) | Advanced | Navigation |
| 11.1 | Introduction | Overview of MCP with database integration and retail analytics use case | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Advanced | 45–90 min each |
| 11.2 | Core Architecture | Understand MCP server architecture, database layers, and security patterns | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Advanced | 45–90 min each |
| 11.3 | Security & Multi-Tenancy | Row Level Security, authentication, and multi-tenant data access | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Advanced | 45–90 min each |
| 11.4 | Environment Setup | Set up development environment, Docker, and Azure resources | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Advanced | 45–90 min each |
| 11.5 | Database Design | PostgreSQL setup, retail schema design, and sample data | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Advanced | 45–90 min each |
| 11.6 | MCP Server Implementation | Build server wey connect to database | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Advanced | 45–90 min each |
| 11.7 | Tool Development | Create database query tools and schema introspection | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Advanced | 45–90 min each |
| 11.8 | Semantic Search | Set up vector embeddings with Azure OpenAI and pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Advanced | 45–90 min each |
| 11.9 | Testing & Debugging | Testing strategies, debugging tools, and validation approaches | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Advanced | 45–90 min each |
| 11.10 | VS Code Integration | Set up VS Code MCP integration and use AI Chat | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Advanced | 45–90 min each |
| 11.11 | Deployment Strategies | Docker deployment, Azure Container Apps, and scaling things to consider | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Advanced | 45–90 min each |
| 11.11a | Two real replicas | **Elective.** Run the same call on two replica processes wey share store, restart one, retry safely, and connect traces; Azure template wey get optional budget cap | [Guide](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Advanced | 45–60 min |
| 11.12 | Monitoring | Application Insights, logging, performance monitoring | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Advanced | 45–90 min each |
| 11.13 | Best Practices | Performance optimization, security hardening, and production tips | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Advanced | 45–90 min each |
| 12 | Tooling | Connect MCP servers to host applications | [Guide](./12-tooling/README.md) | Intermediate | 20–40 min |
| 12.1 | Copilot app | Use MCP servers inside Copilot app | [Guide](./12-tooling/01-copilot-app/README.md) | Intermediate | 45–90 min |

## Sample code projects

Choose calculator sample to start, then explore practical implementations.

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

## Wetin you need sabi first

MCP na protocol: na set of shared rules wey dey help exchange information. An MCP **host** na application wey dey manage how e dey interact wit model and dey create MCP **client** for every MCP **server** wey e connect to. Each client dey communicate wit only one server. Servers dey expose abilities like tools, resources, and prompts. The model no be MCP client by itself.

## Help and resources

- Use the [study guide](./study_guide.md) for visual map and learning paths wey dem suggest, the [glossary](./00-Introduction/glossary.md) for words wey you no sabi, and the [changelog](./changelog.md) for updates to the curriculum.
- Join the [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) make una discuss MCP, or visit the [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) to share feedback about product and report errors.
- Explore the [MCP documentation](https://modelcontextprotocol.io/) and [MCP community](https://modelcontextprotocol.io/community/communication).

### Support for many languages

#### Translations wey dem dey maintain wit [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](./README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **You prefer clone am for your computer??**
>
> This repository get more than 50 language translations, wey dey make the download size big well-well. To clone am without translations, use sparse checkout:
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
> This go give you everything wey you need to finish the course, and the download go faster well-well.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribute to the Learning Community

Contributions from learners like you dey make this curriculum stronger! Whether na to correct typo, suggest clearer explanation, or add new example, your contributions dey help other beginners succeed.

Thanks to Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) wey contribute code samples.

We design the contribution process make e welcome and support everybody. Most contributions need Contributor License Agreement (CLA), but the automated tools go guide you smoothly through the process.

## 📜 Open Source Learning

This whole curriculum dey available under the MIT [LICENSE](../../LICENSE), so you fit use, change, and share am freely. This dey support our mission to make MCP knowledge reach developers everywhere.
## 🤝 Rules for Contributions

This project dey welcome contributions and suggestions. Most contributions need you to agree to a
Contributor License Agreement (CLA) wey dey state say you get the right to give us, and you really dey give us,
the rights to use your contribution. For details, visit <https://cla.opensource.microsoft.com>.

When you submit pull request, CLA bot go automatically check whether you need to provide
a CLA and mark the PR the correct way (for example, status check or comment). Just follow the instructions
wey the bot give you. You go only need to do this once across all repos wey dey use our CLA.

This project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information, see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or
contact [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get any more questions or comments.

---

*You ready to start your MCP journey? Start wit [Module 00 - Introduction to MCP](./00-Introduction/README.md) and take your first steps into the world of Model Context Protocol development!*



## 🎒 Other Courses
Our team dey create other courses! Check dem out:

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->