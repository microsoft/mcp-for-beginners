# Porovnanie zručností, kariet serverov a udalostí

> Táto lekcia sa riadi špecifikáciou [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zručnosti, karty serverov a udalosti sú oficiálne rozšírenia MCP. Všetky tri sú
vo fáze **beta**: "Používanie v praxi je vítané. Zmeny, ktoré narušia kompatibilitu, sú zdokumentované." Každé
z nich si možno ľahko pomýliť s niečím, čím nie je, a žiadne z nich nie je povolením
na vykonávanie čohokoľvek. Táto stránka vysvetľuje, čo každé z nich štandardizuje, ako funguje jeho tok
a čo nedokazuje.

Predstavte si hotel. Zručnosť je vytlačený postup, ktorý vám dá na recepcii
s pečiatkou recepcie, ktorá vám ho poskytla. Karta servera je tabuľa pred
vchodom. Udalosť je telefonát z recepcie na izbu, keď príde balík. Predtým, ako
sa budete riadiť postupom, by ste si ho prečítali, porovnali tabuľu s osobou pri
recepcii a aj tak by ste sa sami rozhodli, či si po balík zájdete dolu.

Rozšírenia sú predvolene vypnuté. Server oznamuje rozšírenie v
`server/discover`, a klient ho použije až po tom, čo sa k nemu prihlási a uvidí toto
oznámenie. Python SDK pripnutý touto praktickou úlohou, `mcp==2.3.0`, nemá vstavanú
podporu pre žiadne z týchto troch rozšírení: pri prehľadaní jeho zdrojového kódu sa nenájdu `skills/list`,
`skills/get`, `events/list`, `events/poll`ani `server-card`. Preto
je jedinou spustiteľnou časťou tejto stránky voliteľná úloha s kartou servera, ktorú
praktická úloha implementuje ručne.

## V skratke

| | Zručnosti | Karty serverov | Udalosti |
| --- | --- | --- | --- |
| **Rozšírenie** | `io.modelcontextprotocol/skills` | Karta servera MCP, typ média `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stav** | Beta, cieľ zatiaľ neuvedený | Beta, cieľ zatiaľ neuvedený | Beta, cieľ zatiaľ neuvedený |
| **Označenie beta v prehľade rozšírení od** | 2026-10-29 (špecifikácia sa v ten deň tiež presunula do stavu `specification/beta/` v ten deň) | 2026-10-29 | 2026-11-20 (špecifikácia bola pridaná v stave beta 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), finalizovaný. Otvorený 2026-04-23, zlúčený 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), finalizovaný. Otvorený 2026-01-21, zlúčený 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), finalizovaný. Otvorený 2026-10-05, zlúčený 2026-11-19. |
| **Čo štandardizuje** | Poskytovanie zručností agenta cez MCP: `skills/list`, `skills/get`, voliteľný `resources/directory/read`, a záznam zručnosti s frontmatterom a manifestom kontrolných súčtov súborov. Súbory sa čítajú pomocou `resources/read`. | Dokument JSON, ktorý opisuje identitu a podrobnosti pripojenia jedného servera ešte pred pripojením; nájde sa prostredníctvom katalógu AI na adrese `/.well-known/ai-catalog.json` | Prihlásenie na odber udalostí zo zdrojového systému s argumentmi: `events/list`, potom dotazovanie cez (`events/poll`), doručovanie pushom cez (`events/stream`)alebo webhookom cez (`events/subscribe`) s obnoviteľným kurzorom |
| **Kto ich poskytuje** | Pripojený server MCP cez vaše pripojenie MCP | Prevádzkovateľ servera na pôvode HTTP. Katalóg môže odkazovať na karty na iných doménach. | Pripojený server MCP, ktorý sprostredkúva prístup k nadradenému systému, napríklad pošte alebo incidentom |
| **Kedy si ich prečítate** | Keď `server/discover` oznámi rozšírenie, pri zostavovaní zoznamu zručností hostiteľom alebo pri výbere zručnosti modelom či používateľom | Pred pripojením k vzdialenému serveru HTTP, napríklad pri konfigurácii pripojenia | Keď `server/discover` oznámi rozšírenie, pri prihlásení na odber a pri každom doručení udalosti |
| **Čo nedokazuje** | Že je zručnosť bezpečná alebo že ju napísala osoba, za ktorú ju považujete. Kontrolné súčty dokazujú, že súbor zodpovedá záznamu, nie že možno dôverovať jednému alebo druhému. Názov zručnosti nepotvrdzuje autorstvo ani odporúčanie. | Žiadne autoritatívne informácie. Klienti NESMÚ považovať obsah karty za autoritatívny pri rozhodovaní o bezpečnosti alebo riadení prístupu. Podpora rozšírenia sa môže líšiť podľa používateľa. Karta neuvádza žiadne nástroje. | Že je obsah pravdivý alebo bezpečný. Obsah je nedôveryhodný, podobne ako výsledky nástrojov. Prijatie udalosti nikdy neoprávňuje agenta konať. |
| **Nie je to isté ako** | Zručnosti dodávateľa, napríklad [zručnosti v agentoch Microsoft Foundry (vo verzii Preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ktoré vytvárate a ktorých verzie spravujete v danom produkte. Zručnosti v lokálnom súborovom systéme, ktorých napodobňovanie zo strany zručnosti poskytovanej cez MCP hostitelia NESMÚ povoliť. Nástroj, ktorý sa spúšťa na serveri, a nie je pokynom pre model. | Register `server.json`, do ktorého vydavateľ odosiela záznam pod overeným menným priestorom. `server/discover`, ktorý je aktuálny a špecifický pre každé pripojenie. Katalóg nástrojov, ktoré smiete používať, priradený ku konkrétnemu používateľovi. | `notifications/tools/list_changed` a zvyšok rodiny `list_changed` , ktoré oznamujú iba zmenu zoznamu a neobsahujú argumenty, obsah ani kurzor. `notifications/resources/updated`. Úlohy, ktoré sledujú operáciu, ktorú klient spustil sám. |
| **Podpora v tejto úlohe `mcp==2.3.0`** | Žiadna | Žiadna. Táto praktická úloha načítava a overuje karty vlastným kódom. | Žiadna |
| **V tejto praktickej úlohe** | Porovnáva sa tu, nespúšťa sa | Voliteľná úloha [vo fáze beta](README.md#elective-check-a-server-card-against-serverdiscover) | Porovnáva sa tu, nespúšťa sa |

Porovnanie záznamu v registri, karty servera, `server/discover`a `tools/list`
vedľa seba nájdete v časti
[Štyri spôsoby, ako sa dozvedieť o serveri](README.md#four-ways-to-learn-about-a-server).

## Vyhľadávanie zručností viazané na pôvod

Identitu zručnosti tvorí dvojica: označenie servera, ktorý ju poskytol a ktoré mu priradil hostiteľ,
a URI zručnosti. Dva servery môžu poskytovať rovnaké
`skill://refunds/SKILL.md`, no pôjde o dve nesúvisiace zručnosti.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Server deklaruje `resources` a `io.modelcontextprotocol/skills` v
   `server/discover`. Klienti volajú `skills/list` a `skills/get` až po tom, čo
   uvidia túto deklaráciu.
2. `skills/list` vráti frontmatter každej zručnosti a úplný manifest
   jej súborov vrátane kontrolných súčtov SHA-256 a veľkostí. Ak má hostiteľ iba URI,
   `skills/get` vráti daný záznam. Neznáme URI vráti `-32602`.
3. Keď hostiteľ načíta uvedený súbor, MUSÍ overiť jeho veľkosť a kontrolný súčet a
   NESMIE použiť obsah, ktorý im nezodpovedá. MUSÍ tiež porovnať
   `SKILL.md` frontmatter so záznamom.
4. Hostitelia MUSIA označiť obsah zručnosti jej zdrojovým serverom v okamihu, keď
   sa dostane do kontextu modelu, a MUSIA identifikovať servery pomocou označenia prideleného hostiteľom,
   nie pomocou `serverInfo.name`.
5. Ak hostiteľ uloží schválenie, MUSÍ ho naviazať na všetky `uri` a
   `digest` v zázname. Ak sa ich súbor líši, schválenie sa ruší a
   hostiteľ sa MUSÍ opýtať znova pred načítaním alebo spustením.

Objavenie neznamená povolenie. Hostitelia MUSIA považovať obsah zručnosti za nedôveryhodný vstup
a NESMÚ mu prisudzovať vyššiu autoritu než inému kontextu. Spúšťanie kódu na strane hostiteľa
a pole `allowed-tools` vyžadujú výslovné schválenie pre každú zručnosť. Špecifikácia
umožňuje hostiteľom podmieniť samotné načítanie schválením; v tejto praktickej úlohe sa odporúča
postupovať takto a žiadať o schválenie znova vždy, keď sa manifest zmení.

Voliteľná úloha so [zručnosťami](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
overuje každý očíslovaný krok podľa zaznamenaných snímok v
`SkillsElectiveTests` v
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
V tejto praktickej úlohe nie je k dispozícii živý server `skills/list` .

## Verejné načítanie karty servera

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Klienti vykonávajúci vyhľadávanie na úrovni domény BY MALI skúsiť
   `/.well-known/ai-catalog.json`.
2. Záznam karty servera obsahuje `identifier`, `type` z
   `application/mcp-server-card+json`, a presne jeden z `url` alebo `data`.
3. Klient BY MAL posielať `Accept: application/mcp-server-card+json` pri načítaní
   karty. Server MÔŽE hosťovať svoju kartu na adrese
   `<streamable-http-url>/server-card`.
4. V produkčnom prostredí musia hosťované karty používať HTTPS. HTTP je určené iba na lokálny vývoj,
   preto táto voliteľná úloha používa `127.0.0.1`.
5. Klienti BY MALI overovať tvrdenia na karte oproti živému pripojeniu a
   uprednostňovať hodnoty z prevádzkového prostredia, ak sa líšia. Klienti NESMÚ považovať obsah karty
   za autoritatívny pri rozhodovaní o bezpečnosti alebo riadení prístupu.

Objavenie neznamená povolenie. Karta je verejný opis poskytnutý vopred. Neuvádza
zoznam nástrojov, nie je špecifická pre používateľa a podpora rozšírenia sa
dohaduje pomocou `server/discover`.

## Doručovanie udalostí zo zdrojového systému

Táto postupnosť ukazuje doručovanie dotazovaním. Push a webhook doručujú rovnakú
štruktúru udalosti.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Klient NESMIE posielať požiadavky `events/*` serveru, ktorý
   neoznámil rozšírenie.
2. `events/list` opisuje každý typ udalosti. Klient sa prihlási na odber pomocou názvu
   a argumentov; hodnota `null` kurzora znamená „začať odteraz“.
3. Každý výskyt udalosti je `{eventId, name, timestamp, data, cursor}`. Klient
   uloží kurzor a pokračuje od neho.
4. `truncated: true` znamená, že mohli byť preskočené udalosti. Klienti BY MALI považovať
   túto situáciu za medzeru a uložiť nový kurzor.
5. S obsahom sa MUSÍ zaobchádzať rovnako opatrne ako s výsledkami nástrojov a
   klienti BY ho MALI pred sprístupnením modelu sanitizovať alebo izolovať.

Objavenie neznamená povolenie. Prijatie udalosti neoprávňuje agenta konať.
Následné volania nástrojov podliehajú bežnej autorizácii MCP a v
hostiteľovi, ako je ten v tejto praktickej úlohe, aj rovnakej bráne schvaľovania nástrojov.

> [!NOTE]
> Tieto tri postupy sú vo fáze beta a sú voliteľné. Na dokončenie praktickej úlohy ich
> nepotrebujete. Predtým, ako na niektorom z nich začnete stavať, si pozrite [prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview)
> a zistite ich aktuálny stav.

## Pôvod zdrojov

Stavy a dátumy zmien stavu:

- [Prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview),
  je zdrojom jednotlivých označení stavu a opisu beta. Jeho história v
  `modelcontextprotocol/modelcontextprotocol` uvádza dátumy označení:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, zručnosti a karty
  serverov) a `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, udalosti).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Presunúť špecifikáciu Skills do beta/špecifikácie/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Pridať špecifikáciu rozšírenia Events vo fáze beta“, 2026-11-19.
- Dátumy žiadostí o začlenenie SEP pochádzajú z GitHubu:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  a [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Postupy a pravidlá:

- Zručnosti:
  [prehľad](https://modelcontextprotocol.io/extensions/skills/overview) a
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (dohodnutie schopností L35-67, URI zručností L196-205, integrita L476-512,
  bezpečnostné aspekty L921-958).
- Karty serverov:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) a
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, záznamy katalógu L33-43, postup klienta L102-126,
  konzistentnosť L146-179, umiestnenie hostovaných kariet L181-200, bezpečnosť prenosu
  L287-290).
- Udalosti:
  [prehľad](https://modelcontextprotocol.io/extensions/events/overview) a
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (úvod L11-17, náhradný postup L78, kurzor pri dotazovaní L281, medzery L689,
  nedôveryhodný obsah L823-831, autorizácia L837-843).
- Zručnosti dodávateľa:
  [Používanie zručností s agentmi Microsoft Foundry (vo verzii Preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Či táto funkcia dokáže používať zručnosti poskytované cez MCP, NIE JE OVERENÉ.
- Podpora SDK: vyhľadávanie v nainštalovanom `mcp==2.3.0` balíku výrazov pre názvy metód
  a vyššie uvedené identifikátory rozšírení neprinieslo žiadne výsledky.

Vráťte sa do [praktickej úlohy](README.md) alebo na stránku [príspevkov komunity](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->