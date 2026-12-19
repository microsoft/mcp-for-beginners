# C# kalkulator over HTTP

Denne leksjonen tar for seg [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(kjøretid 10.0.15) og en fullstendig klone av repositoriet. Et SDK er et sett med verktøy og
biblioteker for å bygge programvare. Den automatiserte testen deler en hjelper med
Modul 03, så det er ikke nok å kopiere bare denne katalogen.

Dette er ett alternativ i [praktisk implementasjonsleksjon](../../README.md),
anslått til 60–120 minutter, utenom oppsett og nedlastinger. Fullfør først
[første server](../../../03-GettingStarted/01-first-server/README.md) leksjon
og lær hvordan du kjører et .NET-prosjekt.
Du kjører kalkulatoren over HTTP, kaller verktøyene og identifiserer
hvilke ekstra kontroller som trengs for ekstern tilgang.

I motsetning til en server som startes over standard inn/ut (`stdio`), lytter dette eksemplet
lokalt over HTTP. En nettverkstransport gjør ikke i seg selv en server
trygg å eksponere eksternt.

Dette `src/Calculator` prosjektet gjenbruker den tidligere prøvens aritmetiske verktøy
og legger til `next_five_prime_numbers`. Den bruker `ModelContextProtocol.AspNetCore`
til å håndtere HTTP-forespørsler. Hjelperen for primtallskontroll er privat i stedet for
eksponert som et verktøy. Primtallsverktøyet godtar starttall opp til 1 000 000; større verdier gir en verktøyfeil.
Negative inndata starter søket ved 2.
Hver forespørsel kontrollerer maksimalt 1 000 kandidater og støtter kansellering, slik at
ekstreme inndata ikke kan føre til et ubegrenset søk.

Aspire [Aspire](https://aspire.dev/get-started/what-is-aspire/) prosjektene
orkestrerer den lokale serveren og tilbyr et dashbord. Aspire er ikke nødvendig
for å kjøre kalkulatoren direkte.

Oppdagelse lar en klient finne ut hva serveren støtter. SDK-et håndterer
oppdagelse og uavhengige forespørsler: hver forespørsel inneholder protokolldetaljer og
de nødvendige HTTP `Mcp-Method`/`Mcp-Name` -overskriftene. En overskrift er informasjon
som er knyttet til en HTTP-forespørsel. Den gjeldende protokollen oppretter ikke en
sesjon på tilkoblingsnivå.

## Bygg og test uten Azure

Fra rotkatalogen til repositoriet:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testene kontrollerer aritmetikken og bruker en offisiell SDK-klient over loopback-HTTP,
som forblir på maskinen din. De oppdager serveren, lister opp og kaller hvert
verktøy og kontrollerer feil og HTTP-overskrifter. De kontrollerer også cachefelter, som
beskriver om en klient kan gjenbruke et resultat. Serveren eksponerer ikke
ressurser eller ledetekster.

Testpakken starter `Calculator` direkte, starter deretter Aspire AppHost og
gjentar kontrollene via den tildelte HTTP-adressen.

Hvis du bruker et portabelt SDK, setter du `DOTNET_HOST_PATH` til den kjørbare filen, `DOTNET_ROOT` til installasjonskatalogen og legger denne katalogen først i den gjeldende prosessens `PATH`. Aspire-underprosesser starter `dotnet`; `DOTNET_ROOT` alene velger ikke SDK-kjørbarfilen. Ikke endre den systemomfattende `PATH`.

Forventet sammendrag:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Hvis du vil kjøre bare kalkulatoren uten Aspire, bruker du denne kommandoen fra denne katalogen:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Standardadressen er `http://127.0.0.1:5058/mcp`. Serveren godtar bare
konfigurerte lokale vertsnavn og adresser. En `Origin` overskrift identifiserer
skjemaet, verten og porten til siden som startet en nettleserforespørsel. En forespørsel
kan utelate `Origin`; hvis den oppgis, må den samsvare med forespørselens skjema og
adresse. Dette er en lokal demo uten autentisering. Før ekstern distribusjon må du legge til
autorisasjon og
en egnet opprinnelsespolicy. Sett `AllowedHosts` til vertsnavnet for distribusjonen din
i stedet for `*`.

Hold terminalen åpen mens du tester, og trykk Ctrl+C for å stoppe serveren. Hvis
porten er opptatt, stopp den andre prosessen eller konfigurer en annen
loopback-port, og bruk deretter samme port i klienten. Hvis byggingen rapporterer
en SDK-feil, kontroller `dotnet --list-sdks` at du har nødvendig SDK.

## Start serveren lokalt

1. I en terminal går du til `04-PracticalImplementation/samples/csharp` katalogen.
1. Kjør følgende kommando for å starte serveren:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profilen `http` krever ikke et HTTPS-sertifikat. Hvis du i stedet vil bruke standard `https` profilen, må du først stole på .NET-utviklingssertifikatet med `dotnet dev-certs https --trust`.

1. Åpne Aspire-dashbordet ved hjelp av påloggingslenken som skrives ut i terminalen.
   I listen **Ressurser** merker du deg endepunkt-URL-en til `calc-mcp`. Porten
   kan være forskjellig fra porten til den frittstående serveren.

   ![Skjermbilde av Aspire-dashbordet som viser den kjørende kalkulatoren og endepunktet.](../../../../../translated_images/no/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Test Streamable HTTP med MCP Inspector

Bruk [Node.js 26.14.0](https://nodejs.org/) og
[Inspector CLI bygget fra kildekoden](../../README.md#inspector-cli-setup). Når den
frittstående kalkulatoren kjører, åpner du en ny PowerShell-terminal, angir
`INSPECTOR_CLI` som beskrevet i dette oppsettet, og kjører:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Oppføringen inneholder fem verktøy; primtallskallet returnerer `[11,13,17,19,23]`.
Bruk det faktiske endepunktet fra dashbordet og legg til `/mcp` i stedet hvis du tester Aspire
. Hvis tilkoblingen mislykkes, må du kontrollere at serveren kjører og at
porten stemmer.

## Test med GitHub Copilot Chat i VS Code

Mens den frittstående serveren kjører, velger du Copilot-harnessen i VS Code.
Kjør **Chat: Åpne tilpasninger**, velg **MCP-servere**, og deretter **Legg til server**.
Velg en HTTP-server og skriv inn `http://127.0.0.1:5058/mcp`. Velg
arbeidsområdets rot `.mcp.json` som plassering hvis du får valget, eller **Global** >
**Copilot Global** for din personlige konfigurasjon.

Du kan også legge til denne oppføringen i `mcpServers` objektet i arbeidsområdets rot
`.mcp.json` eller Copilot-brukerkonfigurasjonen. Behold eventuelle eksisterende oppføringer;
se [konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for filplasseringer og oppsett:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Den eldre `.vscode/mcp.json` bruker det editoradministrerte `servers` formatet for
lokal kompatibilitet; kvalifiserte definisjoner kan videresendes til Copilot, men
Copilot-harnessen leser ikke denne filen direkte.

Be Copilot i chatten om «3 primtall etter 6780», og godkjenn verktøykallet hvis du
blir bedt om det. Kontroller de returnerte verdiene: verktøyet returnerer fem primtall, så
assistenten må velge de tre første. Hvis verktøyet ikke er tilgjengelig, kontroller
at serveren kjører, og undersøk serverstatusen i **MCP-servere**.
Det at du bare legger til en konfigurasjon, bekrefter ikke at et verktøykall fungerer.
Du kan også be om sju primtall etter 111 eller spørre hvordan 24 kjærligheter
kan fordeles likt mellom tre barn, og undersøke hvilke verktøy assistenten bruker.

## Vurder distribusjon til Azure

De lokale testene distribuerer ikke til Azure og tester ikke aktive skykall. Distribusjon
kan medføre kostnader. Konfigurer autorisasjon før du gjør denne demoen offentlig
tilgjengelig, og verifiser skyatferd separat.

Den inkluderte `azure.yaml` beskriver en Azure Container Apps-distribusjon, men
det lokale eksemplet tilbyr ikke ekstern autentisering eller autorisasjon.
Ikke publiser det som det er, eller bruk en eksempel-URL for distribusjon som din egen. Følg
den [sjekklisten for ekstern distribusjon](../../README.md#secure-a-remote-deployment),
konfigurer og verifiser tilgangskontroller, og planlegg opprydding av ressurser før
klargjøring.

## Hva nå?

**Kontroller:** Gir en HTTP-adresse en oppringer tillatelse til å bruke disse verktøyene? Nei.
HTTP frakter forespørslene; en server som er tilgjengelig eksternt, må også
autentisere oppringere og autorisere handlingene deres.

HTTP-serveren eksponerer aritmetiske verktøy lokalt; HTTP alene sikrer dem ikke
for eksterne brukere. Gå tilbake til [leksjonsøvelsen](../../README.md#exercise)
eller fortsett til [anbefalte fremgangsmåter](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->