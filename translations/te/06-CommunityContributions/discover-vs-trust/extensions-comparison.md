# Skills, Server Cards మరియు Events పోలిక

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards మరియు Events అధికారిక MCP పొడిగింపులు. ఈ మూడూ
లో **బీటా**: "వాస్తవ వినియోగాన్ని స్వాగతిస్తున్నాం. వెనుకబడిన అనుకూలతను దెబ్బతీసే మార్పులు నమోదు చేయబడతాయి." వీటిలో ప్రతి ఒక్కదానిని
అది కాని దానిగా పొరబడటం సులభం; వాటిలో ఏదీ ఏదైనా చేయడానికి అనుమతి కాదు.
ఈ పేజీ ప్రతి ఒక్కటి ఏమి ప్రమాణీకరిస్తుంది, దాని విధానం
ఎలా పనిచేస్తుంది, అది ఏమి నిరూపించదో వివరిస్తుంది.

ఒక హోటల్‌ను ఊహించుకోండి. ముందు డెస్క్ మీకు అందించే ముద్రిత విధానం Skill;
దాన్ని ఇచ్చిన డెస్క్ ముద్ర కూడా దానిపై ఉంటుంది. Server Card ముందున్న
సైన్‌బోర్డు. పార్సెల్ వచ్చినప్పుడు Event ద్వారా డెస్క్ మీ గదికి ఫోన్ చేస్తుంది. మీరు
విధానాన్ని అనుసరించే ముందు చదువుతారు, డెస్క్ వద్ద ఉన్న వ్యక్తితో సైన్‌బోర్డును
సరిపోల్చి చూస్తారు; పార్సెల్ కోసం కిందికి వెళ్లాలా వద్దా అనేది మీరే నిర్ణయిస్తారు.

పొడిగింపులు డిఫాల్ట్‌గా నిలిపివేయబడ్డాయి. సర్వర్ ఒక పొడిగింపును
`server/discover`లో ప్రకటిస్తుంది; క్లయింట్ దానికి అంగీకరించి, ఆ ప్రకటనను చూసిన తర్వాతే దాన్ని ఉపయోగిస్తుంది.
ఈ ల్యాబ్‌లో స్థిరపరిచిన Python SDK, `mcp==2.3.0`లో ఈ మూడింటికీ అంతర్నిర్మిత
మద్దతు లేదు: దాని సోర్స్‌ను వెతికితే `skills/list`,
`skills/get`, `events/list`, `events/poll`లేదా `server-card`ఏవీ కనిపించవు. అందుకే
ఈ పేజీలో నడపగలిగే ఏకైక భాగం Server Card ఐచ్ఛిక అంశం; దాన్ని ల్యాబ్
మాన్యువల్‌గా అమలు చేస్తుంది.

## ఒక చూపులో

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **పొడిగింపు** | `io.modelcontextprotocol/skills` | MCP Server Card, మీడియా రకం `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **దశ** | బీటా, గమ్యదశ ఇంకా ప్రకటించలేదు | బీటా, గమ్యదశ ఇంకా ప్రకటించలేదు | బీటా, గమ్యదశ ఇంకా ప్రకటించలేదు |
| **నుంచి పొడిగింపుల అవలోకనంలో బీటా గుర్తింపు** | 2026-10-29 (స్పెసిఫికేషన్ కూడా ఆ రోజున `specification/beta/` ఆ దశకు మారింది) | 2026-10-29 | 2026-11-20 (స్పెసిఫికేషన్ 2026-11-19న బీటా దశలో చేర్చబడింది) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), తుది. 2026-04-23న ప్రారంభమై, 2026-09-13న విలీనం చేయబడింది. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), తుది. 2026-01-21న ప్రారంభమై, 2026-10-06న విలీనం చేయబడింది. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), తుది. 2026-10-05న ప్రారంభమై, 2026-11-19న విలీనం చేయబడింది. |
| **ఇది ఏమి ప్రమాణీకరిస్తుంది** | MCP ద్వారా Agent Skills అందించడం: `skills/list`, `skills/get`, ఐచ్ఛికంగా `resources/directory/read`, అలాగే frontmatter మరియు ఫైల్ digest‌ల manifest ఉన్న skill ఎంట్రీ. ఫైళ్లను దీనితో చదువుతారు `resources/read`. | ఒక సర్వర్ యొక్క గుర్తింపు, కనెక్ట్ కావడానికి ముందు దాని కనెక్షన్ వివరాలను తెలిపే JSON పత్రం; ఇది ఇక్కడి AI Catalog ద్వారా కనుగొనబడుతుంది `/.well-known/ai-catalog.json` | ఆర్గ్యుమెంట్‌లతో upstream ఈవెంట్‌లకు సబ్‌స్క్రైబ్ చేయడం: `events/list`, ఆపై poll (`events/poll`), push (`events/stream`)లేదా webhook (`events/subscribe`) పునఃప్రారంభించగల cursor‌తో డెలివరీ |
| **దీన్ని ఎవరు అందిస్తారు** | మీ MCP కనెక్షన్ ద్వారా కనెక్ట్ అయిన MCP సర్వర్ | HTTP origin‌లో సర్వర్ ఆపరేటర్. Catalog ఇతర డొమైన్‌లలోని కార్డ్‌లకు దారి చూపవచ్చు. | మెయిల్ లేదా ఇన్సిడెంట్‌ల వంటి upstream వ్యవస్థను అనుసంధానించే కనెక్ట్ అయిన MCP సర్వర్ |
| **మీరు దీన్ని ఎప్పుడు చదువుతారు** | తర్వాత `server/discover` పొడిగింపును ప్రకటించిన తర్వాత, host తన skill జాబితాను రూపొందించినప్పుడు లేదా మోడల్ లేదా వినియోగదారు skill‌ను ఎంచుకున్నప్పుడు | ఉదాహరణకు కనెక్షన్‌ను కాన్ఫిగర్ చేయడానికి, రిమోట్ HTTP సర్వర్‌కు కనెక్ట్ కావడానికి ముందు | తర్వాత `server/discover` పొడిగింపును ప్రకటించిన తర్వాత, మీరు సబ్‌స్క్రైబ్ చేసినప్పుడు, అలాగే ప్రతి ఈవెంట్ వచ్చినప్పుడు |
| **ఇది ఏమి నిరూపించదు** | ఆ skill సురక్షితమైనదని లేదా మీరు అనుకున్న వ్యక్తి రాశారని నిరూపించదు. ఫైల్ ఎంట్రీతో సరిపోతుందని digest‌లు నిరూపిస్తాయి; కానీ వాటిలో ఏదీ నమ్మదగినదని కాదు. Skill పేరు రచయితను లేదా ఆమోదాన్ని సూచించదు. | అధికారికమైనది ఏదీ కాదు. భద్రత లేదా యాక్సెస్-కంట్రోల్ నిర్ణయాల కోసం క్లయింట్లు కార్డ్‌లోని విషయాలను అధికారికమైనవిగా పరిగణించకూడదు. ప్రతి వినియోగదారునికి పొడిగింపు మద్దతు మారవచ్చు. కార్డ్‌లో tools జాబితా ఉండదు. | payload నిజమైనదని లేదా సురక్షితమైనదని కాదు. Tool ఫలితాల్లాగే payload‌లు కూడా నమ్మదగనివి. ఈవెంట్ అందుకోవడం వల్ల agent చర్య తీసుకోవడానికి ఎప్పుడూ అనుమతి లభించదు. |
| **దీనితో ఒకటే కాదు** | ఇలాంటి vendor skills: [Microsoft Foundry agents‌లోని skills (ప్రివ్యూ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ఈ ఉత్పత్తిలో మీరు రచించి, సంస్కరణలుగా నిర్వహించేవి. Local filesystem skills‌ను MCP ద్వారా అందించిన skill అనుకరించకుండా hosts తప్పనిసరిగా నిరోధించాలి. Tool అనేది సర్వర్‌పై నడుస్తుంది; మోడల్‌కు సూచనలు ఇవ్వదు. | ఒక registry `server.json`, దీనికి publisher MCP Registryలో ధృవీకరించిన namespace కింద సమర్పణ చేస్తారు. `server/discover`, ఇది ప్రతి కనెక్షన్‌కు అనుగుణంగా ప్రత్యక్షంగా ఉంటుంది. మీరు పిలవడానికి అనుమతించిన tools‌కి సంబంధించిన ప్రతి వినియోగదారుని catalog. | `notifications/tools/list_changed` మరియు మిగిలిన `list_changed` కుటుంబం; ఇవి జాబితా మారిందని మాత్రమే చెబుతాయి, ఆర్గ్యుమెంట్‌లు, payload లేదా cursor‌ను కలిగి ఉండవు. `notifications/resources/updated`. Tasks అనేవి క్లయింట్ స్వయంగా ప్రారంభించిన ఆపరేషన్‌ను ట్రాక్ చేస్తాయి. |
| **లో మద్దతు `mcp==2.3.0`** | ఏదీ లేదు | ఏదీ లేదు. ఈ ల్యాబ్ తన స్వంత కోడ్‌తో కార్డ్‌లను పొందుతుంది, ధృవీకరిస్తుంది. | ఏదీ లేదు |
| **ఈ ల్యాబ్‌లో** | ఇక్కడ పోల్చాం, అమలు చేయలేదు | ఇక్కడ [బీటా ఐచ్ఛిక అంశం](README.md#elective-check-a-server-card-against-serverdiscover) | ఇక్కడ పోల్చాం, అమలు చేయలేదు |

registry జాబితా, Server Card, `server/discover`మరియు `tools/list`
పక్కపక్కన పోలిక కోసం చూడండి
[సర్వర్ గురించి తెలుసుకునే నాలుగు మార్గాలు](README.md#four-ways-to-learn-about-a-server).

## Origin‌కు పరిమితమైన Skills ఆవిష్కరణ

ఒక skill గుర్తింపు అనేది దాన్ని అందించిన సర్వర్‌కు host ఇచ్చిన లేబుల్, దాని URI అనే జత.
రెండు సర్వర్‌లు రెండూ
`skill://refunds/SKILL.md`అందించవచ్చు; అవి పరస్పరం సంబంధం లేని రెండు skills.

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

1. సర్వర్ ప్రకటించేది `resources` మరియు `io.modelcontextprotocol/skills` ను
   `server/discover`ను క్లయింట్లు పిలుస్తాయి `skills/list` మరియు `skills/get` తర్వాత మాత్రమే
   ఆ ప్రకటనను అవి చూసినప్పుడు.
2. `skills/list` ప్రతి skill‌కు సంబంధించిన frontmatter‌ను, దాని ఫైళ్ల పూర్తి manifest‌తో పాటు
   SHA-256 digest‌లు మరియు పరిమాణాలతో అందిస్తుంది. host వద్ద URI మాత్రమే ఉన్నప్పుడు,
   `skills/get` ఆ ఒక్క ఎంట్రీని అందిస్తుంది. తెలియని URI అయితే `-32602`.
3. host జాబితాలోని ఫైల్‌ను చదివినప్పుడు, దాని పరిమాణం మరియు digest‌ను తప్పనిసరిగా ధృవీకరించాలి;
   సరిపోని కంటెంట్‌ను తప్పనిసరిగా ఉపయోగించకూడదు. అలాగే
   `SKILL.md` frontmatter‌ను ఎంట్రీతో సరిపోల్చాలి.
4. మోడల్ సందర్భంలోకి ప్రవేశించే చోట, hosts skill కంటెంట్‌కు దాని మూల సర్వర్‌ను తప్పనిసరిగా ట్యాగ్ చేయాలి;
   మరియు సర్వర్‌లను host కేటాయించిన లేబుల్‌తో తప్పనిసరిగా గుర్తించాలి,
   దీనితో కాదు `serverInfo.name`.
5. ఒక host ఆమోదాన్ని భద్రపరిస్తే, దాన్ని ఎంట్రీలోని ప్రతి `uri` మరియు
   `digest` తో తప్పనిసరిగా అనుసంధానించాలి. సమితి వేరైతే ఆమోదం రద్దవుతుంది;
   మళ్లీ లోడ్ చేయడానికి లేదా అమలు చేయడానికి ముందు host మళ్లీ అడగాలి.

ఆవిష్కరణ అంటే అనుమతి కాదు. Hosts skill కంటెంట్‌ను నమ్మదగని ఇన్‌పుట్‌గా పరిగణించాలి
మరియు ఇతర సందర్భాల కంటే అధిక అధికారమున్నదిగా పరిగణించకూడదు. Host-వైపు కోడ్
అమలు మరియు `allowed-tools` ఫీల్డ్‌కు ప్రతి skill‌కు స్పష్టమైన ఆమోదం అవసరం. ఈ
స్పెసిఫికేషన్ hosts‌కు ఆమోదం వచ్చే వరకు లోడ్ చేయడాన్నే నిలిపివేయడానికి అనుమతిస్తుంది; ఈ ల్యాబ్‌లో
అలా చేయడం, manifest మారినప్పుడల్లా మళ్లీ అడగడం పద్ధతి.

ఈ [Skills ఐచ్ఛిక అంశం](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
రికార్డు చేసిన snapshots‌తో ప్రతి సంఖ్యగల దశను పరీక్షిస్తుంది
`SkillsElectiveTests` లో
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ఈ ల్యాబ్‌లో ప్రత్యక్ష `skills/list` సర్వర్ లేదు.

## పబ్లిక్ Server Card పొందడం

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

1. డొమైన్-స్థాయి ఆవిష్కరణ చేసే క్లయింట్లు తప్పనిసరిగా ప్రయత్నించాలి
   `/.well-known/ai-catalog.json`.
2. Server Card ఎంట్రీలో ఒక `identifier`ఉంటుంది, ఒక `type` కు సంబంధించినది
   `application/mcp-server-card+json`, అలాగే కింది వాటిలో కచ్చితంగా ఒకటి ఉంటుంది: `url` లేదా `data`.
3. క్లయింట్ తప్పనిసరిగా పంపాలి `Accept: application/mcp-server-card+json` కార్డ్‌ను పొందినప్పుడు
   సర్వర్ తన కార్డ్‌ను ఇక్కడ ఉంచవచ్చు
   `<streamable-http-url>/server-card`.
4. హోస్ట్ చేసిన కార్డ్‌లు production‌లో తప్పనిసరిగా HTTPS ఉపయోగించాలి. HTTP స్థానిక అభివృద్ధికి మాత్రమే; అందుకే ఐచ్ఛిక అంశం
   దానిపైనే ఉంటుంది `127.0.0.1`.
5. క్లయింట్లు కార్డ్‌లోని ప్రకటనలను ప్రత్యక్ష కనెక్షన్‌తో సరిపోల్చి ధృవీకరించాలి;
   అవి వేరుగా ఉన్నప్పుడు runtime విలువలకు ప్రాధాన్యం ఇవ్వాలి. భద్రత లేదా యాక్సెస్-కంట్రోల్ నిర్ణయాల కోసం కార్డ్‌లోని
   విషయాలను అధికారికమైనవిగా పరిగణించకూడదు.

ఆవిష్కరణ అంటే అనుమతి కాదు. కార్డ్ అనేది ముందస్తుగా అందుబాటులో ఉండే పబ్లిక్ వివరణ.
అది tools‌ను జాబితా చేయదు, ఒక్కో వినియోగదారునికి ప్రత్యేకం కాదు; పొడిగింపు మద్దతు
లో చర్చించి నిర్ణయించబడుతుంది `server/discover`.

## Upstream Events డెలివరీ

ఈ క్రమం poll డెలివరీని చూపిస్తుంది. Push, webhook కూడా ఇదే
ఈవెంట్ ఆకృతిని అందిస్తాయి.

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

1. క్లయింట్ తప్పనిసరిగా పంపకూడదు `events/*` పొడిగింపును ప్రకటించని సర్వర్‌కు requests
   .
2. `events/list` ప్రతి ఈవెంట్ రకాన్ని వివరిస్తుంది. క్లయింట్ ఒక పేరుతో సబ్‌స్క్రైబ్ చేస్తుంది
   మరియు ఆర్గ్యుమెంట్‌లతో; ఒక `null` cursor అంటే "ఇప్పటి నుంచి ప్రారంభించు".
3. ప్రతి సంఘటన `{eventId, name, timestamp, data, cursor}`. క్లయింట్
   cursor‌ను భద్రపరచి, దాని నుంచే కొనసాగిస్తుంది.
4. `truncated: true` అంటే ఈవెంట్‌లు తప్పిపోయి ఉండవచ్చు. క్లయింట్లు దీన్ని
   లోటుగా పరిగణించి, కొత్త cursor‌ను భద్రపరచాలి.
5. Payload‌లను tool ఫలితాల మాదిరిగానే జాగ్రత్తగా పరిగణించాలి;
   అవి మోడల్‌కు చేరే ముందు క్లయింట్లు శుభ్రపరచాలి లేదా sandbox‌లో ఉంచాలి.

ఆవిష్కరణ అంటే అనుమతి కాదు. ఈవెంట్ అందుకోవడం వల్ల agent‌కు
చర్య తీసుకునే అనుమతి లభించదు. దాని తదుపరి tool కాల్‌లు సాధారణ MCP అనుమతి ప్రక్రియలో సాగుతాయి;
ఈ ల్యాబ్‌లాంటి host‌లో, అదే tool ఆమోద ద్వారం గుండా వెళ్తాయి.

> [!NOTE]
> ఈ మూడు విధానాలు బీటా దశలోని ఐచ్ఛిక అంశాలు. ల్యాబ్‌ను పూర్తి చేయడానికి అవి
> అవసరం లేదు. ఏదైనా వాటిపై ఆధారపడి నిర్మించే ముందు ప్రస్తుత దశ కోసం [పొడిగింపుల అవలోకనం](https://modelcontextprotocol.io/extensions/overview)
> చూడండి.

## మూలాల ఆధారాలు

దశలు మరియు దశల తేదీలు:

- [పొడిగింపుల అవలోకనం](https://modelcontextprotocol.io/extensions/overview),
  ప్రతి దశ లేబుల్‌కు, బీటా వివరణకు మూలం. దాని చరిత్రలోని
  `modelcontextprotocol/modelcontextprotocol` తేదీలు లేబుళ్లను నమోదు చేస్తాయి:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills మరియు Server
  Cards) మరియు `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills స్పెసిఫికేషన్‌ను స్పెసిఫికేషన్/బీటా/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events పొడిగింపు స్పెసిఫికేషన్‌ను బీటా దశలో చేర్చడం", 2026-11-19.
- SEP pull request తేదీలు GitHub నుంచి తీసుకున్నవి:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  మరియు [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

విధానాలు, నియమాలు:

- Skills:
  [అవలోకనం](https://modelcontextprotocol.io/extensions/skills/overview) మరియు
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (సామర్థ్య చర్చ L35-67, skill URIలు L196-205, సమగ్రత L476-512,
  భద్రతా అంశాలు L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) మరియు
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog ఎంట్రీలు L33-43, క్లయింట్ విధానం L102-126,
  స్థిరత్వం L146-179, హోస్ట్ చేసిన స్థానం L181-200, రవాణా భద్రత
  L287-290).
- Events:
  [అవలోకనం](https://modelcontextprotocol.io/extensions/events/overview) మరియు
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (పరిచయం L11-17, fallback L78, poll cursor L281, లోటులు L689,
  నమ్మదగని payload‌లు L823-831, అనుమతి L837-843).
- Vendor skills:
  [Microsoft Foundry agents‌తో skills ఉపయోగించండి (ప్రివ్యూ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ఆ ఫీచర్ MCP ద్వారా అందించిన skills‌ను ఉపయోగించగలదా అనేది ధృవీకరించబడలేదు.
- SDK మద్దతు: ఇన్‌స్టాల్ చేసిన `mcp==2.3.0` ప్యాకేజీలో పై method
  పేర్లు, పొడిగింపు ఐడెంటిఫైయర్‌ల కోసం వెతికితే సరిపోలికలు ఏవీ లభించలేదు.

తిరిగి వెళ్లండి: [ల్యాబ్](README.md) లేదా [సమాజం అందించే సహకారాలు](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->