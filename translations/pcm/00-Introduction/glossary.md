# Glossary bilong MCP

Use dis glossary wen any term no clear, den go back to di
[study guide](../study_guide.md) or [introduction](./README.md).
Di definitions dey describe MCP, no be interface bilong any one host application.
Di last three entries dey name Microsoft Foundry products and one course pattern.

Dis lesson dey focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
We check di protocol references wey dey below on December 3, 2026.

## Find term

[MCP](#model-context-protocol-mcp), [Host](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Tool](#tool), [Resource](#resource), [Prompt](#prompt),
[Context](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Discovery](#discovery), [Capability](#capability),
[Request metadata](#request-metadata), [Result type](#result-type),
[Stateless](#stateless), [Elicitation](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extension](#extension),
[Task](#task), [Authentication](#authentication),
[Authorization](#authorization), [OAuth](#oauth), [Token](#access-token),
[Scope](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Prompt injection](#prompt-injection), [Tool annotation](#tool-annotation),
[Pagination](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Roots](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP bridge](#mcp-bridge)

## Model Context Protocol (MCP)

Na open protocol wey dey exchange context and call capabilities between
applications and servers. MCP dey standardize boundary between client/and server, no be di
API wey dem dey use call model. Start with di [introduction](./README.md).

## Host

Di application wey dey coordinate user interface, access to model, permissions,
and MCP clients. For example, editor fit be host. Di host dey decide whether
to send tool call wey model propose; di model no be MCP client by itself.

## Client

One protocol component wey host create to communicate with one MCP server.
Host fit manage several clients, each one connect to different server.
Learn di difference for [core concepts](../01-CoreConcepts/README.md).

## Server

One local process or remote service wey dey expose MCP capabilities, like tools,
resources, and prompts. Calculator server fit offer one `add` tool without
running LLM. Try di [first server](../03-GettingStarted/01-first-server/README.md).

## Large language model (LLM)

One model wey dey process and generate language. Application fit give LLM
tool descriptions and ask am to suggest calls. Di application still dey control
execution and which results go share with di model.

## Agent

One application workflow wey dey use model to help choose actions toward goal.
Agent fit use MCP tools, but MCP no define how e dey plan or
automatically give am permission to act.

## Tool

One named operation wey client fit call with structured arguments, like
`add(a, b)` or document search. Tools fit get side effects. Input schema
dey describe valid arguments; e no give permission to execute dem.

## Resource

Data wey server dey expose through URI, like document or database schema.
Resource template dey describe one group of URIs wey get parameters. To know
resource URI no mean say you get access to wetin e contain.

## Prompt

For normal AI use, na input or instructions wey dem give model. One **MCP prompt**
na reusable message template wey server provide, wey client fit retrieve,
and optionally give am arguments. To retrieve prompt no mean say e don call model.
Compare [tools, resources, and prompts](../04-PracticalImplementation/README.md).

## Context

Information wey dem provide to help model or application do task, like
part of document or tool result. Context no automatically trustworthy and
e no cancel permissions. Explore
[explicit context](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Di method wey dey carry protocol messages. MCP define stdio and Streamable
HTTP bindings; both of dem carry di same main message meaning. See di official
[transport overview](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standard input and standard output, wey dem dey use exchange messages with
subprocess wey client start. Send diagnostic logs to standard error, (`stderr`),
no be di protocol standard output (`stdout`). Try di
[stdio lesson](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Di standard HTTP transport for MCP. Each message na HTTP POST to MCP
endpoint; response fit be JSON or SSE stream wey belong to one request. E no
need MCP protocol session. Try
[HTTP streaming](../03-GettingStarted/06-http-streaming/README.md).

## Server-sent events (SSE)

One HTTP response format wey dey stream events from server. Streamable HTTP
fit use SSE framing; e no be di same thing as di old HTTP+SSE transport.
SSE response no prove say model dey stream text wey e generate.

## JSON-RPC

One structured message format for requests, responses, errors, and notifications.
MCP dey use JSON-RPC 2.0. Request get ID so dem fit match am with response;
notification no dey ask for response.

## Schema

One description of data structure wey machine fit read. Tool input schemas dey use
JSON Schema to describe arguments like required properties and number types.
Validation dey check shape, no be whether operation get authorization.

## Software development kit (SDK)

One library and supporting tools for implementing client or server in
programming language. SDK package versions and MCP specification revisions
na different identifiers. Check sample dependencies and supported
protocol revision one by one for [Getting started](../03-GettingStarted/README.md).

## Discovery

Finding di versions and capabilities wey server dey advertise through
`server/discover`. Discovery no be authentication, and advertised support no mean say person get
permission to call tool. See
[server discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capability

One declaration say client or server dey support feature. Clients dey include their
capabilities for each request; servers dey advertise their own through discovery.
Optional feature need di correct support from both sides.
See di official [architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Request metadata

Protocol information wey request carry inside its `_meta` fields, including its
version and client capabilities. Streamable HTTP dey also mirror selected fields
for headers. Metadata no be proof of who di caller be.

## Result type

Di `resultType` field wey dey identify di type of successful protocol result,
like `complete` or `input_required`. JSON-RPC error na separate error
response, e no be successful result. Learn more for di
[protocol features lesson](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Stateless

Each protocol request dey stand by itself, instead of depending on earlier
initialization handshake or protocol session. Applications still fit manage
state clearly, for example through authorized handles. Stateless no mean say
every operation fit repeat or safe to try again.

## Elicitation

One way wey server fit use ask user for extra input as part of response.
Host dey show di request and gather input wey get approval. For current
protocol, dem dey use MRTR pattern, no be server callback wey dem no ask for.

## Multi-round-trip requests (MRTR)

One pattern wey server dey return `input_required`, client dey collect di
input wey dem request, and client dey try di operation again with input responses
and request state wey no dey transparent. Di new request still need authorization.
See di official [MRTR definition](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extension

One optional addition to MCP wey need clear capability support.
Extensions no automatically dey available for every host or server.
Examples na Tasks and MCP Apps; see di
[specification overview](https://modelcontextprotocol.io/specification/2026-07-28).

## Task

For optional Tasks extension, one long-running operation wey dem represent with
handle wey client fit use check progress and collect result.
Dis no be ordinary tool call or one exercise for di course.
Read [core concepts](../01-CoreConcepts/README.md) before you use di extension.

## Authentication

Confirming who or wetin dey make request. For example, checking credential
fit confirm caller identity. Dis one different from deciding which
specific operation dat identity fit do.

## Authorization

Deciding wetin authenticated caller fit access or do. Apply am to each
operation and resource wey dem request, no be only when connection start.
Start with [MCP security](../02-Security/README.md).

## OAuth

One framework for delegated access wey dey use access tokens. For MCP HTTP
authorization flow, MCP server na protected resource server and MCP
client dey collect tokens from authorization server. OAuth by itself no be user
sign-in protocol; OpenID Connect dey add identity layer.
See [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and di [OAuth exercise](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Access token

One credential wey dem dey present to protected service. Server must validate di
token, including who issue am, who e target, when e go expire, and di correct
permissions. No ever log tokens or forward token wey dem intend for one service go
another service as shortcut.

## Scope

One named permission wey dem request or grant through authorization flow.
Scope dey limit access; e no replace checks for di particular data or
operation. Request only di permissions wey you need.

## Proof key for code exchange (PKCE)

One OAuth protection wey dey link authorization-code exchange to one
secret wey client generate, dem call am code verifier. Authorization request dey send
challenge wey dem derive; token request dey prove say e know di verifier.
MCP authorization dey use S256 challenge method.

## JSON Web Token (JWT)

One format for representing claims, wey dem dey often use for access tokens. Signed JWT
no automatically trustworthy just because dem fit decode am: check its signature, issuer,
audience, expiry, and correct permissions before you accept am.
See [simple authentication](../03-GettingStarted/11-simple-auth/README.md).

## Client ID Metadata Document (CIMD)

One OAuth client metadata document wey dem dey retrieve using HTTPS URL as client ID.
Authorization server dey validate di document and its redirect
locations wey dem register. Di document dey describe client; e no give access to data.
See [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamic Client Registration (DCR)

One OAuth method for registering client through program. DCR don deprecated
for MCP 2026-07-28; new integrations suppose use Client ID Metadata Documents
or pre-registration as e fit make sense. Di
[comparison sample](../02-Security/samples/cimd-dcr-auth/README.md)
still get old method for learning, e no be di default for new work.

## Prompt injection

Untrusted content wey dey try turn model or application away from
di instructions wey dem give am. Page wey dem retrieve or tool result fit contain dis kind
content. Treat text from outside as data, and enforce permissions outside di model.
Explore [security controls](../02-Security/mcp-security-controls.md).

## Tool annotation

Metadata hints about tool, like `readOnlyHint`, `destructiveHint`, or
`idempotentHint`. Hints dey help client explain or handle calls; dem no be
security enforcement or proof say tool safe.

## Pagination

To return one limited part of list with cursor for di next page.
E dey limit response size and make client fit collect di rest on purpose.
Try [pagination](../04-PracticalImplementation/pagination/README.md).

## Generation wey dey retrieve information wey e need (RAG)

One application pattern wey dey find information wey relate and give am to
model before e generate answer. MCP fit provide retrieval tools or data,
but e no define or guarantee the quality of RAG pipeline.
Explore [database and RAG labs](../11-MCPServerHandsOnLabs/README.md).

## Embedding

One numerical way to represent content wey dem dey use for things like similarity
search. Similarity no be proof say result correct or say you get permission to access am.
Try [semantic search](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

One MCP feature wey dem don deprecate, for describing filesystem locations wey relate.
Roots na just information; dem no be access-control boundary. For new work, pass
approved paths through tool arguments, resource URIs, or server configuration,
and enforce access separately.

## Sampling

One MCP feature wey dem don deprecate, wey server fit use to ask client to generate
from model. This no mean say dem don deprecate ordinary model generation.
For new server-side integrations, use model-provider API wey get clear authorization;
see [direct provider generation](../05-AdvancedTopics/mcp-sampling/README.md).
The official [deprecation registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
dey show difference between features wey dem deprecate and ones wey dem remove.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: extension wey you fit use build
and test agents, models, and MCP servers inside your editor. Na
development tool, e no be MCP endpoint, but e fit generate starter code
for [Foundry Toolbox](#foundry-toolbox). E no be [MCP bridge](#mcp-bridge).
Try [Foundry Toolkit lesson](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
or read [Learn overview](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

One managed MCP endpoint inside Microsoft Foundry project. E give agents one
endpoint for plenty tools, like MCP servers, OpenAPI, A2A, and web search,
and e need Azure (resources wey you dey pay for). If dem mark tool `require_approval=always`
no dey block am `tools/call`; the agent code must ask you first.
Dem never test compatibility with MCP 2026-07-28
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compare [Foundry Toolkit](#foundry-toolkit) and [MCP bridge](#mcp-bridge), or
read [Toolbox overview](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

For this course, na host code wey dey offer MCP server tools to Foundry agent
as function tools. The host checks allowlist, asks you to approve every
call, runs am with MCP client, and returns the result. Na course
pattern, no be Microsoft product, and e different from
[Foundry Toolbox](#foundry-toolbox) and [Foundry Toolkit](#foundry-toolkit).
See [lesson 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
and [Foundry function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continue to learn

Go back to the [five-stage learning path](../study_guide.md#five-stage-learning-path)
or [core concepts](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->