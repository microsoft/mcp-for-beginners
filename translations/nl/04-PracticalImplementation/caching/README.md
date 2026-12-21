# Een catalogus cachen zonder gegevens van een tenant te delen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 45–60 minuten, exclusief installatie
en downloads. Gebruik CPython `3.13.17` en de officiële `mcp` SDK `2.3.0`.

Voltooi voordat je begint de [les over paginering](../pagination/README.md).
Deze gebruikt hetzelfde catalogusconcept en dezelfde opdrachten.

Leer hoe een server clients vertelt hoelang een resultaat vers blijft en wie het
mag hergebruiken. Bekijk vervolgens hoe de SDK-client herhaalde leesacties vanuit de cache afhandelt. De uitvoerbare
server [en](../../../../04-PracticalImplementation/caching/server.py) client [maken](../../../../04-PracticalImplementation/caching/client.py) gebruik van de officiële SDK.
Een [TypeScript-port](typescript/README.md) doorloopt dezelfde scenario's met de
TypeScript-SDK.

## Leerdoelen

- Stel `ttlMs` en `cacheScope` in voor een resultaat, of laat ze invullen met een serverspecifieke hint.
- Voorspel welke clientaanroepen de server bereiken en welke uit de cache worden
  afgehandeld, en bewijs dit door verzoeken te tellen.
- Kies `cache_mode` waarden voor één aanroep: `use`, `refresh`, of `bypass`.
- Houd privéresultaten binnen één autorisatiecontext wanneer een cacheopslag
  wordt gedeeld.
- Maak een vers item ongeldig wanneer een wijzigingsmelding binnenkomt, en cache nooit
  een (MRTR) -retry.
- Meet de stabiliteit van de promptprefix apart van het aantal cachetreffers voor de catalogus.

## Waarom cachen?

Een client vraagt vaak meerdere keren om dezelfde lijst of bron: vóór elke
modelbeurt, na opnieuw verbinden of wanneer een gebruiker een paneel opent. Als het antwoord
niet is veranderd, verspilt elk verzoek tijd en servercapaciteit. De
[cachespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) laat de server twee hints toevoegen aan een volledig resultaat:

| Veld | Betekenis | Voorbeeld in deze les |
| --- | --- | --- |
| `ttlMs` | Hoeveel milliseconden de client het resultaat als vers mag beschouwen. `0` betekent dat het onmiddellijk verouderd is. | Cataloguslijst: `60000`. Live status: `0`. |
| `cacheScope` | `"public"` als het resultaat geen gebruikersspecifieke gegevens bevat, `"private"` als dat wel zo is. | Catalogusitems: `public`. Profiel: `private`. |

Servers **moeten** deze hints opnemen in volledige resultaten van
`server/discover`, de vier lijstmethoden en `resources/read`. Een
`input_required` resultaat uit een
[uitwisseling met meerdere rondreizen](../../03-GettingStarted/18-multi-round-trip/README.md)
kan niet worden gecachet.

### Een TTL is geen pollinginterval

Zie `ttlMs` als een houdbaarheidsdatum, niet als een wekker. De client controleert
de versheid wanneer hij de gegevens nodig heeft en haalt ze alleen opnieuw op als de kopie verouderd is.
De specificatie zegt dat clients **NIET ZOUDEN MOETEN** de TTL moeten behandelen als een pollinginterval
dat automatisch opnieuw ophalen op de achtergrond activeert. Implementaties die er wel voor kiezen
te pollen **MOETEN** jitter en back-off toepassen.

Met de test voor koud, warm en verlopen controleer je dit: wanneer een item verloopt, verandert het
aantal verzoeken niet totdat je code het item opnieuw leest.

## Het volledige voorbeeld uitvoeren

Gebruik vanuit deze map Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

De client start de server als subprocess, leest sommige bronnen meer dan
eens en drukt de resultaten af. Elk serverantwoord bevat een nummer dat
bij elke leesactie die de server bereikt, oploopt. Hetzelfde nummer betekent dat de
client die leesactie uit de cache heeft afgehandeld:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

De werkelijke uitvoer is over meer regels ingesprongen. Lees die als volgt:

- De tweede itemlezing is een cachetreffer en herhaalt dus antwoord 1.
- De live status heeft `ttlMs: 0`, dus beide leesacties bereiken de server.
- De derde profiellezing gebruikt `cache_mode="refresh"`. Deze haalt antwoord 5 op
  en slaat het op, zodat de vierde lezing antwoord 5 opnieuw gebruikt.

Als PowerShell activering blokkeert, voer dan `.\.venv\Scripts\python.exe` uit in plaats
van `python` voor elke opdracht.

## De server begrijpen

[server.py](../../../../04-PracticalImplementation/caching/server.py) gebruikt de low-level-SDK `Server` en stelt hints op twee
manieren in:

- **Serverspecifieke hint.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  vult beide velden in voor elke `resources/list` pagina. De specificatie vereist dat
  elke pagina van één lijst dezelfde `cacheScope`gebruikt, en een serverspecifieke hint
  zorgt daarvoor.
- **Waarden per resultaat.** De `resources/read` handler retourneert `ttl_ms` en
  `cache_scope` voor elke `ReadResourceResult`, omdat elke URI andere waarden nodig heeft. Een veld dat de handler instelt, heeft altijd voorrang op een serverspecifieke
  hint.
  Pagina

| Bron | `ttlMs` | `cacheScope` | Waarom |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Voor iedereen hetzelfde en verandert zelden. |
| `account://profile` | `30000` | `private` | De inhoud hangt af van wie erom vraagt. |
| `status://live` | `0` | `private` | Verandert bij elke lezing. |
| `report://export` | `30000` | `private` | Vraagt eerst via een uitwisseling met meerdere rondreizen een indeling op. De client cachet dit nooit, ongeacht wat de hints aangeven. |

`resources/list` retourneert deze zes bronnen in groepjes van drie, dus de tweede
pagina heeft de cursor `catalog-v1:3`. De profiel- en rapporttekst noemen de
aanroeper die het `build_server(caller=...)` ontvangt. Dat argument staat voor
de identiteit die je authenticatiemiddleware vaststelt; standaard is dit "de
aangemelde gebruiker".

Kies `public` alleen wanneer het resultaat niets bevat dat specifiek is voor de aanroeper.
Een gedeelde gateway of proxy kan een openbaar resultaat aan elke gebruiker leveren, zelfs als het
oorspronkelijke verzoek geauthenticeerd was.

## De client begrijpen

De SDK `Client` cachet standaard. `Client(server, mode="2026-07-28")` gebruikt een
privégeheugenopslag voor die client en houdt rekening met de hints van de server. Houd
de autorisatiecontext gedurende de hele levensduur van de client ongewijzigd, ook zonder een
gedeelde opslag. Geef `cache=None` mee om caching uit te schakelen.

De client cachet alleen:

- De **eerste pagina** van `tools/list`, `prompts/list`, `resources/list`, en
  `resources/templates/list`. Vervolgpagina's met een cursor bereiken altijd
  de server. Een lege tekenreeks als cursor geldt als een cursor, niet als de eerste
  pagina.
- `resources/read` resultaten, gesleuteld op URI.

Een aanroep met `meta` bereikt altijd de server en vervangt daarna het
gecachete item.

### Cache nooit een MRTR-retry

Een [uitwisseling met meerdere rondreizen](../../03-GettingStarted/18-multi-round-trip/README.md)
beantwoordt een verzoek met `resultType: "input_required"`, waarna de client opnieuw probeert
met `inputResponses` en `requestState`. Volgens de specificatie kunnen tussentijdse
resultaten met `resultType: "input_required"` niet worden gecachet en bevatten ze geen
cachehints. Er staat ook dat resultaten die zijn geproduceerd door een verzoek opnieuw te proberen via
het mechanisme voor verzoeken met meerdere rondreizen—dat wil zeggen verzoeken met
`inputResponses` of `requestState`—**NIET MOGEN** worden gecachet, omdat ze afhankelijk zijn van
invoer die geen deel uitmaakt van de cachesleutel.

`report://export` laat zien waarom. Het uiteindelijke resultaat bevat `ttlMs: 30000` en
`cacheScope: "private"`, maar de tekst hangt af van de indeling die de gebruiker heeft gekozen.
Als de client het alleen onder de URI cachet, gebruikt de volgende lezing het
vorige antwoord opnieuw zonder nogmaals iets op te vragen.

De Python-SDK-client volgt deze regel voor je. Hij cachet nooit een resultaat
dat is verkregen via `input_required`, en een aanroep die je start met
`input_responses` of `request_state` bereikt altijd de server zonder de cache te
lezen of bij te werken. Elke ronde telt als een echt verzoek: twee
lezingen van `report://export` bereiken de server vier keer.

### Een cachemodus kiezen

Elke cachebare aanroep accepteert een `cache_mode`:

| `cache_mode` | Cache lezen? | Cache schrijven? | Gebruiken wanneer |
| --- | --- | --- | --- |
| `"use"` (standaard) | Ja | Ja | Normale leesacties. |
| `"refresh"` | Nee | Ja | Je weet dat de gegevens zijn veranderd, bijvoorbeeld na een eigen schrijfactie. |
| `"bypass"` | Nee | Nee | Je hebt eenmalig een actueel antwoord nodig zonder de cache te verstoren. |

### Wanneer items worden verwijderd

Een TTL is niet de enige reden waarom een item verouderd raakt. De client verwijdert ook:

- De eerste pagina van een lijst wanneer een vervolgcursor `-32602`
  (`Invalid Params`)retourneert. De specificatie zegt dat als een cursor
  ongeldig wordt, de client **ZOU MOETEN** alle gecachete pagina's verwijderen en opnieuw ophalen vanaf
  het begin.
- Een lijst of bron wanneer een overeenkomende wijzigingsgebeurtenis binnenkomt via een
  `subscriptions/listen` stream. De
  [les over abonnementen](../../03-GettingStarted/19-subscriptions/README.md)
  laat de stream zelf zien.

### Ongeldig maken bij een wijzigingsmelding

Volgens de specificatie geldt dat wanneer een relevante melding wordt ontvangen terwijl een
gecachet antwoord nog vers is, de melding het antwoord **ongeldig maakt** en het gecachete
antwoord onmiddellijk als verouderd moet worden beschouwd. In `2026-07-28`, komen wijzigingsmeldingen binnen via een
stream, dus ontvang je ze alleen `subscriptions/listen` terwijl een
blok open is. `client.listen(...)` In de Python-SDK verloopt deze ongeldigmaking

automatisch **. Je schrijft geen**. verwijderingscode. Terwijl een luisterstream open is, verwijdert de client de overeenkomende
items voordat je lus de gebeurtenis ontvangt:
Gebeurtenis

| Items die de SDK verwijdert | Lijst met tools gewijzigd |
| --- | --- |
| De gecachete | eerste pagina. `tools/list` Lijst met prompts gewijzigd |
| De gecachete | eerste pagina. `prompts/list` Lijst met bronnen gewijzigd |
| De gecachete | en `resources/list` eerste pagina's. Een lijstwijziging verwijdert geen `resources/templates/list` items. `resources/read` Bron bijgewerkt |
| Het gecachete | item voor alleen die URI. `resources/read` De eerstvolgende lezing na de gebeurtenis bereikt dus precies één keer de server, en de |

lezing daarna is weer warm. Als je op een andere manier van een wijziging op de hoogte raakt,
bijvoorbeeld via een webhook, geef dan bij de volgende lezing zelf
mee. `cache_mode="refresh"` koppelt een

`build_server(bus=...)` handler aan een `subscriptions/listen` in-memory-gebeurtenissenbus, zodat de tests een wijziging kunnen publiceren terwijl een item
nog vers is.
Een cacheopslag veilig delen

## Een gateway of host met meerdere gebruikers die een opslag deelt, moet

autorisatie **contexten scheiden
, niet alleen gebruikers. Dezelfde subject kan verschillende scopes,**, tenants, referenties of effectieve machtigingen hebben. Volgens de specificatie mogen privé
caches
niet **worden gedeeld tussen autorisatiecontexten, waaronder** verschillende toegangstokens.
De

helper in `AuthorizationContext` client.py [maakt een partitie](../../../../04-PracticalImplementation/caching/client.py) op basis van de issuer, subject, tenant, audience, effectieve scopes, identiteit van de referentie
en revisie van het autorisatiebeleid. De scopes worden gesorteerd voordat de velden worden gehasht,
zodat de volgorde van scopes de partitie niet verandert.
Dit uitvoerbare configuratievoorbeeld gebruikt

testfixtures **en geen echte**, authenticatie. Vul in een applicatie elk veld vanuit vertrouwde
authenticatie- en autorisatiemiddleware in, nadat die de referentie heeft gevalideerd
en de effectieve machtigingen heeft vastgesteld:
is vereist bij een aangepaste opslag. Gebruik nooit alleen de principal-

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` ID en vertrouw ook niet op
  , een toolargument of niet-gevalideerde tokenclaims om `clientInfo`deze te kiezen. Het hashen van velden valideert geen referenties en verleent geen machtigingen.
  is een ondoorzichtige identificatie die vertrouwde middleware toewijst aan
- `credential_id` één gevalideerde referentie. Wijzig deze bij tokenrotatie, zelfs als de subject
  en scopes ongewijzigd zijn. Zet geen bearer-tokens in cachesleutels of logboeken.
  verandert wanneer de effectieve autorisatie verandert, bijvoorbeeld bij intrekking van een
- `policy_revision` machtiging zonder een nieuw token. Dit voorbeeld gebruikt een beleid op basis van scopes; neem
  ook eventuele andere rollen of claims op waarvan je beleid afhankelijk is, of
  schakel hergebruik van de cache uit als je gelijkwaardige contexten niet betrouwbaar kunt herkennen.
  Maak een nieuwe
- met de nieuwe partitie zodra `Client` een **van deze** contextvelden verandert, waaronder een vermindering van scopes voor dezelfde subject.
  Gebruik de oude client niet opnieuw na een autorisatiewijziging.
  Gebruik de oude client niet opnieuw na een autorisatiewijziging.
- `target_id` identificeert de server. Dit is vereist bij een aangepaste store wanneer
  de server geen URL is, bijvoorbeeld een stdio-subproces.

Verifieer de identiteit en autoriseer voordat je privégegevens uit de cache opzoekt. Een TTL
verlengt de geldigheid van een inloggegeven niet en `cacheScope` vervangt geen
toegangsbeheer per resource. De profieltekst en contextwaarden in dit lab zijn
testfixtures; het lab implementeert geen tokenvalidator of autorisatieservice.

> [!WARNING]
> `share_public=True` serveert items die de server heeft gemarkeerd `"public"` aan elke
> partitie die deze instelling ook inschakelt. Schakel deze instelling alleen in voor servers die je vertrouwt om
> hun resultaten correct te labelen. Een onjuist gelabeld privéresultaat zou uitlekken
> tussen gebruikers. Privé-items worden nooit gedeeld, ongeacht deze instelling.

## Tel de verzoeken die de server bereiken

Een cachetest die alleen de clientstatus inspecteert, kan slagen terwijl de client nog steeds
de server aanroept, of terwijl de client gegevens van de ene aanroeper aan een andere serveert. De server van het lab
registreert elk verzoek dat door zijn handlers wordt ontvangen, als `(method, cursor or
URI)` paren in `Counters.requests`. De TypeScript-port houdt dezelfde registratie bij
in `RequestLog`. Elke test controleert die registratie en gebruikt een testklok
in plaats van te wachten tot een TTL verloopt.

| Scenario | Verzoeken die de server bereiken | Python-test | TypeScript-test |
| --- | --- | --- | --- |
| Koude read | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Warme read binnen de TTL | 0 extra | Dezelfde test | Dezelfde test |
| Verlopen read | 1 extra bij de volgende read. Het verlopen veroorzaakt op zichzelf geen verzoek. | Dezelfde test | Dezelfde test |
| Verschillende cursors | 1 voor de eerste pagina, daarna 1 voor elke vervolgaanroep, zelfs bij een herhaalde cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Lege cursor `""` | 1, verzonden als cursor. De gecachete eerste pagina wordt niet geserveerd. | Dezelfde Python-test, en [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Wisselen van aanroeper bij een gedeelde store | 1 per autorisatiecontext voor het privéprofiel, dus 2 voor twee aanroepers. Geen van beide aanroepers ziet ooit het item van de ander. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| De lijst met resources is gewijzigd terwijl de lijst nog actueel is | 1 extra, eenmalig. Latere reads zijn weer warm en gelezen items blijven gecachet. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resource bijgewerkt | 1 extra, alleen voor die URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-uitwisseling of vooraf ingestelde retry | Elke ronde, elke keer: 2 per voltooide read, 1 per vooraf ingestelde retry | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

De [TypeScript-port](typescript/README.md) heeft een paar verschillen die je
in de aantallen kunt zien. De client doorloopt elke pagina bij een aanroep zonder cursor
`listResources()` en cachet de gecombineerde lijst, dus een koude lijst verstuurt hier twee
verzoeken. De client verwijdert gecachete pagina's niet bij `-32602`, dus het lab vernieuwt
ze zelf. De `readResource()` cachet ook een resultaat dat is opgehaald via
`input_required`, dus voert het TypeScript-lab de MRTR-rondes buiten de cache uit.

### Meet de stabiliteit van de promptprefix afzonderlijk

Een treffer in de cataloguscache bespaart een MCP-verzoek. De promptcache van een modelprovider
bespaart iets anders: die hergebruikt alleen werk als het begin van de prompt
byte voor byte hetzelfde is als de vorige keer. Dit zijn twee verschillende cijfers, dus
meet ze afzonderlijk.

[client.py](../../../../04-PracticalImplementation/caching/client.py) rendert de catalogus voor een modelprompt met
`catalog_prompt_prefix()`. De volgorde van de server blijft behouden en
alles wat per ophaalactie verandert, wordt weggelaten. Over vijf modelbeurten (koud, warm, verlopen,
na een lijstwijziging en daarna weer warm),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registreert het beide cijfers:

| Meting | Resultaat over vijf beurten | Waarom |
| --- | --- | --- |
| Trefferpercentage cataloguscache | 2 van de 5 reads van de eerste pagina | Verloop en de lijstwijziging dwingen beide een nieuwe ophaling af. |
| Stabiele promptprefix | 1 unieke prefix | De catalogusinhoud is niet gewijzigd, dus een nieuwe render levert dezelfde bytes op. |
| Prefix met ophaaltijdstempel | 5 unieke prefixes | Eén veranderlijke waarde verhindert hergebruik van de promptcache, zelfs bij een cachetreffer. |

Een laag trefferpercentage van de catalogus hoeft hergebruik van de promptcache niet in de weg te staan, en een
hoog percentage garandeert dat ook niet. Oefening: genereer modelgerichte tekst uitsluitend op basis van
de catalogusinhoud, in een stabiele volgorde, en laat tijdstempels en verzoek-
ID's weg uit de promptprefix. Promptcaching hoort bij de modelprovider,
niet bij MCP, en dit lab roept geen model aan en meet de cache van een provider niet.

### Bewijs dat de isolatietest kan mislukken

Oefening: nadat je een isolatietest hebt geschreven, breek je de code die de test beschermt en
controleer je of de test om de verwachte reden mislukt. Maak in
[client.py](../../../../04-PracticalImplementation/caching/client.py)de functie `cache_partition()` voor elke context dezelfde tekenreeks retourneren
en voer daarna het volgende uit:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob ontvangt nu het gecachete profiel van Alice en de test mislukt. De uitvoer
bevat:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Maak de wijziging ongedaan en voer de test opnieuw uit voordat je verdergaat. Een test die nog steeds
slaagt met een constante partitie bewijst niet dat aanroepers van elkaar gescheiden blijven.

## Gedrag valideren

De [cachingtests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) gebruiken echte SDK-
clients tegen deze server. Ze gebruiken een testklok in plaats van te wachten. Ze
controleren het volgende:

- De lijsthint wordt gevolgd totdat precies `ttlMs` is verstreken; daarna wordt de lijst opnieuw opgehaald.
- Vervolgpagina's bereiken altijd de server en een verouderde cursor verwijdert de
  gecachete eerste pagina.
- `ttlMs: 0`, `refresh`, en `bypass` werken zoals hierboven in de tabel beschreven.
- In een gedeelde store haalt een tweede principal privéresultaten opnieuw op. Als
  `share_public` op beide clients is ingeschakeld, worden openbare resultaten hergebruikt, maar
  privéresultaten niet.
- Hetzelfde onderwerp hergebruikt een privé-item alleen met dezelfde autorisatie-
  context. Beperkte scopes, een geroteerd inloggegeven, een gewijzigde beleidsrevisie
  of een andere tenant dwingen elk een nieuwe read af, zelfs met `share_public=True`.
- Koude, warme en verlopen reads, verschillende cursors, wisselen van aanroeper, een
  lijstwijziging, een resource-update en MRTR-rondes versturen precies het aantal verzoeken dat in de
  [tabel met verzoekaantallen](#count-the-requests-that-reach-the-server).
- is aangegeven. De stabiliteit van de promptprefix wordt apart gemeten van het
  trefferpercentage van de cataloguscache: één prefix over vijf beurten, terwijl slechts twee daarvan een cachetreffer opleveren.
- De gedocumenteerde client toont de eerder weergegeven uitvoer.

De [pagineringstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) controleren of
een lege cursor en een weggelaten cursor afzonderlijk worden afgehandeld.

Voer vanuit deze map de Python-testsuite uit:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Volg de
[TypeScript-port](typescript/README.md).

## Ga verder met leren

**Controleer:** Een server retourneert `ttlMs: 300000` voor `tools/list`. Moet je
client elke vijf minuten `tools/list` aanroepen? Nee. De TTL geeft aan hoe
lang de lokale kopie actueel blijft. Haal de lijst opnieuw op wanneer je die de volgende keer nodig hebt en de
kopie verouderd is.

Leer hierna hoe wijzigingsgebeurtenissen polling vervangen in de les over
[abonnementen](../../03-GettingStarted/19-subscriptions/README.md), of
ga terug naar de [praktische implementatie](../README.md).

## Herkomst van bronnen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, en `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` en `@modelcontextprotocol/server@2.4.0`
  voor de [TypeScript-port](typescript/README.md).
- [Specificatie voor caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  en het [wijzigingenlogboek van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specificatie voor paginering](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->