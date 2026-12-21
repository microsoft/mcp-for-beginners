# Bezpečné opakování volání nástrojů MCP: vzor vedlejšího modulu pro spolehlivost

Chybějící odpověď neznamená, že chybí i akce. Nástroj pro práci s požadavky na podporu
může vytvořit požadavek `T-0001` a pak ztratit spojení dřív, než klient uvidí
výsledek. Pokud klient bez rozmyslu opakuje volání, může vytvořit `T-0002`.

Tato lekce ukazuje, jak rozpoznat nejistý výsledek, zachovat stabilní
identifikátor zamýšlené akce a před dalším pokusem zkontrolovat systém požadavků
na podporu. Doprovodné cvičení v Pythonu běží lokálně se standardní knihovnou
a SQLite.

> Tato lekce se řídí [specifikací MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Čas:** 60–120 minut bez započtení instalace a stahování.
Tato volitelná větev nejprve vychází z [osvědčených postupů vývoje MCP](../README.md);
a nejprve dokončuje vyhledávání v dokumentaci. Měli byste umět číst kód v Pythonu,
spouštět příkazy a rozpoznávat nástroje MCP a objekty JSON. Nepotřebujete cloudový účet
ani klíč k API modelu.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vysvětlit, proč ztracená odpověď nedokazuje, že zápis selhal.
- Rozlišit klíč operace od ID požadavku, úlohy nebo požadavku na podporu.
- Pomocí dodaných testů porovnat bezhlavé opakování volání s opakováním pod kontrolou.
- Rozhodnout, kdy výsledek ověřit a kdy raději přestat, než volání opakovat.
- Rozlišit obnovu na úrovni protokolu u úloh, odběrů a průběhu od obnovy
  ve vlastním vedlejším modulu.

## Proč timeout znamená „neznámý výsledek“

Představte si, že klient zavolá `create_support_ticket` s klíčem operace
`op-login-ticket-0001`. Klíč operace je stabilní identifikátor jedné
zamýšlené akce, který se znovu použije, pokud je nutné tuto akci opakovat:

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

Spojení selže poté, co se požadavek uloží, ale dříve, než dorazí výsledek.
Klient ví pouze to, že chybí odpověď. Neví, zda chybí i
požadavek. Opětovné použití klíče operace umožní nástroji najít a vrátit
`T-0001` místo vytvoření nového `T-0002`.

## K čemu slouží vedlejší modul pro spolehlivost

Vedlejší modul pro spolehlivost je aplikační kód, který uchovává stav obnovy kolem
nástroje. Může jít o knihovnu, middleware, službu využívající databázi nebo jednoduše
součást implementace nástroje. Nemusí to být samostatný proces
a nejde o funkci protokolu MCP.

Vedlejší modul má čtyři úkoly:

1. před voláním externího systému uložit zamýšlenou akci;
2. umožnit, aby si akci nárokoval pouze jeden pracovní proces;
3. zapamatovat si dostatek stavu pro obnovu po pádu; a
4. při nejistém výsledku zkontrolovat externí systém.

V MCP `2026-07-28`MCP nemá
relaci na úrovni protokolu, takže klíč operace je běžný argument nástroje
podložený trvalým stavem aplikace. Stejný vzor funguje i ve starších
verzích MCP.

## Čtyři ID pro různé účely

Tyto identifikátory spolu souvisejí, ale nelze je zaměňovat:

| Identifikátor | Co identifikuje | Přežije opakování? |
| --- | --- | --- |
| ID JSON-RPC | Jeden požadavek a odpověď | Ne; použijte nové ID požadavku |
| ID úlohy MCP | Jednu dlouhotrvající úlohu | Ano; při dotazování na stav ho ponechte |
| Klíč operace | Jednu zamýšlenou akci | Ano; pro danou akci ho použijte znovu |
| ID požadavku na podporu | Uložený výsledek | Ano; po ověření ho vraťte |

Oznámení o průběhu a kontext trasování pomáhají sledovat požadavek.
Zrušení požaduje zastavení práce. Nic z toho nezabrání vytvoření duplicitního požadavku.

## Vytvoření ochrany

Vytvořte klíč operace před prvním voláním nástroje a uložte ho spolu s
pracovním postupem. Každý pokus o vytvoření stejného zamýšleného požadavku používá stejný klíč:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Pro jiný zamýšlený požadavek použijte nový klíč. V produkci generujte neprůhlednou,
neuhodnutelnou hodnotu a nevkládejte do klíče údaje o zákazníkovi.

Zde je navrhovaná definice nástroje MCP pro adaptér obalující pomocnou funkci.
Níže uvedené cvičení volá běžné metody Pythonu: neregistruje tuto
definici, neověřuje tato schémata ani nezpřístupňuje koncový bod protokolu MCP.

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

Identita ověřeného volajícího pochází z kontextu serveru, nikoli ze vstupu nástroje dodaného
modelem. Každou uloženou operaci omezte na:

- daného volajícího, tenanta nebo servisní účet;
- název a verzi nástroje; a
- hash normalizovaných vstupů určujících externí akci.

Hash vstupů odpovídá na jednoduchou otázku: „Žádá tento opakovaný pokus o stejný
požadavek?“ Pokud je klíč už přiřazen k jinému názvu, volání odmítněte.
Vrácení předchozího výsledku při změně vstupu by skrylo chybu v kontraktu.

Nárok uložte jedinou atomickou databázovou operací. „Atomická“ znamená, že dva pracovní procesy
nemohou oba zjistit, že záznam neexistuje, a stát se vlastníkem. Zámek omezený na proces
nestačí, pokud opakovaný pokus může přijmout jiná instance serveru.

Pracovní postup vytvoří klíč, když je akce `planned`zahájena. Ukázka pak
uchová tyto stavy:

- `claimed`: jeden pracovní proces si operaci rezervoval;
- `completed`: systém požadavků na podporu vrátil výsledek; a
- `verified`: čtení ze systému požadavků na podporu výsledek potvrdilo.

Pád může zanechat uložený stav na hodnotě `claimed` i poté, co byl požadavek
vytvořen. Každý neukončený nárok považujte za nejistý, dokud jej nevyřeší důkazy z externího systému.
Nepředpokládejte, že `claimed` znamená „nic se nestalo“.

## Před opakováním volání proveďte obnovu

Když volání nástroje selže, než odešlete další externí
zápis, zjistěte, co je známo:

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

Neúspěšná validace před voláním API systému požadavků na podporu je známé selhání.
Neopakujte volání se stejným neplatným vstupem: nejprve ho opravte. Pokud oprava změní
zamýšlený požadavek, vytvořte pro tuto novou akci nový klíč.

Pokud požadavek mohl dorazit do systému podpory, nejprve výsledek ověřte.
Ověření znamená porovnání uloženého nároku s autoritativním záznamem požadavku
na podporu. Pokud najdete přesně jeden odpovídající záznam, vraťte existující požadavek.
Opakujte volání pouze tehdy, když je s jistotou potvrzeno, že požadavek chybí, a smluvní podmínky navazujícího systému
umožňují bezpečný další pokus.

„Nenalezeno“ není vždy průkazné. U poskytovatele s vyhledáváním s případnou konzistencí
může být nutné omezenou dobu počkat a kontrolu zopakovat. Pokud systém nelze
prohledat, poskytuje rozporné výsledky nebo nedokáže bezpečně deduplikovat další
pokus, zastavte se a nahlaste `outcome unknown`. Zastavení v této situaci se někdy označuje jako
„selhání v uzavřeném režimu“: pracovní postup odmítne hádat.

## Důkazy, úlohy a zrušení

Odpověď nástroje sděluje, co nástroj nahlásil. Uložený kontrolní bod sděluje, co
zaznamenal pracovní postup. Nejsilnější důkaz pochází ze systému, který vlastní
výsledek: v tomto příkladu jde o čtení ze systému požadavků na podporu, které najde přesně jeden
odpovídající požadavek.

Sílu důkazů přizpůsobte riziku. ID zprávy od poskytovatele může stačit pro
oznámení s nízkým rizikem. Platby, nasazení a destruktivní akce mohou
vyžadovat stav od poskytovatele, záznam v účetní knize nebo důkazy z ruční kontroly.

Rozšíření MCP Tasks tento vzor doplňuje pro dlouhotrvající práci. ID úlohy
umožňuje klientovi po odpojení pokračovat v dotazování na stav, ale samo o sobě neidentifikuje
ani nededuplikuje samotný požadavek na podporu. Při použití Tasks jsou identifikátory propojeny
takto:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Zrušení je kooperativní, nikoli vrácení změn zpět. Po potvrzení zrušení může být požadavek na podporu stále vytvořen,
takže i nejistý výsledek je nutné
ověřit.

## Obnova pro každý způsob čekání

Vedlejší modul odpovídá na jednu otázku: proběhl můj zápis? MCP 2026-07-28 poskytuje
klientovi tři další způsoby čekání na práci a každý z nich selhává jinak. Žádný
z nich na tuto otázku neodpoví za vás:

| Vzor | Mechanismus MCP | Používaný datový proud | Kdo jej spouští | Co se stane při selhání | Co klient udělá dál | Cvičení |
| --- | --- | --- | --- | --- | --- | --- |
| **Zeptejte se znovu později** | Rozšíření Tasks, `io.modelcontextprotocol/tasks`: rozšíření Beta, které se používá volitelně, nikoli součást základního protokolu. Volání vrátí ID úlohy, na jejíž stav lze dotazovat pomocí `tasks/get`. | Žádný datový proud nezůstává otevřený. Každý dotaz na stav je samostatný požadavek. | Klient deklaruje rozšíření. Server pro každý požadavek rozhodne, zda vrátí úlohu. | Požadavek na zrušení `tasks/cancel` je potvrzen, zatímco úloha stále běží `working`. | Uchovávejte ID úlohy spolu s klíčem operace. Po zrušení před dalším zápisem ověřte výsledek. | [Cvičení s Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Řekněte mi, když se katalog změní** | Základní protokol `subscriptions/listen`. | Dlouhotrvající datový proud odpovědi na požadavek listen. | Klient tím, že určí typy oznámení, o která má zájem. | Datový proud skončí bez výsledku. Změna provedená během jeho výpadku se zpětně nepřehraje. | Znovu odešlete listen s novým ID požadavku a pak znovu načtěte záznam, na kterém záleží. | [Cvičení s odběry](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Řekněte mi, jak tento požadavek pokračuje** | Základní protokol `notifications/progress` pro požadavek `progressToken`. | Datový proud odpovědi na daný požadavek. | Klient odesláním požadavku `progressToken`. Server rozhodne, zda bude průběh hlásit. | Odpověď se ztratí poté, co zápis proběhl. | Odešlete nový požadavek s novým ID požadavku a **stejným** klíčem operace. | [Cvičení s odběry](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Udržujte tyto dvě vrstvy oddělené:

- **Mechanismy protokolu** určují, který požadavek, datový proud nebo identifikátor použijete dál.
  Ztracenou odpověď nelze obnovit: „Přerušený datový proud odpovědi způsobí ztrátu právě zpracovávaného
  požadavku; klienti **MUSÍ** jej znovu odeslat jako nový požadavek s novým ID
  požadavku“ ([záznam změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Abyste po výpadku datového proudu listen dál přijímali změny, otevřete nový
  a pomocí ID úlohy můžete znovu dotazovat na její stav.
- **Obnova ve vlastním vedlejším modulu** je inženýrský postup: klíč operace,
  atomický nárok, ověření u systému pravdy a zastavení,
  když je výsledek neznámý. Pouze tato vrstva brání tomu, aby opakovaný pokus vytvořil
  `T-0002`. Běží ve vašem kódu bez ohledu na chování protokolu.

Níže uvedené trasování pochází ze skutečných běhů cvičení přes transporty v paměti, takže
neukazuje skutečný výpadek sítě. Lekce o
[streamování v reálném čase](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
ukazuje každé trasování v plném rozsahu včetně příkazů, které ho zachytí a ověří.
Každý úryvek obsahuje jeden řádek na zprávu; `->` označuje směr od klienta k serveru, `<-`
od serveru ke klientovi, `XX` odpověď zahozenou testovacím přenosem a `#` to, co
viděla klientská aplikace. V úryvcích nejsou uvedena `jsonrpc`, metadata požadavku ani
některá pole výsledku; tato lekce uvádí všechna vynechaná pole.

### Potvrzení zrušení nevrací změny zpět

Z souboru [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kde `<taskId>` nahrazuje náhodné ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Co ukazuje:** server potvrdil zrušení, ale při dalším dotazu na stav se stále zobrazovalo
probíhající `working`. Specifikace
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
uvádí, že stav "**MŮŽE** zůstat `working` (nebo přejít do jiného neukončeného stavu)
i po potvrzení a že **MŮŽE** nakonec dosáhnout terminálního stavu jiného než
`cancelled` pokud se práce dokončila dřív, než mohlo zrušení nabýt účinku.“ Pokud
by šlo o zápis požadavku na podporu, přesto byste museli výsledek ověřit.

### Zmeškaná změna se zpětně nepřehraje

Z souboru [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
poté, co se odpojil datový proud listen `A`požadavku `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Co ukazuje:** nový datový proud má nové ID a nové potvrzení, ale
zápis provedený v době, kdy nebyl otevřen žádný datový proud, je dostupný pouze při čtení.
Oznámení považujte za pokyn k načtení systému pravdy, nikoli za záznam
změn.

### Ztracená odpověď vyžaduje stejný klíč operace

Z souboru [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
kde testovací přenos zahodí odpověď na požadavek s klíčem `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Co ukazuje:** toto je příběh `T-0001` ve skutečných zprávách MCP. Zápis
proběhl před ztrátou odpovědi. Opakování je nový požadavek s ID (4) se stejným
klíčem operace, takže server vrátí původní výsledek místo přidání
druhé úlohy. `-32001` je vlastní chybový kód timeoutu sady Python SDK, nikoli chyba specifikace.

## Proveďte cvičení s injektováním selhání

Ukázka používá dva soubory SQLite: jeden představuje úložiště operací a
druhý externí systém požadavků na podporu. Mezi
těmito soubory neprobíhá žádná transakce. Selhání se vyvolá poté, co se požadavek uloží, ale dříve, než
vedlejší modul zaznamená dokončení.

Přímá metoda Pythonu přijímá `caller_id` jako zástupný údaj za ověřený
kontext serveru. Nepřidávejte `caller_id` do schématu vstupu MCP ovládaného modelem
.

Před spuštěním testů odhadněte výsledek:

| Cesta | Výsledek po opakování | Počet požadavků |
| --- | --- | --- |
| Bezhlavé opakování | Vytvoří `T-0002` po ztrátě odpovědi `T-0001` | 2 |
| Opakování s ochranou | Vyhledá a vrátí `T-0001` | 1 |

Nainstalujte Python 3.13 s jeho standardním `sqlite3` modulem. Z kořenového adresáře repozitáře
spusťte:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

V systému Windows fungují stejné příkazy v PowerShellu; v případě potřeby nahraďte
`python` příkazem `py -3.13`. Příkaz končí `Ran 6 tests` a `OK`.
Vytvoří dočasné soubory SQLite a po testech je odstraní.

Pokud se Python nenajde, nainstalujte Python 3.13 a znovu otevřete terminál. Pokud příkaz
vypíše `No module named 'sqlite3'`, použijte instalaci Pythonu, která
obsahuje SQLite. Pokud se nenajdou žádné testy, zkontrolujte, zda je aktuální adresář
`08-BestPractices/reliability-sidecars/python` a příkaz spusťte znovu.

Šest testů ukazuje, že:

1. slepé opakování vytvoří duplicitní záznam;
2. po ztrátě odpovědi a restartu se z trvalého záznamu o nároku obnoví jeden tiket;
3. ověřené opakování znovu použije uložený výsledek;
4. změněný vstup nebo konfliktní externí důkazy se odmítnou;
5. existující nárok bez externích důkazů bezpečně zastaví zpracování; a
6. souběžné nároky připustí jednoho vlastníka, aniž by došlo ke zhoršení ověřeného výsledku.

Otevřete ukázku:

- [Implementace v Pythonu](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministické testy](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Projděte `test_guarded_retry_reconciles_after_response_loss` v testovacím souboru:
určete, kde první volání ztratí odpověď, kde restartovaný sidecar
znovu použije klíč a kde jsou ověření počtu tiketů a konečného stavu. Porovnejte
to s `test_naive_retry_repeats_a_committed_effect`. Pak vysvětlete, proč by nový
klíč pro stejnou akci obešel ochranu.

Kontrola vašeho vysvětlení: první volání zanechá trvalý `claimed` záznam
po vytvoření tiketu. Restartovaný sidecar najde tiket podle
stejného klíče, vrátí `T-0001`a zaznamená `verified`; počet tiketů zůstane
jeden. Nový klíč označuje jinou operaci a nemůže obnovit tento nárok.

Nyní projděte `test_existing_claim_without_evidence_does_not_repeat_effect` a
`test_same_key_with_different_input_is_rejected`. U každého si poznamenejte
uložený stav nebo změněný vstup, vyvolanou výjimku a to, zda vznikne druhý
tiket. Porovnejte své poznámky s ověřovacími tvrzeními: nejistý nárok
vyvolá `OperationInProgress`, změněný vstup vyvolá `OperationKeyConflict`,
a žádný z těchto případů neodůvodňuje vytvoření dalšího tiketu. Test konfliktu také
ověřuje, že neshodné externí důkazy vyvolají `ReconciliationConflict`.

Nakonec načrtněte, jak by vaše vlastní operace zápisu mohla pomocí klíče operace vyhledat záznam
cílového systému. Pokud cílový systém nedokáže určit, zda akci
potvrdil, popište, jak nejistý výsledek předáte
operátorovi, místo abyste hádali.

Ukázka záměrně vynechává časově omezené pronájmy zastaralých nároků. Zásady převzetí v produkčním prostředí
vyžadují pronájem s omezenou dobou platnosti, atomický převod vlastnictví a další externí
kontrolu před provedením.

## Volitelná komunitní implementace

Agent Enhancer Utilities je jednou z komunitních implementací tohoto
vzoru na úrovni aplikace. Jeho plánovač vybírá způsob obnovy a jeho
kontrolní bod zaznamenává stavy nároku a nejistého výsledku. Doménový nástroj nebo server MCP
stále provádí a ověřuje skutečnou akci. Tato služba není součástí
specifikace MCP a pro tuto lekci není nutná.

| Koncept lekce | Součást Agent Enhancer | Důležité omezení |
| --- | --- | --- |
| Plán obnovy | `workflow-guard-planner` | Nevolá doménový nástroj |
| Nárok a obnova | `workflow-checkpoint` | `external_proof` zůstává `false` |
| Přesné opakování sidecaru | `lab.invoke_tool` | Používá samostatný idempotentní klíč |
| Ověření skutečné akce | Vyhledání v cílovém systému/zpětné načtení | Spravuje doménový MCP |

Pro přesné opakování jednoho volání sidecaru `lab.invoke_tool` přijímá vnější
`idempotency_key`. Tento klíč identifikuje volání sidecaru; nejde o
obchodní `operation_key` klíč použitý pro tiket.

Označená veřejná smlouva a volitelný příklad využívající síť jsou k dispozici
zde:

- [Smlouva Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Příklad plánovače a simulované domény](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Tyto odkazy ilustrují vzor na úrovni aplikace. Netvrdí, že
hostovaná služba vyhovuje MCP `2026-07-28`a stav kontrolního bodu se nikdy nepovažuje
za externí důkaz tiketu.

## Kontrolní seznam pro produkční prostředí

- [ ] Před prvním externím pokusem vytvořte a uložte klíč operace.
- [ ] Navázat klíč na volajícího, verzi nástroje a normalizovaný hash vstupu.
- [ ] Při existujícím klíči odmítněte změněný vstup.
- [ ] Atomickou operací ve sdíleném úložišti připusťte jediného vlastníka.
- [ ] Pokud poskytovatel podporuje idempotenci, předejte mu klíč.
- [ ] Než provedete další zápis, vyřešte nejisté výsledky.
- [ ] Ověřené výsledky a důkazy uchovávejte po celou dobu okna pro opakování.
- [ ] Pokud nelze externí výsledek bezpečně zjistit, zastavte zpracování a předejte případ ke kontrole.

## Shrnutí a další kroky

Při vypršení časového limitu zůstává výsledek zápisu neznámý. Zachovejte stejný klíč operace,
ověřte záznam cílového systému a zastavte, pokud důkazy chybí nebo si
odporují. Místní ukázka demonstruje obnovu na úrovni aplikace, nikoli koncový bod MCP
ani úplnou implementaci pro produkční prostředí.

Předchozí: [Doporučené postupy při vývoji MCP](../README.md).
Další: [Případové studie](../../09-CaseStudy/README.md).

## Odkazy

- [Specifikace MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` pokyny k nástrojům](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Rozšíření MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` odběry](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` zrušení](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` protokol změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specifikace JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->