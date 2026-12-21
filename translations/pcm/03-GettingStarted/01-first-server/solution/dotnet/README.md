# Di first .NET server

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wit di official C# SDK 2.4.1.

Run one local .NET server wey dey provide addition tool.

## Wetin you go learn

Start di server ova stdio and check im tool.

## Wetin you need first

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). For Inspector 2.18.0, install [Node.js 26.14.0 LTS](https://nodejs.org/).
Run di commands wey dey below from dis directory.
Read di [lesson about di first server](../../README.md).

Di SDK dey handle `server/discover`, version and capability metadata for each request, and `resultType` fields. Di automated test pin di protocol version so e no go silently fall back to older handshake.

## -1- Install di dependencies

```bash
dotnet restore
```

## -2- Run di sample

```bash
dotnet run
```

Di server dey use di stdio transport: e dey wait for client for stdin and e dey write im log messages to stderr. Press `Ctrl+C` make e stop.

## -3- Test di sample

Di inspector go start im own copy of di server, so you no need make di one from step 2 dey run. Run dis command:

Build first, then start di compiled server so package restoration or build output no go disturb di protocol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dis suppose start web server wey get visual interface wey you fit use test di sample.

Once di server don connect, try list tools and run `add`, wit args 2 and 4, you suppose see `Sum 6` for di result.

### Testing for CLI mode

You fit start am direct for CLI mode by running dis command:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Di list suppose include `add` and im integer arguments `a` and `b`. Full
responses dey include protocol fields like `resultType`, `ttlMs`, and
`cacheScope`. Server logs fit still show for stderr.

> [!NOTE]
> Di C# method dey get called `Add`, but di MCP C# SDK dey publish tool names for snake_case, so dem dey call di tool `add`.

To call one tool, type:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Di tool result suppose contain `Sum 3`.

> [!TIP]
> Read more about di [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automated protocol test

From full repository clone, follow [di .NET test instructions](../../../tests/dotnet/README.md). Dem dey build dis server and check discovery, tool listing, `add`, and rejection of protocol version wey e no support.

If your npm registry no get di Inspector release wey dem pin, di linked
test instructions explain how to build am from source. Keep
`--protocol-era modern` to avoid di CLI legacy default.

## How to solve problems

If Inspector no fit start di server, check say `dotnet build` don finish and
di compiled DLL dey for di path wey dem show above.

## Check wetin you don understand

Why you need build before you start Inspector? Starting di compiled server dey avoid
putting build output inside di stdio protocol stream.

## Summary

Inspector dey start di server and call im addition tool ova stdio.

## Wetin to do next

Continue wit [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->