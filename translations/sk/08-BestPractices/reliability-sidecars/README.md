# Bezpečné opakovanie pokusov s nástrojmi MCP: vzor bočného modulu na zvýšenie spoľahlivosti

Chýbajúca odpoveď neznamená, že chýba akcia. Nástroj na prácu s lístkami podpory
môže vytvoriť lístok `T-0001` a potom stratiť spojenie skôr, než klient uvidí
výsledok. Ak klient slepo zopakuje požiadavku, môže vytvoriť `T-0002`.

Táto lekcia ukazuje, ako rozpoznať neistý výsledok, zachovať jednu stabilnú
identitu zamýšľanej akcie a pred ďalším pokusom skontrolovať systém lístkov.
Sprievodné cvičenie v jazyku Python sa spúšťa lokálne pomocou štandardnej knižnice
a SQLite.

> Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 60–120 minút, bez času na nastavenie a sťahovanie.
Táto voliteľná vetva nadväzuje na [osvedčené postupy vývoja MCP](../README.md);
a najprv dokončuje vyhľadávanie v dokumente. Mali by ste vedieť čítať kód v Pythone,
spúšťať príkazy a rozpoznávať nástroje MCP a objekty JSON. Nie je potrebný účet v cloude
ani kľúč API modelu.

## Ciele učenia

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť, prečo strata odpovede nedokazuje, že zápis zlyhal.
- Rozlíšiť kľúč operácie od ID požiadavky, úlohy alebo lístka.
- Pomocou dodaných testov porovnať slepé opakovanie pokusu s opakovaním pod kontrolou.
- Rozhodnúť, kedy zosúladiť výsledok a kedy radšej prestať než pokus opakovať.
- Rozlíšiť obnovu protokolu pri úlohách, odberoch a priebehu od obnovy
  vo vlastnom bočnom module.

## Prečo časový limit znamená „výsledok neznámy“

Predpokladajme, že klient zavolá `create_support_ticket` s kľúčom operácie
`op-login-ticket-0001`. Kľúč operácie je stabilný identifikátor jednej
zamýšľanej akcie, ktorý sa použije znova, ak treba akciu zopakovať:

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

Spojenie zlyhá po potvrdení lístka, ale ešte pred doručením výsledku.
Klient vie iba to, že mu chýba odpoveď. Nevie, či chýba
lístok. Opätovné použitie kľúča operácie umožní nástroju nájsť a vrátiť
`T-0001` namiesto vytvorenia `T-0002`.

## Čo robí bočný modul na zvýšenie spoľahlivosti

Bočný modul na zvýšenie spoľahlivosti je aplikačný kód, ktorý uchováva stav obnovy pri
nástroji. Môže ísť o knižnicu, middleware, službu využívajúcu databázu alebo jednoducho
súčasť implementácie nástroja. Nemusí ísť o samostatný proces
a nejde o funkciu protokolu MCP.

Bočný modul má štyri úlohy:

1. uložiť zamýšľanú akciu pred volaním externého systému;
2. umožniť, aby si túto akciu nárokoval iba jeden pracovník;
3. uchovať dostatok stavu na obnovu po páde; a
4. pri neistom výsledku skontrolovať externý systém.

V MCP `2026-07-28`, MCP nemá reláciu
na úrovni protokolu, takže kľúč operácie je obyčajný argument nástroja
podložený trvalým stavom aplikácie. Rovnaký vzor funguje aj v starších
verziách MCP.

## Štyri ID, ktoré riešia rôzne problémy

Tieto identifikátory spolu súvisia, ale nie sú zameniteľné:

| Identifikátor | Čo identifikuje | Zachová sa pri opakovaní pokusu? |
| --- | --- | --- |
| ID JSON-RPC | Jednu požiadavku a odpoveď | Nie; použite nové ID požiadavky |
| ID úlohy MCP | Jednu dlho trvajúcu úlohu | Áno; ponechajte ho na zisťovanie stavu |
| Kľúč operácie | Jednu zamýšľanú akciu | Áno; použite ho znova pre túto akciu |
| ID lístka | Uložený výsledok | Áno; vráťte ho po overení |

Oznámenia o priebehu a kontext trasovania pomáhajú sledovať požiadavku.
Zrušenie žiada o zastavenie práce. Nič z toho nezabráni vytvoreniu duplicitného lístka.

## Vytvorenie ochranného mechanizmu

Vytvorte kľúč operácie pred prvým volaním nástroja a uložte ho spolu s
pracovným postupom. Pri každom pokuse o vytvorenie toho istého zamýšľaného lístka použite rovnaký kľúč:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Pre iný zamýšľaný lístok použite nový kľúč. V produkcii vytvorte nepriehľadnú,
ťažko uhádnuteľnú hodnotu namiesto vkladania údajov o zákazníkovi do kľúča.

Tu je návrh definície nástroja MCP pre adaptér okolo pomocnej funkcie.
Cvičenie nižšie volá bežné metódy Pythonu: túto definíciu neregistruje,
neoveruje tieto schémy ani nesprístupňuje koncový bod MCP na úrovni prenosu.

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
dodávaného modelom. Rozsah každej uloženej operácie obmedzte na:

- daného volajúceho, nájomcu alebo servisný účet;
- názov a verziu nástroja; a
- haš normalizovaných vstupov, ktoré definujú externú akciu.

Haš vstupov odpovedá na jednoduchú otázku: „Žiada sa pri tomto opakovanom pokuse o ten istý
lístok?“ Ak kľúč už patrí inému názvu, volanie odmietnite.
Vrátenie predchádzajúceho výsledku pri zmenených vstupoch by zakrylo chybu v kontrakte.

Rezerváciu uložte jednou atómovou databázovou operáciou. „Atómová“ znamená, že dvaja pracovníci
nemôžu obaja zistiť, že záznam je prázdny, a stať sa jeho vlastníkmi. Zámok platný iba v rámci procesu
nestačí, ak opakovanú požiadavku môže prijať iná inštancia servera.

Pracovný postup vytvorí kľúč, keď je akcia `planned`. Ukážka potom
uchová tieto stavy:

- `claimed`: jeden pracovník si rezervoval operáciu;
- `completed`: systém lístkov vrátil výsledok; a
- `verified`: čítanie zo systému lístkov potvrdzuje výsledok.

Pád môže zanechať uložený stav na hodnote `claimed` aj po tom, čo bol lístok
vytvorený. Každú neukončenú rezerváciu považujte za neistú, kým ju nepotvrdia externé dôkazy.
Nepredpokladajte, že `claimed` znamená „nič sa nestalo“.

## Obnovte stav pred opakovaním pokusu

Keď volanie nástroja zlyhá, pred odoslaním ďalšieho externého zápisu si ujasnite, čo je známe:
pred odoslaním ďalšieho externého zápisu:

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

Zlyhanie overenia pred zavolaním rozhrania API pre lístky je známe zlyhanie.
Neopakujte pokus s rovnakým neplatným vstupom: najprv ho opravte. Ak oprava zmení
zamýšľaný lístok, vytvorte pre túto novú akciu nový kľúč.

Ak požiadavka mohla doraziť do systému lístkov, najprv zosúlaďte stav.
Zosúladenie znamená porovnať uloženú rezerváciu s autoritatívnym záznamom lístka.
Vráťte existujúci lístok, ak sa nájde presne jeden zodpovedajúci záznam.
Pokus zopakujte iba vtedy, keď je neprítomnosť lístka s istotou potvrdená a kontrakt nadväzujúceho systému
zaručuje, že ďalší pokus je bezpečný.

„Nenájdené“ nemusí byť vždy jednoznačné. Pri poskytovateľovi s vyhľadávaním s prípadnou konzistenciou
môže byť potrebné obmedzene počkať a vykonať ďalšiu kontrolu. Ak systém nemožno
prehľadávať, vracia protichodné výsledky alebo nedokáže bezpečne deduplikovať ďalší
pokus, zastavte sa a nahláste `outcome unknown`. Zastavenie v tomto bode sa niekedy nazýva
„zlyhanie v bezpečnom stave“: pracovný postup odmietne hádať.

## Dôkazy, úlohy a zrušenie

Odpoveď nástroja hovorí, čo nástroj oznámil. Uložený kontrolný bod hovorí, čo
zaznamenal pracovný postup. Najsilnejší dôkaz pochádza zo systému, ktorý vlastní
výsledok: v tomto príklade ide o čítanie zo systému lístkov, ktoré nájde presne jeden
zodpovedajúci lístok.

Dôkazy prispôsobte miere rizika. ID správy poskytovateľa môže stačiť pre
oznámenie s nízkym rizikom. Platby, nasadenia a deštruktívne akcie môžu
vyžadovať dôkaz o stave od poskytovateľa, z účtovnej knihy alebo z manuálnej kontroly.

Rozšírenie MCP Tasks dopĺňa tento vzor pri dlho trvajúcej práci. ID úlohy
umožňuje klientovi po odpojení pokračovať v zisťovaní stavu, ale neidentifikuje
ani nededuplikuje samotný lístok. Pri použití Tasks sú identifikátory prepojené
takto:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Zrušenie je kooperatívne, nie vrátenie zmien. Lístok sa môže vytvoriť aj po potvrdení
zrušenia, takže neistý výsledok treba stále zosúladiť.
a zosúladiť.

## Obnova pri jednotlivých spôsoboch čakania

Bočný modul odpovedá na jednu otázku: prebehol môj zápis? MCP 2026-07-28 ponúka
klientovi tri ďalšie spôsoby čakania na prácu a každý zlyháva inak. Žiadny
z nich za vás na túto otázku neodpovie:

| Vzor | Mechanizmus MCP | Používaný tok | Kto ho spúšťa | Čo sa stane pri zlyhaní | Čo klient urobí ďalej | Cvičenie |
| --- | --- | --- | --- | --- | --- | --- |
| **Spýtajte sa znova neskôr** | Rozšírenie Tasks, `io.modelcontextprotocol/tasks`: voliteľné rozšírenie Beta, ktoré si aktivujete, nie súčasť jadrového protokolu. Volanie vráti ID úlohy, ktorého stav možno zisťovať pomocou `tasks/get`. | Žiadny tok sa neudržiava otvorený. Každé zisťovanie stavu je samostatná požiadavka. | Klient deklaruje rozšírenie. Server pri každej požiadavke rozhodne, či vráti úlohu. | A `tasks/cancel` sa potvrdí, kým je úloha stále `working`. | Uchovávajte ID úlohy spolu s kľúčom operácie. Po zrušení pred ďalším zápisom zosúlaďte stav. | [Cvičenie s Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Informuj ma, keď sa zmení katalóg** | Jadrová súčasť `subscriptions/listen`. | Dlhodobý tok odpovede požiadavky na počúvanie. | Klient tým, že uvedie typy oznámení, ktoré chce dostávať. | Tok sa skončí bez výsledku. Zmena, ku ktorej došlo počas jeho výpadku, sa neprehrá. | Znova spustite počúvanie s novým ID požiadavky a potom znova načítajte záznam, od ktorého závisíte. | [Cvičenie s odbermi](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Informuj ma o priebehu tejto požiadavky** | Jadrová súčasť `notifications/progress` pre požiadavku `progressToken`. | Tok odpovede danej požiadavky. | Klient odoslaním `progressToken`. Server rozhodne, či bude informovať. | Odpoveď sa stratí po vykonaní zápisu. | Odošlite novú požiadavku s novým ID požiadavky a **rovnakým** kľúčom operácie. | [Cvičenie s odbermi](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Oddeľujte tieto dve vrstvy:

- **Mechanizmy protokolu** určujú, ktorú požiadavku, tok alebo identifikátor použijete ďalej.
  Stratenú odpoveď nemožno obnoviť: „Pri prerušení toku odpovede sa stratí prebiehajúca
  požiadavka; klienti **MUSIA** ju odoslať znova ako novú požiadavku s novým ID požiadavky
  ID“ ([zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Ak chcete po výpadku toku počúvania naďalej prijímať zmeny, otvoríte nový tok
  a pomocou ID úlohy môžete znova zisťovať jej stav.
- **Obnova v lokálnom bočnom module** je inžiniersky postup: kľúč operácie,
  atómová rezervácia, zosúladenie so systémom záznamov a zastavenie, keď
  je výsledok neznámy. Iba táto vrstva zabráni tomu, aby opakovaný pokus vytvoril
  `T-0002`. Beží vo vašom kóde bez ohľadu na to, čo robí protokol.

Nasledujúce záznamy pochádzajú zo skutočných spustení cvičení cez prenosy v pamäti, takže
nezobrazujú skutočný výpadok siete. Lekcia o
[streamovaní v reálnom čase](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
ich podrobne ukazuje spolu s príkazmi na ich zachytenie a kontrolu.
Každý úryvok zobrazuje jeden riadok na správu, pričom `->` označuje smer od klienta k serveru, `<-`
smer od servera ku klientovi, `XX` odpoveď zahodenú testovacím prenosovým sprostredkovateľom a `#` to, čo
videla klientska aplikácia. V úryvkoch chýbajú `jsonrpc`, metadáta požiadaviek a
niektoré polia výsledku; v tejto lekcii sú uvedené všetky vynechané položky.

### Potvrdenie zrušenia neznamená vrátenie zmien

Zo súboru [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kde `<taskId>` skrýva náhodné ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Čo to ukazuje:** server potvrdil zrušenie, ale ďalšie zisťovanie stavu stále
ukázalo `working`. Špecifikácia
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
uvádza, že stav "**MÔŽE** zostať `working` (alebo mať iný neukončený stav)
po potvrdení a **MÔŽE** nakoniec dosiahnuť iný koncový stav než
`cancelled` ak sa práca dokončila skôr, než zrušenie mohlo nadobudnúť účinnosť.“ Ak by
išlo o zápis lístka, stále by ste museli zosúladiť stav.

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
zápis vykonaný v čase, keď nebol otvorený žiadny tok, sa zobrazí iba pri načítaní.
Oznámenie považujte za podnet na načítanie systému záznamov, nie za záznam
zmien.

### Pri stratenej odpovedi použite rovnaký kľúč operácie

Zo súboru [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
kde testovací prenosový sprostredkovateľ zahodí odpoveď na požiadavku s kľúčom `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Čo to ukazuje:** toto je `T-0001` príbeh v skutočných správach MCP. Zápis
sa vykonal ešte pred stratou odpovede. Opakovaná požiadavka má nové (ID 4) s rovnakým
kľúčom operácie, takže server vráti pôvodný výsledok namiesto pridania
druhej úlohy. `-32001` je vlastný kód časového limitu súpravy Python SDK, nie chyba špecifikácie.

## Spustite cvičenie s vkladáním zlyhaní

Ukážka používa dva súbory SQLite: jeden predstavuje úložisko operácií a
druhý externý systém lístkov. Medzi týmito dvoma súbormi neprebieha žiadna transakcia.
Zlyhanie sa vloží po potvrdení lístka, ale ešte predtým, než bočný modul
zaznamená dokončenie.

Priamej metóde Pythonu sa odovzdá `caller_id` ako náhrada za overený
kontext servera. Nepridávajte `caller_id` do vstupnej schémy MCP ovládanej modelom
.

Pred spustením testov predpovedzte výsledok:

| Postup | Výsledok po opakovaní | Počet lístkov |
| --- | --- | --- |
| Slepé opakovanie pokusu | Vytvorí `T-0002` po strate odpovede pre `T-0001` | 2 |
| Opakovaný pokus s ochranou | Vyhľadá a vráti `T-0001` | 1 |

Nainštalujte Python 3.13 s jeho štandardným `sqlite3` modulom. Z repozitára
spustite z koreňového adresára:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

V systéme Windows fungujú rovnaké príkazy v PowerShelli; v prípade potreby nahraďte
`python` za `py -3.13`. Príkaz sa končí `Ran 6 tests` a `OK`.
Vytvorí dočasné súbory SQLite a po testoch ich odstráni.

Ak sa Python nenájde, nainštalujte Python 3.13 a znova otvorte terminál. Ak príkaz
ohlási `No module named 'sqlite3'`, použite inštaláciu Pythonu, ktorá
obsahuje SQLite. Ak sa nenájdu žiadne testy, skontrolujte, či sa nachádzate v správnom adresári
`08-BestPractices/reliability-sidecars/python` a spustite príkaz znova.

Šesť testov ukazuje, že:

1. slepé opakovanie vytvorí duplikát;
2. strata odpovede a reštart obnovia jeden ticket z trvalého záznamu o rezervácii;
3. overený opakovaný pokus znova použije uložený výsledok;
4. zmenený vstup alebo konfliktné externé dôkazy sa odmietnu;
5. existujúca rezervácia bez externých dôkazov sa bezpečne zastaví; a
6. súbežné rezervácie umožnia jedinému vlastníkovi pokračovať bez vrátenia overeného výsledku do predchádzajúceho stavu.

Otvorte ukážku:

- [Implementácia v Pythone](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministické testy](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Sledujte `test_guarded_retry_reconciles_after_response_loss` v testovacom súbore:
zistite, kde prvé volanie stratí odpoveď, kde reštartovaný sidecar
znova použije kľúč a kde sú tvrdenia o počte ticketov a konečnom stave. Porovnajte
ho s `test_naive_retry_repeats_a_committed_effect`. Potom vysvetlite, prečo by nový
kľúč pre tú istú akciu obišiel ochranu.

Overte svoje vysvetlenie: prvé volanie zanechá trvalý záznam o `claimed` rezervácii
po vytvorení ticketu. Reštartovaný sidecar nájde ticket pomocou
toho istého kľúča, vráti `T-0001`a zaznamená `verified`; počet ticketov zostane
jeden. Nový kľúč označuje inú operáciu a nemôže obnoviť túto rezerváciu.

Teraz sledujte `test_existing_claim_without_evidence_does_not_repeat_effect` a
`test_same_key_with_different_input_is_rejected`. Pri každom si zapíšte
uložený stav alebo zmenený vstup, vyvolanú výnimku a to, či sa vytvorí druhý
ticket. Porovnajte si poznámky s tvrdeniami: neistá rezervácia
vyvolá `OperationInProgress`, zmenený vstup vyvolá `OperationKeyConflict`,
a ani jeden prípad neoprávňuje na vytvorenie ďalšieho ticketu. Test konfliktu tiež
overuje, že nezhodné externé dôkazy vyvolajú `ReconciliationConflict`.

Nakoniec načrtnite, ako by vaša vlastná operácia zápisu mohla vyhľadať záznam cieľa
pomocou kľúča operácie. Ak cieľ nedokáže určiť, či
akciu potvrdil, opíšte, ako oznámite neistý výsledok
operátorovi namiesto toho, aby ste hádali.

Ukážka zámerne vynecháva prenájmy zastaraných rezervácií. Politika prevzatia v produkčnom prostredí
vyžaduje časovo obmedzený prenájom, atómový prevod vlastníctva a ďalšiu externú
kontrolu pred vykonaním akcie.

## Voliteľná komunitná implementácia

Agent Enhancer Utilities je jednou z komunitných implementácií tohto
vzoru na úrovni aplikácie. Jeho plánovač vyberá postup obnovy a jeho
kontrolný bod zaznamenáva stavy rezervácie a neistého výsledku. Doménový nástroj alebo server MCP
stále vykonáva a overuje skutočnú akciu. Táto služba nie je súčasťou
špecifikácie MCP a na účely tejto lekcie nie je potrebná.

| Koncept lekcie | Súčasť Agent Enhancer | Dôležité obmedzenie |
| --- | --- | --- |
| Plán obnovy | `workflow-guard-planner` | Nevolá doménový nástroj |
| Rezervácia a obnova | `workflow-checkpoint` | `external_proof` zostáva `false` |
| Presné opakovanie volania sidecaru | `lab.invoke_tool` | Používa samostatný idempotency kľúč |
| Overenie skutočnej akcie | Vyhľadanie v cieli/spätné načítanie | Zaň zodpovedá doména MCP |

Pri presnom opakovaní jedného volania sidecaru `lab.invoke_tool` prijíma vonkajší
`idempotency_key`. Tento kľúč označuje volanie sidecaru; nejde o
obchodný `operation_key` používaný pre ticket.

Označená verejná zmluva a voliteľná sieťová ukážka sú k dispozícii
tu:

- [Zmluva Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Ukážka plánovača a simulovanej domény](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Tieto odkazy ilustrujú vzor na úrovni aplikácie. Netvrdia, že
hostovaná služba je v súlade s MCP `2026-07-28`, a stav kontrolného bodu sa nikdy nepovažuje
za externý dôkaz o tickete.

## Kontrolný zoznam pre produkčné prostredie

- [ ] Vytvorte a uložte kľúč operácie pred prvým externým pokusom.
- [ ] Naviažte kľúč na volajúceho, verziu nástroja a normalizovaný hash vstupu.
- [ ] Odmietnite zmenený vstup pri existujúcom kľúči.
- [ ] Atómovou operáciou v zdieľanom úložisku povoľte jediného vlastníka.
- [ ] Ak poskytovateľ podporuje idempotenciu, prepošlite mu kľúč.
- [ ] Pred ďalším zápisom vyhodnoťte neisté výsledky.
- [ ] Overené výsledky a dôkazy uchovávajte počas celého obdobia opakovania pokusov.
- [ ] Ak výsledok externej operácie nemožno bezpečne určiť, zastavte ju a odovzdajte na kontrolu.

## Zhrnutie a ďalšie kroky

Časový limit spôsobí, že výsledok zápisu zostane neznámy. Zachovajte rovnaký kľúč operácie,
overte záznam cieľa a zastavte sa, ak dôkazy chýbajú alebo sú
protichodné. Miestna ukážka demonštruje obnovu na úrovni aplikácie, nie koncový bod MCP
ani úplnú implementáciu pre produkčné prostredie.

Predchádzajúce: [Osvedčené postupy pri vývoji MCP](../README.md).
Nasledujúce: [Prípadové štúdie](../../09-CaseStudy/README.md).

## Referencie

- [Špecifikácia MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Pokyny pre nástroje `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Rozšírenie MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Odbery `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Zrušenie `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Záznam zmien MCP `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Špecifikácia JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->