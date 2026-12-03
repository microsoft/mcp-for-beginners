# Complete MCP Client Examples

These examples target MCP `2026-07-28` and use discovery without a legacy
initialization handshake. Use the language versions in the solution READMEs.

This directory contains complete, working examples of MCP clients in different programming languages. Each client demonstrates the full functionality described in the main README.md tutorial.

## Available Clients

### 1. Java Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Target Server**: `http://127.0.0.1:8080/mcp`
- **Features**:
  - Modern discovery and server capabilities
  - Tool listing
  - Calculator operations (add, subtract, multiply, divide, help)
  - Error handling and result extraction

**To run:**

The file declares `SDKClient` and uses the official modern Java SDK 2.2.0.
Start the Java first server, then compile this standalone copy with Java 25
and Maven 3.9.16 from this directory. This PowerShell example uses a temporary
output directory without replacing the solution source:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Remove that specific temporary directory when you're finished.

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: The compiled .NET first server, started with the selected `dotnet` host
- **Features**:
  - Automatic server startup via stdio transport
  - Tool listing
  - The `add` tool (the C# SDK publishes the method `Add` as `add`)
  - Text result extraction from `CallToolResult`

**To run:** use .NET SDK 10.0.404. From this directory, build the server,
then create a console project next to the example:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.0
cp ../client_example_csharp.cs Program.cs
dotnet run
```

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: The TypeScript server from `01-first-server/solution/typescript`
- **Features**:
  - Tool listing and the `add` tool
  - Resource template listing and reading `greeting://World`
  - Prompt listing and the `review-code` prompt
  - Closes the connection so the process exits

**To run:** the client uses the MCP SDK and starts the server with `node build/index.js`, so run it from the first-server TypeScript project:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

### 4. Python Client (`client_example_python.py`)

- **Transport**: Stdio (Standard Input/Output)  
- **Target Server**: The Python server from `01-first-server/solution/python`
- **Features**:
  - Async/await pattern for operations
  - Tool discovery and the `add` and `subtract` tools
  - Resource template listing and reading `greeting://World`
  - Class-based organization

**To run:** from this directory, in a virtual environment with the MCP Python SDK installed (see `01-first-server/solution/python/README.md`):

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

## Common Features Across All Clients

Each client implementation demonstrates:

1. **Connection Management**
   - Establishing connection to MCP server
   - Handling connection errors
   - Proper cleanup and resource management

2. **Server Discovery**
   - Listing available tools
   - Listing available resources (where supported)
   - Listing available prompts (where supported)

3. **Tool Invocation**
   - Basic calculator operations (add, subtract, multiply, divide)
   - Help command for server information
   - Proper argument passing and result handling

4. **Error Handling**
   - Connection errors
   - Tool execution errors
   - Graceful failure and user feedback

5. **Result Processing**
   - Extracting text content from responses
   - Formatting output for readability
   - Handling different response formats

## Prerequisites

Before running these clients, ensure you have:

1. **The corresponding MCP server running** (from `../01-first-server/`)
2. **Required dependencies installed** for your chosen language
3. **Proper network connectivity** (for HTTP-based transports)

## Key Differences Between Implementations

| Language   | Transport       | Server Startup | Async Model | Key Libraries       |
|------------|-----------------|----------------|-------------|---------------------|
| Java       | Streamable HTTP | External       | Sync        | WebFlux, MCP SDK    |
| C#         | Stdio           | Automatic      | Async/Await | .NET MCP SDK        |
| TypeScript | Stdio           | Automatic      | Async/Await | Node MCP SDK        |
| Python     | Stdio           | Automatic      | AsyncIO     | Python MCP SDK      |
| Rust       | Stdio           | Automatic      | Async/Await | Rust MCP SDK, Tokio |

## Next Steps

After exploring these client examples:

1. **Modify the clients** to add new features or operations
2. **Create your own server** and test it with these clients
3. **Experiment with different transports** (SSE vs. Stdio)
4. **Build a more complex application** that integrates MCP functionality

## Troubleshooting

### Common Issues

1. **Connection refused**: Ensure the MCP server is running on the expected port/path
2. **Module not found**: Install the required MCP SDK for your language
3. **Permission denied**: Check file permissions for stdio transport
4. **Tool not found**: Verify the server implements the expected tools

### Debug Tips

1. **Enable verbose logging** in your MCP SDK
2. **Check server logs** for error messages
3. **Verify tool names and signatures** match between client and server
4. **Test with MCP Inspector** first to validate server functionality

## Related Documentation

- [Main Client Tutorial](./README.md)
- [MCP Server Examples](../01-first-server/)
- [MCP with LLM Integration](../03-llm-client/)
- [Official MCP Documentation](https://modelcontextprotocol.io/)
