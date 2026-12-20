# Sigurni ponovni pokušaji za MCP alate: obrazac pomoćnog modula za pouzdanost

Nedostatak odgovora ne znači da je akcija izostala. Alat za podršku putem tiketa
može stvoriti tiket `T-0001` i zatim izgubiti vezu prije nego što klijent vidi
rezultat. Ako klijent slijepo pokuša ponovno, može napraviti `T-0002`.

Ova lekcija pokazuje kako prepoznati taj nesiguran ishod, zadržati jedan stabilan
identitet za predviđenu akciju i provjeriti sustav tiketa prije ponovnog pokušaja.
Priložena Python vježba pokreće se lokalno sa standardnom bibliotekom
i SQLite-om.

> Ova je lekcija usmjerena na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Vrijeme:** 60–120 minuta, bez vremena za postavljanje i preuzimanja.
Ova neobavezna grana slijedi [najbolje prakse razvoja MCP-a](../README.md);
najprije dovršite pretraživanje dokumenata. Trebali biste znati čitati Python,
pokretati naredbe i prepoznavati MCP alate i JSON objekte. Nije potreban račun u oblaku
ni API ključ modela.

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Objasnite zašto izgubljeni odgovor ne dokazuje da upis nije uspio.
- Razlikujte ključ operacije od ID-ja zahtjeva, zadatka ili tiketa.
- Upotrijebite priložene testove za usporedbu slijepog ponovnog pokušaja s ponovnim pokušajem uz provjeru.
- Odlučite kada uskladiti rezultat, a kada odustati umjesto ponovnog pokušaja.
- Razlikujte oporavak protokola za zadatke, pretplate i napredak od
  oporavka vlastitog sidecara.

## Zašto istek vremena znači „ishod je nepoznat”

Pretpostavimo da klijent pozove `create_support_ticket` s ključem operacije
`op-login-ticket-0001`. Ključ operacije stabilan je identifikator jedne
namjeravane radnje, koji se ponovno koristi ako tu radnju treba ponoviti:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP alat
    participant Store as Trgovina operacija
    participant Tickets as Sustav tiketa

    Client->>Tool: Kreiraj (op-login-ticket-0001)
    Tool->>Store: Preuzmi ključ
    Store-->>Tool: Preuzeto
    Tool->>Tickets: Kreiraj tiket
    Tickets-->>Tool: Potvrđeno T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Pokušaj ponovno isti ključ
    Tool->>Store: Pročitaj zahtjev
    Tool->>Tickets: Pronađi po ključu
    Tickets-->>Tool: Pronađeno T-0001
    Tool->>Store: Spremi verificirani rezultat
    Tool-->>Client: Vrati T-0001
```

Veza ne uspije nakon što je tiket potvrđen, ali prije nego što stigne rezultat.
Klijent zna samo da odgovor nedostaje. Ne zna je li tiket izostao.
Ponovno korištenje ključa operacije omogućuje alatu da pronađe i vrati
`T-0001` umjesto da stvori `T-0002`.

## Što radi pomoćni modul za pouzdanost

Pomoćni modul za pouzdanost je kod aplikacije koji održava stanje oporavka oko
alata. To može biti biblioteka, middleware, usluga s bazom podataka ili jednostavno
dio implementacije alata. Ne mora biti zaseban proces,
i nije dio MCP protokola.

Pomoćni modul ima četiri zadatka:

1. spremiti predviđenu akciju prije poziva vanjskog sustava;
2. dopustiti da samo jedan radnik preuzme tu akciju;
3. zapamtiti dovoljno stanja za oporavak nakon pada; i
4. provjeriti vanjski sustav kada je ishod neizvjestan.

U MCP-u `2026-07-28`, MCP nema
sesiju na razini protokola, pa je ključ operacije običan argument alata
potkrijepljen trajnim stanjem aplikacije. Isti obrazac funkcionira i s ranijim
verzijama MCP-a.

## Četiri ID-a koji rješavaju različite probleme

Ovi identifikatori su povezani, ali nisu zamjenjivi:

| Identifikator | Što identificira | Preživi li ponovni pokušaj? |
| --- | --- | --- |
| JSON-RPC ID | Jedan zahtjev i odgovor | Ne; koristi novi ID zahtjeva |
| MCP Task ID | Jedan dugotrajni zadatak | Da; zadržati za anketiranje |
| Ključ operacije | Jedna predviđena akcija | Da; ponovno ga koristiti za tu akciju |
| Ticket ID | Pohranjeni rezultat | Da; vratiti nakon provjere |

Obavijesti o napretku i kontekst praćenja pomažu promatrati zahtjev.
Otkazivanje traži zaustavljanje rada. Nijedan od njih ne sprječava duplikat tiketa.

## Izgradite zaštitu

Kreirajte ključ operacije prije prvog poziva alata i spremite ga s
tijek rada. Svaki pokušaj stvaranja istog predviđenog tiketa koristi isti ključ:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Drugi predviđeni tiket dobiva novi ključ. U produkciji generirajte neprozirnu,
nepredvidivu vrijednost umjesto unošenja korisničkih podataka u ključ.

Ovdje je predložena definicija MCP alata za adapter oko pomoćnog programa.
Vježba u nastavku poziva obične Python metode; ona ne registrira ovu
definiciju, ne provjerava ove sheme niti izlaže MCP krajnju točku protokola.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Autentificirani identitet pozivatelja dolazi iz konteksta poslužitelja, ne iz
modelom dodanog alata. Ograničite svaku spremljenu operaciju na:

- tog pozivatelja, zakupca ili servisni račun;
- naziv alata i verziju; i
- hash normaliziranih ulaza koji definiraju vanjsku akciju.

Hash ulaza odgovara na jednostavno pitanje: "Zatražuje li ovaj ponovni pokušaj isti
tiket?" Ako ključ već pripada drugom naslovu, odbij poziv.
Vraćanje ranijeg rezultata za promijenjeni ulaz prikrivalo bi grešku u ugovoru.

Spremite zahtjev pomoću jedne atomične operacije baze podataka. "Atomsko" znači da dva radnika
ne mogu obojica vidjeti prazan zapis i postati vlasnici. Zaključavanje lokalno na
procesu nije dovoljno ako druga instanca poslužitelja može primiti ponovni pokušaj.

Tijek rada stvara ključ dok je akcija `planned` (planirana). Primjer zatim
sprema ova stanja:

- `claimed`: jedan radnik je rezervirao operaciju;
- `completed`: sustav tiketa je vratio rezultat; i
- `verified`: čitanje iz sustava tiketa potvrđuje rezultat.

Pad može ostaviti spremljeno stanje na `claimed` čak i nakon što je tiket
kreiran. Svaki nestalan zahtjev tretirajte kao neizvjestan dok ga vanjski dokazi
ne potvrde. Ne pretpostavljajte da `claimed` znači "ništa se nije dogodilo."

## Oporavite se prije nego što pokušate ponovno

Kad poziv alata ne uspije, odlučite što se zna prije slanja drugog vanjskog
zapisa:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Validacija koja ne uspije prije poziva API-ja za tikete predstavlja poznat neuspjeh.
Nemojte ponovno pokušavati s istim nevažećim unosom: najprije ga ispravite. Ako ispravak promijeni
željeni tiket, izradite novi ključ za tu novu radnju.

Ako je zahtjev možda stigao do sustava tiketa, prvo ga uskladite.
Usklađivanje znači usporediti spremljeni zahtjev s ovlaštenim zapisom tiketa.
Vratite postojeći tiket kad se pronađe točno jedan odgovarajući zapis.
Ponovite pokušaj samo kad je tiket nedvojbeno odsutan i ugovor s primateljem
dopušta drugi sigurni pokušaj.

"Nije pronađeno" nije uvijek odlučujuće. Pružatelj s na kraju konzistentnim
pretraživanjem može trebati ograničeno čekanje i dodatnu provjeru. Ako sustav ne može biti
pretražen, daje kontradiktorne rezultate ili ne može sigurno ukloniti duplikate drugog
pokušaja, zaustavite se i prijavite `ishod nepoznat`. Zaustavljanje ovdje se ponekad naziva
"propadanje na zatvoreno": tijek rada odbija nagađati.

## Dokazi, zadaci i otkazivanje

Odgovor alata kaže što je alat izvijestio. Pohranjena kontrolna točka kaže što je
tijek rada zabilježio. Najjači dokaz dolazi od sustava koji posjeduje
rezultat: u ovom primjeru, čitanje iz sustava tiketa koje nalazi točno jedan
odgovarajući tiket.

Uskladite dokaz s rizikom. ID poruke pružatelja može biti dovoljan za
obavijest niskog rizika. Plaćanja, implementacije i destruktivne radnje mogu
trebati status pružatelja, knjigu ili ručni pregled kao dokaz.

Proširenje MCP zadataka nadopunjava ovaj obrazac za dugotrajni rad. ID zadatka
dopušta klijentu da nastavi s anketiranjem nakon prekida veze, ali ne identificira
ili uklanja dupliciranje tiketa samog po sebi. Kada se koriste zadaci, identiteti su povezani
ovako:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Otkazivanje je kooperativno, ne povratak. Tiket se još uvijek može kreirati
nakon potvrde otkazivanja, pa nesiguran rezultat još uvijek treba
usklađivanje.

## Oporavite se od svakog načina čekanja

Sidecar odgovara na jedno pitanje: je li moj upis obavljen? MCP 2026-07-28 daje
klijentu tri druga načina čekanja na dovršetak posla, a svaki od njih zakazuje na drukčiji način. Nijedan
od njih ne odgovara na to pitanje umjesto vas:

| Uzorak | Mehanizam MCP | Tok koji koristi | Tko ga pokreće | Što se događa pri neuspjehu | Što klijent zatim radi | Laboratorij |
| --- | --- | --- | --- | --- | --- | --- |
| **Pokušaj ponovno poslije** | Proširenje Tasks, `io.modelcontextprotocol/tasks`: beta-proširenje koje se uključuje po izboru, a ne dio osnovnog protokola. Poziv vraća ID zadatka koji se provjerava pomoću `tasks/get`. | Ne zadržava se nijedan otvoren. Svako je provjeravanje zaseban zahtjev. | Klijent deklarira proširenje. Poslužitelj odlučuje, za svaki zahtjev, hoće li vratiti zadatak. | Zahtjev za `tasks/cancel` potvrđuje se dok je zadatak još `working`. | Zadrži ID zadatka uz ključ operacije. Nakon otkazivanja uskladi stanje prije ponovnog slanja operacije. | [Laboratorij za Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Reci mi kad se katalog promijeni** | Osnovni `subscriptions/listen`. | Dugotrajni tok odgovora zahtjeva za slušanje. | Klijent, navođenjem vrsta obavijesti koje želi. | Tok završava bez rezultata. Promjena koja se dogodila dok je veza bila prekinuta neće se ponovno poslati. | Ponovno uspostavi slušanje s novim ID-om zahtjeva, a zatim ponovno pročitaj zapis o kojem ovisiš. | [Laboratorij za pretplate](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Reci mi kako napreduje ovaj zahtjev** | Osnovni `notifications/progress` za zahtjev `progressToken`. | Tok odgovora tog zahtjeva. | Klijent, slanjem `progressToken`. Poslužitelj odlučuje hoće li slati izvješća. | Odgovor se izgubi nakon izvršenja upisa. | Pošalji novi zahtjev s novim ID-om zahtjeva i **istim** ključem operacije. | [Laboratorij za pretplate](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Držite ta dva sloja odvojeno:

- **Mehanizmi protokola** odlučuju koji ćete zahtjev, tok ili rukovatelj upotrijebiti sljedeći.
  Izgubljeni odgovor ne može se nastaviti: „Prekinuti tok odgovora gubi zahtjev koji je u tijeku
  zahtjev; klijenti **MUST** ponovno ga poslati kao novi zahtjev s novim
  ID-om zahtjeva” ([zapis promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Da biste nastavili primati promjene nakon prekida toka slušanja, otvarate novi
  a ID zadatka omogućuje vam ponovno slanje upita.
- **Lokalni oporavak sidecara** inženjerska je praksa: ključ operacije,
  atomsko preuzimanje, usklađivanje sa sustavom evidencije i zaustavljanje kada
  ishod nije poznat. Samo ovaj sloj sprječava da ponovni pokušaj stvori
  `T-0002`. Izvodi se u vašem kodu, bez obzira na to što protokol radi.

Tragovi u nastavku potječu iz stvarnih izvođenja laboratorijskih vježbi preko transporta u memoriji, pa
ne prikazuju stvarni prekid mrežne veze. Lekcija o
[strujanju u stvarnom vremenu](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
prikazuje svaki od njih u cijelosti, zajedno s naredbama za njihovo bilježenje i provjeru.
Svaki isječak prikazuje po jedan redak za svaku poruku, s `->` za smjer od klijenta prema poslužitelju, `<-`
za smjer od poslužitelja prema klijentu, `XX` za odgovor koji je testni relej odbacio, a `#` za ono što
je vidjela klijentska aplikacija. U isječcima nisu prikazani `jsonrpc`, metapodaci zahtjeva i
neka polja rezultata; ta lekcija navodi svaki izostavljeni podatak.

### Potvrda otkazivanja nije vraćanje promjena

Iz [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
gdje `<taskId>` maskira nasumični ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Što prikazuje:** poslužitelj je potvrdio otkazivanje, a sljedeći upit i dalje
prikazivao `working`.
[Specifikacija zadataka](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
navodi da status "**MOŽE** ostati `working` (ili neki drugi status koji nije konačan)
nakon potvrde, i **MOŽE** naposljetku dosegnuti konačni status koji nije
`cancelled` ako je posao dovršen prije nego što je otkazivanje moglo stupiti na snagu." Ako
da se radilo o upisu u tiket, i dalje biste ga morali uskladiti.

### Propuštena promjena neće se ponovno izvršiti

Iz [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
nakon veze `A`slušački tok `listen-1` je prekinut:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Što prikazuje:** novi tok ima novi ID i novu potvrdu, ali
zapis upisan dok nijedan tok nije bio otvoren stiže samo putem čitanja.
Obavijest smatrajte naznakom da treba pročitati sustav evidencije, a ne kao promjenski
dnevnik.

### Za izgubljeni odgovor potreban je isti ključ operacije

Iz [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
gdje testni relej odbacuje odgovor na zahtjev s ključem `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Što prikazuje:** ovo je `T-0001` priča u stvarnim MCP porukama. Pisanje
se izvršilo prije nego što se odgovor izgubio. Ponovni pokušaj novi je zahtjev (ID 4) s istim
ključem operacije, pa poslužitelj vraća izvorni ishod umjesto da doda
drugi zadatak. `-32001` predstavlja vlastiti kod vremenskog isteka Python SDK-a, a ne pogrešku specifikacije.

## Pokrenite vježbu ubrizgavanja kvarova

Primjer koristi dvije SQLite datoteke: jedna predstavlja spremište operacija, a
druga predstavlja vanjski sustav tiketa. Ne postoji transakcija koja obuhvaća
obje datoteke. Greška se ubrizgava nakon što je tiket potvrđen, ali prije nego što
pomoćni modul zabilježi završetak.

Izravna Python metoda prihvaća `caller_id` kao zamjenu za autentificirani
kontekst poslužitelja. Nemojte dodavati `caller_id` u modelom upravljanu MCP
shemu ulaza.

Predvidite rezultat prije pokretanja testova:

| Putanja | Rezultat nakon ponovnog pokušaja | Broj tiketa |
| --- | --- | --- |
| Slijepi ponovni pokušaj | Stvara `T-0002` nakon gubitka odgovora za `T-0001` | 2 |
| Zaštićeni pokušaj ponovo | Pronalazi i vraća `T-0001` | 1 |

Instalirajte Python 3.13 s njegovim standardnim `sqlite3` modulom. Iz korijena repozitorija
pokrenite:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

U sustavu Windows iste naredbe rade u PowerShellu; po potrebi zamijenite
`python` s `py -3.13`. Naredba završava s `Ran 6 tests` i `OK`.
Stvara privremene SQLite datoteke i uklanja ih nakon testova.

Ako Python nije pronađen, instalirajte Python 3.13 i ponovno otvorite terminal. Ako
naredba prijavi `No module named 'sqlite3'`, upotrijebite instalaciju Pythona koja
uključuje SQLite. Ako nisu pronađeni testovi, provjerite je li vaš trenutačni direktorij
`08-BestPractices/reliability-sidecars/python` i ponovno pokrenite naredbu.

Šest testova pokazuje da:

1. slijepi pokušaj ponovo stvara duplikat;
2. gubitak odgovora plus ponovno pokretanje vraća jednu kartu iz trajne tvrdnje;
3. verificirani pokušaj ponovo koristi spremljeni rezultat;
4. promijenjeni unos ili suprotni vanjski dokazi su odbijeni;
5. postojeća tvrdnja bez vanjskih dokaza zaustavlja se sigurno; i
6. istovremene tvrdnje dopuštaju jednog vlasnika bez regresije verificiranog rezultata.

Otvorite uzorak:

- [Python implementacija](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministički testovi](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Pratite `test_guarded_retry_reconciles_after_response_loss` u testnoj datoteci:
utvrdite gdje prvi poziv gubi svoj odgovor, gdje ponovno pokrenuti sidecar
ponovno upotrebljava ključ i koje su tvrdnje za broj tiketa i završno stanje. Usporedite
ga s `test_naive_retry_repeats_a_committed_effect`. Zatim objasnite zašto bi novi
ključ za istu radnju poništio zaštitu.

Provjerite svoje objašnjenje: prvi poziv ostavlja trajan `claimed` zapis
nakon što se tiket izradi. Ponovno pokrenuti sidecar pronalazi tiket prema
istom ključu, vraća `T-0001`, i bilježi `verified`; broj tiketa ostaje
jedan. Novi ključ označava drugu operaciju i ne može ponovno dobiti taj rezultat.

Sada pratite `test_existing_claim_without_evidence_does_not_repeat_effect` i
`test_same_key_with_different_input_is_rejected`. Za svaki zabilježite
pohranjeno stanje ili promijenjeni ulaz, iznimku koja se javlja i je li stvorena druga
prijava. Usporedite svoje bilješke s tvrdnjama: nesigurna tvrdnja
dovodi do `OperationInProgress`, promijenjeni ulaz dovodi do `OperationKeyConflict`,
i nijedan slučaj ne opravdava stvaranje dodatne prijave. Test sukoba također
provjerava dovode li neusklađeni vanjski dokazi do `ReconciliationConflict`.

Naposljetku skicirajte kako bi vaša vlastita operacija zapisivanja mogla potražiti odredišni
zapis pomoću ključa operacije. Ako odredište ne može utvrditi je li
izvršilo radnju, opišite kako ćete operateru prikazati neizvjestan ishod
umjesto da nagađate.

Uzorak namjerno izostavlja zakasnjele najmove za tvrdnje. Politika preuzimanja u produkciji
zahtijeva ograničen najam, atomski prijenos vlasništva i još jednu vanjsku
provjeru prije izvršavanja.

## Neobavezna implementacija zajednice

Agent Enhancer Utilities je jedna zajednička implementacija
ovog aplikacijskog obrasca na razini. Njegov planer odabire pristup oporavku, dok njegova
kontrolna točka bilježi stanja tvrdnji i nesigurnih rezultata. Alat domene ili MCP
poslužitelj i dalje izvodi i verificira stvarnu radnju. Ova usluga nije dio
MCP specifikacije i nije potrebna za ovu lekciju.

| Koncept lekcije | Dio Agent Enhancer | Važno ograničenje |
| --- | --- | --- |
| Plan oporavka | `workflow-guard-planner` | Ne poziva alat domene |
| Tvrdnja i oporavak | `workflow-checkpoint` | `external_proof` ostaje `false` |
| Točno ponavljanje sidecara | `lab.invoke_tool` | Koristi zaseban ključ idempotencije |
| Verificirajte stvarnu radnju | Pretraživanje/povratak odredišta | Posjeduje ga domena MCP |

Za točan pokušaj ponovo jednog poziva sidecara, `lab.invoke_tool` prihvaća vanjski
`idempotency_key`. Taj ključ identificira pozivanje sidecara; nije poslovni
`operation_key` koji se koristi za kartu.

Oznaka javnog ugovora i opcionalni primjer s mrežom dostupni su
ovdje:

- [Ugovor o pouzdanosti Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner i primjer lažne domene](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Ove poveznice ilustriraju aplikacijski obrazac. Ne tvrde da
hostirana usluga udovoljava MCP `2026-07-28`, a stanje kontrolne točke nikada ne služi
kao vanjski dokaz karte.

## Kontrolni popis za produkciju

- [ ] Izradite i spremite ključ operacije prije prvog vanjskog pokušaja.
- [ ] Povežite ključ s pozivateljem, verzijom alata i normaliziranim hashom unosa.
- [ ] Odbacite promijenjeni unos pod postojećim ključem.
- [ ] Dopustite jednog vlasnika s atomskom operacijom zajedničke pohrane.
- [ ] Proslijedite ključ nižem pružatelju usluge kada on podržava idempotenciju.
- [ ] Pomirite nesigurne rezultate prije drugog zapisa.
- [ ] Čuvajte verificirane rezultate i dokaze tijekom cijelog vremenskog okvira ponovnog pokušaja.
- [ ] Zaustavite se na pregled kada se vanjski rezultat ne može sigurno utvrditi.

## Sažetak i sljedeći koraci

Istek vremena ostavlja ishod pisanja nepoznatim. Zadržite ključ operacije stabilnim,
provjerite zapis odredišta i zaustavite se ako dokazi nedostaju ili su
u proturječju. Lokalni primjer demonstrira oporavak aplikacije, a ne MCP
krajnju točku ili cjelovitu implementaciju za produkciju.

Prethodno: [Najbolje prakse za razvoj MCP-a](../README.md).
Sljedeće: [Studije slučaja](../../09-CaseStudy/README.md).

## Reference

- [Specifikacija MCP-a `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` smjernice za alate](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Proširenje MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` pretplate](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` otkazivanje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` zapis promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specifikacija JSON-RPC-a 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->