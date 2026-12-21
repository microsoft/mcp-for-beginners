# .NET-server eerst

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Voer een lokale .NET-server uit die een opteltool beschikbaar stelt.

## Wat je leert

Start de server via stdio en inspecteer de tool.

## Vereisten

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Installeer voor Inspector 2.18.0 [Node.js 26.14.0 LTS](https://nodejs.org/).
Voer de onderstaande opdrachten uit vanuit deze map.
Bekijk de les [Eerste server](../../README.md).

De SDK regelt `server/discover`, versie- en capabilitymetadata per aanvraag, en `resultType` velden. De geautomatiseerde test legt de protocolversie vast, zodat deze niet ongemerkt kan terugvallen op een oudere handshake.

## -1- Installeer de afhankelijkheden

```bash
dotnet restore
```

## -2- Voer het voorbeeld uit

```bash
dotnet run
```

De server gebruikt het stdio-transport: hij wacht op een client op stdin en schrijft logberichten naar stderr. Druk op `Ctrl+C` om de server te stoppen.

## -3- Test het voorbeeld

De Inspector start een eigen exemplaar van de server, dus je hoeft de server uit stap 2 niet actief te laten. Voer de volgende opdracht uit:

Bouw de server eerst en start daarna de gecompileerde server, zodat het herstellen van pakketten of builduitvoer het protocol niet verstoort:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Hiermee start een webserver met een visuele interface waarmee je het voorbeeld kunt testen.

Zodra de server is verbonden, probeer je de tools op te vragen en voer je `add`uit, met argumenten 2 en 4; je zou `Sum 6` in het resultaat moeten zien.

### Testen in CLI-modus

Je kunt deze rechtstreeks in CLI-modus starten met de volgende opdracht:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

De lijst moet `add` en de gehele getalargumenten `a` en `b`bevatten. Volledige
reacties bevatten protocolvelden zoals `resultType`, `ttlMs`, en
`cacheScope`. Serverlogboeken kunnen ook op stderr verschijnen.

> [!NOTE]
> De C# methode wordt aangeroepen `Add`, maar de MCP C# SDK publiceert toolnamen in snake_case, dus de tool wordt `add`.

Typ het volgende om een tool aan te roepen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Het resultaat van de tool moet `Sum 3`.

> [!TIP]
> Lees meer over de [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Geautomatiseerde protocoltest

Volg vanuit een volledige kloon van de repository [de .NET-testinstructies](../../../tests/dotnet/README.md). Deze bouwen deze server en controleren de detectie, de lijst met tools, `add`, en de afwijzing van een niet-ondersteunde protocolversie.

Als je npm-register de vastgezette Inspector-release niet bevat, leggen de gekoppelde
testinstructies uit hoe je deze vanuit de broncode bouwt. Gebruik
`--protocol-era modern` om de verouderde standaardinstelling van de CLI te vermijden.

## Problemen oplossen

Als Inspector de server niet kan starten, controleer dan of `dotnet build` is voltooid en of
de gecompileerde DLL op het hierboven aangegeven pad staat.

## Test je begrip

Waarom bouw je de server voordat je Inspector start? Door de gecompileerde server te starten, voorkom je dat
builduitvoer in de stdio-protocolstream terechtkomt.

## Samenvatting

Inspector start de server en roept de opteltool aan via stdio.

## Wat nu

Ga verder met [je eerste client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->