# MCP stdio-server - .NET-oplossing

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

## Overzicht

Deze oplossing communiceert via standaardinvoer en -uitvoer in plaats van een HTTP-listener te openen. De SDK verzorgt ontdekking, versie- en capabilitymetadata per aanvraag en `resultType` velden.

## Wat je leert

Een stdio-server starten en de vier tools bekijken.

## Vereisten

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) voor Inspector 2.18.0
- Basiskennis van .NET-dependency-injectie
- Bekijk de [stdio-les](../../README.md).

## Installatie-instructies

Voer deze opdrachten uit vanuit deze map.

### Stap 1: Afhankelijkheden herstellen

```bash
dotnet restore
```

### Stap 2: Het project bouwen

```bash
dotnet build
```

## De server uitvoeren

De stdio-server werkt anders dan de oude HTTP-server. In plaats van een webserver te starten, communiceert deze via stdin/stdout:

```bash
dotnet run
```

**Belangrijk**: De server lijkt vast te lopen - dit is normaal! De server wacht op JSON-RPC-berichten via stdin.
De server schrijft opgegeven namen en getallen naar stderr. Gebruik niet-gevoelige
voorbeelden en controleer de logs voordat je ze deelt.

## De server testen

Volg voor geautomatiseerde controles [de .NET-testinstructies](../../../tests/dotnet/README.md) uit een volledige kloon van de repository. Deze leggen de protocolversie vast `2026-07-28` en testen ontdekking en alle vier de tools.

### Methode 1: De MCP Inspector gebruiken (Aanbevolen)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Hiermee kun je:
1. Je server als subprocess starten
2. Een webinterface voor tests openen
3. Alle servertools interactief testen

### Methode 2: Rechtstreeks testen via de opdrachtregel

De tools weergeven zonder de interactieve gebruikersinterface te openen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Als je npm-register de vastgelegde Inspector-release niet bevat, leggen de
[.NET-testinstructies](../../../tests/dotnet/README.md) uit hoe je deze kunt
bouwen vanuit de broncode. Laat `--protocol-era modern` weg om de verouderde
standaardinstelling van de CLI te vermijden.

### Beschikbare tools

De server biedt deze tools:

- **add_numbers(a, b)**: Twee getallen optellen
- **multiply_numbers(a, b)**: Twee getallen vermenigvuldigen
- **get_greeting(name)**: Een persoonlijke begroeting genereren
- **get_server_info()**: Informatie over de server ophalen

De C# methoden worden genoemd `AddNumbers`, `MultiplyNumbers`, enzovoort; de MCP C# SDK publiceert ze in snake_case, dus gebruik deze namen wanneer je de tools aanroept.

### Testen met Claude Desktop

Voeg deze configuratie toe aan je `claude_desktop_config.json`:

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

Bouw eerst het project en gebruik het absolute pad naar de gecompileerde DLL, omdat Claude
Desktop de server niet vanuit deze map start. Zo blijft builduitvoer ook
buiten de stdio-protocolstroom.

## Projectstructuur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Keuze van transport

Deze consoletoepassing gebruikt `Host.CreateApplicationBuilder()` en `WithStdioServerTransport()`. Gebruik voor een netwerkservice het aparte voorbeeld van [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), dat ASP.NET Core en `app.MapMcp()`.

**Opmerking over verouderde technologie:** HTTP+SSE is verouderd. Streamable HTTP wordt nog ondersteund; het is niet hetzelfde transport als de verouderde HTTP+SSE-aanpak.

## Ontwikkelfuncties

- **Dependency-injectie**: Volledige DI-ondersteuning voor services en logging
- **Gestructureerde logging**: Correcte logging naar stderr met behulp van `ILogger<T>`
- **Toolkenmerken**: Heldere tooldefinitie met behulp van `[McpServerTool]` kenmerken
- **Asynchrone ondersteuning**: Alle tools ondersteunen asynchrone bewerkingen
- **Foutafhandeling**: Correcte foutafhandeling en logging

## Ontwikkeltips

- Gebruik `ILogger` voor logging (schrijf nooit rechtstreeks naar stdout)
- Bouw met `dotnet build` voordat je gaat testen
- Test met de Inspector voor visuele foutopsporing
- Alle logging gaat naar stderr: `Program.cs` stelt `LogToStandardErrorThreshold = LogLevel.Trace` in op de consolelogger, waarvan stdout de standaardbestemming is
- De server handelt signalen voor gecontroleerd afsluiten af

Deze oplossing demonstreert stdio-transport met .NET en de huidige MCP
specificatie.

## Problemen oplossen

Als Inspector de server niet kan starten, controleer dan of `dotnet build` is voltooid en
de gecompileerde DLL op het hierboven vermelde pad staat.

## Controleer je begrip

Waarom moeten serverlogs naar stderr gaan? Stdout vervoert MCP-berichten naar de client.

## Samenvatting

De server verwerkt toolaanroepen via stdio zonder een HTTP-poort te openen.

## Volgende stap

Ga verder met [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->