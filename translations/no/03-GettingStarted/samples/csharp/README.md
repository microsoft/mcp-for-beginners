# Grunnleggende kalkulatortjeneste for MCP

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Denne tjenesten tilbyr grunnleggende kalkulatoroperasjoner gjennom Model Context Protocol (MCP). Den er laget som et enkelt eksempel for nybegynnere som lærer om MCP-implementeringer.

Du finner mer informasjon i [C# SDK-en](https://github.com/modelcontextprotocol/csharp-sdk)

## Dette lærer du

Koble en vert til en lokal kalkulator, og undersøk resultatet fra et verktøy.

## Forutsetninger og automatiserte tester

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (kjøretidsversjon 10.0.15). Følg [instruksjonene for .NET-testing](../../tests/dotnet/README.md) for å bygge eksemplet og kjøre aritmetiske enhetstester og en streng `2026-07-28` stdio-røyketest.
Se gjennom [leksjonen om den første serveren](../../01-first-server/README.md).

SDK-en håndterer oppdagelse, metadata for hver forespørsel og resultatomslag. Røyketesten kaller hvert verktøy og bekrefter at divisjon med null returnerer en verktøyfeil.

## Funksjoner

Denne kalkulatortjenesten tilbyr følgende funksjoner:

1. **Grunnleggende aritmetiske operasjoner**:
   - Addisjon av to tall
   - Subtraksjon av ett tall fra et annet
   - Multiplikasjon av to tall
   - Divisjon av ett tall med et annet (med kontroll for divisjon med null)

## Konfigurasjon

Følg [VS Code-leksjonen](../../04-vscode/README.md)
for å legge til en **Kommando (stdio)** server. Bruk `dotnet run --project` etterfulgt av
den absolutte banen til `03-GettingStarted/samples/csharp/src/calculator.csproj`
i arbeidskopien din. Sett banen i anførselstegn hvis den inneholder mellomrom.

Den følgende konfigurasjonen som administreres av redigeringsprogrammet, er for det utdaterte Local
-harnesset. Inndataprompten kan ikke videresendes til Copilot. Se
[konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
før du bruker den på nytt.

1. **Konfigurer en eldre MCP-server**:
   - Åpne arbeidsområdet ditt i VS Code.
   - Opprett en `.vscode/mcp.json` fil i arbeidsområdemappen for å konfigurere MCP-servere. Eksempel på konfigurasjon:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Du blir bedt om å angi roten til GitHub-repositoriet, som du kan hente fra kommandoen, `git rev-parse --show-toplevel`.

## Bruke tjenesten

Tjenesten eksponerer følgende API-endepunkter gjennom MCP-protokollen:

- `add(numberA, numberB)`: Legg sammen to tall
- `subtract(numberA, numberB)`: Trekk det andre tallet fra det første
- `multiply(numberA, numberB)`: Multipliser to tall
- `divide(numberA, numberB)`: Del det første tallet med det andre (med kontroll for divisjon med null)
- `is_prime(number)`: Sjekk om et tall er et primtall

## Test med Github Copilot Chat i VS Code

1. Prøv å sende en forespørsel til tjenesten ved hjelp av MCP-protokollen. Du kan for eksempel spørre:
   - «Legg sammen 5 og 3»
   - «Trekk 10 fra 4»
   - «Multipliser 6 og 7»
   - «Del 8 på 2»
   - «Er 37854 et primtall?»
2. Velg verktøyene til den konfigurerte kalkulatorserveren i Copilot. Se gjennom
   detaljene for verktøykallet og resultatet for å bekrefte at verktøyet ble kjørt.


## Containerbasert versjon

Den foregående løsningen er flott når du har .NET SDK installert og alle avhengighetene er på plass. Hvis du vil dele løsningen eller kjøre den i et annet miljø, kan du imidlertid bruke den containerbaserte versjonen.

1. Start Docker, og kontroller at det kjører.
1. Gå til mappen fra en terminal `03-GettingStarted\samples\csharp\src` 
1. Kjør følgende for å bygge et lokalt Docker-avtrykk for kalkulatortjenesten:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Det er valgfritt å publisere et avtrykk, og det krever et register og passende tilgang.
Det lokale eksemplet krever ingen opplasting.

## Bruk den Docker-baserte versjonen med eldre konfigurasjon

Følgende `servers` og `envFile` eksempel administreres av redigeringsprogrammet og er ikke en
innebygd Copilot-konfigurasjon. For en ny Copilot-økt legger du til kommandoen
`docker run --rm -i mcp-calculator` ved hjelp av **MCP: Legg til server** i stedet.

1. I `.vscode/mcp.json` filen erstatter du serverkonfigurasjonen med følgende:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Flagget `--rm` fjerner containeren når den stopper, og `-i` holder
   standardinngangen åpen for MCP-meldinger. Det siste argumentet er det lokale avtrykket.

## Test den Docker-baserte versjonen

I den eldre konfigurasjonen som administreres av redigeringsprogrammet starter du serveren med
**Start** handlingen. I en Copilot-økt bruker du den konfigurerte kommandoen i stedet.
Be deretter kalkulatoren utføre en operasjon, og undersøk resultatet fra verktøyet.

## Feilsøking

Hvis serveren ikke starter, kontrollerer du prosjektbanen og den valgte .NET SDK-en.
For containeralternativet må du kontrollere at Docker kjører, og at det lokale avtrykket
ble bygget uten feil.

## Sjekk hva du har lært

Hvorfor bruker Docker-kommandoen `-i`? Den holder standardinngangen åpen for MCP
meldinger.

## Oppsummering

Den lokale kalkulatoren tilbyr verktøy for aritmetikk og primtallskontroll via stdio.

## Neste steg

Fortsett med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->