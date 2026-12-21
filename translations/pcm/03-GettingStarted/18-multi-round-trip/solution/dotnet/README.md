# Input wey get plenty round-trip with .NET

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn `InputRequiredException`, state wey dem protect and wey get time limit, and one SDK
elicitation handler wey ask user to make real decision. Read di
[identity and replay boundaries](../../README.md#protect-continuation-state).

## Wetin you need before you start and setup

Use .NET SDK 10.0.404 and Python 3.13.17 for di test runner wey use standard library.
For dis directory:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` and `ModelContextProtocol.AspNetCore` dem pin to
2.4.1, wey target `net10.0`. Di minimum SDK support na 2.0.0; dis sample dey use
di newer target wey di repository use. Compilation dey treat warnings as errors.

## Run

```powershell
dotnet run --no-build -- --client
```

Expect `input_required: original request has ended`. Type `brief` when
dem prompt you, den expect `complete: brief note about MCP`. Try am again with `decline`
or `cancel`; no expect any note. Di SDK dey echo di state and only dey retry after di
handler return di user's decision.

For HTTP, make dis server continue to dey run:

```powershell
dotnet run --no-build -- --http
```

For another terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Di interaction na di same. Stop di server with Ctrl+C.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Expect five tests to pass and di `preview_note` tool. Tests dey start and stop
dia own servers. Inspector dey check discovery; di SDK client tests dey test di
full round trip. See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->