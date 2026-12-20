# Tillståndslös kärna med Java

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig upptäckt, metadata per begäran, explicita handtag och repliköverskridande
auktorisering med det officiella MCP Java SDK. Läs
[lektionen och varningen om identitet endast för lokal användning](../../README.md) innan du kör HTTP
läge.

Den här porteringen använder endast SDK:ts moderna API, `io.modelcontextprotocol.modern`. Det
använder inte det äldre `io.modelcontextprotocol.server` och
`io.modelcontextprotocol.client` paketen eller Spring. Den fungerar som Python-,
TypeScript- och C-# lösningarna och klarar samma språkneutrala tester.

## Förutsättningar och konfiguration

Använd Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x och Python 3.13.17 för
testkörarna i standardbiblioteket. I den här katalogen:

```powershell
mvn -B -ntp clean verify
```

Detta kompileras med `--release 25`, kör tre JUnit-tester och bygger två
körbara JAR-filer: `target\server.jar` och `target\client.jar`. Kompileringen behandlar
varningar som fel.

Versionerna är:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` samt Jackson 3 JSON
  mappare).
- `tomcat-embed-core` 11.0.29, servletbehållaren som kör SDK:ts
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, som loggar till stderr så att STDIO förblir rent.
- JUnit 6.1.3.

SDK:t tar själv in `reactor-core` 3.9.0-RC1, vilket är den version
`mcp-core` 2.2.0 anger. Det här exemplet åsidosätter den inte.

Källfilerna finns i `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` innehåller de två verktygen och det delade korglagret:
  serverutfärdade handtag bundna till anroparen, en giltighetstid på 300 sekunder och en
  gräns på 100 korgar.
- `StatelessServer.java` kör en SDK `McpServer` via STDIO eller med `--http`
  kör två Tomcat-repliker bakom en gateway.
- `LocalBoundary.java` är ett servletfilter med kontroller av Origin, Host och
  undervisningstoken. Det skickar anroparen till SDK:t via transportens
  kontext.
- `Gateway.java` är en HTTP-gateway med rundgångsbalansering som lägger till en `X-Replica` header
  i varje svar.
- `StatelessClient.java` är SDK-klienten: upptäckt, en kontroll av versioner som inte stöds,
  cachningstips och ett handtag som fortsätter på en annan replik.

## Kör

```powershell
java -jar target\client.jar
```

Klienten startar `target\server.jar` via STDIO och skriver ut:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klienten låser fast revisionen och utför faktisk upptäckt, utan någon äldre
reservlösning.

För HTTP låter du servern fortsätta köra:

```powershell
java -jar target\server.jar --http
```

Den skriver ut `{"url":"http://127.0.0.1:8017/mcp"}`. Använd `--port 0` för att välja en
ledig port. Öppna en annan terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Räkna med `Created on A; continued on B` (eller `B` sedan `A`) och
`Documents: guide`. Stoppa servern med Ctrl+C.

## Verifiera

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

Räkna med:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokolltestet:** fem godkända tester.
- **transkripttestet:** ett godkänt test som spelar upp alla nio stegen i
  den gemensamma wire-transkriptionen.
- **inspektören:** två listade verktyg, i ordning: `create_basket` sedan
  `add_document`.

Testerna startar och stoppar sina egna servrar. Information om API-ursprung och begränsningar i beläggen
finns i [lektionen](../../README.md#inspector-and-source-provenance).

## Vad Java SDK:t gör och inte gör här

SDK:t hanterar protokollets kärna. Exemplet förlitar sig på det för:

- `server/discover` och kuvertet per `_meta` begäran. En begäran utan
  `_meta` får Invalid Params (`-32602`). En version som inte stöds ger
  `-32022`, med de versioner som stöds angivna i `data.supported`.
- Cachningstips. `ToolsFeature.ofSync` är som standard `tools/list` till `ttlMs=0` och
  `cacheScope=private`. Kodförrådet returnerar verktygen i en fast ordning.
- Kontroll av att `Mcp-Method` och `Mcp-Name` -headers matchar brödtexten, med
  `-32020` vid avvikelse.
- Validering av verktygsargument och strukturerade resultat mot varje verktygs indata-
  och utdatascheman.
- Host-headerkontroller via `DefaultServerTransportSecurityValidator`.
- Över HTTP finns ingen sessionsheader. Varje begäran hanteras separat, så
  gatewayen kan skicka den till endera repliken.

Exemplet lägger till vissa saker självt, och vissa delar är inte implementerade:

- **Ursprungsvalidering.** Lektionen godtar endast `http` ursprung för
  `localhost` eller `127.0.0.1`; tomma ursprung och ursprung som inte är loopback får 403.
- **Anroparidentitet.** Mappningen från bearer-token till anropare är exempelkod och
  godtar endast de två dokumenterade lokala undervisningstokenen. SDK:t tillhandahåller
  `contextExtractor` hooken som skickar anroparen till verktygen. Via STDIO finns
  inga headers, så anroparen är `local-process`.
- **Kontroll av versioner som inte stöds.** SDK-klienten skickar alltid sin egen protokoll-
  version. Klienten bygger `1900-01-01` begärandekuvertet för hand och
  skickar det via SDK-transportens `exchange` metod.
- **Repliker och gateway.** Båda replikerna körs i en JVM och delar korg-
  lagret och nyckeln som förseglar tillstånd för begäranden med flera rundresor. En flotta med
  separata processer skulle behöva en databas och en konfigurerad delad nyckel. Gatewayen
  är exempelkod, inte en del av SDK:t.
- **Testas inte.** Begäranden med flera rundresor (`input_required`),
  `subscriptions/listen`, och resurser stöds av SDK:t men används inte
  i den här lektionen, så testerna kontrollerar dem inte.
- **Stöds inte.** Tasks-tillägget stöds inte av Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Det här exemplet gör inget anspråk på att stödja tillägget.
- **API-stabilitet.** Det moderna API:t kan ändras i mindre versioner fram till 3.0.
- **Tillfälliga kataloger.** Tomcat skapar tomma tillfälliga kataloger under
  `%TEMP%\mcp-for-beginners-17-java`. Du kan ta bort dem efter en körning.

## Ändringar vid migrering

Det här är ändringarna jämfört med en Java-server skriven för revisionen 2025-11-25.
Källor:
[versionsanteckningarna för Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP-server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP-klient (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
samt [specifikationens ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
För API-ändringar inom 2.x-serien, se
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Val av API.** En server från 2025-11-25-eran använder det äldre
  `io.modelcontextprotocol.server.McpServer`. Den här servern använder
  `io.modelcontextprotocol.modern.server.McpServer`. Du väljer protokollet genom att
  välja paketet; inget växlas automatiskt.
- **Handskakning.** Utbytet `initialize` och `notifications/initialized` är
  borta. Den moderna servern avvisar `initialize` med ett fel om version som inte stöds. Klienter anropar
  , eller skickar en begäran direkt. `server/discover`direkt.
- **Funktioner och version.** Dessa förhandlades en gång per anslutning. Nu
  varje begäran innehåller dem i `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, och
  `clientInfo`).
- **Sessioner.** Det finns ingen `Mcp-Session-Id` header och inget tillstånd per session.
  Servern skickar ingen sessionsheader. Tillståndet finns i serverutfärdade handtag
  som är bundna till anroparen.
- **HTTP-headers.** Klienter skickar `Mcp-Method` och `Mcp-Name`, och servern
  kontrollerar dem mot brödtexten.
- **Kataloger.** Specifikationer som registrerats på servern ersätts av
  repositorier som du implementerar, till exempel `McpSyncToolRepository`, med cachnings-
  tips.
- **Begäranden från server till klient.** Sampling, elicitering, roots och ping
  ersätts av `input_required` . Roots, sampling och loggning är
  föråldrade.

Det äldre tillståndslösa alternativet (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) är inte protokollet från 2026-07-28. Det använder fortfarande
2025-11-25 och tidigare revisioner. Versionsanteckningarna för 2.2.0 säger att det moderna
paketet finns "för att skilja detta 'moderna, tillståndslösa' protokoll från den
'äldre, tillståndslösa' implementationen". Om du använder Spring AI 2.1.0 väljer du
`MODERN` läget uttryckligen; ett äldre standardläge gör inte en server kompatibel med
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->