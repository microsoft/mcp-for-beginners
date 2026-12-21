# Porovnání Skills, Server Cards a Events

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards a Events jsou oficiální rozšíření MCP. Všechna tři jsou
ve **stavu Beta**: "Vítáme jejich skutečné používání. Zpětně nekompatibilní změny jsou zdokumentovány.“ Každé
lze snadno zaměnit za něco, čím není, a žádné z nich není povolením
k čemukoli. Tato stránka vysvětluje, co každé z nich standardizuje, jak funguje jeho tok
a co nedokazuje.

Představte si hotel. Skill je tištěný postup, který vám předá recepce
a opatří razítkem recepce, která vám ho dala. Server Card je cedule venku
před hotelem. Event je telefonát z recepce na pokoj, když dorazí balík. Nejdřív
byste si přečetli postup, než se jím budete řídit, ověřili ceduli u osoby na
recepci a pak se sami rozhodli, zda si pro balík zajdete dolů.

Rozšíření jsou ve výchozím nastavení vypnutá. Server inzeruje rozšíření v
`server/discover`, a klient ho použije pouze poté, co ho výslovně povolí a uvidí toto
Python SDK, které tento laboratorní příklad používá, `mcp==2.3.0`, nemá vestavěnou
podporu žádného z těchto tří rozšíření: při prohledání jeho zdrojového kódu nenajdeme `skills/list`,
`skills/get`, `events/list`, `events/poll`ani `server-card`. Proto je
jedinou spustitelnou částí této stránky volitelná část věnovaná Server Cards, kterou tento laboratorní příklad
implementuje ručně.

## Stručný přehled

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Rozšíření** | `io.modelcontextprotocol/skills` | MCP Server Card, typ média `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stav** | Beta, cílová fáze zatím neuvedena | Beta, cílová fáze zatím neuvedena | Beta, cílová fáze zatím neuvedena |
| **Označení Beta je v přehledu rozšíření od** | 2026-10-29 (specifikace přešla také do stavu `specification/beta/` téhož dne) | 2026-10-29 | 2026-11-20 (specifikace byla přidána ve stavu Beta dne 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), finální. Otevřeno 2026-04-23, sloučeno 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), finální. Otevřeno 2026-01-21, sloučeno 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), finální. Otevřeno 2026-10-05, sloučeno 2026-11-19. |
| **Co standardizuje** | Poskytování Agent Skills přes MCP: `skills/list`, `skills/get`, volitelný `resources/directory/read`a záznam skillu s frontmatter a manifestem kontrolních součtů souborů. Soubory se čtou pomocí `resources/read`. | Dokument JSON popisující identitu a podrobnosti připojení jednoho serveru před připojením; lze ho najít prostřednictvím AI Catalog na adrese `/.well-known/ai-catalog.json` | Odebírání událostí z nadřazeného systému s argumenty: `events/list`, poté dotazování (`events/poll`), odesílání (`events/stream`)nebo doručování prostřednictvím webhooku (`events/subscribe`) s obnovitelným kurzorem |
| **Kdo ho poskytuje** | Připojený server MCP přes vaše připojení MCP | Provozovatel serveru na HTTP originu. Katalog může odkazovat na karty na jiných doménách. | Připojený server MCP, který zprostředkovává komunikaci s nadřazeným systémem, například poštou nebo incidenty |
| **Kdy si ho přečtete** | Poté, co `server/discover` inzeruje rozšíření, když hostitel vytváří seznam skillů nebo když model či uživatel vybere skill | Před připojením ke vzdálenému serveru HTTP, například při konfiguraci připojení | Poté, co `server/discover` inzeruje rozšíření, při přihlášení k odběru a při každém příchodu události |
| **Co nedokazuje** | Že je skill bezpečný nebo že ho napsal někdo, koho si myslíte. Kontrolní součty dokazují, že soubor odpovídá záznamu, nikoli že je důvěryhodný kterýkoli z nich. Název skillu nedokládá autorství ani doporučení. | Nic závazného. Klienti NESMĚJÍ považovat obsah karty za autoritativní při bezpečnostních rozhodnutích ani při rozhodování o řízení přístupu. Podpora rozšíření se může u jednotlivých uživatelů lišit. Karta neuvádí žádné nástroje. | Že je datová část pravdivá nebo bezpečná. Datové části jsou nedůvěryhodné, stejně jako výsledky nástrojů. Přijetí události agenta nikdy neopravňuje k provedení akce. |
| **Není totéž co** | dovednosti dodavatele, například [skills v agentech Microsoft Foundry (ve verzi Preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), které vytváříte a verzujete v rámci daného produktu. Dovednosti v místním systému souborů, za které hostitelé NESMĚJÍ vydávat skill poskytovaný přes MCP. Nástroj, který běží na serveru, místo aby dával pokyny modelu. | registr `server.json`, do kterého vydavatel odesílá položku MCP Registry pod ověřeným jmenným prostorem. `server/discover`, která je živá a platí pro každé připojení. Uživatelský katalog nástrojů, které smíte volat. | `notifications/tools/list_changed` a zbytek rodiny `list_changed` , které pouze oznamují změnu seznamu a neobsahují argumenty, datovou část ani kurzor. `notifications/resources/updated`. Úkoly, které sledují operaci zahájenou samotným klientem. |
| **Podpora v tomto laboratorním příkladu `mcp==2.3.0`** | Žádná | Žádná. Tento laboratorní příklad načítá a ověřuje karty vlastním kódem. | Žádná |
| **V tomto laboratorním příkladu** | Zde pouze porovnáno, nespouští se | Volitelná část [ve stavu Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Zde pouze porovnáno, nespouští se |

Přehled registru, Server Card, `server/discover`a `tools/list`
vedle sebe najdete v části
[Čtyři způsoby, jak se dozvědět o serveru](README.md#four-ways-to-learn-about-a-server).

## Objevování Skills vázané na origin

Identitu skillu tvoří dvojice: označení serveru, který ho poskytl a které mu přiřadil
hostitel, a URI skillu. Dva servery mohou poskytovat stejný
`skill://refunds/SKILL.md`, ale jde o dva nesouvisející skilly.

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
   `server/discover`. Klienti volají `skills/list` a `skills/get` pouze poté, co
   tuto deklaraci uvidí.
2. `skills/list` vrátí frontmatter každého skillu a úplný manifest
   jeho souborů s kontrolními součty SHA-256 a velikostmi. Pokud má hostitel pouze URI,
   `skills/get` vrátí právě tento záznam. Neznámé URI vrátí `-32602`.
3. Když hostitel čte uvedený soubor, MUSÍ ověřit jeho velikost a kontrolní součet a
   NESMÍ použít obsah, který jim neodpovídá. MUSÍ také porovnat
   `SKILL.md` frontmatter se záznamem.
4. Hostitelé MUSÍ přiřadit obsahu skillu označení jeho původního serveru v okamžiku, kdy
   vstupuje do kontextu modelu, a MUSÍ servery identifikovat pomocí označení přiřazeného hostitelem,
   nikoli pomocí `serverInfo.name`.
5. Pokud hostitel uchovává schválení, MUSÍ je navázat na každé `uri` a
   `digest` v záznamu. Jiná sada znamená, že schválení je odvoláno, a
   hostitel se MUSÍ před načtením nebo spuštěním znovu zeptat.

Objevení neznamená povolení. Hostitelé MUSÍ s obsahem skillu zacházet jako s nedůvěryhodným vstupem
a NESMĚJÍ mu přisuzovat vyšší autoritu než ostatnímu kontextu. Spouštění kódu na straně hostitele
a pole `allowed-tools` vyžadují výslovné schválení pro každý skill. Specifikace
umožňuje hostitelům podmínit samotné načtení schválením; v tomto laboratorním příkladu se doporučuje
tak postupovat a znovu se zeptat pokaždé, když se změní manifest.

Volitelná část [věnovaná Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ověřuje každý číslovaný krok podle zaznamenaných snímků stavu v
`SkillsElectiveTests` v
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
V tomto laboratorním příkladu není žádný živý `skills/list` server.

## Získání veřejné Server Card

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

1. Klienti provádějící zjišťování na úrovni domény BY se MĚLI pokusit o
   `/.well-known/ai-catalog.json`.
2. Záznam Server Card obsahuje `identifier`, `type` z
   `application/mcp-server-card+json`a právě jednu z možností `url` nebo `data`.
3. Klient BY MĚL poslat `Accept: application/mcp-server-card+json` při
   získávání karty. Server MŮŽE svou kartu umístit na
   `<streamable-http-url>/server-card`.
4. Hostované karty MUSÍ v produkčním prostředí používat HTTPS. HTTP je určeno pouze pro místní vývoj,
   proto tato volitelná část používá `127.0.0.1`.
5. Klienti BY MĚLI tvrzení na kartě ověřovat vůči živému připojení a
   v případě nesouladu dávat přednost hodnotám z běžícího připojení. Klienti NESMĚJÍ považovat obsah karty
   za autoritativní při bezpečnostních rozhodnutích ani při rozhodování o řízení přístupu.

Objevení neznamená povolení. Karta je veřejný popis poskytnutý předem. Neuvádí
nástroje, není specifická pro uživatele a podpora rozšíření se
vyjednává v `server/discover`.

## Doručování událostí z nadřazeného systému

Tato posloupnost ukazuje doručování pomocí dotazování. Push a webhook doručují stejný
tvar události.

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

1. Klient NESMÍ odesílat požadavky `events/*` serveru, který
   rozšíření neinzeroval.
2. `events/list` popisuje jednotlivé typy událostí. Klient se přihlásí k odběru pomocí názvu
   a argumentů; `null` kurzor znamená „začít od této chvíle“.
3. Každá událost je `{eventId, name, timestamp, data, cursor}`. Klient
   uloží kurzor a naváže na něj.
4. `truncated: true` znamená, že některé události mohly být přeskočeny. Klienti BY S NÍM MĚLI zacházet
   jako s mezerou a uložit nový kurzor.
5. S datovými částmi se MUSÍ zacházet stejně obezřetně jako s výsledky nástrojů a
   klienti BY je MĚLI před předáním modelu sanitizovat nebo spustit v sandboxu.

Objevení neznamená povolení. Přijetí události agenta neopravňuje k tomu, aby
jednal. Následná volání nástrojů podléhají běžné autorizaci MCP a v
hostiteli, jako je tento laboratorní příklad, také stejné bráně schvalování nástrojů.

> [!NOTE]
> Tyto tři toky jsou ve stavu Beta a jsou volitelné. K dokončení tohoto laboratorního příkladu
> je nepotřebujete. Aktuální fázi zjistíte v [přehledu rozšíření](https://modelcontextprotocol.io/extensions/overview)
> dříve, než začnete na některém z nich stavět.

## Původ informací

Fáze a data jejich změn:

- [Přehled rozšíření](https://modelcontextprotocol.io/extensions/overview),
  je zdrojem označení fáze každého rozšíření i popisu fáze Beta. Historie v něm
  `modelcontextprotocol/modelcontextprotocol` uvádí data změn označení:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills a Server
  Cards) a `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Přesunout specifikaci Skills do fáze specifikace/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Přidat specifikaci rozšíření Events ve fázi Beta“, 2026-11-19.
- Data žádostí o změnu SEP pocházejí z GitHubu:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  a [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Toky a pravidla:

- Skills:
  [přehled](https://modelcontextprotocol.io/extensions/skills/overview) a
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (vyjednávání schopností L35-67, URI skillů L196-205, integrita L476-512,
  bezpečnostní aspekty L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) a
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, položky katalogu L33-43, tok klienta L102-126,
  konzistence L146-179, hostované umístění L181-200, zabezpečení přenosu
  L287-290).
- Events:
  [přehled](https://modelcontextprotocol.io/extensions/events/overview) a
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (úvod L11-17, záložní řešení L78, kurzor při dotazování L281, mezery L689,
  nedůvěryhodné datové části L823-831, autorizace L837-843).
- Dovednosti dodavatele:
  [Používání skills s agenty Microsoft Foundry (ve verzi Preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  NENÍ OVĚŘENO, zda tato funkce dokáže využívat skilly poskytované přes MCP.
- Podpora SDK: prohledání nainstalovaného `mcp==2.3.0` balíčku na názvy metod
  a výše uvedené identifikátory rozšíření nevrátilo žádné shody.

Zpět na [laboratorní příklad](README.md) nebo na [komunitní příspěvky](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->