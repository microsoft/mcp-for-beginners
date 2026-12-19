# Abonnementen en wijzigingsgebeurtenissen

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer hoe je wijzigingen kunt detecteren in plaats van ervoor te pollen. Een client opent een
`subscriptions/listen` stream, geeft aan in welke wijzigingen die geïnteresseerd is en haalt
gegevens alleen opnieuw op wanneer de server een wijziging meldt. Je leert ook wat je moet doen wanneer de
stream eindigt, omdat gemiste gebeurtenissen nooit opnieuw worden afgespeeld.

Zie een abonnement als een bezorgmelding. Je blijft niet controleren
of er iets voor de deur staat. Je wacht op het bericht en haalt dan het pakket op. Als je
telefoon uit stond, kijk je één keer bij de deur zodra hij weer aan staat.

## Leerdoelen

- Open een `subscriptions/listen` stream met een meldingsfilter.
- Controleer het bevestigde filter en de abonnements-ID.
- Haal een resource opnieuw op wanneer een `ResourceUpdated` gebeurtenis binnenkomt, en begrijp waarom
  de SDK eerst de gecachte kopie verwijdert.
- Onderscheid een nette afsluiting van een verbroken stream.
- Luister opnieuw en haal gegevens opnieuw op nadat een stream eindigt.
- Onderscheid de luisterstream van een afzonderlijke aanroep die voortgang meldt,
  aan de hand van een opgenomen wire-trace.
- Probeer een schrijfactie waarvan het antwoord verloren ging opnieuw, zonder deze twee keer uit te voeren, met een
  sleutel op applicatieniveau voor de bewerking.

## Vereisten

Voltooi [de clientles](../02-client/README.md) en
[stateless-aanvragen](../17-stateless-core/README.md). Het
[cachinglab](../../04-PracticalImplementation/caching/README.md) legt
`ttlMs` en `cache_mode`uit, die deze les gebruikt.

| Taal | Runtime | Vastgezette SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |

Er zijn geen cloudresources of modelreferenties nodig. Het lab gebruikt alleen het
stdio-transport. TypeScript- en C# -versies zijn hier niet geïmplementeerd; het feit dat ze ontbreken
bewijst niet dat de SDK een beperking heeft.

## Hoe een abonnement werkt

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

De client kiest met deze filtervelden welke gebeurtenissen hij wil ontvangen. Alle velden zijn
optioneel; als je er een weglaat, ontvang je die gebeurtenis niet.

| Filterveld | Gebeurtenis die de client ontvangt |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` voor de opgegeven URI's |

De [specificatie voor abonnementen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stelt deze regels vast:

- De server **mag geen** meldingstype versturen waar de client niet om heeft gevraagd.
- De server **moet** eerst `notifications/subscriptions/acknowledged` versturen.
  Het filter is de subset die de server heeft toegezegd te hanteren. De client **moet**
  dit vergelijken met wat hij heeft aangevraagd.
- Elk bericht op de stream bevat
  `io.modelcontextprotocol/subscriptionId` in `_meta`. De waarde ervan is de
  JSON-RPC-ID van de `subscriptions/listen` aanvraag. Bij stdio gebruiken clients
  **deze** om meldingen aan hun abonnement te koppelen.
- Een client **mag** meerdere abonnementen tegelijk hebben.
- Een server die zelf een abonnement beëindigt, **moet** de oorspronkelijke
  `subscriptions/listen` aanvraag beantwoorden met een `complete` resultaat. Dat is een nette
  afsluiting.
- Bij stdio moet de client na een nieuwe verbinding **opnieuw** versturen. De server bewaart geen abonnementsstatus.
  `subscriptions/listen` opnieuw versturen. De server bewaart geen abonnementsstatus.

## Voer het lab uit

Volg de [README van de Python-oplossing](solution/python/README.md). De client
start de server als subprocess en doet vervolgens het volgende:

1. Leest het lege bord.
2. Luistert naar updates voor `board://tasks`.
3. Voegt een taak toe, wacht op de gebeurtenis en leest het bord opnieuw.
4. Roept `import_tasks` aan met een callback voor voortgang terwijl de luisterstream
   open blijft. De voortgang komt binnen bij de aanroep; één wijzigingsgebeurtenis komt binnen op de
   luisterstream.
5. Roept `drain_subscriptions`aan, waardoor de server elke
   open stream netjes afsluit, zoals dat bijvoorbeeld tijdens een implementatie kan gebeuren.
6. Voegt een andere taak toe terwijl niemand luistert.
7. Luistert opnieuw en leest het bord vervolgens twee keer: één keer uit de cache en één keer
   met `cache_mode="refresh"`.

Verwachte uitvoer, met witruimte samengevoegd. De `revision` van een bord is het aantal
taken:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Uitvoer | Wat dit laat zien |
| --- | --- |
| `honored` | De server heeft het volledige filter geaccepteerd. Vergelijk het met je aanvraag. |
| `board_after_event` | De `ttlMs` van het bord is 60 seconden, maar de leesbewerking leverde toch verse gegevens op. De SDK verwijderde het gecachte bord voordat de gebeurtenis aan je werd doorgegeven. |
| `import_progress` | `[done, total]` paren uit `notifications/progress`. Ze horen bij de `import_tasks` aanroep, niet bij het abonnement. |
| `import_event` | De batch leverde één wijzigingsgebeurtenis op de luisterstream op. |
| `first_stream_end` | De lus eindigde zonder fout, dus de server heeft de stream opzettelijk gesloten. |
| `cached_board_revision` | De vierde taak is toegevoegd terwijl niemand luisterde. Er kwam geen gebeurtenis binnen, dus de cache bevat nog steeds revisie 3. |
| `refetched_board` | Als je na opnieuw luisteren de gegevens opnieuw ophaalt, krijg je de gemiste wijziging te zien. |

## Onderscheid de luisterstream van de aanroepstream

Een abonnement en een aanroep die voortgang meldt, zijn afzonderlijke aanvragen, en elk
heeft eigen berichten. Haal ze niet door elkaar:

| Wat je wilt weten | Vraag dit aan met | Berichten bevatten |
| --- | --- | --- |
| "Laat me weten wanneer het bord verandert" | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, gelijk aan de ID van de luisteraanvraag |
| "Laat me weten hoe deze aanvraag verloopt" | Elke aanvraag met `_meta.progressToken` | `params.progressToken`, gelijk aan het token dat die aanvraag heeft verstuurd |

Neem het echte verkeer op om dit te zien. `--record` voert de server uit achter
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), een stdio-proxy die
één JSON-object per bericht wegschrijft:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dit fragment uit een opgenomen uitvoering laat de twee streams zien die door elkaar lopen over één
stdio-verbinding, samengevat tot één regel per bericht:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

De controle slaagt niet voor de trace als een andere aanvraag dan `server/discover` geen
protocolversie `2026-07-28`heeft, als de bevestiging geen abonnements-ID heeft, als
een update niet aan de luisteraanvraag is gekoppeld, als de aanroep die voortgang meldt de luister-ID hergebruikt, als voortgang een abonnements-ID bevat of als de
aanroep nooit een resultaat teruggeeft. De laatste regel van een volledige trace is vaak een fout
voor de open
aanvraag, `listen-2` : de client heeft `-32000 Connection closed`de verbinding gesloten zonder eerst die luisteraanvraag te beëindigen.
de verbinding gesloten zonder eerst die luisteraanvraag te beëindigen.

De recorder werkt met elke taal. Plaats hem vóór de serveropdracht
die je client start:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Een verloren schrijfactie opnieuw proberen zonder deze te dupliceren

De transports van 2026-07-28 hervatten geen verloren antwoorden. Als een antwoord niet
binnenkomt, kan de client de aanvraag alleen opnieuw versturen, en een nieuwe poging is een **nieuwe
aanvraag met een nieuwe JSON-RPC-ID**. Het protocol kan de client niet vertellen of
de eerste poging al is uitgevoerd. Voor een leesbewerking is dat onschadelijk. Voor een schrijfactie kan de
wijziging twee keer worden toegepast.

`add_task` accepteert een optionele `operation_key` van 8 tot 128 tekens. De
client maakt één sleutel voor elke wijziging die hij wil uitvoeren en verstuurt bij
elke nieuwe poging dezelfde sleutel voor die wijziging. De server registreert het resultaat voor elke sleutel. Een
herhaling geeft `Already applied: <original message>` terug en schrijft of
publiceert niet opnieuw.

De tests simuleren een verloren antwoord: de opnamerelay laat het eerste
`add_task` antwoord vallen, waardoor de client na één seconde een time-out krijgt met
`MCPError(-32001, "Request 'tools/call' timed out")`, en de SDK verstuurt
`notifications/cancelled`. De schrijfactie is al uitgevoerd. De client probeert het vervolgens opnieuw:

| Opnieuw proberen | Bord achteraf | Updates op de draad | Antwoord op nieuwe poging |
| --- | --- | --- | --- |
| Met `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Zonder sleutel | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> De Python-SDK voegt identieke gebeurtenissen samen die je nog niet hebt gelezen, dus de
> luisterstream leverde één gebeurtenis op in **beide** uitvoeringen, hoewel de server er twee zonder sleutel
> verstuurde. Beschouw een gebeurtenis als een aanwijzing om gegevens opnieuw op te halen, niet als een wijzigingslogboek.
> Tel wijzigingen op basis van de gegevens of het verkeer, nooit op basis van de gebeurtenissen die zijn doorgegeven.

Dit zijn technische werkwijzen, geen protocolregels:

- Probeer time-outs en verbroken verbindingen opnieuw met dezelfde sleutel. Probeer fouten met betrekking tot authenticatie of autorisatie niet stilzwijgend opnieuw. Een toolresultaat met
  betekent dat de aanroep is uitgevoerd; probeer het niet blind opnieuw.
  `isError: true` betekent dat de aanroep is uitgevoerd; probeer het niet blind opnieuw.
- Annulering is een verzoek, geen garantie. De server kan de schrijfactie afronden
  voordat hij `notifications/cancelled`.
- ziet. Dit bord heeft één gebruiker, dus de sleutels gelden voor het hele bord. Een echte service koppelt
  sleutels aan de aanroeper en de tool, laat ze verlopen na een bewaartermijn en
  slaat elke sleutel op in dezelfde transactie als de schrijfactie.

## Verwerk elke manier waarop een stream kan eindigen

Gebeurtenissen worden nooit opnieuw afgespeeld, dus elke beëindiging leidt tot hetzelfde herstel: luister
opnieuw en haal vervolgens alles waarvan je afhankelijk bent opnieuw op, waarbij je een gecachte kopie omzeilt. Het
verschil zit alleen in hoe je merkt dat de stream is geëindigd.

| Hoe deze eindigt | Wat de Python-SDK doet | Wat jij doet |
| --- | --- | --- |
| Nette afsluiting: de server stuurt een `complete` resultaat | De `async for` lus eindigt normaal | Luister opnieuw wanneer je er klaar voor bent en haal daarna de gegevens opnieuw op |
| Verbroken stream: de verbinding valt weg zonder resultaat | De lus genereert een uitzondering `SubscriptionLost` | Maak zo nodig opnieuw verbinding, luister opnieuw en haal daarna de gegevens opnieuw op |
| Je code verlaat het `async with` blok | De SDK annuleert de `subscriptions/listen` aanvraag | Niets, tenzij je nog gebeurtenissen nodig hebt |
| Meer dan 1.024 ongelezen gebeurtenissen | De SDK beëindigt de stream als verloren en genereert een uitzondering `SubscriptionLost` | Lees gebeurtenissen snel uit; luister opnieuw en haal de gegevens opnieuw op |

Roep niet herhaaldelijk `listen()` aan bij een client zonder verbinding. De
[test voor verbroken verbinding](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstreert
de herstelvolgorde:

1. Stel vast dat `SubscriptionLost` de transportuitvoer van de server wordt gesloten zonder
   een laatste `subscriptions/listen` resultaat.
2. Verlaat de oude abonnements- en clientcontexten, zodat hun taken worden opgeruimd.
3. Open een **nieuw transport en nieuwe client**. Een gedeelde responscache kan nog steeds een bord bevatten dat vers lijkt maar verouderd is; opnieuw verbinden maakt het niet actueel.
   Een gedeelde responscache kan nog steeds een bord bevatten dat vers lijkt maar verouderd is; opnieuw verbinden maakt het niet actueel.
4. Verstuur `subscriptions/listen` opnieuw en controleer de nieuwe bevestiging en het filter.
5. Lees het bord met `cache_mode="refresh"` om gemiste wijzigingen te verwerken.
6. Verwerk volgende gebeurtenissen zoals gebruikelijk. De SDK verwijdert de overeenkomende cachevermelding voordat
   de gebeurtenis aan je wordt doorgegeven, dus voor die leesbewerkingen is `refresh`.

De test houdt het bord in het geheugen terwijl de verbinding wordt vervangen. De test sluit
een SDK-transport met geheugenstreams om EOF te veroorzaken, in plaats van
`SubscriptionLost` te injecteren of de tool voor nette afsluiting op de eerste stream aan te roepen.
Vervolgens wordt een wijziging aangebracht terwijl de verbinding verbroken is, wordt aangetoond dat gemiste gebeurtenissen niet opnieuw worden afgespeeld en wordt na herstel een nieuwe update ontvangen. Dit is een deterministische
test voor transportverlies, geen test voor een TCP-storing of het opnieuw starten van een subprocess.
test voor transportverlies, geen test voor een TCP-storing of het opnieuw starten van een subprocess.

Een herstelverwerkingslus voor productie moet de verbroken verbinding melden, een begrensde
exponentiële vertraging met jitter toepassen en annulering respecteren. Probeer fouten met betrekking tot authenticatie of autorisatie niet stilzwijgend opnieuw.
Valideer de autorisatiecontext opnieuw voordat je een gedeelde cache hergebruikt;
cachepartitionering [is ook na opnieuw verbinden van toepassing.](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
is ook na opnieuw verbinden van toepassing.

> [!TIP]
> Haal gegevens opnieuw op *nadat* de nieuwe stream is bevestigd, niet eerder. Anders zou een wijziging die
> plaatsvindt tussen het opnieuw ophalen en de bevestiging gemist worden.

## De server begrijpen

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) gebruikt de laag-niveau- `Server` zodat deze
een verwijzing naar de luisterhandler kan bewaren:

- `InMemorySubscriptionBus` verstuurt gebeurtenissen binnen één proces. `add_task`
  publiceert `ResourceUpdated(uri="board://tasks")` hierop nadat het
  bord is gewijzigd.
- `ListenHandler(bus)` biedt `subscriptions/listen`aan. Het verstuurt de
  bevestiging, filtert gebeurtenissen per stream en voorziet elk frame van de
  abonnements-ID. `drain_subscriptions` roept zijn `close()` methode aan, die
  een nette afsluiting van elke stream start en niet wacht tot ze zijn beëindigd.
- Het resultaat van het bord heeft `ttlMs: 60000`. Bij geleverde updategebeurtenissen wordt de cache van de client
  kopie vóór het verlopen verwijderd, maar gemiste gebeurtenissen kunnen dat niet. Vernieuw nadat je opnieuw hebt geluisterd.

`MCPServer` maakt een bus en handler voor je aan. Publiceer vanuit een tool met
`await ctx.notify_resource_updated(uri)` of
`await ctx.notify_tools_changed()`. Geef `subscriptions=False` om
`subscriptions/listen` uit te schakelen.

Het bord en de bus bevinden zich in het geheugen: bij het herstarten van het voorbeeldsubproces gaan de
taken verloren. Gebruik permanente applicatieopslag als je de status na een
serverherstart moet kunnen herstellen; opnieuw verbinden maakt gegevens niet duurzaam.

Een bus in het geheugen bereikt alleen clients die met hetzelfde proces verbonden zijn. Als je
meerdere replica's achter een load balancer uitvoert, geef dan `MCPServer` of
`ListenHandler` een `SubscriptionBus` die wordt ondersteund door een gedeelde publish-subscribe
service zodat elke replica elke gebeurtenis ziet.

## Het gedrag verifiëren

Voer vanuit [`solution/python`](solution/python/README.md), de 14 tests in
`test_subscriptions.py`. Ze gebruiken echte SDK-clients en controleren dat:

- De bevestiging een abonnements-ID en het gevraagde filter bevat.
- Een updategebeurtenis het bord uit de cache verwijdert, zodat de volgende leesbewerking de server bereikt.
- Zonder abonnement blijft het bord in de cache verouderd totdat de TTL verloopt
  of je het vernieuwt.
- Een gebeurtenis alleen streams bereikt waarvan het filter ermee overeenkomt.
- Een nette afsluiting de lus zonder fout beëindigt; bij een tweede luisteractie wordt een nieuwe
  ID gebruikt en retourneert opnieuw ophalen de gemiste wijziging.
- Een transport-EOF veroorzaakt `SubscriptionLost`. Een nieuwe client en transport
  luisteren opnieuw met een nieuwe ID, vernieuwen het nog steeds in de cache opgeslagen bord, ontvangen geen herhaling
  van gemiste gebeurtenissen en ontvangen daaropvolgende updates normaal.
- Voortgang van `import_tasks` bevat het voortgangstoken van de aanroep en geen
  abonnements-ID, terwijl de wijzigingsgebeurtenis op de luisterstream binnenkomt.
- Een poging na een verloren antwoord gebruikt een nieuwe JSON-RPC-ID. Met een bewerkingssleutel bevat het
  bord één taak en bevat de wire één update. Zonder sleutel bevat het
  bord twee taken en bevat de wire twee updates.
- De tracechecker weigert een niet-gecorreleerde update, voortgang die een
  abonnements-ID bevat, en een verzoek dat `2025-11-25`.
- `add_task` een lege titel en een bewerkingssleutel die korter is dan acht
  tekens weigert; `import_tasks` een lege batch weigert.
- De gedocumenteerde client drukt de eerder getoonde uitvoer af, en de vastgelegde
  stdio-trace slaagt voor de checker.

## Wat dit vervangt

`subscriptions/listen` vervangt `resources/subscribe`,
`resources/unsubscribe`, en de zelfstandige HTTP GET-gebeurtenisstream. Via HTTP krijgt
elk luisterverzoek zijn eigen responsstream en annuleert de client door deze
te sluiten. Bij een verbinding die een eerdere protocolversie heeft onderhandeld, werpt de
Python-SDK `ListenNotSupportedError` op en verwijst je naar de oudere
`subscribe_resource()` API. Zie de
[changelog van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
en [wat er is gewijzigd op 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Herkomst van de bron

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, en
  `src/mcp/server/mcpserver/context.py`.
- De fixture voor transportverlies gebruikt
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Specificatie voor abonnementen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Terug naar het [leerpad voor de module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->