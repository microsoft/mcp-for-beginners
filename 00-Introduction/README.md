# Introduction to Model Context Protocol (MCP): Why It Matters for Scalable AI Applications

[![Introduction to Model Context Protocol](../images/video-thumbnails/01.png)](https://youtu.be/agBbdiOPLQA)

Select the image above to watch this lesson.

> [!NOTE]
> This lesson targets MCP `2026-07-28`, checked against the
> [published specification](https://modelcontextprotocol.io/specification/2026-07-28)
> on December 3, 2026. Older videos and third-party products might use an
> earlier revision; check their documented compatibility separately.

Generative AI applications are a great step forward as they often let the user
interact with the app using natural language prompts. However, as more time and
resources are invested in such apps, you want to make sure you can easily
integrate functionalities and resources in such a way that it's easy to extend,
that your app can cater to more than one model being used, and handle various
model intricacies. In short, building Gen AI apps is easy to begin with, but as
they grow and become more complex, you need to start defining an architecture
and will likely need to rely on a standard to ensure your apps are built in a
consistent way. This is where MCP comes in to organize things and provide a
standard.

---

## **🔍 What Is the Model Context Protocol (MCP)?**

The **Model Context Protocol (MCP)** is an **open protocol** through which AI
applications connect to external tools and data sources. The application uses an
MCP client to communicate with an MCP server. A large language model (LLM) can
suggest a tool call, but the application controls whether to send it and what
results to share with the model.

---

## **🎯 Why Standardization in AI Matters**

As generative AI applications become more complex, it's essential to adopt
standards that ensure **scalability, extensibility, maintainability,** and
**avoiding vendor lock-in**. MCP addresses these needs by:

- Unifying model-tool integrations
- Reducing brittle, one-off custom solutions
- Allowing multiple models from different vendors to coexist within one
  ecosystem

Follow the
[official MCP repository](https://github.com/modelcontextprotocol/modelcontextprotocol)
for protocol changes and governance. Being an open protocol does not guarantee
that every implementation supports the same revision or optional features.

---

## **📚 Learning Objectives**

By the end of this article, you'll be able to:

- Define **Model Context Protocol (MCP)** and its use cases
- Understand how MCP standardizes model-to-tool communication
- Identify the core components of MCP architecture
- Explore real-world applications of MCP in enterprise and development contexts

---

## **💡 Why the Model Context Protocol (MCP) Is a Game-Changer**

### **🔗 MCP Solves Fragmentation in AI Interactions**

Before MCP, integrating models with tools required:

- Custom code per tool-model pair
- Non-standard APIs for each vendor
- Frequent breaks due to updates
- Poor scalability with more tools

### **✅ Benefits of MCP Standardization**

| Benefit | Description |
| --- | --- |
| Interoperability | Shared protocol across vendors |
| Consistency | Common message formats |
| Reusability | Servers shared by authorized, compatible hosts |
| Development speed | Shared SDKs reduce repeated integration work |

---

## **🧱 High-Level MCP Architecture Overview**

MCP follows a **client-server model**, where:

- **MCP Hosts** are applications, such as an IDE or assistant, that coordinate
  model access, user interaction, and permissions. A host can use a local model
  or a remote model provider.
- **MCP Clients** are protocol components within a host that send requests to
  MCP servers.
- **MCP Servers** expose tools, resources, prompts, and other supported protocol
  capabilities.

### **Key Components:**

- **Resources** – Static or dynamic data for models
- **Prompts** – Predefined workflows for guided generation
- **Tools** – Executable functions like search, calculations
- **Additional input** – A server can return an input-required result. With
  multi-round-trip requests (MRTR), the host obtains approved input and sends a
  new request with the input responses and request state. This is not an
  unsolicited server-to-client callback.
- **Sampling** – The earlier server-to-client sampling feature is deprecated in
  MCP `2026-07-28`. A server that needs a model can use its own authorized
  provider integration; MCP is not a model-provider API.
- **Roots** – Informational filesystem locations relevant to a server
  (deprecated in MCP `2026-07-28`; prefer tool parameters, resource URIs, or
  server configuration)

### **Protocol Architecture:**

MCP uses a two-layer architecture:

- **Data Layer**: JSON-RPC 2.0 messages, per-request metadata, discovery, and
  protocol primitives
- **Transport Layer**: stdio for local subprocesses and Streamable HTTP for
  remote servers. Streamable HTTP can use SSE framing for streamed responses,
  but the older HTTP+SSE transport is deprecated.

In MCP `2026-07-28`, requests carry their protocol version, client information,
and capabilities in `_meta`; results carry server information in `_meta`.
Servers implement `server/discover`, and incompatible versions produce an
`UnsupportedProtocolVersionError`. There is no `initialize` handshake or
`Mcp-Session-Id` in the modern core. Application state, authorization, and
durable workflows remain separate responsibilities.

---

## How MCP Servers Work

MCP servers operate in the following way:

- **Request Flow**:
  1. An end user or authorized application initiates a request in the **MCP
     Host**.
  2. The host can discover server capabilities and list available tools through
     its **MCP Clients**.
  3. The **AI Model** receives the permitted context and tool descriptions and
     can suggest a tool call.
  4. The host checks its permission policy, obtains any required approval, and
     sends the call through the appropriate MCP client.
- **MCP Host Functionality**:
  - **Tool Registry**: Maintains a catalog of available tools and their
    capabilities.
  - **Permission Policy**: Restricts model-visible tools and actions. The server
    independently authenticates and authorizes requests.
  - **Request Handler**: Processes incoming tool requests from the model.
  - **Response Formatter**: Structures tool outputs in a format the model can
    understand.
- **MCP Server Execution**:
  - The **MCP Host** routes tool calls to one or more **MCP Servers**, each
    exposing specialized functions (e.g., search, calculations, database
    queries).
  - The **MCP Servers** perform their respective operations and return results
    to the **MCP Host** in a consistent format.
  - The **MCP Host** formats and relays these results to the **AI Model**.
- **Response Completion**:
  - The **AI Model** incorporates the tool outputs into a final response.
  - The **MCP Host** displays the response to the end user or returns it to the
    calling software.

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

## 👨‍💻 How to Build an MCP Server (With Examples)

MCP servers allow you to extend LLM capabilities by providing data and
functionality.

Ready to try it out? Here are language and/or stack specific SDKs with examples
of creating simple MCP servers in different languages/stacks:

- **Python SDK**: <https://github.com/modelcontextprotocol/python-sdk>

- **TypeScript SDK**: <https://github.com/modelcontextprotocol/typescript-sdk>

- **Java SDK**: <https://github.com/modelcontextprotocol/java-sdk>

- **C#/.NET SDK**: <https://github.com/modelcontextprotocol/csharp-sdk>

Start with the runnable
[first-server lesson](../03-GettingStarted/01-first-server/README.md) and
[practical implementations](../04-PracticalImplementation/README.md). These
include versioned dependencies and language-specific setup steps.

## 🌍 Real-World Use Cases for MCP

MCP enables a wide range of applications by extending AI capabilities:

| Application | Description |
| --- | --- |
| Enterprise data | Query authorized business systems |
| Agent workflows | Combine permitted tools in a workflow |
| Multimodal apps | Work with supported text, image, and audio content |
| Current data | Retrieve recent information from a data source |

### 🧠 A shared interface, not a universal model API

The USB-C analogy is useful for understanding a shared interface, but it has
limits. MCP standardizes communication between application clients and servers,
not model inference or every backend API. A server still needs code to integrate
with its data source, and a host still needs model integration, permission
policy, and compatible protocol support.

A server can expose multiple tools, each with a name, description, and input
schema. A compatible client can list those tools and request execution through
the protocol. A tool is one operation exposed by a server, not another name for
the server itself.

### 💡 Facilitates access to knowledge

Beyond offering tools, MCP also facilitates access to knowledge. It enables
applications to provide context to large language models (LLMs) by linking them
to various data sources. For instance, an MCP server might represent a company’s
document repository, allowing agents to retrieve relevant information on demand.
Another server could handle specific actions like sending emails or updating
records. From the agent’s perspective, these are simply tools it can use—some
tools return data (knowledge context), while others perform actions. MCP
efficiently manages both.

After a server is configured and authorized, the host can discover capabilities
and list permitted tools or resources through a standard format. Configuration,
credentials, approvals, and model support can still be required. Returned
descriptions and content are untrusted data, not permission to override
application policy.

This streamlined integration aligns with the flow depicted in the following
diagram, where servers provide both tools and knowledge, ensuring seamless
collaboration across systems.

### 👉 Example: Scalable Agent Solution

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

Combining servers does not combine their permissions. Apply least privilege
separately to each connection and avoid forwarding one service's access token to
another.

### 🔄 Advanced MCP Scenarios with Client-Side LLM Integration

For an IDE host, the model can propose a tool operation, while the host controls
execution. If the server needs additional input, MRTR returns control to the
host rather than opening a legacy server-to-client request:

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

## 🔐 Practical Benefits of MCP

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

## 📌 Key Takeaways

The following are key takeaways for using MCP:

- **MCP** standardizes how AI models interact with tools and data
- Promotes **extensibility, consistency, and interoperability**
- MCP helps **reduce development time, improve reliability, and extend model
  capabilities**
- The client-server architecture **enables flexible, extensible AI
  applications**

## 🧠 Exercise

Think about an AI application you're interested in building.

- Which **external tools or data** could enhance its capabilities?
- How might MCP make integration **simpler and more reliable?**

## Additional Resources

- [MCP GitHub Repository](https://github.com/modelcontextprotocol)

## What's next

Next: [Chapter 1: Core Concepts](../01-CoreConcepts/README.md)
