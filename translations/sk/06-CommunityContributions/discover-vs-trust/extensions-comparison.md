# Porovnanie Skills, Server Cards a Events

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards a Events sú oficiálne rozšírenia MCP. Všetky tri sú
vo **verzii Beta**: "Vítané je reálne používanie. Zmeny, ktoré narúšajú kompatibilitu, sú zdokumentované.“ Každé
si možno ľahko pomýliť s niečím, čím nie je, a ani jedno z nich nie je povolením
robiť čokoľvek. Táto stránka vysvetľuje, čo každé z nich štandardizuje, ako funguje jeho tok
a čo nedokazuje.

Predstavte si hotel. Skill je vytlačený postup, ktorý vám podá recepčný
a ktorý je označený recepciou, ktorá vám ho dala. Server Card je tabuľa pred
vchodom. Event je telefonát z recepcie na vašu izbu, keď dorazí balík. Najprv by ste si
prečítali postup a až potom sa ním riadili, overili si tabuľu u osoby za
recepčným pultom a aj tak sa sami rozhodli, či si po balík zájdete.

Rozšírenia sú predvolene vypnuté. Server oznamuje rozšírenie v
`server/discover`, a klient ho použije až po tom, čo sa preň rozhodne a uvidí toto
Python SDK, ktoré toto laboratórium používa, `mcp==2.3.0`, nemá vstavanú
podporu pre žiadne z týchto troch: pri prehľadaní jeho zdrojového kódu sa nenájde `skills/list`,
`skills/get`, `events/list`, `events/poll`ani `server-card`. Preto je
jedinou spustiteľnou časťou tejto stránky voliteľná ukážka Server Card, ktorú laboratórium
implementuje ručne.

## Stručný prehľad

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Rozšírenie** | `io.modelcontextprotocol/skills` | MCP Server Card, typ média `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stav** | Beta, cieľové umiestnenie zatiaľ neuvedené | Beta, cieľové umiestnenie zatiaľ neuvedené | Beta, cieľové umiestnenie zatiaľ neuvedené |
| **Označenie Beta v prehľade rozšírení od** | 2026-10-29 (špecifikácia sa v ten deň tiež presunula do `specification/beta/` tohto stavu) | 2026-10-29 | 2026-11-20 (špecifikácia bola pridaná v stave Beta dňa 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), finálne. Otvorené 2026-04-23, zlúčené 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), finálne. Otvorené 2026-01-21, zlúčené 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), finálne. Otvorené 2026-10-05, zlúčené 2026-11-19. |
| **Čo štandardizuje** | Poskytovanie Agent Skills cez MCP: `skills/list`, `skills/get`, voliteľné `resources/directory/read`a položku skill s frontmatter a manifestom kontrolných súčtov súborov. Súbory sa čítajú pomocou `resources/read`. | Dokument JSON, ktorý opisuje identitu a podrobnosti pripojenia jedného servera ešte pred pripojením; nájde sa cez AI Catalog na adrese `/.well-known/ai-catalog.json` | Prihlásenie na odber udalostí z nadväzujúceho systému s argumentmi: `events/list`, potom ich možno získavať dotazovaním cez (`events/poll`), odosielať cez (`events/stream`)alebo doručovať cez webhook (`events/subscribe`) s obnoviteľným kurzorom |
| **Kto ho poskytuje** | Pripojený MCP server cez vaše pripojenie MCP | Prevádzkovateľ servera na pôvode HTTP. Katalóg môže odkazovať na karty na iných doménach. | Pripojený MCP server, ktorý prepája nadväzujúci systém, napríklad poštu alebo incidenty |
| **Kedy si ho prečítate** | Po tom, čo `server/discover` oznámi rozšírenie, keď hostiteľ zostavuje zoznam skillov alebo keď model či používateľ vyberie skill | Pred pripojením k vzdialenému serveru HTTP, napríklad pri konfigurácii pripojenia | Po tom, čo `server/discover` oznámi rozšírenie, keď sa prihlásite na odber a vždy, keď dorazí udalosť |
| **Čo nedokazuje** | Že je skill bezpečný alebo že ho napísal niekto, koho si myslíte. Kontrolné súčty dokazujú, že súbor zodpovedá položke, nie to, že je dôveryhodná ktorákoľvek z týchto vecí. Názov skillu nepreukazuje autorstvo ani schválenie. | Nič záväzné. Klienti NESMÚ považovať obsah karty za záväzný pri rozhodovaní o bezpečnosti alebo riadení prístupu. Podpora rozšírenia sa môže líšiť podľa používateľa. Karta neuvádza žiadne nástroje. | Že je obsah pravdivý alebo bezpečný. Obsahy udalostí sú nedôveryhodné, rovnako ako výsledky nástrojov. Prijatie udalosti nikdy neoprávňuje agenta konať. |
| **Nie je to to isté ako** | skills od dodávateľa, napríklad [skills v agentoch Microsoft Foundry (v ukážkovej verzii)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ktoré vytvárate a verzujete v rámci daného produktu. Skills v lokálnom súborovom systéme, za ktoré hostitelia NESMÚ dovoliť, aby sa vydával skill poskytovaný cez MCP. Nástroj, ktorý sa spúšťa na serveri, na rozdiel od pokynov pre model. | Register `server.json`, do ktorého vydavateľ odošle položku MCP Registry v overenom mennom priestore. `server/discover`, ktorý je aktuálny a platí pre každé pripojenie. Katalóg nástrojov, ktoré smiete používať, určený pre konkrétneho používateľa. | `notifications/tools/list_changed` a zvyšok rodiny `list_changed` ktoré oznamujú iba zmenu v zozname a neobsahujú argumenty, obsah ani kurzor. `notifications/resources/updated`. Tasks, ktoré sledujú operáciu, ktorú klient spustil sám. |
| **Podpora v `mcp==2.3.0`** | Žiadna | Žiadna. Toto laboratórium načítava a overuje karty vlastným kódom. | Žiadna |
| **V tomto laboratóriu** | Tu sa porovnáva, ale nespúšťa | Voliteľná ukážka [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Tu sa porovnáva, ale nespúšťa |

Zoznam v registri, Server Card, `server/discover`a `tools/list`
vedľa seba nájdete v časti
[Štyri spôsoby, ako sa dozvedieť o serveri](README.md#four-ways-to-learn-about-a-server).

## Vyhľadávanie Skills viazané na pôvod

Identitu skillu tvorí dvojica: označenie servera, ktorý ho poskytol a ktoré priradil hostiteľ,
a URI skillu. Dva servery môžu poskytovať oba
`skill://refunds/SKILL.md`, pričom ide o dva nesúvisiace skills.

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
   `server/discover`. Klienti volajú `skills/list` a `skills/get` iba po tom, čo
   uvidia túto deklaráciu.
2. `skills/list` vráti frontmatter každého skillu a úplný manifest
   jeho súborov vrátane kontrolných súčtov SHA-256 a veľkostí. Ak má hostiteľ iba URI,
   `skills/get` vráti túto jedinú položku. Neznáme URI vráti `-32602`.
3. Keď hostiteľ číta uvedený súbor, MUSÍ overiť jeho veľkosť a kontrolný súčet a
   NESMIE použiť obsah, ktorý im nezodpovedá. MUSÍ tiež porovnať
   `SKILL.md` frontmatter s položkou.
4. Hostitelia MUSIA označiť obsah skillu pôvodným serverom v okamihu, keď
   vstupuje do kontextu modelu, a MUSIA identifikovať servery označením prideleným hostiteľom,
   nie pomocou `serverInfo.name`.
5. Ak hostiteľ uchováva schválenie, MUSÍ ho naviazať na každé `uri` a
   `digest` v položke. Ak sa množina zmení, schválenie sa odvolá a
   hostiteľ sa pred načítaním alebo spustením MUSÍ opýtať znova.

Vyhľadanie neznamená povolenie. Hostitelia MUSIA považovať obsah skillov za nedôveryhodný vstup
a NESMÚ mu pripisovať vyššiu autoritu než inému kontextu. Spúšťanie kódu na strane hostiteľa
a pole `allowed-tools` vyžadujú výslovné schválenie pre každý skill. Špecifikácia
umožňuje hostiteľom podmieniť samotné načítanie schválením; v tomto laboratóriu sa postupuje takto
a otázka sa položí znova vždy, keď sa manifest zmení.

Voliteľná ukážka [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
overuje každý očíslovaný krok voči zaznamenaným snímkam v
`SkillsElectiveTests` v
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
V tomto laboratóriu nie je živý `skills/list` server.

## Načítanie verejnej Server Card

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

1. Klienti, ktorí vyhľadávajú na úrovni domény, by sa MALI pokúsiť o
   `/.well-known/ai-catalog.json`.
2. Položka Server Card obsahuje `identifier`, `type` z
   `application/mcp-server-card+json`a presne jednu z možností `url` alebo `data`.
3. Klient by MAL odoslať `Accept: application/mcp-server-card+json` keď
   získa kartu. Server MÔŽE hostiť svoju kartu na adrese
   `<streamable-http-url>/server-card`.
4. Produkčné hostované karty MUSIA používať HTTPS. HTTP je určené iba na lokálny vývoj,
   preto táto voliteľná ukážka používa `127.0.0.1`.
5. Klienti by MALI overiť tvrdenia karty voči aktívnemu pripojeniu a
   v prípade nezhody uprednostniť hodnoty z aktívneho pripojenia. Klienti NESMÚ považovať obsah karty
   za záväzný pri rozhodovaní o bezpečnosti alebo riadení prístupu.

Vyhľadanie neznamená povolenie. Karta je verejný opis poskytnutý vopred. Neuvádza
nástroje, nie je určená konkrétnemu používateľovi a podpora rozšírenia sa
dohaduje v `server/discover`.

## Doručovanie udalostí z nadväzujúcich systémov

Táto sekvencia znázorňuje doručovanie dotazovaním. Pri doručovaní cez push a webhook sa používa rovnaký
tvar udalosti.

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

1. Klient NESMIE odosielať požiadavky `events/*` serveru, ktorý neoznámil
   rozšírenie.
2. `events/list` opisuje jednotlivé typy udalostí. Klient sa prihlási na odber zadaním názvu
   a argumentov; `null` kurzor znamená „začni odteraz“.
3. Každý výskyt udalosti je `{eventId, name, timestamp, data, cursor}`. Klient
   uloží kurzor a pri obnovení pokračuje od neho.
4. `truncated: true` znamená, že niektoré udalosti mohli byť vynechané. Klienti by MALI považovať
   to za medzeru a uložiť nový kurzor.
5. S obsahmi udalostí sa MUSÍ zaobchádzať rovnako opatrne ako s výsledkami nástrojov a
   klienti by ich MALI pred sprístupnením modelu očistiť alebo izolovať v sandboxe.

Vyhľadanie neznamená povolenie. Prijatie udalosti neoprávňuje agenta konať.
Nadväzujúce volania nástrojov podliehajú bežnej autorizácii MCP a v
hostiteľovi, ako je tento v laboratóriu, aj rovnakej bráne na schvaľovanie nástrojov.

> [!NOTE]
> Tieto tri postupy sú v stave Beta a sú voliteľné. Na dokončenie laboratória ich
> nepotrebujete. Aktuálny stav si overte v [prehľade rozšírení](https://modelcontextprotocol.io/extensions/overview)
> skôr, ako na niektorom z nich začnete stavať.

## Pôvod informácií

Stavy a dátumy zmien stavov:

- [Prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview),
  je zdrojom označenia stavu každého rozšírenia a opisu verzie Beta. Jeho história v
  `modelcontextprotocol/modelcontextprotocol` uvádza dátumy označení:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills a Server
  Cards) a `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Presunutie špecifikácie Skills do stavu špecifikácie/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Pridanie špecifikácie rozšírenia Events v stave Beta“, 2026-11-19.
- Dátumy žiadostí o stiahnutie SEP pochádzajú z GitHubu:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  a [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Postupy a pravidlá:

- Skills:
  [prehľad](https://modelcontextprotocol.io/extensions/skills/overview) a
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (dohadovanie schopností L35-67, URI skillov L196-205, integrita L476-512,
  bezpečnostné aspekty L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) a
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, položky katalógu L33-43, postup klienta L102-126,
  konzistentnosť L146-179, hostované umiestnenie L181-200, bezpečnosť prenosu
  L287-290).
- Events:
  [prehľad](https://modelcontextprotocol.io/extensions/events/overview) a
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (úvod L11-17, náhradný postup L78, kurzor pri dotazovaní L281, medzery L689,
  nedôveryhodné obsahy L823-831, autorizácia L837-843).
- Skills od dodávateľa:
  [Používanie skills s agentmi Microsoft Foundry (v ukážkovej verzii)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  To, či táto funkcia dokáže používať skills poskytované cez MCP, NIE JE OVERENÉ.
- Podpora SDK: vyhľadávanie v nainštalovanom `mcp==2.3.0` balíku výrazov názvov metód
  a identifikátorov rozšírení uvedených vyššie neprinieslo žiadne zhody.

Vráťte sa do [laboratória](README.md) alebo na stránku [Príspevky komunity](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->