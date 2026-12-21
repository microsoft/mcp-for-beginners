# MCP Server wey get stdio Transport

Dis lesson dey focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Estimated time to plan:** 45–90 minutes, no count setup.
**Wetin you need before:** [Your first server](../01-first-server/README.md).

**Journey:** [Previous: VS Code](../04-vscode/README.md) |
[Next: Streamable HTTP](../06-http-streaming/README.md).

Use **stdio** wen client start local server process. Use
**Streamable HTTP** for server wey dem host separately, wey get authentication
and HTTP security controls. No transport dey more secure
or fast pass the other for every situation; choose based on where you dey deploy am.

stdio transport dey carry MCP messages through the child process standard
input and output. Dem don deprecate the old HTTP+SSE transport; but dat no
mean say dem don deprecate SSE responses inside current Streamable HTTP.

## Overview

Dis lesson go show how to build and use MCP Servers with stdio transport.

## Wetin You Go Learn

By the time you finish dis lesson, you go fit:

- Build MCP Server wey dey use stdio transport.
- Debug MCP Server with Inspector.
- Use MCP Server with Visual Studio Code.
- Choose stdio for local process wey client manage, and HTTP for server wey dem host.


## stdio Transport - How E Dey Work

stdio transport na one of the two standard transports for MCP Specification
`2026-07-28`. Na so e dey work:

- **Simple Communication**: The server dey read JSON-RPC messages from standard input (`stdin`) and send messages go standard output (`stdout`).
- **Process-based**: The client dey start MCP server as subprocess.
- **Message Format**: Messages na separate JSON-RPC requests, notifications, or responses, wey newline dey separate.
- **Logging**: The server fit write UTF-8 strings go standard error (`stderr`) for logging.

### Main Requirements:
- Messages MUST get newline between them, and MUST NOT get newline inside dem
- The server MUST NOT write anything go `stdout` wey no be valid MCP message
- The client MUST NOT write anything go the server `stdin` wey no be valid MCP message

### TypeScript

The [TypeScript example](#typescript-stdio-server-example) dey use the modern
entry for serving, no be the old handshake connection.

### Python

The [Python lab](#step-1-create-a-basic-stdio-server) dey create `MCPServer`
(wey dem call `FastMCP` for SDK 1.x), register tools with decorators and start the
stdio transport with `server.run(transport="stdio")`.

### .NET

Dis fragment dey set up the transport; the complete example wey dey below still
define the `Tools` class.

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

Unlike servers wey dey use the old HTTP+SSE transport, stdio servers:

- No need web server setup or HTTP endpoints
- Client dey start dem as subprocesses
- Dey communicate through stdin/and stdout streams
- Easier to build and debug

## Exercise: Create stdio Server

To create our server, we need to remember two things:

- The client dey start the server as subprocess and dey talk to am through stdin/and stdout, so no need web server or HTTP endpoints.
- stdout na only for JSON-RPC messages, so all logging gats go stderr.

## Lab: Create simple MCP stdio server

For dis lab, create local stdio server wey get tools wey MCP client fit call.

### Wetin You Need First

- Python 3.10 or newer
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Basic understanding of async programming

## Main differences from the deprecated SSE approach

For dis context, the deprecated approach mean the old HTTP+SSE transport, no be
the SSE response format wey Streamable HTTP dey use.

**stdio Transport (Current Standard):**

- Simple subprocess model - client dey start server as child process
- Communication through stdin/and stdout with JSON-RPC messages
- No need set up HTTP server
- Local server process no need network listener
- Easier to debug and develop

**HTTP+SSE transport** (wey dem don deprecate since
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- E need HTTP server with SSE endpoints
- Setup get more steps because e need web server infrastructure
- Extra security matter for HTTP endpoints
- Streamable HTTP don replace am for web-based situations

### Create server wey get stdio transport

To create our stdio server, we need to:

1. **Import the libraries we need** - We need the MCP server components and stdio transport
2. **Create server instance** - Define the server with wetin e fit do
3. **Define tools** - Add the functions we want to make available
4. **Set up the transport** - Configure stdio communication
5. **Run the server** - Start the server and handle messages

Make we build am one step at a time:

### Step 1: Create basic stdio server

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

Add these functions inside `server.py` before the `if __name__ == "__main__"`
block. If you no do so, the server go start before e register dem.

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

### Step 3: Run the server

Save the code as `server.py` and run am from command line:

```bash
python server.py
```

The server go start and wait for input from stdin. E dey communicate with JSON-RPC messages through stdio transport.

### Step 4: Test with Inspector

You fit test your server with MCP Inspector:

1. Start Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Choose the **modern** protocol era, then connect to your server
3. Test the tools wey you create

## Debug your stdio server

### Use MCP Inspector

MCP Inspector na useful tool for debugging and testing MCP servers. Na so you fit use am with your stdio server:

1. **Run Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Choose modern protocol mode and connect**, then test your server:
   - View server capabilities
   - Test tools with different parameters
   - Monitor JSON-RPC messages
   - Debug connection problems

If your npm registry no get Inspector 2.18.0, check the
[CLI source-build option](../13-mcp-inspector/README.md#installation).

### Use VS Code

Inspector dey start its own server process. Separate VS Code debug launch
dey start another process, so its breakpoints no go see Inspector server.
Use stderr logs or attach debugger to the process wey
the client start.

### Common debugging tips

- Use `stderr` for logging - no ever write go `stdout` because dem reserve am for MCP messages
- Make sure say all JSON-RPC messages get newline between dem
- Test with simple tools first before you add complex functionality
- Use Inspector to check message formats

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Connect your stdio server to Claude Desktop

After you build your MCP stdio server, you fit connect am to Claude Desktop
as separate host if its MCP client support the server protocol version.
For VS Code with Copilot, follow the
[VS Code lesson](../04-vscode/README.md) instead.

### Configuration

1. **Add MCP server entry** inside `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) or `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Create the file if e no dey, and keep the entries wey already dey inside.
   Replace the example path with the full path to your server:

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

   Set `command` to the Python executable for the environment wey you
   install the server dependencies. For Windows paths, use escape characters for backslashes
   like `\\` inside JSON.

2. **Restart Claude**: Close Claude and open am again so e go load the new server configuration.

3. **Test the connection**: Start conversation with Claude and try to use your server tools:
   - "You fit greet me with the greeting tool?"
   - "Calculate the sum of 15 and 27"
   - "Wetin be the server info?"

### TypeScript stdio server example

The [TypeScript solution](solution/typescript/README.md) wey dey inside the repo, dey implement these four tools. Na the full entry point be dis:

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

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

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

For dis updated lesson, you don learn how to:

- Build local MCP servers with the current **stdio transport**
- Know the difference between deprecated HTTP+SSE transport, stdio and Streamable HTTP
- Create tools wey MCP clients fit call
- Debug your server with MCP Inspector
- Connect your stdio server with VS Code and Claude

stdio no need open HTTP listener for local child process. E no
replace authorization, safe tool design, or the modern HTTP transport for
remote deployments.


## Exercise: Test your stdio server

Now wey you don build your stdio server, make we test am to confirm say e dey work well.

### Wetin You Need First

1. Make sure say Node.js and npm dey available for Inspector 2.18.0.
2. Save your server code as `server.py`.

### Test with Inspector

1. **Start Inspector with your server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Open the web interface**, choose modern protocol mode, and connect.

3. **Test the tools**: 
   - Try the `get_greeting` tool with different names
   - Test the `calculate_sum` tool with different numbers
   - Call the `get_server_info` tool to see server metadata

4. **Monitor the communication**: Inspector dey show the JSON-RPC messages wey client and server dey exchange.

### Wetin You Suppose See

When your server start well, you suppose see:
- Server capabilities wey dem list for Inspector
- Tools wey you fit test
- JSON-RPC messages wey exchange successfully
- Tool responses wey show for the interface

### Common problems and how to fix dem

**Server no go start:**
- Check say you install all dependencies: `pip install "mcp[cli]>=2.3.0,<3"`
- Check Python syntax and indentation
- Look for error messages for the console

**Tools no dey show:**
- Make sure say `@server.tool()` decorators dey there
- Check say you define tool functions before `main()`
- Check say you configure the server well

**Connection problems:**
- Make sure say the server dey use stdio transport well
- Check say no other processes dey cause wahala
- Check Inspector command syntax

## Assignment

Add local tool to your server and test am with different inputs. If you
decide to call external API, no send sensitive data and treat its
response like say you no fit trust am.
## Solution

[Solution](./solution/README.md) Na one possible solution with working code be dis.

## Main Points to Remember

Na these be the main things to remember from dis chapter:

- stdio transport na the recommended way to run local MCP servers.
- stdio transport dey make MCP servers and clients communicate smoothly through standard input and output streams.
- You fit use Inspector and Visual Studio Code to use stdio servers directly, so debugging and integration dey straightforward.

## Check Wetin You Don Understand

Where stdio server suppose write diagnostic logs? Use stderr; stdout dey carry
MCP messages go the client.

## Samples 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python) 

## Wetin Next

Now wey you don learn how to build MCP servers with stdio transport, you fit explore more advanced topics:

- **Next**: [HTTP Streaming with MCP (Streamable HTTP)](../06-http-streaming/README.md) - Learn about the other supported transport method for remote servers
- **Advanced**: [MCP Security Best Practices](../../02-Security/README.md) - Put security measures inside your MCP servers
- **Production**: [Deployment Strategies](../09-deployment/README.md) - Deploy your servers for production use

## Extra Resources

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Current specification
- [MCP SDK Documentation](https://github.com/modelcontextprotocol) - SDK references for all languages
- [Community Examples](../../06-CommunityContributions/README.md) - More server examples from the community

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->