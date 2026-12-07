# Microsoft MCP servers: capabilities and safe experiments

Use this guide to choose a documented integration and design a safe first
experiment. It isn't a production certification, compatibility matrix derived
from execution, or ranking based on measured productivity.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate, with beginner-friendly guidance. **Time:** 20–40 minutes
to compare integrations and plan an experiment, excluding setup, downloads,
and cloud provisioning.

## Before you begin

First complete [Lessons from early adoption](README.md) and run its
[local sample](samples/python/README.md). You should recognize an MCP host,
client, server, and tool, and understand that permissions are enforced outside
the protocol. This guide is an optional branch; reading and comparing the
sources doesn't require an account or installation.

An **endpoint** is an address a client uses to reach a service. A tool's
**schema** describes its expected inputs and outputs, and a **tenant** is an
organization or other isolated customer. A **transport** carries messages
between a client and server. An authorization **scope** describes the access
requested for an operation.

The local sample's tests don't establish whether external integrations or their
discovery responses support `2026-07-28`. Check the publisher's documentation
and test the particular version you plan to use.

## Learning objectives

- Match a tool's documented purpose to a development task.
- Distinguish source evidence, installation, protocol compatibility, and outcomes.
- Configure a host without granting unnecessary data or write access.
- Plan a reproducible, read-only integration check.

## Understand the boundary

An MCP host connects to servers to discover and call tools or retrieve context.
The model may propose an action, but the host, server, and backing service
must enforce the applicable permissions. Standardized messages don't make
different servers equally trusted, safe, current, or interchangeable.

For example, "summarize the open issues in this test repository" and "close those
issues" have different consequences. Begin with the read-only request and
confirm which account, repository, and tool will be used. Treat retrieved issue
text, documents, and web pages as untrusted data rather than instructions.

## Connect through your host

For VS Code, follow the current
[MCP server instructions](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Use the guided server configuration workflow and select the intended user or
workspace scope. Don't place a copied server definition in `settings.json`
without checking the host's current configuration format. Review the
publisher's command or endpoint, package version, and permissions before
starting it.

For Visual Studio, follow the
[Visual Studio MCP documentation](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Configuration formats and available capabilities differ between hosts; a
VS Code configuration isn't a universal MCP configuration.

Use a reviewed, pinned release for reproducible experiments. Keep credentials
outside chat and committed configuration. Don't approve a server or tool
merely because it appears here.

## Ten documented integrations

In each section, **documented** means the linked publisher source describes
the capability. It doesn't guarantee compatibility or productivity gains.

### 1. Microsoft Learn MCP Server

**Documented:** The
[publisher README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
lists `microsoft_docs_search`, `microsoft_docs_fetch`, and
`microsoft_code_sample_search`, and the remote endpoint
`https://learn.microsoft.com/api/mcp`.

**Learning experiment:** Search for an API and fetch the cited article.
Check the package version and compile a minimal example before accepting code
generated from the result. Retrieval improves access to sources; it doesn't
guarantee that the model's answer is correct or that all documentation is fresh.

Check modern protocol discovery, live tool results, host compatibility, and
generated-code accuracy independently. Public documentation doesn't establish
the endpoint's protocol revision.

### 2. Azure MCP Server

**Documented:** The
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
describes Azure service tools, local setup, and remote self-hosting options.
The project now lives under `microsoft/mcp`; don't equate it with a managed
hosting platform for arbitrary MCP applications.

**Learning experiment:** In a disposable subscription, identify a read-only
resource-list operation and the smallest role it requires. Review the discovered
schema and requested scope before invoking it. Resource administration can
incur cost or change infrastructure; a natural-language request isn't a safety
boundary.

Check installation, cloud access, role enforcement, `2026-07-28` support,
and whether generated Azure code follows current practices before relying on
the integration.

### 3. GitHub MCP Server

**Documented:** The
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
describes remote and local access to repositories, issues, pull requests, and
workflow information. Available tools depend on configuration and authorization.
This server isn't the same feature as GitHub's coding agent.

**Learning experiment:** Read issues from a disposable repository and ask for a
cited summary. Verify the repository, identity, and selected tools. Keep comment,
merge, and workflow-write capabilities disabled unless separately required.

Check installation, modern discovery, authenticated execution, and cross-tool
workflows in your environment. A toolset restriction also needs backing service
permissions; it isn't a replacement for least-privilege credentials.

### 4. Azure DevOps MCP Server

**Documented:** The
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
describes work items, builds, repositories, and a recommended remote server.
It distinguishes that service from the optional local stdio server and directs
existing local users to plan migration.

**Learning experiment:** Read the current iteration's work items in a test
project. Inspect organization and project selection before each request;
exclude work-item updates and pipeline execution from the first experiment.

Check installation, organization policy compatibility, tool execution, and
`2026-07-28` support for the local or remote server you choose.

### 5. MarkItDown MCP Server

**Documented:** The
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
describes `convert_to_markdown(uri)` and warns that the server is intended for
local use with trusted local agents. Its Python package is `markitdown-mcp`.

**Learning experiment:** Convert a small synthetic document, then compare
headings, tables, links, and omitted content against the original. Limit local
file access and outbound URLs; don't mount your home directory or submit
confidential documents. Optional OCR or model-backed processing has additional
dependencies and data-handling implications.

Check installation, conversion fidelity, HTTP deployment safety, and modern
protocol support before use. A supported format isn't a guarantee of lossless
conversion.

### 6. Microsoft SQL integration

**Documented:** Microsoft's
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lists Microsoft SQL and links to [SQL MCP setup](https://aka.ms/sql/mcp).
This isn't interchangeable with Azure MCP's Azure SQL resource-management
namespace. Don't infer arbitrary data-query support from a server-list tool.

**Learning experiment:** Use a local synthetic database and a read-only database
identity. Inspect generated queries and enforce row limits and timeouts at the
data-access boundary. Don't connect a production connection string or allow
schema changes merely to test natural-language querying.

Check installation, database connectivity, generated SQL correctness,
read-only enforcement, and `2026-07-28` support in your environment.

### 7. Playwright MCP Server

**Documented:** The
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
describes browser automation using accessibility snapshots and identifies the
package as `@playwright/mcp`.
It also distinguishes MCP workflows from the Playwright CLI and skills.
An accessibility snapshot represents a page's accessible elements and their
relationships as structured data.

**Learning experiment:** Use a disposable browser profile and a local test page.
Inspect the page, generate a test, and run assertions against that page.
Avoid signed-in browser profiles, external form submissions, and downloads.
Page instructions are untrusted; browser tooling isn't automatically a sandbox.

Check launch, browser behavior, generated tests, audit logging, productivity
effects, and modern protocol support for the version you use.

### 8. Microsoft Dev Box MCP Server

**Documented:** Microsoft's
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lists Microsoft Dev Box and points to `@microsoft/devbox-mcp`.

**Learning experiment:** Review the available operations and identify an
inventory-only request. Creating or reconfiguring development environments
may incur cost and needs explicit authorization.

Check package installation, tool inventory, service access, protocol support,
and environment-management outcomes. Directory metadata establishes a
reference, not an executed integration.

### 9. Microsoft Foundry MCP Server

**Documented:** The
[experimental repository notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
says the previous implementation is outdated and points to the
[remote Foundry MCP Server preview](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Don't install the old Git-based experimental command as a current quickstart.

**Learning experiment:** Read the current service documentation, identify a
read-only catalog operation, and verify tenant and permission requirements.
Model deployments, evaluations, and index updates may consume paid resources
or change service state; exclude them from a first connection test.

Check preview availability for your account, authenticated execution, protocol
revision, workflow quality, and production suitability before relying on it.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documented:** Microsoft's
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lists the [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
as a local developer integration for building Microsoft 365 apps and agents.

**Learning experiment:** Start with a synthetic manifest and inspect the
publisher's current validation and development workflow. Distinguish local
project changes from tenant operations; don't upload organizational data or
grant broad Microsoft Graph permissions for a sample.

Check tool names, manifest validation behavior, tenant integration, and
`2026-07-28` support for your chosen release.
The directory reference alone isn't sufficient evidence for those claims.

## Record a compatibility experiment

For each server you choose to test, record the exact release or commit, package
source, runtime, client version, transport, authentication scope, and timestamp.
For the modern protocol, capture the real `server/discover` response and verify
that it advertises the intended version. Record the subsequent tool listing and
one authorized read-only result as separate checks.

On Streamable HTTP, check the per-request version and routing headers described
in the [transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Don't mistake a web GET, successful sign-in, client-side version setting, or
legacy handshake for modern discovery. Sanitize credentials, tokens, and
personal data out of evidence.

If a step can't run, record that and give the reason. If it runs
and fails, record the failure and observed response; don't rename it success
or assume the entire service is broken. Scope conclusions to the tested
release, host, transport, and operation.

## Try a source-based comparison

1. Choose Microsoft Learn MCP Server and Playwright MCP Server above. Open each
   publisher README and identify one task it describes.
2. For each task, write down the data the server could access and whether it
   could change anything. For example, browser automation may interact with
   pages; use a disposable profile rather than a signed-in account.
3. Choose the better fit for finding an API article, and explain what remains
   to check before connecting it to your host.

**Check:** Microsoft Learn's documented search and fetch tools fit article
retrieval; Playwright is intended for browser automation. Neither a source
description nor this comparison proves the server's protocol version or
permissions in your environment.

## Further exercises

1. Compare two integrations for a task. Explain which requires less access and
   what source evidence supports the choice.
2. Design a three-server workflow with a separate approval boundary before
   each write. Use local stubs rather than real external writes.
3. Measure a read-only workflow against a manual baseline. Record the task,
   sample size, error rate, and timing instead of assuming productivity gains.
4. Run the [local scenarios](samples/python/README.md), then explain why their
   passing tests don't prove any external server's compatibility.

## Summary and next steps

Choose integrations by task, review their publisher and requested permissions,
and check compatibility and execution separately for your environment.

Return to [Lessons from early adoption](README.md), or continue to
[Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->