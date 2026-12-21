# Kjør dette eksemplet

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Kjør en .NET-klient som kobler en modell til en lokal kalkulatorserver.

## Dette lærer du

Konverter MCP-verktøy til verktøydefinisjoner for modellen, og kjør et valgt verktøy.

## Forutsetninger

> [!NOTE]
> Distribuer en aktiv modell, for eksempel `gpt-5.1` i Microsoft Foundry, og konfigurer
> endepunktet, API-nøkkelen og distribusjonsnavnet.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Bruk en fullstendig klone av repositoriet, og kjør kommandoene fra denne katalogen. Forespørsler til leverandøren
kan medføre kostnader. Den faste regneprompten og verktøydefinisjonene
sendes til modellleverandøren. Bruk eksempler uten sensitive data hvis du endrer dem.
Argumenter for verktøykall skrives ut, så kontroller utdataene før du deler dem.

MCP-klienten låser protokollversjonen til `2026-07-28` slik at oppdagelse og metadata for hver forespørsel ikke stilltiende faller tilbake til en eldre håndtrykkprotokoll. OpenAI-klienten kaller modellen direkte; dette eksemplet bruker ikke serverinitiert MCP-sampling.

## Bygg serveren

Klienten starter den kompilerte .NET-serveren fra `02-client/solution/server`, så bygg den først:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Installer biblioteker

```sh
dotnet restore
```

Dette installerer OpenAI .NET-klienten og Model Context Protocol SDK.

## Kjør

```sh
dotnet run
```

Med en modell som velger `add` verktøyet, kontroller navnet og argumentene, og
skriv `y` for å godkjenne. Et avslag eller ikke-interaktiv inndata fører til at operasjonen avvises. Utdata
kan ligne på følgende; modellens valg og svar kan variere.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klienten viser serververktøyene, gir definisjonene deres til modellen
og skriver ut resultatet når modellen velger et verktøy. Dette eksemplet sender ikke
verktøyresultatet tilbake til modellen for et nytt svar.

## Test uten skylegitimasjon

Følg [instruksjonene for .NET-testing](../../../tests/dotnet/README.md). Testpakken starter et lokalt endepunkt for en modellstubb, kontrollerer den genererte verktøydefinisjonen og bekrefter at et ikke-interaktivt verktøykall avvises. Den foretar ingen skykall og krever ingen legitimasjon.

Kjøring mot Microsoft Foundry krever legitimasjon og en aktiv distribusjon.
Modellstubben validerer ikke skytillatelser eller tilgjengeligheten til modellen.

## Feilsøking

Hvis klienten ikke kan starte serveren, må du kontrollere at `dotnet build` ble fullført i
serverkatalogen. Ved feil fra leverandøren må du kontrollere endepunktet, distribusjonsnavnet
og API-nøkkelen i samme terminal. Ikke del nøkkelen.

## Sjekk hva du har lært

Bekrefter den frakoblede modellstubben tilgang til skydistribusjonen din? Nei. Den tester
klienten og MCP-serveren uten å sende en forespørsel til skyen.

## Oppsummering

Klienten gir modellen MCP-verktøydefinisjoner og kaller serveren.

## Neste steg

Fortsett med [å bruke en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->