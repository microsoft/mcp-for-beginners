# Primerjava Skills, Server Cards in Events

> Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards in Events so uradne razširitve MCP. Vse tri so
v **beta**: "Uporaba v praksi je dobrodošla. Nezdružljive spremembe so dokumentirane.« Vsako
je mogoče zlahka zamenjati za nekaj, kar ni, nobena pa ni dovoljenje
za kakršno koli dejanje. Ta stran pojasnjuje, kaj posamezna razširitev standardizira, kako poteka
in česa ne dokazuje.

Predstavljajte si hotel. Skill je natisnjen postopek, ki vam ga izroči
recepcija, žigosan z oznako recepcije, ki vam ga je dala. Server Card je tabla
pred vhodom. Event je klic z recepcije v vašo sobo, ko prispe paket. Preden
bi sledili postopku, bi ga prebrali; tablo bi primerjali z osebo na
recepciji, nato pa bi se še vedno sami odločili, ali se boste šli ponj.

Razširitve so privzeto izklopljene. Strežnik oglašuje razširitev v
`server/discover`, odjemalec pa jo uporablja šele, ko jo omogoči in vidi to
obvestilo. Pythonov SDK, ki ga ta laboratorijska vaja zaklene na določeno različico, `mcp==2.3.0`, nima vgrajene
podpore za nobeno od teh treh: iskanje v izvorni kodi ne najde `skills/list`,
`skills/get`, `events/list`, `events/poll`ne `server-card`. Zato je
edini del te strani, ki ga je mogoče zagnati, izbirna vaja Server Card, ki jo
laboratorijska vaja izvede ročno.

## Na kratko

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Razširitev** | `io.modelcontextprotocol/skills` | MCP Server Card, vrsta medija `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stopnja** | Beta, ciljna različica še ni navedena | Beta, ciljna različica še ni navedena | Beta, ciljna različica še ni navedena |
| **Oznaka Beta na pregledu razširitev od** | 2026-10-29 (saj se je specifikacija istega dne premaknila v `specification/beta/` to stopnjo) | 2026-10-29 | 2026-11-20 (specifikacija je bila 2026-11-19 dodana kot Beta) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), dokončan. Odprt 2026-04-23, združen 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), dokončan. Odprt 2026-01-21, združen 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), dokončan. Odprt 2026-10-05, združen 2026-11-19. |
| **Kaj standardizira** | Nudenje Agent Skills prek MCP: `skills/list`, `skills/get`, izbirno `resources/directory/read`, in vnos spretnosti z glavo frontmatter ter manifestom zgoščenih vrednosti datotek. Datoteke se berejo z `resources/read`. | Dokument JSON, ki opisuje identiteto in podrobnosti povezave enega strežnika pred povezavo; najde se prek AI Catalog na `/.well-known/ai-catalog.json` | Naročanje na dogodke iz nadrejenega sistema z argumenti: `events/list`, nato preverjanje z (`events/poll`), potiskanje (`events/stream`)ali dostava prek webhooka (`events/subscribe`) z nadaljevalnim kazalcem |
| **Kdo jo zagotavlja** | Povezani strežnik MCP prek vaše povezave MCP | Upravljavec strežnika na izvoru HTTP. Katalog lahko kaže na kartice v drugih domenah. | Povezani strežnik MCP, ki posreduje dogodke iz nadrejenega sistema, na primer pošte ali incidentov |
| **Kdaj jo preberete** | Ko `server/discover` strežnik oglašuje razširitev, ko gostitelj sestavlja seznam spretnosti ali ko model oziroma uporabnik izbere spretnost | Pred povezavo z oddaljenim strežnikom HTTP, na primer za konfiguracijo povezave | Ko `server/discover` strežnik oglašuje razširitev, ko se naročite in vsakič, ko prispe dogodek |
| **Česa ne dokazuje** | Da je spretnost varna ali da jo je napisala oseba, za katero mislite, da jo je. Zgoščene vrednosti dokazujejo, da se datoteka ujema z vnosom, ne pa, da je katera koli od teh stvari zaupanja vredna. Ime spretnosti ne potrjuje avtorstva ali odobritve. | Ničesar avtoritativnega. Odjemalci vsebine kartice NE SMEJO obravnavati kot avtoritativne pri varnostnih odločitvah ali odločitvah o nadzoru dostopa. Podpora razširitvi se lahko razlikuje glede na uporabnika. Kartica ne navaja orodij. | Da je koristni tovor resničen ali varen. Koristni tovori niso zaupanja vredni, tako kot rezultati orodij. Prejem dogodka agentu nikoli ne daje dovoljenja za ukrepanje. |
| **Ni enako kot** | Spretnosti ponudnika, na primer [spretnosti v agentih Microsoft Foundry (predogledna različica)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ki jih ustvarite in jim določite različice znotraj tega izdelka. Lokalne spretnosti datotečnega sistema, za katere gostitelji NE SMEJO dovoliti, da bi jih posnemala spretnost, ki jo zagotavlja MCP. Orodje, ki se izvaja v strežniku, namesto da bi dajalo navodila modelu. | register `server.json`, v katerega izdajatelj odda vnos pod overjenim imenskim prostorom v MCP Registry. `server/discover`, ki je sprotna in velja za posamezno povezavo. Katalog orodij, ki jih lahko kličete kot uporabnik. | `notifications/tools/list_changed` in preostala družina `list_changed` , ki sporočajo le, da se je seznam spremenil, in ne vsebujejo argumentov, koristnega tovora ali kazalca. `notifications/resources/updated`. Opravila, ki spremljajo operacijo, ki jo je začel sam odjemalec. |
| **Podpora v `mcp==2.3.0`** | Brez | Brez. Ta laboratorijska vaja pridobiva in preverja kartice z lastno kodo. | Brez |
| **V tej laboratorijski vaji** | Primerjano, ni izvedeno | Izbirna vaja [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Primerjano, ni izvedeno |

Za primerjavo vnosa v registru, Server Card, `server/discover`in `tools/list`
drug ob drugem glejte
[Štirje načini za spoznavanje strežnika](README.md#four-ways-to-learn-about-a-server).

## Odkrivanje Skills, vezano na izvor

Identiteto spretnosti sestavljata oznaka, ki jo gostitelj uporablja za strežnik, ki jo je posredoval,
in URI spretnosti. Dva strežnika lahko oba posredujeta
`skill://refunds/SKILL.md`, vendar gre za dve nepovezani spretnosti.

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

1. Strežnik navede `resources` in `io.modelcontextprotocol/skills` v
   `server/discover`. Odjemalci kličejo `skills/list` in `skills/get` šele potem, ko
   vidijo to navedbo.
2. `skills/list` vrne glavo frontmatter za vsako spretnost in popoln manifest
   njenih datotek z zgoščenimi vrednostmi SHA-256 in velikostmi. Če ima gostitelj samo URI,
   `skills/get` vrne ta posamezni vnos. Za neznan URI se vrne `-32602`.
3. Ko gostitelj prebere navedeno datoteko, MORA preveriti njeno velikost in zgoščeno vrednost ter
   NE SME uporabiti vsebine, ki se ne ujema. Primerjati MORA tudi
   `SKILL.md` glavo frontmatter z vnosom.
4. Gostitelji MORAJO označiti vsebino spretnosti z izvornim strežnikom na mestu, kjer
   vstopi v kontekst modela, strežnike pa MORajo prepoznati z oznako, ki jo dodeli gostitelj,
   ne pa z `serverInfo.name`.
5. Če gostitelj shrani odobritev, jo MORA vezati na vsak `uri` in
   `digest` v vnosu. Drugačen nabor pomeni, da je odobritev preklicana, zato
   mora gostitelj pred nalaganjem ali izvajanjem znova vprašati za dovoljenje.

Odkrivanje ni dovoljenje. Gostitelji MORAJO vsebino spretnosti obravnavati kot nezaupanja vreden vhod
in je NE SMEJO obravnavati kot avtoritativnejšo od drugega konteksta. Izvajanje kode na strani gostitelja
in polje `allowed-tools` zahtevata izrecno odobritev za vsako spretnost. Specifikacija
gostiteljem omogoča, da nalaganje samo pogojujejo z odobritvijo; praksa te laboratorijske vaje je, da
to storijo in za dovoljenje znova vprašajo ob vsaki spremembi manifesta.

Izbirna vaja [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
preveri vsak oštevilčen korak glede na zabeležene posnetke v
`SkillsElectiveTests` v
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
V tej laboratorijski vaji ni sprotnega strežnika `skills/list` .

## Javno pridobivanje Server Card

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

1. Odjemalci, ki odkrivajo strežnike na ravni domene, NAJ poskusijo
   `/.well-known/ai-catalog.json`.
2. Vnos Server Card vsebuje `identifier`, `type` od
   `application/mcp-server-card+json`, in natanko enega od `url` ali `data`.
3. Odjemalec NAJ pošlje `Accept: application/mcp-server-card+json` ko
   prejme kartico. Strežnik LAHKO gosti svojo kartico na
   `<streamable-http-url>/server-card`.
4. Kartice, ki gostujejo na strežnikih, MORAJO v produkciji uporabljati HTTPS. HTTP je namenjen samo lokalnemu razvoju,
   zato izbirna vaja uporablja samo `127.0.0.1`.
5. Odjemalci NAJ trditve na kartici preverijo glede na dejavno povezavo in
   v primeru neskladja dajo prednost vrednostim izvajalnega okolja. Odjemalci vsebine kartice
   NE SMEJO obravnavati kot avtoritativne pri varnostnih odločitvah ali odločitvah o nadzoru dostopa.

Odkrivanje ni dovoljenje. Kartica je javni opis, podan vnaprej. Ne
navaja orodij, ni prilagojena posameznemu uporabniku, podpora razširitvi pa se
dogovori v `server/discover`.

## Dostava dogodkov iz nadrejenega sistema

To zaporedje prikazuje dostavo s preverjanjem. Potiskanje in webhook dostavita enako
obliko dogodka.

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

1. Odjemalec NE SME pošiljati zahtev `events/*` strežniku, ki ni
   oglaševal razširitve.
2. `events/list` opisuje posamezne vrste dogodkov. Odjemalec se naroči z imenom
   in argumenti, kazalec `null` pa pomeni »začni od zdaj«.
3. Vsak dogodek je `{eventId, name, timestamp, data, cursor}`. Odjemalec
   shrani kazalec in nadaljuje od njega.
4. `truncated: true` pomeni, da so bili nekateri dogodki morda izpuščeni. Odjemalci NAJ to
   obravnavajo kot vrzel in shranijo novi kazalec.
5. S koristnimi tovori je TREBA ravnati enako previdno kot z rezultati orodij, odjemalci pa
   NAJ jih očistijo ali izvajajo v peskovniku, preden dosežejo model.

Odkrivanje ni dovoljenje. Prejem dogodka agentu ne daje dovoljenja za
ukrepanje. Njegovi nadaljnji klici orodij potekajo prek običajnega preverjanja pooblastil MCP, v
gostitelju, kot je ta v laboratorijski vaji, pa tudi skozi ista vrata za odobritev orodij.

> [!NOTE]
> Ti trije postopki so v beta različici in izbirni. Za dokončanje
> laboratorijske vaje jih ne potrebujete. Na [pregledu razširitev](https://modelcontextprotocol.io/extensions/overview)
> preverite trenutno stopnjo, preden začnete uporabljati katero od njih.

## Izvor virov

Stopnje in datumi stopenj:

- [Pregled razširitev](https://modelcontextprotocol.io/extensions/overview),
  je vir vsake oznake stopnje in opisa beta. Zgodovina na
  `modelcontextprotocol/modelcontextprotocol` kaže datume oznak:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills in Server
  Cards) ter `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  »Premik specifikacije Skills na stopnjo specifikacije/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  »Dodajanje specifikacije razširitve Events v stopnji Beta«, 2026-11-19.
- Datumi zahtevkov za spremembe SEP so povzeti iz GitHuba:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  in [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Postopki in pravila:

- Skills:
  [pregled](https://modelcontextprotocol.io/extensions/skills/overview) ter
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (pogajanje o zmožnostih L35-67, URI-ji spretnosti L196-205, celovitost L476-512,
  varnostni vidiki L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ter
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, vnosi v katalogu L33-43, postopek odjemalca L102-126,
  skladnost L146-179, mesto gostovanja L181-200, varnost prenosa
  L287-290).
- Events:
  [pregled](https://modelcontextprotocol.io/extensions/events/overview) ter
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (uvod L11-17, nadomestni način L78, kazalec preverjanja L281, vrzeli L689,
  nezaupanja vredni koristni tovori L823-831, pooblastila L837-843).
- Spretnosti ponudnika:
  [Uporaba spretnosti z agenti Microsoft Foundry (predogledna različica)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Ali lahko ta funkcija uporablja spretnosti, ki jih zagotavlja MCP, ni PREVERJENO.
- Podpora SDK: iskanje v nameščenem `mcp==2.3.0` paketu za imena metod
  in zgornje identifikatorje razširitev ni vrnilo nobenega zadetka.

Vrnite se v [laboratorijsko vajo](README.md) ali k [prispevkom skupnosti](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->