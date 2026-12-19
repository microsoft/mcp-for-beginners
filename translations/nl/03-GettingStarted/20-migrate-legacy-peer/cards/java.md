# Java-migratiekaart

> Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik deze kaart om een Java MCP-peer te migreren van de revisie van 2025-11-25 naar
2026-07-28. De kaart behandelt alleen gelijkwaardigheid van kernfuncties en bevat geen oefeningen voor extensies.

## Kies de bibliotheek

- **Officiële SDK.** Gebruik MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  De API van 2026-07-28 staat in `io.modelcontextprotocol.modern.server` (toegangs
  punt `McpServer`) en `io.modelcontextprotocol.modern.client` (toegangs
  `McpClient`)punt. De verouderde `io.modelcontextprotocol.server` en
  `io.modelcontextprotocol.client` pakketten zijn ongewijzigd en ondersteunen nog steeds de
  oudere revisies. Je kiest het protocol door het pakket te kiezen. Zie de
  [releaseopmerkingen van 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  en de
  [moderne serverhandleiding](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selecteer het moderne protocol expliciet. Zonder de
  instelling blijft een server of verbinding het verouderde protocol gebruiken:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Zie
    [MCP 2026-07-28 ("Modern") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: stel `protocol: MODERN` in voor elke
    `spring.ai.mcp.client.streamable-http.connections.<name>` toegang. Zie
    [MCP 2026-07-28 ("Modern") Verbindingen](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** is geen officiële MCP-SDK. De
  [SDK-lijst](https://modelcontextprotocol.io/docs/sdk) vermeldt
  `modelcontextprotocol/java-sdk` voor Java. Een LangChain4j-voorbeeld toont geen
  conformiteit met 2026-07-28.

## Stateless in de oude versie is niet stateless in juli

De stateless server uit de oude SDK (`McpStatelessSyncServer` met
`HttpServletStatelessServerTransport`) ondersteunt 2025-11-25 en eerdere
revisies. Als je deze zonder sessies uitvoert, wordt het geen server voor 2026-07-28.
In de releaseopmerkingen van 2.2.0 staat dat het nieuwe protocol in een eigen pakket is geplaatst "om
dit 'moderne, stateless' protocol te onderscheiden van de 'verouderde, stateless'
implementatie".

## Wat verandert er

- Er is geen `initialize` handshake. De moderne server wijst `initialize`
  af met een foutmelding voor een niet-ondersteunde versie. Clients roepen `server/discover`aan, of versturen rechtstreeks een
  verzoek.
- Elk verzoek bevat de protocolversie, clientmogelijkheden en client
  informatie in `_meta`. Een ontbrekende envelop levert Invalid Params (`-32602`)op, en een
  niet-ondersteunde versie levert `-32022`.
- Er is geen `Mcp-Session-Id` header. De status wordt bijgehouden in door de server uitgegeven handles
  die aan de aanroeper zijn gekoppeld.
- HTTP-clients versturen `Mcp-Method` en `Mcp-Name`, en de server controleert deze
  aan de hand van de body (`-32020` bij een afwijking).
- Door de server geïnitieerde verzoeken zijn vervangen door verzoeken met meerdere rondes: de
  server retourneert een resultaat met `resultType: "input_required"`Roots,
  sampling en logging zijn
  [verouderd](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Zie de
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Niveau en extensies

Java is Tier 2 in de [SDK-lijst](https://modelcontextprotocol.io/docs/sdk).
Op de pagina over [SDK-niveaus](https://modelcontextprotocol.io/community/sdk-tiers) staat
dat Tier 2-SDK's "actief worden onderhouden en toewerken naar volledige ondersteuning van de specificatie". Een niveau garandeert nooit ondersteuning voor extensies: op dezelfde pagina staat dat
protocoluitbreidingen zoals Tasks "voor geen enkel niveau verplicht zijn". Java SDK
2.2.0 vermeldt Tasks onder "Nog niet ondersteund" voor de
server
[en vermeldt "Extensies, waaronder Tasks" voor de](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[Trek op basis van deze kaart geen conclusies over ondersteuning van extensies in Java.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Voer de gelijkwaardigheidstest uit

## De Java-port van de

stateless kernles
[voert](../../17-stateless-core/solution/java/README.md) dezelfde taalonafhankelijke tests uit als de Python-, TypeScript- en C-
oplossingen.# Gebruik Temurin JDK 25.0.5.1+2, Maven 3.9.x en Python 3.13.17. Voer vanuit
het volgende uit:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Verwacht:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocoltest:** `Ran 5 tests` en `OK`.
- **transcripttest:** `Ran 1 test` en `OK`. De test speelt alle negen stappen opnieuw af
  uit het gedeelde wire-transcript.

Deze controles bestrijken discovery, de envelop per verzoek en versiegerelateerde fouten,
cachehints met een vaste toolvolgorde, en een handle die over
twee replica's aan de aanroeper gekoppeld blijft. Ze testen geen verzoeken met meerdere rondes,
`subscriptions/listen`resources of extensies.

## Voer de oefening met de oude peer uit

De [oefening met de oude Java-peer](../solution/java/README.md) verbindt de moderne en verouderde clients van SDK 2.2.0 met dezelfde bevroren Python-peers als de Python-
oplossing en controleert de wire. Gebruik dezelfde JDK en Maven, en Python 3.10 of
hoger als
. Voer vanuit `python`het volgende uit:
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Verwacht `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. De tests
constateerden het volgende over SDK 2.2.0:

- **Er is geen automatische fallback.** De moderne client verstuurt nooit
  `initialize`, en de verouderde client doet dat altijd. Het kiezen van het pakket is
  het kiezen van het tijdperk, dus de oplossing schakelt alleen terug als je daarvoor kiest.
- **De moderne client voert niet zelf een verkenning uit.** Roep eerst `discover()` aan.
  Zonder dit slaagt een `tools/call` naar een peer met 2025-11-25 zonder foutmelding,
  omdat de client een ontbrekende `resultType` als volledig beschouwt. Alleen een trace-
  controle vangt dat op.
- **De moderne client valideert niet `structuredContent`** tegen de
  `outputSchema`. De oplossing valideert met de
  `JsonSchemaValidator`van de SDK. De verouderde client valideert alleen wanneer je
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 en 403 worden ontvangen als `McpHttpStatusException`** met de status,
  headers en body, zodat de `WWW-Authenticate` challenge behouden blijft. De
  oplossing verstuurt nooit `initialize` erna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->