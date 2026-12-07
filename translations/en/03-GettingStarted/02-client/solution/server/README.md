# Calculator server for the .NET client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

Build the calculator server used by the .NET client.

## What you'll learn

Start a stdio server and connect it to the companion client.

## Prerequisites

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and a full repository clone.
Review the [first client lesson](../../README.md).

## Build and run

From this directory:

```shell
dotnet build
dotnet run --no-build
```

The server waits for stdio requests and logs to stderr. The SDK handles discovery, per-request protocol metadata, and result envelopes. Its `add` tool takes integer arguments `a` and `b`; `a=2, b=4` returns `Sum 6`.

The [basic client](../dotnet/README.md) starts the built server automatically. Don't leave a separate server process running for it.

## Test

From the repository root, follow [the .NET test instructions](../../../tests/dotnet/README.md). The suite uses a strict `2026-07-28` client to discover the server, list and call `add`, and verify unsupported-version errors without an initialization handshake.

## Troubleshooting

If the client can't start the server, run `dotnet build` in this directory
and check that the .NET 10 SDK is selected.

## Check your understanding

Do you need a separate server process for the .NET client? No. The client
starts the compiled server automatically.

## Summary

The companion client launches this compiled server as a subprocess.

## What's next

Run the [basic .NET client](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->