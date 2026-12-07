# Stateless core with .NET

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn real discovery, per-request metadata, explicit handles, and cross-replica
authorization. Read the [lesson and local-only identity warning](../../README.md)
before running HTTP mode.

## Prerequisites and setup

Use .NET SDK 10.0.404 and Python 3.13.17 for the standard-library test runner.
In this directory:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` and `ModelContextProtocol.AspNetCore` are pinned to
2.4.1, targeting `net10.0`. The SDK support floor is 2.0.0; this sample uses
the newer repository target. Compilation treats warnings as errors.

## Run

```powershell
dotnet run --no-build -- --client
```

Expect `Discovered 2026-07-28`, both tool names, and a result containing `guide`.
The client pins the revision and performs real discovery without legacy fallback.

For HTTP, keep this server running:

```powershell
dotnet run --no-build -- --http
```

In another terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Expect a JSON result containing `guide`. Tests verify that creation and
continuation use different replicas. Stop the server with Ctrl+C.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Expect five passing tests and two listed tools. The tests launch and stop their
own servers. API provenance and evidence limits are in the [lesson](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->