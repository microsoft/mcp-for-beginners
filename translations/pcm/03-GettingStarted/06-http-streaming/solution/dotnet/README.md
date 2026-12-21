# .NET Streamable HTTP server

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wey get di official C# SDK 2.4.1.

Run local calculator server over Streamable HTTP.

## Wetin you go learn

Find and call addition tool for HTTP server.

## Wetin you need before you start

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and [Node.js 26.14.0 LTS](https://nodejs.org/) (for Inspector 2.18.0).
Run di commands wey dey below from dis directory.
Check di [Streamable HTTP lesson](../../README.md).

Di SDK dey serve stateless requests wit `server/discover`, version and capability metadata for each request, and `resultType` fields. HTTP clients wey dey now send `Mcp-Method` and, for tool calls, `Mcp-Name`; no initialization handshake or protocol session dey.

## -1- Install di dependencies

```bash
dotnet restore
```

## -2- Run di sample

```bash
dotnet run
```

Di server dey bind to `127.0.0.1:3001` by default, and e dey serve MCP over Streamable
HTTP for `/mcp`. Di default Host allowlist dey allow only loopback names and
addresses. Dem dey accept requests wey no get `Origin` header; if person provide am, di
`Origin` must match di request scheme and authority exactly. Dis local
demo no get authentication. Add HTTPS and authorization, and configure
`AllowedHosts` for di hostname wey you go deploy before you expose am remotely.

## -3- Test di sample

Start another terminal before you run di command wey dey below (make sure say di server still dey run).

As di server dey run for one terminal, open another terminal and run dis command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dis suppose start web server wit visual interface wey go let you test di sample.

> Choose **Streamable HTTP** as di transport type and set di URL to `http://127.0.0.1:3001/mcp`.

Once di server don connect: 

- try list tools and run `add_numbers`, wit args 2 and 4, you suppose see 6 for di result.

> [!NOTE]
> Di C# method dey called `AddNumbers`; di MCP C# SDK dey publish am for snake_case as `add_numbers`.

### Testing for CLI mode

You fit start am direct for CLI mode by running dis command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Di list suppose include `add_numbers` wit integer inputs `a` and `b`. Full
responses get `resultType`, `ttlMs`, and `cacheScope`.

To call tool, type:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Di tool result suppose contain `3`.

> [!TIP]
> Read more about di [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automated protocol test

From full repository clone, follow [di .NET test instructions](../../../tests/dotnet/README.md). Di test suite dey check discovery, listing, `add_numbers`, errors for unsupported versions, HTTP metadata headers, say protocol sessions no dey, and rejection of untrusted origins, hosts wey no dey listed, and standalone GET streams.

If your npm registry no get di Inspector release wey dem pin, di linked
test instructions explain how to build am from source. Keep
`--protocol-era modern` to avoid di CLI old default.

## Troubleshooting

If Inspector no fit connect, check say di server dey run for port 3001 and
say you choose Streamable HTTP wit di endpoint wey dey above.

## Check wetin you don understand

Dis loopback demo dey authenticate callers? No. Add correct authorization
and deployment controls before you make am available remotely.

## Summary

Di local server dey handle calculator tool calls over Streamable HTTP.

## Wetin next

Continue wit [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->