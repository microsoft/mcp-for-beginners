# Paginering en grote resultatensets

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 45–90 minuten, exclusief installatie
en downloads. Gebruik CPython `3.13.17` en de officiële `mcp` SDK `2.3.0`.

Voltooi voordat je begint [praktische implementatie](../README.md) of wees
vertrouwd met het uitvoeren van een Python-client en -server via standaardinvoer/uitvoer
(`stdio`). Een cursor is een door de server aangeleverde bladwijzer voor de volgende pagina; een
ondoorzichtige cursor is een waarde die de client als niet-geïnterpreteerd behandelt.

Leer begrensde pagina's terug te geven, een ondoorzichtige cursor door te geven, een stabiele volgorde te behouden
en ongeldige cursors af te wijzen. De uitvoerbare
[server](../../../../04-PracticalImplementation/pagination/server.py) en [client](../../../../04-PracticalImplementation/pagination/client.py) gebruiken de officiële SDK.

## Waarom pagineren?

Het retourneren van een volledige database of map kan het geheugen uitputten, de eerste
bruikbare reactie vertragen en het context- of verzoekbudget van een client overschrijden. Haal op en
verwerk telkens een begrensde pagina.

MCP ondersteunt cursorpaginering voor `tools/list`, `resources/list`,
`prompts/list`, en `resources/templates/list`. Een pagina bevat vermeldingen en,
als er nog een pagina is, `nextCursor`. De client stuurt die exacte waarde als
`cursor` mee in het volgende verzoek. Een ontbrekende of null-waarde `nextCursor` beëindigt de doorloop.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Voer het volledige voorbeeld uit

Gebruik vanuit deze map Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

De client start zijn eigen subprocess en drukt alle twaalf itemnamen af als JSON.
De testsuite omvat deze catalogus, een fixture met een lege cursor, het cachinglab
en het praktische Python-voorbeeld.
Zoek naar `"items": ["Item 001", ... "Item 012"]` en
`"supported_versions"` met daarin `2026-07-28`. De exacte JSON wordt op
één regel afgedrukt. Druk op Ctrl+C om voortijdig te stoppen.

Als PowerShell de activering blokkeert, gebruik dan rechtstreeks de interpreter:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
en voer daarna `.\.venv\Scripts\python.exe client.py` uit en
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` na
de installatie. Als een import mislukt, controleer dan of de installatieopdracht is geslaagd
in de actieve omgeving.

**Problemen oplossen in Windows:** Ontdekken kan een time-out geven, zelfs met
`PYTHONUNBUFFERED=1`. Als de client of tests een time-out krijgen tijdens het wachten op
`server/discover`, controleer dan je versies van Python en `mcp` , leg de fout vast
en ga er niet van uit dat de catalogus volledig is doorlopen.

De catalogus is openbaar, onveranderlijk en bewust klein gehouden: twaalf resources
die worden aangeboden in pagina's van vier. De catalogus toont geen databaseprestaties of
autorisatie. Beide endpoints zijn lokale stdio-processen, geen externe services.

## De implementatie begrijpen

### Servercallbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) gebruikt de callback van de SDK op laag niveau, `on_list_resources` omdat
de paginering expliciet moet worden aangestuurd. Een callback is een functie die de
SDK aanroept wanneer een verzoek binnenkomt. Deze callback ontvangt paginerings-
parameters en geeft een `ListResourcesResult`terug. De SDK voegt de
gegevens en cachehints van de server toe: privé betekent dat het resultaat niet bedoeld is voor een gedeelde cache,
en een levensduur van nul betekent dat het niet opnieuw als een vers resultaat mag worden gebruikt.

De server herkent alleen de exacte bladwijzers die hij kan uitgeven voor de
catalogusversie `v1`. Hij zet willekeurige invoer nooit om in een ongecontroleerde lijstoffset.
Een lege, onjuist opgemaakte, buiten het bereik vallende of verouderde cursor geeft `-32602`
(`Invalid Params`)terug, in plaats van stilzwijgend opnieuw met de eerste pagina te beginnen. Deze
server geeft nooit `""`uit, dus is een lege cursor hier simpelweg een cursor die hij niet heeft
uitgegeven. Een andere server kan `""` uitgeven als een echte cursor; zie
[Een lege cursor onderscheiden van een ontbrekende cursor](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` lost alleen URI's op die in dezelfde catalogus voorkomen; een onbekend
item geeft ook `-32602`.

De tekenreeksrepresentatie van deze bladwijzers is geen client-API. Clients
mogen deze niet parseren, ophogen of zelf bladwijzers aanmaken.

### Clientdoorloop

[client.py](../../../../04-PracticalImplementation/pagination/client.py) selecteert de huidige protocolversie en stuurt
`server/discover` om te vragen wat de server ondersteunt. De SDK bevat ook een
vooraf ingevuld ontdekkingsresultaat wanneer een versie wordt geselecteerd. Dat lokale resultaat
bewijst op zichzelf niet dat de server een verzoek heeft ontvangen, dus controleert de client de
daadwerkelijke reactie en gebruikt die.

De doorloop doet vervolgens het volgende:

1. Vraagt de eerste pagina op zonder cursor.
2. Verwerkt de geretourneerde vermeldingen en leest hun resources.
3. Geeft `next_cursor` ongewijzigd door.
4. Stopt alleen als er geen volgende cursor is. De controle is `cursor is None`, dus
   een cursor met een lege tekenreeks zet de doorloop voort.
5. Wijst een herhaalde cursor af in plaats van eindeloos door te gaan.

De `iter_pages(client)` helper in [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementeert stappen 1,
3, 4 en 5 en levert pagina voor pagina op.

Deze kleine demonstratie verzamelt twaalf itemnamen voor een leesbare uitvoer.
Verwerk of lever bij grote datasets elke pagina binnen de lus op, in plaats van
alle vermeldingen te bewaren. Beperk ook het totale aantal pagina's, de verstreken tijd en downstream
resourcelezingen volgens het budget van je toepassing.

## Een lege cursor onderscheiden van een ontbrekende cursor

Een verzoek zonder `cursor` vraagt de eerste pagina op. Een verzoek met
`cursor: ""` vraagt de pagina op die de server met de lege tekenreeks heeft aangeduid.
Dit zijn verschillende verzoeken, dus behandel ze verschillend.

De [pagin specificatie](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
zegt:

- Clients **MOETEN** cursors als ondoorzichtige tokens behandelen.
- Een lege tekenreeks is een geldige cursor en mag dus **NIET** worden behandeld als het
  einde van de resultaten.
- Clients **WORDEN AANGERADEN** een ontbrekende `nextCursor` te behandelen als het einde van de resultaten.
- Ongeldige cursors **WORDEN AANGERADEN** te leiden tot een fout met code `-32602`.
- Clients **MOGEN NIET** uitgaan van een vaste paginagrootte.

De [cachingspecificatie](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
voegt eraan toe dat servers **MOETEN** dezelfde `cacheScope` toepassen op alle reactiepagina's
voor een bepaalde lijstaanvraag.

Oefening: vergelijk in Python de cursor met `None`. `if not cursor` en
`if cursor:` behandelen beide `""` als 'geen pagina's meer', waardoor de doorloop voortijdig stopt
en de rest van de lijst ongemerkt weglaat. Vergelijk in TypeScript met
`undefined` in plaats van de waarheidswaarde te testen.

De [pagineringstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) gebruiken een kleine
fixtureserver waarvan de eerste `nextCursor` gelijk is aan `""`. Ze controleren elk geval
afzonderlijk:

| Test | Verzoek | Wat het aantoont |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Geen cursor | De server retourneert de eerste pagina en de `nextCursor` ervan is `""`, wat betekent dat er meer resultaten volgen. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | De server retourneert de tweede pagina, niet de eerste. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | De doorloop stuurt geen cursor, dan `""`, vervolgens `page-3`, retourneert alle vijf items en elke pagina heeft dezelfde `ttlMs` en `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Eerst gecachete pagina, daarna `cursor: ""` | De SDK-client heeft alleen de pagina zonder cursor gecachet. Het `""` verzoek is nog steeds bij de server aangekomen. |

Wijzig om de tests zelf te controleren `if cursor is None` in `iter_pages` naar
`if not cursor` en voer ze uit. De doorlooptest mislukt omdat alleen de eerste
pagina wordt opgehaald. Maak de wijziging daarna ongedaan.

## Kies een cursorstrategie

| Gegevens | Geschikte aanpak | Belangrijke beperking |
| --- | --- | --- |
| Onveranderlijke catalogus | Exacte versiegebonden bladwijzers | Verouderde versies afwijzen |
| Wijzigende tabel | Stabiele sleutel plus tie-breaker | Definieer gedrag bij invoegen/en verwijderen |
| Momentopnamerapport, vastgelegd op één tijdstip | Momentopname-ID en laatste sleutel | Bewaarde momentopnamen laten verlopen |
| Privéquery | Status beveiligen en aan de aanroeper koppelen | Bij elke pagina opnieuw autoriseren |

Wanneer rijen dezelfde sorteerwaarde hebben, is een tie-breaker een aanvullende unieke waarde,
zoals een item-ID, die zorgt voor een consistente volgorde.

Ondoorzichtig betekent niet versleuteld of onraadbaar. Een cursor is geen authenticatie
en geeft geen toestemming om een item te lezen. Base64 geeft gegevens weer als tekst en is eenvoudig
te decoderen; het is geen versleuteling. Base64 alleen biedt noch integriteit noch
vertrouwelijkheid. Koppel voor gevoelige gegevens de cursorstatus aan de geverifieerde
aanroeper, query, sorteervolgorde, datasetversie en vervaldatum. Wijs gemanipuleerde of
verlopen status af en vermijd geheimen in cursors.

Pas voor databases de sortering, filtering en paginalimieten toe bij de gegevensbron.
Alle rijen laden en ze daarna opdelen lost geheugendruk niet op.
Ga er niet van uit dat de iteratievolgorde van een map stabiel is tussen pagina-aanvragen.

## Gedrag valideren

De [protocoltests](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) gebruiken echte SDK-
clients en subprocessen. Ze controleren het volgende:

- Alle drie pagina's zijn begrensd, geordend, volledig en overlappen niet.
- De laatste pagina heeft geen vervolgcursor.
- Een herhaald verzoek om de eerste pagina is deterministisch.
- Ongeldige en verouderde cursors veroorzaken een fout in plaats van een pagina die eruitziet als een geslaagd resultaat.
- Vermelde resources kunnen worden gelezen; onbekende resources geven een fout.
- De huidige resultaattypen en cachevelden zijn aanwezig.

De [pagineringstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) controleren
ontbrekende en lege cursors afzonderlijk, zoals beschreven in
[Een lege cursor onderscheiden van een ontbrekende cursor](#tell-an-empty-cursor-from-an-omitted-one).
Voer vanuit deze map beide bestanden uit:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Voer met de [installatie van de Inspector CLI](../README.md#inspector-cli-setup)het volgende uit:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

De list-opdracht van Inspector kan cursors automatisch volgen en alle
twaalf vermeldingen weergeven. Gebruik de SDK-tests om de afzonderlijke pagina's met vier items te inspecteren.

## Verder leren

**Controleer:** Waarom moet een client `nextCursor` ongewijzigd doorgeven? De server
bepaalt wat de bladwijzer betekent; deze zelf aanmaken of wijzigen kan de
verkeerde pagina selecteren of een fout wegens een ongeldige cursor opleveren.

Je hebt drie begrensde pagina's doorlopen en geleerd dat een cursor geen
autorisatie verleent. Ga terug naar [praktische implementatie](../README.md), of
ga verder met [best practices](../../08-BestPractices/README.md) en
[casestudy's](../../09-CaseStudy/README.md). Bekijk voor meer contextbeheer
de optionele les over [contextengineering](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->