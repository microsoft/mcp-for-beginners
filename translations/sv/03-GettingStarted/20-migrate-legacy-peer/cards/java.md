# Java-migreringskort

> Den här lektionen gäller [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd det här kortet för att uppgradera en Java-MCP-peer från revisionen 2025-11-25 till
2026-07-28. Det omfattar endast paritet för kärnfunktionerna och innehåller inga övningar om tillägg.

## Välj bibliotek

- **Officiellt SDK.** Använd MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API:t för 2026-07-28 finns i `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) och `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Det äldre `io.modelcontextprotocol.server` och
  `io.modelcontextprotocol.client` paketen är oförändrade och använder fortfarande
  äldre revisioner. Du väljer protokoll genom att välja paket. Se
  [versionsinformationen för 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  och
  [den moderna serverguiden](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Välj det moderna protokollet uttryckligen. Utan inställningen
  använder en server eller anslutning fortfarande det äldre protokollet:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Se
    [MCP 2026-07-28 (”Modern”) Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: ange `protocol: MODERN` för varje
    `spring.ai.mcp.client.streamable-http.connections.<name>` entry. Se
    [MCP 2026-07-28 (”Modern”) Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** är inte det officiella MCP-SDK:t. I
  [SDK-listan](https://modelcontextprotocol.io/docs/sdk) anges
  `modelcontextprotocol/java-sdk` för Java. Ett LangChain4j-exempel visar inte att det uppfyller
  kraven för 2026-07-28.

## Äldre tillståndslös är inte tillståndslös för juli

SDK:ts äldre tillståndslösa server (`McpStatelessSyncServer` med
`HttpServletStatelessServerTransport`) använder 2025-11-25 och tidigare
revisioner. Att köra den utan sessioner gör den inte till en server för 2026-07-28.
I versionsinformationen för 2.2.0 placeras det nya protokollet i ett eget paket ”för att
skilja detta ’moderna, tillståndslösa’ protokoll från den ’äldre, tillståndslösa’
implementationen”.

## Vad ändras

- Det finns ingen `initialize` handskakning. Den moderna servern avvisar `initialize`
  med ett fel om version som inte stöds. Klienter anropar `server/discover`, eller skickar en
  begäran direkt.
- Varje begäran innehåller protokollversionen, klientens funktioner och klientens
  information i `_meta`. Om kuvertet saknas returneras Invalid Params (`-32602`), och en
  version som inte stöds ger `-32022`.
- Det finns inget `Mcp-Session-Id` huvud. Tillståndet lagras i serverutfärdade handtag
  som är knutna till anroparen.
- HTTP-klienter skickar `Mcp-Method` och `Mcp-Name`, och servern kontrollerar dem
  mot innehållet (`-32020` om de inte stämmer överens).
- Serverinitierade begäranden ersätts av begäranden med flera turer: servern
  returnerar ett resultat med `resultType: "input_required"`. Roots,
  sampling och loggning är
  [föråldrade](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Se
  [ändringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nivå och tillägg

Java är på nivå 2 i [SDK-listan](https://modelcontextprotocol.io/docs/sdk).
På [sidan om SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers) står det att
SDK:er på nivå 2 ”underhålls aktivt och arbetar mot fullt stöd för specifikationen”.
En nivå innebär aldrig att tillägg stöds: samma sida säger att
protokolltillägg som Tasks ”inte krävs på någon nivå”. Java SDK
2.2.0 listar Tasks under ”Ännu inte stöd” för
[servern](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
och listar ”Tillägg, inklusive Tasks” för
[klienten](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Påstå inte att Java har stöd för tillägg utifrån det här kortet.

## Kör paritetstestet

Java-porten av
[lektionen om tillståndslös kärna](../../17-stateless-core/solution/java/README.md) kör
samma språkneutrala tester som Python-, TypeScript- och C-# lösningarna.
Använd Temurin JDK 25.0.5.1+2, Maven 3.9.x och Python 3.13.17. Kör från
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Förvänta dig:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolltest:** `Ran 5 tests` och `OK`.
- **Transkripttest:** `Ran 1 test` och `OK`. Testet spelar upp alla nio steg
  i den gemensamma trådtranskriptionen.

Dessa kontroller omfattar upptäckt, kuvertet för varje begäran och versionsfel,
cachetips med en fast verktygsordning samt ett handtag som är knutet till anroparen över
två repliker. De omfattar inte begäranden med flera turer,
`subscriptions/listen`, resurser eller några tillägg.

## Kör övningen med den äldre motparten

Den [Java-övning med äldre motpart](../solution/java/README.md) ansluter SDK 2.2.0:s
moderna och äldre klienter till samma frysta Python-motparter som Python-
lösningen och kontrollerar trafiken. Använd samma JDK och Maven samt Python 3.10 eller
senare som `python`. Kör från
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Förvänta dig `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testerna
observerade följande om SDK 2.2.0:

- **Ingen automatisk reservlösning.** Den moderna klienten skickar aldrig
  `initialize`, och den äldre klienten gör det alltid. Att välja paket är att
  välja epok, så lösningen använder en reservlösning endast om du väljer det.
- **Den moderna klienten testar inte själv.** Anropa `discover()` först.
  Utan det lyckas en `tools/call` mot en peer med 2025-11-25 utan fel,
  eftersom klienten behandlar ett saknat `resultType` som fullständigt. Endast ett spår
  upptäcker det.
- **Den moderna klienten validerar inte `structuredContent`** mot
  `outputSchema`. Lösningen validerar med SDK:ts
  `JsonSchemaValidator`. Den äldre klienten validerar endast när du anropar
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 och 403 returneras som `McpHttpStatusException`** med status,
  huvuden och innehåll, så `WWW-Authenticate` utmaningen finns kvar. Lösningen
  skickar aldrig `initialize` efter dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->