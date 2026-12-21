# Tilstandsløs kerne med Java

> Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær discovery, metadata pr. anmodning, eksplicitte håndtag og godkendelse på tværs af replikaer
med det officielle MCP Java-SDK. Læs
[lektionen og advarslen om identitet kun lokalt](../../README.md) før du kører HTTP
tilstand.

Denne port bruger kun SDK'ets moderne API, `io.modelcontextprotocol.modern`. Den
bruger ikke det ældre `io.modelcontextprotocol.server` og
`io.modelcontextprotocol.client` pakker eller Spring. Den fungerer som Python-,
TypeScript- og C# løsningerne og består de samme sproguafhængige tests.

## Forudsætninger og opsætning

Brug Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x og Python 3.13.17 til
standardbibliotekets testkørsler. I denne mappe:

```powershell
mvn -B -ntp clean verify
```

Dette kompilerer med `--release 25`, kører tre JUnit-tests og bygger to
kørbare JAR-filer: `target\server.jar` og `target\client.jar`. Kompileringen behandler
advarsler som fejl.

Versionerne er:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` samt Jackson 3's JSON
  mapper).
- `tomcat-embed-core` 11.0.29, servlet-containeren, der kører SDK'ets
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, som logger til stderr, så STDIO forbliver rent.
- JUnit 6.1.3.

SDK'et selv trækker `reactor-core` 3.9.0-RC1 ind, som er den version,
`mcp-core` 2.2.0 angiver. Dette eksempel tilsidesætter den ikke.

Kildefilerne findes i `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` indeholder de to værktøjer og den fælles kurvlagerløsning:
  serverudstedte håndtag, der er knyttet til kaldet, en udløbstid på 300 sekunder og en
  grænse på 100 kurve.
- `StatelessServer.java` kører én SDK `McpServer` på STDIO, eller med `--http`
  kører to Tomcat-replikaer bag en gateway.
- `LocalBoundary.java` er et servlet-filter med kontroller af Origin, Host og
  undervisningstoken. Det videregiver kaldets afsender til SDK'et via transportens
  kontekst.
- `Gateway.java` er en round-robin-HTTP-gateway, der tilføjer en `X-Replica` header
  til hvert svar.
- `StatelessClient.java` er SDK-klienten: discovery, en probe for en ikke-understøttet version, cache-hints og et håndtag, der fortsætter på en anden replika.
  er SDK-klienten: discovery, en probe for en ikke-understøttet version, cache-hints og et håndtag, der fortsætter på en anden replika.

## Kør

```powershell
java -jar target\client.jar
```

Klienten starter `target\server.jar` via STDIO og udskriver:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klienten fastlåser revisionen og udfører reel discovery uden nogen ældre
reservefunktion.

Lad denne server køre for HTTP:

```powershell
java -jar target\server.jar --http
```

Den udskriver `{"url":"http://127.0.0.1:8017/mcp"}`. Brug `--port 0` til at vælge en
ledig port. Åbn en anden terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Forvent `Created on A; continued on B` (eller `B` derefter `A`) og
`Documents: guide`. Stop serveren med Ctrl+C.

## Bekræft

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
- **Protokoltest:** fem beståede tests.
- **Transskripttest:** én bestået test, der afspiller alle ni trin i det
  fælles protokoltransskript.
- **Inspektør:** to værktøjer vist i denne rækkefølge: `create_basket` derefter
  `add_document`.

Testene starter og stopper deres egne servere. Oplysninger om API'ets oprindelse og evidensens
begrænsninger findes i [lektionen](../../README.md#inspector-and-source-provenance).

## Hvad Java-SDK'et gør og ikke gør her

SDK'et håndterer protokollens kerne. Eksemplet bruger det til:

- `server/discover` og konvolutten pr. anmodning. En anmodning uden `_meta` giver Invalid Params
  `_meta` . En ikke-understøttet version giver (`-32602`), med de understøttede versioner angivet i
  `-32022`. `data.supported`.
- Cache-hints. `ToolsFeature.ofSync` er som standard `tools/list` til `ttlMs=0` og
  `cacheScope=private`. Lagerløsningen returnerer værktøjerne i en fast rækkefølge.
- Kontrol af, at `Mcp-Method` - og `Mcp-Name` headere stemmer overens med brødteksten, med
  `-32020` ved uoverensstemmelse.
- Validering af værktøjsargumenter og strukturerede resultater mod hvert værktøjs input-
  og outputskemaer.
- Host-header-kontroller via `DefaultServerTransportSecurityValidator`.
- Ingen sessionsheader over HTTP. Hver anmodning håndteres for sig, så
  gatewayen kan sende den til en af replikaerne.

Eksemplet tilføjer selv nogle funktioner, og visse dele er ikke implementeret:

- **Validering af Origin.** Lektionen accepterer kun `http` Origin-værdier for
  `localhost` eller `127.0.0.1`; tomme Origin-værdier og Origin-værdier, der ikke er loopback, får 403.
- **Kaldets identitet.** Koblingen fra bearer-token til kald er eksempelkode og
  accepterer kun de to dokumenterede lokale undervisningstokens. SDK'et leverer det
  `contextExtractor` hook, der videregiver kaldet til værktøjerne. Over STDIO er der
  ingen headere, så kaldets afsender er `local-process`.
- **Probe for ikke-understøttet version.** SDK-klienten sender altid sin egen protokol-
  version. Klienten bygger `1900-01-01` anmodningskonvolutten manuelt og
  sender den gennem SDK-transportens `exchange` metode.
- **Replikaer og gateway.** Begge replikaer kører i én JVM og deler kurv-
  lagerløsningen og nøglen, der forsegler tilstand for anmodninger med flere rundture. En flåde af
  separate processer ville kræve en database og en konfigureret delt nøgle. Gatewayen
  er eksempelkode, ikke en del af SDK'et.
- **Ikke afprøvet.** Anmodninger med flere rundture (`input_required`),
  `subscriptions/listen`, og ressourcer understøttes af SDK'et, men bruges ikke
  i denne lektion, så testene kontrollerer dem ikke.
- **Ikke understøttet.** Tasks-udvidelsen understøttes ikke af Java-SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Dette eksempel gør ikke krav på at understøtte udvidelsen.
- **API-stabilitet.** Det moderne API kan ændres i mindre versioner frem til 3.0.
- **Midlertidige mapper.** Tomcat opretter tomme midlertidige mapper under
  `%TEMP%\mcp-for-beginners-17-java`. Du kan slette dem efter en kørsel.

## Ændringer ved migrering

Dette er ændringerne i forhold til en Java-server skrevet til revisionen 2025-11-25.
Kilder:
[Java-SDK 2.2.0's udgivelsesnoter](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP-server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP-klient (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
og [specifikationens ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Se
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Valg af API.** En server fra 2025-11-25-æraen bruger det ældre
  `io.modelcontextprotocol.server.McpServer`. Denne server bruger
  `io.modelcontextprotocol.modern.server.McpServer`. Du vælger protokollen ved at
  vælge pakken; intet skifter automatisk.
- **Handshake.** Udvekslingen af `initialize` og `notifications/initialized` er
  væk. Den moderne server afviser `initialize` med en fejl om ikke-understøttet version. Klienter kalder
  , eller sender en anmodning direkte. `server/discover`, eller sender en anmodning direkte.
- **Capabilities og version.** Disse blev forhandlet én gang pr. forbindelse. Nu
  medfører hver anmodning dem i `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, og
  `clientInfo`).
- **Sessioner.** Der er ingen `Mcp-Session-Id` header og ingen tilstand pr. session.
  Serveren sender ingen sessionsheader. Tilstanden ligger i serverudstedte håndtag,
  der er knyttet til kaldet.
- **HTTP-headere.** Klienter sender `Mcp-Method` og `Mcp-Name`, og serveren
  kontrollerer dem mod brødteksten.
- **Kataloger.** Specifikationer, der er registreret på serveren, erstattes af
  repositories, som du implementerer, f.eks. `McpSyncToolRepository`, med cache-
  hints.
- **Anmodninger fra server til klient.** Sampling, elicitering, roots og ping
  erstattes af `input_required` resultater. Roots, sampling og logging er
  forældede.

Den ældre tilstandsløse indstilling (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) er ikke 2026-07-28-protokollen. Den taler stadig
2025-11-25 og tidligere revisioner. I udgivelsesnoterne til 2.2.0 står der, at den moderne
pakke findes "for at skelne denne 'moderne, tilstandsløse' protokol fra den
'ældre, tilstandsløse' implementering". Hvis du bruger Spring AI 2.1.0, skal du vælge
`MODERN` tilstanden eksplicit; en ældre standardindstilling gør ikke en server kompatibel med
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->