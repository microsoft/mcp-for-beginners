# कौशल, सर्भर कार्ड र घटनाहरूको तुलना

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

कौशल, सर्भर कार्ड र घटनाहरू आधिकारिक MCP विस्तारहरू हुन्। यी तीनै
मा **बिटा**: "वास्तविक प्रयोगलाई स्वागत छ। परिवर्तनकारी संशोधनहरू दस्तावेजीकृत गरिएका छन्।" प्रत्येक
लाई सजिलै त्यस्तो चीज ठान्न सकिन्छ जुन यो होइन, र तीमध्ये कुनैले पनि
केही गर्न अनुमति दिँदैन। यस पृष्ठले प्रत्येकले के मानकीकृत गर्छ, यसको प्रवाह
कसरी काम गर्छ, र यसले के प्रमाणित गर्दैन भन्ने बताउँछ।

एउटा होटलको कल्पना गर्नुहोस्। कौशल भनेको स्वागत कक्षले तपाईंलाई दिने मुद्रित प्रक्रिया हो,
जुन तपाईंलाई दिने कक्षको छाप लगाइएको हुन्छ। सर्भर कार्ड भनेको बाहिरको साइनबोर्ड हो।
घटना भनेको पार्सल आइपुग्दा स्वागत कक्षले तपाईंको कोठामा फोन गर्नु हो। तपाईंले
पालना गर्नुअघि प्रक्रिया पढ्नुहुन्छ, कक्षमा भएको व्यक्तिसँग साइनबोर्ड मिल्छ कि जाँच्नुहुन्छ,
र पार्सल लिन तल जाने कि नजाने भन्ने आफैँ निर्णय गर्नुहुन्छ।

विस्तारहरू पूर्वनिर्धारित रूपमा बन्द हुन्छन्। सर्भरले एउटा विस्तारको जानकारी
`server/discover`मा दिन्छ, र क्लाइन्टले त्यसमा सहभागी हुने विकल्प रोजेपछि र त्यो
विज्ञापन देखेपछि मात्र यसको प्रयोग गर्छ। यस प्रयोगशालाले निश्चित गरेको Python SDK `mcp==2.3.0`मा तीनमध्ये कुनैको पनि
अन्तर्निर्मित समर्थन छैन: यसको स्रोत खोज्दा कुनै `skills/list`,
`skills/get`, `events/list`, `events/poll`वा `server-card`भेटिँदैन। त्यसैले
यस पृष्ठको चलाउन मिल्ने एकमात्र भाग सर्भर कार्डको वैकल्पिक अभ्यास हो, जसलाई प्रयोगशालाले
आफैँ कार्यान्वयन गर्छ।

## एक नजरमा

| | कौशलहरू | सर्भर कार्डहरू | घटनाहरू |
| --- | --- | --- | --- |
| **विस्तार** | `io.modelcontextprotocol/skills` | MCP सर्भर कार्ड, मिडिया प्रकार `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **चरण** | बिटा, गन्तव्य अझै उल्लेख गरिएको छैन | बिटा, गन्तव्य अझै उल्लेख गरिएको छैन | बिटा, गन्तव्य अझै उल्लेख गरिएको छैन |
| **देखि विस्तारहरूको विवरण पृष्ठमा बिटा लेबल** | 2026-10-29 (निर्देशन पनि सरेको थियो `specification/beta/` त्यही दिन) | 2026-10-29 | 2026-11-20 (निर्देशन 2026-11-19 मा बिटामा थपिएको थियो) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), अन्तिम। 2026-04-23 मा खोलियो, 2026-09-13 मा मर्ज गरियो। | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), अन्तिम। 2026-01-21 मा खोलियो, 2026-10-06 मा मर्ज गरियो। | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), अन्तिम। 2026-10-05 मा खोलियो, 2026-11-19 मा मर्ज गरियो। |
| **यसले के मानकीकृत गर्छ** | MCP मार्फत एजेन्टका कौशलहरू उपलब्ध गराउने: `skills/list`, `skills/get`, वैकल्पिक `resources/directory/read`, र अग्रभागको मेटाडेटासहितको कौशल प्रविष्टि तथा फाइल डाइजेस्टहरूको मेनिफेस्ट। फाइलहरू पढ्न `resources/read`. | तपाईंले जडान हुनुअघि एउटा सर्भरको पहिचान र जडान विवरण वर्णन गर्ने JSON कागजात, जुन AI Catalog मार्फत यहाँ फेला पारिन्छ `/.well-known/ai-catalog.json` | तर्कहरू प्रयोग गरी माथिल्लो प्रणालीका घटनाहरूमा सदस्यता लिने: `events/list`, त्यसपछि पोल (`events/poll`), पुश (`events/stream`)वा वेबहुक (`events/subscribe`) पुनः सुरु गर्न मिल्ने कर्सरसहित वितरण |
| **कसले उपलब्ध गराउँछ** | तपाईंको MCP जडानमार्फत जडित MCP सर्भर | HTTP मूल ठेगानामा सर्भर सञ्चालक। क्याटलगले अन्य डोमेनका कार्डहरू देखाउन सक्छ। | मेल वा घटनाजस्ता माथिल्लो प्रणालीलाई जोड्ने जडित MCP सर्भर |
| **तपाईंले यसलाई कहिले पढ्नुहुन्छ** | पछि `server/discover` विस्तारको जानकारी दिन्छ, जब होस्टले आफ्नो कौशल सूची बनाउँछ वा मोडेल अथवा प्रयोगकर्ताले कौशल चयन गर्छ | जस्तै जडान कन्फिगर गर्नुअघि, टाढाको HTTP सर्भरमा जडान हुनुअघि | पछि `server/discover` विस्तारको जानकारी दिन्छ, जब तपाईं सदस्यता लिनुहुन्छ र प्रत्येक पटक घटना आइपुग्दा |
| **यसले के प्रमाणित गर्दैन** | कौशल सुरक्षित छ वा तपाईंले सोचेको व्यक्तिले लेखेको हो भन्ने कुरा। डाइजेस्टले फाइल प्रविष्टिसँग मेल खान्छ भन्ने प्रमाणित गर्छ, तर तीमध्ये कुनै विश्वसनीय छ भन्ने होइन। कौशलको नामले लेखकत्व वा अनुमोदन जनाउँदैन। | कुनै पनि आधिकारिक कुरा। क्लाइन्टहरूले सुरक्षा वा पहुँच-नियन्त्रणसम्बन्धी निर्णयका लागि कार्डको सामग्रीलाई आधिकारिक मान्नु हुँदैन। विस्तारको समर्थन प्रयोगकर्ताअनुसार फरक हुन सक्छ। कार्डमा कुनै उपकरणको सूची हुँदैन। | पेलोड सत्य वा सुरक्षित छ भन्ने कुरा। उपकरणका नतिजाजस्तै पेलोडहरू पनि अविश्वसनीय हुन्छन्। घटना प्राप्त हुँदैमा एजेन्टलाई कार्य गर्न अनुमति मिल्दैन। |
| **यससँग समान होइन** | विक्रेताका कौशलहरू, जस्तै [Microsoft Foundry agents मा रहेका कौशलहरू (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), जुन तपाईंले त्यस उत्पादनभित्र लेख्नुहुन्छ र संस्करण व्यवस्थापन गर्नुहुन्छ। स्थानीय फाइल प्रणालीका कौशलहरू, जसको नक्कल MCP-सर्भ गरिएको कौशलले गर्न होस्टहरूले अनुमति दिनु हुँदैन। उपकरण, जुन मोडेललाई निर्देशन दिनुको सट्टा सर्भरमा चल्छ। | रजिस्ट्री `server.json`, जहाँ प्रकाशकले प्रमाणित नेमस्पेसअन्तर्गत MCP Registry मा बुझाउँछ। `server/discover`, जुन प्रत्यक्ष हुन्छ र प्रत्येक जडानअनुसार फरक हुन्छ। तपाईंलाई कल गर्न अनुमति भएका उपकरणहरूको प्रति-प्रयोगकर्ता क्याटलग। | `notifications/tools/list_changed` र बाँकी `list_changed` परिवार, जसले केवल सूची परिवर्तन भएको जनाउँछन् र कुनै तर्क, पेलोड वा कर्सर बोक्दैनन्। `notifications/resources/updated`. टास्कहरू, जसले क्लाइन्टले आफैँ सुरु गरेको कार्यलाई ट्र्याक गर्छन्। |
| **यस प्रयोगशालामा समर्थन `mcp==2.3.0`** | कुनै छैन | कुनै छैन। यस प्रयोगशालाले आफ्नै कोड प्रयोग गरेर कार्डहरू ल्याउँछ र प्रमाणीकरण गर्छ। | कुनै छैन |
| **यस प्रयोगशालामा** | यहाँ तुलना गरिएको, चलाइएको छैन | बिटा [वैकल्पिक अभ्यास](README.md#elective-check-a-server-card-against-serverdiscover) | यहाँ तुलना गरिएको, चलाइएको छैन |

रजिस्ट्रीको सूची, सर्भर कार्ड, `server/discover`र `tools/list`
लाई सँगसँगै हेर्नुहोस्:
[सर्भरबारे जान्ने चार तरिका](README.md#four-ways-to-learn-about-a-server).

## मूल-ठेगानामा बाँधिएको कौशल खोज

कौशलको पहिचान भनेको त्यसलाई उपलब्ध गराउने सर्भरका लागि होस्टले दिएको लेबल र कौशलको URI को जोडी हो।
दुई सर्भरले दुवैले उपलब्ध गराउन सक्छन्
`skill://refunds/SKILL.md`, तर ती एकअर्कासँग असम्बन्धित दुई कौशल हुन्।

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

1. सर्भरले घोषणा गर्छ `resources` र `io.modelcontextprotocol/skills` मा
   `server/discover`क्लाइन्टहरूले कल गर्छन् `skills/list` र `skills/get` त्यसपछि मात्र
   उनीहरूले त्यो घोषणा देख्छन्।
2. `skills/list` ले प्रत्येक कौशलको अग्रभागको मेटाडेटा र
   यसका फाइलहरूको SHA-256 डाइजेस्ट र आकारसहितको पूर्ण मेनिफेस्ट फर्काउँछ। होस्टसँग URI मात्र हुँदा,
   `skills/get` ले त्यो एउटा प्रविष्टि फर्काउँछ। अज्ञात URI ले `-32602`.
3. होस्टले सूचीबद्ध फाइल पढ्दा, त्यसले आकार र डाइजेस्ट अनिवार्य रूपमा प्रमाणीकरण गर्नुपर्छ, र
   मेल नखाने सामग्री प्रयोग गर्नु हुँदैन। यसले
   `SKILL.md` अग्रभागको मेटाडेटालाई प्रविष्टिसँग पनि तुलना गर्नुपर्छ।
4. होस्टहरूले कौशलको सामग्री मोडेलको सन्दर्भमा प्रवेश गर्ने बिन्दुमै त्यसको मूल सर्भर ट्याग गर्नुपर्छ, र सर्भरहरूलाई होस्टले तोकेको लेबलद्वारा
   पहिचान गर्नुपर्छ,
   होस्टले स्थायी स्वीकृति राखेमा, त्यसले प्रत्येक `serverInfo.name`.
5. सँग बाँध्नुपर्छ `uri` र
   `digest` प्रविष्टिमा भएका कुरासँग। फरक सेट भए स्वीकृति रद्द हुन्छ, र
   लोड वा कार्यान्वयन गर्नुअघि होस्टले फेरि सोध्नुपर्छ।

खोज गर्नु भनेको अनुमति होइन। होस्टहरूले कौशलको सामग्रीलाई अविश्वसनीय इनपुटका रूपमा लिनुपर्छ
र यसलाई अन्य सन्दर्भभन्दा उच्च अधिकार भएको मान्नु हुँदैन। होस्ट-साइड कोड
कार्यान्वयन र `allowed-tools` फिल्डका लागि प्रत्येक कौशलको स्पष्ट स्वीकृति आवश्यक हुन्छ।
निर्देशनअनुसार होस्टहरूले स्वीकृति नआएसम्म लोड गर्ने कार्य रोक्न सक्छन्; यस प्रयोगशालाको अभ्यास भने
त्यसै गर्ने र मेनिफेस्ट परिवर्तन हुँदा हरेक पटक फेरि सोध्ने हो।

कौशल [वैकल्पिक अभ्यास](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ले प्रत्येक क्रमाङ्कित चरणलाई रेकर्ड गरिएका स्न्यापसटसँग जाँच्छ
`SkillsElectiveTests` मा
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
यस प्रयोगशालामा प्रत्यक्ष `skills/list` सर्भर छैन।

## सार्वजनिक सर्भर कार्ड प्राप्ति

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

1. डोमेन-स्तरको खोज गर्ने क्लाइन्टहरूले प्रयास गर्नु उपयुक्त हुन्छ
   `/.well-known/ai-catalog.json`.
2. सर्भर कार्ड प्रविष्टिमा एउटा `identifier`हुन्छ, एउटा `type` को
   `application/mcp-server-card+json`र यीमध्ये ठ्याक्कै एउटा `url` वा `data`.
3. क्लाइन्टले पठाउनु उपयुक्त हुन्छ `Accept: application/mcp-server-card+json` जब यसले
   कार्ड प्राप्त गर्छ। सर्भरले आफ्नो कार्ड यहाँ राख्न सक्छ
   `<streamable-http-url>/server-card`.
4. उत्पादनमा होस्ट गरिएका कार्डहरूले HTTPS प्रयोग गर्नैपर्छ। HTTP स्थानीय विकासका लागि मात्र हो, त्यसैले वैकल्पिक अभ्यास
   मा नै रहन्छ `127.0.0.1`.
5. क्लाइन्टहरूले कार्डका दाबीहरूलाई प्रत्यक्ष जडानसँग जाँच्नुपर्छ र
   ती नमिलेमा रनटाइमका मानलाई प्राथमिकता दिनुपर्छ। क्लाइन्टहरूले कार्डको सामग्रीलाई
   सुरक्षा वा पहुँच-नियन्त्रणसम्बन्धी निर्णयका लागि आधिकारिक मान्नु हुँदैन।

खोज गर्नु भनेको अनुमति होइन। कार्ड सार्वजनिक रूपमा उपलब्ध अग्रिम विवरण हो। यसले
उपकरणहरूको सूची दिँदैन, यो प्रति-प्रयोगकर्ता हुँदैन, र विस्तारको समर्थन
मा वार्ताद्वारा तय हुन्छ `server/discover`.

## माथिल्लो प्रणालीका घटनाहरूको वितरण

यो क्रमले पोलमार्फत वितरण देखाउँछ। पुश र वेबहुकले पनि उही
घटना संरचना वितरण गर्छन्।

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

1. क्लाइन्टले पठाउनु हुँदैन `events/*` त्यस्तो सर्भरमा अनुरोधहरू, जसले
   विस्तारको जानकारी दिएको छैन।
2. `events/list` ले प्रत्येक घटना प्रकारको वर्णन गर्छ। क्लाइन्टले नाम
   र तर्कसहित सदस्यता लिन्छ, र `null` कर्सरको अर्थ "अहिलेदेखि सुरु गर्नुहोस्" हो।
3. प्रत्येक घटना `{eventId, name, timestamp, data, cursor}`हुन्छ। क्लाइन्टले
   कर्सर भण्डारण गर्छ र त्यहीँबाट पुनः सुरु गर्छ।
4. `truncated: true` को अर्थ घटना छुटेको हुन सक्छ भन्ने हो। क्लाइन्टहरूले
   यसलाई अन्तरालका रूपमा लिएर नयाँ कर्सर सुरक्षित गर्नुपर्छ।
5. पेलोडहरूलाई उपकरणका नतिजाजस्तै सावधानीपूर्वक लिनैपर्छ, र
   मोडेलसम्म पुग्नुअघि क्लाइन्टहरूले तिनलाई सफा वा स्यान्डबक्समा चलाउनुपर्छ।

खोज गर्नु भनेको अनुमति होइन। घटना प्राप्त हुँदैमा एजेन्टलाई कार्य गर्ने अनुमति
मिल्दैन। त्यसपछि गरिने उपकरण कलहरू सामान्य MCP प्राधिकरण प्रक्रियाबाट जान्छन्, र
यस प्रयोगशालाजस्तो होस्टमा उही उपकरण-स्वीकृति चरणबाट जान्छन्।

> [!NOTE]
> यी तीनै प्रवाह बिटा र वैकल्पिक हुन्। प्रयोगशाला पूरा गर्न तपाईंलाई यी आवश्यक पर्दैन। कुनैमा आधारित भएर काम सुरु गर्नुअघि
> हालको चरण हेर्न [विस्तारहरूको विवरण](https://modelcontextprotocol.io/extensions/overview)
> पृष्ठ जाँच्नुहोस्।

## स्रोतको प्रमाणिकता

चरणहरू र चरणका मितिहरू:

- [विस्तारहरूको विवरण](https://modelcontextprotocol.io/extensions/overview),
  प्रत्येक चरण लेबल र बिटा विवरणको स्रोत हो। यसको इतिहासमा
  `modelcontextprotocol/modelcontextprotocol` ले लेबलहरूका मिति उल्लेख गर्छ:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, कौशल र सर्भर
  कार्डहरू) र `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, घटनाहरू).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "कौशलको विशिष्टीकरणलाई विशिष्टीकरणमा सार्ने/बिटा/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "बिटामा घटना विस्तारको विशिष्टीकरण थप्ने", 2026-11-19।
- SEP पुल अनुरोधका मितिहरू GitHub बाट लिइएका हुन्:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  र [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

प्रवाह र नियमहरू:

- कौशलहरू:
  [अवलोकन](https://modelcontextprotocol.io/extensions/skills/overview) र
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (क्षमता वार्ता L35-67, कौशल URI L196-205, अखण्डता L476-512,
  सुरक्षा विचारहरू L921-958).
- सर्भर कार्डहरू:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) र
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, क्याटलग प्रविष्टिहरू L33-43, क्लाइन्ट प्रवाह L102-126,
  एकरूपता L146-179, होस्ट गरिएको स्थान L181-200, ट्रान्सपोर्ट सुरक्षा
  L287-290).
- घटनाहरू:
  [अवलोकन](https://modelcontextprotocol.io/extensions/events/overview) र
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (परिचय L11-17, वैकल्पिक उपाय L78, पोल कर्सर L281, अन्तरालहरू L689,
  अविश्वसनीय पेलोडहरू L823-831, प्राधिकरण L837-843).
- विक्रेताका कौशलहरू:
  [Microsoft Foundry agents सँग कौशलहरू प्रयोग गर्नुहोस् (पूर्वावलोकन)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  त्यो सुविधाले MCP-सर्भ गरिएका कौशलहरू प्रयोग गर्न सक्छ कि सक्दैन भन्ने कुरा अप्रमाणित छ।
- SDK समर्थन: स्थापना गरिएको प्याकेजमा माथिका विधि `mcp==2.3.0` नामहरू
  र विस्तार पहिचानहरू खोज्दा कुनै नतिजा भेटिएन।

फर्कनुहोस् [प्रयोगशालामा](README.md) वा [समुदायका योगदानहरूमा](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->