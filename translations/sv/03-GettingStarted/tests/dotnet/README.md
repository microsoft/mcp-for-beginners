# Testa .NET-exemplen lokalt

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den använder det officiella C# SDK 2.4.1.

## Det här får du lära dig

Använd den här valfria referensen på mellannivå tillsammans med
[Testning och felsökning](../../08-testing/README.md).
Den ingår i lektionens uppskattade tidsåtgång på 45–90 minuter, exklusive installation.
Du bygger exemplen, kör en lokal kontroll mot fem servrar och skiljer ett
verktygsresultat från ett test av en aktiv modell.

## Förkunskaper

Gå igenom [Den första .NET-servern](../../01-first-server/solution/dotnet/README.md).
Se
[Grundläggande begrepp](../../../01-CoreConcepts/README.md).
Använd en fullständig klon av lagringsplatsen, PowerShell 7 och
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(körningsmiljön 10.0.15). Enbart körningsmiljön räcker inte för att bygga exemplen.

Om SDK:t inte finns på `PATH`, anger du `DOTNET_HOST_PATH` till dess `dotnet`
körbara fil och `DOTNET_ROOT` till dess installationskatalog.

## Så fungerar kontrollen

Ett *snabbtest* kontrollerar några viktiga åtgärder från början till slut. Det här testet startar
de kompilerade Debug-sammansättningarna (DLL-filer), identifierar varje servers funktioner och
anropar dess verktyg. En lokal ersättare besvarar modellbegäran; inga autentiseringsuppgifter för molntjänster
behövs.

## Bygg och kör

### Steg 1: Bygg exemplen

Kör det här PowerShell-blocket från lagringsplatsens rotkatalog:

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

### Steg 2: Kör snabbtestet

Kör följande i samma terminal:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

De två sista raderna vid en lyckad körning är:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Om PowerShell inte hittar någon SDK kör du `& $dotnet --list-sdks` och letar efter
`10.0.404`. Om en DLL saknas kör du steg 1 igen från lagringsplatsens rotkatalog:
körprogrammet letar efter `bin/Debug/net10.0`, inte en Release-version.

## Vad testerna omfattar

Klienten begär `2026-07-28` utan att falla tillbaka till en äldre version.
Den använder `server/discover` för att ta reda på vad varje server stöder, `tools/list`
för att lista dess verktyg och `tools/call` för att anropa vart och ett. Testerna kontrollerar också
resultattyper, cacheinformation, konsekvent ordning och felet för versioner som inte stöds
versionsfelet (`-32022`). HTTP-begäranden innehåller sin egen routningsinformation;
de behöver ingen äldre initieringshandskakning eller sessionsrubrik.

Enhetstester för aritmetik kontrollerar kalkylatorn direkt, inklusive primtal
och division med noll. Grundklienten måste skriva ut `Result: Sum 4`. För
modellklienten begär ersättaren att anropa `add`. Utan interaktivt godkännande
avvisar klienten anropet innan det skickas till MCP-servern.

Körprogrammet kompilerar också den faktiska `02-client/client_example_csharp.cs`
i ett tillfälligt projekt och kör den mot den riktiga stdio-servern.

Tre kontraktskontroller fastställer SDK-beteenden som en versionsuppgradering kan ändra.
Var och en kör en server och klient i processen och läser JSON-data som skickas över nätverket:

- **Protokollversion.** En klient med `McpClientOptions.ProtocolVersion` inställt på
  `2026-07-28` skickar den versionen i varje begärans `_meta`. Mot en server
  som bara stöder `2025-11-25`misslyckas den i stället för att falla tillbaka till
  `initialize`.
- **Nullbart strukturerat utdata.** En `null` medlem som verktygets utdata
  schema kräver skrivs som `null`, och ett skalärt `null` resultat
  godkänns. Ett schema som inte tillåter `null` avvisar det.
- **Kommenterat innehåll.** Innehåll `annotations` (målgrupp och prioritet) samt
  resurslänk `icons` rundtrippas. En okänd målgruppsroll avvisas.

Kontrollerna av nullbara värden och kommenterat innehåll misslyckas med C# SDK 2.4.0, som tog bort
obligatoriska `null` medlemmar och returnerade `-32603` för kommenterat innehåll. Version
2.4.1 åtgärdade båda problemen.

De här servrarna annonserar verktyg, inte resurser eller promptar. Testsviten
kontrollerar inte aktiva molnanrop, Docker, distribution, interaktiva redigerare eller
publicering med inbyggd ahead-of-time-kompilering (byggande av en fristående körbar fil).
Inga autentiseringsuppgifter eller avgiftsbelagda tjänster krävs.

## Kontroller med Inspector CLI

Om du själv vill granska ett enskilt resultat använder du Node.js 26.14.0 LTS och
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Det här valfria steget är separat från SDK-testerna.

Skicka `--protocol-era modern` för att testa protokollet i den här lektionen. Starta en
kompilerad DLL i stället för `dotnet run` så att byggutdata inte visas
i anslutningen. Om ditt register inte innehåller den fastlåsta Inspector-versionen
använder du motsvarande källkodsversion i stället för en äldre version.

Följ [guiden för att bygga Inspector från källkod](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
fram till versionskontrollen. I den PowerShell-sessionen `$inspector` innehåller
den absoluta sökvägen till den byggda CLI-filen. Gå tillbaka till lagringsplatsens rotkatalog
och lista sedan den första serverns verktyg och anropa `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Listningen innehåller `add`; anropet returnerar text `Sum 6`. För HTTP startar du
HTTP-exemplet först och ersätter argumenten för körbar fil och DLL med
`http://127.0.0.1:3001/mcp --transport http`. Använd verktygsnamnet `add_numbers`;
dess resultattext är `6`. CLI:ns JSON-utdata omsluter verktygsdata i `result`.
De här kommandona kontrollerar inte det interaktiva Inspector-gränssnittet.

## Skanning av inbyggda beroenden

Om du vill kontrollera projekten och paketen de är beroende av använder du samma
PowerShell-session som i steg 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Läs skannerns utdata såväl som dess slutkod. Ett kommando kan lyckas men
ändå rapportera sårbara paket; om en rådgivningskälla inte är tillgänglig betyder det inte att skanningen är
ren.

## Kontrollera att du förstått

Varför kör det simulerade modell anropet inte verktyget? Testet körs utan
interaktivt godkännande, så klienten avvisar det föreslagna anropet.

## Sammanfattning och nästa steg

De lokala kontrollerna ansluter en riktig klient till exemplen utan att anropa en aktiv
modell. Gå tillbaka till [Testning och felsökning](../../08-testing/README.md) för att
välja en kontroll för din egen server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->