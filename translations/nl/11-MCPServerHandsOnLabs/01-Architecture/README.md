# Kernarchitectuurconcepten

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
Dit is een architectuurles voor de [gedeelde app](../solution/README.md),
geen tweede zelfstandige server.
Reken op 45–90 minuten, exclusief installatie en downloads. Lees eerst de
[inleiding](../00-Introduction/README.md) eerst; de offline oefening
vereist ook de [installatie van de oplossing](../solution/README.md#run-without-external-services).

## Leerdoelen

- Analyseer de protocol-, bedrijfs-, data- en infrastructuurlagen.
- Leg de verantwoordelijkheid van elk onderdeel uit.
- Ontwerp een relationeel schema voor meerdere tenants.
- Implementeer pooling en beheer de levensduur van resources.
- Pas patronen voor foutafhandeling en logging toe.
- Evalueer de afwegingen in de architectuur.

## Volg de afhankelijkheidsgrafiek

| Bestand | Verantwoordelijkheid | Lees dit voor |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tools, controles van principals, MRTR | Grens van aanvragen |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Instellingen, repository- en embedderprotocollen, echte adapters | Levensduur van resources en SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Retail-tabellen, sleutels, RLS en indexen | Data-integriteit |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Officiële client, expliciete ontdekking en aanroepen | Protocolstroom aan de hostzijde |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Inname van embeddings, alleen voor operators | Scheiding van lees- en schrijfrechten |

`create_server(repository, embedder, principal)` combineert de officiële SDK met
geïnjecteerde externe afhankelijkheden. In productie worden echte adapters gemaakt in
`dependencies`; tests maken fakes aan in het testpakket. Er is geen productie-
omgevingsvariabele die de beveiliging uitschakelt of de database vervangt door nepgegevens.

Tijdens de productielevenscyclus worden één keer een pool en HTTP-client geopend en bij het
afsluiten gesloten. Elke databasebewerking krijgt een eigen verbinding en transactie.
Bewaar nooit een gereserveerde verbinding, winkelkeuze of bearer-token op een
procesglobaal object voor de "huidige gebruiker".

## Scheid de levensduur van het transport van bevoegdheden

Aanvragen in MCP 2026-07-28 zijn op zichzelf staand. Hergebruik van een HTTP-verbinding of stdio-
pijp authenticeert geen nieuwe bewerking. De principal van het lokale proces wordt
vastgesteld door de vertrouwde operator, terwijl elke toolaanroep de winkel en
queryparameters opgeeft.

Leid voor gebruik op afstand door meerdere gebruikers een principal af uit een token dat bij
**elk HTTP-verzoek**, wordt gevalideerd, en gebruik die principal die aan dat verzoek is gebonden binnen dezelfde service-
grens. Maak deze niet `ALLOWED_STORES` door de client beheerbaar en gebruik geen doorgestuurde header
als identiteit zonder een beschermde, geauthenticeerde gatewayovereenkomst.

Voor deze begrensde query's is geen applicatiehandle nodig die meerdere aanroepen overleeft. Als je
paginering of een rapporttaak toevoegt, maak de handle dan expliciet, ondoorzichtig, kortlevend,
herroepbaar en gekoppeld aan de geauthenticeerde aanroeper, tenant, bewerking en
genormaliseerde argumenten. Autoriseer elke opvraging opnieuw. Een handle is geen bearer-
referentie en geeft geen toestemming om de winkel te wijzigen.

## Ontwerp de databaselaag

Elke tabel die eigendom is van een tenant bevat `store_id`. Samengestelde foreign keys voorkomen dat
een regelitem in de ene winkel verwijst naar een product of verkoop in een andere winkel.
Query's bevatten een expliciet winkelpredicaat **en** gebruiken RLS als extra beveiligingslaag.

`PostgresRepository.connection` opent `transaction(readonly=True)` en voert aanroepen uit
`set_config('app.store_id', $1, true)`. De uiteindelijke `true` maakt de context
lokaal voor de transactie. Commit, rollback en annulering moeten allemaal de
verbinding vrijgeven zonder dat de winkel van de volgende aanroeper eraan gekoppeld blijft.

De runtime-rol is geen eigenaar van tabellen, superuser of `BYPASSRLS` rol. Deze heeft uitsluitend
SELECT-rechten. De pool beperkt het aantal gelijktijdige verbindingen tot vijf en
hanteert een time-out van tien seconden voor opdrachten en een/time-out voor statements. Dit zijn voorbeeldlimieten,
geen universeel advies voor dimensionering.

## Kies nuttige fouten en telemetrie

Verwachte fouten met invoer, autorisatie en afhankelijkheden worden toolfouten,
geen lege, succesvolle rapporten. Details van de database-/provider blijven in de diagnostiek voor operators, uitsluitend als opgeschoonde
fouttypen. Toolnamen en verstreken tijd zijn veilige operationele labels; ruwe prompts, SQL-waarden, tokens en klantgegevens
zijn dat niet.
niet.

De rapportagetool schrijft een opgeschoond aantal rijen naar stderr via de
`logging` module. Er worden geen MCP-logmeldingen verstuurd: protocol-logboekregistratie
(`logging/setLevel`, `notifications/message`) is verouderd in 2026-07-28, dus
het voorbeeld is niet afhankelijk van de verouderde loghelper van de SDK. Een aanvraag die de
opgeeft `io.modelcontextprotocol/logLevel` ontvangt nog steeds geen
protocol-logmelding. Operatorlogboeken blijven op stderr, zodat stdout MCP
JSON-RPC blijft.

## Oefening

Voer [de offline testsuite](../solution/README.md#run-without-external-services).
Volg één geslaagd rapport en één databasefout door de broncode en tests. Teken daarna
zelf een grens tussen lagen voor een principal op afstand die met een token is geauthenticeerd,
zonder de repository-interface te wijzigen.

Vergelijk een RLS-ontwerp met een gedeeld schema met afzonderlijke databases per tenant. Bespreek
het aantal verbindingen, migraties, herstel van back-ups, fouten van operators en de
impactomvang. Leg uit waarom indexscans afdwingen of een pool vergroten zonder metingen
de prestaties kan verslechteren.

Controleer je antwoord: een winkelinstelling die lokaal is voor de transactie vervalt aan het einde van de transactie,
terwijl de pool de verbinding opnieuw kan gebruiken. Een afzonderlijke database per tenant biedt
een andere isolatiegrens, maar brengt extra werk met zich mee voor provisioning en migraties.

## Wat je hebt geleerd

Deel infrastructuur, niet impliciete gebruikersbevoegdheden.
[Vorige: inleiding](../00-Introduction/README.md) |
[Volgende: beveiliging en multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->