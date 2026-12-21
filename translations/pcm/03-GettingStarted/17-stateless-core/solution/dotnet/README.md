# Core wey no dey keep state wit .NET

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn real discovery, metadata for each request, explicit handles, and across replicas
authorization. Read di [lesson and warning about identity wey dey local only](../../README.md)
before you run HTTP mode.

## Wetin you need and setup

Use .NET SDK 10.0.404 and Python 3.13.17 for di standard-library test runner.
For dis directory:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` and `ModelContextProtocol.AspNetCore` dem pin to
2.4.1, wey dey target `net10.0`. Di lowest SDK support na 2.0.0; dis sample dey use
di newer repository target. Compilation dey treat warnings as errors.

## Run

```powershell
dotnet run --no-build -- --client
```

Expect `Discovered 2026-07-28`, both tool names, and result wey get `guide`.
Di client dey pin di revision and do real discovery without legacy fallback.

For HTTP, make dis server dey run:

```powershell
dotnet run --no-build -- --http
```

For another terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Expect JSON result wey get `guide`. Tests dey check say creation and
continuation dey use different replicas. Stop di server wit Ctrl+C.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Expect five tests wey pass and two tools wey dem list. Di tests dey start and stop dia
own servers. API provenance and limits of di evidence dey for di [lesson](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->