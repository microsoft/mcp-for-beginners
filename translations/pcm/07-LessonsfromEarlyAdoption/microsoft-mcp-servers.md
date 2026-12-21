# Microsoft MCP servers: wetin dem fit do and safe experiments

Use dis guide make you choose one documented integration and design safe first
experiment. E no be production certification, compatibility matrix wey come
from execution, or ranking wey depend on measured productivity.

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate, with beginner-friendly guidance. **Time:** 20–40 minutes
to compare integrations and plan experiment, no include setup, downloads,
and cloud provisioning.

## Before you begin

First complete [Lessons from early adoption](README.md) and run im
[local sample](samples/python/README.md). You suppose sabi wetin be MCP host,
client, server, and tool, and understand say permissions dey enforced outside
the protocol. Dis guide na optional branch; to read and compare the
sources no need account or installation.

An **endpoint** na address wey client dey use reach service. Tool
**schema** describe the input and output wey e expect, and **tenant** na
organization or another customer wey dem isolate. A **transport** dey carry messages
between client and server. Authorization **scope** describe the access wey dem
request for one operation.

The local sample tests no show whether external integrations or their
discovery responses support `2026-07-28`. Check publisher documentation
and test the particular version wey you plan to use.

## Learning objectives

- Match tool wey get documented purpose with development task.
- Know the difference between source evidence, installation, protocol compatibility, and outcomes.
- Configure host without giving unnecessary data access or write access.
- Plan integration check wey you fit repeat and wey no dey write data.

## Understand the boundary

MCP host dey connect to servers to discover and call tools or collect context.
Model fit suggest action, but host, server, and the service wey dey behind am
must enforce the permissions wey apply. Standardized messages no make
different servers get the same trust, safety, freshness, or interchangeability.

For example, "summarize the open issues in this test repository" and "close those
issues" no get the same consequences. Start with the read-only request and
confirm which account, repository, and tool dem go use. Treat retrieved issue
text, documents, and web pages as untrusted data, no be instructions.

## Connect through your host

For VS Code, follow the current
[MCP server instructions](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Use the guided server configuration workflow and choose the user or workspace
scope wey you want. No put copied server definition inside `settings.json`
without checking the host current configuration format. Check the
publisher command or endpoint, package version, and permissions before
you start am.

For Visual Studio, follow the
[Visual Studio MCP documentation](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Configuration formats and available capabilities dey differ between hosts;
VS Code configuration no be universal MCP configuration.

Use release wey dem review and pin for experiments wey you fit reproduce. Keep credentials
outside chat and committed configuration. No approve server or tool
just because e show up here.

## Ten documented integrations

For each section, **documented** mean say linked publisher source describe
the capability. E no guarantee compatibility or productivity gains.

### 1. Microsoft Learn MCP Server

**Documented:** The
[publisher README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
list `microsoft_docs_search`, `microsoft_docs_fetch`, and
`microsoft_code_sample_search`, and the remote endpoint
`https://learn.microsoft.com/api/mcp`.

**Learning experiment:** Search for API and fetch the article wey e cite.
Check package version and compile small example before you accept code
wey result generate. Retrieval dey improve access to sources; e no
guarantee say model answer correct or say all documentation fresh.

Check modern protocol discovery, live tool results, host compatibility, and
generated-code accuracy separately. Public documentation no show
endpoint protocol revision.

### 2. Azure MCP Server

**Documented:** The
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
describe Azure service tools, local setup, and options for self-hosting remotely.
The project don move go under `microsoft/mcp`; no mistake am for managed
hosting platform for any kind MCP applications.

**Learning experiment:** For subscription wey no get anything important, identify read-only
resource-list operation and the smallest role wey e need. Check the discovered
schema and requested scope before you call am. Resource administration fit
cost money or change infrastructure; natural-language request no be safety
boundary.

Check installation, cloud access, role enforcement, `2026-07-28` support,
and whether generated Azure code follow current practices before you rely on
the integration.

### 3. GitHub MCP Server

**Documented:** The
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
describe remote and local access to repositories, issues, pull requests, and
workflow information. Available tools depend on configuration and authorization.
Dis server no be the same feature as GitHub coding agent.

**Learning experiment:** Read issues from repository wey no get anything important and ask for
summary with citations. Verify repository, identity, and the tools wey you select. Keep comment,
merge, and workflow-write capabilities off unless you need dem for another reason.

Check installation, modern discovery, authenticated execution, and cross-tool
workflows for your environment. Toolset restriction still need permission from backing service;
e no replace least-privilege credentials.

### 4. Azure DevOps MCP Server

**Documented:** The
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
describe work items, builds, repositories, and remote server wey dem recommend.
E distinguish dat service from optional local stdio server and tell
existing local users make dem plan migration.

**Learning experiment:** Read work items for the current iteration inside test
project. Check organization and project selection before each request;
leave work-item updates and pipeline execution out of the first experiment.

Check installation, compatibility with organization policy, tool execution, and
`2026-07-28` support for the local or remote server wey you choose.

### 5. MarkItDown MCP Server

**Documented:** The
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
describe `convert_to_markdown(uri)` and warn say dem intend the server for
local use with trusted local agents. Im Python package na `markitdown-mcp`.

**Learning experiment:** Convert small synthetic document, then compare
headings, tables, links, and missing content with the original. Limit local
file access and outbound URLs; no mount your home directory or submit
confidential documents. Optional OCR or model-backed processing get extra
dependencies and things wey concern how dem handle data.

Check installation, how correct the conversion be, HTTP deployment safety, and modern
protocol support before use. Supported format no guarantee say conversion no
lose anything.

### 6. Microsoft SQL integration

**Documented:** Microsoft
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
list Microsoft SQL and link to [SQL MCP setup](https://aka.ms/sql/mcp).
Dis one no be the same thing as Azure MCP Azure SQL resource-management
namespace. No assume say tool wey list server fit do any kind data query.

**Learning experiment:** Use local synthetic database and read-only database
identity. Check generated queries and enforce row limits and timeouts for the
data-access boundary. No connect production connection string or allow
schema changes just to test natural-language queries.

Check installation, database connection, whether generated SQL correct,
read-only enforcement, and `2026-07-28` support for your environment.

### 7. Playwright MCP Server

**Documented:** The
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
describe browser automation wey use accessibility snapshots and identify the
package as `@playwright/mcp`.
E still distinguish MCP workflows from Playwright CLI and skills.
Accessibility snapshot show accessible elements for one page and their
relationships as structured data.

**Learning experiment:** Use browser profile wey no get anything important and local test page.
Inspect the page, generate test, and run assertions against that page.
Avoid browser profiles wey don sign in, send forms outside, or download files.
Treat page instructions as untrusted; browser tools no automatically be sandbox.

Check launch, browser behavior, generated tests, audit logging, productivity
effects, and modern protocol support for the version wey you dey use.

### 8. Microsoft Dev Box MCP Server

**Documented:** Microsoft
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
list Microsoft Dev Box and point to `@microsoft/devbox-mcp`.

**Learning experiment:** Review the operations wey dey available and identify one
request wey only list inventory. Creating or reconfiguring development environments
fit cost money and need clear authorization.

Check package installation, tool inventory, service access, protocol support,
and results of environment management. Directory metadata give
reference, e no show say anybody run integration.

### 9. Microsoft Foundry MCP Server

**Documented:** The
[experimental repository notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
say the previous implementation don old and point to the
[remote Foundry MCP Server preview](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
No install the old Git-based experimental command as current quickstart.

**Learning experiment:** Read current service documentation, identify one
read-only catalog operation, and verify tenant and permission requirements.
Model deployments, evaluations, and index updates fit use paid resources
or change service state; leave dem out of first connection test.

Check whether preview dey available for your account, authenticated execution, protocol
revision, workflow quality, and production suitability before you rely on am.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documented:** Microsoft
[project directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
list the [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
as local developer integration for building Microsoft 365 apps and agents.

**Learning experiment:** Start with synthetic manifest and inspect the
publisher current validation and development workflow. Know the difference between local
project changes and tenant operations; no upload organization data or
give broad Microsoft Graph permissions for sample.

Check tool names, manifest validation behavior, tenant integration, and
`2026-07-28` support for the release wey you choose.
Directory reference by itself no be enough evidence for those claims.

## Record compatibility experiment

For every server wey you choose to test, record the exact release or commit, package
source, runtime, client version, transport, authentication scope, and time.
For modern protocol, capture the real `server/discover` response and check
say e announce the version wey you intend. Record the tool listing wey follow and
one authorized read-only result as separate checks.

For Streamable HTTP, check per-request version and routing headers wey
transport specification [describe](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
No mistake web GET, successful sign-in, client-side version setting, or
legacy handshake for modern discovery. Remove credentials, tokens, and
personal data from the evidence.

If you no fit run one step, record am and explain the reason. If e run
and fail, record the failure and response wey you see; no call am success
or assume say the whole service spoil. Keep your conclusions to the tested
release, host, transport, and operation.

## Try source-based comparison

1. Choose Microsoft Learn MCP Server and Playwright MCP Server from above. Open each
   publisher README and identify one task wey e describe.
2. For each task, write down the data wey the server fit access and whether e
   fit change anything. For example, browser automation fit interact with
   pages; use profile wey no get anything important instead of account wey don sign in.
3. Choose the one wey better fit to find API article, and explain wetin remain
   to check before you connect am to your host.

**Check:** Microsoft Learn documented search and fetch tools fit article
retrieval; Playwright na for browser automation. Neither source
description nor dis comparison prove the server protocol version or
permissions for your environment.

## More exercises

1. Compare two integrations for one task. Explain which one need less access and
   the source evidence wey support your choice.
2. Design workflow with three servers and separate approval point before
   each write. Use local stubs instead of real writes outside.
3. Measure read-only workflow against manual starting point. Record the task,
   sample size, error rate, and timing instead of assuming say productivity go improve.
4. Run the [local scenarios](samples/python/README.md), then explain why their
   passing tests no prove say any external server compatible.

## Summary and next steps

Choose integrations based on task, check their publisher and requested permissions,
and test compatibility and execution separately for your environment.

Go back to [Lessons from early adoption](README.md), or continue to
[Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->