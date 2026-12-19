# Kalkulator for innholdssikkerhet

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 og
LangChain4j 1.24.1. MCP-klienten velger uttrykkelig `2026-07-28`, uten
tilbakefall til eldre løsninger.

Dette er en avansert, valgfri del av den
[praktiske implementasjonsleksjonen](../../../README.md), beregnet til 60–120
minutter, utenom oppsett, nedlastinger og klargjøring av skytjenester. Du bør være
komfortabel med Java, å kjøre en HTTP MCP-server og miljøvariabler.
Frakoblede tester krever ingen Azure-ressurser; webøvelsen krever en Microsoft
Foundry-modellutrulling, en Azure Content Safety-ressurs og en kjørende
kalkulators server. Skytjenester kan medføre kostnader.

Du følger en ledetekst gjennom filtrering, en modell og et kalkulatorverktøy, og
identifiserer hvilke kontroller som ikke erstatter autentisering eller autorisasjon.
LangChain4j er et Java-bibliotek som kobler modellen til MCP-klienten. Et
endepunkt er adressen programmet bruker for å nå en tjeneste. En modell
utrulling er en modell som er gjort tilgjengelig ved et tjenesteendepunkt.

## Systemarkitektur

Dette prosjektet demonstrerer en webapplikasjon som bruker kontroll av innholdssikkerhet før den sender brukerens ledetekster til en kalkulatortjeneste via Model Context Protocol (MCP).

![Sekvensdiagram som viser filtrering av ledetekster, kalkulatorkall og filtrering av svar.](../../../../../../translated_images/no/plant.b079fed84e945b7c.webp)

Trinnet «Vis advarsel» i diagrammet er ufullstendig når svaret er utrygt:
den viste sikkerhetsanalysen inkluderer også teksten i det flaggede svaret.

### Slik fungerer det

1. **Brukerinndata**: Brukeren skriver inn en beregningsforespørsel i webgrensesnittet
2. **Kontroll av innholdssikkerhet (Inndata)**: Ledeteksten analyseres av Azure Content Safety API
3. **Sikkerhetsavgjørelse (Inndata)**:
   - Hvis innholdet er trygt (alvorlighetsgrad < 2 i alle kategorier), går det videre til kalkulatoren
   - Hvis innholdet flagges som potensielt skadelig, stopper prosessen og viser en advarsel
4. **Kalkulatorintegrasjon**: Trygt innhold behandles av LangChain4j, som kommuniserer med MCP-kalkulators server
5. **Kontroll av innholdssikkerhet (Utdata)**: Botens svar analyseres av Azure Content Safety API
6. **Sikkerhetsavgjørelse (Utdata)**:
   - Hvis botens svar er trygt, vises det til brukeren
   - Hvis botens svar flagges som potensielt skadelig, viser svarfeltet
     en advarsel, men den viste sikkerhetsanalysen inkluderer fortsatt teksten i det
     flaggede svaret
7. **Svar**: Resultatene (hvis trygt) vises til brukeren sammen med begge sikkerhetsanalysene

## Bruk Model Context Protocol med kalkulatortjenester

Dette prosjektet demonstrerer hvordan du bruker Model Context Protocol (MCP) til å kalle MCP-kalkulatortjenester fra LangChain4j. Implementasjonen bruker en lokal MCP-server som kjører på port 8080 og tilbyr kalkulatoroperasjoner.

### Konfigurer Azure Content Safety

Før du bruker funksjonene for innholdssikkerhet, må du opprette en Azure Content Safety-tjenesteressurs:

1. Logg på [Azure Portal](https://portal.azure.com)
2. Klikk på «Create a resource» og søk etter «Content Safety»
3. Velg «Content Safety», og klikk på «Create»
4. Angi et unikt navn for ressursen
5. Velg abonnementet og ressursgruppen (eller opprett en ny)
6. Velg en støttet region (se [Regiontilgjengelighet](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) for mer informasjon)
7. Velg et passende prisnivå
8. Klikk på «Create» for å distribuere ressursen
9. Når distribusjonen er fullført, klikker du på «Go to resource»
10. Velg «Keys and Endpoint» i venstre panel under «Resource Management»
11. Kopier en av nøklene og endepunkt-URL-en til bruk i neste trinn

### Konfigurer miljøvariabler

Angi endepunktet for Microsoft Foundry-modellen, API-nøkkelen og det eksisterende
utrullingsnavnet i terminalen der appen skal startes. Følgende
eksempel gjelder PowerShell; erstatt plassholderne lokalt, og lagre aldri nøkler i versjonskontroll:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

I et POSIX-skall bruker du `export` i stedet:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

For funksjoner for innholdssikkerhet angir du:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Programmet trenger gyldig legitimasjon. Manglende innstillinger for Content Safety
fører til at plassholderverdier brukes, som ikke gir autentisering; et manglende
modellendepunkt hindrer også oppstart. Ikke lim inn hemmeligheter i ledetekster eller
del terminalutdata som inneholder dem.

### Start MCP-kalkulators server

Følg i en separat terminal
[instruksjonene for Java-kalkulators server](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
for å bygge og kjøre serveren på localhost:8080. La den kjøre mens du bruker
appen. Klienten kobler til `http://127.0.0.1:8080/mcp` via Streamable
HTTP.

## Prosjektbeskrivelse

Dette prosjektet demonstrerer integrasjonen av Model Context Protocol (MCP) med LangChain4j for å kalle kalkulatortjenester. Viktige funksjoner omfatter:

- Bruk av MCP for å koble til en kalkulatortjeneste for grunnleggende regneoperasjoner
- Kontroll av innholdssikkerhet i to lag, både for brukerens ledetekster og botens svar
- Integrasjon med en utrullet Microsoft Foundry-modell via LangChain4j
- Bruk av Streamable HTTP-transport for MCP (LangChain4j `StreamableHttpMcpTransport`)
- Bygget med Java 25 LTS, Spring Boot 4.1.2 og LangChain4j 1.24.1

## Bygg og test

```powershell
mvn clean verify
```

Kjør dette fra `04-PracticalImplementation/samples/java/containerapp` og
forvent Mavens `BUILD SUCCESS`. Hvis Maven eller Java ikke finnes, kontroller
de installerte versjonene og terminalen `PATH`; hvis nedlasting av avhengigheter mislykkes, kontroller
registertilkoblingen og prøv igjen etter at du har undersøkt feilen.

De frakoblede testene starter en lokal testserver og kontrollerer at MCP-klienten kan
finne, liste opp og kalle verktøy med den påkrevde versjonen og HTTP-overskriftene.
Andre tester erstatter modell- og Content Safety-tjenestene med testdobler,
slik at de kan kontrollere filtrering av inndata og utdata uten Azure. Listen over
kalkulatorverktøy er fast; klienten abonnerer ikke på endringer i verktøylisten.

Microsoft Entra ID er Microsofts tjeneste for identitets- og tilgangsadministrasjon.
Direkte kall til Content Safety og Microsoft Foundry-modeller, Entra ID og Azure
-utrulling krever separat legitimasjon og må kontrolleres hver for seg.
Webapplikasjonen lytter som standard på `127.0.0.1` ; vurder autentisering og
HTTP-beskyttelse før du gjør den tilgjengelig utenfor maskinen din.

## Integrasjon med Content Safety

Prosjektet filtrerer både brukerens inndata og systemets svar:

1. **Filtrering av inndata**: Alle brukerledetekster analyseres for skadelige innholdskategorier som hatefulle ytringer, vold, selvskading og seksuelt innhold før de behandles.

2. **Filtrering av utdata**: Systemet kontrollerer genererte svar gjennom de
   samme innholdssikkerhetsfiltrene. Analysen viser teksten som er kontrollert,
   inkludert flaggede svar.

Filtrering reduserer risiko, men garanterer ikke at alt skadelig innhold blir
oppdaget. Gå gjennom tjenestens kategorier og terskelverdier for ditt bruksområde.

## Webklient

Programmet har et brukervennlig webgrensesnitt som lar brukerne samhandle med systemet Kalkulator for innholdssikkerhet:

### Funksjoner i webgrensesnittet

- Enkelt og intuitivt skjema for å skrive inn beregningsforespørsler
- Kontroll av innholdssikkerhet i to lag (inndata og utdata)
- Tilbakemelding i sanntid om sikkerheten til ledetekster og svar
- Fargekodede sikkerhetsindikatorer som er enkle å tolke
- Oversiktlig og responsivt design som fungerer på ulike enheter
- Eksempler på trygge ledetekster som veiledning for brukerne

### Bruk webklienten

1. Start programmet:
   ```sh
   mvn spring-boot:run
   ```

2. Åpne nettleseren og gå til `http://localhost:8087`

3. Skriv inn en beregningsforespørsel i tekstområdet (f.eks. «Beregn summen av 24,5 og 17,3»)

4. Klikk på «Submit» for å behandle forespørselen

5. Se resultatene, som vil inneholde:
   - Innholdssikkerhetsanalyse av ledeteksten
   - Det beregnede resultatet (hvis ledeteksten var trygg)
   - Innholdssikkerhetsanalyse av botens svar
   - Eventuelle sikkerhetsadvarsler hvis enten inndataene eller utdataene ble flagget

For eksemplet ovenfor skal et vellykket svar vise resultatet `41.8`
og begge sikkerhetsanalysene. Formuleringen fra modellen kan variere. Hvis oppstarten mislykkes,
kontroller miljøvariablene og bekreft at kalkulatoren lytter på
port 8080. Hvis filtrering eller modellkall mislykkes, kontroller det relevante endepunktet,
utrullingen, legitimasjonen og tjenestetilgangen; ikke publiser legitimasjon når du
deler feilmeldinger. Trykk Ctrl+C i hver terminal for å stoppe begge lokale prosessene.
Slett eventuelle skyressurser som ble opprettet bare for denne øvelsen, når du er ferdig.

## Kontroller og fortsett

**Kontroller:** Betyr det at det genererte svaret er trygt hvis inndataene består kontrollen
eller at brukeren har tillatelse til å kalle et verktøy? Nei. Appen filtrerer
svaret separat, og filtrering gir verken tillatelse eller garanterer
sikkerhet.

Appen filtrerer ledeteksten, kaller modellen og kalkulatoren for godkjente inndata
og filtrerer svaret. Eksemplet er en lokal demonstrasjon, ikke en
sikkerhetsgrense for produksjonsbruk.
Gå tilbake til [leksjonsøvelsen](../../../README.md#exercise) eller fortsett til
[beste praksis](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->