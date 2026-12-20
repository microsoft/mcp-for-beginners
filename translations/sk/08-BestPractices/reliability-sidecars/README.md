# Bezpečné opakovanie volaní nástrojov MCP: vzor bočného modulu na zvýšenie spoľahlivosti

Chýbajúca odpoveď neznamená, že sa akcia neuskutočnila. Nástroj na vytváranie lístkov podpory
môže vytvoriť lístok `T-0001` a potom stratiť spojenie skôr, než klient uvidí
výsledok. Ak klient bez rozmyslu zopakuje volanie, môže vytvoriť `T-0002`.

Táto lekcia ukazuje, ako rozpoznať takýto neistý výsledok, zachovať stabilnú
identitu zamýšľanej akcie a pred ďalším pokusom skontrolovať systém lístkov.
Sprievodné cvičenie v Pythone sa spúšťa lokálne so štandardnou knižnicou
a SQLite.

> Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 60–120 minút bez času na nastavenie a sťahovanie.
Táto voliteľná vetva nadväzuje na [osvedčené postupy pri vývoji MCP](../README.md);
a najprv dokončí vyhľadanie v dokumentácii. Mali by ste vedieť čítať Python,
spúšťať príkazy a rozpoznávať nástroje MCP a objekty JSON. Nepotrebujete cloudový účet
ani kľúč API modelu.

## Ciele učenia

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť, prečo strata odpovede nedokazuje, že zápis zlyhal.
- Rozlíšiť kľúč operácie od ID požiadavky, úlohy alebo lístka.
- Pomocou dodaných testov porovnať bezhlavé opakovanie s opakovaním pod kontrolou.
- Rozhodnúť, kedy zosúladiť výsledok a kedy radšej zastaviť, než opakovať volanie.
- Rozlíšiť obnovu protokolu pre úlohy, odbery a priebeh od obnovy
  vo vlastnom bočnom module.

## Prečo časový limit znamená „výsledok neznámy“

Predstavte si, že klient zavolá `create_support_ticket` s kľúčom operácie
`op-login-ticket-0001`. Kľúč operácie je stabilný identifikátor jednej
zamýšľanej akcie, ktorý sa znovu použije, ak treba akciu zopakovať:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Spojenie zlyhá po potvrdení vytvorenia lístka, ale ešte pred doručením výsledku.
Klient vie iba to, že odpoveď chýba. Nev ie, či chýba aj samotný
lístok. Opätovné použitie kľúča operácie umožní nástroju nájsť a vrátiť
`T-0001` namiesto vytvorenia `T-0002`.

## Čo robí bočný modul na zvýšenie spoľahlivosti

Bočný modul na zvýšenie spoľahlivosti je aplikačný kód, ktorý uchováva stav obnovy
okolo nástroja. Môže ísť o knižnicu, middleware, službu s databázou alebo jednoducho
o súčasť implementácie nástroja. Nemusí to byť samostatný proces
a nejde o funkciu protokolu MCP.

Bočný modul má štyri úlohy:

1. uložiť zamýšľanú akciu pred volaním externého systému;
2. umožniť iba jednému pracovníkovi prevziať túto akciu;
3. zapamätať si dostatok stavu na obnovu po páde; a
4. pri neistom výsledku skontrolovať externý systém.

V MCP `2026-07-28`, MCP nemá
reláciu na úrovni protokolu, takže kľúč operácie je obyčajný argument nástroja
podopretý trvalým stavom aplikácie. Rovnaký vzor funguje aj v starších
verziách MCP.

## Štyri ID, ktoré riešia rôzne problémy

Tieto identifikátory spolu súvisia, ale nie sú zameniteľné:

| Identifikátor | Čo identifikuje | Zachová sa pri opakovaní? |
| --- | --- | --- |
| ID JSON-RPC | Jednu požiadavku a odpoveď | Nie; použite nové ID požiadavky |
| ID úlohy MCP | Jednu dlhotrvajúcu úlohu | Áno; zachovajte ho na opakované zisťovanie stavu |
| Kľúč operácie | Jednu zamýšľanú akciu | Áno; znovu ho použite pre túto akciu |
| ID lístka | Uložený výsledok | Áno; vráťte ho po overení |

Oznámenia o priebehu a kontext trasovania vám pomáhajú sledovať požiadavku.
Zrušenie žiada o zastavenie práce. Nič z toho nezabráni vytvoreniu duplicitného lístka.

## Vytvorenie ochrany

Vytvorte kľúč operácie pred prvým volaním nástroja a uložte ho spolu s
pracovným postupom. Pri každom pokuse o vytvorenie toho istého zamýšľaného lístka použite rovnaký kľúč:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Pre iný zamýšľaný lístok vytvorte nový kľúč. V produkčnom prostredí generujte nepriehľadnú,
ťažko uhádnuteľnú hodnotu a nevkladajte do kľúča údaje o zákazníkovi.

Tu je navrhovaná definícia nástroja MCP pre adaptér okolo pomocnej funkcie.
Nasledujúce cvičenie volá bežné metódy Pythonu: neregistruje túto
definíciu, neoveruje tieto schémy ani nesprístupňuje koncový bod MCP.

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

Identita overeného volajúceho pochádza z kontextu servera, nie zo vstupu nástroja
dodaného modelom. Každú uloženú operáciu obmedzte na:

- daného volajúceho, nájomcu alebo servisný účet;
- názov a verziu nástroja; a
- haš normalizovaných vstupov, ktoré definujú externú akciu.

Haš vstupu odpovedá na jednoduchú otázku: „Žiada toto opakovanie o ten istý
lístok?“ Ak kľúč už patrí inému názvu, volanie odmietnite.
Vrátením skoršieho výsledku pri zmenenom vstupe by sa skryla chyba v zmluve.

Rezerváciu uložte jednou atómovou databázovou operáciou. „Atómová“ znamená, že dvaja pracovníci
nemôžu obaja zistiť, že záznam je prázdny, a obaja sa stať jeho vlastníkmi. Zámok v rámci procesu
nestačí, ak opakovanie môže prijať iná inštancia servera.

Pracovný postup vytvorí kľúč, keď je akcia `planned`v priebehu. Ukážka potom
uchová tieto stavy:

- `claimed`: jeden pracovník si rezervoval operáciu;
- `completed`: systém lístkov vrátil výsledok; a
- `verified`: čítanie zo systému lístkov potvrdilo výsledok.

Pád môže zanechať uložený stav v hodnote `claimed` aj po tom, čo bol lístok
vytvorený. Každú neukončenú rezerváciu považujte za neistú, kým ju nepotvrdia externé dôkazy.
Nepredpokladajte, že `claimed` znamená „nič sa nestalo“.

## Obnovte stav pred opakovaním

Keď volanie nástroja zlyhá, pred odoslaním ďalšieho externého zápisu si ujasnite, čo je známe:
zápisu:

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

Neplatnosť overená ešte pred volaním API systému lístkov je známy neúspech.
Neopakujte rovnaký neplatný vstup: najprv ho opravte. Ak oprava zmení
zamýšľaný lístok, vytvorte pre túto novú akciu nový kľúč.

Ak požiadavka mohla doraziť do systému lístkov, najprv zosúlaďte stav.
Zosúladenie znamená porovnať uloženú rezerváciu s autoritatívnym záznamom lístka.
Ak nájdete presne jeden zodpovedajúci záznam, vráťte existujúci lístok.
Opakujte volanie iba vtedy, keď je s istotou potvrdené, že lístok neexistuje, a zmluva nadväzujúceho systému
zaručuje bezpečnosť ďalšieho pokusu.

„Nenašlo sa“ nie je vždy jednoznačné. Poskytovateľ s vyhľadávaním s prípadnou konzistenciou
môže vyžadovať obmedzené čakanie a ďalšiu kontrolu. Ak systém nemožno
prehľadávať, vracia protichodné výsledky alebo nedokáže bezpečne deduplikovať ďalší
pokus, zastavte sa a oznámte `outcome unknown`. Niekedy sa tomu hovorí
„bezpečné zlyhanie“: pracovný postup odmietne hádať.

## Dôkazy, úlohy a zrušenie

Odpoveď nástroja hovorí, čo nástroj oznámil. Uložený kontrolný bod hovorí, čo
zaznamenal pracovný postup. Najsilnejší dôkaz pochádza zo systému, ktorý vlastní
výsledok: v tomto príklade z čítania systému lístkov, ktoré nájde presne jeden
zodpovedajúci lístok.

Dôkaz prispôsobte riziku. ID správy poskytovateľa môže stačiť pri
nízkorizikovom oznámení. Platby, nasadenia a deštruktívne akcie môžu
vyžadovať dôkaz o stave poskytovateľa, v účtovnej knihe alebo z manuálnej kontroly.

Rozšírenie MCP Tasks dopĺňa tento vzor pri dlhotrvajúcej práci. ID úlohy
umožňuje klientovi po odpojení pokračovať v zisťovaní stavu, ale neidentifikuje
ani nededuplikuje samotný lístok. Pri použití Tasks sú identity prepojené
takto:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Zrušenie je kooperatívne, nie návrat zmien. Lístok môže byť vytvorený
aj po potvrdení zrušenia, takže neistý výsledok stále treba
zosúladiť.

## Obnova pri rôznych spôsoboch čakania

Bočný modul odpovedá na jednu otázku: uskutočnil sa môj zápis? MCP 2026-07-28 ponúka
klientovi tri ďalšie spôsoby čakania na prácu a každý zlyháva inak. Ani jeden
z nich na túto otázku neodpovie za vás:

| Vzor | Mechanizmus MCP | Použitý tok | Kto ho spúšťa | Čo sa stane pri zlyhaní | Čo klient urobí ďalej | Cvičenie |
| --- | --- | --- | --- | --- | --- | --- |
| **Opýtať sa znova neskôr** | Rozšírenie Tasks, `io.modelcontextprotocol/tasks`: voliteľné rozšírenie Beta, nie súčasť jadra protokolu. Volanie vráti ID úlohy, ktorého stav možno zisťovať pomocou `tasks/get`. | Žiadny otvorený tok. Každé zisťovanie stavu je samostatná požiadavka. | Klient deklaruje rozšírenie. Server pri každej požiadavke rozhodne, či vráti úlohu. | Požiadavka `tasks/cancel` sa potvrdí, kým úloha stále `working`. | ID úlohy uchovávajte spolu s kľúčom operácie. Po zrušení zosúlaďte stav pred ďalším zápisom. | [Cvičenie s Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Informovať ma o zmenách katalógu** | Základná súčasť `subscriptions/listen`. | Dlhodobý tok odpovedí požiadavky na počúvanie. | Klient uvedením typov oznámení, ktoré chce dostávať. | Tok sa skončí bez výsledku. Zmena, ku ktorej došlo počas výpadku, sa neprehrá. | Začnite počúvať znova s novým ID požiadavky a potom znovu načítajte záznam, od ktorého závisíte. | [Cvičenie s odbermi](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Informovať ma o priebehu tejto požiadavky** | Základná súčasť `notifications/progress` pre požiadavku `progressToken`. | Tok odpovedí danej požiadavky. | Klient odoslaním `progressToken`. Server rozhodne, či bude priebeh oznamovať. | Odpoveď sa stratí po vykonaní zápisu. | Odošlite novú požiadavku s novým ID požiadavky a **rovnakým** kľúčom operácie. | [Cvičenie s odbermi](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Tieto dve vrstvy oddeľujte:

- **Mechanizmy protokolu** určujú, ktorú požiadavku, tok alebo identifikátor použijete ďalej.
  Stratenú odpoveď nemožno obnoviť: „Pri prerušení toku odpovedí sa stratí prebiehajúca
  požiadavka; klienti **MUSIA** ju znovu odoslať ako novú požiadavku s novým ID
  požiadavky“ ([záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Ak chcete po prerušení toku počúvania naďalej prijímať zmeny, otvoríte nový tok
  a pomocou ID úlohy môžete znova zisťovať jej stav.
- **Obnova v lokálnom bočnom module** je inžiniersky postup: kľúč operácie,
  atómová rezervácia, zosúladenie so systémom záznamov a zastavenie, keď
  je výsledok neznámy. Iba táto vrstva zabraňuje tomu, aby opakovanie vytvorilo
  `T-0002`. Beží vo vašom kóde bez ohľadu na správanie protokolu.

Nasledujúce trasovania pochádzajú zo skutočných behov cvičení cez prenosy v pamäti, takže
nezobrazujú skutočný výpadok siete. Lekcia o
[streamovaní v reálnom čase](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
ukazuje každé z nich celé vrátane príkazov na zachytenie a kontrolu.
Každý výňatok zobrazuje jeden riadok na správu, pričom `->` označuje smer od klienta k serveru, `<-`
od servera ku klientovi, `XX` odpoveď, ktorú testovací sprostredkovateľ zahodil, a `#` to, čo
videla klientská aplikácia. Vo výňatkoch nie sú uvedené `jsonrpc`, metadáta požiadaviek ani
niektoré polia výsledku; táto lekcia uvádza všetky vynechané položky.

### Potvrdenie zrušenia neznamená návrat zmien

Zo súboru [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kde `<taskId>` skrýva náhodné ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Čo to ukazuje:** server potvrdil zrušenie a nasledujúce zisťovanie stavu stále
zobrazilo `working`. Špecifikácia
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
uvádza, že stav "**MÔŽE** zostať `working` (alebo sa zmeniť na iný neukončený stav)
po potvrdení zrušenia a **MÔŽE** napokon dosiahnuť iný konečný stav než
`cancelled` ak sa práca dokončila skôr, než zrušenie mohlo nadobudnúť účinnosť.“ Ak by
šlo o zápis lístka, aj tak by ste museli zosúladiť stav.

### Zmeškaná zmena sa neprehrá

Zo súboru [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
po tom, čo sa spojenie `A`počúvacieho toku `listen-1` prerušilo:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Čo to ukazuje:** nový tok má nové ID a nové potvrdenie, ale
zápis uskutočnený v čase, keď nebol otvorený žiadny tok, sa prejaví až pri čítaní.
Oznámenie považujte za podnet na načítanie systému záznamov, nie za
protokol zmien.

### Pri stratenej odpovedi treba použiť rovnaký kľúč operácie

Zo súboru [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
kde testovací sprostredkovateľ zahodí odpoveď na požiadavku s kľúčom `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Čo to ukazuje:** príbeh `T-0001` v skutočných správach MCP. Zápis
prebehol ešte pred stratou odpovede. Opakovanie je nová požiadavka s ID (4) a rovnakým
kľúčom operácie, takže server vráti pôvodný výsledok namiesto pridania
druhej úlohy. `-32001` je vlastný kód časového limitu súpravy SDK pre Python, nie chyba špecifikácie.

## Spustite cvičenie s vkladaním zlyhaní

Ukážka používa dva súbory SQLite: jeden predstavuje úložisko operácií a druhý
externý systém lístkov. Medzi týmito súbormi neexistuje transakcia.
Zlyhanie sa vyvolá po potvrdení lístka, ale ešte pred tým, než bočný modul
zaznamená dokončenie.

Priama metóda Pythonu prijíma `caller_id` ako náhradu za overený
kontext servera. Nepridávajte `caller_id` do schémy vstupu MCP ovládaného modelom
.

Pred spustením testov odhadnite výsledok:

| Postup | Výsledok po opakovaní | Počet lístkov |
| --- | --- | --- |
| Opakovanie bez ochrany | Vytvorí `T-0002` po strate odpovede na `T-0001` | 2 |
| Opakovanie s ochranou | Vyhľadá a vráti `T-0001` | 1 |

Nainštalujte Python 3.13 s jeho štandardným `sqlite3` modulom. Z koreňového adresára repozitára
spustite:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

V systéme Windows fungujú rovnaké príkazy aj v PowerShelli; v prípade potreby nahraďte
`python` príkazom `py -3.13`. Príkaz sa končí `Ran 6 tests` a `OK`.
Vytvára dočasné súbory SQLite a po testoch ich odstraňuje.

Ak sa Python nenájde, nainštalujte Python 3.13 a znova otvorte terminál. Ak
príkaz vypíše `No module named 'sqlite3'`použite inštaláciu Pythonu, ktorá
obsahuje SQLite. Ak sa nenájdu žiadne testy, skontrolujte, či sa nachádzate v adresári
`08-BestPractices/reliability-sidecars/python` a znova spustite príkaz.

Šesť testov ukazuje, že:

1. slepé opakovanie vytvorí duplikát;
2. po strate odpovede a reštarte sa z trvalého záznamu obnoví jeden tiket;
3. overené opakovanie znovu použije uložený výsledok;
4. zmenený vstup alebo konfliktný externý dôkaz sa odmietne;
5. existujúci nárok bez externého dôkazu sa bezpečne zastaví; a
6. súbežné nároky pripustia jedného vlastníka bez návratu z overeného výsledku do predchádzajúceho stavu.

Otvorte ukážku:

- [Implementácia v jazyku Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministické testy](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Sledujte `test_guarded_retry_reconciles_after_response_loss` v testovacom súbore:
zistite, kde prvé volanie stratí svoju odpoveď, kde reštartovaná pomocná služba
znovu použije kľúč a aké sú tvrdenia pre počet tiketov a konečný stav. Porovnajte
ho s `test_naive_retry_repeats_a_committed_effect`. Potom vysvetlite, prečo nový
kľúč pre tú istú akciu obíde ochranu.

Skontrolujte svoje vysvetlenie: prvé volanie zanechá trvalý `claimed` záznam
po vytvorení tiketu. Reštartovaná pomocná služba nájde tiket podľa
toho istého kľúča a vráti `T-0001`, pričom zaznamená `verified`jeden
. Počet tiketov zostane jeden. Nový kľúč označuje inú operáciu a tento nárok sa pomocou neho nedá obnoviť.

Teraz sledujte `test_existing_claim_without_evidence_does_not_repeat_effect` a
`test_same_key_with_different_input_is_rejected`. Pri každom si zapíšte
uložený stav alebo zmenený vstup, vyvolanú výnimku a to, či sa vytvorí druhý
tiket. Porovnajte si poznámky s tvrdeniami: neistý nárok
vyvolá výnimku `OperationInProgress`zmenený vstup vyvolá výnimku `OperationKeyConflict`,
a ani jeden prípad neodôvodňuje vytvorenie ďalšieho tiketu. Test konfliktu tiež
overuje, že nesúladné externé dôkazy vyvolajú výnimku `ReconciliationConflict`.

Nakoniec načrtnite, ako by vaša vlastná operácia zápisu mohla vyhľadať záznam cieľa
podľa kľúča operácie. Ak cieľ nedokáže zistiť, či
akciu potvrdil, opíšte, ako oznámite neistý výsledok
obsluhe namiesto toho, aby ste hádali.

V ukážke sú zámerne vynechané prenájmy pre zastarané nároky. Politika prevzatia
v produkčnom prostredí potrebuje časovo ohraničený prenájom, atomický prenos vlastníctva a ďalšiu externú
kontrolu pred vykonaním operácie.

## Voliteľná komunitná implementácia

Agent Enhancer Utilities je jednou komunitnou implementáciou tohto vzoru na úrovni
aplikácie. Jeho plánovač vyberá prístup k obnoveniu, zatiaľ čo jeho
kontrolný bod zaznamenáva stavy nároku a neistého výsledku. Doménový nástroj alebo server MCP
stále vykonáva a overuje skutočnú akciu. Táto služba nie je súčasťou
špecifikácie MCP a na účely tejto lekcie nie je potrebná.

| Koncept lekcie | Súčasť Agent Enhancer | Dôležité obmedzenie |
| --- | --- | --- |
| Plán obnovy | `workflow-guard-planner` | Nevykonáva volanie doménového nástroja |
| Nárok a obnova | `workflow-checkpoint` | `external_proof` zostáva `false` |
| Presné opakovanie volania pomocnej služby | `lab.invoke_tool` | Používa samostatný kľúč idempotencie |
| Overenie skutočnej akcie | Vyhľadávanie v cieľovom systéme/spätné načítanie | Za správu zodpovedá doména MCP |

Pri presnom opakovaní jedného volania pomocnej služby `lab.invoke_tool` prijíma vonkajší
`idempotency_key`. Tento kľúč identifikuje volanie pomocnej služby; nejde o
obchodný kľúč `operation_key` použitý pre tiket.

Označená verejná zmluva a voliteľný príklad so sieťovým pripojením sú k dispozícii
tu:

- [Zmluva Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Príklad plánovača a simulovanej domény](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Tieto odkazy ilustrujú aplikačný vzor. Netvrdia, že hosťovaná služba je v súlade so štandardom MCP
ani že `2026-07-28`stav kontrolného bodu sa niekedy považuje
za externý dôkaz o tikete.

## Kontrolný zoznam pre produkčné prostredie

- [ ] Pred prvým externým pokusom vytvorte a uložte kľúč operácie.
- [ ] Naviažte kľúč na volajúceho, verziu nástroja a normalizovaný hash vstupu.
- [ ] Pri existujúcom kľúči odmietnite zmenený vstup.
- [ ] Pomocou atomickej operácie v zdieľanom úložisku povoľte jedného vlastníka.
- [ ] Ak poskytovateľ v ďalšom kroku podporuje idempotenciu, odovzdajte mu kľúč.
- [ ] Pred ďalším zápisom zosúlaďte neisté výsledky.
- [ ] Počas celého obdobia opakovania uchovávajte overené výsledky a dôkazy.
- [ ] Ak sa externý výsledok nedá bezpečne zistiť, zastavte sa a odošlite prípad na kontrolu.

## Zhrnutie a ďalšie kroky

Časový limit spôsobí, že výsledok zápisu zostane neznámy. Zachovajte rovnaký kľúč operácie,
overte záznam v cieľovom systéme a zastavte sa, ak dôkazy chýbajú alebo sú
protichodné. Lokálna ukážka demonštruje obnovu na úrovni aplikácie, nie koncový bod MCP
ani úplnú implementáciu pripravenú na produkčné prostredie.

Predchádzajúce: [Osvedčené postupy pri vývoji MCP](../README.md).
Nasledujúce: [Prípadové štúdie](../../09-CaseStudy/README.md).

## Referencie

- [Špecifikácia MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` pokyny k nástrojom](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Rozšírenie Tasks pre MCP](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` odbery](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` zrušenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Špecifikácia JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->