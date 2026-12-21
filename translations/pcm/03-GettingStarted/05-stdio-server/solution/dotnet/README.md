# MCP stdio server - .NET solution

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wey use di official C# SDK 2.4.1.

## Overview

Dis solution dey communicate through standard input and output, instead of opening HTTP listener. Di SDK dey handle discovery, version and capability metadata for each request, and `resultType` fields.

## Wetín you go learn

Start stdio server and check di four tools wey e get.

## Wetín you need first

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) for Inspector 2.18.0
- Basic understanding of .NET dependency injection
- Check [stdio lesson](../../README.md).

## Setup instructions

Run dese commands from dis directory.

### Step 1: Restore dependencies

```bash
dotnet restore
```

### Step 2: Build di project

```bash
dotnet build
```

## How to run di server

Di stdio server dey run different from di old HTTP-based server. Instead of starting web server, e dey communicate through stdin/stdout:

```bash
dotnet run
```

**Important**: Di server go look like say e don hang - dis one normal! E dey wait for JSON-RPC messages from stdin.
Di server dey log di names and numbers wey dem supply to stderr. Use examples wey no get sensitive information, and check di logs
before you share dem.

## How to test di server

For automated checks, follow [di .NET test instructions](../../../tests/dotnet/README.md) from complete repository clone. Dem dey pin protocol version `2026-07-28` and test discovery plus all four tools.

### Method 1: Use MCP Inspector (Na di one we recommend)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Dis go:
1. Start your server as subprocess
2. Open web interface to test am
3. Make you fit test all di server tools by yourself

### Method 2: Test am directly from command line

List di tools without opening di interactive UI:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

If your npm registry no get di Inspector release wey dem pin, di
[.NET test instructions](../../../tests/dotnet/README.md) explain how to
build am from source. Make sure say you keep `--protocol-era modern` to avoid di CLI old
default.

### Tools wey dey available

Di server dey provide dese tools:

- **add_numbers(a, b)**: Add two numbers together
- **multiply_numbers(a, b)**: Multiply two numbers together
- **get_greeting(name)**: Make personal greeting
- **get_server_info()**: Get information about di server

Di C# methods dem dey call `AddNumbers`, `MultiplyNumbers`, and so on; di MCP C# SDK dey publish dem for snake_case, so use dese names wen you call di tools.

### How to test am with Claude Desktop

To use dis server with Claude Desktop, add dis configuration to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Build am first, then use di absolute path to di compiled DLL, because Claude
Desktop no dey start di server from dis folder. Dis one also make sure say build output no go enter
di stdio protocol stream.

## Project structure

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Which transport to use

Dis console application dey use `Host.CreateApplicationBuilder()` and `WithStdioServerTransport()`. For network service, use di separate [Streamable HTTP sample](../../../06-http-streaming/solution/dotnet/README.md), wey dey use ASP.NET Core and `app.MapMcp()`.

**Note about di old way:** HTTP+SSE don become old and dem no recommend am. Dem still support Streamable HTTP; e no be di same transport as di old HTTP+SSE method wey dem no recommend.

## Development features

- **Dependency Injection**: Full DI support for services and logging
- **Structured Logging**: Proper logging to stderr using `ILogger<T>`
- **Tool Attributes**: Clean tool definition using `[McpServerTool]` attributes
- **Async Support**: All tools support async operations
- **Error Handling**: Error handling and logging wey work well

## Development tips

- Use `ILogger` for logging (no ever write directly to stdout)
- Build with `dotnet build` before you test am
- Test am with Inspector to see wetín dey happen
- All logging dey go to stderr: `Program.cs` sets `LogToStandardErrorThreshold = LogLevel.Trace` for console logger, wey dey send to stdout by default
- Di server dey handle shutdown signals well

Dis solution dey show how to use stdio transport with .NET and di current MCP
specification.

## How to fix problems

If Inspector no fit start di server, check say `dotnet build` don finish and
di compiled DLL dey for di path wey dem show above.

## Check wetín you understand

Why make server logs go to stderr? Stdout dey carry MCP messages go to di client.

## Summary

Di server dey handle tool calls through stdio without opening HTTP port.

## Wetín to do next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->