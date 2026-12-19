# Test de .NET-voorbeelden lokaal

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Er wordt gebruikgemaakt van de officiële C# SDK 2.4.1.

## Wat je leert

Gebruik deze optionele naslag voor gevorderden bij
[Testen en debuggen](../../08-testing/README.md).
Deze naslag valt binnen de geschatte 45–90 minuten voor die les, exclusief de voorbereiding.
Je bouwt de voorbeelden, voert één lokale controle uit op vijf servers en leert
een toolresultaat te onderscheiden van een test met een live model.

## Vereisten

Voltooi [.NET eerste server](../../01-first-server/solution/dotnet/README.md).
Zie voor een opfrissing over clients, tools en transporten
[Kernconcepten](../../../01-CoreConcepts/README.md).
Gebruik een volledige kloon van de repository, PowerShell 7 en de
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Met alleen de runtime kun je de voorbeelden niet bouwen.

Als de SDK niet op `PATH`staat, stel dan `DOTNET_HOST_PATH` in op het `dotnet`
uitvoerbare bestand en `DOTNET_ROOT` op de installatiemap.

## Hoe de controle werkt

Een *smoketest* controleert enkele essentiële bewerkingen van begin tot eind. Deze test start
de gecompileerde Debug-assemblies (DLL's), ontdekt de mogelijkheden van elke server en
roept de bijbehorende tools aan. Een lokale vervanger beantwoordt het modelverzoek; er zijn geen
cloudreferenties nodig.

## Bouwen en uitvoeren

### Stap 1: Bouw de voorbeelden

Voer dit PowerShell-blok uit vanuit de hoofdmap van de repository:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Stap 2: Voer de smoketest uit

Voer in dezelfde terminal het volgende uit:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

De laatste twee regels van een geslaagde uitvoering zijn:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Als PowerShell geen SDK kan vinden, voer dan `& $dotnet --list-sdks` uit en zoek naar
`10.0.404`. Als een DLL ontbreekt, voer dan stap 1 opnieuw uit vanuit de hoofdmap van de repository:
de runner zoekt naar `bin/Debug/net10.0`, niet naar een Release-build.

## Wat de tests controleren

De client vraagt `2026-07-28` aan zonder terug te vallen op een oudere versie.
De client gebruikt `server/discover` om te ontdekken wat elke server ondersteunt, `tools/list`
om de tools op te vragen en `tools/call` om elke tool aan te roepen. De tests controleren ook
resultaattypen, cache-informatie, reproduceerbare volgorde en de foutmelding voor een niet-ondersteunde
versie (`-32022`). HTTP-verzoeken bevatten hun eigen routeringsinformatie;
ze hebben geen verouderde initialisatiehandshake of sessieheader nodig.

Unittests voor rekenkundige bewerkingen controleren de calculator rechtstreeks, waaronder priemgetallen
en deling door nul. De basisclient moet `Result: Sum 4`afdrukken. Voor de
modelclient vraagt de vervanger om `add`aan te roepen; zonder interactieve goedkeuring
wijst de client de aanroep af voordat deze naar de MCP-server wordt verzonden.

De runner compileert ook de daadwerkelijke `02-client/client_example_csharp.cs`
in een tijdelijk project en voert die uit tegen de echte stdio-server.

Drie contractcontroles leggen SDK-gedrag vast dat door een versie-upgrade kan veranderen.
Elke controle voert een server en client binnen hetzelfde proces uit en leest de uitgewisselde JSON:

- **Vastgelegde protocolversie.** Een client met `McpClientOptions.ProtocolVersion` ingesteld op
  `2026-07-28` verstuurt die versie in de `_meta`van elk verzoek. Bij een server
  die alleen `2025-11-25`ondersteunt, mislukt dit in plaats van terug te vallen op
  `initialize`.
- **Gestructureerde uitvoer met null-waarden.** Een `null` -lid dat door het uitvoerschema
  van de tool wordt vereist, wordt geschreven als `null`, en een scalair `null` -resultaat wordt
  geaccepteerd. Een schema dat `null` niet toestaat, wijst het af.
- **Inhoud met annotaties.** Inhoud `annotations` (doelgroep en prioriteit) en
  resource-link `icons` blijven behouden bij het heen en weer verzenden. Een onbekende doelgroep wordt afgewezen.

De controles voor null-waarden en annotaties mislukken met C# SDK 2.4.0, die verplichte
-leden met de waarde `null` wegliet en `-32603` teruggaf voor inhoud met annotaties. Versie
2.4.1 heeft beide problemen verholpen.

Deze servers bieden tools aan, geen resources of prompts. De testsuite controleert geen
live cloudaanroepen, Docker, deployment, interactieve editors of native
ahead-of-time-publicatie (het bouwen van een zelfstandig uitvoerbaar bestand).
Er zijn geen referenties of betaalde diensten nodig.

## Controles met de Inspector CLI

Gebruik Node.js 26.14.0 LTS en
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
om zelf een afzonderlijk resultaat te bekijken. Deze optionele stap staat los van de SDK-tests.

Geef `--protocol-era modern` mee om het protocol van deze les te testen. Start een
gecompileerde DLL in plaats van `dotnet run` , zodat de build-uitvoer niet op
de verbinding verschijnt. Als je registry de vastgelegde Inspector-versie niet
bevat, gebruik dan de bijbehorende broncoderelease in plaats van een oudere versie.

Volg de [handleiding voor het bouwen van Inspector uit de broncode](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
tot en met de versiecontrole. In die PowerShell-sessie bevat `$inspector` het
absolute pad naar het gebouwde CLI-bestand. Ga terug naar de hoofdmap van deze repository,
vraag vervolgens de tools van de eerste server op en roep `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

aan. De lijst bevat `add`; de aanroep geeft de tekst `Sum 6`terug. Start voor HTTP eerst het
HTTP-voorbeeld en vervang de argumenten voor het uitvoerbare bestand en de DLL door
`http://127.0.0.1:3001/mcp --transport http`. Gebruik de toolnaam `add_numbers`;
het resultaat is de tekst `6`. De JSON-uitvoer van de CLI verpakt de toolgegevens in `result`.
Deze opdrachten controleren de interactieve Inspector-gebruikersinterface niet.

## Scan op native afhankelijkheden

Gebruik dezelfde PowerShell-sessie als in stap 1 om de projecten en de pakketten
waarvan ze afhankelijk zijn te controleren:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Lees zowel de uitvoer van de scanner als de exitcode. Een geslaagde opdracht kan
nog steeds kwetsbare pakketten melden; een niet-beschikbare bron van beveiligingsadviezen betekent niet dat
de scan schoon is.

## Controleer je begrip

Waarom voert de gesimuleerde modelaanroep de tool niet uit? De test wordt uitgevoerd zonder
interactieve goedkeuring, dus wijst de client de voorgestelde aanroep af.

## Samenvatting en volgende stap

De lokale controles verbinden een echte client met de voorbeelden zonder een live
model aan te roepen. Ga terug naar [Testen en debuggen](../../08-testing/README.md) om
een controle voor je eigen server te kiezen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->