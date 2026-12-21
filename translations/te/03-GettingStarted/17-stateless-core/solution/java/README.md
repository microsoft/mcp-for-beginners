# Javaతో స్టేట్‌లెస్ కోర్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

డిస్కవరీ, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, స్పష్టమైన హ్యాండిల్స్, మరియు రెప్లికాల మధ్య
అధికారీకరణను అధికారిక MCP Java SDKతో నేర్చుకోండి. చదవండి
[పాఠం మరియు స్థానిక వినియోగానికి మాత్రమే సంబంధించిన గుర్తింపు హెచ్చరిక](../../README.md) HTTPను అమలు చేయడానికి ముందు
మోడ్.

ఈ పోర్ట్ SDK యొక్క ఆధునిక APIని మాత్రమే ఉపయోగిస్తుంది, `io.modelcontextprotocol.modern`. ఇది
లెగసీ `io.modelcontextprotocol.server` లేదా
`io.modelcontextprotocol.client` ప్యాకేజీలను లేదా Springను ఉపయోగించదు. ఇది Python,
TypeScript, మరియు C# పరిష్కారాల మాదిరిగానే ప్రవర్తిస్తుంది, అలాగే భాషా-తటస్థ పరీక్షలలో ఉత్తీర్ణమవుతుంది.

## ముందస్తు అవసరాలు మరియు సెటప్

సాధారణ లైబ్రరీ పరీక్ష రన్నర్ల కోసం Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, మరియు Python 3.13.17 ఉపయోగించండి.
ఈ డైరెక్టరీలో:

```powershell
mvn -B -ntp clean verify
```

ఇది కంపైల్ అవుతుంది `--release 25`, మూడు JUnit పరీక్షలను అమలు చేస్తుంది, మరియు రెండు
అమలు చేయగల JARలను నిర్మిస్తుంది: `target\server.jar` మరియు `target\client.jar`. కంపైలేషన్‌లో
హెచ్చరికలను లోపాలుగా పరిగణిస్తారు.

పిన్ చేసిన సంస్కరణలు:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` దానితో పాటు Jackson 3 JSON
  మ్యాపర్).
- `tomcat-embed-core` 11.0.29, SDKను అమలు చేసే servlet కంటైనర్
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ఇది STDIO శుభ్రంగా ఉండేలా stderrకు లాగ్ చేస్తుంది.
- JUnit 6.1.3.

SDKలోనే చేర్చబడినది `reactor-core` 3.9.0-RC1, ఇది ప్రకటించిన సంస్కరణ
`mcp-core` 2.2.0. ఈ నమూనా దాన్ని భర్తీ చేయదు.

సోర్స్ ఫైళ్లు ఇక్కడ ఉన్నాయి `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` రెండు టూల్స్ మరియు భాగస్వామ్య బాస్కెట్ స్టోర్ ఇందులో ఉన్నాయి:
  కాల్ చేసినవారికి కట్టుబడి ఉండే సర్వర్ జారీ చేసిన హ్యాండిల్స్, 300 సెకన్ల గడువు, మరియు
  100 బాస్కెట్ల పరిమితి.
- `StatelessServer.java` STDIOపై ఒక SDKను అమలు చేస్తుంది `McpServer` లేదా, `--http`
  గేట్‌వే వెనుక రెండు Tomcat రెప్లికాలను అమలు చేస్తుంది.
- `LocalBoundary.java` Origin, Host, మరియు
  బోధనా టోకెన్ తనిఖీలతో కూడిన servlet ఫిల్టర్. ఇది ట్రాన్స్‌పోర్ట్
  కాంటెక్స్ట్ ద్వారా కాల్ చేసినవారిని SDKకు పంపుతుంది.
- `Gateway.java` రౌండ్-రాబిన్ HTTP గేట్‌వే; ఇది ప్రతి ప్రతిస్పందనకు `X-Replica` హెడర్‌ను జోడిస్తుంది
  ప్రతిస్పందనకు.
- `StatelessClient.java` SDK క్లయింట్: డిస్కవరీ, మద్దతు లేని సంస్కరణపై
  పరీక్ష, కాష్ సూచనలు, మరియు మరో రెప్లికాలో కొనసాగించే హ్యాండిల్.

## అమలు చేయండి

```powershell
java -jar target\client.jar
```

క్లయింట్ ప్రారంభిస్తుంది `target\server.jar` STDIO ద్వారా, మరియు ఇవి ముద్రిస్తుంది:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

క్లయింట్ సంస్కరణను స్థిరంగా పేర్కొని, లెగసీ
ప్రత్యామ్నాయం లేకుండా వాస్తవ డిస్కవరీని నిర్వహిస్తుంది.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూ ఉంచండి:

```powershell
java -jar target\server.jar --http
```

ఇది ముద్రిస్తుంది `{"url":"http://127.0.0.1:8017/mcp"}`. ఉపయోగించండి `--port 0` ఎంచుకోవడానికి
ఖాళీ పోర్ట్. మరో టెర్మినల్‌లో:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

ఇవి ఆశించండి `Created on A; continued on B` (లేదా `B` ఆ తర్వాత `A`) మరియు
`Documents: guide`. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

ఇవి ఆశించండి:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ప్రోటోకాల్ పరీక్ష:** ఐదు పరీక్షలు ఉత్తీర్ణమయ్యాయి.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** దీనిలోని మొత్తం తొమ్మిది దశలను మళ్లీ అమలు చేసే ఒక పరీక్ష ఉత్తీర్ణమవుతుంది
  భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్.
- **ఇన్‌స్పెక్టర్:** క్రమంలో జాబితా చేసిన రెండు టూల్స్: `create_basket` ఆ తర్వాత
  `add_document`.

పరీక్షలు తమ సర్వర్‌లను ప్రారంభించి ఆపుతాయి. API మూలాధారం మరియు ఆధారాల
పరిమితుల వివరాలు ఇక్కడ ఉన్నాయి [పాఠం](../../README.md#inspector-and-source-provenance).

## ఇక్కడ Java SDK ఏమి చేస్తుంది, ఏమి చేయదు

ప్రోటోకాల్ కోర్‌ను SDK నిర్వహిస్తుంది. ఈ నమూనా దీనికోసం దానిపై ఆధారపడుతుంది:

- `server/discover` మరియు ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` ఎన్వలప్. లేని అభ్యర్థన
  `_meta` Invalid Paramsను పొందుతుంది (`-32602`). మద్దతు లేని సంస్కరణకు
  `-32022`వస్తుంది; మద్దతు ఉన్న సంస్కరణల జాబితా ఇందులో ఉంటుంది `data.supported`.
- కాష్ సూచనలు. `ToolsFeature.ofSync` డిఫాల్ట్‌లు `tools/list` కు `ttlMs=0` మరియు
  `cacheScope=private`. రిపాజిటరీ టూల్స్‌ను స్థిరమైన క్రమంలో అందిస్తుంది.
- తనిఖీ చేయడం: `Mcp-Method` మరియు `Mcp-Name` హెడర్‌లు బాడీతో సరిపోతున్నాయో లేదో,
  `-32020` సరిపోకపోతే.
- ప్రతి టూల్ యొక్క ఇన్‌పుట్ స్కీమా మరియు అవుట్‌పుట్ స్కీమాతో టూల్ ఆర్గ్యుమెంట్‌లు, నిర్మిత ఫలితాలను ధృవీకరించడం.
  మరియు అవుట్‌పుట్ స్కీమాలు.
- ద్వారా Host-హెడర్ తనిఖీలు `DefaultServerTransportSecurityValidator`.
- HTTPలో సెషన్ హెడర్ ఉండదు. ప్రతి అభ్యర్థనను విడిగా నిర్వహిస్తారు, కాబట్టి
  గేట్‌వే దాన్ని ఏదైనా ఒక రెప్లికాకు పంపగలదు.

నమూనా కొన్ని అంశాలను స్వయంగా జోడిస్తుంది; కొన్ని భాగాలు అమలు కాలేదు:

- **Origin ధృవీకరణ.** ఈ పాఠం వీటిని మాత్రమే అంగీకరిస్తుంది `http` Originsను
  `localhost` లేదా `127.0.0.1`; ఖాళీ మరియు లూప్‌బ్యాక్ కాని Originsకు 403 పంపబడుతుంది.
- **కాల్ చేసినవారి గుర్తింపు.** బేరర్ టోకెన్ నుంచి కాల్ చేసినవారికి చేసే మ్యాపింగ్ నమూనా కోడ్; ఇది
  పత్రబద్ధం చేసిన రెండు స్థానిక బోధనా టోకెన్‌లను మాత్రమే అంగీకరిస్తుంది. కాల్ చేసినవారిని టూల్స్‌కు పంపే
  `contextExtractor` హుక్‌ను SDK అందిస్తుంది. STDIOలో
  హెడర్‌లు ఉండవు కాబట్టి, కాల్ చేసినవారు `local-process`.
- **మద్దతు లేని సంస్కరణపై పరీక్ష.** SDK క్లయింట్ ఎల్లప్పుడూ తన ప్రోటోకాల్
  సంస్కరణను పంపుతుంది. క్లయింట్ `1900-01-01` అభ్యర్థన ఎన్వలప్‌ను చేతితో నిర్మించి,
  దాన్ని SDK ట్రాన్స్‌పోర్ట్‌లోని `exchange` మెథడ్ ద్వారా పంపుతుంది.
- **రెప్లికాలు మరియు గేట్‌వే.** రెండు రెప్లికాలు ఒకే JVMలో నడుస్తాయి; అవి బాస్కెట్
  స్టోర్‌ను, అలాగే బహుళ-రౌండ్-ట్రిప్ అభ్యర్థన స్థితిని సీల్ చేసే కీని పంచుకుంటాయి. వేర్వేరు
  ప్రాసెస్‌లతో కూడిన ఫ్లీట్‌కు డేటాబేస్ మరియు కాన్ఫిగర్ చేసిన భాగస్వామ్య కీ అవసరం. ఈ
  గేట్‌వే నమూనా కోడ్; ఇది SDKలో భాగం కాదు.
- **పరీక్షించనివి.** బహుళ-రౌండ్-ట్రిప్ అభ్యర్థనలు (`input_required`),
  `subscriptions/listen`మరియు రిసోర్స్‌లకు SDK మద్దతు ఉంది, కానీ అవి
  ఈ పాఠంలో ఉపయోగించబడవు; అందువల్ల పరీక్షలు వాటిని తనిఖీ చేయవు.
- **మద్దతు లేదు.** Java SDK 2.2.0లో Tasks ఎక్స్‌టెన్షన్‌కు మద్దతు లేదు
  ([సర్వర్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [క్లయింట్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ఈ నమూనా ఎక్స్‌టెన్షన్ మద్దతు ఉందని చెప్పడం లేదు.
- **API స్థిరత్వం.** 3.0 వరకు చిన్న విడుదలల్లో ఆధునిక API మారవచ్చు.
- **తాత్కాలిక డైరెక్టరీలు.** Tomcat ఇక్కడ ఖాళీ తాత్కాలిక డైరెక్టరీలను సృష్టిస్తుంది
  `%TEMP%\mcp-for-beginners-17-java`. రన్ పూర్తయ్యాక వాటిని తొలగించవచ్చు.

## మైగ్రేషన్‌లో మార్పులు

2025-11-25 సంస్కరణ కోసం రాసిన Java సర్వర్‌తో పోలిస్తే ఇవి చేసిన మార్పులు.
మూలాలు:
[Java SDK 2.2.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP సర్వర్ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP క్లయింట్ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
మరియు [స్పెసిఫికేషన్ చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x శ్రేణిలోని API మార్పుల కోసం, చూడండి
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **APIని ఎంచుకోవడం.** 2025-11-25 కాలంలోని సర్వర్ లెగసీని ఉపయోగిస్తుంది
  `io.modelcontextprotocol.server.McpServer`. ఈ సర్వర్ ఉపయోగించేది
  `io.modelcontextprotocol.modern.server.McpServer`. ప్యాకేజీని
  ఎంచుకోవడం ద్వారా ప్రోటోకాల్‌ను మీరు ఎంచుకుంటారు; ఏదీ ఆటోమేటిక్‌గా మారదు.
- **హ్యాండ్‌షేక్.** ఈ `initialize` మరియు `notifications/initialized` మార్పిడి
  తొలగించబడింది. ఆధునిక సర్వర్ `initialize` ను మద్దతు లేని సంస్కరణ
  లోపంతో తిరస్కరిస్తుంది. క్లయింట్లు కాల్ చేస్తాయి `server/discover`, లేదా నేరుగా అభ్యర్థనను పంపుతాయి.
- **సామర్థ్యాలు మరియు సంస్కరణ.** ఇవి ప్రతి కనెక్షన్‌కు ఒకసారి చర్చించబడేవి. ఇప్పుడు
  ప్రతి అభ్యర్థనలో ఇవి ఉంటాయి `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, మరియు
  `clientInfo`).
- **సెషన్‌లు.** ఇకపై `Mcp-Session-Id` హెడర్ గానీ ప్రతి సెషన్‌కు సంబంధించిన స్థితి గానీ ఉండదు.
  సర్వర్ సెషన్ హెడర్‌ను పంపదు. స్థితి సర్వర్ జారీ చేసిన హ్యాండిల్స్‌లో ఉంటుంది
  అవి కాల్ చేసినవారికి కట్టుబడి ఉంటాయి.
- **HTTP హెడర్‌లు.** క్లయింట్లు పంపేవి `Mcp-Method` మరియు `Mcp-Name`, కాగా సర్వర్
  వాటిని బాడీతో సరిపోలుస్తుంది.
- **కేటలాగ్‌లు.** సర్వర్‌లో నమోదు చేసిన స్పెసిఫికేషన్‌ల స్థానంలో
  మీరు అమలు చేసే రిపాజిటరీలు వస్తాయి; ఉదాహరణకు `McpSyncToolRepository`, కాష్
  సూచనలతో.
- **సర్వర్ నుంచి క్లయింట్‌కు అభ్యర్థనలు.** Sampling, elicitation, roots, మరియు ping స్థానంలో
  వచ్చేవి `input_required` ఫలితాలు. Roots, sampling, మరియు logging నిలిపివేయబడ్డాయి.
  నిలిపివేయబడ్డాయి.

లెగసీ స్టేట్‌లెస్ ఎంపిక (`McpStatelessSyncServer` తో
`HttpServletStatelessServerTransport`) 2026-07-28 ప్రోటోకాల్ కాదు. ఇది ఇప్పటికీ
2025-11-25 మరియు అంతకుముందరి సంస్కరణలను మాట్లాడుతుంది. ఆధునిక
ప్యాకేజీని "ఈ 'ఆధునిక, స్టేట్‌లెస్' ప్రోటోకాల్‌ను
'లెగసీ, స్టేట్‌లెస్' అమలుకు భిన్నంగా గుర్తించడానికి" రూపొందించినట్లు 2.2.0 విడుదల గమనికలు చెబుతున్నాయి. Spring AI 2.1.0ను ఉపయోగిస్తే,
`MODERN` మోడ్‌ను స్పష్టంగా ఎంచుకోండి; లెగసీ డిఫాల్ట్ వల్ల సర్వర్ అనుగుణంగా మారదు
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->