# Java-migrationskort

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug dette kort til at flytte en Java-MCP-peer fra revisionen 2025-11-25 til
2026-07-28. Det dækker kun paritet for kernefunktioner og indeholder ingen øvelser om udvidelser.

## Vælg bibliotek

- **Officielt SDK.** Brug MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API'et for 2026-07-28 findes i `io.modelcontextprotocol.modern.server` (indgangs
  punkt `McpServer`) og `io.modelcontextprotocol.modern.client` (indgangspunkt
  `McpClient`). Det ældre `io.modelcontextprotocol.server` og
  `io.modelcontextprotocol.client` pakkerne er uændrede og understøtter stadig
  ældre revisioner. Du vælger protokollen ved at vælge pakken. Se
  [versionsnoterne for 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  og
  [den moderne servervejledning](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Vælg den moderne protokol eksplicit. Uden
  indstillingen forbliver en server eller forbindelse på den ældre protokol:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Se
    [MCP 2026-07-28 ("Moderne") servere](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: angiv `protocol: MODERN` for hvert
    `spring.ai.mcp.client.streamable-http.connections.<name>` indgangspunkt. Se
    [MCP 2026-07-28 ("Moderne") forbindelser](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** er ikke det officielle MCP SDK. Listen over
  [SDK'er](https://modelcontextprotocol.io/docs/sdk) nævner
  `modelcontextprotocol/java-sdk` for Java. Et LangChain4j-eksempel viser ikke
  overensstemmelse med 2026-07-28.

## Ældre tilstandsløs er ikke det samme som tilstandsløs fra juli

SDK'ets ældre tilstandsløse server (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) understøtter 2025-11-25 og tidligere
revisioner. At køre den uden sessioner gør den ikke til en server for 2026-07-28.
Versionsnoterne for 2.2.0 placerer den nye protokol i sin egen pakke "for at
adskille denne 'moderne, tilstandsløse' protokol fra den 'ældre, tilstandsløse'
implementering".

## Hvad ændres

- Der er intet `initialize` håndtryk. Den moderne server afviser `initialize`
  med en fejl om en ikke-understøttet version. Klienter kalder `server/discover`, eller sender en
  anmodning direkte.
- Hver anmodning indeholder protokolversionen, klientens funktioner og klientens
  oplysninger i `_meta`. Hvis indpakningen mangler, returneres Invalid Params (`-32602`), og en
  ikke-understøttet version udløser `-32022`.
- Der er ingen `Mcp-Session-Id` header. Tilstand findes i serverudstedte håndtag
  som er knyttet til den, der kalder.
- HTTP-klienter sender `Mcp-Method` og `Mcp-Name`, og serveren kontrollerer dem
  mod indholdet af anmodningen (`-32020` ved uoverensstemmelse).
- Anmodninger, der startes af serveren, erstattes af anmodninger med flere rundrejser:
  serveren returnerer et resultat med `resultType: "input_required"`Rødder,
  sampling og logning er
  [forældet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Se
  [ændringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Niveau og udvidelser

Java er niveau 2 på [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
Siden med [SDK-niveauer](https://modelcontextprotocol.io/community/sdk-tiers) siger, at
SDK'er på niveau 2 "vedligeholdes aktivt og arbejder hen imod fuld understøttelse af specifikationen". Et niveau er aldrig en garanti for understøttelse af udvidelser: samme side siger, at
protokoludvidelser som Tasks "ikke er påkrævet for noget niveau". Java SDK
2.2.0 angiver Tasks under "Endnu ikke understøttet" for
serveren
[og angiver "Udvidelser, herunder Tasks" for](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
klienten
[Klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Påstå ikke, at Java understøtter udvidelser, på baggrund af dette kort.

## Kør paritetstesten

Java-porteringen af
[lektionen om den tilstandsløse kerne](../../17-stateless-core/solution/java/README.md) kører
de samme sproguafhængige tests som Python-, TypeScript- og C-# løsningerne.
Brug Temurin JDK 25.0.5.1+2, Maven 3.9.x og Python 3.13.17. Kør fra
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Forvent:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokoltest:** `Ran 5 tests` og `OK`.
- **Transskriptionstest:** `Ran 1 test` og `OK`. Testen afspiller alle ni trin
  i den fælles wire-transskription.

Disse kontroller dækker opdagelse, indpakningen og versionsfejl for hver anmodning,
cachehint med en fast værktøjsrækkefølge og et håndtag, der er knyttet til den, der kalder, på tværs af
to replikaer. De dækker ikke anmodninger med flere rundrejser,
`subscriptions/listen`, ressourcer eller nogen udvidelser.

## Kør øvelsen med den ældre peer

Den [Java-øvelse med ældre peer](../solution/java/README.md) forbinder SDK 2.2.0's
moderne og ældre klienter med de samme fastlåste Python-peers som Python-
løsningen og kontrollerer wire-protokollen. Brug samme JDK og Maven samt Python 3.10 eller
nyere som `python`. Kør fra
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testene
observerede følgende for SDK 2.2.0:

- **Der er ingen automatisk reservefunktion.** Den moderne klient sender aldrig
  `initialize`, og den ældre klient gør det altid. At vælge pakken er det samme som
  at vælge æraen, så løsningen skifter kun tilbage, hvis du aktivt vælger det.
- **Den moderne klient undersøger ikke selv, hvad der understøttes.** Kald `discover()` først.
  Uden det lykkes en `tools/call` til en peer med 2025-11-25 uden fejl,
  fordi klienten behandler en manglende `resultType` som fuldført. Kun en sporings-
  kontrol opdager det.
- **Den moderne klient validerer ikke `structuredContent`** mod
  `outputSchema`. Løsningen validerer med SDK'ets
  `JsonSchemaValidator`. Den ældre klient validerer kun, når du kalder
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 og 403 kommer som `McpHttpStatusException`** med status,
  headere og indhold, så `WWW-Authenticate` udfordringen bevares. Løsningen
  sender aldrig `initialize` efter dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->