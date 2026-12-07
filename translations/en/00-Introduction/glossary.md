# MCP glossary

Use this glossary when a term is unfamiliar, then return to the
[study guide](../study_guide.md) or [introduction](./README.md).
Definitions describe MCP rather than any one host application's interface.
The last three entries name Microsoft Foundry products and a course pattern.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The protocol references below were checked on December 3, 2026.

## Find a term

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

An open protocol for exchanging context and invoking capabilities between
applications and servers. MCP standardizes the client/server boundary, not the
API used to call a model. Start with the [introduction](./README.md).

## Host

The application that coordinates the user interface, model access, permissions,
and MCP clients. For example, an editor can be a host. The host decides whether
to send a model-proposed tool call; the model isn't itself the MCP client.

## Client

A protocol component created by a host to communicate with one MCP server.
A host can manage several clients, each associated with a different server.
Learn the distinction in [core concepts](../01-CoreConcepts/README.md).

## Server

A local process or remote service that exposes MCP capabilities, such as tools,
resources, and prompts. A calculator server can offer an `add` tool without
running an LLM. Try the [first server](../03-GettingStarted/01-first-server/README.md).

## Large language model (LLM)

A model that processes and generates language. An application can give an LLM
tool descriptions and ask it to propose calls. The application still controls
execution and what results are shared with the model.

## Agent

An application workflow that uses a model to help choose actions toward a goal.
An agent might use MCP tools, but MCP doesn't define its planning loop or
automatically grant it permission to act.

## Tool

A named operation that a client can invoke with structured arguments, such as
`add(a, b)` or a document search. Tools can have side effects. An input schema
describes valid arguments; it doesn't establish permission to execute them.

## Resource

Data exposed by a server through a URI, such as a document or database schema.
A resource template describes a family of URIs with parameters. Knowing a
resource URI doesn't grant access to its contents.

## Prompt

In ordinary AI use, input or instructions supplied to a model. An **MCP prompt**
is a server-provided reusable message template that a client can retrieve,
optionally with arguments. Retrieving a prompt doesn't itself call a model.
Compare [tools, resources, and prompts](../04-PracticalImplementation/README.md).

## Context

Information supplied to help a model or application perform a task, such as a
document excerpt or tool result. Context isn't automatically trustworthy and
doesn't override permissions. Explore
[explicit context](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

The mechanism that carries protocol messages. MCP defines stdio and Streamable
HTTP bindings; both carry the same core message semantics. See the official
[transport overview](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standard input and standard output, used to exchange messages with a
client-launched subprocess. Send diagnostic logs to standard error (`stderr`),
not the protocol's standard output (`stdout`). Try the
[stdio lesson](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

The standard HTTP transport for MCP. Each message is an HTTP POST to an MCP
endpoint; a response can be JSON or a request-scoped SSE stream. It doesn't
require an MCP protocol session. Try
[HTTP streaming](../03-GettingStarted/06-http-streaming/README.md).

## Server-sent events (SSE)

An HTTP response format for streaming events from a server. Streamable HTTP
can use SSE framing; that isn't the same as the deprecated HTTP+SSE transport.
An SSE response doesn't prove that a model is streaming generated text.

## JSON-RPC

A structured message format for requests, responses, errors, and notifications.
MCP uses JSON-RPC 2.0. A request has an ID so its response can be matched; a
notification doesn't ask for a response.

## Schema

A machine-readable description of a data structure. Tool input schemas use
JSON Schema to describe arguments such as required properties and number types.
Validation checks shape, not whether an operation is authorized.

## Software development kit (SDK)

A library and supporting tools for implementing a client or server in a
programming language. SDK package versions and MCP specification revisions
are different identifiers. Check the sample's dependencies and supported
protocol revision separately in [Getting started](../03-GettingStarted/README.md).

## Discovery

Finding the versions and capabilities a server advertises through
`server/discover`. Discovery isn't authentication, and advertised support isn't
permission to invoke a tool. See
[server discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capability

A declaration that a client or server supports a feature. Clients include their
capabilities on each request; servers advertise theirs through discovery.
An optional feature requires the applicable support on both sides.
See the official [architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Request metadata

Protocol information carried in a request's `_meta` fields, including its
version and client capabilities. Streamable HTTP also mirrors selected fields
in headers. Metadata is not proof of the caller's identity.

## Result type

The `resultType` field that identifies the kind of successful protocol result,
such as `complete` or `input_required`. A JSON-RPC error is a separate error
response, not a successful result. Learn more in the
[protocol features lesson](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Stateless

Each protocol request is self-contained rather than relying on an earlier
initialization handshake or protocol session. Applications can still manage
state explicitly, for example through authorized handles. Stateless doesn't
mean that every operation is repeatable or safe to retry.

## Elicitation

A way for a server to request additional user input as part of a response.
The host presents the request and gathers approved input. In the current
protocol, this uses the MRTR pattern, not an unsolicited server callback.

## Multi-round-trip requests (MRTR)

A pattern in which a server returns `input_required`, the client obtains the
requested input, and the client retries the operation with input responses
and opaque request state. The new request must still be authorized.
See the official [MRTR definition](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extension

An opt-in addition to MCP that requires explicit capability support.
Extensions aren't automatically available in every host or server.
Examples include Tasks and MCP Apps; see the
[specification overview](https://modelcontextprotocol.io/specification/2026-07-28).

## Task

In the optional Tasks extension, a long-running operation represented by a
handle that a client can use to check progress and retrieve an outcome.
This isn't the same as an ordinary tool call or a curriculum exercise.
Read [core concepts](../01-CoreConcepts/README.md) before using the extension.

## Authentication

Establishing who or what is making a request. For example, validating a credential
can establish a caller's identity. This is different from deciding which
particular operation that identity may perform.

## Authorization

Deciding what an authenticated caller may access or do. Apply it to each
operation and requested resource, not just at connection time.
Start with [MCP security](../02-Security/README.md).

## OAuth

A framework for delegated access using access tokens. In MCP's HTTP
authorization flow, the MCP server is a protected resource server and the MCP
client obtains tokens from an authorization server. OAuth alone isn't a user
sign-in protocol; OpenID Connect adds an identity layer.
See [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and the [OAuth exercise](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Access token

A credential presented to a protected service. A server must validate the
token, including its issuer, intended audience, expiry, and applicable
permissions. Never log tokens or forward a token intended for one service to
another service as a shortcut.

## Scope

A named permission requested or granted through an authorization flow.
A scope limits access; it doesn't replace checks on the particular data or
operation. Request only the permissions needed.

## Proof key for code exchange (PKCE)

An OAuth protection that binds an authorization-code exchange to a
client-generated secret called a code verifier. The authorization request sends
a derived challenge; the token request proves knowledge of the verifier.
MCP authorization uses the S256 challenge method.

## JSON Web Token (JWT)

A format for representing claims, often used for access tokens. A signed JWT
isn't trustworthy just because it can be decoded: verify its signature, issuer,
audience, expiry, and applicable permissions before accepting it.
See [simple authentication](../03-GettingStarted/11-simple-auth/README.md).

## Client ID Metadata Document (CIMD)

An OAuth client metadata document retrieved using an HTTPS URL as the client ID.
The authorization server validates the document and its registered redirect
locations. The document describes a client; it doesn't grant access to data.
See [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamic Client Registration (DCR)

An OAuth mechanism for registering a client programmatically. DCR is deprecated
in MCP 2026-07-28; new integrations should use Client ID Metadata Documents
or pre-registration as appropriate. The
[comparison sample](../02-Security/samples/cimd-dcr-auth/README.md)
retains a legacy path for learning, not as the default for new work.

## Prompt injection

Untrusted content that attempts to redirect a model or application away from
its intended instructions. A retrieved page or tool result can contain such
content. Treat external text as data, and enforce permissions outside the model.
Explore [security controls](../02-Security/mcp-security-controls.md).

## Tool annotation

Metadata hints about a tool, such as `readOnlyHint`, `destructiveHint`, or
`idempotentHint`. Hints help a client explain or handle calls; they aren't
security enforcement or proof that a tool is safe.

## Pagination

Returning a bounded portion of a list with a cursor for a subsequent page.
It limits response size and lets clients retrieve the rest deliberately.
Try [pagination](../04-PracticalImplementation/pagination/README.md).

## Retrieval-augmented generation (RAG)

An application pattern that retrieves relevant information and supplies it to
a model before generating an answer. MCP can expose retrieval tools or data,
but it doesn't define or guarantee the quality of a RAG pipeline.
Explore the [database and RAG labs](../11-MCPServerHandsOnLabs/README.md).

## Embedding

A numerical representation of content used for operations such as similarity
search. Similarity isn't proof of correctness or permission to access a result.
Try [semantic search](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

A deprecated MCP feature for describing relevant filesystem locations.
Roots were informational, not an access-control boundary. For new work, pass
approved paths through tool arguments, resource URIs, or server configuration,
and enforce access independently.

## Sampling

A deprecated MCP feature through which a server could request model generation
from a client. It doesn't mean ordinary model generation is deprecated.
For new server-side integrations, use an explicitly authorized model-provider
API; see [direct provider generation](../05-AdvancedTopics/mcp-sampling/README.md).
The official [deprecation registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distinguishes deprecated features from removed ones.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: an extension for building
and testing agents, models, and MCP servers in your editor. It's a
development tool, not an MCP endpoint, though it can scaffold starter code
for a [Foundry Toolbox](#foundry-toolbox). It isn't an [MCP bridge](#mcp-bridge).
Try the [Foundry Toolkit lesson](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
or read the [Learn overview](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

A managed MCP endpoint in a Microsoft Foundry project. It gives agents one
endpoint for many tools, such as MCP servers, OpenAPI, A2A, and web search,
and needs Azure (paid resources). A tool marked `require_approval=always`
doesn't block `tools/call`; the agent's code must ask the user first.
Compatibility with MCP 2026-07-28 hasn't been tested
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compare [Foundry Toolkit](#foundry-toolkit) and [MCP bridge](#mcp-bridge), or
read the [Toolbox overview](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

In this course, host code that offers an MCP server's tools to a Foundry agent
as function tools. The host checks an allowlist, asks you to approve each
call, runs it with an MCP client, and returns the result. It's a course
pattern, not a Microsoft product, and differs from
[Foundry Toolbox](#foundry-toolbox) and [Foundry Toolkit](#foundry-toolkit).
See [lesson 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
and [Foundry function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continue learning

Return to the [five-stage learning path](../study_guide.md#five-stage-learning-path)
or [core concepts](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->