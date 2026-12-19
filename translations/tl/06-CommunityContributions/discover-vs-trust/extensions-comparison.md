# Paghahambing sa Skills, Server Cards, at Events

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mga opisyal na extension ng MCP ang Skills, Server Cards, at Events. Lahat ng tatlo ay
nasa **Beta**: "Tinatanggap ang paggamit sa totoong sitwasyon. Idodokumento ang mga pagbabagong hindi backward-compatible." Bawat
isa ay madaling mapagkamalang ibang bagay, at wala sa mga ito ang pahintulot
na gumawa ng anuman. Ipinapaliwanag ng pahinang ito kung ano ang isinasa-standardize ng bawat isa, kung paano
gumagana ang daloy nito, at kung ano ang hindi nito pinatutunayan.

Isipin ang isang hotel. Ang Skill ay isang nakalimbag na pamamaraan na ibinibigay sa
iyo ng front desk, na may selyo ng desk na nagbigay nito. Ang Server Card ay ang karatulang nasa
labas. Ang Event ay ang pagtawag ng desk sa kuwarto mo kapag may dumating na parsela. Babasahin mo
ang pamamaraan bago ito sundin, titingnan kung tugma ang karatula sa taong nasa
desk, at magpapasya ka pa rin kung bababa ka para kunin ang parsela.

Naka-off bilang default ang mga extension. Ina-advertise ng server ang extension sa
`server/discover`, at ginagamit lamang ito ng client matapos itong mag-opt in at makita ang
Ang Python SDK na naka-pin sa lab na ito, `mcp==2.3.0`, ay walang built-in na
suporta para sa alinman sa tatlo: walang makita sa paghahanap sa source nito na `skills/list`,
`skills/get`, `events/list`, `events/poll`, o `server-card`. Kaya ang
tanging bahaging maaaring patakbuhin sa pahinang ito ay ang elektibong Server Card, na
ipinatutupad mismo ng lab.

## Sa isang sulyap

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Extension** | `io.modelcontextprotocol/skills` | MCP Server Card, uri ng media `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Yugto** | Beta, hindi pa tinutukoy ang susunod na yugto | Beta, hindi pa tinutukoy ang susunod na yugto | Beta, hindi pa tinutukoy ang susunod na yugto |
| **Nasa Beta ang label sa pangkalahatang-ideya ng mga extension mula noong** | 2026-10-29 (lumipat din sa `specification/beta/` araw na iyon ang spec) | 2026-10-29 | 2026-11-20 (idinagdag ang spec bilang Beta noong 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Pinal. Binuksan noong 2026-04-23, pinagsama noong 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Pinal. Binuksan noong 2026-01-21, pinagsama noong 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Pinal. Binuksan noong 2026-10-05, pinagsama noong 2026-11-19. |
| **Ano ang isinasa-standardize nito** | Pagbibigay ng Agent Skills sa pamamagitan ng MCP: `skills/list`, `skills/get`, opsyonal na `resources/directory/read`, at entry ng skill na may frontmatter at manifest ng mga digest ng file. Binabasa ang mga file gamit ang `resources/read`. | Isang JSON na dokumentong naglalarawan sa pagkakakilanlan at mga detalye ng koneksyon ng isang server bago ka kumonekta rito; matatagpuan ito sa pamamagitan ng AI Catalog sa `/.well-known/ai-catalog.json` | Pag-subscribe sa mga event mula sa upstream gamit ang mga argumentong: `events/list`, saka poll (`events/poll`), push (`events/stream`), o paghahatid sa pamamagitan ng webhook (`events/subscribe`) na may cursor na maaaring ipagpatuloy |
| **Sino ang naghahain nito** | Isang konektadong MCP server, sa pamamagitan ng iyong MCP connection | Ang operator ng server, sa isang HTTP origin. Maaaring tumuro ang catalog sa mga card sa ibang domain. | Isang konektadong MCP server na nagsisilbing tulay papunta sa upstream system, gaya ng mail o mga insidente |
| **Kailan mo ito binabasa** | Pagkatapos `server/discover` i-advertise ang extension, kapag binubuo ng host ang listahan ng mga skill nito o pumili ng skill ang modelo o user | Bago ka kumonekta sa isang remote HTTP server, halimbawa, para i-configure ang koneksyon | Pagkatapos `server/discover` i-advertise ang extension, kapag nag-subscribe ka at sa tuwing may dumarating na event |
| **Ano ang hindi nito pinatutunayan** | Na ligtas ang skill o isinulat ito ng taong inaakala mo. Pinatutunayan ng mga digest na tumutugma ang file sa entry, hindi na mapagkakatiwalaan ang alinman sa mga ito. Walang pahiwatig ng may-akda o pag-endorso ang pangalan ng skill. | Na may awtoridad ito. HINDI DAPAT ituring ng mga client na awtoritatibo ang nilalaman ng card para sa mga desisyon sa seguridad o access control. Maaaring mag-iba ang suporta sa extension sa bawat user. Walang nakalistang tool sa card. | Na totoo o ligtas ang payload. Hindi pinagkakatiwalaan ang mga payload, gaya ng mga resulta ng tool. Hindi kailanman nagbibigay ng pahintulot sa agent na kumilos ang pagtanggap ng event. |
| **Hindi ito katulad ng** | Mga skill ng vendor, gaya ng [mga skill sa Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), na ikaw ang gumagawa at nagtatakda ng bersyon sa loob ng produktong iyon. Mga skill sa lokal na filesystem, na HINDI DAPAT pahintulutan ng mga host na gayahin ng skill na inihahatid sa MCP. Isang tool, na tumatakbo sa server sa halip na magbigay ng tagubilin sa modelo. | Isang registry `server.json`, kung saan isinusumite ng publisher ang isang entry sa MCP Registry sa ilalim ng namespace na napatotohanan. `server/discover`, na live at para sa bawat koneksyon. Isang catalog ng mga tool na pinapayagan kang tawagin bilang user. | `notifications/tools/list_changed` at iba pang bahagi ng pamilya ng `list_changed` , na nagsasaad lamang na may nagbago sa isang listahan at walang dalang argumento, payload, o cursor. `notifications/resources/updated`. Mga Task, na sumusubaybay sa operasyong sinimulan mismo ng client. |
| **Suporta sa `mcp==2.3.0`** | Wala | Wala. Kinukuha at bine-validate ng lab na ito ang mga card gamit ang sarili nitong code. | Wala |
| **Sa lab na ito** | Inihahambing dito, hindi pinapatakbo | Ang [elektibong Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Inihahambing dito, hindi pinapatakbo |

Para makita nang magkatabi ang registry listing, Server Card, `server/discover`, at `tools/list`
side-by-side, tingnan ang
[Apat na paraan para malaman ang tungkol sa isang server](README.md#four-ways-to-learn-about-a-server).

## Pagtuklas ng Skills na nakatali sa origin

Ang pagkakakilanlan ng skill ay binubuo ng pares ng label na itinalaga ng host sa server na naghain
nito at ng URI ng skill. Maaaring parehong maghain ang dalawang server ng
`skill://refunds/SKILL.md`, at magkaibang-magkaibang skill ang mga ito.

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

1. Idinedeklara ng server ang `resources` at `io.modelcontextprotocol/skills` sa
   `server/discover`. Tinatawag ng mga client ang `skills/list` at `skills/get` lamang kapag
   nakita nila ang deklarasyong iyon.
2. `skills/list` ibinabalik nito ang frontmatter ng bawat skill at ang kumpletong manifest ng
   mga file nito kasama ang mga SHA-256 digest at laki ng mga ito. Kapag URI lang ang hawak ng host,
   `skills/get` ibinabalik nito ang entry na iyon. Ibinabalik ang `-32602`.
3. kapag nagbasa ang host ng nakalistang file, DAPAT nitong beripikahin ang laki at digest, at
   HINDI DAPAT nitong gamitin ang nilalamang hindi tumutugma. DAPAT din nitong ihambing ang
   `SKILL.md` frontmatter sa entry.
4. DAPAT lagyan ng mga host ng tag na tumutukoy sa pinagmulan nitong server ang nilalaman ng skill sa puntong
   pumapasok ito sa konteksto ng modelo, at DAPAT nilang tukuyin ang mga server gamit ang label na itinalaga ng host,
   hindi gamit ang `serverInfo.name`.
5. Kung nagtatabi ang host ng pag-apruba, DAPAT itong itali sa bawat `uri` at
   `digest` sa entry. Kapag nag-iba ang mga ito, babawiin ang pag-apruba, at
   DAPAT magtanong muli ang host bago mag-load o magpatakbo.

Hindi nangangahulugan ng pahintulot ang pagtuklas. DAPAT ituring ng mga host na hindi pinagkakatiwalaang input ang nilalaman ng skill
at HINDI DAPAT ituring itong mas mataas ang awtoridad kaysa sa ibang konteksto. Ang pagpapatupad ng code sa panig ng host
at ang field na `allowed-tools` ay nangangailangan ng tahasang pag-apruba para sa bawat skill. Pinahihintulutan ng
spec na hadlangan ng mga host ang pag-load hangga't walang pag-apruba; ginagawa ito ng lab na ito,
at nagtatanong muli tuwing nagbabago ang manifest.

Sinusubok ng [elektibong Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ang bawat may bilang na hakbang batay sa mga nakaimbak na snapshot sa
`SkillsElectiveTests` sa
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Walang live na `skills/list` server sa lab na ito.

## Pagkuha ng pampublikong Server Card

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

1. Dapat subukan ng mga client na nagsasagawa ng pagtuklas sa antas ng domain ang
   `/.well-known/ai-catalog.json`.
2. May `identifier`ang isang entry ng Server Card: `type` isang
   `application/mcp-server-card+json`ng `url` , at eksaktong isa sa `data`.
3. Dapat ipadala ng client ang `Accept: application/mcp-server-card+json` kapag
   natanggap nito ang card. MAAARING ilagay ng server ang card nito sa
   `<streamable-http-url>/server-card`.
4. Dapat HTTPS ang gamitin ng mga naka-host na card sa production. Para lamang sa lokal na development ang HTTP,
   kaya nananatili ang elektibong bahagi sa `127.0.0.1`.
5. Dapat beripikahin ng mga client ang mga pahayag ng card batay sa live na koneksyon at
   mas piliin ang mga value sa runtime kapag hindi magkatugma ang mga ito. HINDI DAPAT ituring ng mga client na awtoritatibo ang
   nilalaman ng card para sa mga desisyon sa seguridad o access control.

Hindi nangangahulugan ng pahintulot ang pagtuklas. Pampublikong paglalarawan ang card na ibinibigay nang maaga. Hindi
nito inililista ang mga tool, hindi ito para sa bawat user, at pinagkakasunduan ang suporta sa extension
sa `server/discover`.

## Paghahatid ng mga upstream Event

Ipinapakita ng pagkakasunod-sunod na ito ang paghahatid sa pamamagitan ng poll. Pareho ang
hugis ng occurrence sa push at webhook.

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

1. HINDI DAPAT magpadala ang client ng mga request na `events/*` sa server na hindi pa
   nag-a-advertise ng extension.
2. `events/list` naglalarawan sa bawat uri ng event. Nag-subscribe ang client gamit ang pangalan
   at mga argumento, at nangangahulugan ang `null` cursor na "magsimula mula ngayon".
3. Bawat occurrence ay `{eventId, name, timestamp, data, cursor}`. Itinatabi ng client
   ang cursor at nagpapatuloy mula roon.
4. `truncated: true` nangangahulugang maaaring may mga event na nalaktawan. DAPAT ituring ng mga client
   ito bilang puwang at itabi ang bagong cursor.
5. DAPAT ituring nang may kaparehong pag-iingat sa mga resulta ng tool ang mga payload, at
   DAPAT linisin o i-sandbox ng mga client ang mga ito bago makarating sa isang modelo.

Hindi nangangahulugan ng pahintulot ang pagtuklas. Hindi nagbibigay ng pahintulot sa agent na
kumilos ang pagtanggap ng event. Dumaraan sa karaniwang awtorisasyon ng MCP ang mga kasunod na tawag nito sa tool, at sa
isang host na gaya ng lab na ito, dumaraan din ang mga ito sa parehong hakbang ng pag-apruba sa tool.

> [!NOTE]
> Beta at elektibo ang tatlong daloy na ito. Hindi mo kailangan ang mga ito para matapos ang
> lab. Tingnan ang [pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview)
> para sa kasalukuyang yugto bago ka bumuo batay sa alinman sa mga ito.

## Pinagmulan ng impormasyon

Mga yugto at petsa ng yugto:

- [Pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview),
  pinagmulan ng bawat label ng yugto at paglalarawan ng Beta. Itinatala sa history nito ang mga label:
  `modelcontextprotocol/modelcontextprotocol` nakasaad ang mga petsa:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills at Server
  Cards) at `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Ilipat ang Skills specification sa specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Idagdag ang Events extension specification bilang Beta", 2026-11-19.
- Mula sa GitHub ang mga petsa ng SEP pull request:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  at [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Mga daloy at panuntunan:

- Skills:
  [pangkalahatang-ideya](https://modelcontextprotocol.io/extensions/skills/overview) at
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (pakikipagnegosasyon sa capability L35-67, mga URI ng skill L196-205, integridad L476-512,
  mga konsiderasyon sa seguridad L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) at
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, mga entry ng catalog L33-43, daloy ng client L102-126,
  pagkakapare-pareho L146-179, lokasyon ng naka-host na card L181-200, seguridad ng transportasyon
  L287-290).
- Events:
  [pangkalahatang-ideya](https://modelcontextprotocol.io/extensions/events/overview) at
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (panimula L11-17, fallback L78, poll cursor L281, mga puwang L689,
  mga payload na hindi pinagkakatiwalaan L823-831, awtorisasyon L837-843).
- Mga skill ng vendor:
  [Paggamit ng mga skill sa Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  HINDI BERIPIKADO kung kayang gamitin ng feature na iyon ang mga skill na inihahatid sa MCP.
- Suporta ng SDK: walang nahanap na tugma sa paghahanap sa naka-install na `mcp==2.3.0` package para sa mga pangalan ng method
  at mga identifier ng extension na nakalista sa itaas.

Bumalik sa [lab](README.md) o sa [Mga kontribusyon ng komunidad](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->