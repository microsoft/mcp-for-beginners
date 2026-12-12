# Spracúvajte údaje v reálnom čase prostredníctvom MCP

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustiteľné príklady používajú Python **3.13.17** a `mcp` **2.3.0** zo súboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte si [lokálne testovacie prostredie](../README.md#run-and-validate).
Broker je služba, ktorá prijíma a distribuuje udalosti medzi aplikáciami.
Predplatné Pulsar určuje, ako si spotrebitelia rozdeľujú správy a potvrdzujú ich spracovanie.
Udalosti odosielané serverom (SSE) sú spôsob, akým server odosiela udalosti cez HTTP.

## Ciele vzdelávania

- Rozlišovať streamovanie údajov brokerom od streamovania odpovedí MCP.
- Spracovať ohraničenú dávku udalostí s priebehom viazaným na požiadavku.
- Uplatňovať pravidlá spätného tlaku, zrušenia, usporiadania a prehrávania.
- Vybrať medzi identifikátorom úlohy, predplatným a priebehom požiadavky a
  zotaviť sa zlyhaním každého z nich.
- Navrhnúť integráciu Kafka/Pulsar za interoperabilným koncovým bodom MCP.

## Spustenie príkladu

Začnite súborom `stream_observations` v
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Spracuje 1 až 10
syntetických pozorovaní, oznámi priebeh po každom z nich a vráti konečný
štruktúrovaný výsledok. Syntetické hodnoty sú explicitné testovacie údaje, nie
náhradné riešenie pre produkčné prostredie pri zlyhaní brokera.

Zo súboru `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Test volá cez oficiálnu súpravu SDK, overuje poradie pozorovaní a tri
aktualizácie priebehu a kontroluje konečný `resultType: "complete"`.
Vo výstupe klienta hľadajte výsledok obsahujúci tri pozorovania s hodnotami
sekvencie `0`, `1`, a `2`. Ak import Pythonu zlyhá, aktivujte
prostredie podľa pokynov na nastavenie [modulu](../README.md#run-and-validate).
Adaptér [frontu](../../../../05-AdvancedTopics/samples/queue_transport.py) predvádza ohraničené
fronty s jednou správou a deterministické vyčistenie prenosu.

## Tri rôzne streamy

| Stream | Účel | Životnosť |
| --- | --- | --- |
| Téma brokera | Trvalé udalosti a kontrolné body | Nezávislá od MCP |
| Priebeh odpovede nástroja/priebehu | Oznamuje prácu vykonávanú v rámci jednej operácie | Táto požiadavka |
| `subscriptions/listen` | Oznámenia o zmenách po prihlásení | Jeden stream POST |

Neposielajte ľubovoľnú telemetriu ako oznámenia o zmenách zdrojov MCP ani nenechávajte
požiadavku nástroja otvorenú donekonečna ako všeobecné predplatné brokera. Poskytujte ohraničené
dotazy, snímky alebo úchyty kurzorov vytvorené serverom, ktoré vyhovujú
aplikácii. Úchyty musia mať platnosť, dať sa zrušiť a pri každom použití sa musí overiť oprávnenie.

MCP nemá inicializáciu platnú pre celé pripojenie ani protokolovú reláciu. Narušený
stream odpovede spôsobí stratu prebiehajúcej požiadavky; aktuálny Streamable HTTP nepodporuje
obnovenie cez ID udalostí SSE ani cez `Last-Event-ID`. Kurzor aplikácie môže
podporovať zámerné prehrávanie, ale nejde o obnoviteľnosť prenosu.

## Spýtaj sa znova neskôr, daj mi vedieť, keď sa to zmení, alebo mi povedz, ako to prebieha

Keď klient nemôže jednoducho čakať na odpoveď, kladie jednu z troch
otázok. MCP 2026-07-28 odpovedá na každú z nich iným mechanizmom a každý
z nich zlyháva inak. Vyberajte podľa otázky, ktorú kladiete, nie podľa slova
„streamovanie“:

| Vzor | Mechanizmus MCP | Použitý stream | Kto ho spúšťa | Čo sa stane pri zlyhaní | Čo klient urobí ďalej | Laboratórna úloha |
| --- | --- | --- | --- | --- | --- | --- |
| **Spýtaj sa znova neskôr** | Rozšírenie Tasks, `io.modelcontextprotocol/tasks`. Ide o rozšírenie Beta, ktoré si môžete zapnúť, nie o súčasť základného protokolu. Volanie vráti úchyt úlohy; potom použijete `tasks/get`, `tasks/update`, a `tasks/cancel`. | nič nezostáva otvorené. Každé zisťovanie stavu je krátka požiadavka s vlastnou odpoveďou. | Klient deklaruje rozšírenie. Server pri každej požiadavke rozhoduje, či vráti úchyt. | Požiadavka iného volajúceho na `tasks/get` dostane odpoveď `-32602`. Požiadavka na `tasks/cancel` sa potvrdí, kým úloha stále `working`. | Uložte ID úlohy do trvalého úložiska a zisťujte jej stav v intervale `pollIntervalMs` kým úloha nedosiahne koncový stav. | [Laboratórna úloha Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Daj mi vedieť, keď sa katalóg zmení** | Základná súčasť protokolu `subscriptions/listen`, s filtrami, ako sú `toolsListChanged` alebo `resourceSubscriptions`, potvrdenie a oznámenia označené ID predplatného. | Vlastný dlhodobo otvorený stream odpovede požiadavky na počúvanie. | Klient tým, že uvedie typy oznámení, ktoré chce dostávať. | Stream sa ukončí bez `subscriptions/listen` výsledku. Zmena, ku ktorej dôjde počas jeho nefunkčnosti, sa neprehrá. | Znova počúvajte s novým ID požiadavky, počkajte na nové potvrdenie a potom znovu načítajte údaje, od ktorých závisíte. | [Laboratórna úloha Predplatné](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Povedz mi, ako táto požiadavka prebieha** | Základná súčasť protokolu `notifications/progress`, spárovaná s `progressToken` odoslaným požiadavkou v `_meta`. | Stream odpovede tejto jednej požiadavky. | Klient odoslaním `progressToken`. Server rozhoduje, či bude priebeh oznamovať. | Odpoveď sa stratí po dosiahnutí priebehu 2 z 2. Stream sa neobnoví a odpoveď sa znova nedoručí. | Znova načítajte údaje, aby ste zistili výsledok, alebo odošlite novú požiadavku s novým ID požiadavky. Pri zápise odošlite kľúč operácie. | [Laboratórna úloha Predplatné, stream volania](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Môžete ich použiť spoločne. Laboratórna úloha predplatného udržiava otvorený stream počúvania
počas volania nástroja, ktorý oznamuje priebeh, a klient tieto dve veci rozlišuje
pomocou `subscriptionId` a `progressToken`.

### Zachytenie a kontrola stôp

Každá nižšie uvedená stopa zlyhania pochádza zo skutočného behu vlastného kódu servera v laboratórnych úlohách,
nie z ručne vytvoreného príkladu. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) spúšťa
každý scenár v samostatnom procese Pythonu, zaznamenáva každú správu a vyvolá
jedno zlyhanie. Spustite `05-AdvancedTopics/mcp-realtimestreaming/traces`, aby ste:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` znova spustili obe laboratórne úlohy a porovnali nové zachytenie s uloženými
testovacími údajmi. Vypíše `Checked 3 fixtures: a fresh capture of each lab matches.`
Skript spustite bez `--check` ak chcete po zmene laboratórnej úlohy prepísať testovacie údaje.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) číta iba uložené testovacie údaje, takže
nepotrebuje sieť. Končí s `Ran 19 tests` a `OK`, pričom každý test je
pomenovaný podľa tvrdenia, ktoré overuje, napríklad
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Každý úryvok je skrátený na jeden riadok na správu:

- `->` označuje smer od klienta k serveru, `<-` označuje smer od servera ku klientovi a `XX` je správa servera,
  ktorú testovací sprostredkovateľ zahodil.
- `#` Riadky ukazujú, čo videla aplikácia klienta, alebo krok, ktorý vykonala laboratórna úloha.
- Z úryvkov sú vynechané `jsonrpc`, protokolová verzia platná pre každú požiadavku, `_meta` (informácie o klientovi a jeho možnostiach
  a), rady pre vyrovnávaciu pamäť, TTL, časové značky úloh,
  `isError: false`, obsah `type`a zdrojové `uri` a `mimeType` vo výsledkoch čítania. Vynechané sú aj výmeny
  a `server/discover` . Zachované sú `tools/list`
  a ID predplatného. Testovacie údaje `progressToken` obsahujú všetky správy a
  porovná každý riadok úryvku s nimi. `test_readme_excerpts_come_from_the_fixtures`
  a

### Stopa zlyhania: spýtaj sa znova neskôr

Zdroj: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
zachytený v [laboratórnej úlohe Python Tasks](../mcp-tasks/solution/python/README.md)
cez Streamable HTTP v pamäti. Každá dvojica `->` a `<-` predstavuje jednu požiadavku POST a jej
odpoveď HTTP. Alice a Bob sú samostatní klienti s vlastnými nositeľskými
tokenmi, takže každý z nich začína s ID požiadavky 1 a `server/discover`. `<taskId>`
nahrádza náhodné ID úlohy; testovacie údaje nikdy nezaznamenávajú hlavičku `Authorization`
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

**Čo ukazuje:** úchyt úlohy nie je prihlasovací údaj a potvrdenie zrušenia
neznamená koniec práce. Bobovi je prístup odmietnutý a úloha Alice zostáva
v stave `working` až kým neskoršie zisťovanie stavu neukáže `cancelled`.

V `tasks/get` odpovedi `resultType: "complete"` opisuje samotnú odpoveď,
a `status` opisuje úlohu. Tieto pravidlá pochádzajú zo špecifikácie
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Zrušenie úlohy](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „V prípade úspechu server **MUSÍ** potvrdiť požiadavku prázdnym
  výsledkom.“ Pozorovateľný stav úlohy "**MÔŽE** zostať `working` (alebo byť v inom
  stave, ktorý nie je koncový) aj po potvrdení.“ „Zrušenie je
  **kooperatívne**: Požiadavka signalizuje zámer a server rozhoduje, či
  a kedy mu vyhovie.“
- [Bezpečnostné aspekty](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Servery **MUSIA** pri každej požiadavke súvisiacej s úlohou vykonať autentifikáciu a autorizáciu
  a overiť, či má klient oprávnenie pristupovať k
  úlohe.“
- [Zisťovanie stavu úlohy](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Klienti **BY MALI** ukladať ID úloh do trvalého úložiska, aby bolo možné v zisťovaní stavu
  pokračovať po zlyhaní alebo reštarte.“

V prípade neplatnej alebo neexistujúcej `taskId`úlohy špecifikácia v časti
[Chyby protokolu](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
uvádza: „Servery **MUSIA** vrátiť túto chybu pre `tasks/get`“, čo znamená `-32602`. Špecifikácia
nedefinuje chybu pre úlohu iného volajúceho. Vrátenie tej istej
`-32602` chyby je
[postupom](../mcp-tasks/README.md#practice-in-this-lab)laboratórnej úlohy, aby volajúci nemohol zistiť, či úloha niekoho iného existuje. Špecifikácia klientovi tiež umožňuje prestať zisťovať stav po zavolaní
. Ak vám na výsledku záleží, pokračujte v zisťovaní stavu: práca sa stále môže dokončiť ako
. `tasks/cancel`Stopa zlyhania: daj mi vedieť, keď sa katalóg zmení
Zdroj: `completed`.

### subscriptions-catalog-changes.json

zachytený z
[laboratórnej úlohy predplatného](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
cez streamy v pamäti oficiálnej súpravy SDK, ktoré prenášajú rovnaké správy ako [stdio.](../../03-GettingStarted/19-subscriptions/README.md)
, a
predstavujú tri klientské pripojenia k jednému serveru a `A`, `writer`jednej tabuli. ID požiadaviek vytvára samotná súprava SDK a nič sa nezakrýva. `B` Čo ukazuje
nový stream počúvania dostane nové ID a nové potvrdenie, ale nie zmenu, ktorú klient zmeškal. Klient sa o nej dozvie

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

**iba opätovným načítaním tabule, ktorej revízia sa zmenila z:** 0 na revíziu 1.
Tieto pravidlá pochádzajú zo stránky
`Missed during disconnect` Predplatné
:

Potvrdenie
[„Server](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
MUSÍ

- [odoslať](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  ako prvú správu s ID predplatného v **rámci** Graceful closure `notifications/subscriptions/acknowledged` preprave, ktorá sa ukončí bez výsledku dokončenia, „čo signalizuje neočakávané
  odpojenie, ktoré klient `_meta` MÔŽE
  `io.modelcontextprotocol/subscriptionId`".
- [považovať za dôvod na](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  opätovné pripojenie.“ Pri stdio „klient
  MUSÍ **znova odoslať** na
  opätovné vytvorenie predplatných — server si medzi opätovnými pripojeniami neuchováva stav **predplatného.“** Na novom streame sa zmeškaná zmena znova nedoručí, takže klient sa dobehne opätovným načítaním údajov po novom potvrdení. Laboratórna úloha odoberá aktualizácie jedného zdroja. `subscriptions/listen` Filtre zdrojov
  a
  používajú rovnaký stream počúvania, potvrdenie a mechanizmus obnovy, no táto stopa ich netestuje.

Stopa zlyhania: povedz mi, ako táto požiadavka prebieha
Zdroj:
progress-request-status.json `toolsListChanged`, `promptsListChanged`zachytený z
`resourcesListChanged` nástrojov laboratórnej úlohy predplatného cez
rovnaké streamy v pamäti. Pripojenie

### už má otvorený stream počúvania

. Sprostredkovateľ zahodí dve odpovede: [výsledok po](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
oboch oznámeniach o priebehu a odpoveď na požiadavku s kľúčom `import_tasks` . Jednosekundové časové obmedzenie súpravy SDK potom oznámi `add_task` Čo ukazuje
priebeh dosiahol 2 z 2, ale odpoveď nikdy neprišla, takže `C` výsledok
`listen-1` sa stratil. `import_tasks` pokračuje
ukončení ako `add_task`zrušená
nebola doručená `-32001`.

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

**Výsledok:** sa stratil.
priebeh informoval klienta, že práca prebieha, nie ako sa skončila. Klient
zistí výsledok importu prečítaním a zopakuje zápis ako novú požiadavku
(ID 4, nie 3) s rovnakým kľúčom operácie, ktorý server neuplatní
dvakrát.

Tieto pravidlá vychádzajú zo špecifikácie:

- [Záznam zmien, zásadná zmena 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Oznámenia viazané na požiadavku, ako napríklad `notifications/progress` a
  `notifications/message` naďalej prichádzajú v prúde odpovede
  požiadavky, s ktorou súvisia, nie v `subscriptions/listen` prúde.“
- [Záznam zmien, zásadná zmena 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Pri prerušení prúdu odpovede sa stratí prebiehajúca požiadavka; klienti **MUSIA**
  ju odoslať znova ako novú požiadavku s novým ID požiadavky.“
- [Priebeh](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Oznámenia o priebehu **SA MUSIA** po dokončení prestať odosielať.“
- [Zrušenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pri stdio „Klient **MUSÍ** odoslať oznámenie odkazujúce na ID požiadavky.“ Pri Streamable HTTP „Zatvorenie prúdu odpovede `notifications/cancelled`
  SSE je signálom na zrušenie.“
  prúdu odpovede SSE je signálom na zrušenie.“

V týchto prúdoch v pamäti, rovnako ako pri stdio, aktualizácie odberu a priebeh
zdieľajú jeden kanál; `subscriptionId` a `progressToken` udržujú ich oddelene. V prípade
Streamable HTTP by priebeh putoval vo vlastnom prúde SSE `tools/call` požiadavky POST
. `-32001` je kód časového limitu Python SDK, nie chyba špecifikácie:
záznam zmien ponecháva `-32000` na `-32019` uváženie implementácie. Argument
`operation_key` je inžiniersky postup používaný v laboratóriu, nie vlastnosť protokolu
; pozrite si [doplnkové komponenty na zvýšenie spoľahlivosti](../../08-BestPractices/reliability-sidecars/README.md).

## Pripojenie Kafka alebo Pulsar za nástroj

Štandardný server MCP ponechajte ako verejné rozhranie a interne použite sprostredkovateľa správ
spotrebiteľa. V prípade Kafka definujte autorizáciu tém a/oddielov,
vlastníctvo skupín spotrebiteľov, potvrdzovanie offsetov a spracovanie duplikátov. V prípade Pulsar definujte typ odberu, potvrdenia, záporné potvrdenia a
pravidlá opätovného doručenia. Nedovoľte, aby téma alebo odber poskytnuté modelom obišli
zoznam povolených hodnôt.
Obmedzte veľkosť interných frontov a namiesto neobmedzeného využívania pamäte použite riadenie toku.

Propagujte termíny a zrušenia a pri ukončení životného cyklu zatvárajte spotrebiteľov.
Oddeľte potvrdenie prijatia od úspešného spracovania.
Bezpečný kontrolný bod zaznamenajte až po splnení aplikačnej podmienky.
MCP ani sprostredkovateľ správ automaticky nezaručuje vykonanie vedľajšieho účinku presne raz.
V prípade IoT používajte čas udalosti a počítajte s oneskorenými údajmi. Pri finančných alebo prevádzkových

rozhodnutiach nestotožňujte nízku latenciu so správnosťou; stanovte pravidlá pre zastarané údaje a
udalosti mimo poradia. Pri analytike oddeľte úlohy opätovného prehrávania
a spätného doplnenia údajov od/interaktívnych požiadaviek a chráňte zdieľané kvóty.
Obmedzenia testovania a dôkazy

## Nahraďte syntetický producent udalostí sprostredkovateľom správ, ktorý máte pod kontrolou, a zachovajte

obmedzené rozhranie nástroja. Otestujte duplicitné udalosti a udalosti mimo poradia, zlyhanie spotrebiteľa,
platnosť kurzora, ktorý vypršal, zrušenie a zaplnený interný front. Zmerajte
vek udalosti od jej vzniku po spracovanie, ako aj latenciu požiadaviek.
Miestny príklad testuje hranicu MCP; nepreukazuje živé pripojenie ku

Kafka
ani k Pulsar, trvalé opätovné prehrávanie, nasadenie v cloude, priepustnosť ani/úplnú platformu na spracovanie udalostí. Otestujte ich pomocou nakonfigurovaných sprostredkovateľov správ.
Záznamy zlyhaní používajú prenosy v pamäti a falošné hodiny. Nezobrazujú

skutočný výpadok siete, prerušenie prúdu odpovede Streamable HTTP uprostred
prenosu priebehu ani laboratórium C
Tasks lab.# Kontrola a zhrnutie

## Je prúd priebehu z jedného volania nástroja trvalým odberom sprostredkovateľa správ?

Nie. Patrí k danej požiadavke; trvalé opätovné prehrávanie a kontrolné body sú samostatné
záležitosti aplikácie a sprostredkovateľa správ. Miestny príklad spracúva obmedzenú
syntetickú dávku, nie živé udalosti.
Server potvrdil prijatie vašej požiadavky

. Znamená to, že sa práca zastavila? Nie `tasks/cancel`nevyhnutne. Zrušenie je kooperatívne, preto pokračujte v zisťovaní stavu, ak
vám záleží na výsledku. A ak sa prúd na počúvanie preruší, znovu sa pripojte a znova si prečítajte údaje: nový
prúd neprehrá udalosti, ktoré ste zmeškali.
Čo ďalej

## Predchádzajúce

**vyhľadávanie na webe:** [Nasledujúce](../web-search-mcp/README.md) ·
**vyhľadávanie na webe:** [vyhľadávanie na webe](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->