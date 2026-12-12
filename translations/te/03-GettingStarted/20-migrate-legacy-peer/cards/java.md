# Java మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP పీర్‌ను 2025-11-25 రివిజన్ నుంచి
2026-07-28కి మార్చడానికి ఈ కార్డును ఉపయోగించండి. ఇది కోర్-ఫీచర్ సమానత్వాన్ని మాత్రమే కవర్ చేస్తుంది; ఎక్స్‌టెన్షన్ వ్యాయామాలు లేవు.

## లైబ్రరీని ఎంచుకోండి

- **అధికారిక SDK.** MCP Java SDK 2.2.0ను ఉపయోగించండి (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API ఈ `io.modelcontextprotocol.modern.server` (ప్రవేశ
  బిందువు `McpServer`) మరియు `io.modelcontextprotocol.modern.client` (ప్రవేశ బిందువు
  `McpClient`)లో ఉంది. పాత `io.modelcontextprotocol.server` మరియు
  `io.modelcontextprotocol.client` ప్యాకేజీలు మారలేదు; అవి ఇప్పటికీ
  పాత రివిజన్‌లతోనే పనిచేస్తాయి. ప్యాకేజీని ఎంచుకోవడం ద్వారా ప్రోటోకాల్‌ను ఎంచుకుంటారు. చూడండి:
  [2.2.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  మరియు
  [ఆధునిక సర్వర్ మార్గదర్శి](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ఆధునిక ప్రోటోకాల్‌ను స్పష్టంగా ఎంచుకోండి. ఈ
  సెట్టింగ్ లేకపోతే, సర్వర్ లేదా కనెక్షన్ పాత ప్రోటోకాల్‌లోనే ఉంటుంది:
  - సర్వర్: `spring.ai.mcp.server.protocol=MODERN`. చూడండి:
    [MCP 2026-07-28 (“ఆధునిక”) సర్వర్లు](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - క్లయింట్: ప్రతి `protocol: MODERN` లో దీన్ని సెట్ చేయండి
    `spring.ai.mcp.client.streamable-http.connections.<name>` ప్రవేశం. చూడండి:
    [MCP 2026-07-28 (“ఆధునిక”) కనెక్షన్లు](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** అధికారిక MCP SDK కాదు. దీని
  [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk) లో
  `modelcontextprotocol/java-sdk` Java కోసం అని పేర్కొంది. LangChain4j నమూనా
  2026-07-28 అనుగుణ్యతను చూపదు.

## పాత స్టేట్‌లెస్ అంటే జూలై స్టేట్‌లెస్ కాదు

SDKలోని పాత స్టేట్‌లెస్ సర్వర్ (`McpStatelessSyncServer` తో
`HttpServletStatelessServerTransport`) 2025-11-25 మరియు అంతకు ముందు రివిజన్‌లతో పనిచేస్తుంది
. సెషన్‌లు లేకుండా నడిపినంత మాత్రాన అది 2026-07-28 సర్వర్‌గా మారదు.
కొత్త ప్రోటోకాల్‌ను దాని స్వంత ప్యాకేజీలో ఉంచినట్లు 2.2.0 విడుదల గమనికలు చెబుతున్నాయి, “దీని ద్వారా
ఈ ‘ఆధునిక, స్టేట్‌లెస్’ ప్రోటోకాల్‌ను ‘పాత, స్టేట్‌లెస్’ అమలు నుంచి
వేరు చేయవచ్చు”.

## ఏం మారుతుంది

- ఇకపై `initialize` హ్యాండ్‌షేక్ ఉండదు. ఆధునిక సర్వర్ ఈ అభ్యర్థనను `initialize`
  మద్దతు లేని వెర్షన్ లోపంతో తిరస్కరిస్తుంది. క్లయింట్లు `server/discover`ను పిలుస్తాయి లేదా నేరుగా
  అభ్యర్థనను పంపుతాయి.
- ప్రతి అభ్యర్థనలో ప్రోటోకాల్ వెర్షన్, క్లయింట్ సామర్థ్యాలు, క్లయింట్
  సమాచారం `_meta`లో ఉంటాయి. ఎన్వలప్ లేకపోతే Invalid Params వస్తుంది (`-32602`), అలాగే
  మద్దతు లేని వెర్షన్‌కు `-32022`.
- వస్తుంది. ఇకపై `Mcp-Session-Id` హెడర్ ఉండదు. స్థితి సర్వర్ జారీ చేసే హ్యాండిళ్లలో ఉంటుంది
  అవి కాలర్‌తో బంధించబడి ఉంటాయి.
- HTTP క్లయింట్లు `Mcp-Method` మరియు `Mcp-Name`ను పంపుతాయి; సర్వర్ వాటిని
  బాడీతో పోల్చి తనిఖీ చేస్తుంది (`-32020` తేడా ఉంటే).
- సర్వర్ ప్రారంభించే అభ్యర్థనల స్థానంలో బహుళ రౌండ్‌ట్రిప్ అభ్యర్థనలు వస్తాయి: సర్వర్ ఫలితాన్ని
  తో తిరిగి ఇస్తుంది `resultType: "input_required"`. Roots,
  sampling, logging ఇకపై
  [డిప్రికేటెడ్](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  చూడండి:
  [మార్పుల చిట్టా](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## టియర్ మరియు ఎక్స్‌టెన్షన్‌లు

Java, [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk).
లో టియర్ 2లో ఉంది [SDK టియర్‌ల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers) ఇలా చెబుతోంది:
టియర్ 2 SDKలు “చురుకుగా నిర్వహించబడుతున్నాయి; పూర్తి స్పెసిఫికేషన్ మద్దతు దిశగా పని చేస్తున్నాయి”. ఏ టియర్ కూడా ఎక్స్‌టెన్షన్‌లకు మద్దతు ఇస్తామని హామీ ఇవ్వదు: అదే పేజీ ప్రకారం, Tasks వంటి “ప్రోటోకాల్ ఎక్స్‌టెన్షన్‌లు ఏ టియర్‌కూ తప్పనిసరి కావు”. Java SDK
లో
Tasksను “ఇంకా మద్దతు లేనివి”గా పేర్కొంది
సర్వర్ కోసం
[; అలాగే](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
క్లయింట్ కోసం
[“Tasks సహా ఎక్స్‌టెన్షన్‌లు” అని పేర్కొంది](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
ఈ కార్డు ఆధారంగా Java ఎక్స్‌టెన్షన్‌లకు మద్దతు ఇస్తుందని చెప్పవద్దు.

## సమానత్వ తనిఖీని అమలు చేయండి

Javaలోని
[స్టేట్‌లెస్ కోర్ పాఠం](../../17-stateless-core/solution/java/README.md) అమలు చేస్తుంది
Python, TypeScript, C# పరిష్కారాల్లో ఉన్న అదే భాషా-నిరపేక్ష పరీక్షలను.
Temurin JDK 25.0.5.1+2, Maven 3.9.x, Python 3.13.17 ఉపయోగించండి. దీని నుంచి
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

ఆశించాల్సినవి:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ప్రోటోకాల్ పరీక్ష:** `Ran 5 tests` మరియు `OK`.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** `Ran 1 test` మరియు `OK`. ఈ పరీక్ష భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్‌లోని తొమ్మిది దశలను
  మళ్లీ అమలు చేస్తుంది.

ఈ తనిఖీలు డిస్కవరీ, ప్రతి అభ్యర్థనలో ఉండే ఎన్వలప్, వెర్షన్ లోపాలు,
స్థిరమైన టూల్ క్రమంతో కూడిన కాష్ సూచనలు, అలాగే రెండు రెప్లికాల మధ్య కాలర్‌తో బంధించబడిన హ్యాండిల్‌ను కవర్ చేస్తాయి. ఇవి బహుళ రౌండ్‌ట్రిప్ అభ్యర్థనలు,
సంపదలు లేదా ఏ ఎక్స్‌టెన్షన్‌నూ కవర్ చేయవు.
`subscriptions/listen`ను

## పాత-పీర్ వ్యాయామాన్ని అమలు చేయండి

ఈ [Java పాత-పీర్ వ్యాయామం](../solution/java/README.md) SDK 2.2.0లోని ఆధునిక, పాత క్లయింట్‌లను Python పరిష్కారంలోని అదే స్థిరంగా ఉంచిన Python పీర్‌లకు కనెక్ట్ చేసి, వైర్‌ను తనిఖీ చేస్తుంది.
ఆధునిక, పాత క్లయింట్‌లను Python పరిష్కారంలోని అదే స్థిరంగా ఉంచిన Python పీర్‌లకు కనెక్ట్ చేసి, వైర్‌ను తనిఖీ చేస్తుంది. అదే JDK, Maven, అలాగే Python 3.10 లేదా
తర్వాతి వెర్షన్‌ను ఉపయోగించండి;
ఇలా `python`నుంచి. దీని నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ఆశించాల్సినవి `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. పరీక్షలు
SDK 2.2.0 గురించి ఈ విషయాలను గమనించాయి:

- **స్వయంచాలక ఫాల్‌బ్యాక్ లేదు.** ఆధునిక క్లయింట్ ఎప్పుడూ
  `initialize`ను పంపదు; పాత క్లయింట్ ఎప్పుడూ పంపుతుంది. ప్యాకేజీని ఎంచుకోవడమే కాలాన్ని
  ఎంచుకోవడం; అందువల్ల మీరు స్పష్టంగా అనుమతించినప్పుడే పరిష్కారం ఫాల్‌బ్యాక్ అవుతుంది.
- **ఆధునిక క్లయింట్ స్వయంగా ప్రోబ్ చేయదు.** ముందుగా `discover()` ను పిలవండి.
  అది లేకుండా, `tools/call` 2025-11-25 పీర్‌కు చేసినప్పుడు ఎలాంటి లోపం లేకుండా విజయవంతమవుతుంది,
  ఎందుకంటే లేని `resultType` ను క్లయింట్ పూర్తయినదిగా పరిగణిస్తుంది. ట్రేస్
  గార్డ్ మాత్రమే దీన్ని గుర్తిస్తుంది.
- **ఆధునిక క్లయింట్ తనిఖీ చేయదు `structuredContent`** ను
  `outputSchema`తో. పరిష్కారం SDKలోని
  `JsonSchemaValidator`ను ఉపయోగించి తనిఖీ చేస్తుంది. పాత క్లయింట్ తనిఖీ చేయడం మీరు
  `enableCallToolSchemaCaching(true)`.
- **చేసినప్పుడే. `McpHttpStatusException`** HTTP 401, 403 ప్రతిస్పందనలు స్థితి,
  హెడర్‌లు, బాడీతో సహా `WWW-Authenticate` గా వస్తాయి; అందువల్ల ఛాలెంజ్ అలాగే ఉంటుంది. పరిష్కారం
  ఎప్పుడూ పంపదు `initialize` వాటి తర్వాత.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->