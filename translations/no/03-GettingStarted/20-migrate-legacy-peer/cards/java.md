# Migreringskort for Java

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk dette kortet for å oppgradere en Java MCP-motpart fra revisjonen 2025-11-25 til
2026-07-28. Det dekker bare paritet for kjernefunksjonene og inneholder ingen øvelser for utvidelser.

## Velg bibliotek

- **Offisiell SDK.** Bruk MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API-et for 2026-07-28 finnes i `io.modelcontextprotocol.modern.server` (inngangs
  punkt `McpServer`) og `io.modelcontextprotocol.modern.client` (inngangspunkt
  `McpClient`). De eldre `io.modelcontextprotocol.server` og
  `io.modelcontextprotocol.client` pakkene er uendret og bruker fortsatt
  eldre revisjoner. Du velger protokoll ved å velge pakken. Se
  [versjonsmerknadene for 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  og
  [veiledningen for moderne servere](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Velg den moderne protokollen eksplisitt. Uten
  innstillingen bruker en server eller tilkobling fortsatt den eldre protokollen:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Se
    [MCP 2026-07-28 («Moderne») servere](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: angi `protocol: MODERN` for hver
    `spring.ai.mcp.client.streamable-http.connections.<name>` oppføring. Se
    [MCP 2026-07-28 («Moderne») tilkoblinger](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** er ikke den offisielle MCP SDK-en. Listen over
  [SDK-er](https://modelcontextprotocol.io/docs/sdk) oppgir
  `modelcontextprotocol/java-sdk` for Java. Et LangChain4j-eksempel viser ikke at det samsvarer med
  2026-07-28.

## Eldre tilstandsløs er ikke det samme som tilstandsløs i juli

SDK-ens eldre tilstandsløse server (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) støtter 2025-11-25 og eldre
revisjoner. Å kjøre den uten økter gjør den ikke til en 2026-07-28-server.
Versjonsmerknadene for 2.2.0 plasserer den nye protokollen i sin egen pakke «for å
skille denne «moderne, tilstandsløse» protokollen fra den «eldre, tilstandsløse»
implementasjonen».

## Hva endres

- Det finnes ingen `initialize` håndtrykk. Den moderne serveren avviser `initialize`
  med en feil om en versjon som ikke støttes. Klienter kaller `server/discover`, eller sender en
  forespørsel direkte.
- Hver forespørsel inneholder protokollversjonen, klientfunksjonene og klientens
  informasjon i `_meta`. En manglende konvolutt gir Invalid Params (`-32602`), og en
  versjon som ikke støttes gir `-32022`.
- Det finnes ingen `Mcp-Session-Id` header. Tilstanden ligger i håndtak utstedt av serveren
  som er knyttet til den som kaller.
- HTTP-klienter sender `Mcp-Method` og `Mcp-Name`, og serveren kontrollerer dem
  mot innholdet i forespørselen (`-32020` ved avvik).
- Forespørsler initiert av serveren erstattes av forespørsler med flere rundreiser:
  serveren returnerer et resultat med `resultType: "input_required"`. Røtter,
  sampling og logging er
  [foreldet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Se
  [endringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nivå og utvidelser

Java er nivå 2 på [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
Siden med [SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers) sier
at SDK-er på nivå 2 «vedlikeholdes aktivt og arbeider mot full støtte for spesifikasjonen».
Et nivå innebærer aldri støtte for utvidelser: den samme siden sier
at protokollutvidelser som Tasks «ikke er påkrevd på noe nivå». Java SDK
2.2.0 oppgir Tasks under «Ennå ikke støttet» for
[serveren](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
og oppgir «Utvidelser, inkludert Tasks» for
[klienten](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Ikke hev at Java støtter utvidelser basert på dette kortet.

## Kjør paritetstesten

Java-porteringen av
[den tilstandsløse kjerneleksjonen](../../17-stateless-core/solution/java/README.md) kjører
de samme språkagnostiske testene som Python-, TypeScript- og C-# løsningene.
Bruk Temurin JDK 25.0.5.1+2, Maven 3.9.x og Python 3.13.17. Fra
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Forvent:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokolltest:** `Ran 5 tests` og `OK`.
- **transkripsjonstest:** `Ran 1 test` og `OK`. Testen spiller av alle de ni trinnene på nytt
  i den delte wire-transkripsjonen.

Disse kontrollene dekker oppdagelse, konvolutten per forespørsel og versjonsfeil,
cachehint med en fast verktøyrekkefølge og et håndtak som er knyttet til den som kaller på tvers av
to replikaer. De dekker ikke forespørsler med flere rundreiser,
`subscriptions/listen`, ressurser eller noen utvidelser.

## Kjør øvelsen med den eldre motparten

Den [Java-øvelsen med eldre motpart](../solution/java/README.md) kobler SDK 2.2.0s
moderne og eldre klienter til de samme fastlåste Python-motpartene som Python-
løsningen og kontrollerer wire-trafikken. Bruk samme JDK og Maven samt Python 3.10 eller
nyere som `python`. Fra
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testene
observerte følgende om SDK 2.2.0:

- **Det finnes ingen automatisk reserveovergang.** Den moderne klienten sender aldri
  `initialize`, mens den eldre klienten alltid gjør det. Å velge pakken betyr
  å velge epoken, så løsningen går bare tilbake til den eldre varianten hvis du velger det.
- **Den moderne klienten undersøker ikke dette selv.** Kall `discover()` først.
  Uten det lykkes en `tools/call` forespørsel til en 2025-11-25-motpart uten feil,
  fordi klienten behandler en manglende `resultType` som fullstendig. Bare en sporings
  vakt fanger opp dette.
- **Den moderne klienten validerer ikke `structuredContent`** mot
  `outputSchema`. Løsningen validerer med SDK-ens
  `JsonSchemaValidator`. Den eldre klienten validerer bare når du kaller
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 og 403 kommer som `McpHttpStatusException`** med statusen,
  headere og innholdet i forespørselen, slik at `WWW-Authenticate` utfordringen blir bevart. Løsningen
  sender aldri `initialize` etter dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->