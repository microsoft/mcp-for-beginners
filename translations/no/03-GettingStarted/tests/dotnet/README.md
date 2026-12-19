# Test .NET-eksemplene lokalt

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den bruker det offisielle C# SDK 2.4.1.

## Dette lærer du

Bruk denne valgfrie referansen på mellomnivå sammen med
[Testing og feilsøking](../../08-testing/README.md).
Den inngår i leksjonens anslag på 45–90 minutter, oppsett ikke medregnet.
Du bygger eksemplene, kjører én lokal kontroll på tvers av fem servere og skiller et
verktøyresultat fra en test av en aktiv modell.

## Forutsetninger

Fullfør [den første .NET-serveren](../../01-first-server/solution/dotnet/README.md).
For en oppfriskning av klienter, verktøy og transporter, se
[Grunnleggende konsepter](../../../01-CoreConcepts/README.md).
Bruk en fullstendig klone av repositoriet, PowerShell 7 og
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(kjøretid 10.0.15). Kjøretidsmiljøet alene er ikke nok til å bygge eksemplene.

Hvis SDK-et ikke er installert i `PATH`, angir du `DOTNET_HOST_PATH` til den `dotnet`
kjørbare filen og `DOTNET_ROOT` til installasjonskatalogen.

## Slik fungerer kontrollen

En *røyketest* kontrollerer noen få viktige operasjoner fra start til slutt. Denne starter
de kompilerte Debug-samlingene (DLL-filer), finner funksjonene til hver server og
kaller verktøyene. En lokal stand-in svarer på modellforespørselen; ingen sky-
legitimasjon er nødvendig.

## Bygg og kjør

### Trinn 1: Bygg eksemplene

Kjør denne PowerShell-blokken fra repositoriets rot:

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

### Trinn 2: Kjør røyktesten

Kjør følgende i samme terminal:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

De to siste linjene i en vellykket kjøring er:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Hvis PowerShell ikke finner et SDK, kjør `& $dotnet --list-sdks` og se etter
`10.0.404`. Hvis en DLL mangler, kjør trinn 1 på nytt fra repositoriets rot:
kjørerprogrammet leter etter `bin/Debug/net10.0`, ikke en Release-build.

## Hva testene dekker

Klienten ber om `2026-07-28` uten å gå tilbake til en eldre versjon.
Den bruker `server/discover` til å finne ut hva hver server støtter, `tools/list`
til å vise verktøyene sine og `tools/call` til å kalle hvert av dem. Testene kontrollerer også
resultattyper, hurtigbufferinformasjon, stabil rekkefølge og den ustøttede
versjonsfeilen (`-32022`). HTTP-forespørsler inneholder sin egen rutingsinformasjon;
de trenger ikke et eldre initialiseringshåndtrykk eller en øktoverskrift.

Enhetstester for aritmetikk kontrollerer kalkulatoren direkte, også primtall
og divisjon med null. Den grunnleggende klienten må skrive ut `Result: Sum 4`. For
modellklienten ber stand-in-en om å kalle `add`; uten interaktiv godkjenning
avviser klienten kallet før det sendes til MCP-serveren.

Kjøreren kompilerer også den faktiske `02-client/client_example_csharp.cs`
i et midlertidig prosjekt og kjører den mot den ekte stdio-serveren.

Tre kontrakttester fastslår SDK-atferd som en versjonsoppgradering kan endre.
Hver av dem kjører en server og klient i prosessen og leser JSON på ledningen:

- **Protokollbinding.** En klient med `McpClientOptions.ProtocolVersion` satt til
  `2026-07-28` sender denne versjonen i hver forespørsels `_meta`. Mot en server
  som bare støtter `2025-11-25`, feiler den i stedet for å falle tilbake til
  `initialize`.
- **Nullbar strukturert utdata.** Et `null` medlem som verktøyets utdata-
  skjema krever, skrives som `null`, og et skalar `null` resultat blir
  godtatt. Et skjema som ikke tillater `null` avviser det.
- **Merket innhold.** Innhold `annotations` (målgruppe og prioritet) og
  ressurskobling `icons` går tur-retur. En ukjent målgrupperolle avvises.

Kontrollene for nullbarhet og merket innhold feiler med C# SDK 2.4.0, som utelot
obligatoriske `null` medlemmer og returnerte `-32603` for merket innhold. Versjon
2.4.1 rettet begge deler.

Disse serverne annonserer verktøy, ikke ressurser eller ledetekster. Testpakken kontrollerer ikke
aktive skykall, Docker, utrulling, interaktive redigeringsprogrammer eller innebygd
kompilering på forhånd (bygging av en frittstående kjørbar fil).
Ingen legitimasjon eller betalingstjenester er nødvendig.

## Kontroller med Inspector CLI

Hvis du vil inspisere et enkelt resultat selv, bruker du Node.js 26.14.0 LTS og
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Dette valgfrie trinnet er atskilt fra SDK-testene.

Send `--protocol-era modern` for å teste protokollen i denne leksjonen. Start en
kompilert DLL i stedet for `dotnet run` , slik at byggeutdata ikke vises
på forbindelsen. Hvis registeret ditt ikke har den fastlåste Inspector-
versjonen, bruker du den tilsvarende kildekodeutgivelsen i stedet for en eldre versjon.

Følg [veiledningen for å bygge Inspector fra kildekoden](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
frem til versjonskontrollen. I den PowerShell-økten `$inspector` inneholder
den absolutte banen til den bygde CLI-filen. Gå tilbake til roten av dette repositoriet,
og vis deretter verktøyene på den første serveren og kall `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Oppføringen inneholder `add`; kallet returnerer tekst `Sum 6`. For HTTP starter du
HTTP-eksemplet først og erstatter argumentene for den kjørbare filen og DLL-en med
`http://127.0.0.1:3001/mcp --transport http`. Bruk verktøynavnet `add_numbers`;
resultatteksten er `6`. CLI-ens JSON-utdata pakker verktøydataene inn i `result`.
Disse kommandoene kontrollerer ikke det interaktive Inspector-grensesnittet.

## Skanning av opprinnelige avhengigheter

Hvis du vil kontrollere prosjektene og pakkene de er avhengige av, bruker du den samme
PowerShell-økten som i trinn 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Les skannerutdataene så vel som avslutningskoden. En vellykket kommando kan
likevel rapportere sårbare pakker; en utilgjengelig kilde for sikkerhetsråd betyr ikke at skanningen er
ren.

## Kontroller forståelsen din

Hvorfor kjører ikke det simulerte modellkallet verktøyet? Testen kjøres uten
interaktiv godkjenning, så klienten avviser det foreslåtte kallet.

## Oppsummering og neste steg

De lokale kontrollene kobler en ekte klient til eksemplene uten å kalle en aktiv
modell. Gå tilbake til [Testing og feilsøking](../../08-testing/README.md) for å
velge en kontroll for din egen server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->