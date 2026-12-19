# Test .NET-eksemplerne lokalt

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den bruger det officielle C# SDK 2.4.1.

## Det lærer du

Brug denne valgfrie reference på mellemniveau sammen med
[Test og fejlfinding](../../08-testing/README.md).
Den indgår i lektionens estimat på 45–90 minutter, eksklusive opsætning.
Du bygger eksemplerne, kører én lokal kontrol på tværs af fem servere og skelner mellem et
værktøjsresultat og en test af en aktiv model.

## Forudsætninger

Gennemfør [den første .NET-server](../../01-first-server/solution/dotnet/README.md).
Hvis du vil genopfriske klienter, værktøjer og transportmekanismer, kan du se
[Grundlæggende begreber](../../../01-CoreConcepts/README.md).
Brug en fuld klon af lageret, PowerShell 7 og
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Runtimen alene kan ikke bygge eksemplerne.

Hvis SDK'et ikke er på `PATH`, skal du indstille `DOTNET_HOST_PATH` til dens `dotnet`
eksekverbare fil og `DOTNET_ROOT` til dens installationsmappe.

## Sådan fungerer kontrollen

En *smoketest* kontrollerer nogle få vigtige operationer fra start til slut. Denne test starter
de kompilerede Debug-assemblies (DLL'er), finder funktionerne på hver server og
kalder dens værktøjer. En lokal stand-in besvarer modelanmodningen; der kræves ingen cloud-
legitimationsoplysninger.

## Byg og kør

### Trin 1: Byg eksemplerne

Kør denne PowerShell-blok fra lagerets rodmappe:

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

### Trin 2: Kør smoketesten

Kør følgende i den samme terminal:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

De sidste to linjer af en vellykket kørsel er:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Hvis PowerShell ikke kan finde et SDK, skal du køre `& $dotnet --list-sdks` og se efter
`10.0.404`. Hvis en DLL mangler, skal du køre trin 1 igen fra lagerets rodmappe:
kørselsprogrammet leder efter `bin/Debug/net10.0`, ikke en Release-build.

## Hvad testene dækker

Klienten anmoder om `2026-07-28` uden at falde tilbage til en ældre version.
Den bruger `server/discover` til at finde ud af, hvad hver server understøtter, `tools/list`
til at vise dens værktøjer og `tools/call` til at kalde hvert af dem. Testene kontrollerer også
resultattyper, cacheoplysninger, gentagelig rækkefølge og den fejl, der opstår ved en ikke-understøttet
versionsfejl (`-32022`). HTTP-anmodninger indeholder deres egne routingoplysninger;
de kræver ikke et ældre initialiseringshåndtryk eller en sessionsheader.

Enhedstest af aritmetik kontrollerer lommeregneren direkte, herunder primtal
og division med nul. Den grundlæggende klient skal udskrive `Result: Sum 4`. For
modelklienten beder stand-in-modellen om at kalde `add`; uden interaktiv godkendelse
afviser klienten kaldet, før det sendes til MCP-serveren.

Kørselsprogrammet kompilerer også den faktiske `02-client/client_example_csharp.cs`
i et midlertidigt projekt og kører den mod den rigtige stdio-server.

Tre kontrakttjek fastlåser SDK-adfærd, som en versionsopgradering kan ændre.
Hvert tjek kører en server og klient i processen og læser JSON-dataene på ledningen:

- **Protokolfastlåsning.** En klient med `McpClientOptions.ProtocolVersion` sat til
  `2026-07-28` sender den version i hver anmodnings `_meta`. Mod en server
  der kun understøtter `2025-11-25`, fejler den i stedet for at falde tilbage til
  `initialize`.
- **Nullable struktureret output.** Et `null` medlem, som værktøjets output
  skema kræver, skrives som `null`, og et skalart `null` resultat
  accepteres. Et skema, der ikke tillader `null` afviser det.
- **Kommenteret indhold.** Indhold `annotations` (målgruppe og prioritet) samt
  ressourcelink `icons` rundturskonverteres. En ukendt målgrupperolle afvises.

Kontrollene af nullable og kommenteret indhold fejler med C# SDK 2.4.0, som udelod
obligatoriske `null` medlemmer og returnerede `-32603` for kommenteret indhold. Version
2.4.1 løste begge problemer.

Disse servere annoncerer værktøjer, ikke ressourcer eller prompts. Testpakken
kontrollerer ikke aktive cloud-kald, Docker, udrulning, interaktive editorer eller
publicering med ahead-of-time-kompilering (opbygning af en selvstændig eksekverbar fil).
Der kræves ingen legitimationsoplysninger eller betalingstjenester.

## Kontrol med Inspector CLI

Hvis du selv vil inspicere et enkelt resultat, skal du bruge Node.js 26.14.0 LTS og
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Dette valgfrie trin er adskilt fra SDK-testene.

Videregiv `--protocol-era modern` for at teste protokollen i denne lektion. Start en
kompileret DLL i stedet for `dotnet run` så buildoutput ikke vises
på forbindelsen. Hvis dit register ikke har den fastlåste Inspector-version,
skal du bruge den tilsvarende kildekodeudgivelse i stedet for en ældre version.

Følg [vejledningen til at bygge Inspector fra kildekoden](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
indtil versionskontrollen. I den PowerShell-session `$inspector` indeholder
den absolutte sti til den byggede CLI-fil. Gå tilbage til rodmappen for dette lager,
og vis derefter det første servers værktøjer, og kald `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Listen indeholder `add`; kaldet returnerer teksten `Sum 6`Ved HTTP skal du først starte
HTTP-eksemplet og erstatte argumenterne for den eksekverbare fil og DLL'en med
`http://127.0.0.1:3001/mcp --transport http`Brug værktøjsnavnet `add_numbers`;
resultatteksten er `6`CLI'ens JSON-output omslutter værktøjsdataene i `result`.
Disse kommandoer kontrollerer ikke den interaktive Inspector-brugerflade.

## Scanning af native afhængigheder

Hvis du vil kontrollere projekterne og de pakker, de afhænger af, skal du bruge den samme
PowerShell-session som i trin 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Læs scannerens output såvel som dens afslutningskode. En vellykket kommando kan
stadig rapportere sårbare pakker; en utilgængelig kilde til sikkerhedsadvarsler er ikke en
ren scanning.

## Tjek din forståelse

Hvorfor kører det mockede modelkald ikke værktøjet? Testen kører uden
interaktiv godkendelse, så klienten afviser det foreslåede kald.

## Opsummering og næste trin

De lokale kontroller forbinder en rigtig klient med eksemplerne uden at kalde en aktiv
model. Gå tilbage til [Test og fejlfinding](../../08-testing/README.md) for at
vælge en kontrol til din egen server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->