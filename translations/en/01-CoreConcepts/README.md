# MCP core concepts: hosts, clients, and servers

**Previous:** [Introduction to MCP](../00-Introduction/README.md) ·
**Next:** [The 2026-07-28 revision](./mcp-2026-07-28.md)

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP Core Concepts](../../../translated_images/en/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Select the image above to watch the optional lesson video. It may show an
earlier protocol revision; use this lesson for the current request model.

The [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
provides a standard way for applications to connect to external tools and
data. A large language model (LLM) may suggest using a tool, but the
application decides whether to send the request and what to share.

**Prerequisite:** Read the [introduction](../00-Introduction/README.md). No
programming environment, account, or prior MCP experience is required for the
conceptual exercise.

**Estimated time:** 20–40 minutes, excluding setup and downloads. Read the
architecture, server primitives, information flow, and key takeaways, then
complete the exercise. The protocol details and language-specific code are
optional reference material; return to them after the first server lesson.

## Terms to know

- **Protocol:** agreed rules for exchanging messages.
- **Host:** the application you use. Its **client** sends MCP messages to a
  **server**, a program that provides capabilities.
- **Transport:** how messages travel. Standard input/output (stdio) connects
  local processes; Streamable HTTP sends messages over HTTP.
- **JSON-RPC:** a format for requests and responses written in JSON. A
  **schema** describes the shape and constraints of data such as tool inputs.
- **Capability:** a supported feature. **Discovery** lets a client learn what a
  server supports; a **URI** is an identifier for a resource.
- **Multi-round-trip request (MRTR):** a request where the server returns an
  input-needed result and the client may retry with the requested input.

## Key learning objectives

By the end of this lesson, you will:

- Understand the MCP client-server architecture.
- Identify roles and responsibilities of Hosts, Clients, and Servers.
- Analyze the core features that make MCP a flexible integration layer.
- Learn how information flows within the MCP ecosystem.
- Describe a safe tool request and check your understanding with an example.

## MCP architecture: a deeper look

The MCP ecosystem is built on a client-server model. This modular structure allows AI applications to interact with tools, databases, APIs, and contextual resources efficiently. Let's break down this architecture into its core components.

At its core, MCP follows a client-server architecture where a host application can connect to multiple servers:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP Hosts**: Programs like VSCode, Claude Desktop, IDEs, or AI tools that want to access data through MCP
- **MCP Clients**: Protocol components that maintain one logical relationship
  with a server; MCP `2026-07-28` requests do not depend on one persistent
  connection or session
- **MCP Servers**: Lightweight programs that each expose specific capabilities through the standardized Model Context Protocol
- **Local Data Sources**: Your computer's files, databases, and services that MCP servers can securely access
- **Remote Services**: External systems available over the internet that MCP servers can connect to through APIs.

The MCP specification is an evolving standard using date-based versioning
(YYYY-MM-DD format). The current stable protocol version is **2026-07-28**
(checked December 3, 2026). See the
[2026-07-28 protocol specification](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Current release:** MCP `2026-07-28` makes the protocol stateless at the
> transport layer by removing the `initialize` handshake and protocol-level
> session IDs. It also formalizes an Extensions framework and deprecates
> Roots, Sampling, and Logging in favor of newer patterns. See
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md)
> for an explanation and migration guidance. The optional code examples below
> target `2026-07-28`; the release lesson labels its historical comparison.

### 1. Hosts

In the Model Context Protocol (MCP), **Hosts** are AI applications that serve as the primary interface through which users interact with the protocol. Hosts coordinate multiple MCP servers through dedicated clients, one logical client relationship per server. Examples of Hosts include:

- **AI Applications**: Claude Desktop, Visual Studio Code, Claude Code
- **Development Environments**: IDEs and code editors with MCP integration  
- **Custom Applications**: Purpose-built AI agents and tools

**Hosts** are applications that coordinate AI model interactions. They:

- **Orchestrate AI Models**: Execute or interact with LLMs to generate responses and coordinate AI workflows
- **Manage Client Relationships**: Create and manage one MCP client for each MCP
  server the host uses
- **Control User Interface**: Handle conversation flow, user interactions, and response presentation  
- **Enforce Security**: Control permissions, security constraints, and authentication
- **Handle User Consent**: Manage user approval for data sharing and tool execution

### 2. Clients

**Clients** are protocol components created by a host for particular MCP
servers. This is a logical one-to-one relationship, not a requirement for a
persistent network connection. In MCP `2026-07-28`, each request is
self-contained and may be handled by any server instance.

**Clients** are connector components within the host application. They:

- **Protocol Communication**: Send JSON-RPC 2.0 requests such as `tools/call`, `resources/read`, and `prompts/get`; a user's chat message is not itself an MCP request
- **Capability Discovery**: Use `server/discover` to learn a server's supported
  protocol versions, capabilities, and extensions
- **Tool Execution**: Send tool calls authorized by the host and return their results to the host
- **Real-time Updates**: Opt in to supported change notifications with `subscriptions/listen`
- **Response Processing**: Decode protocol results; the host decides what reaches the model and the user interface

### 3. Servers

**Servers** are programs that provide context, tools, and capabilities to MCP clients. They can execute locally (same machine as the Host) or remotely (on external platforms), and are responsible for handling client requests and providing structured responses. Servers expose specific functionality through the standardized Model Context Protocol.

**Servers** are services that provide context and capabilities. They:

- **Feature Registration**: Register and expose available primitives (resources, prompts, tools) to clients
- **Request Processing**: Receive and execute tool calls, resource requests, and prompt requests from clients
- **Context Provision**: Provide contextual information and data to enhance model responses
- **State Management**: Maintain application state with explicit handles passed
  in requests when needed; MCP `2026-07-28` has no protocol-level sessions
- **Real-time Notifications**: Send change notifications only to clients that opted in through `subscriptions/listen`; request-related progress stays on the originating request's response stream

Servers can be developed by anyone to extend model capabilities with specialized functionality, and they support both local and remote deployment scenarios.

### 4. Server primitives

Servers in the Model Context Protocol (MCP) provide three core **primitives** that define the fundamental building blocks for rich interactions between clients, hosts, and language models. These primitives specify the types of contextual information and actions available through the protocol.

MCP servers can expose any combination of the following three core primitives:

#### Resources

**Resources** are data sources that provide contextual information to AI applications. They represent static or dynamic content that can enhance model understanding and decision-making:

- **Contextual Data**: Structured information and context for AI model consumption
- **Knowledge Bases**: Document repositories, articles, manuals, and research papers
- **Local Data Sources**: Files, databases, and local system information  
- **External Data**: API responses, web services, and remote system data
- **Dynamic Content**: Real-time data that updates based on external conditions

Resources are identified by URIs and support discovery through `resources/list` and retrieval through `resources/read` methods:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

These URIs are illustrative identifiers, not requests to access those systems.
Parameterized resources are advertised through `resources/templates/list`.
The host chooses which resource content to include in model context.

#### Prompts

**Prompts** are reusable templates that help structure interactions with language models. They provide standardized interaction patterns and templated workflows:

- **Template-based Interactions**: Pre-structured messages and conversation starters
- **Workflow Templates**: Standardized sequences for common tasks and interactions
- **Few-shot Examples**: Example-based templates for model instruction
- **Host-Selected Instructions**: Templates the host may include in model context, not a way for a server to override the host's system instructions
- **Dynamic Templates**: Parameterized prompts that adapt to specific contexts

Prompts support variable substitution and can be discovered via `prompts/list` and retrieved with `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

This is illustrative template text, not an MCP wire message or a required
interpolation syntax. The server implements argument substitution; the user
typically chooses a prompt through the host.

#### Tools

**Tools** are executable functions that a model can propose using. The host applies policy and consent checks, then its MCP client sends the invocation to the server. Tools represent the "verbs" of the MCP ecosystem:

- **Executable Functions**: Discrete operations that models can invoke with specific parameters
- **External System Integration**: API calls, database queries, file operations, calculations
- **Unique Identity**: Each tool has a distinct name, description, and parameter schema
- **Structured I/O**: Tools accept validated parameters and return structured, typed responses
- **Action Capabilities**: Enable models to perform real-world actions and retrieve live data

Tools are defined with JSON Schema for parameter validation and discovered through `tools/list` and executed via `tools/call`. Tools can also include **icons** as additional metadata for better UI presentation.

**Tool Annotations**: Tools support behavioral annotations (e.g., `readOnlyHint`, `destructiveHint`) that describe intended behavior. These are untrusted hints, not permission grants or proof of safety.

This conceptual tool definition is protocol data, not an SDK registration call:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

The server validates arguments and applies any omitted-argument defaults in its
implementation; a JSON Schema `default` annotation doesn't fill in values.
When adapting MCP tools for a model provider, preserve the complete
`inputSchema`, including `$defs`, references, and composition keywords. Don't
reconstruct it from just `properties` and `required`. If the provider doesn't
support a schema feature, report that limitation rather than silently dropping
constraints. Keep server-side validation even when the host also validates.
See the final [tool schema rules](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Client primitives

In the Model Context Protocol (MCP), **clients** can expose primitives that enable servers to request additional capabilities from the host application. These client-side primitives allow for richer, more interactive server implementations that can access AI model capabilities and user interactions.

### Sampling

> **Deprecated in MCP `2026-07-28`:** Sampling remains available for
> compatibility, but new implementations should integrate directly with an LLM
> provider API. It is eligible for removal in the first specification revision
> released on or after July 28, 2027. See
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Sampling** allows servers to request language model completions from the client's AI application. This primitive enables servers to access LLM capabilities without embedding their own model dependencies:

- **Model-Independent Access**: Servers can request completions without including LLM SDKs or managing model access
- **Request-Scoped AI**: A server can request a completion while handling a supported client request, subject to the host's policy
- **Recursive LLM Interactions**: Supports complex scenarios where servers need AI assistance for processing
- **Dynamic Content Generation**: Allows servers to create contextual responses using the host's model
- **Tool Calling Support**: Servers can include `tools` and `toolChoice` parameters to enable the client's model to invoke tools during sampling

In this revision, compatibility sampling embeds `sampling/createMessage` in
an `InputRequiredResult`; it isn't an independent server-to-client RPC.

### Roots

> **Deprecated in MCP `2026-07-28`:** Roots remain available for
> compatibility, but new implementations should pass directories or files via
> tool parameters, resource URIs, or server configuration. Roots are eligible
> for removal in the first specification revision released on or after July
> 28, 2027. See
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Roots** provide a standardized way for clients to identify filesystem
locations that are relevant to servers:

- **Filesystem Hints**: Identify directories and files relevant to the request
- **Separate Authorization**: Do not grant access or enforce a security boundary
- **Per-request Capability**: Clients advertise Roots support in request metadata
- **URI-Based Identification**: Roots use `file://` URIs to identify accessible directories and files

In MCP `2026-07-28`, a server requests `roots/list` through an
`InputRequiredResult` while processing a supported client request. The client
returns the roots when it retries that original request.

### Elicitation

**Elicitation** enables servers to request additional information or confirmation from users through the client interface:

- **User Input Requests**: Servers can ask for additional information when needed for tool execution
- **Confirmation Dialogs**: Request user approval for sensitive or impactful operations
- **Interactive Workflows**: Enable servers to create step-by-step user interactions
- **Dynamic Parameter Collection**: Gather missing or optional parameters during tool execution

Elicitation uses the `elicitation/create` method inside an
`InputRequiredResult` to collect user input through the client's interface.
The host must advertise the relevant elicitation capability. It can decline
or cancel, and the server must not assume a retry will occur. Form elicitation
must not collect passwords, tokens, or other sensitive credentials.

**URL Mode Elicitation**: Servers can request an out-of-band web interaction.
The host presents the destination for user review; completing that interaction
isn't itself authorization to perform an unrelated tool action. In this
revision the client learns the outcome by retrying the original request, not
through `notifications/elicitation/complete`.

### Logging

> **Deprecated in MCP `2026-07-28`:** Logging remains available for
> compatibility, but new implementations should use `stderr` with stdio and
> OpenTelemetry for structured observability. Logging is eligible for removal
> in the first specification revision released on or after July 28, 2027. See
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Logging** allows servers to send structured log messages to clients for debugging, monitoring, and operational visibility:

- **Debugging Support**: Enable servers to provide detailed execution logs for troubleshooting
- **Operational Monitoring**: Send status updates and performance metrics to clients
- **Error Reporting**: Provide detailed error context and diagnostic information
- **Audit Trails**: Create comprehensive logs of server operations and decisions

Compatibility logging requires `io.modelcontextprotocol/logLevel` in the
originating request's `_meta`; without it, the server must not emit
`notifications/message`. `logging/setLevel` was removed. Never write diagnostic
logs to a stdio server's stdout, which is reserved for protocol messages.

## Information flow in MCP

The Model Context Protocol (MCP) defines a structured flow of information between hosts, clients, servers, and models. Understanding this flow helps clarify how user requests are processed and how external tools and data are integrated into model responses.

- **Host Creates a Client**
  The host creates a protocol client for a server using stdio or Streamable HTTP, the two standard transports. Custom transports require an explicit agreement; WebSocket isn't a standard MCP transport.

- **Version and Capability Discovery**
  The client may call `server/discover` to learn the server's supported versions and capabilities. Every request carries its version and client capabilities in `_meta`; no initialization handshake establishes a session.

- **User Request**  
  The user interacts with the host (e.g., enters a prompt or command). The host coordinates the model conversation; the MCP client doesn't replace the host or call the model on its behalf.

- **Resource or Tool Use**  
  - The client may request additional context or resources from the server (such as files, database entries, or knowledge base articles) to enrich the model's understanding.
  - If the model proposes a tool (e.g., to fetch data or perform a calculation), the host checks permissions and any required approval before its client sends the name and arguments to the server.

- **Server Execution**  
  The server receives the resource or tool request, executes the necessary operations (such as running a function, querying a database, or retrieving a file), and returns the results to the client in a structured format.

- **Response Generation**  
  The client returns the protocol result to the host. The host treats server content as untrusted data and decides what to include in the model interaction.

- **Result Presentation**  
  The host presents the model's response and relevant tool or resource results to the user. MCP doesn't standardize the model-provider API or the host's user interface.

This flow enables MCP to support advanced, interactive, and context-aware AI applications by seamlessly connecting models with external tools and data sources.

## Protocol architecture and layers

MCP consists of two distinct architectural layers that work together to provide a complete communication framework:

### Data layer

The **Data Layer** implements the core MCP protocol using **JSON-RPC 2.0** as its foundation. This layer defines the message structure, semantics, and interaction patterns:

#### Core components

- **JSON-RPC 2.0 Protocol**: All communication uses standardized JSON-RPC 2.0 message format for method calls, responses, and notifications
- **Versioning and Discovery**: Declares protocol version and client capabilities per request; `server/discover` exposes server support
- **Server Primitives**: Enables servers to provide core functionality through tools, resources, and prompts
- **Client Input**: Uses MRTR for user elicitation (asking for additional input); Sampling and Roots remain deprecated compatibility features
- **Notifications**: Separates opt-in change subscriptions from request-related progress

#### Key features

- **Protocol Version Negotiation**: Uses date-based versioning (YYYY-MM-DD) to ensure compatibility
- **Capability Discovery**: Clients can discover server capabilities and declare their own in each request
- **Explicit Application State**: State is addressed through ordinary arguments such as a server-minted basket handle, not hidden protocol sessions; a handle never replaces authorization

### Transport layer

The **Transport Layer** manages communication channels, message framing, and authentication between MCP participants:

#### Supported transport mechanisms

1. **STDIO Transport**:
   - Uses newline-delimited JSON-RPC on standard input/output for direct process communication
   - Suitable for local processes on the same machine without an HTTP listener
   - Commonly used for local MCP server implementations

2. **Streamable HTTP Transport**:
   - Uses HTTP POST for client-to-server messages  
   - Returns either JSON or a request-scoped Server-Sent Events (SSE) response, a stream of events over HTTP; HTTP clients must support both
   - Enables remote server communication across networks
   - Uses MCP's OAuth authorization specification for protected remote servers
   - Has no standalone GET event stream; opted-in changes use a POST `subscriptions/listen` response stream

#### Transport abstraction

The transport layer abstracts communication details from the data layer, enabling the same JSON-RPC 2.0 message format across all transport mechanisms. This abstraction allows applications to switch between local and remote servers seamlessly.

### Security considerations

MCP implementations must adhere to several critical security principles to ensure safe, trustworthy, and secure interactions across all protocol operations:

- **User Consent and Control**: Users must provide explicit consent before any data is accessed or operations are performed. They should have clear control over what data is shared and which actions are authorized, supported by intuitive user interfaces for reviewing and approving activities.

- **Data Privacy**: User data should only be exposed with explicit consent and must be protected by appropriate access controls. MCP implementations must safeguard against unauthorized data transmission and ensure that privacy is maintained throughout all interactions.

- **Tool Safety**: Make available tools and their invocations visible, keep users able to deny them, and confirm sensitive or consequential operations. MCP doesn't mandate a separate confirmation dialog for every call. Server-side authorization remains required even if a host approved the call.

These are implementation responsibilities, not guarantees supplied merely by
using MCP. For HTTP, validate `Origin`, bind local development listeners to
loopback, and authenticate protected requests. See the
[transport security requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Code examples: key components

These complete stdio servers expose an `add` tool. Arithmetic keeps the example
deterministic: no weather API, credentials, or model-provider account is needed.
Each SDK handles framing, discovery, per-request metadata, and result envelopes.
Use a client configured for MCP `2026-07-28`, not an `initialize`-only client.
These are reference implementations, not prerequisites for the conceptual
exercise. For a guided setup, run the
[first server lesson](../03-GettingStarted/01-first-server/README.md) instead;
it supplies the environment and testing workflow.

### .NET: attributes and dependency injection

With .NET SDK 10, create a console project and add the pinned packages:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Replace `Program.cs` with:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Build with `dotnet build`. Configure your MCP client to launch `dotnet` with
the compiled `ConceptsServer.dll` path as its argument. Use the compiled DLL
rather than `dotnet run` so build output cannot corrupt stdout.
Attributes describe the tool; the .NET generic host registers it and owns
server-process shutdown. This .NET hosting abstraction isn't the AI host
described earlier in the lesson.
The explicit protocol version rejects legacy initialization.

Sources: [C# SDK v2.4.0 quickstart](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
and [protocol version option](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: modern server features

The Java SDK separates the modern protocol into
`io.modelcontextprotocol.modern`. A tool feature supplies both a list operation
and a name lookup; the transport serves the protocol without an initialization
handshake.

With JDK 25 and Maven, create an empty project directory and place this
`pom.xml` in it:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Create the `src/main/java` directories inside the project, then save this as
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Build the class and copy its runtime dependencies:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configure your client to launch `java` with arguments `-cp`,
`target/classes;target/dependency/*`, and `AddServer`, using the project
directory as its working directory. On Linux and macOS, use `:` instead of
`;` as the classpath separator. The feature validates arguments before the
handler runs. Keep the process alive with `start().block()` until stdin closes.

For a framework-based Java project and build instructions, use the
[first-server Java solution](../03-GettingStarted/01-first-server/solution/java/README.md).
Sources: [modern stdio server fixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
and [validated tool feature](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: type hints and decorators

Use Python 3.13.17 and the official `mcp` package, not the separate
third-party `fastmcp` package:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Run the installation command with a recent pip that supports `--python`, or
activate `.venv` and run `python -m pip install "mcp==2.3.0"`.
Save this as `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Configure your client to launch the virtual environment's Python interpreter
with the absolute `server.py` path. Type hints produce the argument schema;
the decorator registers the function. This server supports modern requests;
the SDK also supports legacy clients, so configure your client explicitly for
`2026-07-28` when checking this lesson.

Source: [Python SDK v2.3.0 minimal server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
and [server implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schemas and a server factory

Use Node.js 26.14.0. In an empty directory, install the modular server
package and Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Save this as `server.mjs` (the `.mjs` extension enables ES modules):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configure your client to launch `node` with the absolute `server.mjs` path.
`registerTool` associates a validated schema with its implementation.
`serveStdio` selects modern serving behavior; directly connecting a server to
`StdioServerTransport` is the legacy path in this SDK, even if a version is
configured. `legacy: "reject"` prevents accidental fallback.

Sources: [TypeScript SDK v2.4.0 registration examples](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
and [modern stdio entry point](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Try the same operation across languages

If you've already configured a modern client, send `server/discover`, then `tools/list`, and call `add`
with `{"a": 2, "b": 3}`. The result should represent `5`. The SDKs may wrap a
primitive result differently, so inspect `content` and, when present,
`structuredContent` rather than assuming every SDK returns identical text.
Also send a nonnumeric argument and confirm it fails instead of producing a
successful sum. Inspect discovery's supported versions and the actual request
metadata: a running process alone doesn't prove which protocol it serves.

All four inline servers use stdio and wait for client input; running one in
an ordinary terminal doesn't print a chat response. Keep stdout exclusively
for MCP messages and use stderr for diagnostics. If the client can't start the
server, check the executable and absolute script or DLL path, its working
directory, and the installed SDK version. If discovery fails, check that the
client uses `2026-07-28` rather than the older initialization handshake.
Inspect the server's stderr rather than assuming a running process is
responding. For a guided client, see the
[client lesson](../03-GettingStarted/02-client/README.md).

## Security and authorization

MCP includes several built-in concepts and mechanisms for managing security and authorization throughout the protocol:

1. **Tool Permission Control**:  
  Clients can specify which tools a model may use for each request or workflow.
  This reduces accidental exposure to the model, but isn't server-side access
  control. The server must independently authorize the caller on each request.

2. **Authentication**:  
  Protected remote servers follow the MCP OAuth authorization specification.
  Validate bearer tokens for the intended resource, and distinguish
  authentication (who is calling) from authorization (what they may do).

3. **Validation**:  
  Each tool defines expected types and constraints, and the server must validate
  arguments before execution. Schema validation alone doesn't prevent injection:
  use parameterized database queries, safe subprocess APIs, and explicit path
  boundaries in the implementation.

4. **Rate Limiting**:  
  To prevent abuse and ensure fair usage of server resources, MCP servers can
  implement rate limiting for tool calls and resource access. Rate limits can
  be applied per user, credential, operation, or globally.

By combining these mechanisms, MCP provides a secure foundation for integrating language models with external tools and data sources, while giving users and developers fine-grained control over access and usage.

## Protocol messages and communication flow

MCP communication uses structured **JSON-RPC 2.0** messages to facilitate clear and reliable interactions between hosts, clients, and servers. The protocol defines specific message patterns for different types of operations:

### Core message types

#### Request metadata and discovery

- **Per-request metadata**: Every `2026-07-28` request is self-contained.
  Protocol version and client capabilities in `_meta` are required. Client
  identity (`clientInfo`) is a SHOULD: this course's samples send it as a
  convention and accept requests without it. All three are self-declared
  client assertions, not authentication; never authorize a request based on
  them. The `identity-is-optional` step in the
  [3.17 wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  tests this.
- **`server/discover` Request**: Retrieves supported protocol versions, server
  identity, capabilities, and extensions when the client needs them.
- **Streamable HTTP headers**: HTTP requests include `MCP-Protocol-Version` and
  `Mcp-Method`; `tools/call`, `resources/read`, and `prompts/get` also include
  `Mcp-Name`, matching the body's `name` or resource `uri`. The protocol header
  must match the body's version metadata.

The `initialize`/`notifications/initialized` handshake and protocol-level session IDs belong
to earlier protocol revisions and are not part of MCP `2026-07-28`.

#### Discovery messages

- **`tools/list` Request**: Discovers available tools from the server
- **`resources/list` Request**: Lists available resources (data sources)
- **`prompts/list` Request**: Retrieves available prompt templates

#### Execution messages

- **`tools/call` Request**: Executes a specific tool with provided parameters
- **`resources/read` Request**: Retrieves content from a specific resource
- **`prompts/get` Request**: Fetches a prompt template with optional parameters

#### Client-side input requests

- **`elicitation/create`**: Server requests user input through the client
  interface while processing a client request.
- **`sampling/createMessage`**: Deprecated server request for an LLM completion.
- **`roots/list`**: Deprecated server request for client filesystem roots.

Under `2026-07-28`, server-to-client input requests use the multi-round-trip
`InputRequiredResult` pattern rather than relying on a persistent session.

#### Notification messages

Change notifications require a supported `subscriptions/listen` request with
the corresponding opt-in filter and an acknowledgment. They aren't broadcast
to every connected client:

- **`notifications/tools/list_changed`**: Server notifies client of tool changes
- **`notifications/resources/list_changed`**: Server notifies client of resource changes  
- **`notifications/prompts/list_changed`**: Server notifies client of prompt changes

Request-scoped `notifications/progress` requires a progress token from the
client and remains associated with its originating request, not the
change-subscription stream. Completed cacheable discovery, list, and
resource-read results require `ttlMs` and `cacheScope`; use the advertised
freshness and isolate private caches by authorization context, not merely by
user. Don't cache MRTR interim results or results of retries carrying
`inputResponses` or `requestState`. See
[subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
and [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Message structure

All MCP messages follow JSON-RPC 2.0 format with:

- **Request Messages**: Include `id` and `method`; modern MCP requests also require `params._meta`, even though base JSON-RPC makes `params` optional
- **Response Messages**: Include `id` and either `result` or `error`  
- **Notification Messages**: Include `method` and optional `params` (no `id` or response expected)

Successful result objects also require `resultType`: `"complete"` for a final
result, or `"input_required"` for an MRTR interim result. Treat a missing
`resultType` as `"complete"` only from a server on an earlier protocol
revision; a 2026-07-28 server MUST send it. A client MUST consider a
`resultType` value it doesn't recognize invalid. Protocol errors
use a JSON-RPC `error`; a tool execution failure can instead be a completed
tool result with `isError: true`. Don't treat either as successful output.

This structured communication ensures reliable, traceable, and extensible interactions supporting advanced scenarios like real-time updates, tool chaining, and robust error handling.

### Tasks extension

In MCP `2026-07-28`, Tasks is an official extension rather than an experimental
core feature. It uses a redesigned `tasks/get`, `tasks/update`, and
`tasks/cancel` lifecycle; `tasks/list` was removed. The experimental
`2025-11-25` Tasks API is not backward compatible with this extension. See
[What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Tasks** provide durable execution wrappers for deferred result retrieval and
status tracking:

- **Long-Running Operations**: Track expensive computations, workflow automation, and batch processing
- **Deferred Results**: Poll for task status and retrieve results when operations complete
- **Status Tracking**: Monitor task progress through defined lifecycle states
- **Multi-Step Operations**: Support complex workflows that span multiple interactions

Tasks wrap standard MCP requests to enable asynchronous execution patterns for operations that cannot complete immediately.

## Key takeaways

- **Architecture**: MCP uses a client-server architecture where hosts manage multiple client connections to servers
- **Participants**: The ecosystem includes hosts (AI applications), clients (protocol connectors), and servers (capability providers)
- **Transport Mechanisms**: Communication supports stdio (local) and Streamable
  HTTP (remote); `2026-07-28` removes the standalone GET event stream
- **Core Primitives**: Servers expose tools (executable functions), resources (data sources), and prompts (templates)
- **Client Primitives**: Elicitation supports user input, while Sampling and
  Roots are retained only as deprecated compatibility features
- **Extensions**: The official Tasks extension provides durable execution
  wrappers for long-running operations
- **Protocol Foundation**: Built on JSON-RPC 2.0 with date-based versioning
  (current: `2026-07-28`)
- **Real-time Capabilities**: Supports opt-in change subscriptions and request-scoped progress notifications
- **Security First**: Explicit user consent, data privacy protection, and secure transport are core requirements

## Exercise

Practice without installing anything:

1. A user asks an assistant to add 2 and 3. Identify the host, client, server,
   tool, input, and result in this scenario.
2. Name one action the host should take before a consequential tool call.
3. Design a tool useful in your domain. Write its name, input parameters,
   expected output, and a situation in which a model might suggest it.

**Check your work:** The assistant application is the host, its MCP component
is the client, and the calculator program is the server. Its `add` tool
receives `2` and `3` and returns `5`. The host should show the action and ask
for confirmation when it is sensitive or consequential; the server must
still authorize the request. Your own tool's answer will vary.

---

## What's next

Continue to [the 2026-07-28 revision](./mcp-2026-07-28.md) to understand
the current request model and recognize older examples. Then build a
[first server](../03-GettingStarted/01-first-server/README.md). The
[security lesson](../02-Security/README.md) follows the introductory hands-on
sequence.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->