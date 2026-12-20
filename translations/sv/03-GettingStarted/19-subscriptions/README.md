# Prenumerationer och ändringshändelser

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig att få veta om ändringar i stället för att polla efter dem. En klient öppnar en
`subscriptions/listen` ström, anger vilka ändringar den är intresserad av och hämtar
data igen först när servern rapporterar en ändring. Du får också lära dig vad du ska göra när
strömmen avslutas, eftersom händelser du missar aldrig spelas upp igen.

Tänk på en prenumeration som en leveransavisering. Du kontrollerar inte hela tiden
dörren. Du väntar på meddelandet och går sedan och hämtar paketet. Om telefonen
var avstängd tittar du till dörren en gång när du sätter på den igen.

## Lärandemål

- Öppna en `subscriptions/listen` ström med ett aviseringsfilter.
- Kontrollera det bekräftade filtret och prenumerations-ID:t.
- Hämta en resurs igen när en `ResourceUpdated` händelse inträffar och förstå varför
  SDK:t först rensar den cachade kopian.
- Skilj ett normalt avslut från en tappad ström.
- Lyssna igen och hämta data på nytt när en ström avslutas.
- Skilj lyssningsströmmen från ett separat anrop som rapporterar förlopp,
  med hjälp av en inspelad nätverksspårning.
- Försök igen med en skrivning vars svar gick förlorat utan att utföra den två gånger, med hjälp av en
  programnyckel för åtgärden.

## Förkunskaper

Slutför [klientlektionen](../02-client/README.md) och
[tillståndslösa förfrågningar](../17-stateless-core/README.md).
[Cachningslabben](../../04-PracticalImplementation/caching/README.md) förklarar
`ttlMs` och `cache_mode`, som används i den här lektionen.

| Språk | Körmiljö | Låst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |

Inga molnresurser eller modelluppgifter krävs. Labben använder endast
stdio-transporten. TypeScript- och C-# versioner är inte implementerade här; att de
saknas är inget bevis på en begränsning i SDK:t.

## Så fungerar en prenumeration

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

Klienten väljer vilka händelser den vill ha med dessa filterfält. Alla är
valfria. Om ett fält utelämnas får du inte den händelsen.

| Filterfält | Händelse som klienten tar emot |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` för de angivna URI:erna |

Prenumerationsspecifikationen [för prenumerationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
fastställer följande regler:

- Servern **får inte** skicka en aviseringstyp som klienten inte har begärt.
- Servern **måste** skicka `notifications/subscriptions/acknowledged` först.
  Dess filter är den delmängd som servern har gått med på att följa. Klienten **bör**
  jämföra det med det den begärde.
- Varje meddelande i strömmen innehåller
  `io.modelcontextprotocol/subscriptionId` i `_meta`. Värdet är JSON-RPC-ID:t för
  begäran. På stdio måste klienter `subscriptions/listen` använda det för att koppla aviseringar till prenumerationen.
  **måste** använda det för att koppla aviseringar till prenumerationen.
- En klient **kan** ha flera prenumerationer samtidigt.
- En server som själv avslutar en prenumeration **bör** besvara den ursprungliga
  `subscriptions/listen` begäran med ett `complete` resultat. Det är ett normalt
  avslut.
- På stdio måste klienten efter en återanslutning **skicka** igen. Servern sparar inget prenumerationstillstånd.
  `subscriptions/listen` igen. Servern sparar inget prenumerationstillstånd.

## Kör labben

Följ instruktionerna i [README-filen för Python-lösningen](solution/python/README.md). Klienten
startar servern som en underprocess och gör sedan följande:

1. Läser den tomma tavlan.
2. Lyssnar efter uppdateringar av `board://tasks`.
3. Lägger till en uppgift, väntar på händelsen och läser sedan tavlan igen.
4. Anropar `import_tasks` med en förloppsåterkoppling medan lyssningsströmmen förblir
   öppen. Förloppsinformation kommer med anropet; en ändringshändelse kommer i
   lyssningsströmmen.
5. Anropar `drain_subscriptions`, vilket gör att servern avslutar alla
   öppna strömmar på normalt sätt, som den kan göra vid en driftsättning.
6. Lägger till ytterligare en uppgift medan ingen lyssnar.
7. Lyssnar igen och läser sedan tavlan två gånger: en gång från cachen och en gång
   med `cache_mode="refresh"`.

Förväntat resultat, med komprimerade blanksteg. En tavlas `revision` är dess antal
uppgifter:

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

| Resultat | Vad det visar |
| --- | --- |
| `honored` | Servern gick med på hela filtret. Jämför det med din begäran. |
| `board_after_event` | Tavlans `ttlMs` är 60 sekunder, men läsningen returnerade ändå färska data. SDK:t rensade den cachade tavlan innan det lämnade över händelsen till dig. |
| `import_progress` | `[done, total]` par från `notifications/progress`. De hör till `import_tasks` anropet, inte prenumerationen. |
| `import_event` | Batchen gav en ändringshändelse i lyssningsströmmen. |
| `first_stream_end` | Loopen avslutades utan fel, så servern stängde strömmen avsiktligt. |
| `cached_board_revision` | Den fjärde uppgiften lades till medan ingen lyssnade. Ingen händelse kom, så cachen innehåller fortfarande version 3. |
| `refetched_board` | Om du hämtar data igen efter att du börjat lyssna får du den ändring du missade. |

## Skilj lyssningsströmmen från anropsströmmen

En prenumeration och ett anrop som rapporterar förlopp är separata begäranden, och var och en
har sina egna meddelanden. Blanda inte ihop dem:

| Du vill veta | Begär med | Meddelanden innehåller |
| --- | --- | --- |
| ”Meddela mig när tavlan ändras” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, lika med lyssningsbegärans ID |
| ”Meddela mig hur den här begäran fortskrider” | Alla begäranden med `_meta.progressToken` | `params.progressToken`, lika med tokenen som begäran skickade |

Spela in den faktiska trafiken för att se det. `--record` kör servern bakom
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), en stdio-proxy som
skriver ett JSON-objekt per meddelande:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Det här utdraget från en inspelad körning visar de två strömmarna som varvas över en och samma
stdio-anslutning, komprimerat till en rad per meddelande:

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

Kontrollprogrammet underkänner spårningen om en annan begäran än `server/discover` saknar
protokollversion `2026-07-28`, om bekräftelsen saknar ett prenumerations-ID, om
en uppdatering inte är kopplad till lyssningsbegäran, om anropet som rapporterar förlopp
återanvänder lyssnings-ID:t, om förloppsinformationen innehåller ett prenumerations-ID eller om
anropet aldrig returnerar ett resultat. Den sista raden i en fullständig spårning är ofta ett fel
för den öppna `listen-2` begäran: `-32000 Connection closed`: klienten stängde
anslutningen utan att först avsluta lyssningen.

Inspelaren fungerar med alla språk. Lägg den framför serverkommandot
som klienten startar:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Försök igen med en skrivning vars svar gått förlorat utan att duplicera den

Transporterna från 2026-07-28 återupptar inte en förlorad respons. Om ett svar aldrig
kommer fram kan klienten bara skicka begäran igen, och ett nytt försök är en **ny
begäran med ett nytt JSON-RPC-ID**. Protokollet kan inte avgöra åt klienten om
det första försöket redan har körts. För en läsning är det ofarligt. För en skrivning kan den
utföra ändringen två gånger.

`add_task` accepterar en valfri `operation_key` med 8 till 128 tecken. Klienten
skapar en nyckel för varje ändring den avser att göra och skickar samma nyckel vid
varje nytt försök med den ändringen. Servern sparar resultatet för varje nyckel. En
upprepning returnerar `Already applied: <original message>` och skriver inte eller
publicerar igen.

Testerna simulerar ett förlorat svar: den inspelande reläservern slänger det första
`add_task` svaret, så klienten får timeout efter en sekund med
`MCPError(-32001, "Request 'tools/call' timed out")`, och SDK:t skickar
`notifications/cancelled`. Skrivningen har redan utförts. Klienten försöker sedan igen:

| Nytt försök | Tavlan efteråt | Uppdateringar på nätet | Svaret på det nya försöket |
| --- | --- | --- | --- |
| Med `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Utan nyckel | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python-SDK:t slår ihop identiska händelser som du ännu inte har läst, så
> lyssningsströmmen gav en händelse i **båda** körningarna, trots att servern skickade två
> utan nyckel. Behandla en händelse som en signal att hämta data igen, inte som en ändringslogg.
> Räkna ändringar utifrån data eller nätverkstrafik, aldrig utifrån händelser som lämnats över.

Det här är tekniska rekommendationer, inte protokollregler:

- Försök igen efter timeout och tappade anslutningar med samma nyckel. Försök inte automatiskt
  igen efter autentiserings- eller auktoriseringsfel. Ett verktygsresultat med
  `isError: true` betyder att anropet kördes; försök inte igen utan att kontrollera först.
- Avbrytning är en begäran, inte en garanti. Servern kan slutföra skrivningen
  innan den tar emot `notifications/cancelled`.
- Den här tavlan har en användare, så nycklarna gäller hela tavlan. En riktig tjänst begränsar
  nycklar till anroparen och verktyget, låter dem löpa ut efter en lagringsperiod och
  lagrar varje nyckel i samma transaktion som skrivningen.

## Hantera alla sätt som en ström kan avslutas på

Händelser spelas aldrig upp igen, så oavsett hur strömmen avslutas gör du samma sak: lyssna
igen och hämta sedan allt du är beroende av på nytt, utan att använda en cachad kopia. Den
enda skillnaden är hur du får veta att strömmen avslutades.

| Hur den avslutas | Vad Python-SDK:t gör | Vad du gör |
| --- | --- | --- |
| Normalt avslut: servern skickar ett `complete` resultat | Loopen `async for` avslutas normalt | Börja lyssna igen när du är redo och hämta sedan data på nytt |
| Tappad ström: anslutningen bryts utan resultat | Loopen utlöser `SubscriptionLost` | Återanslut vid behov, börja lyssna igen och hämta sedan data på nytt |
| Koden lämnar `async with` blocket | SDK:t avbryter `subscriptions/listen` begäran | Inget, om du inte fortfarande behöver händelser |
| Fler än 1 024 olästa händelser | SDK:t avslutar strömmen som förlorad och utlöser `SubscriptionLost` | Läs händelser snabbt; börja lyssna igen och hämta data på nytt |

Anropa inte upprepade gånger `listen()` på en frånkopplad klient. Testet för
[tappad anslutning](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstrerar
återställningsförloppet:

1. Observera `SubscriptionLost` när serverns transportutdata stängs utan
   ett avslutande `subscriptions/listen` resultat.
2. Lämna de gamla prenumerations- och klientkontexterna så att deras uppgifter städas undan.
3. Öppna en **ny transport och klient**. En delad svarscache kan fortfarande innehålla en
   till synes färsk men inaktuell tavla; en återanslutning gör den inte aktuell.
4. Skicka `subscriptions/listen` igen och kontrollera den nya bekräftelsen och filtret.
5. Läs tavlan med `cache_mode="refresh"` för att ta igen missade ändringar.
6. Hantera efterföljande händelser som vanligt. SDK:t rensar den matchande posten innan
   det lämnar över varje händelse till dig, så de läsningarna behöver inte `refresh`.

Testet behåller tavlan i minnet medan anslutningen byts ut. Det stänger
en SDK-minnesströmtransport för att skapa EOF, i stället för att injicera
`SubscriptionLost` eller anropa verktyget för normalt avslut på den första strömmen.
Därefter gör det en ändring medan klienten är frånkopplad, visar att ingen missad händelse
spelas upp igen och tar emot en ny uppdatering efter återställningen. Det här är ett deterministiskt
test av transportförlust, inte ett test av TCP-fel eller omstart av en underprocess.

En återställningsloop i produktion bör rapportera frånkopplingen, använda begränsad
exponentiell backoff med jitter och respektera avbrytning. Försök inte automatiskt igen efter autentiserings-
eller auktoriseringsfel. Validera auktoriseringskontexten på nytt innan du återanvänder
en delad cache; [cachepartitionering](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
gäller fortfarande efter en återanslutning.

> [!TIP]
> Hämta data på nytt *efter* att den nya strömmen har bekräftats, inte innan. En ändring som görs
> mellan din nya hämtning och bekräftelsen skulle annars missas.

## Förstå servern

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) använder lågnivå- `Server` så att den kan
behålla en referens till sin lyssningshanterare:

- `InMemorySubscriptionBus` skickar händelser inom en och samma process. `add_task`
  publicerar `ResourceUpdated(uri="board://tasks")` på den efter att ha ändrat
  tavlan.
- `ListenHandler(bus)` hanterar `subscriptions/listen`. Den skickar
  bekräftelsen, filtrerar händelser per ström och märker varje ram med
  prenumerations-ID:t. `drain_subscriptions` anropar dess `close()` metod, som
  inleder ett normalt avslut av varje ström utan att vänta på att de ska avslutas.
- Tavleresultatet har `ttlMs: 60000`. Levererade uppdateringshändelser kastar ut klientens
  kopia före utgångstiden, men missade händelser kan inte göra det. Uppdatera efter att du har börjat lyssna igen.

`MCPServer` skapar en buss och hanterare åt dig. Publicera från ett verktyg med
`await ctx.notify_resource_updated(uri)` eller
`await ctx.notify_tools_changed()`. Skicka `subscriptions=False` för att stänga
`subscriptions/listen` av.

Tavlan och bussen finns i minnet: om exempelprocessen startas om går dess
uppgifter förlorade. Använd beständig programlagring om du behöver återställa tillstånd efter en
serveromstart; att återansluta gör inte i sig data beständiga.

En buss i minnet når bara klienter som är anslutna till samma process. Om du
kör flera repliker bakom en lastbalanserare skickar du med `MCPServer` eller
`ListenHandler` en `SubscriptionBus` som backas upp av en delad publicera-prenumerera-
tjänst så att varje replik ser varje händelse.

## Verifiera beteendet

Från [`solution/python`](solution/python/README.md), kör de 14 testerna i
`test_subscriptions.py`. De använder riktiga SDK-klienter och verifierar att:

- Bekräftelsen innehåller ett prenumerations-ID och det begärda filtret.
- En uppdateringshändelse kastar ut den cachelagrade tavlan, så nästa läsning når servern.
- Utan en prenumeration förblir den cachelagrade tavlan inaktuell tills dess TTL löper ut
  eller tills du uppdaterar den.
- En händelse når bara strömmar vars filter matchar den.
- En kontrollerad stängning avslutar loopen utan fel; en andra lyssning får ett nytt
  ID, och en ny hämtning returnerar den missade ändringen.
- Ett transport-EOF utlöser `SubscriptionLost`. En ny klient och transport
  börjar lyssna igen med ett nytt ID, uppdaterar den fortfarande cachelagrade tavlan, tar inte emot någon återuppspelning
  av missade händelser och tar emot efterföljande uppdateringar normalt.
- Förlopp från `import_tasks` innehåller anropets förloppstoken och inget
  prenumerations-ID, medan dess ändringshändelse anländer på lyssningsströmmen.
- Ett nytt försök efter ett förlorat svar använder ett nytt JSON-RPC-ID. Med en operationsnyckel innehåller
  tavlan en uppgift och meddelandet innehåller en uppdatering. Utan en nyckel innehåller tavlan
  två uppgifter och meddelandet innehåller två uppdateringar.
- Spårningskontrollen avvisar en uppdatering utan korrelation, förlopp som innehåller ett
  prenumerations-ID och en begäran som deklarerar `2025-11-25`.
- `add_task` avvisar en tom titel och en operationsnyckel som är kortare än åtta
  tecken; `import_tasks` avvisar en tom batch.
- Den dokumenterade klienten skriver ut resultatet som visades tidigare, och dess registrerade
  stdio-spår klarar kontrollen.

## Vad detta ersätter

`subscriptions/listen` ersätter `resources/subscribe`,
`resources/unsubscribe`, och den fristående HTTP GET-händelseströmmen. Över HTTP
får varje lyssningsbegäran sin egen svarsström, och klienten avbryter genom att
stänga den. På en anslutning som förhandlat fram en tidigare protokollversion utlöser
Python-SDK:t `ListenNotSupportedError` och hänvisar dig till det äldre
`subscribe_resource()` API:t. Se
[ändringsloggen från 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
och [vad som ändrades 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Källornas ursprung

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, och
  `src/mcp/server/mcpserver/context.py`.
- Testfixturen för transportförlust använder
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [specifikationen för prenumerationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Gå tillbaka till [modulens lärstig](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->