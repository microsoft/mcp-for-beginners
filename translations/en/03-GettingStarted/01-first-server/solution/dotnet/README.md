# .NET first server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

Run a local .NET server that exposes an addition tool.

## What you'll learn

Start the server over stdio and inspect its tool.

## Prerequisites

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). For Inspector 2.17.0, install [Node.js 26.14.0 LTS](https://nodejs.org/).
Run the commands below from this directory.
Review the [first-server lesson](../../README.md).

The SDK handles `server/discover`, per-request version and capability metadata, and `resultType` fields. The automated test pins the protocol version so it can't silently fall back to an older handshake.

## -1- Install the dependencies

```bash
dotnet restore
```

## -2- Run the sample

```bash
dotnet run
```

The server uses the stdio transport: it waits for a client on stdin and writes its log messages to stderr. Press `Ctrl+C` to stop it.

## -3- Test the sample

The inspector starts its own copy of the server, so you don't need to keep the one from step 2 running. Run the following command:

Build first, then launch the compiled server so package restoration or build output doesn't interfere with the protocol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.17.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

This should start a web server with a visual interface allowing you to test the sample.

Once the server is connected, try listing tools and run `add`, with args 2 and 4, you should see `Sum 6` in the result.

### Testing in CLI mode

You can launch it directly in CLI mode by running the following command:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

The list should include `add` and its integer arguments `a` and `b`. Full
responses include protocol fields such as `resultType`, `ttlMs`, and
`cacheScope`. Server logs may also appear on stderr.

> [!NOTE]
> The C# method is called `Add`, but the MCP C# SDK publishes tool names in snake_case, so the tool is called `add`.

To invoke a tool type:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

The tool result should contain `Sum 3`.

> [!TIP]
> Read more about the [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automated protocol test

From a full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). They build this server and check discovery, tool listing, `add`, and rejection of an unsupported protocol version.

If your npm registry doesn't contain the pinned Inspector release, the linked
test instructions explain how to build it from source. Keep
`--protocol-era modern` to avoid the CLI's legacy default.

## Troubleshooting

If Inspector can't start the server, check that `dotnet build` completed and
the compiled DLL exists at the path shown above.

## Check your understanding

Why build before starting Inspector? Launching the compiled server avoids
putting build output into the stdio protocol stream.

## Summary

Inspector starts the server and calls its addition tool over stdio.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->