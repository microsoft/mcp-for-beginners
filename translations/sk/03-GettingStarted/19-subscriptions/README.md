# Predplatné a udalosti zmien

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa získavať informácie o zmenách namiesto ich opakovaného zisťovania. Klient otvorí
`subscriptions/listen` prúd, oznámi, ktoré zmeny ho zaujímajú, a znova načíta
údaje, až keď server nahlási zmenu. Naučíte sa aj, čo robiť, keď sa
prúd ukončí, pretože zmeškané udalosti sa nikdy neprehrávajú.

Predplatné si predstavte ako oznámenie o doručení. Nemusíte neustále kontrolovať
pred dverami. Počkáte na správu a potom si zásielku vyzdvihnete. Ak bol váš
telefón vypnutý, po jeho zapnutí raz skontrolujete, čo je pred dverami.

## Ciele výučby

- Otvorte `subscriptions/listen` prúd s filtrom oznámení.
- Skontrolujte potvrdený filter a ID predplatného.
- Znova načítajte zdroj, keď príde `ResourceUpdated` udalosť, a pochopte, prečo
  SDK najprv odstráni kópiu z vyrovnávacej pamäte.
- Rozlíšte riadne ukončenie od prerušenia prúdu.
- Znova začnite počúvať a po každom ukončení prúdu načítajte údaje.
- Rozlíšte prúd počúvania od samostatného volania, ktoré hlási priebeh,
  pomocou zaznamenaného prenosu.
- Zopakujte zápis, ktorého odpoveď sa stratila, bez jeho dvojitého vykonania; použite
  aplikačný kľúč operácie.

## Predpoklady

Dokončite [lekciu o klientovi](../02-client/README.md) a
[bezstavové požiadavky](../17-stateless-core/README.md).
[Laboratórium vyrovnávacej pamäte](../../04-PracticalImplementation/caching/README.md) vysvetľuje
`ttlMs` a `cache_mode`, ktoré sa používajú v tejto lekcii.

| Jazyk | Runtime | Pripnutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |

Nie sú potrebné cloudové zdroje ani prihlasovacie údaje k modelu. Laboratórium používa iba
transport. Verzie pre TypeScript a C# tu nie sú implementované; ich
neprítomnosť nedokazuje, že SDK má nejaké obmedzenie.

## Ako funguje predplatné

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

Klient vyberá požadované udalosti pomocou týchto polí filtra. Všetky sú
nepovinné; ak niektoré vynecháte, príslušnú udalosť nedostanete.

| Pole filtra | Udalosť prijatá klientom |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pre uvedené URI |

Špecifikácia [predplatných](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stanovuje tieto pravidlá:

- Server **nesmie** odoslať typ oznámenia, o ktorý klient nepožiadal.
- Server **musí** najprv odoslať `notifications/subscriptions/acknowledged` .
  Jeho filter je podmnožina toho, čo server súhlasil rešpektovať. Klient **by mal**
  ho porovnať s tým, o čo požiadal.
- Každá správa v prúde obsahuje
  `io.modelcontextprotocol/subscriptionId` v poli `_meta`. Jeho hodnota je
  ID JSON-RPC `subscriptions/listen` požiadavky. Pri použití stdio klienti
  **musia** ho použiť na priradenie oznámení k ich predplatnému.
- Klient **môže** mať súčasne viacero predplatných.
- Server, ktorý sám ukončí predplatné, **by mal** odpovedať na pôvodnú
  `subscriptions/listen` požiadavku s `complete` výsledkom. Ide o riadne
  ukončenie.
- Pri použití stdio musí klient po opätovnom pripojení **znova** odoslať požiadavku
  `subscriptions/listen` . Server neuchováva stav predplatného.

## Spustenie laboratória

Postupujte podľa pokynov v súbore [README riešenia v Pythone](solution/python/README.md). Klient
spustí server ako podproces a potom:

1. Načíta prázdnu tabuľu.
2. Začne počúvať aktualizácie `board://tasks`.
3. Pridá úlohu, počká na udalosť a znova načíta tabuľu.
4. Zavolá `import_tasks` so spätným volaním priebehu, zatiaľ čo prúd počúvania zostáva
   otvorený. Priebeh sa oznamuje spolu s volaním; na prúde počúvania príde jedna udalosť
   zmeny.
5. Zavolá `drain_subscriptions`, čím server riadne ukončí každý
   otvorený prúd, ako by to mohol urobiť počas nasadzovania.
6. Pridá ďalšiu úlohu, keď nikto nepočúva.
7. Znova začne počúvať a potom dvakrát načíta tabuľu: raz z vyrovnávacej pamäte a raz
   pomocou `cache_mode="refresh"`.

Očakávaný výstup so skrátenými medzerami. Hodnota `revision` tabule je počet jej úloh
:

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

| Výstup | Čo to ukazuje |
| --- | --- |
| `honored` | Server súhlasil s celým filtrom. Porovnajte ho so svojou požiadavkou. |
| `board_after_event` | Hodnota `ttlMs` tabule je 60 sekúnd, napriek tomu čítanie vrátilo aktuálne údaje. SDK odstránilo tabuľu z vyrovnávacej pamäte skôr, než vám odovzdalo udalosť. |
| `import_progress` | `[done, total]` Páry `notifications/progress`. Patria k `import_tasks` volaniu, nie k predplatnému. |
| `import_event` | Dávka vytvorila na prúde počúvania jednu udalosť zmeny. |
| `first_stream_end` | Slučka sa skončila bez chyby, takže server prúd zámerne uzavrel. |
| `cached_board_revision` | Štvrtá úloha bola pridaná, keď nikto nepočúval. Žiadna udalosť neprišla, takže vyrovnávacia pamäť stále obsahuje revíziu 3. |
| `refetched_board` | Opätovné načítanie po ďalšom začatí počúvania vráti zmenu, ktorú ste zmeškali. |

## Rozlíšenie prúdu počúvania od prúdu volania

Predplatné a volanie s hlásením priebehu sú samostatné požiadavky a každá
má vlastné správy. Nezamieňajte si ich:

| Čo chcete vedieť | Odoslaná požiadavka | Správy obsahujú |
| --- | --- | --- |
| „Oznám mi, keď sa tabuľa zmení“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, rovnaké ako ID požiadavky na počúvanie |
| „Povedz mi, ako tento úkon pokračuje“ | Každá požiadavka s `_meta.progressToken` | `params.progressToken`, rovnakým ako token odoslaný v tejto požiadavke |

Zaznamenajte skutočný prenos, aby ste si ho mohli prezrieť. `--record` spúšťa server za
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), proxy serverom stdio, ktorý
zapisuje jeden objekt JSON na správu:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Tento úryvok zo zaznamenaného spustenia zobrazuje oba prúdy prekladané cez jedno
pripojenie stdio, skrátené na jeden riadok na správu:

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

Kontrolný program označí prenos za neplatný, ak požiadavka iná než `server/discover` nemá
verziu protokolu `2026-07-28`, ak potvrdenie neobsahuje ID predplatného, ak
aktualizácia nie je priradená k požiadavke na počúvanie, ak volanie s hlásením priebehu
opätovne použije ID počúvania, ak priebeh obsahuje ID predplatného alebo ak
volanie nikdy nevráti výsledok. Posledný riadok úplného záznamu často obsahuje chybu
pre otvorenú `listen-2` požiadavku: `-32000 Connection closed`. Klient uzavrel
pripojenie bez toho, aby najprv ukončil toto počúvanie.

Záznamník funguje s ľubovoľným jazykom. Umiestnite ho pred príkaz servera,
ktorý spúšťa váš klient:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Opätovné vykonanie strateného zápisu bez jeho zdvojenia

Transporty z 2026-07-28 neumožňujú obnoviť stratenú odpoveď. Ak odpoveď nikdy
nepríde, klient môže požiadavku iba odoslať znova a opakovanie je **nová
požiadavka s novým ID JSON-RPC**. Protokol nedokáže klientovi povedať, či sa
prvý pokus už vykonal. Pri čítaní to nevadí. Pri zápise sa však môže
zmena vykonať dvakrát.

`add_task` prijíma voliteľný parameter `operation_key` s dĺžkou 8 až 128 znakov. Klient
vytvorí jeden kľúč pre každú zamýšľanú zmenu a pri každom opakovaní odošle rovnaký kľúč
pre túto zmenu. Server zaznamenáva výsledok pre každý kľúč. Opakované volanie vráti
výsledok `Already applied: <original message>` a znova nezapíše údaje ani
neodošle oznámenie.

Testy simulujú stratenú odpoveď: záznamový prenosový uzol zahodí prvú
`add_task` odpoveď, takže klient po jednej sekunde vyprší časový limit s chybou
`MCPError(-32001, "Request 'tools/call' timed out")`, a SDK odošle
`notifications/cancelled`. Zápis sa už vykonal. Klient ho potom zopakuje:

| Opakovanie | Stav tabule potom | Aktualizácie po linke | Odpoveď na opakovanie |
| --- | --- | --- | --- |
| S kľúčom `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Bez kľúča | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK zlúči rovnaké udalosti, ktoré ste si ešte neprečítali, takže prúd
> počúvania odovzdal jednu udalosť v **oboch** prípadoch, hoci server odoslal dve
> bez kľúča. Udalosť považujte za signál na opätovné načítanie, nie za záznam zmien.
> Zmeny počítajte z údajov alebo z prenosu, nikdy nie z odovzdaných udalostí.

Ide o technické postupy, nie pravidlá protokolu:

- Pri časových limitoch a prerušených pripojeniach opakujte požiadavku s rovnakým kľúčom. Potichu
  neopakujte chyby autentifikácie ani autorizácie. Výsledok nástroja s
  `isError: true` znamená, že volanie prebehlo; neopakujte ho naslepo.
- Zrušenie je požiadavka, nie záruka. Server môže zápis dokončiť
  skôr, než ju prijme `notifications/cancelled`.
- Táto tabuľa má jedného používateľa, takže jej kľúče platia pre celú tabuľu. Skutočná služba obmedzuje platnosť kľúčov
  na volajúceho a nástroj, po uplynutí retenčného obdobia ich zneplatňuje a
  ukladá každý kľúč v rovnakej transakcii ako zápis.

## Spracovanie všetkých spôsobov ukončenia prúdu

Udalosti sa nikdy neprehrávajú, takže každé ukončenie vedie k rovnakej obnove: znova začnite počúvať
a potom znova načítajte všetko, od čoho ste závislí, bez použitia kópie z vyrovnávacej pamäte. Rozdiel
je iba v tom, ako zistíte, že sa prúd ukončil.

| Spôsob ukončenia | Činnosť Python SDK | Čo urobiť |
| --- | --- | --- |
| Riadne ukončenie: server odošle `complete` výsledok | Slučka `async for` sa skončí normálne | Keď budete pripravení, znova začnite počúvať a potom načítajte údaje |
| Prerušený prúd: pripojenie zlyhá bez výsledku | Slučka vyvolá výnimku `SubscriptionLost` | V prípade potreby sa znova pripojte, začnite počúvať a potom načítajte údaje |
| Váš kód opustí blok `async with` spracovania | SDK zruší `subscriptions/listen` požiadavku | Nič, pokiaľ už udalosti nepotrebujete |
| Viac než 1 024 neprečítaných udalostí | SDK ukončí prúd ako stratený a vyvolá výnimku `SubscriptionLost` | Čítajte udalosti včas; znova začnite počúvať a načítajte údaje |

Opakovane nevolajte `listen()` na odpojenom klientovi. Test
[prerušenia pripojenia](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) ukazuje
postup obnovy:

1. Zistite `SubscriptionLost` kedy sa výstup transportu servera uzavrie bez
   záverečného `subscriptions/listen` výsledku.
2. Opustite kontexty starého predplatného a klienta, aby sa ich úlohy upratali.
3. Otvorte **nový transport a klienta**. V zdieľanej vyrovnávacej pamäti odpovedí môže stále byť
   aktuálne vyzerajúca, no zastaraná tabuľa; opätovné pripojenie ju neaktualizuje.
4. Znova odošlite `subscriptions/listen` a skontrolujte nové potvrdenie a filter.
5. Načítajte tabuľu pomocou `cache_mode="refresh"` a zosúlaďte tak zmeškané zmeny.
6. Následné udalosti spracúvajte bežným spôsobom. SDK pred odovzdaním každej udalosti odstráni zodpovedajúcu položku, takže tieto čítania nepotrebujú
   to urobiť osobitne `refresh`.

Test ponechá tabuľu v pamäti a zároveň vymení pripojenie. Uzavrie
transport pamäťového prúdu SDK, aby vyvolal EOF, namiesto vloženia
`SubscriptionLost` alebo použitia nástroja na riadne vyprázdnenie prvého prúdu.
Potom počas odpojenia vykoná zmenu, dokáže, že sa zmeškaná udalosť
neprehrá, a po obnovení prijme novú aktualizáciu. Ide o deterministický test
straty transportu, nie o test zlyhania TCP ani reštartu podprocesu.

Produkčná slučka obnovy by mala nahlásiť odpojenie, použiť obmedzené
čakanie s náhodným rozptylom a rešpektovať zrušenie. Potichu neopakujte chyby autentifikácie
ani autorizácie. Pred opätovným použitím zdieľanej vyrovnávacej pamäte znova overte kontext autorizácie;
naďalej platí [rozdelenie vyrovnávacej pamäte](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
aj po opätovnom pripojení.

> [!TIP]
> Znova načítajte údaje *až* po potvrdení nového prúdu, nie skôr. Inak by sa zmena vykonaná
> medzi opätovným načítaním a potvrdením nezachytila.

## Poznajte implementáciu servera

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) používa nízkoúrovňové `Server` rozhranie, aby si mohol
uchovať odkaz na obslužnú rutinu počúvania:

- `InMemorySubscriptionBus` prenáša udalosti v rámci jedného procesu. `add_task`
  zverejňuje `ResourceUpdated(uri="board://tasks")` v ňom po zmene
  tabule.
- `ListenHandler(bus)` obsluhuje `subscriptions/listen`. Odošle
  potvrdenie, filtruje udalosti pre každý prúd a označí každý rámec
  ID predplatného. `drain_subscriptions` volá svoju `close()` metódu, ktorá
  začne riadne ukončovať každý prúd bez toho, aby čakala na ich dokončenie.
- Výsledok nástenky obsahuje `ttlMs: 60000`. Doručené udalosti aktualizácie odstránia klientovu
  kópiu pred uplynutím platnosti, ale zmeškané udalosti to nedokážu. Po opätovnom prihlásení na odber obnovte údaje.

`MCPServer` vám vytvorí zbernicu a obslužný objekt. Publikujte z nástroja pomocou
`await ctx.notify_resource_updated(uri)` alebo
`await ctx.notify_tools_changed()`. Ak chcete vypnúť `subscriptions=False` nastavte na hodnotu
`subscriptions/listen` .

Nástenka a zbernica sú uložené v pamäti: po reštartovaní podprocesu s príkladom sa stratia jeho
úlohy. Ak potrebujete obnoviť stav po reštartovaní
servera, použite trvalé úložisko aplikácie; samotné opätovné pripojenie nezabezpečí trvalosť údajov.

Zbernica v pamäti doručuje udalosti iba klientom pripojeným k rovnakému procesu. Ak
spustíte viacero replík za nástrojom na vyvažovanie záťaže, odovzdajte `MCPServer` alebo
`ListenHandler` použite `SubscriptionBus` založenú na zdieľanej službe publish-subscribe
aby každá replika dostávala každú udalosť.

## Overenie správania

V adresári [`solution/python`](solution/python/README.md)spustite 14 testov v súbore
`test_subscriptions.py`. Používajú skutočných klientov SDK a overujú, že:

- Potvrdenie obsahuje ID odberu a požadovaný filter.
- Udalosť aktualizácie odstráni obsah nástenky z vyrovnávacej pamäte, takže ďalšie čítanie sa vykoná na serveri.
- Ak neexistuje odber, obsah nástenky vo vyrovnávacej pamäti zostane neaktuálny, kým neuplynie jeho TTL
  alebo kým údaje neobnovíte.
- Udalosť sa doručí iba streamom, ktorých filter jej zodpovedá.
- Pokojné zatvorenie ukončí slučku bez chyby; pri druhom počúvaní sa pridelí nové
  ID a opätovné načítanie vráti zmeškanú zmenu.
- Ukončenie prenosu EOF vyvolá chybu `SubscriptionLost`. Nový klient a prenos
  sa znova prihlásia na odber s novým ID, obnovia stále uloženú nástenku, nedostanú prehrané zmeškané udalosti
  a budú normálne dostávať ďalšie aktualizácie.
- Priebeh z volania `import_tasks` nesie token priebehu volania, ale neobsahuje
  ID odberu, zatiaľ čo jeho udalosť zmeny príde cez stream počúvania.
- Opakovanie po strate odpovede použije nové ID JSON-RPC. S kľúčom operácie bude na nástenke jedna úloha a po linke sa prenesie jedna aktualizácia.
  Bez kľúča bude na nástenke
  dve úlohy a po linke sa prenesú dve aktualizácie.
- Kontrola záznamu odmietne neprepojenú aktualizáciu, priebeh s ID odberu a požiadavku, ktorá deklaruje
  ID odberu. `2025-11-25`.
- `add_task` Odmietne prázdny názov a kľúč operácie kratší než osem
  znakov; `import_tasks` odmietne prázdnu dávku.
- Zdokumentovaný klient vypíše vyššie uvedený výstup a jeho zaznamenaný
  záznam stdio prejde kontrolou.

## Čo tento postup nahrádza

`subscriptions/listen` nahrádza `resources/subscribe`,
`resources/unsubscribe`a samostatný stream udalostí cez HTTP GET. Pri použití HTTP
každá požiadavka na počúvanie dostane vlastný stream odpovede a klient ho zruší jeho
zatvorením. Pri spojení, ktoré dohodlo staršiu verziu protokolu, SDK pre Python
vyvolá chybu `ListenNotSupportedError` a nasmeruje vás na staršie rozhranie API
`subscribe_resource()` . Pozrite si
[záznam zmien z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
a [čo sa zmenilo v 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`a
  `src/mcp/server/mcpserver/context.py`.
- Testovací prípad straty prenosu používa
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Špecifikáciu odberov](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Späť na [učebnú cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->