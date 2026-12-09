# Getting started

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Build Your First MCP Server](../../../translated_images/en/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Click the image above to view video of this lesson)_

## Your learning path

First complete [Core concepts](../01-CoreConcepts/README.md). Then follow these
lessons in order. A **server** exposes tools or data; a **client** connects
to it. A large language model (LLM) is optional for the first two lessons.
Stdio means standard input and output: the streams a host uses to exchange
messages with a local server process.

1. [Build your first server](01-first-server/README.md).
2. [Create a client](02-client/README.md).
3. [Add an LLM to your client](03-llm-client/README.md).
4. [Use a server in Visual Studio Code](04-vscode/README.md).
5. [Use the local stdio transport](05-stdio-server/README.md).
6. [Use Streamable HTTP](06-http-streaming/README.md).
7. [Inspect and debug a server](13-mcp-inspector/README.md).

Next, study [MCP security](../02-Security/README.md), then
[simple authentication](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), and
[Microsoft Entra security](../05-AdvancedTopics/mcp-security-entra/README.md).
Return here for [testing](08-testing/README.md) and
[deployment](09-deployment/README.md), then continue to
[practical implementation](../04-PracticalImplementation/README.md).

### Optional paths

Explore [Microsoft Foundry Toolkit](07-aitk/README.md) or
[other MCP hosts](12-mcp-hosts/README.md) after you can run a local server.
After the core journey, try [advanced server usage](10-advanced/README.md),
[stateless requests and explicit handles](17-stateless-core/README.md),
[multi-round-trip user input](18-multi-round-trip/README.md) (including
URL mode: ask in the browser without exposing credentials),
[subscriptions and change events](19-subscriptions/README.md),
[migrate a November peer and prove which protocol ran](20-migrate-legacy-peer/README.md), or
[MCP Apps](15-mcp-apps/README.md). These go beyond the beginner path.

The standalone Sampling demos were removed. See
[where lesson 3.14 moved](14-sampling/README.md): ask a user in 3.18, or call
a model directly in 5.6.

**Optional – cloud required:** [What is Foundry Toolbox?](16-foundry-toolbox/README.md)
lists the tools in a Microsoft Foundry toolbox. It needs Azure (paid resources)
and is outside the free beginner track.

The Model Context Protocol (MCP) is an open protocol that standardizes how applications provide context to LLMs. Think of MCP like a USB-C port for AI applications - it provides a standardized way to connect AI models to different data sources and tools.

## Learning Objectives

By the end of this lesson, you will be able to:

- Set up development environments for MCP in C#, Java, Python, TypeScript, and JavaScript
- Build and deploy basic MCP servers with custom features (resources, prompts, and tools)
- Create host applications that connect to MCP servers
- Test and debug MCP implementations
- Understand common setup challenges and their solutions
- Connect your MCP implementations to popular LLM services

## Setting Up Your MCP Environment

Before you begin working with MCP, it's important to prepare your development environment and understand the basic workflow. This section will guide you through the initial setup steps to ensure a smooth start with MCP.

### Prerequisites

Before diving into MCP development, ensure you have:

- **Development Environment**: For your chosen language (C#, Java, Python, TypeScript, or JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, or any modern code editor
- **Package Managers**: NuGet, Maven/Gradle, pip, or npm/yarn
- **API keys**: Only for examples that call an external AI service; the first
  local server and client don't require one. Keep keys out of source control.


### Official SDKs

In the upcoming chapters you will see solutions built using Python, TypeScript,
Java and .NET. Here are the official SDKs.

SDK support for MCP `2026-07-28` is rolling out independently by language.
Before running an example, check its package version and the SDK's release notes
for supported protocol revisions. See the
[official SDK list](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Maintained in collaboration with Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Maintained in collaboration with Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - The official TypeScript implementation
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - The official Python implementation (`MCPServer`, called `FastMCP` before SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - The official Kotlin implementation
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Maintained in collaboration with Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - The official Rust implementation
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - The official Go implementation

## Check your understanding

1. What is the difference between an MCP client and an MCP server?
2. Which transport starts a local server as a subprocess?
3. What should you study before exposing a server to other users?

An MCP client connects to a server, which exposes capabilities such as tools.
The stdio transport uses a local subprocess. Study the security stage before
making a server available to others.

## Key Takeaways

- Setting up an MCP development environment is straightforward with language-specific SDKs
- Building MCP servers involves creating and registering tools with clear schemas
- MCP clients connect to servers and models to leverage extended capabilities
- Testing and debugging are essential for reliable MCP implementations
- Deployment options range from local development to cloud-based solutions

## Practicing

We have a set of samples that complements the exercises you will see in all chapters in this section. Additionally each chapter also has their own exercises and assignments

- [Java Calculator](./samples/java/calculator/README.md)
- [.NET Calculator](./samples/csharp/README.md)
- [JavaScript Calculator](./samples/javascript/README.md)
- [TypeScript Calculator](./samples/typescript/README.md)
- [Python Calculator](./samples/python/README.md)

## Additional Resources

- [Build Agents using Model Context Protocol on Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## What's next

Start with the first lesson: [Creating your first MCP Server](01-first-server/README.md)

After Inspector, follow the security and testing stages in
[your learning path](#your-learning-path) before continuing to Module 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->