# .NET – første server

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Kør en lokal .NET-server, der eksponerer et additionsværktøj.

## Det lærer du

Start serveren over stdio, og undersøg dens værktøj.

## Forudsætninger

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Installer [Node.js 26.14.0 LTS](https://nodejs.org/).
Kør kommandoerne nedenfor fra denne mappe.
Gennemgå [lektionen om den første server](../../README.md).

SDK'et håndterer `server/discover`, versions- og funktionsmetadata for hver anmodning samt `resultType` felter. Den automatiserede test fastlåser protokolversionen, så den ikke lydløst kan falde tilbage til et ældre håndtryk.

## -1- Installer afhængighederne

```bash
dotnet restore
```

## -2- Kør eksemplet

```bash
dotnet run
```

Serveren bruger stdio-transporten: Den venter på en klient på stdin og skriver sine logmeddelelser til stderr. Tryk på `Ctrl+C` for at stoppe den.

## -3- Test eksemplet

Inspector starter sin egen kopi af serveren, så du behøver ikke lade den fra trin 2 køre. Kør følgende kommando:

Byg først, og start derefter den kompilerede server, så gendannelse af pakker eller byggeoutput ikke forstyrrer protokollen:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dette bør starte en webserver med et visuelt grænseflade, hvor du kan teste eksemplet.

Når serveren er tilsluttet, kan du prøve at få vist værktøjerne og køre `add`, med argumenterne 2 og 4 bør du se `Sum 6` i resultatet.

### Test i CLI-tilstand

Du kan starte den direkte i CLI-tilstand ved at køre følgende kommando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Listen bør indeholde `add` og dets heltalsargumenter `a` og `b`. Fuldstændige
svar indeholder protokolfelter såsom `resultType`, `ttlMs`, og
`cacheScope`. Serverlogge kan også blive vist på stderr.

> [!NOTE]
> C# metoden kaldes `Add`men MCP C# SDK'et offentliggør værktøjsnavne i snake_case, så værktøjet kaldes `add`.

Skriv følgende for at kalde et værktøj:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Værktøjsresultatet bør indeholde `Sum 3`.

> [!TIP]
> Læs mere om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatiseret protokoltest

Fra en fuld klon af repositoriet skal du følge [testvejledningen til .NET](../../../tests/dotnet/README.md). De bygger denne server og kontrollerer registrering, værktøjsliste, `add`, og afvisning af en protokolversion, der ikke understøttes.

Hvis dit npm-register ikke indeholder den fastlåste Inspector-udgivelse, forklarer de tilknyttede
testvejledninger, hvordan du bygger den fra kildekoden. Behold
`--protocol-era modern` for at undgå CLI'ens ældre standardindstilling.

## Fejlfinding

Hvis Inspector ikke kan starte serveren, skal du kontrollere, at `dotnet build` blev gennemført, og at
den kompilerede DLL findes på stien vist ovenfor.

## Tjek din forståelse

Hvorfor skal du bygge, før du starter Inspector? Ved at starte den kompilerede server undgår du
at byggeoutput bliver skrevet til stdio-protokolstrømmen.

## Opsummering

Inspector starter serveren og kalder dens additionsværktøj over stdio.

## Hvad er det næste?

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->