# Getting started

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Build Your First MCP Server](../images/video-thumbnails/04.png)](https://youtu.be/sNDZO9N4m9Y)

_(Click the image above to view video of this lesson)_

This section consists of several lessons:

- **1 Your first server**, in this first lesson, you will learn how to create your first server and inspect it with the inspector tool, a valuable way to test and debug your server, [to the lesson](01-first-server/README.md)

- **2 Client**, in this lesson, you will learn how to write a client that can connect to your server, [to the lesson](02-client/README.md)

- **3 Client with LLM**, an even better way of writing a client is by adding an LLM to it so it can "negotiate" with your server on what to do, [to the lesson](03-llm-client/README.md)

- **4 Consuming a server GitHub Copilot Agent mode in Visual Studio Code**. Here, we're looking at running our MCP Server from within Visual Studio Code, [to the lesson](04-vscode/README.md)

- **5 stdio transport server**. Use a client-launched local process without
  opening an HTTP listener. Process ownership doesn't replace authorization
  or safe tools. [To the lesson](05-stdio-server/README.md)

- **6 HTTP Streaming with MCP (Streamable HTTP)**. Learn about the standard
	remote transport in [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
	and request-scoped progress notifications without protocol sessions.
	[to the lesson](06-http-streaming/README.md)

- **7 Using Microsoft Foundry Toolkit for Visual Studio Code** to consume and test your MCP clients and servers [in this lesson](07-aitk/README.md)

- **8 Testing**. Here we will focus especially how we can test out our server and client in different ways, [to the lesson](08-testing/README.md)

- **9 Deployment**. This chapter will look at different ways of deploying your MCP solutions, [to the lesson](09-deployment/README.md)

- **10 Advanced server usage**. This chapter covers advanced server usage, [to the lesson](./10-advanced/README.md)

- **11 Auth**. This chapter covers how to add simple auth, from Basic Auth to using JWT and RBAC. You're encouraged to start here and then look at Advanced Topics in Chapter 5 and perform additional security hardening via recommendations in Chapter 2, [to the lesson](./11-simple-auth/README.md)

- **12 MCP Hosts**. Configure and use popular MCP host clients including Claude Desktop, Cursor, Cline, and Windsurf. Learn transport types and troubleshooting, [to the lesson](./12-mcp-hosts/README.md)

- **13 MCP Inspector**. Debug and test your MCP servers interactively using the MCP Inspector tool. Learn to troubleshoot tools, resources, and protocol messages, [to the lesson](./13-mcp-inspector/README.md)

- **14 Client-owned model requests**. Replace the removed backchannel with
	multi-round-trip requests while keeping model credentials in the client.
	[to the lesson](./14-sampling/README.md)

- **15 MCP Apps**. Build MCP Servers that also reply with UI instructions, [to the lesson](./15-mcp-apps/README.md)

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
- **API Keys**: For any AI services you plan to use in your host applications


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

## Current sample validation

The checked-in implementations select MCP `2026-07-28` explicitly in clients
and test real wire discovery rather than treating an installed SDK version
as proof. Legacy initialization and silent client downgrade aren't part
of these examples.

| Runtime | Pinned SDK | Validation coverage |
|---|---|---|
| Node.js 26.14.0 | Modular SDK 2.4.0, Node adapter 2.1.2 | [14 package directories, focused tests, and shared protocol checks](./tests/javascript/README.md) |
| CPython 3.13.17 | `mcp==2.3.0` | [12 inventory roots, including the non-MCP JWT prerequisite](./tests/python/README.md) |
| .NET SDK 10.0.404 | C# SDK 2.4.0 | [Seven projects and shared server/client smoke checks](./tests/dotnet/README.md) |
| Java 25 | Java SDK 2.2.0, Spring AI 2.1.0 | Maven `clean verify` in the six [Java sample roots](#java-validation-roots) |
| Rust 1.100.1 | `rmcp` 3.12.1 | Cargo format, build, Clippy, and tests in the six [Rust sample roots](#rust-validation-roots) |

Official-source Inspector 2.17.0 checks supplement the SDK suites. Pass
`--protocol-era modern`; its normalized CLI output isn't a substitute for
raw `resultType`, cache-field, routing-header, and version-error assertions.
The [client-owned model lesson](./14-sampling/README.md) tests real MRTR
continuations with the provider boundary mocked.

Live cloud completions, container/cloud deployment, external editor
integrations, and interactive OAuth/PKCE aren't established by these local
checks. The time-tool App was also rendered in a browser; not every UI
interaction is automated. Follow each sample's security requirements before
exposing a server beyond loopback.

### Java validation roots

Run `mvn -B -ntp clean verify` in each directory:

- [First server](./01-first-server/solution/java/README.md)
- [Client](./02-client/solution/java/README.md)
- [Model client](./03-llm-client/solution/java/README.md)
- [HTTP streaming server](./06-http-streaming/solution/java/calculator-server/pom.xml)
- [HTTP streaming client](./06-http-streaming/solution/java/calculator-client/pom.xml)
- [Calculator](./samples/java/calculator/README.md)

The client suite also compiles and exercises the standalone Java example.
Model tests mock the provider endpoint rather than calling a cloud service.

### Rust validation roots

In each directory below, run `cargo fmt --check`, `cargo build --locked`,
`cargo clippy --locked --all-targets -- -D warnings`, and
`cargo test --locked`:

- [First server](./01-first-server/solution/rust/README.md)
- [Client](./02-client/solution/rust/README.md)
- [Model client](./03-llm-client/solution/rust/README.md)
- [HTTP server](./06-http-streaming/solution/rust/calculator-httpserver/README.md)
- [HTTP client](./06-http-streaming/solution/rust/calculator-httpclient/README.md)
- [Calculator](./samples/rust/README.md)

## Key Takeaways

- Setting up an MCP development environment is straightforward with language-specific SDKs
- Building MCP servers involves creating and registering tools with clear schemas
- MCP clients connect to servers and models to leverage extended capabilities
- Testing and debugging are essential for reliable MCP implementations
- Deployment options range from local development to cloud-based solutions

## Practicing

We have a set of samples that complements the exercises you will see in all chapters in this section. Additionally each chapter also has their own exercises and assignments

- [Java Calculator](./samples/java/calculator/README.md)
- [.NET Calculator](./samples/csharp/)
- [JavaScript Calculator](./samples/javascript/README.md)
- [TypeScript Calculator](./samples/typescript/README.md)
- [Python Calculator](./samples/python/)

## Additional Resources

- [Build Agents using Model Context Protocol on Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## What's next

Start with the first lesson: [Creating your first MCP Server](01-first-server/README.md)

Once you've completed this module, continue to: [Module 4: Practical Implementation](../04-PracticalImplementation/README.md)
