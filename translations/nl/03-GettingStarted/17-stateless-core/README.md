# Stateless aanvragen en expliciete handles

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Maak een mandje aan op server A en voeg daarna een document toe op server B. Een gewone
round-robin-gateway wisselt aanvragen af zonder sticky routing. Het mandje is
applicatiegegevens, geen protocolsessie.

## Leerdoelen

- Ontdek een server via STDIO en selecteer een ondersteunde protocolrevisie.
- Verzend onafhankelijke aanvraagmetadata en bijbehorende HTTP-routeringsheaders.
- Geef een door de server aangemaakte handle door tussen aanroepen en autoriseer elk gebruik.
- Vervang Roots door een documentargument op de toelatingslijst.
- Bekijk `resultType`, privécachehints en versie-fouten op de lijn.

## Vereisten

Voltooi [je eerste server](../01-first-server/README.md) en
[je eerste client](../02-client/README.md). Kies één lokale implementatie:

| Taal | Runtime | Vastgepinde SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaire pakketten 2.4.0; Node-adapter 2.1.2 | [TypeScript-oplossing](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` en ASP.NET Core-integratie 2.4.1 | [C# oplossing](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderne API) | [Java-oplossing](solution/java/README.md) |
| Rust | Rust 1.100.1, editie 2024 | `rmcp` 3.12.1 | [Rust-oplossing](solution/rust/README.md) |

Er zijn geen cloudresources, model-API of privéreferenties nodig. De eerste
stabiele SDK-releases met ondersteuning staan vermeld in de
[tabel met ondersteunde versies](../../working/mcp-2026-07-28-migration.md#sdk-support).
Deze voorbeelden pinnen de nieuwere doelen van de repository vast in plaats van terug te gaan naar die
minimale versies. Alle vijf servers doorstaan dezelfde `test_protocol.py` en
`test_transcript.py` controles op de draad. De Java- en Rust-implementaties behandelen alleen de kernuitwisseling: ontdekking, metadata per aanvraag
en het mandje-handle. In hun README-bestanden staat wat ze niet behandelen. `_meta`, `-32022`, geordende `tools/list`,
en het mandje-handle. In hun README-bestanden staat wat ze niet behandelen.

## Voer de oefening uit

Volg in de map van de gekozen oplossing de installatie-instructies. Voer eerst de client uit:
deze start een echte STDIO-server en test de ontdekking, in plaats van aan te nemen dat een
pakketversie compatibiliteit bewijst. Start in HTTP-modus de server in één terminal
en voer de client uit met `--url http://127.0.0.1:8017/mcp` in een andere.

Het HTTP-programma start twee onafhankelijke MCP-listeners en een gateway in één
proces. Beide listeners delen een begrensde applicatieopslag. Het programma toont:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

De client maakt een mandje aan en geeft het onvoorspelbare `basket_id` door aan
`add_document` met `document: "guide"`. De uitvoer bevat `guide`; Python
toont ook `Created on A; continued on B` (de volgorde kan worden omgekeerd).
De protocoltests controleren in elke taal dat aanmaken en voortzetten verschillende
replica's bereiken.

Elke HTTP-aanvraag bevat `Mcp-Method`, `MCP-Protocol-Version`, en voor
`tools/call`, `Mcp-Name`. De gateway behoudt deze headers; de SDK controleert
ze aan de hand van de JSON-RPC-envelop. De metadata bevat de protocolversie, client
mogelijkheden en clientinformatie bij **elke** aanroep.

## Belangrijke grenzen

> [!WARNING]
> De openbare strings `Bearer local-alice` en `Bearer local-bob` zijn onderwijs-
> identiteiten, geen productieauthenticatie. Elke lokale gebruiker die ze kent, kan
> zich voordoen als een van beide identiteiten. Alle listeners binden aan loopback, beperken Host
> en accepteren alleen `http` Origin-headers voor `localhost` of `127.0.0.1`.
> Lege, ongeldige en andere Origins worden geweigerd. Stel deze eindpunten niet bloot
> en tunnel ze niet.

De STDIO-procesgrens levert de vaste identiteit `local-process`.
Noch `clientInfo` noch een toolargument stelt een identiteit vast. Een onbekende
HTTP-onderwijsreferentie wordt geweigerd voordat de SDK-handler wordt aangeroepen.

Een mandje is van de maker, verloopt na vijf minuten en bevat alleen
document-ID's op de toelatingslijst. Een andere identiteit kan het niet gebruiken. Beschouw
`basket_id` als een claimticket, niet als een sleutel tot het mandje van iemand anders: het vertelt
de server welk mandje je bedoelt, maar bewijst niet dat je het mag gebruiken. De
server controleert bij elke aanroep of de identiteit van de aanroeper overeenkomt met die van de eigenaar van het mandje.
`../private.txt`
is geen pad om te openen: het is een onbekende sleutel. Een toevoeging herhalen maakt geen
duplicaten. De opslag bevat maximaal 100 actieve mandjes en verdwijnt bij een herstart.

Dit is **geen** voorbeeld van gedistribueerde persistentie: afzonderlijke processen zouden
een gedeelde database met atomaire autorisatie en updates nodig hebben. Het aanmaken van een handle
is niet idempotent; probeer het niet blind opnieuw na een onzekere reactie.

## Bekijk compatibiliteit, caching en fouten

Normale resultaten bevatten `resultType: "complete"`. De ontdekkings-/lijstresultaten tonen
SDK-cachehints; in deze oefening blijven tooloverzichten op `ttlMs: 0`,
`cacheScope: "private"`. Er wordt geen cache geïmplementeerd en er wordt geen isolatie bij cachehits
geclaimd. Deel nooit caller-specifieke gegevens uit de cache alleen omdat de methodenaam
overeenkomt.

De tests verzenden een niet-ondersteunde revisie in een nieuw STDIO-proces en verwachten
`-32022`, en tonen daarna een geldige HTTP-aanvraag na een versieafwijzing.
De Python-client demonstreert dit alleen-lezen herstel bovendien rechtstreeks.
Automatische TypeScript-onderhandeling staat alleen `2026-07-28`toe; C# pint die revisie vast.
Geen van beide valt stilzwijgend terug op een verouderde handshake.

Dezelfde tests controleren de stabiele toolvolgorde, ontbrekende metadata (`-32602`),
niet-overeenkomende benoemde headers (`-32020`), privé-eigenaarschap, niet-toegestane document-
sleutels, herhaalde toevoegingen en de HTTP-metadata van de daadwerkelijke SDK-clients. Een
transparante testrecorder stuurt door naar de echte SDK-servers; hij
vervangt geen mock-MCP-server. Afzonderlijke gechunkte aanvragen gaan rechtstreeks via
de gateway, zonder de recorder. Bij het bufferen van een aanvraag verwijdert de TypeScript-
gateway de binnenkomende framingheaders, zodat `fetch` de volgende hop van frames wordt voorzien.

## Inspector en herkomst van de broncode

Gebruik de Inspector 2.18.0-opdrachten uit de README van de betreffende taal. Selecteer expliciet de moderne modus
: Inspector gebruikt standaard de verouderde modus. `tools/list` moet tonen
`create_basket` en `add_document`; `tools/call create_basket` een handle retourneert.
Met een Inspector-opdracht wordt een nieuw STDIO-proces gestart, dus een handle blijft niet behouden
tussen afzonderlijke CLI-aanroepen. Gebruik hiervoor de SDK-client of tests.

Bronnen voor onderbouwde API's:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` en
  `src/mcp/server/mcpserver/server.py`
  ([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([broncode](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([broncode](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Zie de [versieregels](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
en het [register met verouderde functies](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Vastgelegde uitvoeringen en beperkingen staan in het [migratierapport](../../working/mcp-2026-07-28-migration.md).

## Wat nu?

Ga verder met [gebruikersinvoer via meerdere retourrondes](../18-multi-round-trip/README.md),
keer terug naar het [leertraject van de module](../README.md#your-learning-path), of bestudeer
[clients voor directe providers](../03-llm-client/README.md) voor modelintegratie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->