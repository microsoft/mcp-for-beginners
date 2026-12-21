# How to create client

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Estimated time:** 45–90 minutes, no include setup.
**Wetin you need know first:** [Your first server](../01-first-server/README.md).

**Journey:** [Previous: First server](../01-first-server/README.md) |
[Next: Client with an LLM](../03-llm-client/README.md).

Clients na custom applications or scripts wey dey communicate direct wit MCP Server to request resources, tools, and prompts. Unlike when you dey use inspector tool, wey get graphical interface to interact wit server, to write your own client dey allow you interact programmatically and automatically. Dis one dey help developers put MCP capabilities inside their own workflows, automate tasks, and build custom solutions wey fit their particular needs.

## Overview

Dis lesson dey introduce the idea of clients inside the Model Context Protocol (MCP) ecosystem. You go learn how to write your own client and connect am to MCP Server.

## Learning Objectives

By di end of dis lesson, you go fit:

- Understand wetin client fit do.
- Write your own client.
- Connect and test the client wit MCP server to make sure say e dey work as expected.

## Wetin you need to write client?

To write client, you go need do these things:

- **Import the correct libraries**. You go use the same library as before, na different constructs only.
- **Create a client instance**. Dis one go involve creating client instance and connecting am to the transport method wey you choose.
- **Decide which resources to list**. Your MCP server get resources, tools, and prompts; you need decide which one to list.
- **Connect the client to host application**. Once you know wetin the server fit do, you need connect am to your host application so that when user type prompt or another command, e go call the matching server feature.

Now wey we understand at high level wetin we wan do, make we look example next.

### Which request dey come first?

For `2026-07-28` no dey get `initialize` handshake and no required first call.
Each request carry its protocol version and client capabilities inside `_meta`,
so either of these fit be the first request:

| First request | When client choose am | Wetin server return |
| --- | --- | --- |
| `server/discover` | E wan know the supported versions and server capabilities before e do anything else. | `supportedVersions`, capabilities and server information. |
| `tools/list` (or any other normal request) | E don already know the version wey e want. | The normal result, or `-32022` wit the supported versions if the version no correct. |

Servers MUST implement `server/discover`; clients MAY call am. Plenty of the
examples wey dey below do discovery first; na choice wey those clients make, no be
protocol rule. The `first-request-without-discovery` step inside the
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) show say the
other order dey work wit real server.

If you wan practise using local code and process permissions, try the
[Python stdio code-lookup exercise](./solution/python/code-lookup/README.md).
E dey use disposable repository and no need model or cloud account.

### Example client

Make we look this example client:

### TypeScript

Dis complete client dey run from `solution/typescript` after `npm ci` and `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

The client's code wey dey checked in `for...in` loop dey print resource indexes, no be resource
names. E no print any resource indexes if server no list concrete
resources; e dey list templates separately.

## Exercise: Write client

As we don talk, make we take time explain the code, and if you like, follow along as you dey code.
Choose one language. The snippets wey dey follow build on each other; for Python,
put the listing and invocation snippets inside the connected `async with`
block, before e finish. The linked solutions get complete files.

### -1- Import the libraries

Import the client and transport libraries. When you use **stdio**, client dey start
local server and exchange messages through its standard input and output.
For server wey dey hosted separately, see
[Streamable HTTP](../06-http-streaming/README.md). Dem don deprecate the older HTTP+SSE
transport; no use am for new implementations.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

For Java, you go create client wey dey connect to MCP server from the previous exercise. Use the same Java Spring Boot project structure from [Getting Started with MCP Server](../../../../03-GettingStarted/01-first-server/solution/java), create new Java class wey dem call `SDKClient` inside the `src/main/java/com/microsoft/mcp/sample/client/` folder and add these imports:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

You go need add these dependencies to your `Cargo.toml` file.

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

From there, you fit import the libraries wey you need inside your client code.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Make we move to creating the instance.

### -2- Create client and transport instances

We go need create one instance of the transport and one instance of our client:

#### TypeScript

Set the revision clearly. `connect()` dey perform `server/discover`; if server no offer dis version, e go fail instead of quietly downgrading.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

For dis example, `StdioServerParameters` dey identify the server process.
`main` dey connect the client, send discovery request, check the response,
and use the capabilities wey server advertise. The entry point dey run `main`
wit `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

For the code above, we don:

- Import the libraries wey we need.
- Create stdio transport and client `mcpClient`. Na the client we go use to list and call features for MCP Server.

The argument dey point to compiled server DLL. Build the sibling
[server project](./solution/server/README.md) before you run dis client.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

For the code above, we don:

- Create main method wey dey set up Streamable HTTP transport wey dey point to `http://localhost:8080`; e dey talk to the server's default MCP endpoint, `/mcp`.
- Create client class wey dey take transport as constructor parameter.
- Create synchronous client from the official SDK's `io.modelcontextprotocol.modern` package and do discovery `2026-07-28`.
- Use `HttpClientMcpTransport` for each-request Streamable HTTP, without old initialization or protocol sessions.

#### Rust

The Rust client wey dey checked in dey start the server from `03-GettingStarted/01-first-server/solution/rust`. E dey use discovery wit `2026-07-28` as the only version wey e prefer.

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- List server features

Now, we get client wey fit connect when person run the program. But e no actually list the features, so make we do dat next:

#### TypeScript

Check the features wey server advertise:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

Here we dey list the resources wey dey available, `list_resources()` and tools, `list_tools` and print them out.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

The example above show how we fit list the tools wey dey for server. For each tool, we go print the name.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

For the code above, we don:

- Call `client.tools().list()` to get the server tools.
- Receive a `ListToolsResult` wey get information about all tools, including their names, descriptions, and input schemas.

The protocol no define `ping`again. If you need check version support or capabilities, call `server/discover`.

Good, now we don capture all the features. Now the question be say, when we go use them? Well, dis client simple well well; e simple because we go need call the features ourselves when we want use them. For the next chapter, we go create more advanced client wey get access to its own large language model, LLM. But for now, make we see how to call the server features:

#### Rust

Inside the `main` function, after you connect the client, read the server information and list some of its features. No `initialize` handshake; each request get its own protocol metadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Call features

To call the features, we need make sure say we specify the correct arguments, and sometimes the name of the feature we dey try to call.

#### TypeScript

Read the greeting, get the review prompt, and call addition:

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

For the code above, we don:

- Call resource wey dem call `greeting` using `read_resource`.
- Call tool wey dem call `add` using `call_tool`.

#### .NET

1. Make we add some code to call tool:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. To print the result, na dis code we fit use to handle am:

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

For the code above, we don:

- Call calculator tools using the modern SDK `client.tool(...).arguments(...).call()` builder.
- Each tool call dey specify the tool name and a `Map` of arguments wey the tool need.
- The server tools dey expect specific parameter names (like "a", "b" for maths operations).
- Results dey come back as `CallToolResult` objects wey get the response from server.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- Run the client

To run the client, type dis command for terminal:

#### TypeScript

From `solution/typescript`, run am:

```sh
npm ci
npm run build
npm run client
```

The client dey start its sibling `build/index.js` server; you no need separate server terminal.

#### Python

From `solution/python`, follow its
[setup instructions](./solution/python/README.md), then run:

```sh
python client.py
```

#### .NET

Build the sibling [server project](./solution/server/README.md), then run
the client from `solution/dotnet`:

```sh
dotnet run
```

#### Java

First, make sure say your MCP server dey run on `http://localhost:8080`. Then run the client:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Or, you fit run the complete client project wey dey inside the solution folder `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

From `solution/rust`, follow the
[Rust setup guide](./solution/rust/README.md), then run:

```bash
cargo fmt
cargo run
```

## Assignment

For dis assignment, you go use wetin you don learn about creating client to create your own client.

Na here server wey you fit use dey; call am through your client code. See whether you fit add more features to the server make e more interesting.

### TypeScript

Use dis current server for the assignment. Add another tool, then extend the pinned client make e call am:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

See the official examples to learn how to add [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) and [resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Also, check dis link to learn how to call [prompts and resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

For the [previous section](../../../../03-GettingStarted/01-first-server), you learn how to create simple MCP server wit Rust. You fit continue to build on top of dat, or check dis link for more examples of MCP servers wey use Rust: [MCP Server Examples](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solution

The **solution folder** get clients for different languages. Some dey start
local server, while the Java client dey connect to server wey dey run separately.
The capabilities and setup dey different; follow the README for your language.

### 📁 Solution Structure

Choose language inside the [solution index](./solution/README.md). Each solution
get its own project files and setup guide. The `solution/server` directory
get another .NET server inside.

### 🚀 Wetin Each Solution Get

Each solution for different language get project or script and README
wey get instructions for setup and running am.

### 📖 How to Use the Solutions

Follow the README for the language wey you choose to install dependencies, build and run
the client. **Sample output for TypeScript** get prompt object and greeting
template, resource text and tool result. Example:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

For full documentation and step-by-step instructions, see: **[📖 Solution Documentation](./solution/README.md)**

## 🎯 Full Examples

These standalone examples show different client operations. Dem no
all get the same features or use the same transport.

### Available Full Examples

| Language | File | Description |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java client wey dey use Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Full C# client wey dey use stdio transport with automatic server startup |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript client wey dey show tools, one resource and one prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Async Python client wey dey follow pagination cursors to list all available tools |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Current Rust client wey dey use Tokio for async operations |

**Wetin replace am:** Dem remove the duplicate Rust listing because e dey use
the old lifecycle and one sibling server path wey no dey. Use the runnable
[Rust solution](./solution/rust/README.md), wey dey choose modern discovery.
See the [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
about the handshake wey dem remove.

### How to Start with Full Examples

1. **Choose the language wey you prefer** from the table wey dey above
2. **Check the full example file** to understand the whole implementation
3. **Run the example** wey dey use [`complete_examples.md`](./complete_examples.md)
   or the Rust solution guide
4. **Change am and add to am** for your own use case

For detailed documentation about how to run and customize these examples, see: **[📖 Full Examples Documentation](./complete_examples.md)**

### 💡 Solution vs. Full Examples

| **Solution Folder** | **Full Examples** |
|--------------------|--------------------- |
| Full project structure with build files | Single-file implementations |
| Ready to run with dependencies | Focused code examples |
| Project for one particular language | Learning reference |
| Tools for one particular language | Comparison across languages |

Both ways get value - use the **solution folder** for full projects and the **full examples** to learn and as reference.

## Main Points

These na the main things to remember for this chapter about clients:

- Dem fit use am to discover and call features for server.
- Dem fit start server while dem dey start themselves (like for this chapter) but clients fit connect to servers wey don dey run too.
- E good to test wetin server fit do, alongside other options like Inspector wey we explain for the previous chapter.

## Test wetin you understand

Why you go list tools before you call one? The list tell client which tools dey
available and wetin input each tool expect.

## Extra Resources

- [Building clients in MCP](https://modelcontextprotocol.io/quickstart/client)

## Samples

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## Wetin Dey Next

- Next: [How to Create Client with LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->