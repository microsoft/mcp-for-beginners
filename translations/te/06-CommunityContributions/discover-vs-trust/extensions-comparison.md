# Skills, Server Cards, మరియు Events‌ను పోల్చడం

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, మరియు Events అధికారిక MCP పొడిగింపులు. ఈ మూడూ
లో **బీటా**: "నిజ జీవిత వినియోగాన్ని స్వాగతిస్తున్నాం. బ్రేకింగ్ మార్పులు డాక్యుమెంట్ చేయబడతాయి.” వీటిలో ప్రతి
దానికాని దానిగా పొరబడటం సులభం; వీటిలో ఏదీ ఏదైనా చేయడానికి అనుమతి
కాదు. ఈ పేజీ ప్రతి ఒక్కటి దేనికి ప్రమాణాలు నిర్దేశిస్తుందో, దాని ప్రవాహం
ఎలా పనిచేస్తుందో, అది దేనికి హామీ ఇవ్వదో వివరిస్తుంది.

ఒక హోటల్‌ను ఊహించండి. Skill అనేది రిసెప్షన్ మీకు ఇచ్చే, దాన్ని ఇచ్చిన డెస్క్ ముద్ర వేసిన
ముద్రిత విధానం. Server Card అనేది బయట ఉన్న బోర్డు. పార్సెల్ వచ్చినప్పుడు మీ గదికి
ఫోన్ చేసే రిసెప్షన్ డెస్క్‌నే Event. దాన్ని అనుసరించే ముందు విధానాన్ని
చదువుతారు; డెస్క్ వద్ద ఉన్న వ్యక్తితో బోర్డును సరిపోల్చి చూస్తారు; అయినా పార్సెల్ కోసం
కిందికి వెళ్లాలా వద్దా అని మీరే నిర్ణయించుకుంటారు.

పొడిగింపులు డిఫాల్ట్‌గా నిలిపివేయబడి ఉంటాయి. సర్వర్ ఒక పొడిగింపును ప్రకటిస్తుంది
`server/discover`లో; క్లయింట్ దాన్ని ఎంపిక చేసుకుని, ఆ ప్రకటనను చూసిన తర్వాతే ఉపయోగిస్తుంది.
ఈ ల్యాబ్ నిర్దిష్టంగా ఉపయోగిస్తున్న Python SDK, `mcp==2.3.0`లో, అంతర్నిర్మిత
మద్దతు ఈ మూడింటిలో దేనికీ లేదు: దాని సోర్స్‌ను శోధిస్తే `skills/list`,
`skills/get`, `events/list`, `events/poll`లేదా `server-card`కనిపించవు. అందుకే
ఈ పేజీలో అమలు చేయగల ఏకైక భాగం Server Card ఐచ్ఛిక అంశం; దాన్ని ల్యాబ్
చేతితో అమలు చేస్తుంది.

## ఒక్క చూపులో

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **పొడిగింపు** | `io.modelcontextprotocol/skills` | MCP Server Card, మీడియా రకం `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **దశ** | బీటా, గమ్య దశ ఇంకా ప్రకటించలేదు | బీటా, గమ్య దశ ఇంకా ప్రకటించలేదు | బీటా, గమ్య దశ ఇంకా ప్రకటించలేదు |
| **పొడిగింపుల అవలోకనంలో బీటా లేబుల్ ఉన్నప్పటి నుంచి** | 2026-10-29 (స్పెసిఫికేషన్ కూడా ఆ దశకు మారిన `specification/beta/` రోజు) | 2026-10-29 | 2026-11-20 (స్పెసిఫికేషన్ 2026-11-19న బీటా దశలో చేర్చబడింది) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), తుది. ప్రారంభం 2026-04-23, విలీనం 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), తుది. ప్రారంభం 2026-01-21, విలీనం 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), తుది. ప్రారంభం 2026-10-05, విలీనం 2026-11-19. |
| **ఇది దేనికి ప్రమాణాలు నిర్దేశిస్తుంది** | MCP ద్వారా Agent Skills‌ను అందించడం: `skills/list`, `skills/get`, ఐచ్ఛిక `resources/directory/read`, అలాగే frontmatter మరియు ఫైల్ డైజెస్ట్‌ల మానిఫెస్ట్ ఉన్న skill ఎంట్రీ. ఫైళ్లను `resources/read`. | మీరు కనెక్ట్ అయ్యే ముందు ఒక సర్వర్ గుర్తింపు, కనెక్షన్ వివరాలను వివరించే JSON పత్రం; ఇది ఇక్కడి AI Catalog ద్వారా కనుగొనబడుతుంది `/.well-known/ai-catalog.json` | ఆర్గ్యుమెంట్లతో అప్‌స్ట్రీమ్ ఈవెంట్‌లకు సబ్‌స్క్రైబ్ కావడం: `events/list`, ఆపై పోలింగ్ (`events/poll`), పుష్ (`events/stream`)లేదా వెబ్‌హుక్ (`events/subscribe`) పునఃప్రారంభించగల కర్సర్‌తో డెలివరీ |
| **దీన్ని ఎవరు అందిస్తారు** | మీ MCP కనెక్షన్ ద్వారా కనెక్ట్ అయిన MCP సర్వర్ | HTTP మూలం వద్ద ఉన్న సర్వర్ ఆపరేటర్. కేటలాగ్ ఇతర డొమైన్‌లలోని కార్డ్‌లకు దారి చూపవచ్చు. | మెయిల్ లేదా ఇన్సిడెంట్‌ల వంటి అప్‌స్ట్రీమ్ వ్యవస్థను అనుసంధానించే, కనెక్ట్ అయిన MCP సర్వర్ |
| **మీరు దీన్ని ఎప్పుడు చదువుతారు** | తర్వాత `server/discover` పొడిగింపును ప్రకటిస్తుంది; హోస్ట్ తన skill జాబితాను రూపొందించినప్పుడు లేదా మోడల్ లేదా వినియోగదారు skill‌ను ఎంచుకున్నప్పుడు | ఉదాహరణకు కనెక్షన్‌ను కాన్ఫిగర్ చేయడానికి, రిమోట్ HTTP సర్వర్‌కు కనెక్ట్ కావడానికి ముందు | తర్వాత `server/discover` పొడిగింపును ప్రకటిస్తుంది; మీరు సబ్‌స్క్రైబ్ అయినప్పుడు, ప్రతి ఈవెంట్ వచ్చినప్పుడు |
| **ఇది దేనికి హామీ ఇవ్వదు** | ఆ skill సురక్షితమైనదని లేదా మీరు అనుకున్న వ్యక్తే దాన్ని రాశారని హామీ ఇవ్వదు. ఫైల్ ఎంట్రీతో సరిపోతుందని డైజెస్ట్‌లు నిరూపిస్తాయి; కానీ వాటిలో ఏదీ నమ్మదగినదని కాదు. skill పేరు రచయితను లేదా ఆమోదాన్ని సూచించదు. | అధికారికమైన దేనినీ కాదు. భద్రత లేదా యాక్సెస్ నియంత్రణ నిర్ణయాల కోసం క్లయింట్లు కార్డ్‌లోని విషయాలను అధికారికమైనవిగా పరిగణించకూడదు. ప్రతి వినియోగదారునికి పొడిగింపు మద్దతు మారవచ్చు. కార్డ్‌లో టూల్స్ జాబితా ఉండదు. | పేలోడ్ నిజమైనదో సురక్షితమైనదో కాదు. టూల్ ఫలితాల్లాగే పేలోడ్‌లు నమ్మదగనివి. ఈవెంట్ అందుకోవడం వల్ల ఏజెంట్ చర్య తీసుకోవడానికి ఎప్పుడూ అనుమతి లభించదు. |
| **దీనితో ఒకటి కాదు** | ఇలాంటి విక్రేత-నిర్దిష్ట నైపుణ్యాలు, [Microsoft Foundry ఏజెంట్లలోని నైపుణ్యాలు (ప్రివ్యూ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), వీటిని మీరు ఆ ఉత్పత్తిలోనే రచించి, వెర్షన్ చేస్తారు. స్థానిక ఫైల్‌సిస్టమ్ నైపుణ్యాలను MCP ద్వారా అందించిన నైపుణ్యం అనుకరించకుండా హోస్ట్‌లు తప్పనిసరిగా నిరోధించాలి. మోడల్‌కు సూచనలు ఇచ్చే నైపుణ్యానికి భిన్నంగా, టూల్ సర్వర్‌పై నడుస్తుంది. | రిజిస్ట్రీ `server.json`, ఇక్కడ ప్రచురణకర్త ధృవీకరించిన నేమ్‌స్పేస్ కింద MCP Registryలో సమర్పిస్తారు. `server/discover`, ఇది ప్రత్యక్షంగా, ప్రతి కనెక్షన్‌కు వర్తిస్తుంది. మీరు పిలవడానికి అనుమతించిన టూల్స్‌కు సంబంధించిన ప్రతి వినియోగదారుని కేటలాగ్. | `notifications/tools/list_changed` మరియు మిగతా `list_changed` కుటుంబం; ఇవి జాబితా మారిందని మాత్రమే చెబుతాయి, ఆర్గ్యుమెంట్‌లు, పేలోడ్ లేదా కర్సర్‌ను అందించవు. `notifications/resources/updated`. క్లయింట్ స్వయంగా ప్రారంభించిన కార్యకలాపాన్ని ట్రాక్ చేసే Tasks. |
| **ఈ ల్యాబ్‌లో మద్దతు `mcp==2.3.0`** | ఏదీ లేదు | ఏదీ లేదు. ఈ ల్యాబ్ తన స్వంత కోడ్‌తో కార్డ్‌లను తెచ్చి ధృవీకరిస్తుంది. | ఏదీ లేదు |
| **ఈ ల్యాబ్‌లో** | ఇక్కడ పోల్చాం; అమలు చేయలేదు | ఇక్కడి [బీటா ఐచ్ఛిక అంశం](README.md#elective-check-a-server-card-against-serverdiscover) | ఇక్కడ పోల్చాం; అమలు చేయలేదు |

రిజిస్ట్రీ జాబితా, Server Card, `server/discover`మరియు `tools/list`
వాటిని పక్కపక్కన చూడటానికి, చూడండి
[సర్వర్ గురించి తెలుసుకునే నాలుగు మార్గాలు](README.md#four-ways-to-learn-about-a-server).

## మూలానికి కట్టుబడిన Skills కనుగొనడం

ఒక skill గుర్తింపు అనేది, దాన్ని అందించిన సర్వర్‌కు హోస్ట్ ఇచ్చిన లేబుల్
మరియు దాని URI జత. రెండు సర్వర్‌లు కూడా
`skill://refunds/SKILL.md`అందించవచ్చు; అవి పరస్పరం సంబంధం లేని రెండు నైపుణ్యాలు.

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
   `server/discover`అని క్లయింట్లు పిలుస్తాయి `skills/list` మరియు `skills/get` వాటిని ఆ ప్రకటనను
   చూసిన తర్వాత మాత్రమే.
2. `skills/list` ప్రతి skill యొక్క frontmatterతో పాటు, SHA-256 డైజెస్ట్‌లు మరియు పరిమాణాలు ఉన్న దాని ఫైళ్ల పూర్తి మానిఫెస్ట్‌ను అందిస్తుంది. హోస్ట్ వద్ద URI మాత్రమే ఉన్నప్పుడు,
   ఆ ఒక్క ఎంట్రీని అందిస్తుంది. తెలియని URIకి
   `skills/get` అని ప్రతిస్పందిస్తుంది. `-32602`.
3. హోస్ట్ జాబితాలో ఉన్న ఫైల్‌ను చదివినప్పుడు, దాని పరిమాణం మరియు డైజెస్ట్‌ను తప్పనిసరిగా ధృవీకరించాలి; సరిపోలని కంటెంట్‌ను
   తప్పనిసరిగా ఉపయోగించకూడదు. అలాగే
   `SKILL.md` ఎంట్రీలోని frontmatterతో సరిపోల్చాలి.
4. skill కంటెంట్ మోడల్ సందర్భంలోకి ప్రవేశించే సమయంలోనే, దాని మూల సర్వర్‌ను హోస్ట్‌లు తప్పనిసరిగా ట్యాగ్ చేయాలి. సర్వర్‌లను హోస్ట్ కేటాయించిన లేబుల్‌తో
   గుర్తించాలి;
   ద్వారా కాదు. `serverInfo.name`.
5. హోస్ట్ ఆమోదాన్ని నిల్వ చేస్తే, ఎంట్రీలోని ప్రతి `uri` మరియు
   `digest` కు దాన్ని తప్పనిసరిగా కట్టిపెట్టాలి. సమితి మారితే ఆమోదం రద్దవుతుంది; కంటెంట్‌ను లోడ్ చేయడానికి లేదా అమలు చేయడానికి ముందు
   హోస్ట్ మళ్లీ అడగాలి.

కనుగొనడం అనేది అనుమతి కాదు. హోస్ట్‌లు skill కంటెంట్‌ను నమ్మదగని ఇన్‌పుట్‌గా పరిగణించాలి
మరియు ఇతర సందర్భాల కంటే అధిక అధికారమున్నదిగా పరిగణించకూడదు. హోస్ట్ వైపు కోడ్
అమలు చేయడానికి, అలాగే `allowed-tools` ఫీల్డ్‌కు ప్రతి skill‌కు స్పష్టమైన ఆమోదం అవసరం. ఈ
స్పెసిఫికేషన్ ప్రకారం హోస్ట్‌లు ఆమోదం వచ్చే వరకు లోడ్ చేయడాన్ని నిరోధించవచ్చు; ఈ ల్యాబ్‌లో మేము అలా
చేస్తాం; మానిఫెస్ట్ మారినప్పుడల్లా మళ్లీ అడుగుతాం.

ఈ [Skills ఐచ్ఛిక అంశం](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
రికార్డ్ చేసిన స్నాప్‌షాట్‌లతో ప్రతి సంఖ్యా దశను పరీక్షిస్తుంది
`SkillsElectiveTests` లో
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ఈ ల్యాబ్‌లో ప్రత్యక్ష `skills/list` సర్వర్ లేదు.

## పబ్లిక్ Server Card‌ను పొందడం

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

1. డొమైన్ స్థాయిలో కనుగొనే క్లయింట్లు తప్పనిసరిగా ప్రయత్నించాలి
   `/.well-known/ai-catalog.json`.
2. Server Card ఎంట్రీలో ఒక `identifier`ఉంటుంది, ఒక `type` ఉంటుంది
   `application/mcp-server-card+json`మరియు కింది వాటిలో ఖచ్చితంగా ఒకటి ఉంటుంది: `url` లేదా `data`.
3. క్లయింట్ తప్పనిసరిగా పంపాలి `Accept: application/mcp-server-card+json` కార్డ్ అందుకున్నప్పుడు.
   సర్వర్ తన కార్డ్‌ను ఇక్కడ హోస్ట్ చేయవచ్చు:
   `<streamable-http-url>/server-card`.
4. హోస్ట్ చేసిన కార్డ్‌లు ఉత్పత్తి వాతావరణంలో తప్పనిసరిగా HTTPS ఉపయోగించాలి. స్థానిక అభివృద్ధి కోసం మాత్రమే HTTP అనుమతించబడుతుంది; అందుకే ఈ ఐచ్ఛిక అంశం
   లోనే ఉంటుంది. `127.0.0.1`.
5. క్లయింట్లు కార్డ్‌లోని ప్రకటనలను ప్రత్యక్ష కనెక్షన్‌తో తప్పనిసరిగా ధృవీకరించాలి; అవి విభేదించినప్పుడు రన్‌టైమ్ విలువలకు
   ప్రాధాన్యం ఇవ్వాలి. భద్రత లేదా యాక్సెస్ నియంత్రణ నిర్ణయాల కోసం కార్డ్‌లోని విషయాలను
   అధికారికమైనవిగా పరిగణించకూడదు.

కనుగొనడం అనేది అనుమతి కాదు. కార్డ్ అనేది ముందస్తుగా అందించే పబ్లిక్ వివరణ మాత్రమే.
అది టూల్స్‌ను జాబితా చేయదు, ప్రతి వినియోగదారునికి ప్రత్యేకమైనది కాదు; పొడిగింపు మద్దతు
లో చర్చించి నిర్ణయించబడుతుంది. `server/discover`.

## అప్‌స్ట్రీమ్ Events డెలివరీ

ఈ క్రమం పోలింగ్ ద్వారా డెలివరీని చూపిస్తుంది. పుష్ మరియు వెబ్‌హుక్ కూడా అదే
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

1. క్లయింట్ తప్పనిసరిగా పంపకూడదు `events/*` పొడిగింపును ప్రకటించని సర్వర్‌కు అభ్యర్థనలు.
   ప్రతి ఈవెంట్ రకాన్ని వివరిస్తుంది. క్లయింట్ ఒక పేరుతో సబ్‌స్క్రైబ్ అవుతుంది
2. `events/list` మరియు ఆర్గ్యుమెంట్‌లతో; ఒక
   కర్సర్ అంటే “ఇప్పటి నుంచి ప్రారంభించు”. `null` ప్రతి ఈవెంట్ సంభవం ఇలా ఉంటుంది:
3. . క్లయింట్ `{eventId, name, timestamp, data, cursor}`కర్సర్‌ను నిల్వ చేసి, దాని నుంచి మళ్లీ ప్రారంభిస్తుంది.
   అంటే కొన్ని ఈవెంట్‌లు తప్పిపోయి ఉండవచ్చు. క్లయింట్లు
4. `truncated: true` దాన్ని అంతరంగా పరిగణించి, కొత్త కర్సర్‌ను నిల్వ చేయాలి.
   పేలోడ్‌లను టూల్ ఫలితాల పట్ల చూపే జాగ్రత్తతోనే తప్పనిసరిగా పరిగణించాలి; మోడల్‌కు చేరే ముందు క్లయింట్లు
5. వాటిని శుభ్రపరచాలి లేదా సాండ్‌బాక్స్‌లో ఉంచాలి.
   కనుగొనడం అనేది అనుమతి కాదు. ఈవెంట్ అందుకోవడం వల్ల ఏజెంట్‌కు చర్య తీసుకునే అధికారం

రాదు. దాని తదుపరి టూల్ కాల్‌లు సాధారణ MCP అనుమతి విధానాన్ని అనుసరిస్తాయి;
ఈ ల్యాబ్‌లాంటి హోస్ట్‌లో, అదే టూల్ ఆమోద ద్వారం ద్వారా వెళ్తాయి.
ఈ మూడు ప్రవాహాలు బీటా దశలోని ఐచ్ఛిక అంశాలు. ల్యాబ్ పూర్తి చేయడానికి

> [!NOTE]
> వాటి అవసరం లేదు. ప్రస్తుత దశను తెలుసుకోవడానికి
> ను చూడండి [పొడిగింపుల అవలోకనం](https://modelcontextprotocol.io/extensions/overview)
> వాటిలో దేనిపైనైనా ఆధారపడి నిర్మించే ముందు.

## మూలాధార వివరాలు

దశలు మరియు దశ తేదీలు:

- [పొడిగింపుల అవలోకనం](https://modelcontextprotocol.io/extensions/overview),
  ప్రతి దశ లేబుల్‌కు, బీటా వివరణకు మూలం. దాని చరిత్రలో
  `modelcontextprotocol/modelcontextprotocol` ఈ లేబుళ్ల తేదీలు ఉన్నాయి:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills మరియు Server
  Cards) మరియు `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills స్పెసిఫికేషన్‌ను specification/beta/ (కు మార్చండి” (SEP-3392))",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events పొడిగింపు స్పెసిఫికేషన్‌ను బీటా దశలో చేర్చండి”, 2026-11-19.
- SEP పుల్ రిక్వెస్ట్ తేదీలు GitHub నుంచి తీసుకున్నవి:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  మరియు [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

ప్రవాహాలు, నియమాలు:

- Skills:
  [అవలోకనం](https://modelcontextprotocol.io/extensions/skills/overview) మరియు
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (సామర్థ్య చర్చ L35-67, skill URIలు L196-205, సమగ్రత L476-512,
  భద్రతా పరిగణనలు L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) మరియు
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, కేటలాగ్ ఎంట్రీలు L33-43, క్లయింట్ ప్రవాహం L102-126,
  స్థిరత్వం L146-179, హోస్ట్ చేసిన స్థానం L181-200, ట్రాన్స్‌పోర్ట్ భద్రత
  L287-290).
- Events:
  [అవలోకనం](https://modelcontextprotocol.io/extensions/events/overview) మరియు
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (పరిచయం L11-17, ప్రత్యామ్నాయ విధానం L78, పోలింగ్ కర్సర్ L281, ఖాళీలు L689,
  నమ్మదగని పేలోడ్‌లు L823-831, అనుమతి L837-843).
- విక్రేత నైపుణ్యాలు:
  [Microsoft Foundry ఏజెంట్లతో నైపుణ్యాలను ఉపయోగించండి (ప్రివ్యూ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ఆ ఫీచర్ MCP ద్వారా అందించిన నైపుణ్యాలను ఉపయోగించగలదా అనేది ధృవీకరించబడలేదు.
- SDK మద్దతు: ఇన్‌స్టాల్ చేసిన `mcp==2.3.0` ప్యాకేజీలో పై పద్ధతి
  పేర్లు, పొడిగింపు గుర్తింపుల కోసం చేసిన శోధనలో సరిపోలికలు ఏవీ లభించలేదు.

తిరిగి వెళ్లండి: [ల్యాబ్‌కు](README.md) లేదా [కమ్యూనిటీ సహకారాలకు](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->