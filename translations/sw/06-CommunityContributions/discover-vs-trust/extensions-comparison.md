# Linganisha Skills, Server Cards, na Events

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, na Events ni viendelezi rasmi vya MCP. Vyote vitatu viko
katika **Beta**: "Matumizi halisi yanakaribishwa. Mabadiliko yanayoweza kuvunja uoanifu yataandikwa." Kila kimoja
ni rahisi kukichanganya na kitu kingine, na hakuna kinachotoa ruhusa
ya kufanya chochote. Ukurasa huu unaeleza kila kimoja husanifisha, jinsi mtiririko wake
unavyofanya kazi, na kile ambacho hauhakikishi.

Fikiria hoteli. Skill ni utaratibu uliochapishwa ambao mhudumu wa mapokezi anakukabidhi,
ukiwa na muhuri unaoonyesha dawati lililokukabidhi. Server Card ni bango lililo
nje. Event ni dawati kupiga simu chumbani kwako kifurushi kinapowasili. Unge
soma utaratibu kabla ya kuufuata, linganisha bango na mtu aliye kwenye
dawati, kisha bado ujiamulie mwenyewe kama utashuka kuchukua kifurushi.

Viendelezi havitumiki kwa chaguomsingi. Seva hutangaza kiendelezi katika
`server/discover`, na mteja hukitumia tu baada ya kukubali kukitumia na kuona
Tangazo la SDK ya Python ambalo maabara hii imefunga kwenye toleo lake, `mcp==2.3.0`, halina usaidizi uliojengewa ndani
kwa chochote kati ya vitatu hivi: ukitafuta kwenye msimbo wake chanzo, hutapata `skills/list`,
`skills/get`, `events/list`, `events/poll`, au `server-card`. Ndiyo maana
sehemu pekee ya ukurasa huu inayoweza kuendeshwa ni chaguo la hiari la Server Card, ambalo maabara
inatekeleza kwa mkono.

## Kwa muhtasari

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Kiendelezi** | `io.modelcontextprotocol/skills` | MCP Server Card, aina ya midia `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Hatua** | Beta, lengwa bado halijatangazwa | Beta, lengwa bado halijatangazwa | Beta, lengwa bado halijatangazwa |
| **Lebo ya Beta kwenye muhtasari wa viendelezi tangu** | 2026-10-29 (specification nayo ilipohamia kwenye `specification/beta/` siku hiyo) | 2026-10-29 | 2026-11-20 (specification iliongezwa katika hatua ya Beta mnamo 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), ya mwisho. Ilifunguliwa 2026-04-23, ikaunganishwa 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), ya mwisho. Ilifunguliwa 2026-01-21, ikaunganishwa 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), ya mwisho. Ilifunguliwa 2026-10-05, ikaunganishwa 2026-11-19. |
| **Kile inachosawazisha** | Kutoa Agent Skills kupitia MCP: `skills/list`, `skills/get`, hiari `resources/directory/read`, na ingizo la skill lenye frontmatter pamoja na manifest ya digest za faili. Faili husomwa kwa kutumia `resources/read`. | Hati ya JSON inayoeleza utambulisho na maelezo ya muunganisho ya seva moja kabla ya kuunganisha, inayopatikana kupitia AI Catalog kwenye `/.well-known/ai-catalog.json` | Kujiandikisha kupokea matukio kutoka mfumo wa juu kwa kutumia hoja: `events/list`, kisha kupiga kura (`events/poll`), kutuma (`events/stream`)au webhook (`events/subscribe`) ili kufikisha matukio kwa kutumia kielekezi kinachoweza kuendelezwa tena |
| **Anayetoa huduma** | Seva ya MCP iliyounganishwa, kupitia muunganisho wako wa MCP | Mwendeshaji wa seva, kwenye asili ya HTTP. Katalogi inaweza kuelekeza kwenye kadi zilizo kwenye vikoa vingine. | Seva ya MCP iliyounganishwa inayounganisha mfumo wa juu, kama vile barua pepe au matukio ya hitilafu |
| **Unapoisoma** | Baada ya `server/discover` kutangaza kiendelezi, wakati hosti inaunda orodha yake ya skills au modeli au mtumiaji anapochagua skill | Kabla ya kuunganisha kwenye seva ya HTTP ya mbali, kwa mfano ili kusanidi muunganisho | Baada ya `server/discover` kutangaza kiendelezi, wakati wa kujisajili na kila tukio linapowasili |
| **Kile ambacho haithibitishi** | Kwamba skill ni salama au imeandikwa na mtu unayedhani. Digest huthibitisha kuwa faili inalingana na ingizo, si kwamba mojawapo linaaminika. Jina la skill halithibitishi uandishi wala uidhinishaji. | Hakuna kitu chenye mamlaka. Wateja LAZIMA WASICHUKULIE maudhui ya kadi kuwa yenye mamlaka kwa maamuzi ya usalama au udhibiti wa ufikiaji. Usaidizi wa kiendelezi unaweza kutofautiana kwa kila mtumiaji. Kadi haorodheshi zana zozote. | Kwamba data ya payload ni ya kweli au salama. Payload haziaminiki, kama matokeo ya zana. Kupokea tukio hakuwahi kuidhinisha wakala kuchukua hatua. |
| **Si sawa na** | Skills za wauzaji, kama vile [skills katika mawakala wa Microsoft Foundry (hakikisho)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ambazo unaziandika na kuzitolea matoleo ndani ya bidhaa hiyo. Skills za mfumo wa faili wa ndani, ambazo hosti LAZIMA ZISIRUHUSU skill inayotolewa kupitia MCP kuiga. Zana, ambayo huendeshwa kwenye seva badala ya kutoa maagizo kwa modeli. | Sajili `server.json`, ambayo mchapishaji huwasilisha kwenye MCP Registry chini ya nafasi ya majina iliyothibitishwa. `server/discover`, ambayo ni ya moja kwa moja na ya kila muunganisho. Katalogi ya kila mtumiaji ya zana anazoruhusiwa kutumia. | `notifications/tools/list_changed` na nyingine katika familia ya `list_changed` , ambazo husema tu kwamba orodha imebadilika na hazina hoja, payload wala kielekezi. `notifications/resources/updated`. Tasks, ambazo hufuatilia operesheni iliyoanzishwa na mteja mwenyewe. |
| **Usaidizi katika `mcp==2.3.0`** | Hakuna | Hakuna. Maabara hii hupakua na kuthibitisha kadi kwa kutumia msimbo wake yenyewe. | Hakuna |
| **Katika maabara hii** | Zinalinganishwa hapa, hazijaendeshwa | Chaguo la [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Linalinganishwa hapa, halijaendeshwa |

Kwa ulinganisho wa orodha ya sajili, Server Card, `server/discover`, na `tools/list`
kwa pamoja, angalia
[Njia nne za kupata maelezo kuhusu seva](README.md#four-ways-to-learn-about-a-server).

## Ugunduzi wa Skills unaofungamana na asili

Utambulisho wa skill ni jozi ya lebo ya hosti kwa seva iliyoitoa
na URI ya skill. Seva mbili zinaweza kutoa
`skill://refunds/SKILL.md`, na hizo ni skills mbili zisizohusiana.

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

1. Seva hutangaza `resources` na `io.modelcontextprotocol/skills` katika
   `server/discover`Wateja huita `skills/list` na `skills/get` tu baada ya
   kuona tangazo hilo.
2. `skills/list` hurejesha frontmatter ya kila skill na manifest kamili ya
   faili zake zenye digest za SHA-256 na ukubwa. Ikiwa hosti ina URI pekee,
   `skills/get` hurejesha ingizo hilo pekee. URI isiyojulikana hurejesha `-32602`.
3. Hosti inaposoma faili iliyoorodheshwa, LAZIMA ithibitishe ukubwa na digest, na
   LAZIMA ISITUMIE maudhui yasiyolingana. Pia LAZIMA ilinganishe
   `SKILL.md` frontmatter na ingizo.
4. Hosti LAZIMA ziweke lebo ya seva asili kwenye maudhui ya skill yanapoingia
   kwenye muktadha wa modeli, na LAZIMA zitambue seva kwa kutumia lebo iliyowekwa na hosti,
   si kwa kutumia `serverInfo.name`.
5. Hosti ikihifadhi idhini, LAZIMA iifunge kwenye kila `uri` na
   `digest` iliyo kwenye ingizo. Seti tofauti humaanisha kuwa idhini imebatilishwa, na
   hosti LAZIMA iombe tena kabla ya kupakia au kutekeleza.

Ugunduzi si ruhusa. Hosti LAZIMA zichukulie maudhui ya skill kama ingizo lisiloaminika
na LAZIMA ZISILICHUKULIE kuwa na mamlaka ya juu kuliko muktadha mwingine. Utekelezaji wa msimbo upande wa hosti
na sehemu ya `allowed-tools` zinahitaji idhini ya wazi kwa kila skill. Specification ya
huruhusu hosti kuweka upakiaji wenyewe nyuma ya idhini; utaratibu wa maabara hii ni
kufanya hivyo, na kuomba tena kila manifest inapobadilika.

Chaguo la [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
hujaribu kila hatua yenye nambari dhidi ya picha za hali zilizorekodiwa katika
`SkillsElectiveTests` katika
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Hakuna seva ya `skills/list` moja kwa moja kwenye maabara hii.

## Upatikanaji wa Server Card hadharani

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

1. Wateja wanaofanya ugunduzi katika kiwango cha kikoa WANAPASWA kujaribu
   `/.well-known/ai-catalog.json`.
2. Ingizo la Server Card lina `identifier`, a `type` ya
   `application/mcp-server-card+json`, na hasa moja kati ya `url` au `data`.
3. Mteja ANAPASWA kutuma `Accept: application/mcp-server-card+json` unapo
   pata kadi. Seva INAWEZA kupangisha kadi yake kwenye
   `<streamable-http-url>/server-card`.
4. Kadi zilizopangishwa LAZIMA zitumie HTTPS katika mazingira ya uzalishaji. HTTP ni kwa ajili ya uundaji wa ndani
   pekee, ndiyo maana chaguo hili linaendelea kutumia `127.0.0.1`.
5. Wateja WANAPASWA kuthibitisha madai ya kadi dhidi ya muunganisho wa moja kwa moja na
   kupendelea thamani za wakati wa utekelezaji zinapotofautiana. Wateja LAZIMA WASICHUKULIE maudhui ya kadi
   kuwa yenye mamlaka kwa maamuzi ya usalama au udhibiti wa ufikiaji.

Ugunduzi si ruhusa. Kadi ni maelezo ya umma yanayotolewa mapema. Haiorodheshi zana, haitofautiani kwa kila mtumiaji, na usaidizi wa kiendelezi
hujadiliwa katika
wakati wa maunganisho. `server/discover`.

## Uwasilishaji wa matukio kutoka mfumo wa juu

Mfuatano huu unaonyesha uwasilishaji kwa kupiga kura. Push na webhook huwasilisha muundo uleule wa
tukio.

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

1. Mteja LAZIMA ASITUME `events/*` maombi kwa seva ambayo haija
   tangaza kiendelezi.
2. `events/list` hueleza kila aina ya tukio. Mteja hujiandikisha kwa kutumia jina
   na hoja, na `null` kielekezi humaanisha "anza kuanzia sasa".
3. Kila tukio ni `{eventId, name, timestamp, data, cursor}`. Mteja
   huhifadhi kielekezi na kuendelea kutoka hapo.
4. `truncated: true` humaanisha kuwa huenda matukio mengine yamerukwa. Wateja WANAPASWA kulichukulia
   kama pengo na kuhifadhi kielekezi kipya.
5. Payload LAZIMA zichukuliwe kwa tahadhari sawa na matokeo ya zana, na
   wateja WANAPASWA kuzisafisha au kuziweka kwenye sandbox kabla hazijafika kwa modeli.

Ugunduzi si ruhusa. Kupokea tukio hakumruhusu wakala
kutenda. Miito ya zana inayofuata hupitia uidhinishaji wa kawaida wa MCP, na katika
hosti kama ya maabara hii, kupitia lango lilelile la idhini ya zana.

> [!NOTE]
> Mtiririko huu wote mitatu uko kwenye Beta na ni ya hiari. Huhitaji kuitumia ili kumaliza
> maabara. Angalia [muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview)
> ili kujua hatua ya sasa kabla ya kujenga kitu kwa kutegemea mojawapo.

## Asili ya vyanzo

Hatua na tarehe za hatua:

- [Muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview),
  ndicho chanzo cha kila lebo ya hatua na maelezo ya Beta. Historia yake katika
  `modelcontextprotocol/modelcontextprotocol` inaweka tarehe za lebo:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills na Server
  Cards) na `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Hamisha specification ya Skills hadi specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Ongeza specification ya kiendelezi cha Events katika Beta", 2026-11-19.
- Tarehe za maombi ya mabadiliko ya SEP zimetoka GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  na [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Mtiririko na kanuni:

- Skills:
  [muhtasari](https://modelcontextprotocol.io/extensions/skills/overview) na
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (majadiliano ya uwezo L35-67, URI za skill L196-205, uadilifu L476-512,
  masuala ya usalama L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) na
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI inayojulikana L20-31, maingizo ya katalogi L33-43, mtiririko wa mteja L102-126,
  uthabiti L146-179, mahali pa kupangisha L181-200, usalama wa usafirishaji
  L287-290).
- Events:
  [muhtasari](https://modelcontextprotocol.io/extensions/events/overview) na
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (utangulizi L11-17, njia mbadala L78, kielekezi cha kura L281, mapengo L689,
  payload zisizoaminika L823-831, uidhinishaji L837-843).
- Skills za wauzaji:
  [Tumia skills pamoja na mawakala wa Microsoft Foundry (hakikisho)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Kama kipengele hicho kinaweza kutumia skills zinazotolewa kupitia MCP HAIJATHIBITISHWA.
- Usaidizi wa SDK: utafutaji katika kifurushi kilichosakinishwa cha `mcp==2.3.0` mbinu
  na vitambulishi vya viendelezi vilivyo hapo juu haukupata matokeo yoyote.

Rudi kwenye [maabara](README.md) au kwenye [Michango ya jumuiya](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->