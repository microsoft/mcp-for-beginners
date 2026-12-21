# Standalone MCP client examples

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis standalone examples dey complement di [client tutorial](./README.md).
Choose one language make you see how client dey discover server and call im tools.
No be all di examples dey offer di same operations.

## Wetín you go learn

Identify di transport, start client, and check im tool results.

## Wetin you need before you start

Complete di [first server](../01-first-server/README.md) and
[first client](./README.md) lessons. Install di language runtime and
dependencies wey dem list for di example wey you choose. Java dey connect to server wey don already
dey run; di other examples dey start dia server through standard input and
output (stdio).

## Clients wey dey available

### 1. Java Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Target Server**: `http://127.0.0.1:8080/mcp`
- **Features**:
  - Modern discovery and server capabilities
  - Tool listing
  - Calculator operations (add, subtract, multiply, divide, help)
  - E dey print di tool results

**To run am:**

Di file declare `SDKClient` and e dey use di official modern Java SDK 2.2.0.
Start Java first server, den compile dis standalone copy with Java 25
and Maven 3.9.16 from dis directory. Dis PowerShell example dey use temporary
output directory wey e no go replace di solution source:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Remove dat specific temporary directory wen you don finish.
Di output get di available tools and results for di calculator
operations and help tool.

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: Di compiled .NET first server, wey you start with `dotnet`
- **Features**:
  - Automatic server startup through stdio transport
  - Tool listing
  - Di `add` tool (di C# SDK dey publish di method `Add` as `add`)
  - Text result extraction from `CallToolResult`

**To run am:** use .NET SDK 10.0.404. Build di server from dis directory,
den create console project next to di example:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Di tool list and `Add 5 + 3 = Sum 8` go show for di output.
Choose new `csharp-example` directory make you no overwrite files wey don dey there.

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Transport**: Stdio (Standard Input/Output)
- **Target Server**: Di TypeScript server from `01-first-server/solution/typescript`
- **Features**:
  - Tool listing and di `add` tool
  - Resource template listing and reading `greeting://World`
  - Prompt listing and di `review-code` prompt
  - E dey close di connection so di process go stop

**To run am:** with Node.js 26.14.0, di client dey start di server with
`node build/index.js`, so run am from di first-server TypeScript project.
Check say `src/client_example_typescript.ts` no dey exist before you copy:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Di output get `Add 5 + 3 = 8`, greeting resource and review prompt.
Di copy go remain for di `src` directory of first-server project.

### 4. Python Client (`client_example_python.py`)

- **Transport**: Stdio (Standard Input/Output)  
- **Target Server**: Di Python server from `01-first-server/solution/python`
- **Features**:
  - Async/await pattern for operations
  - Tool discovery and di `add` and `subtract` tools
  - Resource template listing and reading `greeting://World`

**To run am:** from dis directory, use CPython 3.13.17 and virtual environment
wey get MCP Python SDK installed. See di
[Python first-server guide](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Di output dey list tools, results for addition and subtraction, and greeting.
Di exact way wey SDK dey show structured results fit different.

## Main Differences Between Implementations

| Language | Transport | Server startup | Execution | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | External | Synchronous | Java MCP SDK |
| C# | Stdio | Automatic | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Automatic | Async/await | Node MCP SDK |
| Python | Stdio | Automatic | AsyncIO | Python MCP SDK |

## Check wetín you understand

Which example need make you start server separately? Na Java client; di stdio
clients dey start dia servers by demself.

## Summary

Dis clients dey show how to discover and call tools with HTTP or stdio.

## Wetin come next

Continue go di [LLM client lesson](../03-llm-client/README.md).

## Troubleshooting

### Common Issues

1. **Connection refused**: For Java, check di server and endpoint.
2. **Module not found**: Install di MCP SDK wey your language need
3. **Permission denied**: Check file permissions for stdio transport
4. **Tool not found**: Make sure say di server dey implement di tools wey dem expect

### Debug Tips

1. **Turn on verbose logging** inside your MCP SDK
2. **Check server logs** for error messages
3. **Make sure tool names and signatures** match for client and server
4. **Test with MCP Inspector** first to check say server dey work well

## Related Documentation

- [Main Client Tutorial](./README.md)
- [MCP Server Examples](../01-first-server/README.md)
- [MCP with LLM Integration](../03-llm-client/README.md)
- [Official MCP Documentation](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->