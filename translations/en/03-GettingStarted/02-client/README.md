# Creating a client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [Your first server](../01-first-server/README.md).

**Journey:** [Previous: First server](../01-first-server/README.md) |
[Next: Client with an LLM](../03-llm-client/README.md).

Clients are custom applications or scripts that communicate directly with an MCP Server to request resources, tools, and prompts. Unlike using the inspector tool, which provides a graphical interface for interacting with the server, writing your own client allows for programmatic and automated interactions. This enables developers to integrate MCP capabilities into their own workflows, automate tasks, and build custom solutions tailored to specific needs.

## Overview

This lesson introduces the concept of clients within the Model Context Protocol (MCP) ecosystem. You'll learn how to write your own client and have it connect to an MCP Server.

## Learning Objectives

By the end of this lesson, you will be able to:

- Understand what a client can do.
- Write your own client.
- Connect and test the client with an MCP server to ensure the latter works as expected.

## What goes into writing a client?

To write a client, you'll need to do the following:

- **Import the correct libraries**. You'll be using the same library as before, just different constructs.
- **Instantiate a client**. This will involve creating a client instance and connect it to the chosen transport method.
- **Decide on what resources to list**. Your MCP server comes with resources, tools and prompts, you need to decide which one to list.
- **Integrate the client to a host application**. Once you know the capabilities of the server you need to integrate this your host application so that if a user types a prompt or other command the corresponding server feature is invoked.

Now that we understand at high level what we're about to do, let's look at an example next.

### Which request comes first?

In `2026-07-28` there's no `initialize` handshake and no required first call.
Each request carries its protocol version and client capabilities in `_meta`,
so both of these are valid first requests:

| First request | When a client chooses it | What the server returns |
| --- | --- | --- |
| `server/discover` | It wants the supported versions and server capabilities before doing anything else. | `supportedVersions`, capabilities and server information. |
| `tools/list` (or any other ordinary request) | It already knows the version it wants. | The ordinary result, or `-32022` with the supported versions if the version is wrong. |

Servers MUST implement `server/discover`; clients MAY call it. Several of the
examples below discover first; that's a choice those clients make, not a
protocol rule. The `first-request-without-discovery` step in the
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) proves the
other ordering works against a real server.

### An example client

Let's have a look at this example client:

### TypeScript

This complete client runs from `solution/typescript` after `npm ci` and `npm run build`:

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

The checked-in client's `for...in` loop prints resource indexes, not resource
names. It prints no resource indexes when the server lists no concrete
resources; templates are listed separately.

## Exercise: Writing a client

As said above, let's take our time explaining the code, and by all means code along if you want.
Choose one language. The following snippets build on each other; for Python,
place the listing and invocation snippets inside the connected `async with`
block, before it exits. The linked solutions provide complete files.

### -1- Import the libraries

Import the client and transport libraries. With **stdio**, a client launches a
local server and exchanges messages through its standard input and output.
For a separately hosted server, see
[Streamable HTTP](../06-http-streaming/README.md). The older HTTP+SSE
transport is deprecated; don't use it for new implementations.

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

For Java, you'll create a client that connects to the MCP server from the previous exercise. Using the same Java Spring Boot project structure from [Getting Started with MCP Server](../../../../03-GettingStarted/01-first-server/solution/java), create a new Java class called `SDKClient` in the `src/main/java/com/microsoft/mcp/sample/client/` folder and add the following imports:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

You will need to add the following dependencies to your `Cargo.toml` file.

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

From there, you can import the necessary libraries in your client code.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Let's move on to instantiation.

### -2- Instantiating client and transport

We will need to create an instance of the transport and that of our client:

#### TypeScript

Pin the revision explicitly. `connect()` performs `server/discover`; a server that does not offer this version fails instead of silently downgrading.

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

In this example, `StdioServerParameters` identifies the server process.
`main` connects the client, sends a discovery request, validates the response,
and adopts the server's advertised capabilities. The entry point runs `main`
with `asyncio.run`.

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

In the preceding code we've:

- Imported the needed libraries.
- Create an stdio transport and created a client `mcpClient`. The latter is something we will use to list and invoke features on the MCP Server.

The argument points to a compiled server DLL. Build the sibling
[server project](./solution/server/README.md) before running this client.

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

In the preceding code we've:

- Created a main method that sets up a Streamable HTTP transport pointing to `http://localhost:8080`; it talks to the server's default MCP endpoint, `/mcp`.
- Created a client class that takes the transport as a constructor parameter.
- Create a synchronous client from the official SDK's `io.modelcontextprotocol.modern` package and discover `2026-07-28`.
- Use `HttpClientMcpTransport` for per-request Streamable HTTP, without legacy initialization or protocol sessions.

#### Rust

The checked-in Rust client starts the server from `03-GettingStarted/01-first-server/solution/rust`. It uses discovery with `2026-07-28` as its only preferred version.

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

### -3- Listing the server features

Now, we have a client that can connect to should the program be run. However, it doesn't actually list its features so let's do that next:

#### TypeScript

Inspect the server's advertised features:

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

Here we list the available resources, `list_resources()` and tools, `list_tools` and print them out.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Above is an example how we can list the tools on the server. For each tool, we then print out its name.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

In the preceding code we've:

- Called `client.tools().list()` to get the server's tools.
- Received a `ListToolsResult` that contains information about all tools, including their names, descriptions, and input schemas.

The protocol no longer defines `ping`. When you need to check version support or capabilities, call `server/discover`.

Great, now we've captured all the features. Now the question is when do we use them? Well, this client is pretty simple, simple in the sense that we will need to explicitly call the features when we want them. In the next chapter, we will create a more advanced client that has access to its own large language model, LLM. For now though, let's see how we can invoke the features on the server:

#### Rust

In the `main` function, after you connect the client, read the server information and list some of its features. There's no `initialize` handshake; each request carries its own protocol metadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invoke features

To invoke the features we need to ensure we specify the correct arguments and in some cases the name of what we're trying to invoke.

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

In the preceding code, we've:

- Called a resource called `greeting` using `read_resource`.
- Invoked a tool called `add` using `call_tool`.

#### .NET

1. Let's add some code to call a tool:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. To print out the result, here's some code to handle that:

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

In the preceding code we've:

- Called calculator tools using the modern SDK's `client.tool(...).arguments(...).call()` builder.
- Each tool call specifies the tool name and a `Map` of arguments required by that tool.
- The server tools expect specific parameter names (like "a", "b" for mathematical operations).
- Results are returned as `CallToolResult` objects containing the response from the server.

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

To run the client, type the following command in the terminal:

#### TypeScript

From `solution/typescript`, run:

```sh
npm ci
npm run build
npm run client
```

The client starts its sibling `build/index.js` server; no separate server terminal is needed.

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

First, ensure your MCP server is running on `http://localhost:8080`. Then run the client:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternatively, you can run the complete client project provided in the solution folder `03-GettingStarted\02-client\solution\java`:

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

In this assignment, you'll use what you've learned in creating a client but create a client of your own.

Here's a server you can use that you need to call via your client code, see if you can add more features to the server to make it more interesting.

### TypeScript

Use this current server for the assignment. Add another tool, then extend the pinned client to call it:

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

See this project to see how you can [add prompts and resources](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/samples/EverythingServer/Program.cs).

Also, check this link for how to invoke [prompts and resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

In the [previous section](../../../../03-GettingStarted/01-first-server), you learned how to create a simple MCP server with Rust. You can continue to build on that or check this link for more Rust-based MCP server examples: [MCP Server Examples](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solution

The **solution folder** contains language-specific clients. Some launch a
local server, while the Java client connects to a separately running server.
The capabilities and setup differ; follow the README for your language.

### 📁 Solution Structure

Choose a language in the [solution index](./solution/README.md). Each solution
has its own project files and setup guide. The `solution/server` directory
contains an additional .NET server.

### 🚀 What Each Solution Includes

Each language-specific solution includes a project or script and a README
with its setup and run instructions.

### 📖 Using the Solutions

Follow the selected language's README to install dependencies, build and run
the client. **TypeScript example output** includes a prompt object, a greeting
template, the resource text and a tool result. For example:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

For complete documentation and step-by-step instructions, see: **[📖 Solution Documentation](./solution/README.md)**

## 🎯 Complete Examples

These standalone examples illustrate different client operations. They don't
all implement the same features or use the same transport.

### Available Complete Examples

| Language | File | Description |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java client using Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Complete C# client using stdio transport with automatic server startup |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript client demonstrating tools, a resource and a prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Async Python client that follows pagination cursors to list every available tool |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Current Rust client using Tokio for async operations |

**What replaced this:** The duplicate Rust listing was removed because it used
the legacy lifecycle and a nonexistent sibling server path. Use the runnable
[Rust solution](./solution/rust/README.md), which selects modern discovery.
See the [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
for the removed handshake.

### Getting Started with Complete Examples

1. **Choose your preferred language** from the table above
2. **Review the complete example file** to understand the full implementation
3. **Run the example** using [`complete_examples.md`](./complete_examples.md)
   or the Rust solution guide
4. **Modify and extend** the example for your specific use case

For detailed documentation about running and customizing these examples, see: **[📖 Complete Examples Documentation](./complete_examples.md)**

### 💡 Solution vs. Complete Examples

| **Solution Folder** | **Complete Examples** |
|--------------------|--------------------- |
| Full project structure with build files | Single-file implementations |
| Ready-to-run with dependencies | Focused code examples |
| Language-specific project | Educational reference |
| Language-specific tooling | Cross-language comparison |

Both approaches are valuable - use the **solution folder** for complete projects and the **complete examples** for learning and reference.

## Key Takeaways

The key takeaways for this chapter is the following about clients:

- Can be used to both discover and invoke features on the server.
- Can start a server while it starts itself (like in this chapter) but clients can connect to running servers as well.
- Is a great way to test out server capabilities next to alternatives like the Inspector as was described in the previous chapter.

## Check your understanding

Why list tools before calling one? The list tells the client which tools are
available and what input each tool expects.

## Additional Resources

- [Building clients in MCP](https://modelcontextprotocol.io/quickstart/client)

## Samples

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## What's Next

- Next: [Creating a client with an LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->