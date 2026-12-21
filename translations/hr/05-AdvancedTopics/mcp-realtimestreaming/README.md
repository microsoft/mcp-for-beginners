# Obradite podatke u stvarnom vremenu putem MCP-a

> Ova lekcija obuhvaća [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Izvedivi primjeri koriste Python **3.13.17** i `mcp` **2.3.0** iz
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procjena: 60–120 minuta**, bez uključene konfiguracije, preuzimanja
i dodjele resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Posrednik je usluga koja prima i distribuira događaje između aplikacija.
Pretplata na Pulsar definira način na koji potrošači dijele poruke i potvrđuju njihov primitak.
Događaji koje šalje poslužitelj (SSE) način su na koji poslužitelj šalje događaje putem HTTP-a.

## Ciljevi učenja

- Razlikovati tok podataka posrednika od toka odgovora MCP-a.
- Obraditi ograničenu seriju događaja uz napredak vezan uz zahtjev.
- Primijeniti pravila za kontrolu protoka, otkazivanje, redoslijed i ponovnu reprodukciju.
- Odabrati između oznake zadatka, pretplate i napretka zahtjeva te
  oporaviti se od neuspjeha svakog od njih.
- Osmisliti integraciju za Kafka/i Pulsar iza interoperabilne MCP krajnje točke.

## Pokrenite primjer

Započnite s `stream_observations` u
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Obradit će 1–10
sintetičkih opažanja, prijaviti napredak nakon svakog od njih i vratiti završni
strukturirani rezultat. Sintetičke vrijednosti izričito su testni podaci, a ne
rezervni način rada za produkciju u slučaju kvara posrednika.

Iz `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Test poziva putem službenog SDK-a, provjerava redoslijed opažanja i tri
ažuriranja napretka te provjerava završni `resultType: "complete"`.
U izlazu klijenta potražite rezultat koji sadrži tri opažanja s
vrijednostima niza `0`, `1`, i `2`. Ako uvoz Pythona ne uspije, aktivirajte
okruženje iz [postavljanja modula](../README.md#run-and-validate).
Red [adapter reda čekanja](../../../../05-AdvancedTopics/samples/queue_transport.py) prikazuje ograničene
redove čekanja s jednom porukom i determinističko čišćenje transporta.

## Tri različita toka

| Tok | Namjena | Trajanje |
| --- | --- | --- |
| Tema posrednika | Trajni događaji i kontrolne točke | Neovisno o MCP-u |
| Odgovor alata/napredak | Prijavi rad za jednu operaciju | Taj zahtjev |
| `subscriptions/listen` | Obavijesti o promjenama uz privolu | Jedan POST tok |

Nemojte slati proizvoljnu telemetriju kao MCP obavijesti o promjeni resursa niti držati
zahtjev alata otvorenim zauvijek kao generičku pretplatu na posrednika. Izložite ograničene
upite, snimke stanja ili poslužiteljski izdane oznake kursora primjerene
aplikaciji. Oznake moraju isteći, moći se opozvati i biti autorizirane pri svakoj upotrebi.

MCP nema inicijalizaciju ni sesiju protokola na razini veze. Prekinut
tok odgovora gubi zahtjev u tijeku; trenutačni Streamable HTTP ne
nastavlja tok putem SSE ID-jeva događaja niti `Last-Event-ID`. Kursor aplikacije može
podržati namjernu ponovnu reprodukciju, ali to nije mogućnost nastavka transporta.

## Pitaj ponovno kasnije, javi mi kad se promijeni ili mi reci kako napreduje

Kad klijent ne može jednostavno čekati odgovor, postavlja jedno od tri
pitanja. MCP 2026-07-28 odgovara na svako od njih različitim mehanizmom, a svaki
od njih otkazuje na drukčiji način. Odaberite prema pitanju koje postavljate, a ne prema riječi
„tok”:

| Obrazac | Mehanizam MCP-a | Tok koji koristi | Tko ga pokreće | Što se događa pri neuspjehu | Što klijent dalje radi | Vježba |
| --- | --- | --- | --- | --- | --- | --- |
| **Pitaj ponovno kasnije** | Proširenje Tasks, `io.modelcontextprotocol/tasks`. To je beta-proširenje koje morate izričito omogućiti, a ne dio osnovnog protokola. Poziv vraća oznaku zadatka; zatim koristite `tasks/get`, `tasks/update`, i `tasks/cancel`. | Nijedan se tok ne drži otvorenim. Svaka provjera statusa kratak je zahtjev s vlastitim odgovorom. | Klijent navodi proširenje. Poslužitelj odlučuje, za svaki zahtjev zasebno, hoće li vratiti oznaku. | Drugog pozivatelja `tasks/get` dobiva `-32602`. A `tasks/cancel` potvrđuje se dok je zadatak još u tijeku `working`. | Pohranite ID zadatka u trajnu pohranu i provjeravajte status u razmacima od `pollIntervalMs` dok zadatak ne dosegne konačni status. | [Vježba Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Javi mi kad se katalog promijeni** | Osnovni protokol `subscriptions/listen`, s filtrima kao što su `toolsListChanged` ili `resourceSubscriptions`, potvrdom i obavijestima označenima ID-jem pretplate. | Dugotrajni tok odgovora samog zahtjeva za slušanje. | Klijent, navođenjem vrsta obavijesti koje želi primati. | Tok završava bez `subscriptions/listen` rezultata. Promjena koja se dogodi dok je klijent izvan mreže neće se ponovno isporučiti. | Ponovno pokrenite slušanje s novim ID-jem zahtjeva, pričekajte novu potvrdu, a zatim ponovno pročitajte ono o čemu ovisite. | [Vježba pretplata](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Reci mi kako napreduje ovaj zahtjev** | Osnovni protokol `notifications/progress`, uparen s `progressToken` koji je zahtjev poslao u `_meta`. | Tok odgovora tog pojedinačnog zahtjeva. | Klijent, slanjem poruke `progressToken`. Poslužitelj odlučuje hoće li prijaviti napredak. | Odgovor se izgubi nakon što je napredak dosegnuo 2 od 2. Ništa ne nastavlja tok niti ponovno isporučuje odgovor. | Ponovno pročitajte da biste saznali ishod ili pošaljite novi zahtjev s novim ID-jem zahtjeva. Uz zahtjev za pisanje pošaljite ključ operacije. | [Vježba pretplata, tok poziva](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Možete ih koristiti zajedno. Vježba pretplata drži otvorenim tok slušanja
dok poziva alat koji prijavljuje napredak, a klijent razlikuje ta dva toka
prema `subscriptionId` i `progressToken`.

### Zabilježite i provjerite tragove

Svaki trag neuspjeha u nastavku potječe iz stvarnog izvođenja koda poslužitelja iz vježbi,
a ne iz ručno napisanog primjera. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) pokreće
svaki scenarij u zasebnom Python procesu, bilježi svaku poruku i izaziva
jedan neuspjeh. Iz `05-AdvancedTopics/mcp-realtimestreaming/traces`, pokrenite:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ponovno pokreće obje vježbe i uspoređuje svježe snimljene podatke sa spremljenim
testnim podacima. Ispisuje `Checked 3 fixtures: a fresh capture of each lab matches.`
Pokrenite skriptu bez `--check` da biste nakon izmjene vježbe prepisali testne podatke.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) čita samo spremljene testne podatke, pa
ne treba mrežnu vezu. Završava s `Ran 19 tests` i `OK`, a svaki je test
nazvan prema tvrdnji koju provjerava, primjerice
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Svaki je ulomak sažet na jedan redak po poruci:

- `->` označava smjer od klijenta prema poslužitelju, `<-` označava smjer od poslužitelja prema klijentu, a `XX` je poslužiteljska
  poruka koju je testni relej odbacio.
- `#` retci prikazuju što je vidjela klijentska aplikacija ili korak koji je vježba poduzela.
- Ulomci izostavljaju `jsonrpc`, verziju protokola za svaki zahtjev, `_meta` (podatke o klijentu i mogućnostima
  klijenta), savjete o predmemoriranju, TTL-ove, vremenske oznake zadatka,
  `isError: false`, sadržaj `type`, kao i `uri` i `mimeType` resursa u
  rezultatima čitanja. Izostavljaju i razmjene `server/discover` i `tools/list`
  . Zadržavaju `progressToken` i ID pretplate. Testni podaci
  sadrže svaku poruku, a `test_readme_excerpts_come_from_the_fixtures`
  provjerava svaki redak ulomka prema njima.

### Trag neuspjeha: pitaj ponovno kasnije

Izvor: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
snimljeno iz [Python vježbe Tasks](../mcp-tasks/solution/python/README.md)
putem Streamable HTTP-a u memoriji. Svaki par `->` i `<-` sastoji se od jednog POST zahtjeva i njegova
HTTP odgovora. Alice i Bob zasebni su klijenti s vlastitim bearer tokenima,
pa svaki započinje s ID-jem zahtjeva 1; `server/discover`. `<taskId>`
zamjenjuje nasumični ID zadatka, a testni podaci nikad ne bilježe `Authorization`
zaglavlje.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Što prikazuje:** oznaka zadatka nije vjerodajnica, a potvrda otkazivanja ne znači da je posao dovršen. Bobu je pristup odbijen, a Alicein zadatak ostaje
u tijeku dok kasnija provjera statusa ne pokaže
da je dovršen `working` Kasnije `cancelled`.

U `tasks/get` odgovoru `resultType: "complete"` opisuje sam odgovor,
a `status` opisuje zadatak. Ta pravila potječu iz specifikacije
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Otkazivanje zadatka](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „U slučaju uspjeha poslužitelj **MORA** potvrditi zahtjev praznim
  rezultatom.” Vidljivi status zadatka "**MOŽE** ostati `working` (ili prijeći u neki
  drugi status koji nije konačan) nakon potvrde.” „Otkazivanje je
  **kooperativno**: Zahtjev izražava namjeru, a poslužitelj odlučuje hoće li
  je i kada uvažiti.”
- [Sigurnosna razmatranja](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Poslužitelji **MORAJU** provoditi provjere autentifikacije i autorizacije pri svakom zahtjevu povezanom sa
  zadatkom kako bi osigurali da klijent ima dopuštenje za pristup
  zadatku.”
- [Provjera statusa zadatka](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Klijenti **TREBALI BI** pohraniti ID-jeve zadataka u trajnu pohranu kako bi se provjeravanje statusa moglo
  nastaviti nakon pada ili ponovnog pokretanja.”

U slučaju „Nevažećeg ili nepostojećeg `taskId`”, odjeljak specifikacije o
[pogreškama protokola](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
navodi: „Poslužitelji **MORAJU** vratiti ovu pogrešku za `tasks/get`”, što znači `-32602`. Specifikacija
ne definira pogrešku za zadatak drugog pozivatelja. Vraćanje iste
`-32602` pogreške
[praksa je vježbe](../mcp-tasks/README.md#practice-in-this-lab), pa pozivatelj ne može
saznati postoji li tuđi zadatak. Specifikacija također dopušta klijentu da prestane
provjeravati status nakon što pozove `tasks/cancel`. Ako vam je ishod važan, nastavite
provjeravati status: posao još uvijek može završiti kao `completed`.

### Trag neuspjeha: javi mi kad se katalog promijeni

Izvor:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
snimljeno iz [vježbe pretplata](../../03-GettingStarted/19-subscriptions/README.md)
putem tokova službenog SDK-a u memoriji, koji prenose iste poruke kao
stdio. `A`, `writer`, a `B` tri su klijentske veze s jednim poslužiteljem i
jednom pločom. ID-jevi zahtjeva potječu iz samog SDK-a i ništa nije maskirano.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Što prikazuje:** novi tok slušanja dobiva novi ID i novu
potvrdu, ali ne i promjenu koju je propustio. Klijent saznaje za nju
`Missed during disconnect` samo ponovnim čitanjem ploče, čija se revizija promijenila
s 0 na 1.

Ta pravila potječu sa stranice
[Pretplate](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Potvrda](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Poslužitelj **MORA** poslati `notifications/subscriptions/acknowledged` kao
  prvu poruku koja nosi ID pretplate u `_meta` u okviru
  `io.modelcontextprotocol/subscriptionId`".
- [Uredno zatvaranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  transport koji se zatvori bez završnog rezultata „označava
  neočekivani prekid veze, koji klijent **MOŽE** smatrati razlogom za
  ponovno povezivanje.” Kod stdio-a „klijent **MORA** ponovno poslati `subscriptions/listen` kako bi
  ponovno uspostavio svoje pretplate — poslužitelj ne zadržava stanje pretplata
  između ponovnih povezivanja.”

Novi tok ne isporučuje ponovno propuštenu promjenu, pa klijent sustiže promjene ponovnim čitanjem nakon
nove potvrde. Vježba se pretplaćuje na ažuriranja jednog
resursa. Filtri `toolsListChanged`, `promptsListChanged`, a
`resourcesListChanged` filtri koriste isti tok slušanja, potvrdu i postupak
oporavka, ali ovaj trag ne obuhvaća njihovo testiranje.

### Trag neuspjeha: reci mi kako napreduje ovaj zahtjev

Izvor: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
snimljeno iz vježbe pretplata za `import_tasks` i `add_task` alate putem
istih tokova u memoriji. Veza `C` već ima otvoren tok slušanja. Relej odbacuje dva odgovora:
`listen-1` rezultat nakon `import_tasks` obje obavijesti o napretku te odgovor na zahtjev s ključem
. Zatim `add_task`jednosekundno vremensko ograničenje SDK-a prijavljuje
istek vremena `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Što prikazuje:** napredak je dosegnuo 2 od 2, ali odgovor nikad nije stigao, pa
napredak je klijentu govorio da se nešto događa, a ne kako je završilo. Klijent
saznaje ishod uvoza čitanjem i ponavlja zapis kao novi zahtjev
((ID 4, a ne 3)) s istim ključem operacije, koji poslužitelj ne primjenjuje
dvaput.

Ta pravila proizlaze iz specifikacije:

- [Dnevnik promjena, velika promjena 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Obavijesti vezane uz zahtjev, kao što su `notifications/progress` i
  `notifications/message` nastavljaju teći tokom odgovora na
  zahtjev s kojim su povezane, a ne `subscriptions/listen` tok.”
- [Dnevnik promjena, velika promjena 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Ako se tok odgovora prekine, zahtjev u tijeku se gubi; klijenti **MORAJU**
  ponovno ga poslati kao novi zahtjev s novim ID-jem zahtjeva.”
- [Napredak](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Obavijesti o napretku **MORAJU** prestati nakon završetka.”
- [Otkazivanje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  na stdio: „Klijent **MORA** poslati `notifications/cancelled`
  obavijest koja upućuje na ID zahtjeva.” U Streamable HTTP-u, „Zatvaranje toka odgovora
  SSE signal je za otkazivanje.”

Na tim tokovima u memoriji, kao i na stdio, ažuriranje slušanja i obavijesti o napretku
dijele jedan kanal; `subscriptionId` i `progressToken` drže ih odvojenima. U
Streamable HTTP-u, obavijest o napretku putovala bi vlastitim SSE tokom `tools/call` odgovora za POST.
odgovora. `-32001` je kod za vremensko ograničenje u Python SDK-u, a ne pogreška u specifikaciji:
dnevnik promjena prepušta `-32000` na `-32019` odluku implementacije. Argument
`operation_key` je inženjerska praksa laboratorija, a ne značajka protokola; pogledajte
pogledajte [dodatke za pouzdanost](../../08-BestPractices/reliability-sidecars/README.md).

## Povežite Kafka ili Pulsar iza alata

Zadržite standardni MCP poslužitelj kao javno sučelje, a interno upotrijebite potrošača brokera.
potrošača. Za Kafka definirajte temu/autorizaciju particija,
definirajte vrstu pretplate, potvrde, negativne potvrde i
pravila ponovne isporuke. Nemojte upotrebljavati temu ili pretplatu koju je dao model za zaobilaženje
popisa dopuštenih vrijednosti.
Ograničite interne redove čekanja i primijenite povratni pritisak umjesto neograničenog korištenja memorije.

Ograničite interne redove čekanja i primijenite povratni pritisak umjesto neograničenog korištenja memorije.
Prosljeđujte rokove i otkazivanja te zatvarajte potrošače tijekom čišćenja životnog ciklusa.
Odvojite potvrdu primitka od uspješne obrade.
Zabilježite sigurnu kontrolnu točku tek nakon što je zadovoljen invarijant aplikacije.
Ni MCP ni broker ne jamče automatski točno jednokratnu primjenu popratnog učinka.

Za IoT upotrebljavajte vrijeme događaja i tolerirajte zakašnjela očitanja. Za financijske ili operativne
odluke nemojte poistovjećivati nisku latenciju s ispravnošću; definirajte pravila za zastarjele podatke i
događaje izvan redoslijeda. Za analitiku odvojite ponovnu obradu/i povratno popunjavanje podataka od
interaktivnih zahtjeva te zaštitite zajedničke kvote.

## Provjera ograničenja i dokazi

Zamijenite sintetički generator opažanja brokerom koji kontrolirate, zadržavajući
ograničeno sučelje alata. Testirajte duplicirane događaje i događaje izvan redoslijeda, kvar potrošača,
istekli kursor, otkazivanje i pun interni red čekanja. Mjerite
starost događaja od početka do kraja, kao i latenciju zahtjeva.

Lokalni primjer iskušava granicu MCP-a; ne uspostavlja aktivnu vezu s
Kafka/ili Pulsarom, trajnu ponovnu obradu, implementaciju u oblaku, propusnost ni
cjelovitu platformu za obradu događaja. Testirajte ih s dodijeljenim brokerima.

Tragovi kvarova koriste prijenose u memoriji i lažni sat. Ne prikazuju
stvarni prekid mreže, prekid toka odgovora u Streamable HTTP-u usred
napretka ni laboratorij C# Tasks.

## Provjera i sažetak

Je li tok napretka jednog poziva alata trajna pretplata na broker?
Ne. Pripada tom zahtjevu; trajna ponovna obrada i kontrolne točke zasebna su
pitanja aplikacije i brokera. Lokalni primjer obrađuje ograničenu
sintetičku seriju, a ne događaje uživo.

Poslužitelj je potvrdio vaš `tasks/cancel`. Je li obrada zaustavljena? Ne
nužno. Otkazivanje je kooperativno, stoga nastavite provjeravati ako vam je ishod
važan. A ako se vaš tok slušanja prekine, ponovno slušajte i pročitajte podatke: novi
tok neće ponovno reproducirati ono što ste propustili.

## Što slijedi

**Prethodno:** [pretraživanje weba](../web-search-mcp/README.md) ·
**Sljedeće:** [pretraživanje weba u stvarnom vremenu](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->