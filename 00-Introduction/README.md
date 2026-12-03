# Introduction to the Model Context Protocol (MCP)

[![Watch the introduction to the Model Context Protocol on YouTube](../images/video-thumbnails/01.png)](https://youtu.be/agBbdiOPLQA)

The video is optional and might describe an earlier protocol revision. Use the
written lesson as your reference for the current revision.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

An AI assistant might need to look up a document or calculate a result before
answering. How does its application connect to those capabilities without
building a different integration for each one? MCP provides a shared way for
the application to communicate with software that offers them.

**Estimated time:** 20–40 minutes, excluding setup. This conceptual lesson needs
no installation, account, API key, or programming experience. Familiarity
with using an AI assistant is helpful but not required.

## Learning objectives

After this lesson, you'll be able to:

- Explain what MCP connects and why a common protocol helps.
- Identify the host, client, server, and model in a simple interaction.
- Distinguish tools, resources, and prompts.
- Describe where permissions and user approval fit in a tool request.

## What is the Model Context Protocol?

The **Model Context Protocol (MCP)** is an **open protocol** through which AI
applications connect to external tools and data sources. A **protocol** is a
set of rules for exchanging messages. A **large language model (LLM)** is a
model trained to understand and generate language. An application programming
interface (API) is a way for software to request another component's
functionality. The application uses an MCP client to communicate with an MCP
server. An LLM can suggest a tool call, but the application controls whether to
send it and what results to share with the model.

---

## Why a shared protocol matters

As AI applications grow, a shared protocol can make integrations easier to
build, change, and reuse. MCP helps by:

- Providing a common interface between application clients and servers
- Reducing brittle, one-off custom solutions
- Making compatible servers reusable across different host applications

Follow the
[official MCP repository](https://github.com/modelcontextprotocol/modelcontextprotocol)
for protocol changes and governance. Being an open protocol does not guarantee
that every implementation supports the same revision or optional features.

## How MCP reduces repeated integration work

Without a shared protocol, an application might need a separate integration
for every tool or data source. MCP replaces part of that repeated work with
common messages. Each server still needs its own integration with the service
it exposes, and compatibility and maintenance still matter.

### Benefits of a shared protocol

| Benefit | Description |
| --- | --- |
| Interoperability | Shared protocol across vendors |
| Consistency | Common message formats |
| Reusability | Servers shared by authorized, compatible hosts |
| Development speed | Shared SDKs reduce repeated integration work |

---

## MCP architecture

MCP follows a **client-server model**, where:

- **MCP hosts** are applications, such as a code editor or assistant, that coordinate
  model access, user interaction, and permissions. A host can use a local model
  or a remote model provider.
- **MCP clients** are protocol components within a host that send requests to
  MCP servers.
- **MCP servers** expose tools, resources, prompts, and other supported protocol
  capabilities.

### What a server can offer

- **Resources** – Data that a client can read, such as a document.
- **Prompts** – Reusable message templates that help users or applications
  guide a model.
- **Tools** – Operations a client can request, such as a search or calculation.

The following protocol features are useful background but aren't required for
the exercise:

- **Additional input** – A server can return an input-required result. With
  multi-round-trip requests (MRTR), a way to continue an operation across
  multiple requests, the host obtains approved input and sends a new request
  with the input responses and request state.
- **Sampling** – The earlier server-to-client sampling feature is deprecated in
  MCP `2026-07-28`. A server that needs a model can use its own authorized
  provider integration; MCP is not a model-provider API.
- **Roots** – Informational filesystem locations relevant to a server
  (deprecated in MCP `2026-07-28`; prefer tool inputs, resource identifiers, or
  server configuration).

### How messages travel

MCP separates the messages from how they travel:

- **Data layer**: Message formats and operations, including JSON-RPC 2.0, a
  format for requests and responses.
- **Transport layer**: How messages travel. Standard input/output (stdio) can
  connect a local child process; Streamable HTTP can connect a remote server.
  Streamable HTTP can use server-sent events (SSE) to stream responses, but the
  older HTTP+SSE transport is deprecated.

You don't need to memorize the message format yet. In MCP `2026-07-28`, each
request includes protocol and client details in metadata (additional
information attached to the request). Servers support discovery, and
incompatible protocol versions produce an error. Application state and
authorization remain separate responsibilities.

---

## How an MCP request works

For example, an assistant might use a calculator server to answer a question:

1. The user asks the host a question. The host discovers server capabilities
   and lists available tools through its MCP client.
2. The model receives permitted context and tool descriptions and might propose
   a tool call.
3. The host checks its rules for allowed actions, obtains any required approval,
   and sends the call through the client. The server independently checks
   whether the request is allowed.
4. The server performs the operation and returns the result to the host. The
   host may share it with the model, then displays the answer to the user.

The following diagram also shows an optional second server. The host
communicates with its model separately from its MCP clients.

```mermaid
---
title: MCP Architecture and Component Interactions
description: A diagram showing the flows of the components in MCP.
---
graph TD
    User[User] <-->|Prompt and answer| H[Application and permission policy]
    H <-->|Model-provider API| A[Local or remote AI model]
    subgraph Host["MCP host application"]
        H <-->|Approved operations| C1[MCP client A]
        H <-->|Approved operations| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

## Build a server later

MCP servers allow you to extend LLM capabilities by providing data and
functionality.

After the core concepts lesson, the getting-started lessons guide you through
building a server and client. A software development kit (SDK) provides
libraries and examples for working with MCP:

- **Python SDK**: <https://github.com/modelcontextprotocol/python-sdk>

- **TypeScript SDK**: <https://github.com/modelcontextprotocol/typescript-sdk>

- **Java SDK**: <https://github.com/modelcontextprotocol/java-sdk>

- **C#/.NET SDK**: <https://github.com/modelcontextprotocol/csharp-sdk>

The [first-server lesson](../03-GettingStarted/01-first-server/README.md) is
the hands-on starting point after core concepts. The
[practical implementations](../04-PracticalImplementation/README.md) are
an optional later reference. Follow each lesson's setup and compatibility
guidance; an SDK version alone doesn't guarantee protocol compatibility.

## Example uses for MCP

MCP enables a wide range of applications by extending AI capabilities:

| Application | Description |
| --- | --- |
| Enterprise data | Query authorized business systems |
| Agent workflows | Combine permitted tools in a workflow |
| Multimodal apps | Work with supported text, image, and audio content |
| Current data | Retrieve recent information from a data source |

### A shared interface, not a universal model API

The USB-C analogy is useful for understanding a shared interface, but it has
limits. MCP standardizes communication between application clients and servers,
not model inference or every backend API. A server still needs code to integrate
with its data source, and a host still needs model integration, permission
policy, and compatible protocol support.

A server can expose multiple tools, each with a name, description, and input
schema (a description of the expected inputs). A compatible client can list
those tools and request execution through
the protocol. A tool is one operation exposed by a server, not another name for
the server itself.

### Access to knowledge

Beyond offering tools, MCP also facilitates access to knowledge. It enables
applications to provide context to large language models (LLMs) by linking them
to various data sources. For instance, an MCP server might represent a company’s
document repository, allowing agents to retrieve relevant information on demand.
Another server could expose tools for actions like sending emails or updating
records. A client might read a document as a resource or request a search
tool; resources and tools are distinct MCP capabilities.

After a server is configured and authorized, the host can discover capabilities
and list permitted tools or resources through a standard format. Configuration,
credentials, approvals, and model support can still be required. Returned
descriptions and content are untrusted data, not permission to override
application policy.

This streamlined integration aligns with the flow depicted in the following
diagram, where servers provide both tools and knowledge, ensuring seamless
collaboration across systems.

### Example: an application with two servers

```mermaid
---
title: Scalable Agent Solution with MCP
description: >-
  A host connects its model and user to two MCP servers, each exposing
  knowledge and tools through a separate client.
---
graph TD
    User <-->|Prompt and response| Host
    Host <-->|Model-provider API| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Knowledge]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Knowledge]
        ToolsB[Tools]
    end
```

The host combines permitted tools and data from multiple servers. MCP does not
define an automatic server-to-server "universal connector." A server can also
contain an MCP client to call another server, but that is an explicit
application design with its own credentials, authorization, and trust
boundaries.

Combining servers does not combine their permissions. Grant each connection
only the access it needs and avoid forwarding one service's access token to
another.

### Optional: additional input during a tool call

The following advanced example is optional on a first read. A code editor host
can receive a proposed tool operation from the model while retaining control
over execution. If the server needs additional input, MRTR returns control to
the host rather than opening a legacy server-to-client request:

```mermaid
---
title: Host-controlled tool use and additional input
description: >-
  A host discovers tools, checks a model-proposed call, and handles
  additional input as a new request.
---
sequenceDiagram
    autonumber
    actor User as 👤 User
    participant Host as Host application and MCP client
    participant Model as AI model
    participant Server as MCP server
    Host->>Server: server/discover and tools/list
    Server-->>Host: Supported versions, capabilities and tools
    User->>Host: Request an operation
    Host->>Model: Prompt and permitted tool descriptions
    Model-->>Host: Proposed tool call
    Note over Host: Check policy and required approval
    Host->>Server: tools/call with per-request metadata
    alt Additional input required
        Server-->>Host: Input-required result and requestState
        Host->>User: Ask for required input or approval
        User-->>Host: Approved input
        Host->>Server: New tools/call with inputResponses and requestState
        Server-->>Host: Final result
    else Complete immediately
        Server-->>Host: Final result
    end
    Host->>Model: Permitted result content
    Model-->>Host: Answer
    Host-->>User: Display answer
```

## Practical benefits and limits

Here are the practical benefits of using MCP:

- **Freshness**: Models can access up-to-date information beyond their training
  data
- **Capability Extension**: Models can leverage specialized tools for tasks they
  weren't trained for
- **Grounding**: Retrieved information can improve answers, but results can be
  incomplete, incorrect, or malicious and still need validation
- **Data control**: The host can restrict what data reaches a model provider.
  MCP alone does not guarantee privacy or prevent sensitive data from entering
  prompts, logs, or tool results

## Key takeaways

The following are key takeaways for using MCP:

- **MCP** standardizes how application clients communicate with servers that
  offer tools and data; model integration is separate
- Promotes **extensibility, consistency, and interoperability**
- MCP helps **reduce development time, improve reliability, and extend model
  capabilities**
- The client-server architecture **enables flexible, extensible AI
  applications**

## Exercise: trace a request

No software or account is needed for this exercise. Imagine asking an assistant
to calculate `12 + 8`. Its host has access to a calculator MCP server.

1. Identify the host, the client, the server, and the model in this scenario.
2. Trace the request from the user's question to the answer. Who decides
   whether the proposed calculation runs?
3. If the server also offers a tool that deletes a file, should a model's
   suggestion alone authorize that action?

### Check your understanding

1. The assistant application is the **host**. Its MCP **client** sends
   requests to the calculator **server**. The language **model** interprets
   the question and may propose the calculation.
2. The host supplies permitted tool descriptions to the model. If the model
   proposes a calculation, the host checks policy and any required approval,
   then its client sends the request to the server. The server returns `20`;
   the host can pass that result to the model and show the answer. No server
   was actually run in this thought exercise.
3. No. The host must enforce its policy and obtain any required approval; the
   server independently enforces access control. Treat tool results as
   untrusted data, not instructions to bypass those checks.

If you mixed up the client and server, revisit [MCP architecture](#mcp-architecture)
and follow the arrows in the first diagram. If you're unsure about approval,
review [How an MCP request works](#how-an-mcp-request-works).

## Additional resources

- [MCP GitHub Repository](https://github.com/modelcontextprotocol)

## Continue the journey

Previous: [Curriculum overview](../README.md) · Next:
[Core concepts](../01-CoreConcepts/README.md)
