# Javaతో Stateless కోర్

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

డిస్కవరీ, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, స్పష్టమైన హ్యాండిళ్లు, మరియు రెప్లికాల మధ్య
ఆథరైజేషన్‌ను అధికారిక MCP Java SDKతో నేర్చుకోండి. HTTP
[పాఠం మరియు స్థానిక-ఉపయోగానికి మాత్రమే సంబంధించిన గుర్తింపు హెచ్చరికను](../../README.md) మోడ్‌ను అమలు చేయడానికి ముందు చదవండి
.

ఈ పోర్ట్ SDK యొక్క ఆధునిక APIని మాత్రమే ఉపయోగిస్తుంది, `io.modelcontextprotocol.modern`. ఇది
లెగసీ `io.modelcontextprotocol.server` ని ఉపయోగించదు మరియు
`io.modelcontextprotocol.client` ప్యాకేజీలను లేదా Springను ఉపయోగించదు. ఇది Python,
TypeScript, మరియు C# సొల్యూషన్‌ల మాదిరిగానే ప్రవర్తిస్తుంది, అలాగే అదే భాషా-తటస్థ పరీక్షల్లో ఉత్తీర్ణమవుతుంది.

## అవసరాలు మరియు సెటప్

కంపైల్ చేయడానికి Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, మరియు Python 3.13.17 ఉపయోగించండి
ప్రామాణిక లైబ్రరీ టెస్ట్ రన్నర్‌ల కోసం. ఈ డైరెక్టరీలో:

```powershell
mvn -B -ntp clean verify
```

ఇది కంపైల్ అవుతుంది `--release 25`, మూడు JUnit పరీక్షలను నడుపుతుంది, మరియు రెండు
అమలు చేయగల జార్‌లను నిర్మిస్తుంది: `target\server.jar` మరియు `target\client.jar`. కంపైలేషన్‌లో
హెచ్చరికలను లోపాలుగా పరిగణిస్తారు.

పిన్ చేసిన సంస్కరణలు ఇవి:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` అలాగే Jackson 3 JSON
  మ్యాపర్).
- `tomcat-embed-core` 11.0.29, SDKని నడిపే servlet కంటైనర్
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ఇది stderrకు లాగ్ చేస్తుంది, కాబట్టి STDIO శుభ్రంగా ఉంటుంది.
- JUnit 6.1.3.

SDKతో పాటు వచ్చేది `reactor-core` 3.9.0-RC1; ఇదే సంస్కరణను
`mcp-core` 2.2.0 ప్రకటిస్తుంది. ఈ నమూనా దాన్ని ఓవర్‌రైడ్ చేయదు.

సోర్స్ ఫైళ్లు ఇక్కడ ఉన్నాయి `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` లో రెండు టూల్స్ మరియు భాగస్వామ్య బాస్కెట్ స్టోర్ ఉన్నాయి:
  కాల్ చేసే వ్యక్తికి కట్టుబడిన సర్వర్ జారీ చేసిన హ్యాండిళ్లు, 300 సెకన్ల గడువు, మరియు
  100 బాస్కెట్‌ల పరిమితి.
- `StatelessServer.java` STDIOపై ఒక SDKని నడుపుతుంది `McpServer` లేదా `--http`
  గేట్‌వే వెనుక రెండు Tomcat రెప్లికాలను నడుపుతుంది.
- `LocalBoundary.java` Origin, Host, మరియు
  బోధనా టోకెన్ తనిఖీలతో కూడిన servlet ఫిల్టర్. ఇది ట్రాన్స్‌పోర్ట్
  కాంటెక్స్ట్ ద్వారా కాలర్‌ను SDKకి అందిస్తుంది.
- `Gateway.java` ఇది రౌండ్-రాబిన్ HTTP గేట్‌వే; ఇది ప్రతి ప్రతిస్పందనకు `X-Replica` హెడర్‌ను జోడిస్తుంది
  .
- `StatelessClient.java` ఇది SDK క్లయింట్: డిస్కవరీ, మద్దతులేని-వెర్షన్
  ప్రోబ్, కాష్ సూచనలు, మరియు మరో రెప్లికాలో కొనసాగించే హ్యాండిల్.

## అమలు చేయండి

```powershell
java -jar target\client.jar
```

క్లయింట్ ప్రారంభించేది `target\server.jar` STDIO ద్వారా, మరియు ఇది ఇలా ప్రింట్ చేస్తుంది:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

క్లయింట్ రివిజన్‌ను స్థిరపరచి, లెగసీ
ఫాల్‌బ్యాక్ లేకుండా, నిజమైన డిస్కవరీని నిర్వహిస్తుంది.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూ ఉంచండి:

```powershell
java -jar target\server.jar --http
```

ఇది ప్రింట్ చేస్తుంది `{"url":"http://127.0.0.1:8017/mcp"}`. ఉపయోగించండి `--port 0` ఒక
ఖాళీ పోర్ట్‌ను ఎంచుకోవడానికి. మరో టెర్మినల్‌లో:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

ఇలా ఆశించండి `Created on A; continued on B` (లేదా `B` ఆ తర్వాత `A`) మరియు
`Documents: guide`. సర్వర్‌ను ఆపడానికి Ctrl+C నొక్కండి.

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

ఇలా ఆశించండి:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ప్రోటోకాల్ పరీక్ష:** ఐదు పరీక్షలు ఉత్తీర్ణమయ్యాయి.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** లోని మొత్తం తొమ్మిది దశలను మళ్లీ అమలు చేసే ఒక పరీక్ష ఉత్తీర్ణమైంది
  భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్.
- **ఇన్‌స్పెక్టర్:** క్రమంగా జాబితా చేసిన రెండు టూల్స్: `create_basket` ఆ తర్వాత
  `add_document`.

పరీక్షలు వాటి స్వంత సర్వర్‌లను ప్రారంభించి ఆపుతాయి. API మూలాధారం మరియు ఆధారాల
పరిమితులు [పాఠంలో](../../README.md#inspector-and-source-provenance).

## ఇక్కడ Java SDK చేసేవి, చేయనివి

ప్రోటోకాల్ కోర్‌ను SDK నిర్వహిస్తుంది. ఈ నమూనా దీనికోసం దానిపై ఆధారపడుతుంది:

- `server/discover` మరియు ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` ఎన్వలప్. అభ్యర్థనలో
  `_meta` లేకపోతే Invalid Params వస్తుంది (`-32602`). మద్దతు లేని వెర్షన్‌కు
  `-32022`వస్తుంది; మద్దతున్న వెర్షన్‌లు ఇందులో జాబితా చేయబడ్డాయి `data.supported`.
- కాష్ సూచనలు. `ToolsFeature.ofSync` డిఫాల్ట్‌గా `tools/list` అవుతుంది `ttlMs=0` మరియు
  `cacheScope=private`. రిపాజిటరీ టూల్స్‌ను స్థిర క్రమంలో తిరిగి ఇస్తుంది.
- తనిఖీ చేయడం `Mcp-Method` మరియు `Mcp-Name` హెడర్‌లు బాడీతో సరిపోతున్నాయో లేదో, సరిపోకపోతే
  `-32020` ఇవ్వడం.
- ప్రతి టూల్ యొక్క ఇన్‌పుట్
  మరియు అవుట్‌పుట్ స్కీమాలకు వ్యతిరేకంగా టూల్ ఆర్గ్యుమెంట్‌లు, నిర్మిత ఫలితాలను ధృవీకరించడం.
- ద్వారా Host-హెడర్ తనిఖీలు `DefaultServerTransportSecurityValidator`.
- HTTPలో సెషన్ హెడర్ ఉండదు. ప్రతి అభ్యర్థనను విడిగా నిర్వహిస్తారు, కాబట్టి
  గేట్‌వే దాన్ని ఏ రెప్లికాకైనా పంపగలదు.

నమూనా కొన్ని విషయాలను స్వయంగా జోడిస్తుంది; కొన్ని భాగాలు అమలు చేయబడలేదు:

- **Origin ధృవీకరణ.** పాఠం అనుమతించేది `http` Origins మాత్రమే; అవి
  `localhost` లేదా `127.0.0.1`కోసం. ఖాళీ మరియు లూప్‌బ్యాక్ కాని Originsకు 403 వస్తుంది.
- **కాలర్ గుర్తింపు.** బేరర్ టోకెన్ నుంచి కాలర్‌కు మ్యాపింగ్ నమూనా కోడ్; ఇది
  పత్రబద్ధం చేసిన రెండు స్థానిక బోధనా టోకెన్‌లను మాత్రమే అంగీకరిస్తుంది. కాలర్‌ను టూల్స్‌కు అందించే
  `contextExtractor` హుక్‌ను SDK అందిస్తుంది. STDIOలో
  హెడర్‌లు ఉండవు, కాబట్టి కాలర్ `local-process`.
- **మద్దతు లేని వెర్షన్ ప్రోబ్.** SDK క్లయింట్ ఎల్లప్పుడూ తన స్వంత ప్రోటోకాల్
  వెర్షన్‌ను పంపుతుంది. క్లయింట్ `1900-01-01` అభ్యర్థన ఎన్వలప్‌ను చేతితో నిర్మించి
  SDK ట్రాన్స్‌పోర్ట్‌లోని `exchange` మెథడ్ ద్వారా పంపుతుంది.
- **రెప్లికాలు మరియు గేట్‌వే.** రెండు రెప్లికాలు ఒకే JVMలో నడుస్తాయి; అవి బాస్కెట్
  స్టోర్‌ను మరియు అనేక రౌండ్-ట్రిప్‌ల అభ్యర్థన స్థితిని సీల్ చేసే కీని పంచుకుంటాయి. వేర్వేరు
  ప్రాసెస్‌ల సమూహానికి డేటాబేస్, కాన్ఫిగర్ చేసిన భాగస్వామ్య కీ అవసరం. ఈ
  గేట్‌వే నమూనా కోడ్, SDKలో భాగం కాదు.
- **పరీక్షించనివి.** అనేక రౌండ్-ట్రిప్‌ల అభ్యర్థనలు (`input_required`),
  `subscriptions/listen`మరియు రిసోర్స్‌లకు SDK మద్దతు ఇస్తుంది, కానీ అవి
  ఈ పాఠంలో ఉపయోగించబడవు, అందువల్ల పరీక్షలు వాటిని తనిఖీ చేయవు.
- **మద్దతు లేదు.** Java SDK 2.2.0లో Tasks ఎక్స్‌టెన్షన్‌కు మద్దతు లేదు
  ([సర్వర్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [క్లయింట్](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ఈ నమూనా ఎక్స్‌టెన్షన్ మద్దతు ఉందని చెప్పడం లేదు.
- **API స్థిరత్వం.** 3.0 వరకు చిన్న విడుదలల్లో ఆధునిక API మారవచ్చు.
- **తాత్కాలిక డైరెక్టరీలు.** Tomcat కింద ఖాళీ తాత్కాలిక డైరెక్టరీలను సృష్టిస్తుంది
  `%TEMP%\mcp-for-beginners-17-java`. ఒకసారి అమలు చేసిన తర్వాత వాటిని తొలగించవచ్చు.

## మైగ్రేషన్‌లో తేడాలు

2025-11-25 రివిజన్ కోసం రాసిన Java సర్వర్‌తో పోలిస్తే చేసిన మార్పులు ఇవి.
మూలాలు:
[Java SDK 2.2.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP సర్వర్ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP క్లయింట్ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
మరియు [స్పెసిఫికేషన్ చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x శ్రేణిలోని API మార్పుల కోసం చూడండి
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **APIని ఎంచుకోవడం.** 2025-11-25 కాలం నాటి సర్వర్ లెగసీ
  `io.modelcontextprotocol.server.McpServer`ని ఉపయోగిస్తుంది. ఈ సర్వర్ ఉపయోగించేది
  `io.modelcontextprotocol.modern.server.McpServer`. ప్యాకేజీని
  ఎంచుకోవడం ద్వారా మీరు ప్రోటోకాల్‌ను ఎంచుకుంటారు; ఏదీ స్వయంచాలకంగా మారదు.
- **హ్యాండ్‌షేక్.** మరియు `initialize` మార్పిడి `notifications/initialized` తొలగించబడింది. ఆధునిక సర్వర్
  ను మద్దతు లేని వెర్షన్‌తో తిరస్కరిస్తుంది `initialize` లోపం. క్లయింట్లు
  ను పిలుస్తాయి `server/discover`లేదా నేరుగా అభ్యర్థనను పంపుతాయి.
- **సామర్థ్యాలు మరియు వెర్షన్.** ఇవి ఒకప్పుడు ప్రతి కనెక్షన్‌కు ఒక్కసారి చర్చించబడేవి. ఇప్పుడు
  ప్రతి అభ్యర్థనలో ఇవి ఉంటాయి `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, మరియు
  `clientInfo`).
- **సెషన్‌లు.** ఏదీ లేదు `Mcp-Session-Id` హెడర్, అలాగే ప్రతి సెషన్‌కు సంబంధించిన స్థితి కూడా లేదు.
  సర్వర్ సెషన్ హెడర్‌ను పంపదు. స్థితి సర్వర్ జారీ చేసిన హ్యాండిళ్లలో ఉంటుంది
  అవి కాలర్‌కు కట్టుబడి ఉంటాయి.
- **HTTP హెడర్‌లు.** క్లయింట్లు పంపుతాయి `Mcp-Method` మరియు `Mcp-Name`, అలాగే సర్వర్
  వాటిని బాడీతో సరిపోల్చి తనిఖీ చేస్తుంది.
- **క్యాటలాగ్‌లు.** సర్వర్‌లో నమోదు చేసిన స్పెసిఫికేషన్‌ల స్థానంలో
  మీరు అమలు చేసే రిపాజిటరీలు ఉంటాయి; ఉదాహరణకు `McpSyncToolRepository`, కాష్
  సూచనలతో.
- **సర్వర్ నుంచి క్లయింట్‌కు అభ్యర్థనలు.** Sampling, elicitation, roots, మరియు ping స్థానంలో
  ఉన్నాయి `input_required` ఫలితాలు. Roots, sampling, మరియు logging నిలిపివేతకు గురయ్యాయి.
  .

లెగసీ stateless ఎంపిక (`McpStatelessSyncServer` తో
`HttpServletStatelessServerTransport`) 2026-07-28 ప్రోటోకాల్ కాదు. ఇది ఇప్పటికీ
2025-11-25 మరియు అంతకుముందు రివిజన్‌లతో మాట్లాడుతుంది. ఆధునిక
ప్రోటోకాల్‌ను
లెగసీ stateless అమలు నుంచి వేరు చేయడానికి ఈ ప్యాకేజీ ఉందని 2.2.0 విడుదల గమనికలు చెబుతున్నాయి. Spring AI 2.1.0 ఉపయోగిస్తే,
`MODERN` మోడ్‌ను స్పష్టంగా ఎంచుకోండి; లెగసీ డిఫాల్ట్ సర్వర్‌ను దీనికి అనుగుణంగా మార్చదు
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->