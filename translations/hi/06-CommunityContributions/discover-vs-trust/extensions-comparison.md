# Skills, Server Cards और Events की तुलना

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards और Events आधिकारिक MCP एक्सटेंशन हैं। ये तीनों
में **बीटा**: "वास्तविक उपयोग का स्वागत है। बदलावों से संगतता टूटने पर उनका दस्तावेज़ीकरण किया जाता है।" इनमें से हर
एक को आसानी से ऐसी चीज़ समझा जा सकता है जो वह है नहीं, और इनमें से कोई भी
कुछ भी करने की अनुमति नहीं देता। यह पृष्ठ बताता है कि हर एक किस चीज़ को मानकीकृत करता है, उसका प्रवाह
कैसे काम करता है और इससे क्या साबित नहीं होता।

एक होटल की कल्पना करें। Skill एक छपी हुई प्रक्रिया है, जिसे फ्रंट डेस्क आपको
देता है और जिस पर उस डेस्क की मुहर लगी होती है। Server Card सामने लगा साइन है।
Event वह फ़ोन कॉल है जो पार्सल आने पर डेस्क आपके कमरे में करता है। आप
प्रक्रिया का पालन करने से पहले उसे पढ़ेंगे, डेस्क पर मौजूद व्यक्ति से साइन का मिलान करेंगे,
और फिर भी खुद तय करेंगे कि पार्सल लेने नीचे जाना है या नहीं।

एक्सटेंशन डिफ़ॉल्ट रूप से बंद रहते हैं। सर्वर किसी एक्सटेंशन का विज्ञापन
`server/discover`में करता है, और क्लाइंट इसका उपयोग तभी करता है जब वह इसे चुनकर सक्षम करे और उसे वह
विज्ञापन दिखे। इस लैब में तय किया गया Python SDK, `mcp==2.3.0`में, पहले से मौजूद
इन तीनों में से किसी के लिए भी समर्थन नहीं है: इसके स्रोत में खोजने पर `skills/list`,
`skills/get`, `events/list`, `events/poll`या `server-card`नहीं मिलते। इसीलिए इस पृष्ठ का
एकमात्र चलाया जा सकने वाला भाग Server Card का वैकल्पिक अभ्यास है, जिसे लैब
खुद लागू करती है।

## एक नज़र में

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **एक्सटेंशन** | `io.modelcontextprotocol/skills` | MCP Server Card, मीडिया प्रकार `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **चरण** | बीटा, गंतव्य अभी घोषित नहीं | बीटा, गंतव्य अभी घोषित नहीं | बीटा, गंतव्य अभी घोषित नहीं |
| **एक्सटेंशन अवलोकन में बीटा लेबल, तब से** | 2026-10-29 (स्पेसिफ़िकेशन भी उस दिन `specification/beta/` पर स्थानांतरित हुआ) | 2026-10-29 | 2026-11-20 (स्पेसिफ़िकेशन को 2026-11-19 को बीटा के रूप में जोड़ा गया) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), अंतिम। 2026-04-23 को खोला गया, 2026-09-13 को मर्ज किया गया। | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), अंतिम। 2026-01-21 को खोला गया, 2026-10-06 को मर्ज किया गया। | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), अंतिम। 2026-10-05 को खोला गया, 2026-11-19 को मर्ज किया गया। |
| **यह क्या मानकीकृत करता है** | MCP के ज़रिए Agent Skills उपलब्ध कराना: `skills/list`, `skills/get`, वैकल्पिक `resources/directory/read`, और frontmatter तथा फ़ाइल डाइजेस्ट की सूची वाले manifest सहित एक skill प्रविष्टि। फ़ाइलें पढ़ी जाती हैं `resources/read`. | एक JSON दस्तावेज़, जो कनेक्ट होने से पहले किसी सर्वर की पहचान और कनेक्शन विवरण बताता है; इसे यहाँ AI Catalog के ज़रिए खोजा जाता है `/.well-known/ai-catalog.json` | तर्कों सहित अपस्ट्रीम इवेंट की सदस्यता लेना: `events/list`, फिर poll (`events/poll`), push (`events/stream`), या webhook (`events/subscribe`) के ज़रिए, फिर से शुरू किए जा सकने वाले cursor के साथ डिलीवरी |
| **इसे कौन उपलब्ध कराता है** | एक जुड़ा हुआ MCP सर्वर, आपके MCP कनेक्शन के ज़रिए | सर्वर ऑपरेटर, किसी HTTP origin पर। Catalog अन्य डोमेन के कार्डों की ओर संकेत कर सकता है। | एक जुड़ा हुआ MCP सर्वर, जो मेल या incidents जैसे किसी अपस्ट्रीम सिस्टम से जोड़ता है |
| **आप इसे कब पढ़ते हैं** | इसके बाद `server/discover` एक्सटेंशन का विज्ञापन करता है; जब host अपनी skill सूची बनाता है या मॉडल अथवा उपयोगकर्ता कोई skill चुनता है | किसी दूरस्थ HTTP सर्वर से कनेक्ट होने से पहले, उदाहरण के लिए कनेक्शन कॉन्फ़िगर करने के लिए | इसके बाद `server/discover` एक्सटेंशन का विज्ञापन करता है; जब आप सदस्यता लेते हैं और हर बार कोई event आता है |
| **इससे क्या साबित नहीं होता** | कि skill सुरक्षित है या उसे उसी ने लिखा है जिसके बारे में आप सोचते हैं। डाइजेस्ट साबित करते हैं कि फ़ाइल प्रविष्टि से मेल खाती है, यह नहीं कि इनमें से कोई भरोसेमंद है। Skill का नाम लेखकत्व या समर्थन का दावा नहीं करता। | प्रामाणिक कुछ भी। क्लाइंट्स को सुरक्षा या पहुँच-नियंत्रण संबंधी फ़ैसलों के लिए कार्ड की सामग्री को प्रामाणिक नहीं मानना चाहिए। एक्सटेंशन का समर्थन हर उपयोगकर्ता के लिए अलग हो सकता है। कार्ड में टूल सूचीबद्ध नहीं होते। | कि payload सही या सुरक्षित है। टूल के नतीजों की तरह payload भी अविश्वसनीय होते हैं। किसी event को प्राप्त करना एजेंट को कार्रवाई करने की अनुमति कभी नहीं देता। |
| **यह इनके समान नहीं है** | विक्रेता की skills, जैसे [Microsoft Foundry agents में skills (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), जिन्हें आप उसी उत्पाद के भीतर लिखते और version करते हैं। स्थानीय फ़ाइल सिस्टम की skills, जिनका MCP द्वारा उपलब्ध कराई गई skill को रूप धारण करने देने की अनुमति hosts को नहीं देनी चाहिए। कोई tool, जो मॉडल को निर्देश देने के बजाय सर्वर पर चलता है। | एक registry `server.json`, जिसमें प्रकाशक प्रमाणित namespace के अंतर्गत MCP Registry में प्रविष्टि जमा करता है। `server/discover`, जो सक्रिय होती है और हर कनेक्शन के लिए अलग होती है। उन टूलों का प्रति-उपयोगकर्ता catalog जिन्हें आपको कॉल करने की अनुमति है। | `notifications/tools/list_changed` और बाकी `list_changed` परिवार, जो सिर्फ़ यह बताते हैं कि कोई सूची बदली है और जिनमें तर्क, payload या cursor नहीं होता। `notifications/resources/updated`. Tasks, जो क्लाइंट द्वारा खुद शुरू किए गए ऑपरेशन को ट्रैक करते हैं। |
| **इस लैब में समर्थन `mcp==2.3.0`** | कोई नहीं | कोई नहीं। यह लैब अपने कोड से कार्ड प्राप्त करके उनकी पुष्टि करती है। | कोई नहीं |
| **इस लैब में** | यहाँ तुलना की गई है, चलाया नहीं गया | बीटा [वैकल्पिक अभ्यास](README.md#elective-check-a-server-card-against-serverdiscover) | यहाँ तुलना की गई है, चलाया नहीं गया |

Registry की सूची, Server Card, `server/discover`, और `tools/list`
की साथ-साथ तुलना देखने के लिए, देखें
[किसी सर्वर के बारे में जानने के चार तरीके](README.md#four-ways-to-learn-about-a-server).

## Origin-बाउंड Skills की खोज

किसी skill की पहचान उस जोड़ी से होती है जिसमें उसे उपलब्ध कराने वाले सर्वर के लिए host का लेबल और उसका URI शामिल है।
दो सर्वर दोनों उपलब्ध करा सकते हैं
`skill://refunds/SKILL.md`, और वे दो असंबंधित skills हैं।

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

1. सर्वर घोषित करता है `resources` और `io.modelcontextprotocol/skills` में
   `server/discover`क्लाइंट्स कॉल करते हैं `skills/list` और `skills/get` तभी जब
   उन्हें वह घोषणा दिखाई देती है।
2. `skills/list` हर skill का frontmatter और उसकी फ़ाइलों की पूरी सूची लौटाता है
   जिसमें SHA-256 डाइजेस्ट और आकार शामिल होते हैं। जब host के पास केवल URI हो,
   `skills/get` वह एक प्रविष्टि लौटाता है। अज्ञात URI पर `-32602`.
3. जब host सूचीबद्ध फ़ाइल पढ़ता है, तो उसे आकार और डाइजेस्ट की पुष्टि करनी ही चाहिए, और
   मेल न खाने वाली सामग्री का उपयोग नहीं करना चाहिए। उसे प्रविष्टि के
   `SKILL.md` frontmatter से भी तुलना करनी चाहिए।
4. Hosts को skill की सामग्री के मॉडल संदर्भ में प्रवेश करते ही उसके मूल सर्वर को टैग करना चाहिए,
   और सर्वरों की पहचान host द्वारा दिए गए लेबल से करनी चाहिए,
   से नहीं `serverInfo.name`.
5. यदि कोई host अनुमति को सहेजकर रखता है, तो उसे हर `uri` और
   `digest` को प्रविष्टि में शामिल करना होगा। अलग सेट होने का अर्थ है कि अनुमति रद्द हो गई है, और
   लोड करने या चलाने से पहले host को फिर से पूछना होगा।

खोज करना अनुमति नहीं है। Hosts को skill की सामग्री को अविश्वसनीय इनपुट मानना चाहिए
और इसे अन्य संदर्भों से अधिक प्राधिकार वाला नहीं मानना चाहिए। Host-साइड कोड
निष्पादन और `allowed-tools` फ़ील्ड के लिए हर skill की स्पष्ट अनुमति आवश्यक है।
स्पेसिफ़िकेशन hosts को अनुमति मिलने तक लोडिंग रोकने की सुविधा देता है; इस लैब में तरीका यह है कि
ऐसा किया जाए और manifest बदलने पर हर बार फिर से पूछा जाए।

Skills [वैकल्पिक अभ्यास](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
हर क्रमांकित चरण को यहाँ दर्ज किए गए snapshots के विरुद्ध जाँचता है
`SkillsElectiveTests` में
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
इस लैब में कोई सक्रिय `skills/list` सर्वर नहीं है।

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
2. Server Card की प्रविष्टि में एक `identifier`, एक `type` होता है
   `application/mcp-server-card+json`, और इनमें से ठीक एक होता है `url` या `data`.
3. क्लाइंट को यह भेजना चाहिए `Accept: application/mcp-server-card+json` जब वह
   कार्ड प्राप्त करे। सर्वर अपना कार्ड यहाँ होस्ट कर सकता है
   `<streamable-http-url>/server-card`.
4. उत्पादन परिवेश में होस्ट किए गए कार्ड HTTPS का उपयोग करें। HTTP केवल स्थानीय विकास के लिए है,
   इसीलिए यह वैकल्पिक अभ्यास इसी पर रहता है `127.0.0.1`.
5. क्लाइंट्स को कार्ड के दावों की जाँच सक्रिय कनेक्शन के विरुद्ध करनी चाहिए और
   जहाँ वे अलग हों वहाँ रनटाइम मानों को प्राथमिकता देनी चाहिए। क्लाइंट्स को कार्ड की
   सामग्री को सुरक्षा या पहुँच-नियंत्रण संबंधी फ़ैसलों के लिए प्रामाणिक नहीं मानना चाहिए।

खोज करना अनुमति नहीं है। कार्ड सार्वजनिक, पहले से दी गई जानकारी है। इसमें
टूलों की सूची नहीं होती, यह प्रति-उपयोगकर्ता नहीं होता, और एक्सटेंशन का समर्थन
में बातचीत करके तय होता है `server/discover`.

## अपस्ट्रीम Events की डिलीवरी

यह क्रम poll डिलीवरी दिखाता है। Push और webhook में भी वही
घटना का स्वरूप होता है।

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

1. क्लाइंट को यह नहीं भेजना चाहिए `events/*` अनुरोध ऐसे सर्वर को जिसने
   एक्सटेंशन का विज्ञापन नहीं किया है।
2. `events/list` हर event प्रकार का वर्णन करता है। क्लाइंट एक नाम
   और तर्कों के साथ सदस्यता लेता है, और `null` cursor का अर्थ है "अभी से शुरू करें"।
3. हर घटना `{eventId, name, timestamp, data, cursor}`होती है। क्लाइंट
   cursor को सहेजता है और उसी से फिर शुरू करता है।
4. `truncated: true` का अर्थ है कि कुछ events छूट गए होंगे। क्लाइंट्स को
   इसे अंतराल मानना चाहिए और नया cursor सहेजना चाहिए।
5. Payloads को टूल के नतीजों जैसी ही सावधानी से संभालना चाहिए, और
   मॉडल तक पहुँचने से पहले क्लाइंट्स को उन्हें साफ़ करना या sandbox में चलाना चाहिए।

खोज करना अनुमति नहीं है। किसी event को प्राप्त करने से एजेंट को
कार्रवाई करने की अनुमति नहीं मिलती। इसके बाद किए जाने वाले tool calls सामान्य MCP प्राधिकरण प्रक्रिया से गुज़रते हैं, और
इस लैब जैसे host में उसी tool-अनुमति जाँच से गुज़रते हैं।

> [!NOTE]
> ये तीनों प्रवाह बीटा और वैकल्पिक हैं। लैब पूरी करने के लिए आपको इनकी ज़रूरत नहीं है।
> किसी पर काम शुरू करने से पहले वर्तमान चरण जानने के लिए [एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview)
> देखें।

## स्रोत का पता

चरण और चरण की तारीखें:

- [एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview),
  हर चरण-लेबल का स्रोत और बीटा विवरण। इसका इतिहास
  `modelcontextprotocol/modelcontextprotocol` लेबलों की तारीखें बताता है:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills और Server
  Cards) और `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills specification को specification/बीटा/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events एक्सटेंशन स्पेसिफ़िकेशन को बीटा के रूप में जोड़ें", 2026-11-19।
- SEP pull request की तारीखें GitHub से ली गई हैं:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  और [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

प्रवाह और नियम:

- Skills:
  [अवलोकन](https://modelcontextprotocol.io/extensions/skills/overview) और
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (क्षमता बातचीत L35-67, skill URI L196-205, अखंडता L476-512,
  सुरक्षा संबंधी विचार L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) और
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog प्रविष्टियाँ L33-43, क्लाइंट प्रवाह L102-126,
  एकरूपता L146-179, होस्ट की गई जगह L181-200, ट्रांसपोर्ट सुरक्षा
  L287-290).
- Events:
  [अवलोकन](https://modelcontextprotocol.io/extensions/events/overview) और
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (परिचय L11-17, वैकल्पिक तरीका L78, poll cursor L281, अंतराल L689,
  अविश्वसनीय payload L823-831, प्राधिकरण L837-843).
- विक्रेता की skills:
  [Microsoft Foundry agents के साथ skills का उपयोग करें (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  क्या यह सुविधा MCP द्वारा उपलब्ध कराई गई skills का उपयोग कर सकती है, यह सत्यापित नहीं है।
- SDK समर्थन: इंस्टॉल किए गए `mcp==2.3.0` पैकेज में ऊपर दिए गए method
  नामों और एक्सटेंशन पहचानकर्ताओं को खोजने पर कोई मेल नहीं मिला।

लौटें [लैब](README.md) या [समुदाय के योगदान](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->