# Standalone MCP client examples

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

These standalone examples complement the [client tutorial](./README.md).
Choose one language to see how a client discovers a server and calls its tools.
The examples don't all offer the same operations.

## What you'll learn

Identify the transport, start a client, and inspect its tool results.

## Prerequisites

Complete the [first server](../01-first-server/README.md) and
[first client](./README.md) lessons. Install the language runtime and
dependencies listed for the example you choose. Java connects to an already
running server; the other examples start their server over standard input and
output (stdio).

## Available clients

### 1. Java Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Target Server**: `http://127.0.0.1:8080/mcp`
- **Features**:
  - Modern discovery and server capabilities
  - Tool listing
  - Calculator operations (add, subtract, multiply, divide, help)
  - Prints the tool results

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
The output includes the available tools and results for the calculator
operations and help tool.

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: The compiled .NET first server, started with `dotnet`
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
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

The tool list and `Add 5 + 3 = Sum 8` appear in the output.
Choose a new `csharp-example` directory so you don't overwrite existing files.

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: The TypeScript server from `01-first-server/solution/typescript`
- **Features**:
  - Tool listing and the `add` tool
  - Resource template listing and reading `greeting://World`
  - Prompt listing and the `review-code` prompt
  - Closes the connection so the process exits

**To run:** with Node.js 26.14.0, the client starts the server with
`node build/index.js`, so run it from the first-server TypeScript project.
Check that `src/client_example_typescript.ts` doesn't exist before copying:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

The output includes `Add 5 + 3 = 8`, a greeting resource and the review prompt.
The copy remains in the first-server project's `src` directory.

### 4. Python Client (`client_example_python.py`)

- **Transport**: Stdio (Standard Input/Output)  
- **Target Server**: The Python server from `01-first-server/solution/python`
- **Features**:
  - Async/await pattern for operations
  - Tool discovery and the `add` and `subtract` tools
  - Resource template listing and reading `greeting://World`

**To run:** from this directory, use CPython 3.13.17 and a virtual environment
with the MCP Python SDK installed. See the
[Python first-server guide](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

The output lists tools, results for addition and subtraction, and a greeting.
The exact representation of structured results depends on the SDK.

## Key Differences Between Implementations

| Language | Transport | Server startup | Execution | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | External | Synchronous | Java MCP SDK |
| C# | Stdio | Automatic | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Automatic | Async/await | Node MCP SDK |
| Python | Stdio | Automatic | AsyncIO | Python MCP SDK |

## Check your understanding

Which example needs a server started separately? The Java client; the stdio
clients start their servers.

## Summary

These clients demonstrate discovery and tool calls using HTTP or stdio.

## What's next

Continue to the [LLM client lesson](../03-llm-client/README.md).

## Troubleshooting

### Common Issues

1. **Connection refused**: For Java, check the server and endpoint.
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
- [MCP Server Examples](../01-first-server/README.md)
- [MCP with LLM Integration](../03-llm-client/README.md)
- [Official MCP Documentation](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->