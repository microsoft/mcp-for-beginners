# Multi-round-trip input with .NET

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn `InputRequiredException`, time-limited protected state, and an SDK
elicitation handler that asks for a real user decision. Read the
[identity and replay boundaries](../../README.md#protect-continuation-state).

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

Expect `input_required: original request has ended`. Type `brief` when
prompted, then expect `complete: brief note about MCP`. Repeat with `decline`
or `cancel`; expect no note. The SDK echoes state and retries only after the
handler returns the user's decision.

For HTTP, keep this server running:

```powershell
dotnet run --no-build -- --http
```

In another terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

The interaction is the same. Stop the server with Ctrl+C.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Expect five passing tests and the `preview_note` tool. Tests launch and stop
their own servers. Inspector checks discovery; the SDK client tests exercise
the full round trip. See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->