# Naročnine in dogodki sprememb

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se spremljati spremembe, namesto da jih nenehno preverjate. Odjemalec odpre
`subscriptions/listen` tok, pove, katere spremembe ga zanimajo, in znova pridobi
podatke šele, ko strežnik sporoči spremembo. Naučili se boste tudi, kaj storiti, ko se
tok konča, saj zamujeni dogodki niso nikoli ponovno predvajani.

Na naročnino glejte kot na obvestilo o dostavi. Ne preverjate nenehno
predpražnika. Počakate na sporočilo, nato greste po paket. Če je bil vaš
telefon izklopljen, ob ponovnem vklopu enkrat preverite predpražnik.

## Učni cilji

- Odprite `subscriptions/listen` tok s filtrom obvestil.
- Preverite potrjeni filter in ID naročnine.
- Znova pridobite vir, ko prispe `ResourceUpdated` dogodek, in razumite, zakaj
  SDK najprej odstrani predpomnjeno kopijo.
- Razločite med običajnim zaprtjem in prekinjenim tokom.
- Znova poslušajte in znova pridobite podatke po koncu katerega koli toka.
- Razločite med tokom za poslušanje in ločenim klicem, ki sporoča napredek,
  pri tem pa uporabite zabeleženo sled komunikacije.
- Ponovite zapisovanje, če se odgovor izgubi, ne da bi ga izvedli dvakrat, in uporabite
  ključ operacije na ravni aplikacije.

## Pogoji

Dokončajte [lekcijo o odjemalcu](../02-client/README.md) in
[brezstanjske zahteve](../17-stateless-core/README.md). V
[laboratorijski vaji o predpomnjenju](../../04-PracticalImplementation/caching/README.md) je pojasnjeno
`ttlMs` in `cache_mode`, kar uporablja ta lekcija.

| Jezik | Okolje izvajanja | Zaklenjena različica SDK-ja | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev v Pythonu](solution/python/README.md) |

Ne potrebujete virov v oblaku ali poverilnic za modele. Laboratorijska vaja uporablja samo
prenos stdio. Različici za TypeScript in C# tukaj nista implementirani; njuna
odsotnost ne dokazuje omejitve SDK-ja.

## Kako deluje naročnina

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

Odjemalec izbere želene dogodke s temi polji filtra. Vsa so
izbirna; če polje izpustite, ne boste prejeli ustreznega dogodka.

| Polje filtra | Dogodek, ki ga prejme odjemalec |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` za navedene URI-je |

Specifikacija [naročnin](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
določa ta pravila:

- Strežnik **ne sme** pošiljati vrste obvestila, ki je odjemalec ni zahteval.
- Strežnik **mora** najprej poslati `notifications/subscriptions/acknowledged` .
  Njegov filter je podmnožica tistega, kar se je strežnik strinjal upoštevati. Odjemalec **naj**
  ga primerja s tem, kar je zahteval.
- Vsako sporočilo v toku vsebuje
  `io.modelcontextprotocol/subscriptionId` v `_meta`. Njegova vrednost je
  ID zahteve JSON-RPC. Pri stdio morajo odjemalci `subscriptions/listen` zahteve. Pri stdio morajo odjemalci
  **morajo** ga uporabiti za povezovanje obvestil z njihovo naročnino.
- Odjemalec **lahko** ima hkrati več naročnin.
- Strežnik, ki sam konča naročnino, **naj** na izvirno
  `subscriptions/listen` zahtevo odgovori z `complete` rezultatom. To je običajno
  zaprtje.
- Pri stdio mora odjemalec po ponovni vzpostavitvi povezave **znova poslati** zahtevo
  `subscriptions/listen` . Strežnik ne ohranja stanja naročnine.

## Zaženite laboratorijsko vajo

Upoštevajte navodila v datoteki [README za rešitev v Pythonu](solution/python/README.md). Odjemalec
zažene strežnik kot podproces, nato pa:

1. Prebere prazno igralno ploščo.
2. Posluša posodobitve za `board://tasks`.
3. Doda opravilo, počaka na dogodek in znova prebere igralno ploščo.
4. Izvede klic `import_tasks` s povratnim klicem za poročanje napredka, medtem ko tok za poslušanje ostane
   odprt. Napredek prispe skupaj s klicem; en dogodek spremembe prispe po
   toku za poslušanje.
5. Izvede klic `drain_subscriptions`, zaradi katerega strežnik običajno zapre vsak
   odprt tok, kot bi to lahko storil med uvajanjem.
6. Doda še eno opravilo, ko nihče ne posluša.
7. Znova začne poslušati in nato dvakrat prebere igralno ploščo: enkrat iz predpomnilnika, drugič
   z `cache_mode="refresh"`.

Pričakovani izhod z zgoščenimi presledki. Vrednost `revision` igralne plošče je število opravil na njej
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

| Izhod | Kaj prikazuje |
| --- | --- |
| `honored` | Strežnik je sprejel celoten filter. Primerjajte ga s svojo zahtevo. |
| `board_after_event` | Vrednost `ttlMs` igralne plošče je 60 sekund, vendar je branje vrnilo sveže podatke. SDK je odstranil igralno ploščo iz predpomnilnika, preden vam je posredoval dogodek. |
| `import_progress` | `[done, total]` pari iz `notifications/progress`. Pripadajo `import_tasks` klicu, ne naročnini. |
| `import_event` | Paketna zahteva je na toku za poslušanje ustvarila en dogodek spremembe. |
| `first_stream_end` | Zanka se je končala brez napake, zato je strežnik tok namerno zaprl. |
| `cached_board_revision` | Četrto opravilo je bilo dodano, ko nihče ni poslušal. Dogodek ni prispel, zato je v predpomnilniku še vedno različica 3. |
| `refetched_board` | Če po ponovnem začetku poslušanja znova pridobite podatke, dobite spremembo, ki ste jo zamudili. |

## Razločite tok za poslušanje od toka klica

Naročnina in klic, ki poroča o napredku, sta ločeni zahtevi, vsaka
pa ima svoja sporočila. Ne zamenjujte ju:

| Kaj želite izvedeti | Pošljite zahtevo z | Sporočila vsebujejo |
| --- | --- | --- |
| »Obvesti me, ko se igralna plošča spremeni« | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, enak ID-ju zahteve za poslušanje |
| »Povej mi, kako poteka ta zahteva« | Katero koli zahtevo z `_meta.progressToken` | `params.progressToken`, enakim žetonu, ki ga je poslala ta zahteva |

Zabeležite dejanski promet in si ga oglejte. `--record` zažene strežnik za
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), posrednikom stdio, ki
za vsako sporočilo zapiše en objekt JSON:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ta odlomek iz zabeleženega izvajanja prikazuje prepletanje obeh tokov prek ene
povezave stdio; prikazana sta po ena vrstica na sporočilo:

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

Preverjevalnik označi sled kot neuspešno, če zahteva, ki ni `server/discover` nima
različice protokola `2026-07-28`, če potrditev nima ID-ja naročnine, če
posodobitev ni povezana z zahtevo za poslušanje, če klic za poročanje napredka
ponovno uporabi ID za poslušanje, če napredek vsebuje ID naročnine ali če
klic nikoli ne vrne rezultata. Zadnja vrstica celotne sledi je pogosto napaka
za odprto zahtevo `listen-2` , `-32000 Connection closed`: odjemalec je zaprl
povezavo, ne da bi prej končal poslušanje.

Zapisovalnik deluje s katerim koli jezikom. Postavite ga pred ukaz strežnika,
ki ga zažene vaš odjemalec:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Ponovite izgubljeni zapis, ne da bi ga podvojili

Prenosi iz različice 2026-07-28 ne omogočajo nadaljevanja po izgubljenem odgovoru. Če odgovor nikoli ne
prispe, lahko odjemalec zahtevo pošlje le znova, ponovitev pa je **nova
zahteva z novim ID-jem JSON-RPC**. Protokol odjemalcu ne more povedati, ali se je
prvi poskus že izvedel. Pri branju je to neškodljivo. Pri zapisovanju pa se lahko
sprememba uveljavi dvakrat.

`add_task` sprejme izbirni parameter `operation_key` z 8 do 128 znaki. Odjemalec
ustvari en ključ za vsako spremembo, ki jo namerava izvesti, in isti ključ pošlje pri
vsaki ponovitvi te spremembe. Strežnik shrani izid za vsak ključ. Ponovljena zahteva vrne
rezultat `Already applied: <original message>` in ne zapisuje ali
znova objavlja.

Preizkusi simulirajo izgubljen odgovor: zapisovalni posrednik zavrže prvi
`add_task` odgovor, zato odjemalec po eni sekundi poteče z napako
`MCPError(-32001, "Request 'tools/call' timed out")`, SDK pa pošlje
`notifications/cancelled`. Zapis se je že izvedel. Odjemalec nato zahtevo ponovi:

| Ponovitev | Stanje igralne plošče zatem | Posodobitve v prometu | Odgovor ponovitve |
| --- | --- | --- | --- |
| S ključem `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Brez ključa | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK za Python združi enake dogodke, ki jih še niste prebrali, zato je tok za
> poslušanje oddal en dogodek v **obeh** izvajanjih, čeprav je strežnik brez ključa poslal dva
> . Dogodek obravnavajte kot namig za ponovno pridobitev podatkov, ne kot dnevnik sprememb.
> Spremembe štejte na podlagi podatkov ali prometa, nikoli na podlagi oddanih dogodkov.

To so inženirske prakse, ne pravila protokola:

- Časovne omejitve in prekinjene povezave ponavljajte z istim ključem. Napak pri preverjanju pristnosti ali pooblastil ne
  ponavljajte samodejno. Rezultat orodja z vrednostjo
  `isError: true` pomeni, da se je klic izvedel; ne ponavljajte ga slepo.
- Preklic je zahteva, ne zagotovilo. Strežnik lahko dokonča zapisovanje,
  še preden prejme `notifications/cancelled`.
- Ta igralna plošča ima enega uporabnika, zato njeni ključi veljajo za celotno ploščo. Resnična storitev omeji
  ključe na uporabnika in orodje, jih po določenem obdobju hrambe izteče ter
  vsak ključ shrani v isti transakciji kot zapis.

## Obravnavajte vse načine konca toka

Dogodki se nikoli ne predvajajo znova, zato je pri vsakem koncu postopek obnovitve enak: znova začnite poslušati,
nato pa znova pridobite vse podatke, od katerih ste odvisni, pri tem pa obidite predpomnjeno kopijo. Razlikuje se le
način, kako izveste, da se je tok končal.

| Kako se konča | Kaj naredi SDK za Python | Kaj naredite vi |
| --- | --- | --- |
| Običajno zaprtje: strežnik pošlje `complete` rezultat | Zanka `async for` se normalno konča | Ko ste pripravljeni, znova začnite poslušati in nato znova pridobite podatke |
| Prekinjen tok: povezava odpove brez rezultata | Zanka sproži izjemo `SubscriptionLost` | Po potrebi znova vzpostavite povezavo, znova začnite poslušati in nato znova pridobite podatke |
| Vaša koda zapusti blok `async with` block | SDK prekliče zahtevo `subscriptions/listen` request | Nič, razen če še vedno potrebujete dogodke |
| Več kot 1.024 neprebranih dogodkov | SDK konča tok kot izgubljen in sproži izjemo `SubscriptionLost` | Dogodke prebirajte sproti; znova začnite poslušati in ponovno pridobite podatke |

Ne kličite večkrat `listen()` pri odklopljenem odjemalcu. Preizkus
[prekinjene povezave](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) prikazuje
zaporedje obnovitve:

1. Zaznajte `SubscriptionLost` zaprtje izhodnega toka strežnikovega prenosa brez končnega
   rezultata `subscriptions/listen` .
2. Zapustite konteksta stare naročnine in odjemalca, da se njuna opravila počistijo.
3. Odprite **nov prenos in odjemalca**. Skupni predpomnilnik odgovorov lahko še vedno vsebuje
   navidezno svežo, a zastarelo igralno ploščo; ponovna vzpostavitev povezave je ne osveži.
4. Znova pošljite `subscriptions/listen` zahtevo in preverite novo potrditev ter filter.
5. Preberite igralno ploščo z `cache_mode="refresh"` za uskladitev zamujenih sprememb.
6. Nadaljnje dogodke obravnavajte običajno. SDK pred posredovanjem vsakega dogodka odstrani ustrezni vnos, zato ti odčitki ne potrebujejo
   posebne obravnave `refresh`.

Preizkus ohrani igralno ploščo v pomnilniku, medtem ko zamenja povezavo. Zapre
prenos SDK-jevega pomnilniškega toka, da ustvari EOF, namesto da bi umetno sprožil
`SubscriptionLost` ali na prvem toku poklical orodje za običajno izpraznitev.
Nato med prekinitvijo povezave izvede spremembo, dokaže, da se zamujeni dogodek
ne predvaja znova, in po obnovitvi prejme novo posodobitev. To je determinističen
preizkus izgube prenosa, ne preizkus odpovedi TCP ali ponovnega zagona podprocesa.

Zanka za obnovitev v produkciji mora sporočiti prekinitev povezave, uporabljati omejeno
čakanje s časovnim zamikom in naključnim odmikom ter upoštevati preklic. Napak pri preverjanju pristnosti
ali pooblastil ne ponavljajte samodejno. Pred ponovno uporabo
skupnega predpomnilnika znova preverite kontekst pooblastil; še vedno velja [particioniranje predpomnilnika](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
tudi po ponovni vzpostavitvi povezave.

> [!TIP]
> Podatke znova pridobite *po tem, ko* je nov tok potrjen, ne prej. Sicer bi zamudili spremembo, izvedeno
> med ponovnim pridobivanjem podatkov in potrditvijo.

## Razumite strežnik

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) uporablja nizkonivojski `Server` za to, da lahko
ohrani sklic na obravnavo poslušanja:

- `InMemorySubscriptionBus` prenaša dogodke znotraj enega procesa. `add_task`
  objavlja `ResourceUpdated(uri="board://tasks")` na njem po spremembi
  igralne plošče.
- `ListenHandler(bus)` zagotavlja `subscriptions/listen`. Pošlje
  potrditev, filtrira dogodke za vsak tok in vsakemu okviru doda ID
  naročnine. `drain_subscriptions` pokliče svojo metodo `close()` , ki
  začne običajno zapiranje vseh tokov in ne čaka, da se končajo.
- Rezultat table vsebuje `ttlMs: 60000`. Dogodki posodobitev ob dostavi iz predpomnilnika odstranijo odjemalčevo
  kopijo pred potekom, vendar zgrešenih dogodkov ne morejo odstraniti. Po ponovni vzpostavitvi poslušanja osvežite podatke.

`MCPServer` za vas ustvari vodilo in upravljalnik. Objavljajte iz orodja z uporabo
`await ctx.notify_resource_updated(uri)` ali
`await ctx.notify_tools_changed()`. Podajte `subscriptions=False` za izklop.
`subscriptions/listen` ga

Tabla in vodilo sta v pomnilniku: ob ponovnem zagonu primera podproces izgubi svoja
opravila. Če želite po ponovnem zagonu strežnika obnoviti stanje, uporabite trajno shrambo aplikacije;
sama ponovna povezava ne zagotavlja trajnosti podatkov.

Vodilo v pomnilniku doseže samo odjemalce, povezane z istim procesom. Če
zaženete več replik za izravnalnikom obremenitve, podajte `MCPServer` ali
`ListenHandler` storitev `SubscriptionBus` s skupnim zaledjem za objavljanje in naročanje,
da vsaka replika prejme vsak dogodek.

## Preverjanje delovanja

V [`solution/python`](solution/python/README.md), zaženite 14 testov v
`test_subscriptions.py`. Uporabljajo prave odjemalce SDK in preverjajo, da:

- Potrditev vsebuje ID naročnine in zahtevani filter.
- Dogodek posodobitve odstrani predpomnjeno tablo, zato naslednje branje doseže strežnik.
- Brez naročnine ostane predpomnjena tabla zastarela, dokler ne poteče njen TTL
  ali je ne osvežite.
- Dogodek doseže samo tokove, katerih filter se ujema z njim.
- Urejeno zaprtje konča zanko brez napake; drugo poslušanje dobi nov
  ID, ponovno pridobivanje pa vrne zgrešeno spremembo.
- EOF prenosa sproži `SubscriptionLost`. Novi odjemalec in prenos
  znova začneta poslušati z novim ID-jem, osvežita še vedno predpomnjeno tablo, ne prejmeta ponovitve
  zgrešenih dogodkov, nato pa običajno prejemata nadaljnje posodobitve.
- Napredek iz `import_tasks` vsebuje žeton napredka klica in ne vsebuje
  ID-ja naročnine, njegov dogodek spremembe pa prispe po toku poslušanja.
- Ponovni poskus po izgubljenem odgovoru uporabi nov ID JSON-RPC. Z operacijskim ključem tabla vsebuje eno opravilo, po omrežju pa se prenese ena posodobitev.
  Brez ključa tabla vsebuje dve opravili, po omrežju pa se preneseta dve posodobitvi.
  Preverjevalnik sledi zavrne nepovezano posodobitev, napredek, ki vsebuje
- ID naročnine, in zahtevo, ki navaja
  . `2025-11-25`.
- `add_task` zavrne prazen naslov in operacijski ključ, krajši od osmih
  znakov; `import_tasks` zavrne prazen paket.
- Dokumentirani odjemalec izpiše zgoraj prikazani rezultat, njegov zabeleženi
  sled stdio pa prestane preverjanje.

## Kaj to nadomešča

`subscriptions/listen` nadomešča `resources/subscribe`,
`resources/unsubscribe`, pa tudi samostojni tok dogodkov HTTP GET. Pri HTTP
vsaka zahteva za poslušanje dobi svoj odzivni tok, odjemalec pa ga prekliče tako, da
ga zapre. Pri povezavi, ki se je dogovorila za starejšo različico protokola,
SDK za Python sproži `ListenNotSupportedError` in vas napoti na starejši
`subscribe_resource()` API. Oglejte si
[dnevnik sprememb z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
in [kaj se je spremenilo 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Izvor in provenienca

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, ter
  `src/mcp/server/mcpserver/context.py`.
- Priprava za simulacijo izgube prenosa uporablja
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [specifikacijo naročnin](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Vrnite se na [učno pot modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->