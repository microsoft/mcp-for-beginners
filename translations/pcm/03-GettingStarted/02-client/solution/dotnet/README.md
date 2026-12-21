# .NET calculator client

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wit di official C# SDK 2.4.1.

Run one client wey dey start local .NET calculator server.

## Wetin you go learn

Find di server and call im addition tool through stdio.

## Wetins you need first

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use one full repository clone and run commands from dis directory.
Check di [first client lesson](../../README.md).

Di client pin `McpClientOptions.ProtocolVersion` to `2026-07-28`, wey no allow am fall back to legacy handshake. Di SDK find di server and send version and capability metadata wit each request.

## -1- Build di server

Di client start di compiled server from di sibling
[server](../server/README.md) project, so build am first:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Install di dependencies

```bash
dotnet restore
```

## -3- Run di sample

```bash
dotnet run
```

Di client list di `add` tool and report `Result: Sum 4`. Server log
messages fit also show for stderr.

## Automated test

From one full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). Di suite run dis client and check `Result: Sum 4` as well as di server protocol responses.

## Troubleshooting

If di client no fit start di server, build di sibling `server` project as
dem show am above and check di SDK version. Den run di client from dis directory.

## Check wetin you don understand

Why you need build di server first? Dis client start di compiled server assembly.

## Summary

Di client launch di server, find im tool, and call am.

## Wetin come next

Continue with di [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->