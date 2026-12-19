# Zpracování dat v reálném čase prostřednictvím MCP

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustitelné příklady používají Python **3.13.17** a `mcp` **2.3.0** ze souboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez započtení nastavení, stahování
a zřizování cloudových prostředků. Dokončete [modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Broker je služba, která přijímá a distribuuje události mezi aplikacemi.
Předplatné Pulsar určuje, jak si konzumenti rozdělují zprávy a potvrzují jejich přijetí.
Události odesílané serverem (SSE) jsou způsob, jak server odesílá události přes HTTP.

## Cíle výuky

- Rozlišovat streamování dat brokeru od streamování odpovědi MCP.
- Zpracovat omezenou dávku událostí s průběhem vázaným na požadavek.
- Používat zásady řízení zpětného tlaku, rušení, řazení a opakovaného přehrávání.
- Zvolit mezi úchytem úlohy, odběrem a průběhem požadavku a
  obnovit se po selhání každého z nich.
- Navrhnout integraci Kafka//Pulsar za interoperabilním koncovým bodem MCP.

## Spuštění příkladu

Začněte souborem `stream_observations` v
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Zpracuje 1–10
syntetických pozorování, po každém z nich oznámí průběh a vrátí konečný
strukturovaný výsledek. Syntetické hodnoty jsou výslovná testovací data, nikoli
náhradní řešení pro produkční provoz při selhání brokeru.

V části `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

test volá prostřednictvím oficiální sady SDK, ověřuje pořadí pozorování a tři
aktualizace průběhu a kontroluje konečný `resultType: "complete"`.
Ve výstupu klienta hledejte výsledek obsahující tři pozorování s hodnotami
sekvence `0`, `1`, a `2`. Pokud import Pythonu selže, aktivujte
prostředí z nastavení [modulu](../README.md#run-and-validate).
Adaptér [fronty](../../../../05-AdvancedTopics/samples/queue_transport.py) předvádí omezené
fronty s jednou zprávou a deterministické vyčištění přenosu.

## Tři různé streamy

| Stream | Účel | Doba života |
| --- | --- | --- |
| Téma brokeru | Trvalé události a kontrolní body | Nezávislé na MCP |
| Odpověď nástroje/průběh | Hlásí práci pro jednu operaci | Tento požadavek |
| `subscriptions/listen` | Oznámení o změnách po výslovném povolení | Jeden stream POST |

Neposílejte libovolnou telemetrii jako oznámení o změně prostředku MCP ani nenechávejte
požadavek nástroje otevřený navždy jako obecný odběr brokeru. Zpřístupněte omezené
dotazy, snímky nebo úchyty kurzoru vytvořené serverem, které jsou vhodné pro
danou aplikaci. Úchyty musí vypršet, musí je být možné odvolat a při každém použití musí být ověřena oprávnění.

MCP nemá inicializaci platnou pro celé připojení ani protokolovou relaci. Při přerušení
proudu odpovědi se ztratí právě probíhající požadavek; současné Streamable HTTP nepodporuje
obnovení pomocí ID událostí SSE ani `Last-Event-ID`. Kurzor aplikace může
podporovat záměrné opakované přehrání, nejde však o obnovitelnost přenosu.

## Zeptejte se znovu později, řekněte mi, až se to změní, nebo mi řekněte, jak to pokračuje

Když klient nemůže jednoduše čekat na odpověď, klade jednu ze tří
otázek. MCP 2026-07-28 na každou odpovídá jiným mechanismem a každý z nich
selhává jinak. Vybírejte podle toho, na co se ptáte, nikoli podle slova
„streamování“:

| Vzor | Mechanismus MCP | Použitý stream | Kdo jej zahajuje | Co se stane při selhání | Co klient udělá dál | Cvičení |
| --- | --- | --- | --- | --- | --- | --- |
| **Zeptejte se znovu později** | Rozšíření Tasks, `io.modelcontextprotocol/tasks`. Jde o rozšíření Beta, které je třeba výslovně povolit; není součástí základního protokolu. Volání vrátí úchyt úlohy; poté použijete `tasks/get`, `tasks/update`, a `tasks/cancel`. | Žádný stream nezůstává otevřený. Každé dotázání je krátký požadavek s vlastní odpovědí. | Klient deklaruje rozšíření. Server rozhoduje u každého požadavku zvlášť, zda vrátí úchyt. | volání jiného klienta `tasks/get` získá `-32602`. `tasks/cancel` je potvrzeno, zatímco úloha stále `working`. | Uložte ID úlohy do trvalého úložiště a dotazujte se v intervalu `pollIntervalMs` dokud úloha nedosáhne konečného stavu. | [Cvičení s Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Řekněte mi, až se katalog změní** | Základní protokol `subscriptions/listen`, s filtry, jako jsou `toolsListChanged` nebo `resourceSubscriptions`, potvrzením a oznámeními označenými ID odběru. | Vlastní dlouhotrvající stream odpovědi požadavku naslouchání. | Klient tím, že uvede typy oznámení, které chce dostávat. | Stream skončí bez `subscriptions/listen` výsledku. Změna provedená během výpadku se nepřehraje. | Znovu naslouchejte s novým ID požadavku, počkejte na nové potvrzení a pak znovu načtěte potřebná data. | [Cvičení s odběry](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Řekněte mi, jak tento požadavek pokračuje** | Základní protokol `notifications/progress`, spárovaný s `progressToken` odeslaným požadavkem v `_meta`. | Stream odpovědi právě tohoto požadavku. | Klient odesláním zprávy `progressToken`. Server rozhodne, zda bude průběh hlásit. | Odpověď se ztratí poté, co průběh dosáhne hodnoty 2 z 2. Stream se nijak neobnoví a odpověď se znovu nedoručí. | Znovu načtěte data, abyste zjistili výsledek, nebo odešlete nový požadavek s novým ID požadavku. U zápisu odešlete klíč operace. | [Cvičení s odběry, stream volání](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Můžete je použít společně. Cvičení s odběry ponechává otevřený stream naslouchání
a současně volá nástroj, který hlásí průběh; klient tyto dvě věci rozlišuje
pomocí `subscriptionId` a `progressToken`.

### Zachycení a kontrola tras

Každá níže uvedená trasovací ukázka pochází ze skutečného běhu vlastního kódu serveru v rámci cvičení,
nikoli z ručně napsaného příkladu. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) spouští
každý scénář v samostatném procesu Pythonu, zaznamenává každou zprávu a vkládá
jedno selhání. Spusťte `05-AdvancedTopics/mcp-realtimestreaming/traces`, příkazem:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` znovu spustí obě cvičení a porovná čerstvý záznam s uloženými
testovacími daty. Vypíše `Checked 3 fixtures: a fresh capture of each lab matches.`
Spusťte skript bez `--check` chcete-li po změně cvičení přepsat testovací data.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) čte pouze uložená testovací data, takže
nepotřebuje síť. Na konci vypíše `Ran 19 tests` a `OK`, přičemž každý test je
pojmenován podle tvrzení, které ověřuje, například
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Každá ukázka je zkrácena na jeden řádek pro každou zprávu:

- `->` označuje směr od klienta k serveru, `<-` směr od serveru ke klientovi a `XX` zprávu serveru,
  kterou testovací relé zahodilo.
- `#` řádky ukazují, co viděla klientská aplikace, nebo krok provedený cvičením.
- Z ukázek jsou vynechány `jsonrpc`, protokolová verze pro každý požadavek, `_meta` (informace o klientovi a jeho možnostech
  a tipy pro mezipaměť, TTL, časová razítka úloh,), obsah
  `isError: false`a `type`prostředku `uri` a `mimeType` ve výsledcích čtení. Vynechány jsou také výměny
  a `server/discover` . Zachovány jsou `tools/list`
  a ID odběru. Testovací data `progressToken` obsahují všechny zprávy a
  ověřuje každý řádek ukázky vůči nim. `test_readme_excerpts_come_from_the_fixtures`
  Trasovací ukázka selhání: zeptejte se znovu později

### Zdroj:

tasks-ask-again-later.json [zachyceno z](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
cvičení Python Tasks [přes Streamable HTTP v paměti. Každý pár](../mcp-tasks/solution/python/README.md)
a `->` obsahuje jeden požadavek POST a jeho `<-` odpověď HTTP. Alice a Bob jsou samostatní klienti s vlastními nosnými
tokeny, takže každý začíná s ID požadavku 1;
nahrazuje náhodné ID úlohy a testovací data nikdy nezaznamenávají `server/discover`. `<taskId>`
hlavičku. `Authorization`
Co ukazuje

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

**úchyt úlohy není přihlašovací údaj a potvrzení zrušení:** neznamená konec práce. Bobovi je přístup odepřen a úloha Alice zůstává
ve stavu
až do pozdějšího dotázání, které ukáže `working` V odpovědi `cancelled`.

popisuje samotnou odpověď, `tasks/get` a `resultType: "complete"` popisuje úlohu. Tato pravidla vycházejí ze
specifikace `status` Tasks
[Zrušení úlohy](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [„Při úspěchu server](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  MUST **potvrdit požadavek prázdným** výsledkem.“ Pozorovatelný stav úlohy
  MAY "**zůstat** nebo přejít do jiného `working` (nekonečného stavu
  po potvrzení.“ „Zrušení je) kooperativní
  **Požadavek signalizuje záměr a server rozhoduje, zda**: a kdy mu vyhoví.“
  Bezpečnostní aspekty
- [„Servery](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  MUST **provádět ověření a kontrolu oprávnění u každého** požadavku souvisejícího s úlohou, aby bylo zajištěno, že má klient oprávnění k přístupu k
  úloze.“
  Dotazování na úlohu
- [„Klienti](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  SHOULD **ukládat ID úloh do trvalého úložiště, aby bylo možné po pádu nebo restartu** pokračovat v dotazování.“
  V případě „neplatného nebo neexistujícího

“ specifikace v části `taskId`chyby protokolu
[uvádí: „Servery](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
MUST **vracet tuto chybu pro** “, tedy `tasks/get`. Specifikace `-32602`neurčuje chybu pro úlohu jiného volajícího. Vrácení stejné
chyby je osvědčený postup v tomto cvičení,
`-32602` aby volající nemohl
[zjistit, zda úloha někoho jiného existuje. Specifikace také klientovi umožňuje přestat](../mcp-tasks/README.md#practice-in-this-lab)se dotazovat, jakmile zavolá
. Pokud je pro vás výsledek důležitý, pokračujte
v dotazování: práce může být stále dokončena jako `tasks/cancel`Trasovací ukázka selhání: řekněte mi, až se katalog změní
Zdroj: `completed`.

### subscriptions-catalog-changes.json

zachyceno z
[cvičení s odběry](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
prostřednictvím streamů v paměti oficiální sady SDK, které přenášejí stejné zprávy jako [stdio.](../../03-GettingStarted/19-subscriptions/README.md)
, a
jsou tři klientská připojení k jednomu serveru a `A`, `writer`jedné nástěnce. ID požadavků vytvořila samotná sada SDK a žádná z nich nejsou skryta. `B` Co ukazuje
nový stream naslouchání dostane nové ID a nové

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

**potvrzení, ale ne změnu, kterou klient zmeškal. O změně se klient dozví:** pouze opětovným načtením nástěnky, jejíž revize se změnila z
0 na revizi 1.
`Missed during disconnect` Tato pravidla vycházejí ze stránky
Subscriptions

:
[Potvrzení](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
„Server

- [MUST](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  odeslat **jako** první zprávu nesoucí ID odběru v `notifications/subscriptions/acknowledged` pod
  Řádné ukončení `_meta` přenos, který se uzavře bez výsledku dokončení, „signalizuje
  `io.modelcontextprotocol/subscriptionId`".
- [neočekávané odpojení, které klient](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  MAY
  považovat za podnět k **opětovnému připojení“. U stdio klient „** MUST
  znovu odeslat **kvůli** opětovnému vytvoření odběrů — server mezi opětovnými připojeními neuchovává jejich stav.“ `subscriptions/listen` V novém streamu se zmeškaná změna znovu nedoručí, takže klient ji dožene
  opětovným načtením po novém potvrzení. Cvičení odebírá aktualizace jednoho
  prostředku. Filtry

, a
používají stejný stream naslouchání, potvrzení a
obnovu, ale tato ukázka je neprocvičuje. `toolsListChanged`, `promptsListChanged`Trasovací ukázka selhání: řekněte mi, jak tento požadavek pokračuje
`resourcesListChanged` Zdroj:
progress-request-status.json

### zachyceno z nástrojů cvičení s odběry

a [přes stejné streamy v paměti. Připojení](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
už má otevřený stream naslouchání `import_tasks` . Relé zahodí dvě odpovědi: `add_task` výsledek po
obou oznámeních o průběhu a odpověď na požadavek s klíčem `C` . Jednosekundový časový limit sady SDK pak oznámí
`listen-1` Co ukazuje `import_tasks` průběh dosáhl hodnoty 2 z 2, ale odpověď nikdy nedorazila, takže
nelze zjistit výsledek. `add_task`V odpovědi
„ `-32001`.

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

**“:** “
průběh klientovi sděloval, že práce probíhá, nikoli jak skončila. Klient
se o výsledku importu dozví až při čtení a zápis zopakuje jako nový požadavek
(ID 4, nikoli 3) se stejným klíčem operace, který server neprovede
dvakrát.

Tato pravidla vycházejí ze specifikace:

- [Changelog, zásadní změna 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Oznámení vázaná na požadavek, jako například `notifications/progress` a
  `notifications/message` nadále proudí v proudu odpovědi
  požadavku, ke kterému se vztahují, nikoli v `subscriptions/listen` proudu.“
- [Changelog, zásadní změna 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Při přerušení proudu odpovědi se ztratí právě zpracovávaný požadavek; klienti **MUSÍ**
  jej znovu odeslat jako nový požadavek s novým ID požadavku.“
- [Průběh](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Oznámení o průběhu **MUSÍ** po dokončení skončit.“
- [Zrušení](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  přes stdio: „Klient **MUSÍ** odeslat oznámení odkazující na ID požadavku.“ V případě Streamable HTTP je „zavření proudu `notifications/cancelled`
  odpovědí SSE signálem ke zrušení.“
  odpovědí SSE signálem ke zrušení.“

V těchto proudech v paměti, stejně jako u stdio, sdílejí aktualizace naslouchání a oznámení o průběhu
jeden kanál; `subscriptionId` a `progressToken` oddělte je. V případě
Streamable HTTP by oznámení o průběhu putovala ve vlastním proudu SSE odpovědi `tools/call` požadavku POST.
odpovědi. `-32001` je kód timeoutu Python SDK, nikoli chyba specifikace:
changelog ponechává `-32000` na `-32019` definici implementace. Argument
`operation_key` je inženýrskou praxí této laboratoře, nikoli vlastností protokolu; viz
část o [pomocných komponentách pro spolehlivost](../../08-BestPractices/reliability-sidecars/README.md).

## Připojení Kafky nebo Pulsaru za nástroj

Ponechte standardní server MCP jako veřejné rozhraní a interně používejte konzumenta brokeru.
U Kafky definujte oprávnění pro oddíly tématu,/vlastnictví skupiny konzumentů, potvrzování offsetů a zpracování duplicit. U Pulsaru
definujte typ odběru, potvrzování, záporná potvrzení a
zásady opětovného doručování. Nepoužívejte téma ani odběr zadané modelem k obcházení
seznamu povolených položek.
seznamu povolených položek.

Omezte interní fronty a používejte řízení zpětného tlaku namísto neomezeného využití paměti.
Předávejte termíny a požadavky na zrušení a při úklidu životního cyklu zavírejte
konzumenty. Oddělte potvrzení přijetí od úspěšného zpracování.
Bezpečný kontrolní bod zaznamenejte až po splnění aplikačního invariantu.
MCP ani broker automaticky nezaručují provedení vedlejšího účinku právě jednou.

U IoT používejte čas události a počítejte s opožděnými údaji. Při finančních nebo provozních
rozhodnutích nezaměňujte nízkou latenci za správnost; definujte zásady pro zastaralá data a
data mimo pořadí. V analytice oddělte opakované přehrávání/a úlohy zpětného doplnění dat od
interaktivních požadavků a chraňte sdílené kvóty.

## Ověření a omezení důkazů

Nahraďte producenta syntetických pozorování brokerem, který máte pod kontrolou, a zachovejte
omezené rozhraní nástroje. Otestujte duplicitní události i události mimo pořadí, selhání konzumenta,
vypršelý kurzor, zrušení a zaplněnou interní frontu. Měřte
stáří událostí od konce ke konci i latenci požadavků.

Místní příklad ověřuje hranici MCP; neprokazuje živé připojení ke
Kafce/ani Pulsaru, trvalé opětovné přehrávání, nasazení do cloudu, propustnost ani
úplnou platformu pro zpracování událostí. Ověřte je pomocí zprovozněných brokerů.

Záznamy selhání používají přenosy v paměti a falešné hodiny. Nezachycují
skutečné přerušení sítě, přerušení proudu odpovědi Streamable HTTP uprostřed
průběhu ani laboratoř C# Tasks.

## Kontrola a shrnutí

Je proud oznámení o průběhu z jednoho volání nástroje trvalým odběrem brokeru?
Ne. Patří k danému požadavku; trvalé opětovné přehrávání a kontrolní body jsou samostatné
záležitosti aplikace a brokeru. Místní příklad zpracovává omezenou
syntetickou dávku, nikoli živé události.

Server potvrdil váš `tasks/cancel`. Je práce hotová? Ne
nutně. Zrušení probíhá na základě spolupráce, proto dál dotazujte na stav, pokud na výsledku
záleží. A pokud se váš proud naslouchání přeruší, znovu se připojte a znovu načtěte data: nový
proud nepřehraje to, co jste zmeškali.

## Co dál

**Předchozí:** [vyhledávání na webu](../web-search-mcp/README.md) ·
**Další:** [vyhledávání na webu v reálném čase](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->