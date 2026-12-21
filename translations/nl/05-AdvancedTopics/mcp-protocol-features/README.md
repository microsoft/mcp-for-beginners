# Protocolfuncties in een staatloze MCP-applicatie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alle uitvoerbare Python-voorbeelden gebruiken **3.13.17** en de officiële `mcp` SDK
**2.3.0**. Installeer [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) voor
`pytest` **9.2.0** en de vastgezette afhankelijkhedenset.

**Fase 5 · Gevorderd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md),
en bereid vervolgens de [lokale testomgeving](../README.md#run-and-validate).
Time-to-live (TTL) geeft aan hoelang een resultaat in de cache opnieuw mag worden gebruikt.
JSON-RPC is het berichtformaat dat wordt gebruikt voor verzoeken, antwoorden en fouten.
Server-sent events (SSE) vervoeren servergebeurtenissen via HTTP.

## Leerdoelen

- Ontdek servermogelijkheden zonder initialisatie-handshake.
- Oefen met tools, resources, resourcetemplates en prompts.
- Rapporteer verzoekgebonden voortgang en ruim geannuleerd werk op.
- Voltooi een verzoek met meerdere roundtrips (MRTR).
- Maak onderscheid tussen protocolfouten en fouten bij tooluitvoering.
- Pas actuele cachehints, loggingregels en grenzen voor extensies toe.

## De echte voorbeelden uitvoeren

Vanuit `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

De [server](../../../../05-AdvancedTopics/samples/advanced_server.py) en de
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) vormen de uitvoerbare bron voor deze
les. De client start een echt stdio-subproces met `sys.executable`,
gebruikt `Client(..., mode="2026-07-28")`, en roept discovery, het opvragen van tools,
het lezen van resources, het ophalen van prompts en een tool die om input vraagt aan. De client roept geen
`initialize()` aan en kondigt Roots, Sampling of Logging niet aan.

De client toont `Protocol: 2026-07-28 complete`, een lijst met tools, de resource,
en resultaten van de korte en observatietools. De testopdracht geeft een
geslaagd/mislukt-overzicht. Als de `mcp` import mislukt, activeer dan de omgeving vanuit
de [module-installatie](../README.md#run-and-validate) en voer de opdrachten opnieuw uit.

## Discovery en verzoekmetadata

`server/discover` maakt de ondersteunde versies, mogelijkheden en server-
identiteit bekend. Elk verzoek bevat afzonderlijk de versie en client-
mogelijkheden in `_meta`; identificatie van de client wordt aanbevolen. De SDK
voegt deze velden toe. Discovery is geen geverifieerde sessie en verleent geen
toestemming. Vertrouw clientidentiteitsmetadata niet als bewijs van de aanroeper.

De client roept expliciet `client.session.send_discover("2026-07-28")`,
aan, valideert de geretourneerde `DiscoverResult`, en neemt deze over. In SDK 2.3.0 kan het afdwingen van een
moderne modus synthetische discovery vooraf invullen; alleen
`session.discover()` daarna aanroepen bewijst niet dat er een wire-probe heeft plaatsgevonden.
Door het echte resultaat over te nemen, wordt lokale metadata bijgewerkt zonder een protocol-
sessie aan te maken.

Succesvolle gewone resultaten bevatten `resultType: "complete"`. Discovery,
lijsten, het lezen van resources en lijsten met resourcetemplates bevatten ook `ttlMs`
en `cacheScope`. Een TTL van nul betekent dat hergebruik op basis van versheid niet is toegestaan. Privégegevens in de cache
moeten beperkt blijven tot de geautoriseerde aanroeper, zelfs als een resource-URI overeenkomt.
Geef tools een deterministische volgorde; alfabetische volgorde is niet vereist.

## MRTR

De `prepare_brief` tool vereist een niet-gevoelige keuze van de doelgroep:

1. De client roept de tool aan met een onderwerp.
2. De server controleert de elicitation-mogelijkheid van de client en retourneert een
   `InputRequiredResult` met een `elicitation/create` verzoek en objectschema.
3. De client verzamelt de doelgroep en probeert dezelfde tool opnieuw aan met
   `inputResponses`, met een nieuwe JSON-RPC-verzoek-ID.
4. De server leest `ctx.input_responses`, valideert het antwoord en retourneert
   de voltooide briefing.

De API op hoog niveau `Client` verwerkt nieuwe pogingen via de callback. De test
gebruikt `client.session.call_tool(..., allow_input_required=True)` om het
tussenresultaat te inspecteren en het antwoord expliciet te leveren. De legacy back-channelhelper van SDK 2.3.0 wordt bewust
`ctx.elicit()` niet **niet** gebruikt door de moderne
server. Er wordt geen werk met neveneffecten uitgevoerd voordat het antwoord is gevalideerd.

Een ondoorzichtige `requestState`moet, indien aanwezig, ongewijzigd worden teruggestuurd. Bescherm
serverstatus die van invloed is op toegang of bedrijfslogica met integriteits-, principal-,
verzoekparameter- en vervalbinding. Eenmalige acties vereisen ook serverzijdige
bescherming tegen herhaling. Voor dit alleen-lezen doelgroepvoorbeeld is geen voortzettings-
status nodig en wordt elicitation niet behandeld als authenticatie of goedkeuring van een actie.

## Voortgang en annulering

`stream_observations` verwerkt een begrensde synthetische batch. Voor elk voltooid
record wordt `ctx.report_progress(...)`geproduceerd; het resultaat wordt pas geretourneerd wanneer
de batch is voltooid. Een client geeft een voortgangscallback op om deze
verzoekgebonden meldingen te ontvangen.

Gebruik annuleringsbewuste await-bewerkingen, begrensde batches, deadlines en `finally`
opschoning. Vang `BaseException` niet op en onderdruk annulering niet. Het annuleren van een
MCP-verzoek maakt een downstream-write niet ongedaan. Bepaal voordat je een defect
verzoek opnieuw probeert of de applicatie een idempotentiesleutel nodig heeft.

Langdurige wijzigingsmeldingen horen bij `subscriptions/listen`, een expliciet ingeschakelde
stream na het POST-antwoord, niet bij een zelfstandige GET of een SSE-kanaal voor de hele sessie.
Voortgang voor één bewerking blijft op de antwoordstream van die bewerking.

## Resources, prompts en fouten

De server biedt `lesson://catalog`, de template
`lesson://documents/{document}`, en `review_evidence`. De documentparameter
staat op een toelatingslijst, in plaats van als bestandssysteempad te worden geïnterpreteerd. Een prompt
maakt voorgestelde modelinvoer; het is geen uitvoerbaar autorisatiebeleid.

| Fouttype | Huidige afhandeling |
| --- | --- |
| Niet-ondersteunde versie | JSON-RPC `-32022`, met ondersteunde versies |
| HTTP-routering/niet-overeenkomende header | JSON-RPC `-32020` |
| Vereiste mogelijkheid ontbreekt | JSON-RPC `-32021` |
| Resource ontbreekt of ongeldige parameters | JSON-RPC `-32602` |
| Onbekende methode | JSON-RPC `-32601` |
| Toolvalidatie/providerfout | Toolresultaat met `isError: true` |

Bij Streamable HTTP draagt de statuscode een deel van het antwoord:

- Een niet-ondersteunde methode, zoals de verwijderde `ping`, retourneert HTTP `404` met
  `-32601`. Dat verschilt van een kale `404` van een endpoint dat helemaal geen
  MCP spreekt.
- Een geaccepteerde notification-POST retourneert `202 Accepted` zonder body. De kernspecificatie van juli
  definieert geen clientmelding die een HTTP-client moet verzenden; om een
  HTTP-verzoek te annuleren, sluit je de response.
- Wanneer een aanroep voortgang meldt voordat deze is voltooid, commit de server een
  `text/event-stream` antwoord. Servers SHOULD dit versturen `X-Accel-Buffering: no` zodat
  proxy's het niet bufferen, en periodieke SSE-commentaren houden de verbinding actief. Een aanroep die
  niets verstuurt, retourneert gewone JSON.

`test_http_request_contract_and_boundary` en
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
in [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) controleren elk geval.

Werp de `ToolError` van de SDK op voor verwachte toolfouten; retourneer geen
schijnbaar geslaagde tekenreeks die begint met "Error". Maak geen provider-
URL's met sleutels, tokens of onbewerkte uitzonderingspayloads openbaar.

## Logging en extensies

Schrijf operationele logs voor stdio naar stderr, nooit naar stdout. Geef de voorkeur aan
OpenTelemetry voor telemetrie in productie. Protocol Logging is verouderd; stel, als je dit
onderhoudt, `io.modelcontextprotocol/logLevel` in op **elke** aanroep die dit aanvraagt
en verstuur geen protocolbericht voor aanroepen die dit weglaten. `logging/setLevel`
en `ping` zijn verwijderd.

Langlopende Tasks zijn buiten de kern geplaatst en ondergebracht in de
[Tasks-extensie](https://modelcontextprotocol.io/extensions/tasks).
Onderhandel expliciet over ondersteuning van extensies. Kopieer geen voormalige experimentele
`tasks/result` of `tasks/list` voorbeelden naar een actuele implementatie. Dit
begrensde kernvoorbeeld kondigt Tasks niet aan.

## Oefenen

Inspecteer het onbewerkte MRTR-resultaat in de test. Wijs elicitation af en bevestig
dat er geen briefing wordt geretourneerd. Voeg een annuleringstest toe rond een providerbewerking
die je beheert, inclusief het opruimen van de resources, in plaats van aan te nemen dat annulering
een externe actie ongedaan maakt.

## Controleren en samenvatten

Geeft een `input_required` resultaat toestemming voor een neveneffect? Nee. Het vraagt om
aanvullende invoer; autorisatie en eventueel vereiste goedkeuring blijven gescheiden.
Discovery beschrijft mogelijkheden, en elk huidig verzoek bevat zijn eigen
metadata in plaats van te vertrouwen op een protocolsessie.

## Referenties

- [Revisiegeschiedenis](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK-broncode op v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wat hierna?

**Vorige:** [aangepast transport](../mcp-transport/README.md) ·
**Volgende:** [adversariële redenering met meerdere agents](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->