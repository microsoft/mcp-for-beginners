# Odbery a udalosti zmien

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa dozvedieť o zmenách namiesto ich pravidelného zisťovania. Klient otvorí
`subscriptions/listen` prúd, uvedie, ktoré zmeny ho zaujímajú, a znova načíta
údaje iba vtedy, keď server oznámi zmenu. Naučíte sa tiež, čo robiť, keď sa
prúd ukončí, pretože zmeškané udalosti sa nikdy neprehrávajú.

Predstavte si odber ako upozornenie na doručenie. Nebudete neustále kontrolovať
predsieň. Počkáte na správu a potom si pôjdete po balík. Ak bol váš
telefón vypnutý, po jeho zapnutí raz skontrolujete predsieň.

## Ciele výučby

- Otvoriť `subscriptions/listen` prúd s filtrom upozornení.
- Skontrolovať potvrdený filter a ID odberu.
- Znova načítať zdroj, keď príde `ResourceUpdated` udalosť, a pochopiť, prečo
  SDK najprv odstráni kópiu z vyrovnávacej pamäte.
- Rozlíšiť riadne ukončenie od prerušenia prúdu.
- Znova začať počúvať a načítať údaje po každom ukončení prúdu.
- Rozlíšiť prúd na počúvanie od samostatného volania, ktoré hlási priebeh,
  pomocou zaznamenanej výmeny správ.
- Opakovať zápis, ktorého odpoveď sa stratila, bez jeho dvojitého vykonania, pomocou
  kľúča operácie na úrovni aplikácie.

## Predpoklady

Dokončite [lekciu o klientoch](../02-client/README.md) a
[bezstavové požiadavky](../17-stateless-core/README.md).
[laboratórium o vyrovnávacej pamäti](../../04-PracticalImplementation/caching/README.md) vysvetľuje
`ttlMs` a `cache_mode`, ktoré sa používajú v tejto lekcii.

| Jazyk | Prostredie behu | Pripnutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |

Nepotrebujete cloudové zdroje ani prihlasovacie údaje modelu. Laboratórium používa iba prenos
stdio. Verzie pre TypeScript a C# tu nie sú implementované; ich
neprítomnosť neznamená, že SDK má nejaké obmedzenie.

## Ako funguje odber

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

Klient si pomocou týchto polí filtra vyberá požadované udalosti. Všetky sú
nepovinné; ak niektoré pole vynecháte, danú udalosť nedostanete.

| Pole filtra | Udalosť prijatá klientom |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pre uvedené URI |

Špecifikácia [odberov](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stanovuje tieto pravidlá:

- Server **nesmie** odoslať typ upozornenia, o ktorý klient nepožiadal.
- Server **musí** odoslať najprv `notifications/subscriptions/acknowledged` .
  Jeho filter je podmnožinou toho, čo server súhlasil akceptovať. Klient **by mal**
  ho porovnať s tým, o čo požiadal.
- Každá správa v prúde obsahuje
  `io.modelcontextprotocol/subscriptionId` v `_meta`. Jeho hodnota je
  ID požiadavky JSON-RPC. Pri prenose stdio ho klienti `subscriptions/listen` požiadavky. Pri prenose stdio klienti
  **musia** použiť na priradenie upozornení k ich odberu.
- Klient **môže** mať naraz viacero odberov.
- Server, ktorý sám ukončuje odber, **by mal** odpovedať na pôvodnú
  `subscriptions/listen` požiadavku výsledkom. To je riadne `complete` ukončenie
  .
- Pri prenose stdio musí klient po opätovnom pripojení **odoslať** požiadavku znova
  `subscriptions/listen` . Server neuchováva stav odberu.

## Spustenie laboratória

Postupujte podľa pokynov v súbore [README riešenia v jazyku Python](solution/python/README.md). Klient
spustí server ako podproces a potom:

1. Načíta prázdnu tabuľu.
2. Začne počúvať aktualizácie `board://tasks`.
3. Pridá úlohu, počká na udalosť a znova načíta tabuľu.
4. Zavolá `import_tasks` s funkciou spätného volania priebehu, zatiaľ čo prúd na počúvanie zostáva
   otvorený. Priebeh sa hlási spolu s volaním; jedna udalosť zmeny príde v
   prúde na počúvanie.
5. Zavolá `drain_subscriptions`, čím server riadne ukončí každý
   otvorený prúd, ako by to mohol urobiť počas nasadenia.
6. Pridá ďalšiu úlohu, keď nikto nepočúva.
7. Znova začne počúvať a potom dvakrát načíta tabuľu: raz z vyrovnávacej pamäte a raz
   pomocou `cache_mode="refresh"`.

Očakávaný výstup so skrátenými medzerami. Hodnota `revision` tabule predstavuje počet jej úloh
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
| `honored` | Server akceptoval celý filter. Porovnajte ho so svojou požiadavkou. |
| `board_after_event` | Hodnota `ttlMs` tabule je 60 sekúnd, napriek tomu načítanie vrátilo čerstvé údaje. SDK odstránilo tabuľu z vyrovnávacej pamäte ešte predtým, než vám odovzdalo udalosť. |
| `import_progress` | `[done, total]` Dvojice pochádzajúce z `notifications/progress`. Patria k `import_tasks` volaniu, nie k odberu. |
| `import_event` | Dávka vytvorila jednu udalosť zmeny v prúde na počúvanie. |
| `first_stream_end` | Slučka sa skončila bez chyby, takže server prúd zámerne uzavrel. |
| `cached_board_revision` | Štvrtá úloha bola pridaná, keď nikto nepočúval. Neprišla žiadna udalosť, takže vyrovnávacia pamäť stále obsahuje revíziu 3. |
| `refetched_board` | Opätovné načítanie po tom, čo znova začnete počúvať, vráti zmeškanú zmenu. |

## Rozlíšenie prúdu na počúvanie od prúdu volania

Odber a volanie hlásiace priebeh sú samostatné požiadavky a každá
má svoje vlastné správy. Nezamieňajte si ich:

| Čo chcete vedieť | Požiadajte pomocou | Správy obsahujú |
| --- | --- | --- |
| „Upozorni ma, keď sa tabuľa zmení“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, zhodné s ID požiadavky na počúvanie |
| „Povedz mi, ako postupuje táto požiadavka“ | Každá požiadavka s `_meta.progressToken` | `params.progressToken`, zhodným s tokenom odoslaným danou požiadavkou |

Zaznamenajte skutočnú komunikáciu a pozrite sa na ňu. `--record` spúšťa server na pozadí
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), ako proxy server stdio, ktorý
zapisuje jeden objekt JSON na každú správu:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Tento úryvok zo zaznamenaného behu ukazuje dva prúdy prekladané v rámci jedného
spojenia stdio, skrátené na jeden riadok na správu:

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

Kontrola zlyhá, ak v zaznamenanej komunikácii nie je pri požiadavke inej než `server/discover` uvedená
verzia protokolu `2026-07-28`, ak potvrdenie neobsahuje ID odberu, ak
aktualizácia nie je priradená k požiadavke na počúvanie, ak volanie hlásiace priebeh
opätovne použije ID počúvania, ak priebeh obsahuje ID odberu alebo ak
volanie nikdy nevráti výsledok. Posledný riadok úplného záznamu často obsahuje chybu
pre otvorenú `listen-2` požiadavku `-32000 Connection closed`: klient uzavrel
spojenie bez toho, aby najprv ukončil toto počúvanie.

Záznamník funguje v ľubovoľnom jazyku. Umiestnite ho pred príkaz servera,
ktorý spúšťa váš klient:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Opakovanie strateného zápisu bez jeho duplikovania

Prenosy z 2026-07-28 neumožňujú obnoviť stratenú odpoveď. Ak odpoveď nikdy
nepríde, klient môže požiadavku iba odoslať znova a opakovaná požiadavka je **nová
požiadavka s novým ID JSON-RPC**. Protokol nedokáže klientovi oznámiť, či sa
prvý pokus už vykonal. Pri čítaní to nepredstavuje problém. Pri zápise sa však môže
zmena uplatniť dvakrát.

`add_task` prijíma nepovinný `operation_key` kľúč s dĺžkou 8 až 128 znakov. Klient
vytvorí jeden kľúč pre každú zamýšľanú zmenu a pri každom opakovaní tejto zmeny odošle
ten istý kľúč. Server zaznamená výsledok každého kľúča. Opakovaná požiadavka vráti
uložený výsledok `Already applied: <original message>` a zápis ani
opätovné zverejnenie nevykoná.

Testy simulujú stratenú odpoveď: zaznamenávajúci prenosový most zahodí prvú
`add_task` odpoveď, takže klient po jednej sekunde vyprší časový limit s chybou
`MCPError(-32001, "Request 'tools/call' timed out")`, a SDK odošle
`notifications/cancelled`. Zápis sa už vykonal. Klient ho potom zopakuje:

| Opakovanie | Stav tabule potom | Aktualizácie v prenose | Odpoveď pri opakovaní |
| --- | --- | --- | --- |
| S kľúčom `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Bez kľúča | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK pre Python zlúči totožné udalosti, ktoré ste ešte neprečítali, takže prúd na
> počúvanie v oboch behoch vrátil jednu udalosť, **hoci** server odoslal dve udalosti
> bez kľúča. Udalosť považujte za podnet na opätovné načítanie, nie za záznam zmien.
> Zmeny počítajte z údajov alebo z prenosu, nikdy nie z vrátených udalostí.

Ide o inžinierske postupy, nie o pravidlá protokolu:

- Opakujte požiadavky po vypršaní časového limitu a pri prerušených spojeniach, vždy s rovnakým kľúčom. Potichu
  neopakujte zlyhania overenia totožnosti ani oprávnení. Výsledok nástroja s hodnotou
  `isError: true` znamená, že sa volanie vykonalo; neopakujte ho naslepo.
- Zrušenie je požiadavka, nie záruka. Server môže dokončiť zápis
  skôr, než zrušenie zaznamená. `notifications/cancelled`.
- Táto tabuľa má jedného používateľa, preto sú jej kľúče platné pre celú tabuľu. Skutočná služba obmedzuje platnosť
  kľúčov na volajúceho a nástroj, po uplynutí retenčnej lehoty ich odstráni a
  ukladá každý kľúč v rovnakej transakcii ako zápis.

## Spracovanie všetkých spôsobov ukončenia prúdu

Udalosti sa nikdy neprehrávajú, preto po každom ukončení treba postupovať rovnako: znova začať počúvať
a potom znova načítať všetko, od čoho závisíte, pričom obídete kópiu z vyrovnávacej pamäte. Rozdiel
spočíva iba v tom, ako zistíte, že sa prúd ukončil.

| Spôsob ukončenia | Správanie SDK pre Python | Čo urobiť |
| --- | --- | --- |
| Riadne ukončenie: server odošle `complete` výsledok | Cyklus `async for` sa normálne skončí | Keď budete pripravení, znova začnite počúvať a potom údaje načítajte |
| Prerušený prúd: spojenie zlyhá bez výsledku | Cyklus vyvolá výnimku `SubscriptionLost` | V prípade potreby sa znova pripojte, znova začnite počúvať a potom údaje načítajte |
| Váš kód opustí blok `async with` with | SDK zruší požiadavku `subscriptions/listen` požiadavku | Nič, ak už udalosti nepotrebujete |
| Viac ako 1 024 neprečítaných udalostí | SDK ukončí prúd ako stratený a vyvolá výnimku `SubscriptionLost` | Čítajte udalosti včas; znova začnite počúvať a načítajte údaje |

Nevolajte opakovane `listen()` na odpojenom klientovi. Test
[prerušeného spojenia](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) ukazuje
postup obnovy:

1. Zistite `SubscriptionLost` keď sa výstup prenosu servera uzavrie bez
   záverečného `subscriptions/listen` výsledku.
2. Opustite kontexty starého odberu a klienta, aby sa ich úlohy upratali.
3. Otvorte **nový prenos a klienta**. Zdieľaná vyrovnávacia pamäť odpovedí môže stále obsahovať
   tabuľu, ktorá vyzerá aktuálne, ale je zastaraná; opätovné pripojenie ju neaktualizuje.
4. Odošlite `subscriptions/listen` požiadavku znova a skontrolujte nové potvrdenie a filter.
5. Načítajte tabuľu pomocou `cache_mode="refresh"` na zosúladenie zmeškaných zmien.
6. Následné udalosti spracujte obvyklým spôsobom. SDK pred odovzdaním každej udalosti odstráni zodpovedajúcu položku,
   preto pri týchto načítaniach netreba `refresh`.

Test ponechá tabuľu v pamäti a zároveň nahradí spojenie. Uzavrie
prenos SDK typu memory-stream, aby vyvolal EOF, namiesto toho, aby vložil
`SubscriptionLost` alebo zavolal nástroj na riadne odčerpanie prvého prúdu.
Potom vykoná zmenu počas odpojenia, preukáže, že sa žiadna zmeškaná udalosť
neprehrá, a po obnove prijme novú aktualizáciu. Ide o deterministický
test straty prenosu, nie o test zlyhania TCP ani reštartu podprocesu.

Slučka obnovy v produkčnom prostredí by mala hlásiť odpojenie, uplatňovať obmedzené
čakanie s náhodným rozptylom a rešpektovať zrušenie. Potichu neopakujte zlyhania overenia totožnosti
ani oprávnení. Pred opätovným použitím zdieľanej vyrovnávacej pamäte znova overte kontext oprávnení;
stále platí [rozdelenie vyrovnávacej pamäte](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
aj po opätovnom pripojení.

> [!TIP]
> Údaje načítajte znova *až* po potvrdení nového prúdu, nie skôr. Inak by sa zmena vykonaná
> medzi opätovným načítaním a potvrdením stratila.

## Pochopenie servera

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) používa nízkoúrovňové `Server` rozhranie, aby mohol
uchovávať referenciu na obslužnú funkciu počúvania:

- `InMemorySubscriptionBus` prenáša udalosti v rámci jedného procesu. `add_task`
  zverejňuje `ResourceUpdated(uri="board://tasks")` udalosti v ňom po zmene
  tabule.
- `ListenHandler(bus)` obsluhuje `subscriptions/listen`. Odošle
  potvrdenie, filtruje udalosti pre každý prúd a označí každý rámec
  ID odberu. `drain_subscriptions` volá svoju `close()` metódu, ktorá
  spustí riadne ukončenie každého prúdu a nečaká na ich dokončenie.
- Výsledok tabule má `ttlMs: 60000`. Doručené udalosti aktualizácie odstránia
  kópiu klienta pred uplynutím platnosti, no zmeškané udalosti to nedokážu. Po opätovnom prihlásení načítajte údaje znova.

`MCPServer` vám vytvorí zbernicu a obslužnú funkciu. Publikujte z nástroja pomocou
`await ctx.notify_resource_updated(uri)` alebo
`await ctx.notify_tools_changed()`. Odovzdajte `subscriptions=False` na
`subscriptions/listen` vypnutie.

Tabuľa a zbernica sú uložené v pamäti: po reštartovaní ukážkového podprocesu sa stratia jej
úlohy. Ak potrebujete obnoviť stav po
reštartovaní servera, použite trvalé úložisko aplikácie; samotné opätovné pripojenie nezabezpečí trvalosť údajov.

Zbernica uložená v pamäti doručuje udalosti iba klientom pripojeným k rovnakému procesu. Ak
spustíte viacero replík za vyvažovačom záťaže, odovzdajte `MCPServer` alebo
`ListenHandler` ďalšiu `SubscriptionBus` založenú na zdieľanej službe publikovania a odoberania
správ, aby každá replika dostávala každú udalosť.

## Overenie správania

V [`solution/python`](solution/python/README.md)spustite 14 testov v
`test_subscriptions.py`. Používajú skutočných klientov SDK a overujú, že:

- Potvrdenie obsahuje ID odberu a požadovaný filter.
- Udalosť aktualizácie odstráni tabuľu z vyrovnávacej pamäte, takže pri ďalšom čítaní sa odošle požiadavka na server.
- Bez odberu zostáva tabuľa vo vyrovnávacej pamäti neaktuálna, kým neuplynie jej TTL
  alebo ju neobnovíte.
- Udalosť sa doručí iba streamom, ktorých filter sa s ňou zhoduje.
- Pokojné zatvorenie ukončí slučku bez chyby; pri druhom počúvaní sa získa nové
  ID a opätovným načítaním sa vrátia zmeškané zmeny.
- EOF prenosu vyvolá `SubscriptionLost`. Nový klient a prenos
  sa znova prihlásia s novým ID, obnovia stále uloženú tabuľu, nedostanú prehraté
  zmeškané udalosti a budú normálne dostávať ďalšie aktualizácie.
- Priebeh z `import_tasks` obsahuje token priebehu volania a nemá
  ID odberu, zatiaľ čo udalosť zmeny dorazí cez stream počúvania.
- Pri opakovaní požiadavky po strate odpovede sa použije nové ID JSON-RPC. Ak sa použije kľúč operácie,
  tabuľa bude obsahovať jednu úlohu a prenos jednu aktualizáciu. Bez kľúča
  bude tabuľa obsahovať dve úlohy a prenos dve aktualizácie.
- Kontrola trasovania odmietne neprepojenú aktualizáciu, priebeh s
  ID odberu a požiadavku, ktorá deklaruje `2025-11-25`.
- `add_task` odmietne prázdny názov a kľúč operácie kratší než osem
  znakov; `import_tasks` odmietne prázdnu dávku.
- Zdokumentovaný klient vypíše výstup uvedený vyššie a jeho zaznamenané
  trasovanie cez stdio prejde kontrolou.

## Čo toto nahrádza

`subscriptions/listen` nahrádza `resources/subscribe`,
`resources/unsubscribe`a samostatný stream udalostí HTTP GET. Pri HTTP
dostane každá požiadavka na počúvanie vlastný stream odpovede a klient ho zruší
zatvorením. Na spojení, ktoré vyjednalo staršiu verziu protokolu, SDK pre Python
vyvolá `ListenNotSupportedError` a nasmeruje vás na staršie
`subscribe_resource()` rozhranie API. Pozrite si
[záznam zmien z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
a [čo sa zmenilo 28. 7. 2026](../../01-CoreConcepts/mcp-2026-07-28.md).

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, a
  `src/mcp/server/mcpserver/context.py`.
- Testovacia pomôcka na stratu prenosu používa
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [špecifikáciu odberov](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Späť na [vzdelávaciu cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->