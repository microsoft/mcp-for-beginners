# Staatloze kern met Java

> Deze les richt zich op [de MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer discovery, metadata per verzoek, expliciete handles en autorisatie tussen replica's
met de officiële MCP Java SDK. Lees de
[les en de waarschuwing dat identiteiten alleen lokaal zijn](../../README.md) voordat je de HTTP-
modus uitvoert.

Deze port gebruikt alleen de moderne API van de SDK, `io.modelcontextprotocol.modern`. Er wordt
geen gebruikgemaakt van de verouderde `io.modelcontextprotocol.server` - en
`io.modelcontextprotocol.client` -pakketten of Spring. De port gedraagt zich net als de Python-,
TypeScript- en C-# oplossingen en slaagt voor dezelfde taalonafhankelijke tests.

## Vereisten en installatie

Gebruik Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x en Python 3.13.17 voor
de testprogramma's uit de standaardbibliotheek. In deze directory:

```powershell
mvn -B -ntp clean verify
```

Dit wordt gecompileerd met `--release 25`, voert drie JUnit-tests uit en bouwt twee
uitvoerbare JAR-bestanden: `target\server.jar` en `target\client.jar`. Bij het compileren worden
waarschuwingen als fouten behandeld.

De vastgezette versies zijn:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus de Jackson 3 JSON-
  mapper).
- `tomcat-embed-core` 11.0.29, de servletcontainer waarop de SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, die naar stderr logt zodat STDIO schoon blijft.
- JUnit 6.1.3.

De SDK zelf bevat `reactor-core` 3.9.0-RC1, de versie die
`mcp-core` 2.2.0 opgeeft. Dit voorbeeld overschrijft die versie niet.

De bronbestanden staan in `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` bevat de twee tools en de gedeelde basketopslag:
  door de server uitgegeven handles die aan de aanroeper zijn gebonden, een vervaltijd van 300 seconden en een
  limiet van 100 baskets.
- `StatelessServer.java` voert één SDK `McpServer` uit via STDIO, of met `--http`
  worden twee Tomcat-replica's achter een gateway uitgevoerd.
- `LocalBoundary.java` is een servletfilter met controles voor Origin, Host en
  onderwijstokens. Het geeft de aanroeper via de transportcontext door aan de SDK
  .
- `Gateway.java` is een round-robin HTTP-gateway die een `X-Replica` header
  aan elk antwoord toevoegt.
- `StatelessClient.java` is de SDK-client: discovery, een probe met een niet-ondersteunde versie, hints voor caching en een handle die op een andere replica verdergaat.
  is de SDK-client: discovery, een probe met een niet-ondersteunde versie, hints voor caching en een handle die op een andere replica verdergaat.

## Uitvoeren

```powershell
java -jar target\client.jar
```

De client start `target\server.jar` via STDIO en toont:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

De client legt de revisie vast en voert echte discovery uit, zonder terugval naar verouderde
functionaliteit.

Laat deze server voor HTTP actief:

```powershell
java -jar target\server.jar --http
```

Deze toont `{"url":"http://127.0.0.1:8017/mcp"}`. Gebruik `--port 0` om een
vrije poort te kiezen. Open een andere terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Verwacht `Created on A; continued on B` (of `B` daarna `A`) en
`Documents: guide`. Stop de server met Ctrl+C.

## Controleren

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

Verwacht:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocoltest:** vijf geslaagde tests.
- **Transcripttest:** één geslaagde test die alle negen stappen van het
  gedeelde wire-transcript afspeelt.
- **Inspector:** twee tools, in deze volgorde: `create_basket` daarna
  `add_document`.

De tests starten en stoppen hun eigen servers. De herkomst van de API en de beperkingen van het bewijsmateriaal
staan in de [les](../../README.md#inspector-and-source-provenance).

## Wat de Java SDK hier wel en niet doet

De SDK verzorgt de protocolkern. Dit voorbeeld gebruikt de SDK voor:

- `server/discover` en de envelop per verzoek. Een verzoek zonder `_meta` envelop per verzoek. Een verzoek zonder
  `_meta` levert Invalid Params op (`-32602`). Een niet-ondersteunde versie levert
  `-32022`op, met de ondersteunde versies vermeld in `data.supported`.
- Hints voor caching. `ToolsFeature.ofSync` staat standaard ingesteld `tools/list` op `ttlMs=0` en
  `cacheScope=private`. De repository retourneert de tools in een vaste volgorde.
- Controleren of de `Mcp-Method` en `Mcp-Name` headers overeenkomen met de body, met
  `-32020` bij een afwijking.
- Toolargumenten en gestructureerde resultaten valideren aan de hand van de invoer-
  en uitvoerschema's van elke tool.
- Host-headercontroles via `DefaultServerTransportSecurityValidator`.
- Via HTTP is er geen sessieheader. Elk verzoek wordt afzonderlijk afgehandeld, zodat de
  gateway het naar een van beide replica's kan sturen.

Het voorbeeld voegt zelf een aantal zaken toe; sommige onderdelen zijn niet geïmplementeerd:

- **Origin-validatie.** De les accepteert alleen `http` Origins voor
  `localhost` of `127.0.0.1`; lege Origins en Origins buiten de loopbackadressen krijgen een 403.
- **Identiteit van de aanroeper.** De koppeling van bearer tokens aan aanroepers is voorbeeldcode en
  accepteert alleen de twee gedocumenteerde lokale onderwijstokens. De SDK biedt de
  `contextExtractor` hook waarmee de aanroeper aan tools wordt doorgegeven. Via STDIO zijn er
  geen headers, dus de aanroeper is `local-process`.
- **Probe met een niet-ondersteunde versie.** De SDK-client verstuurt altijd zijn eigen protocolversie. De client stelt de
  aanvraag-envelop handmatig samen en `1900-01-01` verstuurt die via de
  methode van het SDK-transport. `exchange` Replica's en gateway
- **Beide replica's draaien in één JVM en delen de basket.** opslag en de sleutel waarmee de status van verzoeken met meerdere roundtrips wordt versleuteld. Een vloot van
  afzonderlijke processen zou een database en een geconfigureerde gedeelde sleutel nodig hebben. De
  gateway is voorbeeldcode en maakt geen deel uit van de SDK.
  Niet getest
- **Verzoeken met meerdere roundtrips.** worden ondersteund door de SDK, net als resources, maar worden (`input_required`),
  `subscriptions/listen`in deze les niet gebruikt; daarom testen de tests ze niet.
  Niet ondersteund
- **De Tasks-extensie wordt niet ondersteund door Java SDK 2.2.0.** server
  ([client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [Dit voorbeeld maakt geen aanspraak op ondersteuning van extensies.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Stabiliteit van de API
- **De moderne API kan tot versie 3.0 veranderen in minor releases..** Tijdelijke mappen
- **Tomcat maakt lege tijdelijke mappen aan onder.** . Je kunt ze na een uitvoering verwijderen.
  `%TEMP%\mcp-for-beginners-17-java`Verschillen bij de migratie

## Dit zijn de wijzigingen ten opzichte van een Java-server die is geschreven voor de revisie van 2025-11-25.

Bronnen: de
releaseopmerkingen van Java SDK 2.2.0
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[MCP Server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[en de (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
changelog van de specificatie [Zie voor API-wijzigingen binnen de 2.x-reeks](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
MIGRATION-2.0.md
[De API kiezen](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Een server uit de periode van 2025-11-25 gebruikt de verouderde.** . Deze server gebruikt
  `io.modelcontextprotocol.server.McpServer`. Je kiest het protocol door
  `io.modelcontextprotocol.modern.server.McpServer`het pakket te kiezen; er wordt niets automatisch omgeschakeld.
  Handshake
- **De.** en `initialize` uitwisseling is `notifications/initialized` vervallen. De moderne server wijst
  af met een foutmelding voor een niet-ondersteunde versie. Clients roepen `initialize` aan of sturen rechtstreeks een verzoek.
  Mogelijkheden en versie `server/discover`Deze werden één keer per verbinding onderhandeld. Nu
- **worden ze bij elk verzoek meegestuurd in.** , en
  Sessies `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Er is geen
  `clientInfo`).
- **header en geen status per sessie..** De server verstuurt geen sessieheader. De status bevindt zich in door de server uitgegeven handles `Mcp-Session-Id` die aan de aanroeper zijn gebonden.
  HTTP-headers
  Clients versturen
- **en.** , en de server `Mcp-Method` controleert ze aan de hand van de body. `Mcp-Name`Catalogi
  Specificaties die op de server zijn geregistreerd, worden vervangen door
- **repositories die je implementeert, zoals.** , met hints voor caching.
  Verzoeken van server naar client `McpSyncToolRepository`Sampling, elicitation, roots en ping worden
  vervangen door resultaten. Roots, sampling en logging zijn
- **verouderd..** De verouderde staatloze optie
  met `input_required` is niet het protocol van 2026-07-28. Deze blijft
  2025-11-25 en eerdere revisies spreken. In de releaseopmerkingen van 2.2.0 staat dat het moderne

pakket bestaat "om dit 'moderne, staatloze' protocol te onderscheiden van de (`McpStatelessSyncServer` 'verouderde, staatloze' implementatie". Als je Spring AI 2.1.0 gebruikt, selecteer dan expliciet de
`HttpServletStatelessServerTransport`) modus; een verouderde standaard maakt een server niet conform aan
het protocol van 2026-07-28.
het protocol van 2026-07-28.
het protocol van 2026-07-28.
`MODERN` het protocol van 2026-07-28.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->