# MCP core concepts: hosts, clients, and servers

**Previous:** [Introduction to MCP](../00-Introduction/README.md) ·
**Next:** [The 2026-07-28 revision](./mcp-2026-07-28.md)

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP Core Concepts](../../../translated_images/pcm/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Select di image wey dey above to watch di optional lesson video. E fit show
one old protocol revision; use dis lesson for di current request model.

Di [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
dey provide standard way wey applications fit use take connect to external tools and
data. Big language model (LLM) fit suggest make dem use tool, but di
application na im go decide whether to send di request and wetin to share.

**Wetin you suppose know before:** Read di [introduction](../00-Introduction/README.md). You no need
programming environment, account, or any experience with MCP before you do di
conceptual exercise.

**Time wey e go take:** 20–40 minutes, no include setup and downloads. Read di
architecture, server primitives, information flow, and key takeaways, then
do di exercise. Di protocol details and code wey depend on language na
optional reference material; come back to dem after di first server lesson.

## Terms wey you need know

- **Protocol:** rules wey everybody agree on to exchange messages.
- **Host:** di application wey you dey use. Its **client** dey send MCP messages to one
  **server**, program wey dey provide capabilities.
- **Transport:** how messages dey travel. Standard input/output (stdio) dey connect
  local processes; Streamable HTTP dey send messages through HTTP.
- **JSON-RPC:** format for requests and responses wey dem write for JSON. One
  **schema** dey describe di shape and rules wey data like tool inputs suppose follow.
- **Capability:** feature wey di system dey support. **Discovery** dey allow client know wetin one
  server dey support; one **URI** na identifier for one resource.
- **Multi-round-trip request (MRTR):** na request wey di server dey return one
  input-needed result, and di client fit try again with di input wey dem request.

## Main learning objectives

By di time you finish dis lesson, you go fit:

- Understand MCP client-server architecture.
- Identify di roles and responsibilities of Hosts, Clients, and Servers.
- Analyze di main features wey make MCP flexible integration layer.
- Learn how information dey flow inside MCP ecosystem.
- Describe safe tool request and check wetin you understand with example.

## MCP architecture: make we look am well

MCP ecosystem dey use client-server model. Dis modular structure dey allow AI applications interact with tools, databases, APIs, and contextual resources well. Make we break down dis architecture into di main parts wey make am up.

For di center of am, MCP dey follow client-server architecture wey host application fit connect to many servers:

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

- **MCP Hosts**: Programs like VSCode, Claude Desktop, IDEs, or AI tools wey wan access data through MCP
- **MCP Clients**: Protocol components wey dey maintain one logical relationship
  with one server; MCP `2026-07-28` requests no depend on one persistent
  connection or session
- **MCP Servers**: Small programs wey each dey show specific capabilities through di standardized Model Context Protocol
- **Local Data Sources**: Files, databases, and services for your computer wey MCP servers fit access safely
- **Remote Services**: External systems wey dey available for internet, wey MCP servers fit connect to through APIs.

MCP specification na standard wey dey change as time dey go, and e dey use date-based versioning
(YYYY-MM-DD format). Di current stable protocol version na **2026-07-28**
(checked December 3, 2026). See di
[2026-07-28 protocol specification](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Current release:** MCP `2026-07-28` dey make di protocol stateless for di
> transport layer by removing di `initialize` handshake and protocol-level
> session IDs. E still dey make Extensions framework official and mark Roots, Sampling, and Logging as old, in favour of newer patterns. See
> Roots, Sampling, and Logging as old, in favour of newer patterns. See
> [Wetin Change for MCP: Di 2026-07-28 Specification](./mcp-2026-07-28.md)
> to see explanation and migration guidance. Di optional code examples wey dey below
> target `2026-07-28`; di release lesson dey label di historical comparison.

### 1. Hosts

For Model Context Protocol (MCP), **Hosts** na AI applications wey be di main place wey users dey interact with di protocol. Hosts dey coordinate many MCP servers through separate clients, with one logical client relationship for each server. Examples of Hosts na:

- **AI Applications**: Claude Desktop, Visual Studio Code, Claude Code
- **Development Environments**: IDEs and code editors wey get MCP integration  
- **Custom Applications**: AI agents and tools wey dem build for particular purpose

**Hosts** na applications wey dey coordinate how AI models dey interact. Dem:

- **Orchestrate AI Models**: dey run or interact with LLMs to generate responses and coordinate AI workflows
- **Manage Client Relationships**: Create and manage one MCP client for every MCP
  server wey di host dey use
- **Control User Interface**: Handle conversation flow, how users dey interact, and how responses dey show  
- **Enforce Security**: Control permissions, security rules, and authentication
- **Handle User Consent**: Manage user approval for sharing data and running tools

### 2. Clients

**Clients** na protocol components wey host dey create for specific MCP
servers. Na logical one-to-one relationship, no be rule say e must get
persistent network connection. For MCP `2026-07-28`, each request dey
stand by itself, and any server instance fit handle am.

**Clients** na connector components wey dey inside host application. Dem:

- **Protocol Communication**: Send JSON-RPC 2.0 requests like `tools/call`, `resources/read`, and `prompts/get`; user chat message no be MCP request by itself
- **Capability Discovery**: Use `server/discover` to find out wetin server dey support for
  protocol versions, capabilities, and extensions
- **Tool Execution**: Send tool calls wey host don authorize and return di results to di host
- **Real-time Updates**: Choose to receive change notifications wey di system dey support with `subscriptions/listen`
- **Response Processing**: Decode protocol results; na host go decide wetin go reach di model and user interface

### 3. Servers

**Servers** na programs wey dey provide context, tools, and capabilities to MCP clients. Dem fit run locally (for same machine as di Host) or remotely (for external platforms), and dem get responsibility to handle client requests and provide responses wey get structure. Servers dey show specific functionality through di standardized Model Context Protocol.

**Servers** na services wey dey provide context and capabilities. Dem:

- **Feature Registration**: Register and show available primitives (resources, prompts, tools) to clients
- **Request Processing**: Receive and run tool calls, resource requests, and prompt requests from clients
- **Context Provision**: Provide contextual information and data to improve model responses
- **State Management**: Maintain application state with clear handles wey dem pass
  for requests when e dey needed; MCP `2026-07-28` no get protocol-level sessions
- **Real-time Notifications**: Send change notifications only to clients wey don choose to receive am through `subscriptions/listen`; progress wey relate to request dey stay for response stream of di request wey start am

Anybody fit develop servers to add special functionality to model capabilities, and dem fit deploy am locally or remotely.

### 4. Server primitives

Servers for Model Context Protocol (MCP) dey provide three main **primitives** wey define di basic building blocks for rich interactions between clients, hosts, and language models. These primitives dey specify di types of contextual information and actions wey protocol fit provide.

MCP servers fit show any combination of these three main primitives:

#### Resources

**Resources** na data sources wey dey provide contextual information to AI applications. Dem represent static or dynamic content wey fit improve how AI dey understand and make decisions:

- **Contextual Data**: Information and context wey get structure for AI model to use
- **Knowledge Bases**: Document collections, articles, manuals, and research papers
- **Local Data Sources**: Files, databases, and local system information  
- **External Data**: API responses, web services, and data from remote systems
- **Dynamic Content**: Real-time data wey dey update based on external conditions

Dem dey identify Resources with URIs, and you fit find dem through `resources/list` and retrieve dem through `resources/read` methods:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

These URIs na example identifiers, dem no be requests to access those systems.
Dem dey advertise parameterized resources through `resources/templates/list`.
Na host go choose which resource content to include for model context.

#### Prompts

**Prompts** na templates wey you fit reuse to help arrange interactions with language models. Dem dey provide standard interaction patterns and template-based workflows:

- **Template-based Interactions**: Messages and conversation starters wey dem don arrange before
- **Workflow Templates**: Standard steps for common tasks and interactions
- **Few-shot Examples**: Templates wey use examples to instruct model
- **Host-Selected Instructions**: Templates wey host fit include for model context; dem no be way for server to change host system instructions
- **Dynamic Templates**: Parameterized prompts wey dey adjust to specific situations

Prompts dey support variable substitution, and you fit discover dem through `prompts/list` and retrieve dem with `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Dis na example template text, e no be MCP wire message or required
interpolation syntax. Na server dey implement argument substitution; di user
normally dey choose prompt through di host.

#### Tools

**Tools** na functions wey model fit suggest to run. Host dey check policy and consent, then its MCP client dey send di call to server. Tools represent di “verbs” for MCP ecosystem:

- **Executable Functions**: Separate operations wey models fit call with specific parameters
- **External System Integration**: API calls, database queries, file operations, calculations
- **Unique Identity**: Each tool get different name, description, and parameter schema
- **Structured I/O**: Tools dey accept parameters wey don pass validation and return responses wey get structure and type
- **Action Capabilities**: Dem dey allow models to do real-world actions and retrieve live data

Dem dey define Tools with JSON Schema for parameter validation and discover dem through `tools/list` and run dem through `tools/call`. Tools fit still include **icons** as extra metadata to make di UI display better.

**Tool Annotations**: Tools dey support annotations about how dem behave (for example, `readOnlyHint`, `destructiveHint`) wey dey describe how dem intend make di tool behave. These na hints wey no dey trusted; dem no be permission or proof say e safe.

Dis tool definition na conceptual protocol data, e no be SDK registration call:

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

Di server dey validate arguments and use default values for any argument wey dem leave out inside its
implementation; one JSON Schema `default` annotation no dey fill in values.
When you dey adapt MCP tools for model provider, keep di complete
`inputSchema`, including `$defs`, references, and composition keywords. No
rebuild am using only `properties` and `required`. If di provider no
support one schema feature, report di limitation instead of quietly removing
constraints. Keep validation for server side even when host dey validate too.
See di final [tool schema rules](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Client primitives

For Model Context Protocol (MCP), **clients** fit show primitives wey dey allow servers request extra capabilities from host application. These client-side primitives dey allow richer server implementations wey fit access AI model capabilities and user interactions.

### Sampling

> **Dem don deprecate am for MCP `2026-07-28`:** Sampling still dey available for
> compatibility, but new implementations suppose connect direct to LLM
> provider API. Dem fit remove am for first specification revision wey dem
> release on or after July 28, 2027. See
> [Wetin Change for MCP: Di 2026-07-28 Specification](./mcp-2026-07-28.md).

**Sampling** dey allow servers request language model completions from di client's AI application. Dis primitive dey allow servers use LLM capabilities without adding their own model dependencies:

- **Model-Independent Access**: Servers fit request completions without adding LLM SDKs or managing model access
- **Request-Scoped AI**: Server fit request completion while e dey handle client request wey di system support, according to host policy
- **Recursive LLM Interactions**: E dey support complex situations wey servers need AI help to process something
- **Dynamic Content Generation**: E dey allow servers create contextual responses with host model
- **Tool Calling Support**: Servers fit include `tools` and `toolChoice` parameters to allow client's model call tools during sampling

For dis revision, compatibility sampling dey put `sampling/createMessage` inside
one `InputRequiredResult`; e no be separate server-to-client RPC.

### Roots

> **Dem don deprecate am for MCP `2026-07-28`:** Roots still dey available for
> compatibility, but new implementations suppose pass directories or files through
> tool parameters, resource URIs, or server configuration. Dem fit remove Roots
> for di first specification revision wey dem release on or after July
> 28, 2027. See
> [Wetin Don Change for MCP: Di 2026-07-28 Specification](./mcp-2026-07-28.md).

**Roots** dey give clients standard way to identify filesystem
locations wey matter to servers:

- **Filesystem Hints**: Dem identify directories and files wey matter to di request
- **Separate Authorization**: No grant access or enforce security boundary
- **Per-request Capability**: Clients dey advertise say dem support Roots inside request metadata
- **URI-Based Identification**: Roots dey use `file://` URIs to identify directories and files wey dem fit access

For MCP `2026-07-28`, server dey request `roots/list` through
`InputRequiredResult` while e dey process client request wey e support. Di client
go return di roots when e retry di original request.

### Elicitation

**Elicitation** dey allow servers request extra information or confirmation from users through di client interface:

- **User Input Requests**: Servers fit ask for extra information when dem need am to run tool
- **Confirmation Dialogs**: Ask user to approve sensitive or important operations
- **Interactive Workflows**: Allow servers create step-by-step interactions with users
- **Dynamic Parameter Collection**: Gather parameters wey no dey or optional while dem dey run tool

Elicitation dey use di `elicitation/create` method inside
`InputRequiredResult` to collect user input through di client's interface.
Di host must advertise di relevant elicitation capability. E fit decline
or cancel, and di server no suppose assume say dem go retry. Form elicitation
must not collect passwords, tokens, or other sensitive credentials.

**URL Mode Elicitation**: Servers fit request web interaction wey happen out-of-band.
Di host go show di destination make user review am; to complete di interaction
no mean say dem don authorize an unrelated tool action. For dis
revision, di client go learn di outcome by retrying di original request, no be
through `notifications/elicitation/complete`.

### Logging

> **Dem don deprecate am for MCP `2026-07-28`:** Logging still dey available for
> compatibility, but new implementations suppose use `stderr` with stdio and
> OpenTelemetry for structured observability. Dem fit remove Logging
> for di first specification revision wey dem release on or after July 28, 2027. See
> [Wetin Don Change for MCP: Di 2026-07-28 Specification](./mcp-2026-07-28.md).

**Logging** dey allow servers send structured log messages to clients for debugging, monitoring, and operational visibility:

- **Debugging Support**: Make servers fit provide detailed execution logs to troubleshoot problems
- **Operational Monitoring**: Send status updates and performance metrics to clients
- **Error Reporting**: Provide detailed error context and diagnostic information
- **Audit Trails**: Create complete logs of server operations and decisions

Compatibility logging need `io.modelcontextprotocol/logLevel` inside di
request wey start am `_meta`; without am, di server must not send
`notifications/message`. `logging/setLevel` dem don remove. No ever write diagnostic
logs to stdout of stdio server, because na protocol messages dey use am.

## Information flow for MCP

Di Model Context Protocol (MCP) dey define how information flow in structured way between hosts, clients, servers, and models. If you understand dis flow, e go clear how dem dey process user requests and how dem dey add external tools and data to model responses.

- **Host Dey Create Client**
  Di host dey create protocol client for server using stdio or Streamable HTTP, di two standard transports. Custom transports need clear agreement; WebSocket no be standard MCP transport.

- **Version and Capability Discovery**
  Di client fit call `server/discover` to find out di versions and capabilities wey di server support. Every request carry its version and client capabilities inside `_meta`; no initialization handshake dey establish session.

- **User Request**  
  Di user dey interact with di host (for example, e enter prompt or command). Di host dey coordinate di model conversation; MCP client no dey replace di host or call di model on im behalf.

- **Resource or Tool Use**  
  - Di client fit request extra context or resources from di server (like files, database entries, or knowledge base articles) to make di model understand better.
  - If di model propose tool (for example, to fetch data or do calculation), di host dey check permissions and any approval wey dem need before im client send di name and arguments to di server.

- **Server Execution**  
  Di server dey receive di resource or tool request, do di necessary operations (like run function, query database, or retrieve file), then e dey return di results to di client in structured format.

- **Response Generation**  
  Di client dey return di protocol result to di host. Di host dey treat server content as data wey no be trusted and decide wetin to include for di model interaction.

- **Result Presentation**  
  Di host dey show di model response and relevant tool or resource results to di user. MCP no dey standardize di model-provider API or di host user interface.

Dis flow dey allow MCP support advanced, interactive, and context-aware AI applications by connecting models smoothly with external tools and data sources.

## Protocol architecture and layers

MCP get two different architecture layers wey dey work together to provide complete communication framework:

### Data layer

Di **Data Layer** dey implement di core MCP protocol using **JSON-RPC 2.0** as di foundation. Dis layer dey define message structure, meaning, and interaction patterns:

#### Core components

- **JSON-RPC 2.0 Protocol**: All communication dey use standard JSON-RPC 2.0 message format for method calls, responses, and notifications
- **Versioning and Discovery**: E dey state protocol version and client capabilities for each request; `server/discover` e dey show wetin server support
- **Server Primitives**: E dey allow servers provide core functionality through tools, resources, and prompts
- **Client Input**: E dey use MRTR for user elicitation (to ask for extra input); Sampling and Roots still dey as deprecated compatibility features
- **Notifications**: E dey separate subscriptions for changes wey person opt into from progress wey relate to requests

#### Key features

- **Protocol Version Negotiation**: E dey use date-based versioning (YYYY-MM-DD) to make sure say dem fit work together
- **Capability Discovery**: Clients fit discover server capabilities and state their own for each request
- **Explicit Application State**: Dem dey address state through normal arguments like basket handle wey server mint, no be hidden protocol sessions; handle no ever replace authorization

### Transport layer

Di **Transport Layer** dey manage communication channels, message framing, and authentication between MCP participants:

#### Transport mechanisms wey dem support

1. **STDIO Transport**:
   - E dey use JSON-RPC wey newline separate, through standard input/and output for direct process communication
   - E suit local processes wey dey on one machine without HTTP listener
   - Dem dey commonly use am for local MCP server implementations

2. **Streamable HTTP Transport**:
   - E dey use HTTP POST for messages from client to server  
   - E dey return either JSON or request-scoped Server-Sent Events (SSE) response, wey be stream of events over HTTP; HTTP clients must support both
   - E dey allow remote server communication across networks
   - E dey use MCP OAuth authorization specification for protected remote servers
   - E no get standalone GET event stream; changes wey person opt into dey use POST `subscriptions/listen` response stream

#### Transport abstraction

Di transport layer dey hide communication details from di data layer, so di same JSON-RPC 2.0 message format fit work across all transport mechanisms. Dis abstraction dey allow applications switch between local and remote servers easily.

### Security considerations

MCP implementations must follow some important security principles to make sure interactions across all protocol operations safe, trustworthy, and secure:

- **User Consent and Control**: Users must clearly agree before dem access any data or perform any operation. Dem suppose get clear control over wetin dem share and which actions dem authorize, with easy-to-use interfaces to review and approve activities.

- **Data Privacy**: Dem suppose only expose user data with clear consent and protect am with appropriate access controls. MCP implementations must protect against unauthorized data transmission and make sure say privacy dey maintained throughout all interactions.

- **Tool Safety**: Make available tools and how dem dey use am visible, make users fit deny dem, and confirm sensitive or important operations. MCP no dey require separate confirmation dialog for every call. Server-side authorization still dey required even if host approve di call.

Na implementation responsibilities be dis, no be guarantees wey MCP dey provide just by
using MCP. For HTTP, validate `Origin`, bind local development listeners to
loopback, and authenticate protected requests. See di
[transport security requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Code examples: key components

Dis complete stdio servers dey expose `add` tool. Di arithmetic dey keep di example
deterministic: no need for weather API, credentials, or model-provider account.
Each SDK dey handle framing, discovery, per-request metadata, and result envelopes.
Use client wey dem configure for MCP `2026-07-28`, no be `initialize`-only client.
Na reference implementations be dis, no be requirement for di conceptual
exercise. If you want guided setup, run di
[first server lesson](../03-GettingStarted/01-first-server/README.md) instead;
e provide di environment and testing workflow.

### .NET: attributes and dependency injection

With .NET SDK 10, create console project and add di pinned packages:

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
di compiled `ConceptsServer.dll` path as its argument. Use di compiled DLL
instead of `dotnet run` so build output no fit spoil stdout.
Attributes dey describe di tool; di .NET generic host dey register am and manage
server-process shutdown. Dis .NET hosting abstraction no be di AI host
wey dem describe earlier for di lesson.
Di explicit protocol version dey reject legacy initialization.

Sources: [C# SDK v2.4.0 quickstart](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
and [protocol version option](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: modern server features

Di Java SDK dey separate di modern protocol into
`io.modelcontextprotocol.modern`. A tool feature dey provide both list operation
and name lookup; di transport dey serve di protocol without initialization
handshake.

With JDK 25 and Maven, create empty project directory and put dis
`pom.xml` inside am:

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

Create di `src/main/java` directories inside di project, then save dis as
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

Build di class and copy its runtime dependencies:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configure your client to launch `java` with arguments `-cp`,
`target/classes;target/dependency/*`, and `AddServer`, using di project
directory as its working directory. For Linux and macOS, use `:` instead of
`;` as di classpath separator. Di feature dey validate arguments before di
handler run. Keep di process alive with `start().block()` until stdin close.

For Java project wey use framework and build instructions, use di
[first-server Java solution](../03-GettingStarted/01-first-server/solution/java/README.md).
Sources: [modern stdio server fixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
and [validated tool feature](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: type hints and decorators

Use Python 3.13.17 and di official `mcp` package, no be di separate
third-party `fastmcp` package:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Run di installation command with recent pip wey support `--python`, or
activate `.venv` and run `python -m pip install "mcp==2.3.0"`.
Save dis as `server.py`:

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

Configure your client to launch di Python interpreter for di virtual environment
with di absolute `server.py` path. Type hints dey produce di argument schema;
di decorator dey register di function. Dis server dey support modern requests;
di SDK still dey support legacy clients, so configure your client clearly for
`2026-07-28` when you dey check dis lesson.

Source: [Python SDK v2.3.0 minimal server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
and [server implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schemas and a server factory

Use Node.js 26.14.0. For empty directory, install di modular server
package and Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Save dis as `server.mjs` (di `.mjs` extension dey enable ES modules):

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

Configure your client to launch `node` with di absolute `server.mjs` path.
`registerTool` dey join validated schema with its implementation.
`serveStdio` dey select modern serving behavior; to directly connect server to
`StdioServerTransport` na di legacy path for dis SDK, even if dem
configure am. `legacy: "reject"` dey prevent fallback by mistake.

Sources: [Examples wey show how to register TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
and [modern stdio entry point](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Try the same operation for different languages

If you don already configure modern client, send `server/discover`, den `tools/list`, and call `add`
wit `{"a": 2, "b": 3}`. The result suppose represent `5`. The SDKs fit wrap
primitive result for different ways, so check `content` and, if e dey,
`structuredContent` instead of assuming say every SDK go return the same text.
Also send argument wey no be number and confirm say e fail instead of producing
sum wey succeed. Check the versions wey discovery support and the real request
metadata: process wey dey run by itself no prove which protocol e dey serve.

All four inline servers use stdio and dey wait for client input; if you run one for
ordinary terminal, e no go print chat response. Keep stdout only for MCP messages
and use stderr for diagnostics. If client no fit start the
server, check the executable and absolute script or DLL path, the working
directory, and the SDK version wey dem install. If discovery fail, check say the
client dey use `2026-07-28` instead of the older initialization handshake.
Check the server stderr instead of assuming say process wey dey run dey
respond. To use guided client, see the
[client lesson](../03-GettingStarted/02-client/README.md).

## Security and authorization

MCP get some built-in concepts and mechanisms to manage security and authorization for the whole protocol:

1. **Control Tool Permission**:  
  Clients fit specify which tools model fit use for each request or workflow.
  This dey reduce accidental exposure to the model, but e no be server-side access
  control. The server must authorize the caller separately for every request.

2. **Authentication**:  
  Protected remote servers dey follow the MCP OAuth authorization specification.
  Validate bearer tokens for the correct resource, and separate
  authentication (who dey call) from authorization (wetin dem fit do).

3. **Validation**:  
  Each tool define the types and limits wey e expect, and the server must validate
  arguments before e run dem. Schema validation by itself no prevent injection:
  use parameterized database queries, safe subprocess APIs, and clear path
  boundaries for the implementation.

4. **Rate Limiting**:  
  To prevent abuse and make sure say people use server resources fairly, MCP servers fit
  set rate limits for tool calls and resource access. Rate limits fit apply per
  user, credential, operation, or for everybody.

When dem combine these mechanisms, MCP provide secure foundation to connect language models with external tools and data sources, while e give users and developers fine-grained control over access and usage.

## Protocol messages and communication flow

MCP communication dey use structured **JSON-RPC 2.0** messages to make interaction between hosts, clients, and servers clear and reliable. The protocol define specific message patterns for different kinds of operations:

### Core message types

#### Request metadata and discovery

- **Metadata for each request**: Every `2026-07-28` request dey stand by itself.
  Protocol version and client capabilities inside `_meta` na required. Client
  identity (`clientInfo`) na SHOULD: the examples for this course send am as
  convention and accept requests wey no get am. All three na claims wey
  client make by itself, dem no be authentication; no ever authorize request based on
  dem. The `identity-is-optional` step inside the
  [3.17 wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  dey test this.
- **`server/discover` Request**: E collect the protocol versions wey dem support, server
  identity, capabilities, and extensions when client need dem.
- **Streamable HTTP headers**: HTTP requests dey include `MCP-Protocol-Version` and
  `Mcp-Method`; `tools/call`, `resources/read`, and dem `prompts/get` also include
  `Mcp-Name`, wey match the body `name` or resource `uri`. The protocol header
  must match the version metadata for the body.

The `initialize`/`notifications/initialized` handshake and protocol-level session IDs belong
to older protocol revisions and no dey inside MCP `2026-07-28`.

#### Discovery messages

- **`tools/list` Request**: E find the tools wey dey available from the server
- **`resources/list` Request**: E list the resources wey dey available (data sources)
- **`prompts/list` Request**: E collect prompt templates wey dey available

#### Execution messages

- **`tools/call` Request**: E run one specific tool with the parameters wey dem provide
- **`resources/read` Request**: E collect content from one specific resource
- **`prompts/get` Request**: E fetch prompt template with optional parameters

#### Client-side input requests

- **`elicitation/create`**: Server dey ask user for input through the client
  interface while e dey process client request.
- **`sampling/createMessage`**: Deprecated server request for LLM completion.
- **`roots/list`**: Deprecated server request for client filesystem roots.

Under `2026-07-28`, server-to-client input requests dey use the multi-round-trip
`InputRequiredResult` pattern instead of relying on session wey dey persist.

#### Notification messages

Change notifications need supported `subscriptions/listen` request with
the matching opt-in filter and acknowledgment. Dem no dey broadcast
to every client wey connect:

- **`notifications/tools/list_changed`**: Server dey notify client about tool changes
- **`notifications/resources/list_changed`**: Server dey notify client about resource changes  
- **`notifications/prompts/list_changed`**: Server dey notify client about prompt changes

Request-scoped `notifications/progress` need progress token from the
client and e remain linked to the request wey start am, no be the
change-subscription stream. Results from discovery, list, and resource reads wey
don finish and fit cache need `ttlMs` and `cacheScope`; use the advertised
freshness and separate private caches by authorization context, no be only by
user. No cache MRTR interim results or results from retries wey carry
`inputResponses` or `requestState`. See
[subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
and [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Message structure

All MCP messages dey follow JSON-RPC 2.0 format with:

- **Request Messages**: Dem include `id` and `method`; modern MCP requests still need `params._meta`, even though base JSON-RPC make `params` optional
- **Response Messages**: Dem include `id` and either `result` or `error`  
- **Notification Messages**: Dem include `method` and optional `params` (no `id` or response wey dem expect)

Successful result objects still need `resultType`: `"complete"` for final
result, or `"input_required"` for MRTR interim result. Treat missing
`resultType` as `"complete"` only from server wey dey use earlier protocol
revision; server for 2026-07-28 MUST send am. Client MUST treat
`resultType` value wey e no recognize as invalid. Protocol errors
dey use JSON-RPC `error`; tool execution failure fit instead be completed
tool result with `isError: true`. No treat either one as successful output.

This structured communication make interaction reliable, traceable, and extensible, and e support advanced cases like real-time updates, tool chaining, and strong error handling.

### Tasks extension

For MCP `2026-07-28`, Tasks na official extension, e no be experimental
core feature. E dey use redesigned `tasks/get`, `tasks/update`, and
`tasks/cancel` lifecycle; `tasks/list` dem remove am. The experimental
`2025-11-25` Tasks API no dey work with this extension in a backward-compatible way. See
[Wetin Change for MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Tasks** dey provide durable execution wrappers for deferred result retrieval and
status tracking:

- **Long-Running Operations**: Track expensive computations, workflow automation, and batch processing
- **Deferred Results**: Poll for task status and get results when operations finish
- **Status Tracking**: Monitor task progress through defined lifecycle states
- **Multi-Step Operations**: Support complex workflows wey spread across plenty interactions

Tasks dey wrap standard MCP requests so operations wey no fit finish immediately fit run asynchronously.

## Main points

- **Architecture**: MCP dey use client-server architecture wey hosts use to manage plenty client connections to servers
- **Participants**: The ecosystem get hosts (AI applications), clients (protocol connectors), and servers (capability providers)
- **Transport Mechanisms**: Communication dey support stdio (local) and Streamable
  HTTP (remote); `2026-07-28` e remove the standalone GET event stream
- **Core Primitives**: Servers dey expose tools (executable functions), resources (data sources), and prompts (templates)
- **Client Primitives**: Elicitation dey support user input, while Sampling and
  Roots dey remain only as deprecated compatibility features
- **Extensions**: The official Tasks extension dey provide durable execution
  wrappers for long-running operations
- **Protocol Foundation**: E dey build on JSON-RPC 2.0 with date-based versioning
  (current: `2026-07-28`)
- **Real-time Capabilities**: E dey support opt-in change subscriptions and request-scoped progress notifications
- **Security First**: Clear user consent, data privacy protection, and secure transport na core requirements

## Exercise

Practice without installing anything:

1. User ask assistant make e add 2 and 3. Identify the host, client, server,
   tool, input, and result for this scenario.
2. Name one action wey host suppose take before consequential tool call.
3. Design tool wey go useful for your area. Write the name, input parameters,
   expected output, and one situation wey model fit suggest am.

**Check your work:** The assistant application na the host, im MCP component
na the client, and calculator program na the server. Im `add` tool
dey receive `2` and `3` and e dey return `5`. The host suppose show the action and ask
for confirmation when e sensitive or consequential; the server still must
authorize the request. Your own tool answer fit different.

---

## Wetin dey next

Continue to [the 2026-07-28 revision](./mcp-2026-07-28.md) to understand
the current request model and recognize older examples. After that, build
[your first server](../03-GettingStarted/01-first-server/README.md). The
[security lesson](../02-Security/README.md) dey follow the introductory hands-on
sequence.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->