# Introduction to the Model Context Protocol (MCP)

[![Optional video: introduction to the Model Context Protocol](../../../translated_images/en/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

The video is optional; this written lesson contains the information you need.
The video has English automatic captions, but their accuracy hasn't been
verified. It might describe an earlier protocol revision.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

An AI assistant might need to look up a document or calculate a result before
answering. How does its application connect to these features without
building a different integration for each one? MCP provides a shared way for
the application to communicate with software that offers them.

**Estimated time:** 20–40 minutes for the concepts, excluding setup. No
installation, account, API key, or programming experience is needed to read
the lesson or complete its thought exercise. Familiarity with an AI assistant
is helpful but not required. The optional local practice at the end takes an
additional 45–90 minutes, excluding package downloads.

## Learning objectives

After this lesson, you'll be able to:

- Explain what MCP connects and why a common protocol helps.
- Identify the host, client, server, and model in a simple interaction.
- Distinguish tools, resources, and prompts.
- Describe where permissions and user approval fit in a tool request.

## What is the Model Context Protocol?

The **Model Context Protocol (MCP)** is an **open protocol** through which AI
applications connect to data and operations. A **protocol** is a set of rules
for exchanging messages. A **large language model (LLM)** is a model trained
to understand and generate language. A **tool** is an operation an application
can request, such as a search or calculation. An MCP **server** is a program
that offers tools or data. An MCP **client** is part of the application that
sends requests to a server. An application programming interface (API) is a
way for software to request another component's functionality. An LLM can
suggest an action, but the application decides whether to take it and what
results to share with the model.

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
| Compatibility | A common way for different applications to communicate |
| Consistency | Common message formats |
| Reuse | Servers can be shared with hosts that have permission to use them |
| Development speed | Shared libraries reduce repeated integration work |

---

## MCP architecture

MCP follows a **client-server model**, where:

- **MCP hosts** are applications, such as a code editor or assistant, that coordinate
  model access, user interaction, and permissions. A host can use a local model
  or a remote model provider.
- **MCP clients** are protocol components within a host that send requests to
  MCP servers.
- **MCP servers** offer tools, resources, prompts, and other protocol features.

### What a server can offer

- **Resources** – Data that a client can read, such as a document.
- **Prompts** – Reusable message templates that help users or applications
  guide a model.
- **Tools** – Operations a client can request, such as a search or calculation.

The following optional protocol details aren't needed for the exercise:

- **Additional input** – If a server needs more information to finish an
  operation, it can ask the host to request that information. The host can ask
  the user, check its rules, and send a new request with the approved answer.
- **Sampling** – An older feature that let a server ask the host to use its
  model. Sampling is deprecated (no longer recommended for new
  implementations) in MCP `2026-07-28`. New servers shouldn't adopt Sampling.
  A server that needs a model can use a separate, approved connection to a
  service that provides a model. MCP doesn't run models.
- **Roots** – An older feature for sharing filesystem locations with a server.
  Roots is deprecated (no longer recommended for new implementations) in MCP
  `2026-07-28`. Use tool inputs, resource identifiers, or trusted server
  configuration instead.

### How messages travel

MCP defines both the messages and how they travel:

- **Messages**: MCP uses JSON-RPC 2.0, a common way for software to send
  requests and responses.
- **Transport**: Standard input and output (stdio) lets a host communicate
  with a local program. Streamable HTTP connects to a server over HTTP; the
  server can run on the same computer or another one. It can use server-sent
  events (SSE) to send a response in parts as they are ready. The older HTTP+SSE
  transport is deprecated (no longer recommended for new implementations).

You don't need to memorize message details yet. In MCP `2026-07-28`, each
request includes protocol and client details in metadata (additional
information attached to the request). A server can tell a client which
features it supports. If their protocol versions don't match, the server
returns an error. The application remains responsible for tracking its own
state and deciding who may take each action.

---

## How an MCP request works

For example, an assistant might use a calculator server to answer a question:

1. The user asks the host a question. The host checks what features the server
   offers and lists available tools through its MCP client.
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
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Text alternative:** The application talks to the AI model separately. It
uses one MCP client to talk to a local calculator server and another MCP client
to talk to a remote search server. The user sends a question to the application
and receives its answer.

## Build a server later

MCP servers let AI applications use more tools and data.

After the core concepts lesson, the getting-started lessons guide you through
building a server and client. A software development kit (SDK) provides
libraries and examples for working with MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

The [first-server lesson](../03-GettingStarted/01-first-server/README.md) is
the hands-on starting point after core concepts. The
[practical implementations](../04-PracticalImplementation/README.md) are
an optional later reference. Follow each lesson's setup and compatibility
guidance; an SDK version alone doesn't guarantee protocol compatibility.

## Example uses for MCP

MCP lets AI applications use different tools and data:

| Application | Description |
| --- | --- |
| Business information | Find information in approved business systems |
| Multi-step tasks | Combine permitted tools to complete a task |
| Text, image, and audio apps | Work with supported kinds of content |
| Current data | Retrieve recent information from a data source |

### A shared interface, not a model API

The USB-C analogy is useful for understanding a shared interface, but it has
limits. MCP standardizes communication between application clients and servers,
not how a language model creates an answer or how every service works. A server
still needs code to connect to its data source, and a host still needs to
connect to a language model, check its permissions, and support the same MCP
version as its servers.

A server can offer multiple tools. Each tool has a name, a description, and an
input schema (a description of the information it expects). A compatible
client can list the tools and request that the server run one. A tool is one
operation offered by a server, not another name for the server.

### Access to information

A server can also make information available to an application. For example, a
server might let an application find documents in a company library. Another
server might offer tools to send email or update records. A client might read a
document as a resource or ask a server to run a search tool; resources and
tools are different features.

After a server is set up and approved for use, the host can find out which
features it offers and list permitted tools or resources through a standard
format. Configuration, sign-in details, user approval, or a supported model can
still be required. Returned descriptions and content are untrusted data, not
permission to override the host's rules.

The following diagram shows an application using two servers for different
information and operations.

### Example: an application with two servers

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Text alternative:** The user asks the application a question. The application
uses a model connection for the AI model and separate MCP clients for two
servers. Each server can provide information and tools. The application
controls which results to share with the model.

The host combines permitted tools and data from multiple servers. MCP doesn't
automatically connect servers to each other. A server can also use an MCP
client to connect to another server, but that requires its own setup,
sign-in details, permissions, and security checks.

Combining servers doesn't combine their permissions. Give each connection only
the access it needs. Never pass one service's access token (a credential that
proves access) to another service.

### Optional: additional input during a tool call

This optional example expands on the additional-input feature above. If a
server can't finish an operation without more information, it asks the host
for it. The host decides whether to ask the user and whether the answer is
allowed. The host then sends a new request to the server. The server returns
the result to the host, which decides what information to share with the model.

## Practical benefits and limits

MCP can help an application:

- **Find current information**: Models can use information from a source beyond
  their training data.
- **Use specialized operations**: Models can ask tools to do tasks they can't
  perform on their own.
- **Use additional context**: Retrieved information can help answer a question,
  but it can be incomplete, incorrect, or malicious and needs checking.
- **Control shared data**: The host can restrict what data reaches a model.
  MCP alone does not guarantee privacy or prevent sensitive data from entering
  prompts, logs, or tool results

## Optional hands-on: run a local calculator server

The thought exercise below needs no software. If you'd like to see an MCP
client communicate with a real server, run the repository's Python calculator
test. The test starts the server as a local process, checks its protocol
support, and calls its calculator tools over standard input and output
(stdio). It doesn't call a cloud service or require an API key. The server
source and its tests are in
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requirements:** A local copy of this repository, CPython 3.13.17, and an
internet connection to download packages. Download and extract the repository,
or use an existing checkout. In these commands, the repository root is the
folder containing `03-GettingStarted`; start there. The sample pins the Python
MCP SDK to version 2.3.0. These commands create a virtual environment inside
the sample folder, so packages don't install into your system Python. You
don't need to activate the environment or start the server yourself.

1. Change to the sample folder and check that Python is installed. The version
   command should report `Python 3.13.17`.
2. Create an isolated environment, install the sample and test dependencies,
   and run the test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS and Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Expected result:** Pytest reports `1 passed`. The test confirms that the
client discovers the server's support for MCP `2026-07-28`, then calls the
calculator tools to check that addition, subtraction, multiplication, and
division return the expected results and division by zero returns an error.

**Troubleshooting:** If Python reports a different version, install CPython
3.13.17 and use that interpreter to create the environment. If you see
`ModuleNotFoundError` for `mcp` or `pytest`, rerun the `pip install` command
above and then run the test with the same virtual environment's Python
executable. If the sample folder can't be found, return to the repository root
and retry. A failed test includes the assertion or server error that needs
attention; don't treat it as a passing result.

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
and read the text alternative after its diagram. If you're unsure about
approval, review [How an MCP request works](#how-an-mcp-request-works).

## Key takeaways

The following are key takeaways for using MCP:

- **MCP** standardizes how application clients communicate with servers that
  offer tools and data; model integration is separate
- Makes it easier to **add tools and data** to an application
- Uses **consistent messages** for communication
- Lets applications **reuse compatible servers** for more tasks

## Additional resources

- [MCP GitHub Repository](https://github.com/modelcontextprotocol)

## Continue the journey

Previous: [Curriculum overview](../README.md) · Next:
[Core concepts](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->