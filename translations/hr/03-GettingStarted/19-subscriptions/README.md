# Pretplate i događaji promjena

Ova lekcija cilja na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite primati obavijesti o promjenama umjesto da ih periodično provjeravate. Klijent otvara
`subscriptions/listen` tok, navodi koje ga promjene zanimaju i ponovno dohvaća
podatke samo kada poslužitelj prijavi promjenu. Naučit ćete i što učiniti kada
tok završi, jer se propušteni događaji nikada ne reproduciraju.

Zamislite pretplatu kao obavijest o dostavi. Ne provjeravate stalno
pred kućnim pragom. Čekate poruku, a zatim odlazite po paket. Ako vam je
telefon bio isključen, provjerite prag čim ga ponovno uključite.

## Ciljevi učenja

- Otvorite `subscriptions/listen` tok s filtrom obavijesti.
- Provjerite potvrđeni filtar i ID pretplate.
- Ponovno dohvatite resurs kada `ResourceUpdated` stigne događaj i shvatite zašto
  SDK prvo uklanja predmemoriranu kopiju.
- Razlikujte uredno zatvaranje od prekinutog toka.
- Ponovno počnite slušati i dohvatite podatke nakon završetka bilo kojeg toka.
- Razlikujte tok za slušanje od zasebnog poziva koji izvještava o napretku,
  koristeći snimljeni zapis komunikacije.
- Ponovite pokušaj pisanja čiji je odgovor izgubljen, a da ga ne primijenite dvaput, koristeći
  aplikacijski ključ operacije.

## Preduvjeti

Dovršite [lekciju o klijentu](../02-client/README.md) i
[zahtjeve bez stanja](../17-stateless-core/README.md). Vježba
[predmemoriranja](../../04-PracticalImplementation/caching/README.md) objašnjava
`ttlMs` i `cache_mode`, koje se koriste u ovoj lekciji.

| Jezik | Okruženje izvođenja | Prikvačena verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rješenje za Python](solution/python/README.md) |

Nisu potrebni resursi u oblaku ni vjerodajnice modela. Vježba koristi samo
transport stdio. Verzije za TypeScript i C# ovdje nisu implementirane; njihova
odsutnost nije dokaz ograničenja SDK-a.

## Kako funkcionira pretplata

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

Klijent odabire željene događaje pomoću ovih polja filtra. Sva su
neobavezna; ako neko izostavite, nećete primati taj događaj.

| Polje filtra | Događaj koji klijent prima |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` za navedene URI-jeve |

Specifikacija [pretplata](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
postavlja ova pravila:

- Poslužitelj **ne smije** slati vrstu obavijesti koju klijent nije zatražio.
- Poslužitelj **mora** prvo poslati `notifications/subscriptions/acknowledged` obavijest.
  Njegov filtar predstavlja podskup koji je poslužitelj pristao primjenjivati. Klijent **trebao bi**
  usporediti ga s onim što je zatražio.
- Svaka poruka u toku sadrži
  `io.modelcontextprotocol/subscriptionId` ID `_meta`. Njegova je vrijednost
  JSON-RPC ID zahtjeva. Na stdio klijenti `subscriptions/listen` povezuju ga s pretplatom. Klijenti
  **moraju** ga koristiti za povezivanje obavijesti s pretplatom.
- Klijent **može** istodobno imati nekoliko pretplata.
- Poslužitelj koji sam završi pretplatu **trebao bi** odgovoriti na izvorni
  `subscriptions/listen` zahtjev s `complete` rezultatom. To je uredno
  zatvaranje.
- Na stdio, nakon ponovnog povezivanja, klijent **mora** ponovno poslati zahtjev
  `subscriptions/listen` . Poslužitelj ne čuva stanje pretplate.

## Pokrenite vježbu

Slijedite [README rješenja za Python](solution/python/README.md). Klijent
pokreće poslužitelj kao podproces, a zatim:

1. Čita praznu ploču.
2. Sluša ažuriranja za `board://tasks`.
3. Dodaje zadatak, čeka događaj i ponovno čita ploču.
4. Poziva `import_tasks` s povratnim pozivom za napredak dok tok za slušanje ostaje
   otvoren. Napredak stiže s pozivom; jedan događaj promjene stiže na
   toku za slušanje.
5. Poziva `drain_subscriptions`, čime poslužitelj uredno zatvara svaki
   otvoreni tok, kao što bi mogao učiniti tijekom implementacije.
6. Dodaje još jedan zadatak dok nitko ne sluša.
7. Ponovno počinje slušati, a zatim dvaput čita ploču: jednom iz predmemorije i jednom
   uz `cache_mode="refresh"`.

Očekivani izlaz, sa sažetim razmacima. Vrijednost ploče `revision` predstavlja broj zadataka:
Izlaz:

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

| Izlaz | Što pokazuje |
| --- | --- |
| `honored` | Poslužitelj je prihvatio cijeli filtar. Usporedite ga sa svojim zahtjevom. |
| `board_after_event` | Vrijednost ploče `ttlMs` iznosi 60 sekundi, no čitanje je vratilo svježe podatke. SDK je uklonio predmemoriranu ploču prije nego što vam je predao događaj. |
| `import_progress` | `[done, total]` parovi iz `notifications/progress`. Oni pripadaju `import_tasks` pozivu, a ne pretplati. |
| `import_event` | Skupna obrada proizvela je jedan događaj promjene na toku za slušanje. |
| `first_stream_end` | Petlja je završila bez pogreške, pa je poslužitelj namjerno zatvorio tok. |
| `cached_board_revision` | Četvrti zadatak dodan je dok nitko nije slušao. Događaj nije stigao, pa predmemorija još uvijek sadrži reviziju 3. |
| `refetched_board` | Ponovno dohvaćanje nakon što ponovno počnete slušati vraća propuštenu promjenu. |

## Razlikujte tok za slušanje od toka poziva

Pretplata i poziv koji izvještava o napretku zasebni su zahtjevi i svaki
ima vlastite poruke. Nemojte ih brkati:

| Želite saznati | Zatražite pomoću | Poruke sadrže |
| --- | --- | --- |
| „Obavijesti me kada se ploča promijeni” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, jednako ID-u zahtjeva za slušanje |
| „Obavijesti me o tijeku ovog zahtjeva” | Bilo koji zahtjev s `_meta.progressToken` | `params.progressToken`, jednakim tokenu koji je taj zahtjev poslao |

Snimite stvarni promet da biste ga vidjeli. `--record` pokreće poslužitelj iza
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), stdio-proxyja koji
zapisuje jedan JSON objekt po poruci:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ovaj ulomak iz snimljene izvedbe prikazuje dva toka isprepletena na jednoj
stdio vezi, sažeta na jedan redak po poruci:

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

Provjera ne prolazi ako u zapisu zahtjev koji nije `server/discover` nema
verziju protokola `2026-07-28`, ako potvrda nema ID pretplate, ako
ažuriranje nije povezano sa zahtjevom za slušanje, ako poziv za izvještavanje o napretku
ponovno upotrijebi ID slušanja, ako napredak sadrži ID pretplate ili ako
poziv nikad ne vrati rezultat. Posljednji redak cjelovitog zapisa često je pogreška
za otvoreni `listen-2` zahtjev `-32000 Connection closed`: klijent je zatvorio
vezu, a da prethodno nije završio to slušanje.

Snimač radi s bilo kojim jezikom. Postavite ga ispred naredbe poslužitelja
koju pokreće vaš klijent:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Ponovno pokušajte izgubljeni upis bez dupliciranja

Transporti verzije 2026-07-28 ne nastavljaju izgubljeni odgovor. Kada odgovor nikad
ne stigne, klijent može samo ponovno poslati zahtjev, a ponovljeni pokušaj jest **novi
zahtjev s novim JSON-RPC ID-om.**. Protokol ne može klijentu reći je li
prvi pokušaj već izvršen. Za čitanje je to bezopasno. Za upis može
primijeniti promjenu dvaput.

`add_task` prihvaća neobavezni `operation_key` od 8 do 128 znakova. Klijent
stvara jedan ključ za svaku namjeravanu promjenu i šalje isti ključ pri
svakom ponovnom pokušaju te promjene. Poslužitelj bilježi ishod za svaki ključ. Ponovljeni zahtjev vraća
isti rezultat `Already applied: <original message>` i ne upisuje niti
ponovno objavljuje.

Testovi simuliraju izgubljeni odgovor: relej za snimanje odbacuje prvi
`add_task` odgovor, pa klijentu istekne čekanje nakon jedne sekunde uz
`MCPError(-32001, "Request 'tools/call' timed out")`pogrešku, a SDK šalje
`notifications/cancelled`zahtjev. Upis je već izvršen. Klijent zatim ponavlja pokušaj:

| Ponovni pokušaj | Ploča nakon toga | Ažuriranja na žici | Odgovor ponovnog pokušaja |
| --- | --- | --- | --- |
| S ključem `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Bez ključa | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK spaja identične događaje koje još niste pročitali, pa je tok za
> slušanje vratio jedan događaj u **oba** izvođenja, premda je poslužitelj poslao dva
> bez ključa. Tretirajte događaj kao poticaj za ponovno dohvaćanje, a ne kao zapisnik promjena.
> Brojite promjene iz podataka ili prometa, nikad iz vraćenih događaja.

Ovo su inženjerske prakse, a ne pravila protokola:

- Ponovno pokušavajte nakon isteka vremena i prekida veze s istim ključem. Nemojte tiho
  ponovno pokušavati neuspjehe autentikacije ili autorizacije. Rezultat alata s
  `isError: true` znači da je poziv izvršen; nemojte ga slijepo ponavljati.
- Otkazivanje je zahtjev, a ne jamstvo. Poslužitelj može dovršiti upis
  prije nego što primi zahtjev za otkazivanje. `notifications/cancelled`.
- Ova ploča ima jednog korisnika, pa se ključevi odnose na cijelu ploču. Stvarna usluga ograničava
  ključeve na pozivatelja i alat, istječe im rok nakon razdoblja zadržavanja i
  pohranjuje svaki ključ u istoj transakciji kao i upis.

## Obradite svaki način završetka toka

Događaji se nikada ne reproduciraju, pa svaki završetak vodi do istog oporavka: ponovno počnite slušati,
a zatim ponovno dohvatite sve na što se oslanjate, zaobilazeći predmemoriranu kopiju. Razlika
je samo u načinu na koji saznate da je tok završio.

| Kako završava | Što radi Python SDK | Što vi radite |
| --- | --- | --- |
| Uredno zatvaranje: poslužitelj šalje `complete` rezultat | Petlja `async for` završava uobičajeno | Ponovno počnite slušati kada budete spremni, a zatim ponovno dohvatite podatke |
| Prekinuti tok: veza ne uspije bez rezultata | Petlja podiže iznimku `SubscriptionLost` | Ponovno se povežite ako je potrebno, ponovno počnite slušati, a zatim ponovno dohvatite podatke |
| Vaš kod napušta `async with` blok | SDK otkazuje `subscriptions/listen` zahtjev | Ništa, osim ako vam događaji još trebaju |
| Više od 1.024 nepročitana događaja | SDK prekida tok kao izgubljen i podiže iznimku `SubscriptionLost` | Pravodobno čitajte događaje; ponovno počnite slušati i ponovno dohvatite podatke |

Nemojte opetovano pozivati `listen()` na klijentu koji je izgubio vezu. Test
[prekinute veze](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) pokazuje
slijed oporavka:

1. Uočite `SubscriptionLost` kada se izlaz transporta poslužitelja zatvori bez
   završnog `subscriptions/listen` rezultata.
2. Napustite stare kontekste pretplate i klijenta kako bi se njihovi zadaci počistili.
3. Otvorite **novi transport i klijent**. Zajednička predmemorija odgovora još uvijek može sadržavati
   naizgled svježu, ali zastarjelu ploču; ponovno povezivanje je ne čini ažurnom.
4. Pošaljite `subscriptions/listen` ponovno i provjerite novu potvrdu i filtar.
5. Pročitajte ploču pomoću `cache_mode="refresh"` da biste uskladili propuštene promjene.
6. Uobičajeno obrađujte sljedeće događaje. SDK uklanja odgovarajući unos prije
   nego što vam preda svaki događaj, pa za ta čitanja nije potrebno ponovno dohvaćanje. `refresh`.

Test zadržava ploču u memoriji dok mijenja vezu. Zatvara
transport memorijskog toka SDK-a da bi izazvao EOF, umjesto da ubacuje
`SubscriptionLost` pogrešku ili poziva alat za uredno pražnjenje na prvom toku.
Zatim obavlja promjenu dok je veza prekinuta, dokazuje da se propušteni događaj
ne reproducira i nakon oporavka prima novo ažuriranje. Ovo je deterministički
test gubitka transporta, a ne test kvara TCP-a ili ponovnog pokretanja podprocesa.

Petlja za oporavak u produkciji trebala bi prijaviti prekid veze, primijeniti ograničeno
eksponencijalno čekanje s nasumičnim odstupanjem i poštovati otkazivanje. Nemojte tiho ponavljati zahtjeve nakon neuspjeha autentikacije
ili autorizacije. Ponovno provjerite kontekst autorizacije prije ponovne uporabe
zajedničke predmemorije; [particioniranje predmemorije](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
i dalje vrijedi nakon ponovnog povezivanja.

> [!TIP]
> Ponovno dohvatite podatke *nakon* što se novi tok potvrdi, a ne prije. Promjena izvršena
> između ponovnog dohvaćanja i potvrde inače bi bila propuštena.

## Razumijevanje poslužitelja

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) koristi niskorazinski `Server` API kako bi mogao
zadržati referencu na svoj rukovatelj slušanja:

- `InMemorySubscriptionBus` prenosi događaje unutar jednog procesa. `add_task`
  objavljuje događaje `ResourceUpdated(uri="board://tasks")` na njemu nakon promjene
  ploče.
- `ListenHandler(bus)` poslužuje pretplate `subscriptions/listen`. Šalje
  potvrdu, filtrira događaje po toku i označava svaki okvir ID-om
  pretplate. `drain_subscriptions` poziva svoju `close()` metodu, koja
  pokreće uredno zatvaranje svakog toka i ne čeka da se oni dovrše.
- Rezultat ploče ima `ttlMs: 60000`. Događaji ažuriranja izbacuju klijentovu
  kopiju prije isteka, ali propušteni događaji to ne mogu učiniti. Osvježite nakon ponovnog slušanja.

`MCPServer` stvara sabirnicu i obrađivač za vas. Objavite iz alata pomoću
`await ctx.notify_resource_updated(uri)` ili
`await ctx.notify_tools_changed()`. Proslijedite `subscriptions=False` da biste isključili
`subscriptions/listen` .

Ploča i sabirnica pohranjene su u memoriji: ponovnim pokretanjem podprocesa primjera gube se njegovi
zadaci. Upotrijebite trajnu pohranu aplikacije ako nakon ponovnog pokretanja poslužitelja trebate obnoviti
stanje; samo ponovno povezivanje ne čini podatke trajnim.

Sabirnica u memoriji doseže samo klijente povezane s istim procesom. Ako
pokrećete više replika iza balansera opterećenja, proslijedite `MCPServer` ili
`ListenHandler` instancu `SubscriptionBus` koju podupire zajednička usluga objavljivanja i pretplate
tako da svaka replika vidi svaki događaj.

## Provjera ponašanja

Iz [`solution/python`](solution/python/README.md)pokrenite 14 testova u
`test_subscriptions.py`. Upotrebljavaju stvarne klijente SDK-a i provjeravaju da:

- Potvrda sadrži ID pretplate i zatraženi filtar.
- Događaj ažuriranja izbacuje predmemoriranu ploču iz predmemorije pa sljedeće čitanje pristupa poslužitelju.
- Bez pretplate, predmemorirana ploča ostaje zastarjela dok joj ne istekne TTL
  ili je ne osvježite.
- Događaj stiže samo do tokova čiji mu filtar odgovara.
- Graciozno zatvaranje završava petlju bez pogreške; drugo slušanje dobiva novi
  ID, a ponovnim dohvatom vraća se propuštena promjena.
- EOF prijenosa izaziva `SubscriptionLost`. Novi klijent i prijenos ponovno
  slušaju sa svježim ID-jem, osvježavaju još uvijek predmemoriranu ploču, ne primaju ponovnu reprodukciju propuštenih događaja
  i uobičajeno primaju naknadna ažuriranja.
- Napredak iz `import_tasks` nosi token napretka poziva i nema
  ID pretplate, dok njegov događaj promjene stiže na tok slušanja.
- Ponovni pokušaj nakon izgubljenog odgovora koristi novi JSON-RPC ID. S ključem operacije
  ploča sadrži jedan zadatak, a prijenos jedno ažuriranje. Bez ključa ploča sadrži
  dva zadatka, a prijenos dva ažuriranja.
- Provjerivač traga odbacuje ažuriranje bez korelacije, napredak koji nosi
  ID pretplate i zahtjev koji deklarira `2025-11-25`.
- `add_task` odbacuje prazan naslov i ključ operacije kraći od osam
  znakova; `import_tasks` odbacuje prazan skup.
- Dokumentirani klijent ispisuje ranije prikazani izlaz, a njegov snimljeni
  stdio trag prolazi provjeru.

## Što ovo zamjenjuje

`subscriptions/listen` zamjenjuje `resources/subscribe`,
`resources/unsubscribe`i samostalni HTTP GET tok događaja. Preko HTTP-a,
svaki zahtjev za slušanje dobiva vlastiti tok odgovora, a klijent ga otkazuje
zatvaranjem. Na vezi koja je dogovorila raniju verziju protokola,
Python SDK podiže `ListenNotSupportedError` i upućuje vas na stariji
`subscribe_resource()` API. Pogledajte
[dnevnik promjena od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
i [što se promijenilo 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Izvori

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`i
  `src/mcp/server/mcpserver/context.py`.
- Fikstura gubitka transporta koristi
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Specifikacija pretplata](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Povratak na [put učenja modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->