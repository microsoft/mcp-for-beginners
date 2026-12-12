# Skills, Server Cards और Events की तुलना

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards और Events आधिकारिक MCP एक्सटेंशन हैं। ये तीनों
में **बीटा**: "वास्तविक उपयोग का स्वागत है। ब्रेकिंग बदलावों का दस्तावेज़ीकरण किया जाता है।
इनमें से हर एक को आसानी से किसी ऐसी चीज़ समझा जा सकता है जो वह है नहीं,
और इनमें से कोई भी कुछ भी करने की अनुमति नहीं देता। यह पृष्ठ बताता है कि हर एक
क्या मानकीकृत करता है, उसका प्रवाह कैसे काम करता है, और वह क्या साबित नहीं करता।

किसी होटल की कल्पना करें। Skill एक छपी हुई प्रक्रिया है, जो फ्रंट डेस्क आपको
थमा देता है और जिस पर उस डेस्क की मुहर होती है। Server Card सामने लगा
साइनबोर्ड है। कोई पार्सल आने पर Event डेस्क से आपके कमरे में किया गया फ़ोन है। आप
प्रक्रिया का पालन करने से पहले उसे पढ़ेंगे, साइनबोर्ड का डेस्क पर मौजूद व्यक्ति से मिलान करेंगे,
और फिर भी खुद तय करेंगे कि पार्सल लेने नीचे जाना है या नहीं।

एक्सटेंशन डिफ़ॉल्ट रूप से बंद होते हैं। सर्वर किसी एक्सटेंशन की घोषणा
`server/discover`में करता है, और क्लाइंट उसका उपयोग तभी करता है जब वह इसे सक्षम करने का विकल्प चुनता है और उसे वह
विज्ञापन दिखाई देता है। इस लैब में पिन किया गया Python SDK, `mcp==2.3.0`में इन तीनों में से किसी के लिए भी अंतर्निहित
समर्थन नहीं है: इसके स्रोत में खोजने पर `skills/list`,
`skills/get`, `events/list`, `events/poll`या `server-card`नहीं मिलता। इसीलिए इस पृष्ठ का
एकमात्र चलाने योग्य हिस्सा Server Card का वैकल्पिक अभ्यास है, जिसे लैब
खुद लागू करती है।

## एक नज़र में

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **एक्सटेंशन** | `io.modelcontextprotocol/skills` | MCP Server Card, मीडिया प्रकार `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **चरण** | बीटा, गंतव्य अभी घोषित नहीं | बीटा, गंतव्य अभी घोषित नहीं | बीटा, गंतव्य अभी घोषित नहीं |
| **एक्सटेंशन अवलोकन में बीटा लेबल, तब से** | 2026-10-29 (जब specification भी `specification/beta/` उसी दिन स्थानांतरित हुई) | 2026-10-29 | 2026-11-20 (specification को 2026-11-19 को बीटा चरण में जोड़ा गया) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), अंतिम। 2026-04-23 को खोला गया, 2026-09-13 को मर्ज किया गया। | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), अंतिम। 2026-01-21 को खोला गया, 2026-10-06 को मर्ज किया गया। | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), अंतिम। 2026-10-05 को खोला गया, 2026-11-19 को मर्ज किया गया। |
| **यह क्या मानकीकृत करता है** | MCP के ज़रिए Agent Skills उपलब्ध कराना: `skills/list`, `skills/get`, वैकल्पिक `resources/directory/read`, और frontmatter के साथ skill प्रविष्टि तथा फ़ाइल digest का manifest। फ़ाइलें इससे पढ़ी जाती हैं `resources/read`. | एक JSON दस्तावेज़, जो कनेक्ट होने से पहले किसी एक सर्वर की पहचान और कनेक्शन विवरण बताता है; इसे यहाँ AI Catalog के ज़रिए खोजा जाता है `/.well-known/ai-catalog.json` | अपस्ट्रीम इवेंट की सदस्यता लेना, इन तर्कों के साथ: `events/list`, फिर poll (`events/poll`), push (`events/stream`), या webhook (`events/subscribe`) के ज़रिए, फिर से शुरू किए जा सकने वाले cursor के साथ डिलीवरी |
| **इसे कौन उपलब्ध कराता है** | आपके MCP कनेक्शन पर जुड़ा हुआ MCP सर्वर | HTTP origin पर सर्वर ऑपरेटर। Catalog अन्य डोमेन के कार्डों की ओर संकेत कर सकता है। | जुड़ा हुआ MCP सर्वर, जो मेल या incidents जैसी अपस्ट्रीम प्रणाली सेतु के रूप में जोड़ता है |
| **आप इसे कब पढ़ते हैं** | इसके बाद `server/discover` एक्सटेंशन की घोषणा करता है, जब host अपनी skill सूची बनाता है या मॉडल अथवा उपयोगकर्ता कोई skill चुनता है | किसी दूरस्थ HTTP सर्वर से कनेक्ट होने से पहले, उदाहरण के लिए कनेक्शन कॉन्फ़िगर करने के लिए | इसके बाद `server/discover` एक्सटेंशन की घोषणा करता है, जब आप सदस्यता लेते हैं और हर बार कोई event आता है |
| **यह क्या साबित नहीं करता** | कि skill सुरक्षित है या उसे उसी ने लिखा है जिसके बारे में आप सोचते हैं। Digest यह साबित करते हैं कि फ़ाइल प्रविष्टि से मेल खाती है, न कि इनमें से कोई भरोसेमंद है। Skill का नाम उसके लेखक या समर्थन की जानकारी नहीं देता। | किसी भी चीज़ को प्रामाणिक नहीं माना जा सकता। क्लाइंट्स को सुरक्षा या एक्सेस-कंट्रोल के निर्णयों के लिए कार्ड की सामग्री को प्रामाणिक नहीं मानना चाहिए। एक्सटेंशन का समर्थन हर उपयोगकर्ता के लिए अलग हो सकता है। कार्ड में कोई टूल सूचीबद्ध नहीं होता। | कि payload सही या सुरक्षित है। Tool के परिणामों की तरह payload भी अविश्वसनीय होते हैं। Event मिलना एजेंट को कार्रवाई की अनुमति कभी नहीं देता। |
| **इससे अलग है** | विक्रेता की skills, जैसे [Microsoft Foundry agents में skills (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), जिन्हें आप उसी उत्पाद में लिखते और संस्करणित करते हैं। स्थानीय फ़ाइल सिस्टम की skills, जिनका MCP द्वारा उपलब्ध कराई गई skill को रूप धारण करने देना hosts के लिए निषिद्ध है। Tool, जो मॉडल को निर्देश देने के बजाय सर्वर पर चलता है। | एक registry `server.json`, जहाँ प्रकाशक प्रमाणित namespace के अंतर्गत MCP Registry में सामग्री जमा करता है। `server/discover`, जो लाइव और हर कनेक्शन के लिए होती है। उन टूल्स का प्रति-उपयोगकर्ता catalog जिन्हें आपको कॉल करने की अनुमति है। | `notifications/tools/list_changed` और बाकी `list_changed` परिवार, जो केवल यह बताते हैं कि कोई सूची बदली है और जिनमें कोई तर्क, payload या cursor नहीं होता। `notifications/resources/updated`. Tasks, जो क्लाइंट द्वारा खुद शुरू किए गए ऑपरेशन को ट्रैक करते हैं। |
| **इस लैब में समर्थन `mcp==2.3.0`** | कोई नहीं | कोई नहीं। यह लैब अपने कोड से कार्ड प्राप्त और सत्यापित करती है। | कोई नहीं |
| **इस लैब में** | यहाँ तुलना की गई है, चलाया नहीं गया | यह [बीटा वैकल्पिक अभ्यास](README.md#elective-check-a-server-card-against-serverdiscover) | यहाँ तुलना की गई है, चलाया नहीं गया |

Registry सूची, Server Card, `server/discover`, और `tools/list`
की साथ-साथ तुलना के लिए देखें
[सर्वर के बारे में जानने के चार तरीके](README.md#four-ways-to-learn-about-a-server).

## Origin से बंधी Skills की खोज

किसी skill की पहचान उस label के जोड़े से होती है जो host उसे उपलब्ध कराने वाले सर्वर के लिए तय करता है, और skill के URI से।
दो सर्वर दोनों उपलब्ध करा सकते हैं
`skill://refunds/SKILL.md`, लेकिन वे दो असंबंधित skills हैं।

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

1. सर्वर यह घोषित करता है `resources` और `io.modelcontextprotocol/skills` में
   `server/discover`क्लाइंट्स कॉल करते हैं `skills/list` और `skills/get` केवल तभी जब
   उन्हें यह घोषणा दिखाई दे।
2. `skills/list` हर skill का frontmatter और उसकी फ़ाइलों का पूरा manifest लौटाता है
   जिसमें SHA-256 digest और आकार शामिल होते हैं। जब host के पास केवल URI हो, तो
   `skills/get` वह एक प्रविष्टि लौटाता है। अज्ञात URI पर `-32602`.
3. जब host सूचीबद्ध फ़ाइल पढ़ता है, तो उसे आकार और digest सत्यापित करना ही होगा, और
   मेल न खाने वाली सामग्री का उपयोग नहीं करना चाहिए। उसे
   `SKILL.md` frontmatter का प्रविष्टि से मिलान भी करना होगा।
4. Hosts को skill की सामग्री मॉडल के संदर्भ में प्रवेश करते ही उसके मूल सर्वर से टैग करनी होगी,
   और सर्वरों की पहचान host द्वारा दिए गए label से करनी होगी,
   न कि `serverInfo.name`.
5. यदि host किसी स्वीकृति को सहेजता है, तो उसे हर `uri` और
   `digest` को प्रविष्टि में बाँधना होगा। अलग समूह होने पर स्वीकृति रद्द हो जाती है, और
   लोड करने या निष्पादित करने से पहले host को फिर से पूछना होगा।

खोज का अर्थ अनुमति नहीं है। Hosts को skill की सामग्री को अविश्वसनीय इनपुट मानना होगा
और इसे अन्य संदर्भों से अधिक प्राधिकार वाला नहीं मानना चाहिए। Host-साइड कोड
निष्पादन और `allowed-tools` फ़ील्ड के लिए प्रति-skill स्पष्ट स्वीकृति आवश्यक है।
Specification hosts को स्वीकृति मिलने तक लोडिंग रोकने की अनुमति देती है; इस लैब का तरीका है कि
ऐसा किया जाए और manifest बदलने पर हर बार दोबारा पूछा जाए।

यह [Skills का वैकल्पिक अभ्यास](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
हर क्रमांकित चरण को इसमें दर्ज snapshots के विरुद्ध जाँचता है
`SkillsElectiveTests` में
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
इस लैब में कोई लाइव `skills/list` सर्वर नहीं है।

## सार्वजनिक Server Card प्राप्त करना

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

1. डोमेन-स्तर की खोज करने वाले क्लाइंट्स को यह आज़माना चाहिए
   `/.well-known/ai-catalog.json`.
2. Server Card प्रविष्टि में एक `identifier`एक `type` का
   `application/mcp-server-card+json`और इनमें से ठीक एक `url` या `data`.
3. क्लाइंट को यह भेजना चाहिए `Accept: application/mcp-server-card+json` जब वह
   कार्ड प्राप्त करता है। सर्वर अपना कार्ड यहाँ होस्ट कर सकता है
   `<streamable-http-url>/server-card`.
4. उत्पादन परिवेश में होस्ट किए गए कार्डों के लिए HTTPS अनिवार्य है। HTTP केवल स्थानीय विकास के लिए है,
   इसीलिए वैकल्पिक अभ्यास `127.0.0.1`.
5. पर ही रहता है। क्लाइंट्स को कार्ड के दावों की लाइव कनेक्शन से जाँच करनी चाहिए और
   जहाँ दोनों में अंतर हो, वहाँ रनटाइम मानों को प्राथमिकता देनी चाहिए। क्लाइंट्स को कार्ड की
   सामग्री को सुरक्षा या एक्सेस-कंट्रोल के निर्णयों के लिए प्रामाणिक नहीं मानना चाहिए।

खोज का अर्थ अनुमति नहीं है। कार्ड पहले से उपलब्ध कराया गया सार्वजनिक विवरण है। इसमें
टूल सूचीबद्ध नहीं होते, यह प्रति-उपयोगकर्ता नहीं होता, और एक्सटेंशन का समर्थन
में तय होता है `server/discover`.

## अपस्ट्रीम Events की डिलीवरी

यह क्रम poll डिलीवरी दिखाता है। Push और webhook भी उसी
घटना-रूप को डिलीवर करते हैं।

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

1. क्लाइंट को `events/*` अनुरोध ऐसे सर्वर को नहीं भेजने चाहिए जिसने
   एक्सटेंशन की घोषणा नहीं की हो।
2. `events/list` हर event प्रकार का वर्णन करता है। क्लाइंट किसी नाम
   और तर्कों के साथ सदस्यता लेता है, और `null` cursor का अर्थ है “अब से शुरू करें”।
3. हर घटना `{eventId, name, timestamp, data, cursor}`है। क्लाइंट
   cursor सहेजता है और वहीं से फिर शुरू करता है।
4. `truncated: true` का अर्थ है कि कुछ events छूट गए हो सकते हैं। क्लाइंट्स को
   इसे अंतराल मानना चाहिए और नया cursor सहेजना चाहिए।
5. Payload को tool के परिणामों जैसी ही सावधानी से संभालना चाहिए, और
   मॉडल तक पहुँचने से पहले क्लाइंट्स को उन्हें साफ़ या sandbox में चलाना चाहिए।

खोज का अर्थ अनुमति नहीं है। कोई event मिलना एजेंट को कार्रवाई करने की
अनुमति नहीं देता। उसके बाद किए जाने वाले tool कॉल सामान्य MCP प्राधिकरण प्रक्रिया से गुजरते हैं, और
इस लैब जैसे host में उसी tool स्वीकृति प्रक्रिया से।

> [!NOTE]
> ये तीनों प्रवाह बीटा और वैकल्पिक हैं। लैब पूरी करने के लिए इनकी
> ज़रूरत नहीं है। कोई भी इन पर निर्भर निर्माण करने से पहले वर्तमान चरण जानने के लिए [एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview)
> देखें।

## स्रोत की उत्पत्ति

चरण और चरण की तारीखें:

- [एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview),
  हर चरण लेबल और बीटा विवरण का स्रोत है। इसका इतिहास
  `modelcontextprotocol/modelcontextprotocol` लेबल की तारीखें देता है:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills और Server
  Cards) और `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills specification को specification/बीटा/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events extension specification को बीटा में जोड़ें”, 2026-11-19।
- SEP pull request की तारीखें GitHub से ली गई हैं:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  और [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

प्रवाह और नियम:

- Skills:
  [अवलोकन](https://modelcontextprotocol.io/extensions/skills/overview) और
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (क्षमता वार्ता L35-67, skill URI L196-205, अखंडता L476-512,
  सुरक्षा संबंधी विचार L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) और
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog प्रविष्टियाँ L33-43, क्लाइंट प्रवाह L102-126,
  संगति L146-179, होस्ट की गई जगह L181-200, ट्रांसपोर्ट सुरक्षा
  L287-290).
- Events:
  [अवलोकन](https://modelcontextprotocol.io/extensions/events/overview) और
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (परिचय L11-17, fallback L78, poll cursor L281, अंतराल L689,
  अविश्वसनीय payload L823-831, प्राधिकरण L837-843).
- विक्रेता की skills:
  [Microsoft Foundry agents के साथ skills का उपयोग करें (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  क्या यह सुविधा MCP द्वारा उपलब्ध कराई गई skills का उपयोग कर सकती है, यह सत्यापित नहीं है।
- SDK समर्थन: इंस्टॉल किए गए `mcp==2.3.0` पैकेज में method
  नामों और ऊपर दिए गए extension identifiers की खोज में कोई मेल नहीं मिला।

वापस जाएँ [लैब](README.md) या [समुदाय के योगदान](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->