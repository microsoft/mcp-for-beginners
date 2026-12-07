# MCP stdio server - .NET solution

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

## Overview

This solution communicates through standard input and output rather than opening an HTTP listener. The SDK implements discovery, per-request version and capability metadata, and `resultType` fields.

## What you'll learn

Start a stdio server and inspect its four tools.

## Prerequisites

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) for Inspector 2.17.0
- Basic understanding of .NET dependency injection
- Review the [stdio lesson](../../README.md).

## Setup instructions

Run these commands from this directory.

### Step 1: Restore dependencies

```bash
dotnet restore
```

### Step 2: Build the project

```bash
dotnet build
```

## Running the server

The stdio server runs differently than the old HTTP-based server. Instead of starting a web server, it communicates through stdin/stdout:

```bash
dotnet run
```

**Important**: The server will appear to hang - this is normal! It's waiting for JSON-RPC messages from stdin.
The server logs supplied names and numbers to stderr. Use non-sensitive
examples and review logs before sharing them.

## Testing the server

For automated checks, follow [the .NET test instructions](../../../tests/dotnet/README.md) from a full repository clone. They pin protocol version `2026-07-28` and exercise discovery and all four tools.

### Method 1: Using the MCP Inspector (Recommended)

```powershell
npx @modelcontextprotocol/inspector@2.17.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

This will:
1. Launch your server as a subprocess
2. Open a web interface for testing
3. Allow you to test all server tools interactively

### Method 2: Direct command line testing

List the tools without opening the interactive UI:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

If your npm registry doesn't contain the pinned Inspector release, the
[.NET test instructions](../../../tests/dotnet/README.md) explain how to
build it from source. Keep `--protocol-era modern` to avoid the CLI's legacy
default.

### Available tools

The server provides these tools:

- **add_numbers(a, b)**: Add two numbers together
- **multiply_numbers(a, b)**: Multiply two numbers together
- **get_greeting(name)**: Generate a personalized greeting
- **get_server_info()**: Get information about the server

The C# methods are called `AddNumbers`, `MultiplyNumbers`, and so on; the MCP C# SDK publishes them in snake_case, so use these names when you call the tools.

### Testing with Claude Desktop

To use this server with Claude Desktop, add this configuration to your `claude_desktop_config.json`:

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

Build first and use the absolute path to the compiled DLL, because Claude
Desktop doesn't start the server from this folder. This also keeps build output
out of the stdio protocol stream.

## Project structure

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Transport choice

This console application uses `Host.CreateApplicationBuilder()` and `WithStdioServerTransport()`. For a network service, use the separate [Streamable HTTP sample](../../../06-http-streaming/solution/dotnet/README.md), which uses ASP.NET Core and `app.MapMcp()`.

**Legacy note:** HTTP+SSE is deprecated. Streamable HTTP remains supported; it isn't the same transport as the deprecated HTTP+SSE approach.

## Development features

- **Dependency Injection**: Full DI support for services and logging
- **Structured Logging**: Proper logging to stderr using `ILogger<T>`
- **Tool Attributes**: Clean tool definition using `[McpServerTool]` attributes
- **Async Support**: All tools support async operations
- **Error Handling**: Graceful error handling and logging

## Development tips

- Use `ILogger` for logging (never write to stdout directly)
- Build with `dotnet build` before testing
- Test with the Inspector for visual debugging
- All logging goes to stderr: `Program.cs` sets `LogToStandardErrorThreshold = LogLevel.Trace` on the console logger, whose default target is stdout
- The server handles graceful shutdown signals

This solution demonstrates stdio transport using .NET and the current MCP
specification.

## Troubleshooting

If Inspector can't start the server, check that `dotnet build` completed and
the compiled DLL exists at the path shown above.

## Check your understanding

Why should server logs go to stderr? Stdout carries MCP messages to the client.

## Summary

The server handles tool calls over stdio without opening an HTTP port.

## What's next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->