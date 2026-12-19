# Første .NET-server

Denne leksjonen følger [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Kjør en lokal .NET-server som tilbyr et addisjonsverktøy.

## Dette lærer du

Start serveren over stdio, og undersøk verktøyet.

## Forutsetninger

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). For Inspector 2.18.0 installerer du [Node.js 26.14.0 LTS](https://nodejs.org/).
Kjør kommandoene nedenfor fra denne katalogen.
Gå gjennom leksjonen om [den første serveren](../../README.md).

SDK-et håndterer `server/discover`, versjons- og funksjonsmetadata for hver forespørsel, og `resultType` felter. Den automatiserte testen låser protokollversjonen, slik at den ikke i det stille kan falle tilbake til en eldre håndtrykkversjon.

## -1- Installer avhengighetene

```bash
dotnet restore
```

## -2- Kjør eksempelet

```bash
dotnet run
```

Serveren bruker stdio-transporten: Den venter på en klient på stdin og skriver loggmeldingene sine til stderr. Trykk på `Ctrl+C` for å stoppe den.

## -3- Test eksempelet

Inspector starter sin egen kopi av serveren, så du trenger ikke å la serveren fra trinn 2 kjøre. Kjør følgende kommando:

Bygg først, og start deretter den kompilerte serveren, slik at gjenoppretting av pakker eller byggeutdata ikke forstyrrer protokollen:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dette skal starte en webserver med et visuelt grensesnitt der du kan teste eksempelet.

Når serveren er tilkoblet, kan du prøve å liste opp verktøy og kjøre `add`, med argumentene 2 og 4. Da skal du se `Sum 6` i resultatet.

### Testing i CLI-modus

Du kan starte den direkte i CLI-modus ved å kjøre følgende kommando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Listen skal inneholde `add` og heltallsargumentene `a` og `b`. Fullstendige
svar inkluderer protokollfelter som `resultType`, `ttlMs`, og
`cacheScope`. Serverlogger kan også vises på stderr.

> [!NOTE]
> C# metoden kalles `Add`, men MCP C# SDK-et publiserer verktøynavn i snake_case, så verktøyet kalles `add`.

Slik kaller du et verktøy:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Verktøyresultatet skal inneholde `Sum 3`.

> [!TIP]
> Les mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatisert protokolltest

Fra en fullstendig klonet kopi av repositoriet følger du [testinstruksjonene for .NET](../../../tests/dotnet/README.md). De bygger denne serveren og kontrollerer oppdagelse, verktøyoppføring, `add`, og avvisning av en protokollversjon som ikke støttes.

Hvis npm-registeret ditt ikke inneholder den fastlåste Inspector-utgaven, forklarer de lenkede
testinstruksjonene hvordan du bygger den fra kildekoden. Behold
`--protocol-era modern` for å unngå CLI-ens eldre standardverdi.

## Feilsøking

Hvis Inspector ikke kan starte serveren, kontroller at `dotnet build` er fullført, og at
den kompilerte DLL-filen finnes på banen som vises ovenfor.

## Sjekk hva du har lært

Hvorfor bør du bygge før du starter Inspector? Når du starter den kompilerte serveren, unngår du å
skrive byggeutdata til stdio-protokollstrømmen.

## Oppsummering

Inspector starter serveren og kaller addisjonsverktøyet over stdio.

## Neste steg

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->