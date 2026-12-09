# MCP in Action: Real-World Case Studies

[![MCP in Action: Real-World Case Studies](../../../translated_images/en/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Click the image above to view video of this lesson)_

The Model Context Protocol (MCP) is transforming how AI applications interact with data, tools, and services. This section presents real-world case studies that demonstrate practical applications of MCP in various enterprise scenarios.

## Overview

This section showcases concrete examples of MCP implementations, highlighting how organizations are leveraging this protocol to solve complex business challenges. By examining these case studies, you'll gain insights into the versatility, scalability, and practical benefits of MCP in real-world scenarios.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
External servers may support a different revision; check their compatibility
before connecting. The local documentation example supports the target revision.

## Your route through the cases

After [module 8](../08-BestPractices/README.md), start with the
[documentation case](./docs-mcp/README.md): its offline exercise needs Python
but no cloud account. Then choose a case that interests you. The other cases
are primarily design investigations; their optional live workflows require
external services and may incur costs.

| Case | What you will practice | Level and time |
|---|---|---|
| [Documentation retrieval](./docs-mcp/README.md) | Run a local client and compare offline results with live documentation. | Intermediate, 45–90 minutes |
| [Travel agents](./travelagentsample.md) | Trace a request across an application and MCP tools. | Intermediate, 20–40 minutes |
| [Azure DevOps and YouTube](./UpdateADOItemsFromYT.md) | Design an approved, revision-checked update. | Intermediate, 20–40 minutes |
| [API Management](./apimsample.md) | Expose a REST operation as a tool and consider access controls. | Intermediate, 20–40 minutes |
| [Social publishing](./publora-social-publishing.md) | Design safeguards for a tool that changes external data. | Intermediate, 20–40 minutes |
| [GitHub MCP directory](#7-github-mcp-registry--accelerating-agentic-integration) | Evaluate an integration before trusting it. | Intermediate, 20–40 minutes |

Estimates exclude installation, downloads, account setup, and cloud
provisioning. The index is for navigation, not an additional timed lesson.
Before starting, complete the core server and client exercises in
[module 3](../03-GettingStarted/README.md) and review
[security](../02-Security/README.md). An MCP *host* is the application that
uses an MCP client to communicate with a server; a *tool* is an operation that
server exposes. See [core concepts](../01-CoreConcepts/README.md) for a refresher.

## Key Learning Objectives

By exploring these case studies, you will:

- Understand how MCP can be applied to solve specific business problems
- Learn about different integration patterns and architectural approaches
- Recognize best practices for implementing MCP in enterprise environments
- Gain insights into the challenges and solutions encountered in real-world implementations
- Identify opportunities to apply similar patterns in your own projects

## Featured Case Studies

### 1. [Azure AI Travel Agents – Reference Implementation](./travelagentsample.md)

Trace a travel request through an application orchestrator and independently
hosted MCP tools. The orchestrator coordinates agents; MCP provides the
client-server tool boundary.

### 2. [Updating Azure DevOps Items from YouTube Data](./UpdateADOItemsFromYT.md)

Plan an approved update to an Azure DevOps work item using a YouTube view
count. Review the source, count, timestamp, and item revision before any write.

### 3. [Real-Time Documentation Retrieval with MCP](./docs-mcp/README.md)

Run a Python client against a local, curated documentation server. Optionally,
compare the result with a live Microsoft Learn search using explicit legacy
compatibility.

### 4. [Interactive study plan generator with MCP](./docs-mcp/README.md)

In the same documentation case, enter a topic and duration to build weekly
sections from search results. The output isn't an LLM-generated answer or a
verified certification syllabus.

### 5. [In-Editor Docs with MCP Server in VS Code](./docs-mcp/README.md)

The same documentation case has an optional VS Code walkthrough. Configure
the remote server, request a read-only search, and check its sources.

### 6. [APIM MCP Server Creation](./apimsample.md)

Choose an API operation to expose as a tool and consider access controls.
An optional walkthrough uses Azure API Management (APIM), which can incur costs.

### 7. [GitHub MCP Registry — Accelerating Agentic Integration](https://github.com/mcp)

The GitHub MCP directory helps you find server integrations.

#### Overview
Servers connect applications to external tools and data. A directory can help
you find candidates; it doesn't establish their safety or compatibility.

#### Problem Statement
Servers vary in publisher, permissions, quality, and supported protocol version.
An unfamiliar integration needs review before you connect it.

#### Solution Architecture
Inspect the listing and the publisher's source and setup instructions. Check
requested permissions and compatibility with your client before connecting.

#### Potential benefits
Listings can make configuration details easier to find. They are starting
points for evaluation, not endorsements.

#### Strategic Value
Record the version and permissions you reviewed so that another person can
repeat the evaluation.

#### Try it: Evaluate a listing

Open the [GitHub MCP directory](https://github.com/mcp), choose one listing,
and record its publisher, source repository, requested permissions, and
documented protocol version. Don't install it for this exercise. If any of
those details are missing, mark them unknown and inspect the publisher's
documentation before connecting. A directory listing is a discovery aid, not
proof that a server is safe or supports a particular protocol revision.

### 8. [Publishing to Social Networks from an Agent](./publora-social-publishing.md)

This case study explores a **write-capable remote MCP server** — one whose tools
can take external actions — using social publishing as a worked example. It
considers a draft, human approval, and scheduling without requiring a real post.

Consider authorization, human approval, safe retries, and isolated testing.
Tool annotations are hints, not permission enforcement.

## Conclusion

These cases show different uses for MCP: reading documentation, connecting
existing APIs, and coordinating work that may change external data. Use the
patterns as starting points, not production-readiness certifications.
Verify the selected protocol revision, SDK, provider behavior, and authorization
in the environment where you intend to run each integration.

## Additional Resources

- [Azure AI Travel Agents GitHub Repository](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP Tool](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP Tool](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP Server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — Accelerating Agentic Integration](https://github.com/mcp)
- [MCP Community Examples](https://github.com/microsoft/mcp)

## Check your understanding

Choose one case and explain which application coordinates the work, which
operation is an MCP tool, and what permission the tool needs. For example, in
the documentation case the Python client calls a read-only search tool; the
server doesn't coordinate a study plan.

## What's next

- Previous: [Module 8: Best practices](../08-BestPractices/README.md)
- Start: [Documentation retrieval](./docs-mcp/README.md)
- After the cases: [Module 5: Advanced topics](../05-AdvancedTopics/README.md)
- Optional later lab: [Module 10: AI workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->