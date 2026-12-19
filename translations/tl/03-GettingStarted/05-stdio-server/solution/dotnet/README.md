# MCP stdio server - solusyon sa .NET

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

## Pangkalahatang-ideya

Nakikipag-ugnayan ang solusyong ito sa pamamagitan ng karaniwang input at output sa halip na magbukas ng HTTP listener. Ipinapatupad ng SDK ang pagtuklas, metadata ng bersyon at kakayahan sa bawat kahilingan, at mga `resultType` field.

## Mga matututunan mo

Magpatakbo ng stdio server at suriin ang apat nitong tool.

## Mga paunang kailangan

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) para sa Inspector 2.18.0
- Pangunahing pag-unawa sa dependency injection ng .NET
- Balikan ang [aralin tungkol sa stdio](../../README.md).

## Mga tagubilin sa pag-setup

Patakbuhin ang mga command na ito mula sa direktoryong ito.

### Hakbang 1: I-restore ang mga dependency

```bash
dotnet restore
```

### Hakbang 2: I-build ang proyekto

```bash
dotnet build
```

## Pagpapatakbo ng server

Iba ang pagpapatakbo ng stdio server sa lumang server na nakabatay sa HTTP. Sa halip na magsimula ng web server, nakikipag-ugnayan ito sa pamamagitan ng stdin/stdout:

```bash
dotnet run
```

**Mahalaga**: Mukhang titigil ang server - normal ito! Naghihintay ito ng mga JSON-RPC message mula sa stdin.
Inilalagay ng server sa stderr ang mga ibinigay na pangalan at numero. Gumamit ng mga hindi sensitibong
halimbawa at suriin ang mga log bago ibahagi ang mga ito.

## Pagsubok sa server

Para sa mga awtomatikong pagsusuri, sundin ang [mga tagubilin sa pagsubok para sa .NET](../../../tests/dotnet/README.md) mula sa kumpletong clone ng repository. Itinatakda ng mga ito ang bersyon ng protocol `2026-07-28` at sinusubok ang pagtuklas at ang lahat ng apat na tool.

### Paraan 1: Paggamit ng MCP Inspector (Inirerekomenda)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Gagawin nito ang mga sumusunod:
1. Ilulunsad ang iyong server bilang subprocess
2. Magbubukas ng web interface para sa pagsubok
3. Papayagan kang subukan ang lahat ng tool ng server nang interactive

### Paraan 2: Direktang pagsubok sa command line

Ilista ang mga tool nang hindi binubuksan ang interactive na UI:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Kung wala sa npm registry mo ang naka-pin na release ng Inspector, ipinapaliwanag ng
[mga tagubilin sa pagsubok para sa .NET](../../../tests/dotnet/README.md) kung paano ito
i-build mula sa source. Panatilihin ang `--protocol-era modern` upang maiwasan ang legacy na
default ng CLI.

### Mga available na tool

Ibinibigay ng server ang mga tool na ito:

- **add_numbers(a, b)**: Pagsamahin ang dalawang numero sa pagdaragdag
- **multiply_numbers(a, b)**: I-multiply ang dalawang numero
- **get_greeting(name)**: Bumuo ng personalisadong pagbati
- **get_server_info()**: Kumuha ng impormasyon tungkol sa server

Ang C# ay tinatawag na mga method `AddNumbers`, `MultiplyNumbers`at iba pa; inilalathala ng MCP C# SDK ang mga ito sa snake_case, kaya gamitin ang mga pangalang ito kapag tinatawag ang mga tool.

### Pagsubok gamit ang Claude Desktop

Para gamitin ang server na ito sa Claude Desktop, idagdag ang configuration na ito sa iyong `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Mag-build muna at gamitin ang ganap na path papunta sa pinagsama-samang DLL, dahil hindi sinisimulan ni Claude
Desktop ang server mula sa folder na ito. Pinananatili rin nitong hiwalay ang output ng build
sa stream ng stdio protocol.

## Istruktura ng proyekto

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Pagpili ng transport

Gumagamit ang console application na ito ng `Host.CreateApplicationBuilder()` at `WithStdioServerTransport()`. Para sa serbisyo sa network, gamitin ang hiwalay na [halimbawang Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), na gumagamit ng ASP.NET Core at `app.MapMcp()`.

**Tala tungkol sa legacy:** Hindi na ginagamit ang HTTP+SSE. Sinusuportahan pa rin ang Streamable HTTP; hindi ito kapareho ng transport na hindi na ginagamit na HTTP+SSE.

## Mga feature para sa development

- **Dependency Injection**: Buong suporta sa DI para sa mga serbisyo at pag-log
- **Structured Logging**: Wastong pag-log sa stderr gamit ang `ILogger<T>`
- **Mga Attribute ng Tool**: Malinis na depinisyon ng tool gamit ang mga `[McpServerTool]` attribute
- **Suporta sa Async**: Sinusuportahan ng lahat ng tool ang mga async operation
- **Pangangasiwa sa Error**: Maayos na pangangasiwa sa error at pag-log

## Mga tip sa development

- Gamitin ang `ILogger` para sa pag-log (huwag kailanman direktang magsulat sa stdout)
- I-build gamit ang `dotnet build` bago magsagawa ng pagsubok
- Subukan gamit ang Inspector para sa visual na pag-debug
- Lahat ng pag-log ay ipinapadala sa stderr: `Program.cs` itinatakda ang `LogToStandardErrorThreshold = LogLevel.Trace` sa console logger, na stdout ang default na destinasyon
- Maayos na pinangangasiwaan ng server ang mga signal para sa pagsasara

Ipinapakita ng solusyong ito ang stdio transport gamit ang .NET at ang kasalukuyang
espesipikasyon ng MCP.

## Pag-troubleshoot

Kung hindi masimulan ng Inspector ang server, tiyaking `dotnet build` nakumpleto ito at
umiiral ang pinagsama-samang DLL sa path na ipinakita sa itaas.

## Suriin ang iyong pagkaunawa

Bakit dapat ipadala sa stderr ang mga log ng server? Dinadala ng stdout ang mga MCP message papunta sa kliyente.

## Buod

Pinangangasiwaan ng server ang mga tawag sa tool sa pamamagitan ng stdio nang hindi nagbubukas ng HTTP port.

## Ano ang susunod

Magpatuloy sa [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->