# Calculator server for di .NET client

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wey dey use di official C# SDK 2.4.1.

Build di calculator server wey di .NET client dey use.

## Wetín you go learn

Start one stdio server and connect am to di client wey dey accompany am.

## Wetin you need before you start

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and complete copy of di repository.
Check [di first client lesson](../../README.md).

## Build and run

From dis directory:

```shell
dotnet build
dotnet run --no-build
```

Di server dey wait for stdio requests and dey log to stderr. Di SDK dey handle discovery, protocol metadata for each request, and result envelopes. E `add` tool dey take integer arguments `a` and `b`; `a=2, b=4` dey return `Sum 6`.

Di [basic client](../dotnet/README.md) dey start di server wey dem don build by itself. No leave another server process running for am.

## Test am

From di repository root, follow [di .NET test instructions](../../../tests/dotnet/README.md). Di test suite dey use one strict `2026-07-28` client to find di server, list and call `add`, and check errors for unsupported versions without initialization handshake.

## How to fix problems

If di client no fit start di server, run `dotnet build` for dis directory
and check say dem don select di .NET 10 SDK.

## Check wetin you understand

You need separate server process for di .NET client? No. Di client
dey start di server wey dem compile by itself.

## Summary

Di client wey dey accompany am dey launch dis compiled server as subprocess.

## Wetin to do next

Run di [basic .NET client](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->