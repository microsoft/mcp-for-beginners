# Tilstandsløs kjerne med Java

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om oppdagelse, metadata per forespørsel, eksplisitte håndtak og autorisering på tvers av
replikaer med det offisielle MCP Java-SDK-et. Les
[leksjonen og advarselen om lokal identitet](../../README.md) før du kjører HTTP
modus.

Denne porteringen bruker bare SDK-ets moderne API, `io.modelcontextprotocol.modern`. Den
bruker ikke de eldre `io.modelcontextprotocol.server` og
`io.modelcontextprotocol.client` pakkene eller Spring. Den oppfører seg som Python-,
TypeScript- og C# løsningene og består de samme språkagnostiske testene.

## Forutsetninger og oppsett

Bruk Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x og Python 3.13.17 for
testkjørerne i standardbiblioteket. I denne katalogen:

```powershell
mvn -B -ntp clean verify
```

Dette kompileres med `--release 25`, kjører tre JUnit-tester og bygger to
kjørbare JAR-filer: `target\server.jar` og `target\client.jar`. Kompileringen behandler
advarsler som feil.

De fastlåste versjonene er:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` pluss Jackson 3 JSON-
  tilordner).
- `tomcat-embed-core` 11.0.29, servletbeholderen som kjører SDK-ets
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, som logger til stderr slik at STDIO forblir rent.
- JUnit 6.1.3.

SDK-et selv trekker inn `reactor-core` 3.9.0-RC1, som er versjonen
`mcp-core` som 2.2.0 angir. Dette eksemplet overstyrer den ikke.

Kildefilene ligger i `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` har de to verktøyene og det delte kurvlageret:
  håndtak utstedt av serveren og knyttet til den som ringer, en utløpstid på 300 sekunder og en
  grense på 100 kurver.
- `StatelessServer.java` kjører én SDK- `McpServer` på STDIO, eller med `--http`
  kjører to Tomcat-replikaer bak en gateway.
- `LocalBoundary.java` er et servletfilter med kontroller av Origin, Host og
  undervisningstokener. Det sender den som ringer videre til SDK-et gjennom transportens
  kontekst.
- `Gateway.java` er en HTTP-gateway med round-robin-fordeling som legger til en `X-Replica` header
  i hvert svar.
- `StatelessClient.java` er SDK-klienten: oppdagelse, en probe for versjon som ikke støttes,
  cachehint og et håndtak som fortsetter på en annen replika.

## Kjør

```powershell
java -jar target\client.jar
```

Klienten starter `target\server.jar` over STDIO og skriver ut:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klienten låser revisjonen og utfører reell oppdagelse, uten reserve-
løsning.

For HTTP lar du denne serveren kjøre:

```powershell
java -jar target\server.jar --http
```

Den skriver ut `{"url":"http://127.0.0.1:8017/mcp"}`. Bruk `--port 0` for å velge en
ledig port. I en annen terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Forvent `Created on A; continued on B` (eller `B` deretter `A`) og
`Documents: guide`. Stopp serveren med Ctrl+C.

## Verifiser

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Forvent:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolltest:** fem tester bestått.
- **Transkripsjonstest:** én bestått test som spiller av alle ni trinnene i den
  delte wire-transkripsjonen.
- **Inspektør:** to oppførte verktøy, i denne rekkefølgen: `create_basket` deretter
  `add_document`.

Testene starter og stopper sine egne servere. API-opphav og begrensninger for dokumentasjonen
finner du i [leksjonen](../../README.md#inspector-and-source-provenance).

## Hva Java-SDK-et gjør og ikke gjør her

SDK-et håndterer protokollkjernen. Dette eksemplet bruker det til:

- `server/discover` og konvolutten per `_meta` forespørsel. En forespørsel uten
  `_meta` får Invalid Params (`-32602`). En versjon som ikke støttes, gir
  `-32022`, med de støttede versjonene oppført i `data.supported`.
- Cachehint. `ToolsFeature.ofSync` standardverdier `tools/list` til `ttlMs=0` og
  `cacheScope=private`. Repository returnerer verktøyene i en fast rekkefølge.
- Kontroll av at `Mcp-Method` og `Mcp-Name` headere samsvarer med brødteksten, med
  `-32020` ved avvik.
- Validering av verktøyargumenter og strukturerte resultater mot hvert verktøys inndata-
  og utdataskjemaer.
- Host-header-kontroller via `DefaultServerTransportSecurityValidator`.
- Over HTTP brukes ingen sesjonsheader. Hver forespørsel behandles for seg, så
  gatewayen kan sende den til hvilken som helst replika.

Eksemplet legger til noen ting selv, og enkelte deler er ikke implementert:

- **Validering av Origin.** Leksjonen godtar bare `http` Origins for
  `localhost` eller `127.0.0.1`; tomme Origins og Origins som ikke er loopback, får 403.
- **Identiteten til den som ringer.** Tilordningen fra bearer-token til den som ringer er eksempelkode og
  godtar bare de to dokumenterte lokale undervisningstokenene. SDK-et tilbyr
  `contextExtractor` kroken som sender den som ringer videre til verktøyene. Over STDIO finnes det
  ingen headere, så den som ringer er `local-process`.
- **Probe for versjon som ikke støttes.** SDK-klienten sender alltid sin egen protokoll-
  versjon. Klienten bygger `1900-01-01` forespørselskonvolutten for hånd og
  sender den via SDK-transportens `exchange` metode.
- **Replikaer og gateway.** Begge replikaene kjører i én JVM og deler kurv-
  lageret og nøkkelen som forsegler tilstanden for forespørsler med flere rundeturer. En gruppe
  separate prosesser trenger en database og en konfigurert delt nøkkel. Gatewayen
  er eksempelkode, ikke en del av SDK-et.
- **Ikke testet.** Forespørsler med flere rundeturer (`input_required`),
  `subscriptions/listen`, og ressurser støttes av SDK-et, men brukes ikke
  i denne leksjonen, så testene kontrollerer dem ikke.
- **Støttes ikke.** Tasks-utvidelsen støttes ikke av Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Dette eksemplet hevder ikke å støtte utvidelsen.
- **API-stabilitet.** Det moderne API-et kan endres i mindre utgivelser fram til 3.0.
- **Midlertidige kataloger.** Tomcat oppretter tomme midlertidige kataloger under
  `%TEMP%\mcp-for-beginners-17-java`. Du kan slette dem etter en kjøring.

## Migreringsforskjeller

Dette er endringene fra en Java-server skrevet for revisjonen 2025-11-25.
Kilder:
[utgivelsesmerknadene for Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
og [endringsloggen for spesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
For API-endringer innenfor 2.x-serien, se
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Valg av API.** En server fra 2025-11-25-perioden bruker det eldre
  `io.modelcontextprotocol.server.McpServer`. Denne serveren bruker
  `io.modelcontextprotocol.modern.server.McpServer`. Du velger protokollen ved å
  velge pakken; ingenting byttes automatisk.
- **Håndtrykk.** Utvekslingen mellom `initialize` og `notifications/initialized` er
  borte. Den moderne serveren avviser `initialize` med en feil om versjon som ikke støttes. Klienter kaller
  eller sender en forespørsel direkte. `server/discover`, eller sender en forespørsel direkte.
- **Funksjoner og versjon.** Disse ble forhandlet én gang per tilkobling. Nå
  følger de med hver forespørsel i `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, og
  `clientInfo`).
- **Sesjoner.** Det finnes ingen `Mcp-Session-Id` header og ingen tilstand per sesjon.
  Serveren sender ingen sesjonsheader. Tilstanden ligger i håndtak utstedt av serveren
  og knyttet til den som ringer.
- **HTTP-headere.** Klienter sender `Mcp-Method` og `Mcp-Name`, og serveren
  kontrollerer dem mot brødteksten.
- **Kataloger.** Spesifikasjoner registrert på serveren erstattes av
  repositorier du implementerer, for eksempel `McpSyncToolRepository`, med cache-
  hint.
- **Forespørsler fra server til klient.** Sampling, elicitering, roots og ping
  erstattes av `input_required` resultater. Roots, sampling og logging er
  foreldet.

Det eldre tilstandsløse alternativet (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) er ikke 2026-07-28-protokollen. Det snakker fortsatt
2025-11-25 og tidligere revisjoner. Utgivelsesmerknadene for 2.2.0 sier at den moderne
pakken finnes «for å skille denne 'moderne, tilstandsløse' protokollen fra den
'eldre, tilstandsløse' implementasjonen». Hvis du bruker Spring AI 2.1.0, velger du
`MODERN` modus uttrykkelig; en eldre standardinnstilling gjør ikke en server i samsvar med
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->