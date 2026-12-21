# MCP stdio-server – .NET-lösning

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den officiella C# SDK 2.4.1.

## Översikt

Den här lösningen kommunicerar via standardinmatning och standardutmatning i stället för att öppna en HTTP-lyssnare. SDK:t implementerar upptäckt, versions- och kapacitetsmetadata per begäran samt `resultType` fält.

## Det här får du lära dig

Starta en stdio-server och granska dess fyra verktyg.

## Förkunskaper

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (körmiljö 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) för Inspector 2.18.0
- Grundläggande förståelse för beroendeinjektion i .NET
- Gå igenom [stdio-lektionen](../../README.md).

## Installationsanvisningar

Kör de här kommandona från den här katalogen.

### Steg 1: Återställ beroenden

```bash
dotnet restore
```

### Steg 2: Bygg projektet

```bash
dotnet build
```

## Köra servern

stdio-servern körs på ett annat sätt än den gamla HTTP-baserade servern. I stället för att starta en webbserver kommunicerar den via stdin/stdout:

```bash
dotnet run
```

**Viktigt**: Servern verkar hänga sig – det är normalt! Den väntar på JSON-RPC-meddelanden från stdin.
Servern loggar de angivna namnen och talen till stderr. Använd icke-känsliga
exempel och granska loggarna innan du delar dem.

## Testa servern

För automatiserade kontroller följer du [.NET-testanvisningarna](../../../tests/dotnet/README.md) från en fullständig klon av kodarkivet. De låser protokollversionen `2026-07-28` och testar upptäckt samt alla fyra verktygen.

### Metod 1: Använda MCP Inspector (Rekommenderas)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Detta kommer att:
1. Starta servern som en underprocess
2. Öppna ett webbgränssnitt för testning
3. Göra det möjligt att testa alla serververktyg interaktivt

### Metod 2: Testa direkt från kommandoraden

Visa verktygen utan att öppna det interaktiva gränssnittet:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Om ditt npm-register inte innehåller den låsta Inspector-versionen
[.NET-testanvisningarna](../../../tests/dotnet/README.md) förklarar hur du kan
bygga den från källkod. Använd `--protocol-era modern` för att undvika CLI:ts äldre
standardvärde.

### Tillgängliga verktyg

Servern tillhandahåller följande verktyg:

- **add_numbers(a, b)**: Addera två tal
- **multiply_numbers(a, b)**: Multiplicera två tal
- **get_greeting(name)**: Skapa en personlig hälsning
- **get_server_info()**: Hämta information om servern

C# metoderna anropas `AddNumbers`, `MultiplyNumbers`, och så vidare; MCP:s C# SDK publicerar dem i snake_case, så använd dessa namn när du anropar verktygen.

### Testa med Claude Desktop

Om du vill använda den här servern med Claude Desktop lägger du till den här konfigurationen i `claude_desktop_config.json`:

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

Bygg först och använd den absoluta sökvägen till den kompilerade DLL-filen, eftersom Claude
Desktop inte startar servern från den här katalogen. Det gör också att byggresultatet
inte hamnar i stdio-protokollströmmen.

## Projektstruktur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Val av transport

Den här konsolapplikationen använder `Host.CreateApplicationBuilder()` och `WithStdioServerTransport()`. För en nätverkstjänst använder du det separata [exemplet med Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), som använder ASP.NET Core och `app.MapMcp()`.

**Kommentar om äldre teknik:** HTTP+SSE är föråldrat. Streamable HTTP stöds fortfarande; det är inte samma transport som den föråldrade HTTP+SSE-metoden.

## Utvecklingsfunktioner

- **Beroendeinjektion**: Fullständigt DI-stöd för tjänster och loggning
- **Strukturerad loggning**: Korrekt loggning till stderr med `ILogger<T>`
- **Verktygsattribut**: Tydlig verktygsdefinition med `[McpServerTool]` attribut
- **Asynkront stöd**: Alla verktyg stöder asynkrona åtgärder
- **Felhantering**: Smidig felhantering och loggning

## Utvecklingstips

- Använd `ILogger` för loggning (skriv aldrig direkt till stdout)
- Bygg med `dotnet build` innan du testar
- Testa med Inspector för visuell felsökning
- All loggning går till stderr: `Program.cs` ställer in `LogToStandardErrorThreshold = LogLevel.Trace` för konsolloggern, vars standardmål är stdout
- Servern hanterar signaler för smidig avstängning

Den här lösningen demonstrerar stdio-transport med .NET och den aktuella MCP-
specifikationen.

## Felsökning

Om Inspector inte kan starta servern kontrollerar du att `dotnet build` har slutförts och att
den kompilerade DLL-filen finns på sökvägen som anges ovan.

## Kontrollera vad du har lärt dig

Varför ska serverloggar skickas till stderr? Stdout innehåller MCP-meddelanden till klienten.

## Sammanfattning

Servern hanterar verktygsanrop via stdio utan att öppna en HTTP-port.

## Nästa steg

Fortsätt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->