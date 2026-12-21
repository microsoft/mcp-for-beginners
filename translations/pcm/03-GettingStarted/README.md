# Bẹrẹ́ sí í

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Build Your First MCP Server](../../../translated_images/pcm/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Click di image wey dey up to watch video of dis lesson)_

## Wetin you go learn

First, finish [di main concepts](../01-CoreConcepts/README.md). Den follow dese
lessons for dis order. A **server** dey provide tools or data; a **client** dey connect
to am. Large language model (LLM) no compulsory for di first two lessons.
Stdio mean standard input and output: di streams wey host dey use take exchange
messages wit local server process.

1. [Build your first server](01-first-server/README.md).
2. [Create a client](02-client/README.md).
3. [Add LLM to your client](03-llm-client/README.md).
4. [Use server for Visual Studio Code](04-vscode/README.md).
5. [Use local stdio transport](05-stdio-server/README.md).
6. [Use Streamable HTTP](06-http-streaming/README.md).
7. [Check and debug server](13-mcp-inspector/README.md).

Next, study [MCP security](../02-Security/README.md), den
[simple authentication](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), and
[Microsoft Entra security](../05-AdvancedTopics/mcp-security-entra/README.md).
Come back here for [testing](08-testing/README.md) and
[deployment](09-deployment/README.md), den continue to
[practical implementation](../04-PracticalImplementation/README.md).

### Other ways to learn

Explore [Microsoft Foundry Toolkit](07-aitk/README.md) or
[other MCP hosts](12-mcp-hosts/README.md) after you fit run local server.
After di main learning path, try [advanced server usage](10-advanced/README.md),
[stateless requests and explicit handles](17-stateless-core/README.md),
[multi-round-trip user input](18-multi-round-trip/README.md) (wey include
URL mode: ask for browser witout exposing credentials),
[subscriptions and change events](19-subscriptions/README.md),
[migrate a November peer and prove which protocol run](20-migrate-legacy-peer/README.md), or
[MCP Apps](15-mcp-apps/README.md). Dese dey beyond beginner path.

Dem don remove di standalone Sampling demos. See
[where lesson 3.14 move go](14-sampling/README.md): ask user for 3.18, or call
model direct for 5.6.

**Optional – cloud dey required:** [Wetin be Foundry Toolbox?](16-foundry-toolbox/README.md)
dey list di tools wey dey inside Microsoft Foundry toolbox. E need Azure (paid resources)
and e no dey inside di free beginner track.

Di Model Context Protocol (MCP) na open protocol wey dey standardize how applications dey provide context to LLMs. Think of MCP like USB-C port for AI applications—it dey provide standard way to connect AI models to different data sources and tools.

## Learning Objectives

By di time you finish dis lesson, you go fit:

- Set up development environments for MCP for C#, Java, Python, TypeScript, and JavaScript
- Build and deploy basic MCP servers wit custom features (resources, prompts, and tools)
- Create host applications wey connect to MCP servers
- Test and debug MCP implementations
- Understand common setup challenges and dia solutions
- Connect your MCP implementations to popular LLM services

## Setting Up Your MCP Environment

Before you start to work wit MCP, e important make you prepare your development environment and understand di basic workflow. Dis section go guide you through di first setup steps to make sure say you start wit MCP smoothly.

### Prerequisites

Before you start MCP development, make sure say you get:

- **Development Environment**: For di language wey you choose (C#, Java, Python, TypeScript, or JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, or any modern code editor
- **Package Managers**: NuGet, Maven/Gradle, pip, or npm/yarn
- **API keys**: Na only for examples wey dey call external AI service; di first
  local server and client no need am. No put keys for source control.


### Official SDKs

For di chapters wey dey come, you go see solutions wey use Python, TypeScript,
Java and .NET. Na here official SDKs dey.

SDK support for MCP `2026-07-28` dey roll out separately for each language.
Before you run example, check di package version and di SDK release notes
for protocol revisions wey dem support. See di
[official SDK list](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Dem dey maintain am together wit Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Dem dey maintain am together wit Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Di official TypeScript implementation
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Di official Python implementation (`MCPServer`, wey dem call `FastMCP` before SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Di official Kotlin implementation
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Dem dey maintain am together wit Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Di official Rust implementation
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Di official Go implementation

## Check wetin you don understand

1. Wetin be di difference between MCP client and MCP server?
2. Which transport dey start local server as subprocess?
3. Wetin you suppose study before you expose server to other users?

MCP client dey connect to server, wey dey provide capabilities like tools.
Di stdio transport dey use local subprocess. Study di security stage before
you make server available to other people.

## Main Points

- E easy to set up MCP development environment wit SDKs for each language
- To build MCP servers, you go create and register tools wit clear schemas
- MCP clients dey connect to servers and models to use extra capabilities
- Testing and debugging dey important to make MCP implementations reliable
- Deployment options dey start from local development reach cloud-based solutions

## Practice

We get samples wey dey add to di exercises wey you go see for all chapters for dis section. Also, each chapter get im own exercises and assignments

- [Java Calculator](./samples/java/calculator/README.md)
- [.NET Calculator](./samples/csharp/README.md)
- [JavaScript Calculator](./samples/javascript/README.md)
- [TypeScript Calculator](./samples/typescript/README.md)
- [Python Calculator](./samples/python/README.md)

## Extra Resources

- [Build Agents using Model Context Protocol on Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wetin come next

Start wit di first lesson: [Creating your first MCP Server](01-first-server/README.md)

After Inspector, follow di security and testing stages for
[your learning path](#your-learning-path) before you continue to Module 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->