# Spracovanie údajov v reálnom čase cez MCP

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustiteľné príklady používajú Python **3.13.17** a `mcp` **2.3.0** zo súboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Broker je služba, ktorá prijíma a distribuuje udalosti medzi aplikáciami.
Predplatné Pulsar určuje, ako si spotrebitelia rozdeľujú správy a potvrdzujú ich prijatie.
Udalosti odosielané serverom (SSE) umožňujú serveru odosielať udalosti cez HTTP.

## Ciele vzdelávania

- Rozlíšiť streamovanie údajov brokera od streamovania odpovedí MCP.
- Spracovať ohraničenú dávku udalostí s priebehom špecifickým pre danú požiadavku.
- Uplatniť pravidlá pre spätný tlak, zrušenie, poradie a opakované prehratie.
- Vybrať medzi identifikátorom úlohy, predplatným a priebehom požiadavky a
  obnoviť činnosť po zlyhaní každého z nich.
- Navrhnúť integráciu Kafka//Pulsar za interoperabilným koncovým bodom MCP.

## Spustenie príkladu

Začnite súborom `stream_observations` v
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Spracuje 1 až 10
syntetických pozorovaní, po každom odošle informáciu o priebehu a vráti konečný
štruktúrovaný výsledok. Syntetické hodnoty sú explicitné testovacie dáta, nie
produkčná náhradná možnosť pre prípad zlyhania brokera.

Zo súboru `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Test volá oficiálny SDK, overuje poradie pozorovaní a tri
aktualizácie priebehu a kontroluje konečný `resultType: "complete"`.
Vo výstupe klienta hľadajte výsledok obsahujúci tri pozorovania s hodnotami
poradia `0`, `1`a `2`. Ak import Pythonu zlyhá, aktivujte
prostredie z [nastavenia modulu](../README.md#run-and-validate).
Adaptér [frontu](../../../../05-AdvancedTopics/samples/queue_transport.py) predvádza ohraničené
jednosprávové fronty a deterministické vyčistenie prenosu.

## Tri rôzne streamy

| Stream | Účel | Životnosť |
| --- | --- | --- |
| Téma brokera | Trvalé udalosti a kontrolné body | Nezávislá od MCP |
| Odpoveď nástroja/priebeh | Nahlásiť prácu vykonanú v rámci jednej operácie | Táto požiadavka |
| `subscriptions/listen` | Oznámenia o zmenách so súhlasom na ich prijímanie | Jeden stream POST |

Neposielajte ľubovoľnú telemetriu ako oznámenia MCP o zmenách zdrojov ani nenechávajte
požiadavku nástroja otvorenú donekonečna ako všeobecné predplatné brokera. Sprístupnite ohraničené
dotazy, snímky alebo úchyty kurzora vytvorené serverom, ktoré vyhovujú danej
aplikácii. Úchyty musia mať platnosť, ktorú možno odvolať, a pri každom použití sa musí overiť oprávnenie.

MCP nemá inicializáciu ani protokolovú reláciu platnú pre celé pripojenie. Pri prerušení
streamu odpovede sa stratí požiadavka prebiehajúca v danom okamihu; súčasný Streamable HTTP sa
neobnovuje pomocou ID udalostí SSE ani `Last-Event-ID`. Kurzor aplikácie môže
podporovať zámerné opakované prehratie, ale nejde o obnoviteľnosť prenosu.

## Opýtaj sa znova neskôr, povedz mi, keď sa to zmení, alebo mi povedz, ako to prebieha

Keď klient nemôže jednoducho počkať na odpoveď, kladie jednu z troch
otázok. MCP 2026-07-28 odpovedá na každú z nich iným mechanizmom a každý
z nich zlyháva inak. Vyberajte podľa toho, na čo sa pýtate, nie podľa slova
„streamovanie“:

| Vzor | Mechanizmus MCP | Použitý stream | Kto ho spúšťa | Čo sa stane pri zlyhaní | Čo urobí klient ďalej | Cvičenie |
| --- | --- | --- | --- | --- | --- | --- |
| **Opýtaj sa znova neskôr** | Rozšírenie Tasks, `io.modelcontextprotocol/tasks`. Ide o rozšírenie Beta, ktoré si výslovne aktivujete, nie o súčasť základného protokolu. Volanie vráti identifikátor úlohy; potom použijete `tasks/get`, `tasks/update`, a `tasks/cancel`. | nič nezostáva otvorené. Každé zisťovanie stavu je krátka požiadavka s vlastnou odpoveďou. | Klient deklaruje rozšírenie. Server rozhoduje pri každej požiadavke, či vráti identifikátor. | Volanie iného klienta `tasks/get` dostane `-32602`. `tasks/cancel` sa potvrdí, aj keď úloha stále `working`. | Uložte ID úlohy do trvalého úložiska a zisťujte stav v intervale `pollIntervalMs` až kým úloha nedosiahne konečný stav. | [Cvičenie s úlohami](../mcp-tasks/README.md#run-the-lab) |
| **Povedz mi, keď sa katalóg zmení** | Základný protokol `subscriptions/listen`, s filtrami, ako napríklad `toolsListChanged` alebo `resourceSubscriptions`, potvrdením a oznámeniami označenými ID predplatného. | Vlastný dlhodobý stream odpovede požiadavky na počúvanie. | Klient tým, že uvedie typy oznámení, ktoré chce prijímať. | Stream sa ukončí bez `subscriptions/listen` výsledku. Zmena uskutočnená počas jeho výpadku sa spätne neprehrá. | Znova začnite počúvať s novým ID požiadavky, počkajte na nové potvrdenie a potom znova načítajte údaje, od ktorých závisíte. | [Cvičenie s predplatnými](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Povedz mi, ako prebieha táto požiadavka** | Základný protokol `notifications/progress`, spárovaný s `progressToken` odoslaným požiadavkou v `_meta`. | Stream odpovede tejto jednej požiadavky. | Klient odoslaním `progressToken`. Server rozhoduje, či bude priebeh oznamovať. | Odpoveď sa stratí po dosiahnutí priebehu 2 z 2. Nič neobnoví stream ani znova nedoručí odpoveď. | Znova načítajte údaje, aby ste zistili výsledok, alebo odošlite novú požiadavku s novým ID požiadavky. Pri zápise odošlite kľúč operácie. | [Cvičenie s predplatnými, streamovanie volaní](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Môžete ich používať spolu. V cvičení s predplatnými zostáva stream počúvania otvorený
počas volania nástroja, ktorý oznamuje priebeh, a klient tieto dve veci rozlišuje
pomocou `subscriptionId` a `progressToken`.

### Zachyťte a skontrolujte trasovania

Každé trasovanie zlyhania nižšie pochádza zo skutočného spustenia vlastného serverového kódu cvičení,
nie z ručne vytvoreného príkladu. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) spustí
každý scenár v samostatnom procese Pythonu, zaznamená každú správu a vyvolá
jedno zlyhanie. Spustite príkaz `05-AdvancedTopics/mcp-realtimestreaming/traces`:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` opätovne spustí obe cvičenia a porovná nové zachytenie s uloženými
testovacími dátami. Vypíše `Checked 3 fixtures: a fresh capture of each lab matches.`
Spustite skript bez `--check` ak nechcete po zmene cvičenia prepísať testovacie dáta.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) číta iba uložené testovacie dáta, takže
nepotrebuje sieť. Končí výsledkom `Ran 19 tests` a `OK`, pričom každý test je
pomenovaný podľa tvrdenia, ktoré overuje, napríklad
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Každý úryvok je skrátený na jeden riadok pre každú správu:

- `->` označuje smer od klienta k serveru, `<-` označuje smer od servera ku klientovi a `XX` označuje správu servera,
  ktorú testovacie sprostredkovanie zahodilo.
- `#` riadky ukazujú, čo videla aplikácia klienta, alebo krok vykonaný v cvičení.
- V úryvkoch chýba `jsonrpc`, verzia protokolu pre danú požiadavku, `_meta` (informácie o klientovi a jeho možnostiach
  a), rady pre vyrovnávaciu pamäť, TTL, časové značky úloh,
  `isError: false`, obsah `type`a `uri` a `mimeType` vo výsledkoch
  čítania. Vynechané sú aj výmeny `server/discover` a `tools/list`
  . Zostávajú zachované `progressToken` a ID predplatného. Testovacie dáta
  obsahujú každú správu a `test_readme_excerpts_come_from_the_fixtures`
  porovnáva s nimi každý riadok úryvku.

### Trasovanie zlyhania: opýtaj sa znova neskôr

Zdroj: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
zachytené z [cvičenia Python Tasks](../mcp-tasks/solution/python/README.md)
cez Streamable HTTP v pamäti. Každá dvojica `->` a `<-` predstavuje jedno volanie POST a jeho
odpoveď HTTP. Alice a Bob sú samostatní klienti s vlastnými nositeľskými
tokenmi, takže každý začína ID požiadavky 1 a `server/discover`. `<taskId>`
nahrádza náhodné ID úlohy, pričom testovacie dáta nikdy nezaznamenávajú hlavičku `Authorization`
.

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

**Čo ukazuje:** identifikátor úlohy nie je prihlasovací údaj a potvrdenie zrušenia
neznamená koniec práce. Bobovi je prístup odmietnutý a úloha Alice zostáva
v stave `working` až do neskoršieho zisťovania stavu, ktoré ukáže `cancelled`.

V odpovedi `tasks/get` , `resultType: "complete"` opisuje samotnú odpoveď,
zatiaľ čo `status` opisuje úlohu. Tieto pravidlá pochádzajú zo špecifikácie
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Zrušenie úlohy](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „V prípade úspechu server **MUSÍ** potvrdiť požiadavku prázdnym
  výsledkom.“ Pozorovateľný stav úlohy "**MÔŽE** zostať `working` (alebo v inom
  nekoncovom stave) po potvrdení.“ „Zrušenie je
  **kooperatívne**: . Požiadavka signalizuje zámer a server rozhoduje, či
  a kedy mu vyhovie.“
- [Bezpečnostné hľadiská](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Servery **MUSIA** pri každej požiadavke súvisiacej s úlohou vykonať overenie totožnosti a oprávnení,
  aby sa uistili, že klient má povolenie pristupovať k
  úlohe.“
- [Zisťovanie stavu úlohy](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Klienti **BY MALI** ukladať ID úloh do trvalého úložiska, aby zisťovanie stavu mohlo
  pokračovať po páde alebo reštarte.“

V prípade neplatného alebo neexistujúceho `taskId`špecifikácia v časti
[chýb protokolu](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
uvádza: „Servery **MUSIA** vrátiť túto chybu pre `tasks/get`“, čo znamená `-32602`. Špecifikácia
nedefinuje chybu pre úlohu patriacu inému klientovi. Vrátenie rovnakej
`-32602` chyby je v cvičení
[bezpečnostnou praxou](../mcp-tasks/README.md#practice-in-this-lab), takže volajúci nemôže
zistiť, či úloha niekoho iného existuje. Špecifikácia tiež umožňuje klientovi prestať
zisťovať stav po zavolaní `tasks/cancel`. Ak vám na výsledku záleží, pokračujte v zisťovaní stavu: práca sa stále môže dokončiť ako
stav `completed`.

### Trasovanie zlyhania: povedz mi, keď sa katalóg zmení

Zdroj:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
zachytené z [cvičenia s predplatnými](../../03-GettingStarted/19-subscriptions/README.md)
cez streamy SDK v pamäti, ktoré prenášajú rovnaké správy ako
stdio. `A`, `writer`, a `B` predstavujú tri klientské pripojenia k jednému serveru a
jednej tabuli. ID požiadaviek vytvára samotný SDK a nič nie je maskované.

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

**Čo ukazuje:** nový stream počúvania dostane nové ID a nové
potvrdenie, ale nie zmenu, ktorú zmeškal. Klient sa o nej dozvie
`Missed during disconnect` iba opätovným načítaním tabule, ktorej verzia sa zmenila
z 0 na 1.

Tieto pravidlá pochádzajú zo stránky
[Predplatné](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Potvrdenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Server **MUSÍ** odoslať `notifications/subscriptions/acknowledged` ako prvú správu obsahujúcu ID predplatného v
  rámci `_meta` pod
  `io.modelcontextprotocol/subscriptionId`".
- [Plynulé ukončenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  transport, ktorý sa ukončí bez výsledku dokončenia, „signalizuje
  neočakávané odpojenie, ktoré klient **MÔŽE** považovať za dôvod na
  opätovné pripojenie.“ Pri stdio „klient **MUSÍ** znova odoslať `subscriptions/listen` na
  obnovenie svojich predplatných — server medzi opätovnými pripojeniami
  nezachováva stav predplatného.“

Nový stream nedoručí zmeškanú zmenu znova, takže opätovné načítanie po
novom potvrdení je spôsob, ako klient zachytí aktuálny stav. Cvičenie sa prihlási na odbery aktualizácií jedného
zdroja. Filtre `toolsListChanged`, `promptsListChanged`, a
`resourcesListChanged` používajú rovnaký stream počúvania, potvrdenie a
obnovenie, ale toto trasovanie ich netestuje.

### Trasovanie zlyhania: povedz mi, ako prebieha táto požiadavka

Zdroj: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
zachytené z `import_tasks` a `add_task` nástrojov v cvičení s predplatnými cez
rovnaké streamy v pamäti. Pripojenie `C` už má otvorený stream počúvania
`listen-1` . Sprostredkovanie zahodí dve odpovede: `import_tasks` výsledok po
oboch oznámeniach o priebehu a odpoveď na požiadavku s kľúčom `add_task`. Následne SDK po uplynutí
jednosekundového časového limitu oznámi `-32001`.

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

**Čo ukazuje:** priebeh dosiahol hodnotu 2 z 2, ale odpoveď nikdy neprišla, takže
priebeh informoval klienta o tom, že sa pracuje, nie o tom, ako sa práca skončila. Klient
zistí výsledok importu prečítaním a zopakuje zápis ako novú požiadavku
(ID 4, nie 3) s rovnakým kľúčom operácie, ktorú server nevykoná
dvakrát.

Tieto pravidlá vychádzajú zo špecifikácie:

- [Zoznam zmien, zásadná zmena 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Oznámenia viazané na požiadavku, ako napríklad `notifications/progress` a
  `notifications/message` naďalej prichádzajú v rámci streamu odpovede na
  požiadavku, ktorej sa týkajú, nie v rámci `subscriptions/listen` streamu.“
- [Zoznam zmien, zásadná zmena 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Pri poškodení streamu odpovede sa stratí práve spracúvaná požiadavka; klienti **MUSIA**
  odoslať ju znova ako novú požiadavku s novým ID požiadavky.“
- [Priebeh](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Oznámenia o priebehu **SA MUSIA** po dokončení zastaviť.“
- [Zrušenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pri použití stdio „Klient **MUSÍ** odoslať oznámenie s odkazom na `notifications/cancelled`
  ID požiadavky.“ Pri Streamable HTTP je „zatvorenie streamu odpovede
  SSE signálom na zrušenie.“

V týchto prúdoch v pamäti, rovnako ako pri stdio, zdieľajú aktualizácia počúvania a priebeh
jeden kanál; `subscriptionId` a `progressToken` udržiavajú ich oddelené. Pri
Streamable HTTP by priebeh putoval cez vlastný stream SSE v rámci `tools/call` požiadavky POST.
odpovede. `-32001` je kód časového limitu v SDK Pythonu, nie chyba špecifikácie:
zoznam zmien ponecháva `-32000` na `-32019` určení implementáciou. Argument
`operation_key` je technická prax tohto laboratória, nie vlastnosť protokolu
; pozri [doplnkové komponenty na zvýšenie spoľahlivosti](../../08-BestPractices/reliability-sidecars/README.md).

## Pripojenie Kafka alebo Pulsar za nástroj

Ponechajte štandardný server MCP ako verejné rozhranie a interne použite konzumenta
pre Kafka definujte autorizáciu tém/a oddielov,
vlastníctvo skupín konzumentov, potvrdzovanie offsetov a spracovanie duplikátov. Pre Pulsar
definujte typ odberu, potvrdenia, záporné potvrdenia a
zásady opätovného doručovania. Nedovoľte, aby téma alebo odber zadané modelom obišli
zoznam povolených hodnôt.

Obmedzte interné fronty a namiesto neobmedzeného využívania pamäte použite riadenie spätného tlaku.
Prenášajte termíny a zrušenie a zatvárajte konzumentov pri
čistení životného cyklu. Oddeľte potvrdenie prijatia od úspešného spracovania.
Bezpečný kontrolný bod zaznamenajte až po splnení aplikačnej invarianty.
Ani MCP, ani broker automaticky nezaručujú vykonanie vedľajšieho účinku presne raz.

Pri IoT používajte čas udalosti a počítajte s oneskorenými údajmi. Pri finančných alebo prevádzkových
rozhodnutiach nestotožňujte nízku latenciu so správnosťou; definujte pravidlá pre zastarané údaje a
udalosti mimo poradia. Pri analytike oddeľte opätovné prehrávanie/a spätné dopĺňanie údajov
od interaktívnych požiadaviek a chráňte zdieľané kvóty.

## Overenie a dôkazy o obmedzeniach

Nahraďte syntetický generátor pozorovaní brokerom, ktorý spravujete, a zachovajte pritom
obmedzené rozhranie nástroja. Testujte duplicitné a nesprávne zoradené udalosti, zlyhanie konzumenta,
expirovaný kurzor, zrušenie a plnú internú frontu. Merajte
aj celkový vek udalostí, nielen latenciu požiadaviek.

Lokálny príklad overuje hranicu MCP; nedokazuje živé
Kafka/ani pripojenie k Pulsar, trvalé prehrávanie, nasadenie v cloude, priepustnosť ani úplnú
platformu na spracovanie udalostí. Overte ich pomocou pripravených brokerov.

Záznamy zlyhaní používajú prenosy v pamäti a falošné hodiny. Neukazujú
skutočné prerušenie siete, poškodenie streamu odpovede Streamable HTTP uprostred
priebehu ani laboratórium# C Tasks.

## Kontrola a zhrnutie

Je stream priebehu z jedného volania nástroja trvalým odberom brokera?
Nie. Patrí k danej požiadavke; trvalé prehrávanie a kontrolné body sú samostatné
záležitosti aplikácie a brokera. Lokálny príklad spracuje obmedzenú
syntetickú dávku, nie živé udalosti.

Server potvrdil váš `tasks/cancel`. Skončila sa práca? Nie
nevyhnutne. Zrušenie je kooperatívne, preto pokračujte v zisťovaní stavu, ak na výsledku
záleží. A ak sa váš stream počúvania preruší, pripojte sa znova a znovu načítajte údaje: nový
stream neprehrá to, čo ste zmeškali.

## Čo ďalej

**Predchádzajúce:** [vyhľadávanie na webe](../web-search-mcp/README.md) ·
**Nasledujúce:** [vyhľadávanie na webe v reálnom čase](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->