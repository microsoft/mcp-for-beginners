# Java మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP పీర్‌ను 2025-11-25 సంస్కరణ నుంచి
2026-07-28కి మార్చడానికి ఈ కార్డును ఉపయోగించండి. ఇది ప్రధాన ఫీచర్ల సమానత్వాన్ని మాత్రమే కవర్ చేస్తుంది; ఎక్స్‌టెన్షన్ వ్యాయామాలు ఇందులో లేవు.

## లైబ్రరీని ఎంచుకోండి

- **అధికారిక SDK.** MCP Java SDK 2.2.0ను ఉపయోగించండి (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API ఈ `io.modelcontextprotocol.modern.server` (ఎంట్రీ
  పాయింట్ `McpServer`) మరియు `io.modelcontextprotocol.modern.client` (ఎంట్రీ పాయింట్
  `McpClient`). పాత `io.modelcontextprotocol.server` మరియు
  `io.modelcontextprotocol.client` ప్యాకేజీలు మారలేదు; అవి ఇప్పటికీ
  పాత సంస్కరణలతోనే పనిచేస్తాయి. ప్యాకేజీని ఎంచుకోవడం ద్వారా ప్రోటోకాల్‌ను ఎంచుకుంటారు. చూడండి:
  [2.2.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  మరియు
  [ఆధునిక సర్వర్ గైడ్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ఆధునిక ప్రోటోకాల్‌ను స్పష్టంగా ఎంచుకోండి. ఈ
  సెట్టింగ్ లేకపోతే, సర్వర్ లేదా కనెక్షన్ పాత ప్రోటోకాల్‌లోనే ఉంటుంది:
  - సర్వర్: `spring.ai.mcp.server.protocol=MODERN`. చూడండి:
    [MCP 2026-07-28 ("ఆధునిక") సర్వర్లు](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - క్లయెంట్: దీన్ని సెట్ చేయండి `protocol: MODERN` ప్రతి
    `spring.ai.mcp.client.streamable-http.connections.<name>` ఎంట్రీలో. చూడండి:
    [MCP 2026-07-28 ("ఆధునిక") కనెక్షన్లు](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** అధికారిక MCP SDK కాదు. దాని
  [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk) పేర్కొనేది
  `modelcontextprotocol/java-sdk` జావా కోసం. LangChain4j నమూనా
  2026-07-28కు అనుగుణంగా ఉందని చూపదు.

## పాత స్టేట్‌లెస్ అంటే జూలై స్టేట్‌లెస్ కాదు

SDKలోని పాత స్టేట్‌లెస్ సర్వర్ (`McpStatelessSyncServer` తో
`HttpServletStatelessServerTransport`) 2025-11-25 మరియు అంతకుముందు సంస్కరణల ప్రోటోకాల్‌తో పనిచేస్తుంది
. సెషన్లు లేకుండా దాన్ని నడిపినంత మాత్రాన అది 2026-07-28 సర్వర్‌గా మారదు.
కొత్త ప్రోటోకాల్‌ను దాని స్వంత ప్యాకేజీలో ఉంచినట్లు 2.2.0 విడుదల గమనికలు పేర్కొంటున్నాయి, తద్వారా
ఈ 'ఆధునిక, స్టేట్‌లెస్' ప్రోటోకాల్‌ను 'పాత, స్టేట్‌లెస్' అమలు నుంచి
వేరు చేయవచ్చు".

## ఏం మారుతుంది

- దీనికి `initialize` హ్యాండ్‌షేక్ ఉండదు. ఆధునిక సర్వర్ ఈ `initialize`
  కు మద్దతు లేని సంస్కరణ లోపంతో తిరస్కరిస్తుంది. క్లయెంట్లు `server/discover`ను పిలుస్తాయి లేదా నేరుగా
  అభ్యర్థనను పంపుతాయి.
- ప్రతి అభ్యర్థనలో ప్రోటోకాల్ సంస్కరణ, క్లయెంట్ సామర్థ్యాలు, క్లయెంట్
  సమాచారం ఉంటాయి `_meta`. ఎన్వలప్ లేనప్పుడు Invalid Params (`-32602`)లోపం వస్తుంది; అలాగే
  మద్దతు లేని సంస్కరణకు `-32022`.
- హెడర్ `Mcp-Session-Id` ఉండదు. స్థితి, కాలర్‌కు కట్టుబడి ఉండే సర్వర్ జారీ చేసిన హ్యాండిళ్లలో ఉంటుంది
  .
- HTTP క్లయెంట్లు `Mcp-Method` మరియు `Mcp-Name`లను పంపుతాయి; సర్వర్ వాటిని
  బాడీతో పోల్చి తనిఖీ చేస్తుంది (`-32020` సరిపోలనప్పుడు).
- సర్వర్ ప్రారంభించే అభ్యర్థనల స్థానంలో బహుళ రౌండ్ల అభ్యర్థనలు వస్తాయి: సర్వర్
  దీనితో కూడిన ఫలితాన్ని తిరిగి ఇస్తుంది `resultType: "input_required"`. Roots,
  sampling, logging ఫీచర్లు
  [నిలిపివేయబడ్డాయి](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  చూడండి:
  [మార్పుల చిట్టా](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## స్థాయి మరియు ఎక్స్‌టెన్షన్లు

SDK జాబితాలో Java Tier 2 స్థాయిలో ఉంది [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk).
SDK స్థాయిల పేజీ [పేజీ](https://modelcontextprotocol.io/community/sdk-tiers) పేర్కొంటుంది
Tier 2 SDKలు "చురుకుగా నిర్వహించబడుతున్నాయి; పూర్తి స్పెసిఫికేషన్ మద్దతు దిశగా పని చేస్తున్నాయి". ఏ స్థాయీ ఎక్స్‌టెన్షన్ మద్దతుకు హామీ ఇవ్వదు: అదే పేజీ
Tasks వంటి ప్రోటోకాల్ ఎక్స్‌టెన్షన్లు "ఏ స్థాయికీ తప్పనిసరి కావు" అని చెబుతుంది. Java SDK
2.2.0లో Tasks,
కోసం "ఇంకా మద్దతు లేదు" అని జాబితా చేయబడింది
[సర్వర్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
లో; అలాగే "Tasks సహా ఎక్స్‌టెన్షన్లు" అని జాబితా చేయబడింది
[క్లయెంట్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
ఈ కార్డు ఆధారంగా Java ఎక్స్‌టెన్షన్‌లకు మద్దతు ఉందని చెప్పవద్దు.

## సమానత్వ తనిఖీని అమలు చేయండి

దీనికి సంబంధించిన Java పోర్ట్
[స్టేట్‌లెస్ కోర్ పాఠం](../../17-stateless-core/solution/java/README.md) అమలు చేస్తుంది
Python, TypeScript, C పరిష్కారాల్లో ఉన్న అదే భాష-తటస్థ పరీక్షలను# .
Temurin JDK 25.0.5.1+2, Maven 3.9.x, Python 3.13.17 ఉపయోగించండి. ఈ స్థానం నుంచి
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

ఆశించాల్సినవి:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ప్రోటోకాల్ పరీక్ష:** `Ran 5 tests` మరియు `OK`.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** `Ran 1 test` మరియు `OK`. ఈ పరీక్ష భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్‌లోని తొమ్మిది దశలనూ మళ్లీ అమలు చేస్తుంది
  .

ఈ తనిఖీలు డిస్కవరీ, ప్రతి అభ్యర్థనలోని ఎన్వలప్ మరియు సంస్కరణ లోపాలు, స్థిరమైన టూల్ క్రమంతో కూడిన కాష్ సూచనలు, అలాగే
రెండు రెప్లికాల మధ్య కాలర్‌కు కట్టుబడి ఉండే హ్యాండిల్‌ను కవర్ చేస్తాయి. ఇవి బహుళ రౌండ్ల అభ్యర్థనలు,
లను కవర్ చేయవు
`subscriptions/listen`, వనరులు లేదా ఏ ఎక్స్‌టెన్షన్‌నూ కవర్ చేయవు.

## పాత పీర్ వ్యాయామాన్ని అమలు చేయండి

దీనిలోని [Java పాత-పీర్ వ్యాయామం](../solution/java/README.md) SDK 2.2.0లోని ఆధునిక మరియు పాత క్లయెంట్లను, Python పరిష్కారంలో ఉన్న అదే స్థిరపరచిన Python పీర్‌లకు అనుసంధానించి, వైర్‌ను తనిఖీ చేస్తుంది. అదే JDK, Maven, అలాగే Python 3.10 లేదా
తర్వాతి సంస్కరణను ఉపయోగించండి; ఇది Python పరిష్కారంలో ఉన్నట్లే
వైర్‌ను తనిఖీ చేస్తుంది. అదే JDK, Maven, అలాగే Python 3.10 లేదా
ఆ తర్వాతి సంస్కరణను `python`గా ఉపయోగించండి. ఈ స్థానం నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ఆశించాల్సినవి `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. పరీక్షల్లో
SDK 2.2.0 గురించి ఈ విషయాలు గమనించారు:

- **స్వయంచాలక ఫాల్‌బ్యాక్ లేదు.** ఆధునిక క్లయెంట్ ఎప్పుడూ
  `initialize`ను పంపదు; పాత క్లయెంట్ మాత్రం ఎప్పుడూ పంపుతుంది. ప్యాకేజీని ఎంచుకోవడమే
  ఏ కాలాన్ని ఎంచుకోవాలో నిర్ణయించడం; అందువల్ల పరిష్కారం, మీరు స్పష్టంగా ఎంచుకున్నప్పుడే ఫాల్‌బ్యాక్ అవుతుంది.
- **ఆధునిక క్లయెంట్ స్వయంగా ప్రోబ్ చేయదు.** ముందుగా `discover()` ను పిలవండి.
  అది లేకుండా, `tools/call` 2025-11-25 పీర్‌కు పంపినప్పుడు ఎలాంటి లోపం లేకుండా విజయవంతమవుతుంది,
  ఎందుకంటే క్లయెంట్ లేని `resultType` ను పూర్తయినట్లుగా పరిగణిస్తుంది. ట్రేస్
  గార్డ్ మాత్రమే దీన్ని పట్టుకుంటుంది.
- **ఆధునిక క్లయెంట్ దీనిని `structuredContent`** తో పోల్చి ధృవీకరించదు
  `outputSchema`. పరిష్కారం SDKలోని
  `JsonSchemaValidator`ను ఉపయోగించి ధృవీకరిస్తుంది. పాత క్లయెంట్ మీరు పిలిచినప్పుడే ధృవీకరిస్తుంది
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 మరియు 403 ప్రతిస్పందనలు `McpHttpStatusException`** స్థితి,
  హెడర్లు, బాడీతో వస్తాయి; అందువల్ల `WWW-Authenticate` ఛాలెంజ్ అలాగే ఉంటుంది. ఈ
  పరిష్కారం వాటి తర్వాత `initialize` ను ఎప్పుడూ పంపదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->