# Skills, Server Cards आणि Events यांची तुलना

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards आणि Events हे अधिकृत MCP विस्तार आहेत. तिन्ही
मध्ये **बीटा**: "प्रत्यक्ष वापराचे स्वागत आहे. बदल घडवणारे बदल दस्तऐवजीकरण केलेले आहेत." प्रत्येक
यापैकी एखादे नसलेल्या गोष्टीसारखे समजणे सोपे आहे, आणि त्यांपैकी कोणतीही गोष्ट काहीही करण्याची
परवानगी देत नाही. हे पृष्ठ प्रत्येक गोष्ट काय प्रमाणित करते, तिचा प्रवाह
कसा कार्य करतो आणि त्यातून काय सिद्ध होत नाही हे सांगते.

हॉटेलचा विचार करा. Skill म्हणजे छापील कार्यपद्धती, जी स्वागतकक्षावरील कर्मचारी
तुम्हाला देतो आणि ती कोणत्या कक्षातून दिली हे त्यावर शिक्कामोर्तब केलेले असते. Server Card म्हणजे बाहेरचे फलक.
Event म्हणजे पार्सल आल्यावर स्वागतकक्षातून तुमच्या खोलीत फोन येणे. तुम्ही
कार्यपद्धती पाळण्यापूर्वी ती वाचाल, फलकावरील माहिती कर्मचाऱ्याशी पडताळाल,
आणि तरीही पार्सल आणायला खाली जायचे की नाही हे स्वतः ठरवाल.

विस्तार डीफॉल्टनुसार बंद असतात. सर्व्हर विस्ताराची जाहिरात
`server/discover`मध्ये करतो आणि क्लायंट तो स्वीकारल्यानंतर आणि ती
जाहिरात पाहिल्यानंतरच वापरतो. या प्रयोगशाळेने निश्चित केलेल्या Python SDK मध्ये, `mcp==2.3.0`मध्ये, अंगभूत
असा या तिन्हींपैकी कोणत्याही गोष्टीसाठी आधार नाही: त्याच्या स्रोताचा शोध घेतल्यास `skills/list`,
`skills/get`, `events/list`, `events/poll`किंवा `server-card`सापडत नाही. म्हणूनच
या पृष्ठावरील चालवता येणारा एकमेव भाग Server Card चा ऐच्छिक पर्याय आहे, जो प्रयोगशाळा
स्वतः अंमलात आणते.

## थोडक्यात

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **विस्तार** | `io.modelcontextprotocol/skills` | MCP Server Card, मीडिया प्रकार `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **टप्पा** | बीटा, पुढील गंतव्य अद्याप नमूद केलेले नाही | बीटा, पुढील गंतव्य अद्याप नमूद केलेले नाही | बीटा, पुढील गंतव्य अद्याप नमूद केलेले नाही |
| **पासून विस्तारांच्या आढाव्यावर बीटा लेबल** | 2026-10-29 (कारण specification देखील `specification/beta/` त्याच दिवशी त्या टप्प्यावर गेले) | 2026-10-29 | 2026-11-20 (specification 2026-11-19 रोजी बीटा म्हणून जोडले गेले) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), अंतिम. 2026-04-23 रोजी उघडले, 2026-09-13 रोजी विलीन झाले. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), अंतिम. 2026-01-21 रोजी उघडले, 2026-10-06 रोजी विलीन झाले. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), अंतिम. 2026-10-05 रोजी उघडले, 2026-11-19 रोजी विलीन झाले. |
| **ते काय प्रमाणित करते** | MCP द्वारे Agent Skills उपलब्ध करून देणे: `skills/list`, `skills/get`, ऐच्छिक `resources/directory/read`आणि frontmatter तसेच फाइल डाइजेस्टच्या manifest असलेली skill नोंद. फाइल्स वाचण्यासाठी वापरले जाते `resources/read`. | कनेक्ट होण्यापूर्वी एका सर्व्हरची ओळख आणि कनेक्शन तपशील वर्णन करणारा JSON दस्तऐवज, येथे AI Catalog द्वारे शोधता येतो `/.well-known/ai-catalog.json` | युक्तिवादांसह upstream events ची सदस्यता घेणे: `events/list`, त्यानंतर polling (`events/poll`), push (`events/stream`), किंवा webhook (`events/subscribe`) पुन्हा सुरू करता येणाऱ्या cursor सह वितरण |
| **ते कोण उपलब्ध करून देते** | तुमच्या MCP कनेक्शनद्वारे जोडलेला MCP सर्व्हर | HTTP origin वरील सर्व्हर ऑपरेटर. Catalog इतर domain वरील cards कडे निर्देश करू शकतो. | मेल किंवा incidents सारख्या upstream प्रणालीला जोडणारा MCP सर्व्हर |
| **ते केव्हा वाचले जाते** | नंतर `server/discover` विस्ताराची जाहिरात करतो, तेव्हा host आपली skill यादी तयार करतो किंवा model अथवा वापरकर्ता skill निवडतो | दूरस्थ HTTP सर्व्हरशी कनेक्ट होण्यापूर्वी, उदाहरणार्थ कनेक्शन कॉन्फिगर करण्यासाठी | नंतर `server/discover` विस्ताराची जाहिरात करतो, तेव्हा तुम्ही सदस्यता घेता आणि प्रत्येक event आल्यावर |
| **त्यातून काय सिद्ध होत नाही** | skill सुरक्षित आहे किंवा तुम्हाला वाटते त्याच व्यक्तीने लिहिली आहे, हे सिद्ध होत नाही. डाइजेस्टमुळे फाइल नोंदीशी जुळते हे सिद्ध होते; पण यांपैकी कोणतीही गोष्ट विश्वासार्ह आहे हे सिद्ध होत नाही. Skill च्या नावावरून लेखकत्व किंवा समर्थन कळत नाही. | अधिकृत असा काहीही दर्जा नाही. क्लायंटनी card मधील मजकूराला सुरक्षा किंवा प्रवेश-नियंत्रणविषयक निर्णयांसाठी अधिकृत मानू नये. विस्ताराचा आधार प्रत्येक वापरकर्त्यानुसार बदलू शकतो. Card मध्ये कोणतीही साधने सूचीबद्ध नसतात. | payload खरा किंवा सुरक्षित आहे हे सिद्ध होत नाही. Tool चे परिणाम जसे अविश्वसनीय असतात तसेच payloads देखील असतात. Event मिळाल्याने agent ला कृती करण्याची परवानगी कधीच मिळत नाही. |
| **यासारखे नाही** | उदा. Microsoft Foundry agents मधील विक्रेत्याने दिलेली [skills (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), जी तुम्ही त्या उत्पादनात तयार करता आणि आवृत्तीनुसार व्यवस्थापित करता. स्थानिक filesystem skills, ज्यांचे अनुकरण MCP-सेवा दिलेल्या skill ला hosts ने करू देऊ नये. Tool, जो model ला सूचना देण्याऐवजी सर्व्हरवर चालतो. | नोंदणी `server.json`, जिथे प्रकाशक प्रमाणित namespace अंतर्गत MCP Registry मध्ये नोंद सादर करतो. `server/discover`, जी live असते आणि प्रत्येक कनेक्शनसाठी वेगळी असते. तुम्हाला वापरण्याची परवानगी असलेल्या साधनांची प्रत्येक वापरकर्त्यासाठी असलेली सूची. | `notifications/tools/list_changed` आणि उर्वरित `list_changed` कुटुंब, जे फक्त यादी बदलल्याचे सांगते आणि त्यात कोणतेही arguments, payload किंवा cursor नसतो. `notifications/resources/updated`. Tasks, जे क्लायंटने स्वतः सुरू केलेल्या ऑपरेशनचा मागोवा घेतात. |
| **या प्रयोगशाळेतील आधार `mcp==2.3.0`** | काहीही नाही | काहीही नाही. ही प्रयोगशाळा स्वतःच्या कोडने cards मिळवते आणि त्यांची पडताळणी करते. | काहीही नाही |
| **या प्रयोगशाळेत** | येथे तुलना केली आहे, चालवलेले नाही | येथील [बीटा पर्यायी सुविधा](README.md#elective-check-a-server-card-against-serverdiscover) | येथे तुलना केली आहे, चालवलेले नाही |

Registry listing, Server Card, `server/discover`, आणि `tools/list`
यांची बाजूबाजूने तुलना पाहण्यासाठी, पहा
[सर्व्हरबद्दल जाणून घेण्याचे चार मार्ग](README.md#four-ways-to-learn-about-a-server).

## Origin शी बांधलेला Skills शोध

एखाद्या skill ची ओळख म्हणजे ती पुरवणाऱ्या सर्व्हरसाठी host ने दिलेले नाव
आणि त्या skill चा URI. दोन सर्व्हर दोघेही
`skill://refunds/SKILL.md`पुरवू शकतात, आणि त्या एकमेकांशी असंबंधित दोन skills असतात.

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

1. सर्व्हर घोषित करतो `resources` आणि `io.modelcontextprotocol/skills` मध्ये
   `server/discover`क्लायंट्स कॉल करतात `skills/list` आणि `skills/get` फक्त त्यानंतरच
   त्यांना ती घोषणा दिसते.
2. `skills/list` प्रत्येक skill चे frontmatter आणि त्याच्या फाइल्सचा संपूर्ण manifest, SHA-256 डाइजेस्ट आणि आकारांसह, परत करते. Host कडे फक्त URI असल्यास,
   ती एक नोंद परत करते. अज्ञात URI असल्यास
   `skills/get` परत करते `-32602`.
3. Host ने सूचीतील फाइल वाचताना आकार आणि डाइजेस्टची पडताळणी केलीच पाहिजे, आणि
   जुळत नसलेला मजकूर वापरू नये. त्याने
   `SKILL.md` frontmatter ची नोंदीशी तुलना देखील केलीच पाहिजे.
4. मॉडेलच्या संदर्भात skill चा मजकूर समाविष्ट होतो त्या ठिकाणी hosts ने तो त्याच्या मूळ सर्व्हरच्या नावाने चिन्हांकित केलाच पाहिजे, आणि सर्व्हरची ओळख
   host ने दिलेल्या नावाने निश्चित केलीच पाहिजे,
   द्वारे नाही `serverInfo.name`.
5. Host ने मंजुरी जतन केली, तर ती प्रत्येक `uri` आणि
   `digest` नोंदीतील गोष्टींशी जोडलीच पाहिजे. संच वेगळा असल्यास मंजुरी रद्द होते, आणि
   लोड करण्यापूर्वी किंवा चालवण्यापूर्वी host ने पुन्हा विचारलेच पाहिजे.

शोध म्हणजे परवानगी नव्हे. Hosts ने skill मधील मजकूर अविश्वसनीय इनपुट मानलाच पाहिजे
आणि तो इतर संदर्भांपेक्षा अधिक अधिकारपूर्ण मानू नये. Host-बाजूच्या कोडची
अंमलबजावणी आणि `allowed-tools` फील्डसाठी प्रत्येक skill ची स्पष्ट मंजुरी आवश्यक आहे. या
specification नुसार hosts मंजुरी मिळेपर्यंत लोडिंग रोखू शकतात; या प्रयोगशाळेची पद्धत म्हणजे
तसे करणे आणि manifest बदलल्यावर प्रत्येक वेळी पुन्हा विचारणे.

येथील [Skills ऐच्छिक सुविधा](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
प्रत्येक क्रमांकित पायरीची नोंदवलेल्या snapshots शी पडताळणी करते
`SkillsElectiveTests` मध्ये
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
या प्रयोगशाळेत live `skills/list` सर्व्हर नाही.

## सार्वजनिक Server Card मिळवणे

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

1. Domain-स्तरीय शोध करणाऱ्या क्लायंटनी प्रयत्न करावा
   `/.well-known/ai-catalog.json`.
2. Server Card नोंदीत एक `identifier`असतो, एक `type` असतो
   `application/mcp-server-card+json`आणि यांपैकी नेमका एक असतो `url` किंवा `data`.
3. क्लायंटने पाठवावे `Accept: application/mcp-server-card+json` जेव्हा ते
   card मिळवते. सर्व्हर आपले card येथे ठेवू शकतो
   `<streamable-http-url>/server-card`.
4. उत्पादनात hosted cards साठी HTTPS वापरणे आवश्यक आहे. HTTP फक्त स्थानिक विकासासाठी आहे,
   म्हणूनच हा पर्यायी भाग `127.0.0.1`.
5. क्लायंटनी card मधील दाव्यांची live कनेक्शनशी पडताळणी करावी आणि
   त्यांत मतभेद असल्यास runtime मधील मूल्यांना प्राधान्य द्यावे. क्लायंटनी card
   मधील मजकूराला सुरक्षा किंवा प्रवेश-नियंत्रणविषयक निर्णयांसाठी अधिकृत मानू नये.

शोध म्हणजे परवानगी नव्हे. Card हे सार्वजनिक, आगाऊ दिलेले वर्णन आहे. ते
साधनांची यादी देत नाही, ते प्रत्येक वापरकर्त्यासाठी वेगळे नसते, आणि विस्ताराचा आधार
मध्ये वाटाघाटीने ठरतो `server/discover`.

## Upstream Events वितरण

या क्रमात polling द्वारे वितरण दाखवले आहे. Push आणि webhook द्वारेही तोच
घटना-आकार वितरित होतो.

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

1. क्लायंटने पाठवू नये `events/*` ज्या सर्व्हरने विस्ताराची जाहिरात केलेली नाही त्याला
   विनंत्या.
2. `events/list` प्रत्येक event प्रकाराचे वर्णन करते. क्लायंट नावाने
   आणि युक्तिवादांसह सदस्यता घेतो, आणि `null` cursor चा अर्थ "आतापासून सुरू करा" असा होतो.
3. प्रत्येक घटना `{eventId, name, timestamp, data, cursor}`असते. क्लायंट
   cursor साठवतो आणि तिथून पुन्हा सुरू करतो.
4. `truncated: true` याचा अर्थ काही events गाळले गेले असू शकतात. क्लायंटनी
   याकडे खंड म्हणून पाहावे आणि नवीन cursor जतन करावा.
5. Payloads बाबत tool च्या परिणामांइतकीच काळजी घेतलीच पाहिजे, आणि
   model पर्यंत पोहोचण्यापूर्वी क्लायंटनी त्यांचे sanitization करावे किंवा sandbox मध्ये ठेवावे.

शोध म्हणजे परवानगी नव्हे. Event मिळाल्याने agent ला कृती करण्याची
परवानगी मिळत नाही. त्याच्या पुढील tool calls साठी नेहमीची MCP authorization प्रक्रिया लागू होते, आणि
या प्रयोगशाळेसारख्या host मध्ये त्याच tool approval gate मधून जावे लागते.

> [!NOTE]
> हे तिन्ही प्रवाह बीटा आणि ऐच्छिक आहेत. प्रयोगशाळा पूर्ण करण्यासाठी त्यांची
> गरज नाही. सध्याचा टप्पा जाणून घेण्यासाठी [विस्तारांचा आढावा](https://modelcontextprotocol.io/extensions/overview)
> पहा; त्यांपैकी कोणत्याही गोष्टीवर आधारित काम सुरू करण्यापूर्वी.

## स्रोताची माहिती

टप्पे आणि टप्प्यांच्या तारखा:

- [विस्तारांचा आढावा](https://modelcontextprotocol.io/extensions/overview),
  प्रत्येक टप्प्याच्या लेबलचा स्रोत आणि बीटा वर्णन. त्याच्या इतिहासात
  `modelcontextprotocol/modelcontextprotocol` लेबलच्या तारखा दिल्या आहेत:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills आणि Server
  Cards) आणि `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills specification ला specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events extension specification बीटा म्हणून जोडा", 2026-11-19.
- SEP pull request च्या तारखा GitHub वरून घेतल्या आहेत:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  आणि [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

प्रवाह आणि नियम:

- Skills:
  [आढावा](https://modelcontextprotocol.io/extensions/skills/overview) आणि
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (क्षमता-वाटाघाटी L35-67, skill URIs L196-205, अखंडता L476-512,
  सुरक्षा विचार L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) आणि
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog नोंदी L33-43, क्लायंट प्रवाह L102-126,
  सुसंगतता L146-179, hosted स्थान L181-200, वाहतूक सुरक्षा
  L287-290).
- Events:
  [आढावा](https://modelcontextprotocol.io/extensions/events/overview) आणि
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (प्रस्तावना L11-17, fallback L78, poll cursor L281, gaps L689,
  अविश्वसनीय payloads L823-831, authorization L837-843).
- विक्रेत्याच्या Skills:
  [Microsoft Foundry agents सोबत skills वापरा (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  त्या सुविधेद्वारे MCP-served skills वापरता येतात की नाही हे पडताळलेले नाही.
- SDK आधार: स्थापित `mcp==2.3.0` पॅकेजमध्ये वरील method
  नावे आणि विस्तार identifiers शोधले असता काहीही आढळले नाही.

परत जा [प्रयोगशाळेकडे](README.md) किंवा [समुदायाच्या योगदानांकडे](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->