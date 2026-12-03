# MCP Server with stdio Transport

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [Your first server](../01-first-server/README.md).

**Journey:** [Previous: VS Code](../04-vscode/README.md) |
[Next: Streamable HTTP](../06-http-streaming/README.md).

Use **stdio** when a client launches a local server process. Use
**Streamable HTTP** for a separately hosted server, with authentication
and HTTP security controls. Neither transport is universally more secure
or faster; choose for your deployment boundary.

The stdio transport carries MCP messages over the child process's standard
input and output. The legacy HTTP+SSE transport is deprecated; that doesn't
deprecate SSE responses within current Streamable HTTP.

## Overview

This lesson covers how to build and consume MCP Servers using the stdio transport.

## Learning Objectives

By the end of this lesson, you will be able to:

- Build an MCP Server using the stdio transport.
- Debug an MCP Server using the Inspector.
- Consume an MCP Server using Visual Studio Code.
- Choose stdio for a client-managed local process and HTTP for a hosted server.


## stdio Transport - How it Works

The stdio transport is one of the two standard transports in MCP Specification
`2026-07-28`. Here's how it works:

- **Simple Communication**: The server reads JSON-RPC messages from standard input (`stdin`) and sends messages to standard output (`stdout`).
- **Process-based**: The client launches the MCP server as a subprocess.
- **Message Format**: Messages are individual JSON-RPC requests, notifications, or responses, delimited by newlines.
- **Logging**: The server MAY write UTF-8 strings to standard error (`stderr`) for logging purposes.

### Key Requirements:
- Messages MUST be delimited by newlines and MUST NOT contain embedded newlines
- The server MUST NOT write anything to `stdout` that is not a valid MCP message
- The client MUST NOT write anything to the server's `stdin` that is not a valid MCP message

### TypeScript

Use the modern serving entry instead of a legacy handshake connection:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Python

```python
import logging

from mcp.server import MCPServer



# Create server instance

server = MCPServer("example-server")



@server.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b



if __name__ == "__main__":

    # Run the server over the stdio transport

    server.run(transport="stdio")
```

In the preceding code we:

- Create a server instance using `MCPServer`, the high-level server class in the official MCP Python SDK (it was called `FastMCP` in mcp 1.x)
- Define tools using decorators
- Start the server with `server.run(transport="stdio")`, which handles the stdio transport for us

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Unlike servers using the legacy HTTP+SSE transport, stdio servers:

- Don't require web server setup or HTTP endpoints
- Are launched as subprocesses by the client
- Communicate through stdin/stdout streams
- Are simpler to implement and debug

## Exercise: Creating a stdio Server

To create our server, we need to keep two things in mind:

- The client launches the server as a subprocess and talks to it over stdin/stdout, so no web server or HTTP endpoints are needed.
- stdout is reserved for JSON-RPC messages, so all logging must go to stderr.

## Lab: Creating a simple MCP stdio server

In this lab, create a local stdio server with tools that an MCP client can call.

### Prerequisites

- Python 3.10 or later
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Basic understanding of async programming

Let's start by creating our first MCP stdio server:

```python
import logging

from mcp.server import MCPServer



# Configure logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)



# Create the server

server = MCPServer("example-stdio-server")



@server.tool()

def calculate_sum(a: int, b: int) -> int:

    """Calculate the sum of two numbers"""

    return a + b



@server.tool()

def get_greeting(name: str) -> str:

    """Generate a personalized greeting"""

    return f"Hello, {name}! Welcome to MCP stdio server."



if __name__ == "__main__":

    # Run the server over the stdio transport

    server.run(transport="stdio")
```

## Key differences from the deprecated SSE approach

Here, the deprecated approach means the legacy HTTP+SSE transport, not the
SSE response format used by Streamable HTTP.

**Stdio Transport (Current Standard):**

- Simple subprocess model - client launches server as child process
- Communication via stdin/stdout using JSON-RPC messages
- No HTTP server setup required
- No network listener for the local server process
- Easier debugging and development

**HTTP+SSE transport** (deprecated since
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Required HTTP server with SSE endpoints
- More complex setup with web server infrastructure
- Additional security considerations for HTTP endpoints
- Now replaced by Streamable HTTP for web-based scenarios

### Creating a server with stdio transport

To create our stdio server, we need to:

1. **Import the required libraries** - We need the MCP server components and stdio transport
2. **Create a server instance** - Define the server with its capabilities
3. **Define tools** - Add the functionality we want to expose
4. **Set up the transport** - Configure stdio communication
5. **Run the server** - Start the server and handle messages

Let's build this step by step:

### Step 1: Create a basic stdio server

```python
import logging

from mcp.server import MCPServer



# Configure logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)



# Create the server

server = MCPServer("example-stdio-server")



@server.tool()

def get_greeting(name: str) -> str:

    """Generate a personalized greeting"""

    return f"Hello, {name}! Welcome to MCP stdio server."



if __name__ == "__main__":

    # Run the server over the stdio transport

    server.run(transport="stdio")
```

### Step 2: Add more tools

```python
@server.tool()

def calculate_sum(a: int, b: int) -> int:

    """Calculate the sum of two numbers"""

    return a + b



@server.tool()

def calculate_product(a: int, b: int) -> int:

    """Calculate the product of two numbers"""

    return a * b



@server.tool()

def get_server_info() -> dict:

    """Get information about this MCP server"""

    return {

        "server_name": "example-stdio-server",

        "version": "1.0.0",

        "transport": "stdio",

        "capabilities": ["tools"]

    }
```

### Step 3: Running the server

Save the code as `server.py` and run it from the command line:

```bash
python server.py
```

The server will start and wait for input from stdin. It communicates using JSON-RPC messages over the stdio transport.

### Step 4: Testing with the Inspector

You can test your server using the MCP Inspector:

1. Install the Inspector: `npx @modelcontextprotocol/inspector`
2. Run the Inspector and point it to your server
3. Test the tools you've created

### .NET

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services
    .AddMcpServer();
 ```
## Debugging your stdio server

### Using the MCP Inspector

The MCP Inspector is a valuable tool for debugging and testing MCP servers. Here's how to use it with your stdio server:

1. **Install the Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector
   ```

2. **Run the Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

3. **Test your server**: The Inspector provides a web interface where you can:
   - View server capabilities
   - Test tools with different parameters
   - Monitor JSON-RPC messages
   - Debug connection issues

### Using VS Code

You can also debug your MCP server directly in VS Code:

1. Create a launch configuration in `.vscode/launch.json`:
   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "Debug MCP Server",
         "type": "python",
         "request": "launch",
         "program": "server.py",
         "console": "integratedTerminal"
       }
     ]
   }
   ```

2. Set breakpoints in your server code
3. Run the debugger and test with the Inspector

### Common debugging tips

- Use `stderr` for logging - never write to `stdout` as it's reserved for MCP messages
- Ensure all JSON-RPC messages are newline-delimited
- Test with simple tools first before adding complex functionality
- Use the Inspector to verify message formats

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Connect your stdio server to Claude Desktop

Once you've built your MCP stdio server, you can connect it to Claude Desktop
as a separate host. For VS Code with Copilot, follow the
[VS Code lesson](../04-vscode/README.md) instead.

### Configuration

1. **Add an MCP server entry** to `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) or `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Create the file if it doesn't exist, and preserve existing entries.
   Replace the example path with the absolute path to your server:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Set `command` to the Python executable in the environment where you
   installed the server's dependencies. Escape backslashes in Windows paths
   as `\\` in JSON.

2. **Restart Claude**: Close and reopen Claude to load the new server configuration.

3. **Test the connection**: Start a conversation with Claude and try using your server's tools:
   - "Can you greet me using the greeting tool?"
   - "Calculate the sum of 15 and 27"
   - "What's the server info?"

### TypeScript stdio server example

The checked-in [TypeScript solution](solution/typescript/README.md) implements these four tools. Its complete entry point is:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio server example

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Summary

In this updated lesson, you learned how to:

- Build local MCP servers using the current **stdio transport**
- Distinguish the deprecated HTTP+SSE transport from stdio and Streamable HTTP
- Create tools that can be called by MCP clients
- Debug your server using the MCP Inspector
- Integrate your stdio server with VS Code and Claude

Stdio avoids opening an HTTP listener for a local child process. It doesn't
replace authorization, safe tool design, or the modern HTTP transport for
remote deployments.


### .NET

1. Let's create some tools first, for this we will create a file *Tools.cs* with the following content:

  ```csharp
  using System.ComponentModel;
  using System.Text.Json;
  using ModelContextProtocol.Server;
  ```

## Exercise: Testing your stdio server

Now that you've built your stdio server, let's test it to make sure it works correctly.

### Prerequisites

1. Ensure you have the MCP Inspector installed:
   ```bash
   npm install -g @modelcontextprotocol/inspector
   ```

2. Your server code should be saved (e.g., as `server.py`)

### Testing with the Inspector

1. **Start the Inspector with your server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

2. **Open the web interface**: The Inspector will open a browser window showing your server's capabilities.

3. **Test the tools**: 
   - Try the `get_greeting` tool with different names
   - Test the `calculate_sum` tool with various numbers
   - Call the `get_server_info` tool to see server metadata

4. **Monitor the communication**: The Inspector shows the JSON-RPC messages being exchanged between client and server.

### What you should see

When your server starts correctly, you should see:
- Server capabilities listed in the Inspector
- Tools available for testing
- Successful JSON-RPC message exchanges
- Tool responses displayed in the interface

### Common issues and solutions

**Server won't start:**
- Check that all dependencies are installed: `pip install "mcp[cli]>=2.3.0,<3"`
- Verify Python syntax and indentation
- Look for error messages in the console

**Tools not appearing:**
- Ensure `@server.tool()` decorators are present
- Check that tool functions are defined before `main()`
- Verify the server is properly configured

**Connection issues:**
- Make sure the server is using stdio transport correctly
- Check that no other processes are interfering
- Verify the Inspector command syntax

## Assignment

Try building out your server with more capabilities. See [this page](https://api.chucknorris.io/) to, for example, add a tool that calls an API. You decide what the server should look like. Have fun :)
## Solution

[Solution](./solution/README.md) Here's a possible solution with working code.

## Key Takeaways

The key takeaways from this chapter are the following:

- The stdio transport is the recommended mechanism for local MCP servers.
- Stdio transport allows seamless communication between MCP servers and clients using standard input and output streams.
- You can use both Inspector and Visual Studio Code to consume stdio servers directly, making debugging and integration straightforward.

## Check your understanding

Where should a stdio server write diagnostic logs? Use stderr; stdout carries
MCP messages to the client.

## Samples 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/) 

## What's next

Now that you've learned how to build MCP servers with the stdio transport, you can explore more advanced topics:

- **Next**: [HTTP Streaming with MCP (Streamable HTTP)](../06-http-streaming/README.md) - Learn about the other supported transport mechanism for remote servers
- **Advanced**: [MCP Security Best Practices](../../02-Security/README.md) - Implement security in your MCP servers
- **Production**: [Deployment Strategies](../09-deployment/README.md) - Deploy your servers for production use

## Additional Resources

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Current specification
- [MCP SDK Documentation](https://github.com/modelcontextprotocol) - SDK references for all languages
- [Community Examples](../../06-CommunityContributions/README.md) - More server examples from the community
