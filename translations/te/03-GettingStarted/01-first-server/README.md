# MCPతో ప్రారంభించడం

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **ప్రణాళిక అంచనా:** 45–90 నిమిషాలు, సెటప్ సమయం మినహా.
**ముందస్తు అవసరం:** [ప్రాథమిక భావనలు](../../01-CoreConcepts/README.md) మరియు ప్రాథమిక
మీరు ఎంచుకున్న భాషలో ప్రోగ్రామింగ్.

**అభ్యాస క్రమం:** [మునుపటి: ప్రాథమిక భావనలు](../../01-CoreConcepts/README.md) |
[తర్వాత: క్లయింట్‌ను సృష్టించడం](../02-client/README.md).

Model Context Protocolతో మీ తొలి అడుగులకు స్వాగతం (MCP)! మీరు MCPకు కొత్తవారైనా లేదా మీ అవగాహనను మరింత పెంచుకోవాలనుకున్నా, ఈ మార్గదర్శి అవసరమైన సెటప్ మరియు అభివృద్ధి ప్రక్రియలో మీకు తోడ్పడుతుంది. AI మోడళ్లు మరియు అప్లికేషన్‌ల మధ్య సులభమైన అనుసంధానాన్ని MCP ఎలా సాధ్యం చేస్తుందో తెలుసుకుంటారు; MCP ఆధారిత పరిష్కారాలను రూపొందించి పరీక్షించడానికి మీ వాతావరణాన్ని త్వరగా ఎలా సిద్ధం చేసుకోవాలో నేర్చుకుంటారు.

> సారాంశం; మీరు AI యాప్‌లను నిర్మిస్తే, మీ LLMకు సాధనాలు, ఇతర వనరులను జోడించవచ్చని మీకు తెలుసు (పెద్ద భాషా మోడల్), తద్వారా LLM మరింత సమాచారవంతమవుతుంది. అయితే ఆ సాధనాలు, వనరులను సర్వర్‌లో ఉంచితే, యాప్ మరియు సర్వర్ సామర్థ్యాలను/LLM లేకుండానే

## అవలోకనం

ఈ పాఠం ప్రాథమిక MCP సర్వర్‌ను నిర్మించి పరీక్షించే విధానాన్ని మీకు చూపుతుంది.
తదుపరి పాఠంలో దానికి అనుసంధానమయ్యే క్లయింట్‌ను పరిచయం చేస్తుంది.

Model Context Protocol (MCP) అనేది అప్లికేషన్‌లు LLMలకు సందర్భాన్ని అందించే విధానాన్ని ప్రమాణీకరించే ఓపెన్ ప్రోటోకాల్. AI అప్లికేషన్‌ల కోసం MCPని USB-C పోర్ట్‌లా భావించండి — AI మోడళ్లను వేర్వేరు డేటా మూలాలు, సాధనాలకు అనుసంధానించడానికి ఇది ఒక ప్రమాణిత మార్గాన్ని అందిస్తుంది.

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- Cలో MCP కోసం అభివృద్ధి వాతావరణాలను సెటప్ చేయడం#, Java, Python, TypeScript, మరియు Rust
- భాషకు ప్రత్యేకమైన సాధనాలు, వనరులతో స్థానిక MCP సర్వర్‌ను నిర్మించడం
- సర్వర్‌ను పరీక్షించి, సాధారణ సెటప్ సమస్యలను పరిష్కరించడం

## మీ MCP వాతావరణాన్ని సెటప్ చేయడం

MCPతో పని ప్రారంభించే ముందు, మీ అభివృద్ధి వాతావరణాన్ని సిద్ధం చేసుకుని, ప్రాథమిక పని విధానాన్ని అర్థం చేసుకోవడం ముఖ్యం. MCPతో సజావుగా ప్రారంభించేందుకు అవసరమైన ప్రారంభ సెటప్ దశలను ఈ విభాగం వివరిస్తుంది.

### ముందస్తు అవసరాలు

MCP అభివృద్ధిని ప్రారంభించే ముందు, మీ వద్ద ఇవి ఉన్నాయని నిర్ధారించుకోండి:

- **అభివృద్ధి వాతావరణం**: మీరు ఎంచుకున్న భాష కోసం (C#, Java, Python, TypeScript, లేదా Rust)
- **IDE/ఎడిటర్**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, లేదా ఏదైనా ఆధునిక కోడ్ ఎడిటర్
- **ప్యాకేజీ నిర్వాహకాలు**: NuGet, Maven/Gradle, pip, npm/yarn, లేదా Cargo
- **API కీలు**: స్థానిక సర్వర్‌కు అవసరం లేదు. AIని పిలిచే ఉదాహరణలకు
  సేవా కీ అవసరం కావచ్చు; దాన్ని ఎప్పుడూ సోర్స్ కంట్రోల్‌లో కమిట్ చేయవద్దు.

## ప్రాథమిక MCP సర్వర్ నిర్మాణం

సాధారణంగా MCP సర్వర్‌లో ఇవి ఉంటాయి:

- **సర్వర్ కాన్ఫిగరేషన్**: పోర్ట్, ప్రామాణీకరణ, ఇతర సెట్టింగ్‌లను సెటప్ చేయడం
- **వనరులు**: LLMలకు అందుబాటులో ఉంచే డేటా, సందర్భం
- **సాధనాలు**: మోడళ్లు పిలవగల కార్యాచరణలు
- **ప్రాంప్ట్‌లు**: వచనాన్ని రూపొందించడానికి లేదా నిర్మించడానికి టెంప్లేట్‌లు

ఈ అభ్యాసంలో, మీరు సర్వర్‌ను సృష్టించి, ఒక సాధనాన్ని నమోదు చేసి, దాన్ని ప్రారంభించి
అభ్యర్థనలను నిర్వహిస్తారు. TypeScript ఉదాహరణలో ఒక గ్రీటింగ్ వనరును కూడా నమోదు చేస్తారు
అలాగే కోడ్ సమీక్ష ప్రాంప్ట్‌ను కూడా.

### ఒక అభ్యర్థన, ప్రతిస్పందన ఎలా ఉంటాయి

SDK మీ కోసం JSON-RPC ఎన్వలప్‌ను రూపొందిస్తుంది. అయినా, లాగ్‌లు లేదా Inspector ట్రేస్‌లను చదివేటప్పుడు దాన్ని గుర్తించడం ఉపయోగకరం. ఇక్కడ
మీరు రూపొందించబోయే సాధనం కోసం ఒక `tools/call` అభ్యర్థన ఉంది; దాని తర్వాత దాని ఫలితం ఉంటుంది. దీని నిర్మాణం
`add` కోర్సులోని
భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్‌తో సరిపోతుంది [భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| ఫీల్డ్ | దాని అర్థం |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 ఫ్రేమింగ్. క్లయింట్ అభ్యర్థనను గుర్తించగలిగేలా ప్రతిస్పందనలో దాని `id` ను తిరిగి పంపుతుంది. మళ్లీ ప్రయత్నించినప్పుడు కొత్త `id`. |
| `method`, `params.name`, `params.arguments` | ఏం చేయాలి: ఈ ఆర్గ్యుమెంట్‌లతో `add` సాధనాన్ని పిలవండి. |
| `_meta` › `protocolVersion` | ప్రతి అభ్యర్థనలో తప్పనిసరి. వెర్షన్‌కు మద్దతు లేకపోతే సర్వర్ `-32022` అని సమాధానమిస్తుంది. |
| `_meta` › `clientCapabilities` | ఖాళీగా ఉన్నప్పటికీ ప్రతి అభ్యర్థనలో తప్పనిసరి. మునుపటి అభ్యర్థనల నుంచి సామర్థ్యాలను సర్వర్‌లు ఊహించకూడదు. |
| `_meta` › `clientInfo` | ఐచ్ఛికం. క్లయింట్లు దీన్ని పంపడం మంచిది. ఇది స్వయంగా తెలిపిన, ధృవీకరించని సమాచారం కాబట్టి భద్రతా నిర్ణయాల కోసం సర్వర్‌లు దీన్ని ఉపయోగించకూడదు. ఆధారాలు ఇక్కడ కాకుండా HTTP `Authorization` హెడర్ వంటి ట్రాన్స్‌పోర్ట్‌లో పంపాలి. |
| `result.resultType` | 2026-07-28 ఫలితాల్లో తప్పనిసరి. `complete` అంటే ఇదే తుది సమాధానం. |
| `result.content` | సాధనం అవుట్‌పుట్. విఫలమైన సాధన కాల్ కూడా ఫలితమే; అందులో `isError: true`. |
| `result._meta` › `serverInfo` | ఉంటుంది. ఐచ్ఛికం. సర్వర్‌లు దీన్ని పంపడం మంచిది; ఇది `clientInfo`. |

లాగా స్వయంగా తెలిపిన సమాచారం. ఈ అభ్యర్థనకు ముందు `initialize` హ్యాండ్‌షేక్ లేదు, సెషన్ ID కూడా లేదు: ప్రతి
అభ్యర్థనలో దాని స్వంత వెర్షన్, సామర్థ్యాలు ఉంటాయి. HTTP ద్వారా పంపినప్పుడు, అదే విలువలు
లో కూడా ప్రతిబింబిస్తాయి `Mcp-Method`, `Mcp-Name`, మరియు `MCP-Protocol-Version`
హెడర్‌లను మీరు [HTTP స్ట్రీమింగ్](../06-http-streaming/README.md).
లో తెలుసుకుంటారు. ప్రతి అభ్యర్థనకు సంబంధించిన ఫీల్డ్‌ల పూర్తి జాబితా కోసం, చూడండి
[సాధారణ ఫీల్డ్‌లు: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## పరీక్ష, డీబగ్గింగ్

మీ MCP సర్వర్‌ను పరీక్షించడం ప్రారంభించే ముందు, అందుబాటులో ఉన్న సాధనాలు, డీబగ్గింగ్ కోసం ఉత్తమ పద్ధతులను అర్థం చేసుకోవడం ముఖ్యం. సమర్థవంతమైన పరీక్ష వల్ల మీ సర్వర్ ఆశించిన విధంగా పనిచేస్తుందని నిర్ధారించుకోవచ్చు; సమస్యలను త్వరగా గుర్తించి పరిష్కరించవచ్చు. మీ MCP అమలును ధృవీకరించడానికి సిఫారసు చేసిన పద్ధతులను ఈ విభాగం వివరిస్తుంది.

మీ సర్వర్‌లను పరీక్షించి డీబగ్ చేయడంలో MCP ఈ సాధనాలను అందిస్తుంది:

- **Inspector సాధనం**, ఈ గ్రాఫికల్ ఇంటర్‌ఫేస్ ద్వారా మీ సర్వర్‌కు కనెక్ట్ అయి, దాని సాధనాలు, ప్రాంప్ట్‌లు, వనరులను పరీక్షించవచ్చు.
- **curl**, curl లేదా HTTP ఆదేశాలను సృష్టించి అమలు చేయగల ఇతర క్లయింట్‌ల వంటి కమాండ్-లైన్ సాధనంతో కూడా మీ సర్వర్‌కు కనెక్ట్ కావచ్చు.

### MCP Inspectorను ఉపయోగించడం

ది [MCP Inspector](https://github.com/modelcontextprotocol/inspector) అనేది ఈ పనులకు తోడ్పడే దృశ్య పరీక్షా సాధనం:

1. **సర్వర్ సామర్థ్యాలను కనుగొనడం**: అందుబాటులో ఉన్న వనరులు, సాధనాలు, ప్రాంప్ట్‌లను స్వయంచాలకంగా గుర్తించడం
2. **సాధనాల అమలును పరీక్షించడం**: వేర్వేరు పారామీటర్‌లను ప్రయత్నించి, ప్రతిస్పందనలను వెంటనే చూడడం
3. **సర్వర్ మెటాడేటాను చూడడం**: సర్వర్ సమాచారం, స్కీమాలు, కాన్ఫిగరేషన్‌లను పరిశీలించడం

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

బిల్డ్ చేసిన [TypeScript పరిష్కారం](./solution/typescript/README.md).
Inspectorలో ఆధునిక ప్రోటోకాల్ యుగాన్ని ఎంచుకుని, సర్వర్‌కు కనెక్ట్ అయి
దాని సాధనాలను జాబితా చేయండి. మీ npm రిజిస్ట్రీలో వెర్షన్ 2.18.0 అందుబాటులో లేకపోతే, చూడండి
లోని [Inspector పాఠం](../13-mcp-inspector/README.md#installation) లో ఉన్న
అధికారిక విడుదలకు ప్రత్యామ్నాయం కోసం.

ఈ పాత Inspector 0.8.0 స్క్రీన్‌షాట్ కనెక్ట్ అయిన stdio సర్వర్‌ను చూపిస్తుంది:
ఆకుపచ్చ రంగులోని **కనెక్ట్ అయింది** సూచిక కనిపిస్తుంది. దీని లేఅవుట్, ట్యాబ్‌లు
Inspector 2.18.0కు సూచనగా ఉపయోగించరాదు.

![కనెక్ట్ అయిన stdio సర్వర్‌, ఆకుపచ్చ కనెక్ట్ అయింది సూచికను చూపిస్తున్న Inspector 0.8.0.](../../../../translated_images/te/connected.73d1e042c24075d3.webp)

## సాధారణ సెటప్ సమస్యలు, పరిష్కారాలు

| సమస్య | సాధ్యమైన పరిష్కారం |
|-------|-------------------|
| కనెక్షన్ నిరాకరించబడింది | సర్వర్ నడుస్తోందో, పోర్ట్ సరైనదో తనిఖీ చేయండి |
| సాధనం అమలులో లోపాలు | పారామీటర్ ధృవీకరణ, లోప నిర్వహణను సమీక్షించండి |
| ప్రామాణీకరణ విఫలమైంది | API కీలు, అనుమతులను ధృవీకరించండి |
| స్కీమా ధృవీకరణ లోపాలు | పారామీటర్‌లు నిర్వచించిన స్కీమాకు సరిపోతున్నాయని నిర్ధారించుకోండి |
| సర్వర్ ప్రారంభం కావడం లేదు | పోర్ట్ ఘర్షణలు లేదా అవసరమైన డిపెండెన్సీలు లేవేమో తనిఖీ చేయండి |
| CORS లోపాలు | వేర్వేరు మూలాల అభ్యర్థనల కోసం సరైన CORS హెడర్‌లను కాన్ఫిగర్ చేయండి |
| ప్రామాణీకరణ సమస్యలు | టోకెన్ చెల్లుబాటు, అనుమతులను ధృవీకరించండి |

## స్థానిక అభివృద్ధి

స్థానిక అభివృద్ధి కోసం, క్లయింట్ సర్వర్‌ను సబ్‌ప్రాసెస్‌గా ప్రారంభించి
ప్రామాణిక ఇన్‌పుట్, అవుట్‌పుట్ ద్వారా సందేశాలను మార్పిడి చేసుకోవచ్చు (stdio)లో.
[TypeScript పరిష్కారం](./solution/typescript/README.md) దీన్ని ఎలా నిర్మించాలో వివరిస్తుంది
మరియు అమలు చేయాలో కూడా. ఇది stdinలో MCP సందేశాల కోసం వేచి ఉంటుంది; HTTP పోర్ట్‌ను తెరవదు;
బ్రౌజర్ URLతో దీనికి కనెక్ట్ అవ్వడానికి ప్రయత్నించవద్దు.

## మీ మొదటి MCP సర్వర్‌ను నిర్మించడం

మనం [ప్రాథమిక భావనలను](../../01-CoreConcepts/README.md) మునుపటి పాఠంలో చూశాం; ఇప్పుడు ఆ జ్ఞానాన్ని ఆచరణలో పెట్టే సమయం.

### సర్వర్ ఏమి చేయగలదు

కోడ్ రాయడం ప్రారంభించే ముందు, సర్వర్ ఏమి చేయగలదో మరోసారి గుర్తుచేసుకుందాం:

ఉదాహరణకు, MCP సర్వర్:

- స్థానిక ఫైళ్లు, డేటాబేస్‌లను యాక్సెస్ చేయగలదు
- రిమోట్ APIలకు కనెక్ట్ కావచ్చు
- గణనలను చేయగలదు
- ఇతర సాధనాలు, సేవలతో అనుసంధానమవగలదు
- పరస్పర చర్య కోసం వినియోగదారు ఇంటర్‌ఫేస్‌ను అందించగలదు

సరే, ఇప్పుడు సర్వర్‌తో ఏమి చేయవచ్చో తెలుసుకున్నాం; కోడ్ రాయడం ప్రారంభిద్దాం.

## అభ్యాసం: సర్వర్‌ను సృష్టించడం

ఒక భాషను ఎంచుకుని, ప్రతి దశలో దానికి సంబంధించిన విభాగాన్ని అనుసరించండి. సర్వర్‌ను సృష్టించడానికి:

- MCP SDKను ఇన్‌స్టాల్ చేయండి.
- ప్రాజెక్ట్‌ను సృష్టించి, దాని నిర్మాణాన్ని సెటప్ చేయండి.
- సర్వర్ కోడ్ రాయండి.
- సర్వర్‌ను పరీక్షించండి.

### -1- ప్రాజెక్ట్‌ను సృష్టించండి

#### TypeScript

రివిజన్ కంట్రోల్‌లో ఉన్న [TypeScript పరిష్కారాన్ని](solution/typescript/README.md)ఉపయోగించండి లేదా కొత్త ES మాడ్యూల్ ప్రాజెక్ట్‌ను సృష్టించండి:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java కోసం, Spring Boot ప్రాజెక్ట్‌ను సృష్టించండి:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip ఫైల్‌ను వెలికితీయండి:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

కింది పూర్తి కాన్ఫిగరేషన్‌ను మీ *pom.xml* ఫైల్‌కు జోడించండి:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

రివిజన్ కంట్రోల్‌లో ఉన్న నమూనా Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0, మరియు Java 25ను ఉపయోగిస్తుంది. Snapshot లేదా milestone రిపాజిటరీలు అవసరం లేదు.

స్వతంత్ర ఆధునిక ప్రోటోకాల్‌ను ఎంచుకుని, దాన్ని ఇక్కడ అందించండి `/mcp`, లో
*src/main/resources/application.properties*. ట్రాన్స్‌పోర్ట్
డిఫాల్ట్‌పై ఆధారపడవద్దు; పాత సెషన్ ఆధారిత Streamable HTTP విధానాన్ని ప్రత్యామ్నాయంగా ఉపయోగించవద్దు:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

స్థానిక HTTP సర్వర్ కోసం, రివిజన్ కంట్రోల్‌లో ఉన్న
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ను మీ ప్రాజెక్ట్‌లో అదే ప్యాకేజీ మార్గానికి కాపీ చేయండి. ఇది లోకల్ లూప్‌బ్యాక్ యాక్సెస్ కోసం Host, Origin హెడర్‌లను ధృవీకరిస్తుంది.
ఈ సర్వర్ స్థానిక ఉదాహరణ మాత్రమే; ఇది సురక్షితమైన రిమోట్
డిప్లాయ్‌మెంట్ కాదు.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- డిపెండెన్సీలను జోడించండి

ఇప్పుడు మీ ప్రాజెక్ట్ సృష్టించారు కాబట్టి, తర్వాత డిపెండెన్సీలను జోడిద్దాం:

#### TypeScript

Node.js 26.14.0 LTSను ఉపయోగించండి. పాత ఏకీకృత ప్యాకేజీని కాకుండా, విభజించిన SDKను ఇన్‌స్టాల్ చేయండి:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS లేదా Linuxలో, వాతావరణాన్ని యాక్టివేట్ చేయడానికి `source venv/bin/activate`
బదులుగా దీన్ని ఉపయోగించండి.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- ప్రాజెక్ట్ ఫైళ్లను సృష్టించండి

#### TypeScript

ఈ [పరిష్కార ప్యాకేజీలో](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) పునరుత్పత్తి చేయగల lockfile, బిల్డ్ స్క్రిప్ట్‌లు ఉన్నాయి. దాని `tsconfig.json`ను ఉపయోగించండి, `src/index.ts`ను సృష్టించి, దీనితో బిల్డ్ చేయండి `npm run build`.

#### Python

మీ ఎడిటర్‌లో *server.py* అనే పేరుతో ఫైల్‌ను సృష్టించండి.

#### .NET

అవసరమైన NuGet ప్యాకేజీలను ఇన్‌స్టాల్ చేయండి (ఈ పాఠం .NET 10 SDKను ఉపయోగిస్తుంది):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot ప్రాజెక్ట్‌లలో, ప్రాజెక్ట్ నిర్మాణం స్వయంచాలకంగా సృష్టించబడుతుంది.

#### Rust

Rustలో, *src/main.rs* మీరు దీన్ని అమలు చేసినప్పుడు, ఫైల్ డిఫాల్ట్‌గా సృష్టించబడుతుంది `cargo init`. ఫైల్‌ను తెరిచి, అందులోని డిఫాల్ట్ కోడ్‌ను తొలగించండి.

### -4- సర్వర్ కోడ్‌ను సృష్టించండి

#### TypeScript

ఆధునిక సర్వర్, సర్వింగ్ ఎంట్రీలను దిగుమతి చేసుకోండి. రిజిస్ట్రేషన్‌లను ఒక ఫ్యాక్టరీలో ఉంచండి; సర్వింగ్ ఎంట్రీ డిస్కవరీ, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, వైర్ ఫలిత ఫీల్డ్‌లను జోడిస్తుంది.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java కోసం, ప్రధాన సర్వర్ భాగాలను సృష్టించండి. ముందుగా, ప్రధాన అప్లికేషన్ క్లాస్‌ను సవరించండి:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

క్యాల్క్యులేటర్ సేవను సృష్టించండి *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ఐచ్ఛిక Java డయాగ్నస్టిక్ భాగాలు</summary>

ఈ చేర్పులు ప్రొడక్షన్ కోసం సర్వర్‌ను సురక్షితం చేయవు
; రిమోట్ డిప్లాయ్‌మెంట్‌కు అదనపు నియంత్రణలు అవసరం.

స్టార్టప్ కాన్ఫిగరేషన్‌ను సృష్టించండి *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

హెల్త్ కంట్రోలర్‌ను సృష్టించండి *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

ఎక్సెప్షన్ హ్యాండ్లర్‌ను సృష్టించండి *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

అనుకూల బ్యానర్‌ను సృష్టించండి *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

కింది కోడ్‌ను *src/main.rs* ఫైల్ ఎగువన చేర్చండి. ఇది మీ MCP సర్వర్‌కు అవసరమైన లైబ్రరీలు, మాడ్యూళ్లను దిగుమతి చేస్తుంది.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

కాలిక్యులేటర్ సర్వర్ రెండు సంఖ్యలను కలిపే సరళమైన సర్వర్‌గా ఉంటుంది. కాలిక్యులేటర్ అభ్యర్థనను సూచించడానికి ఒక struct‌ను సృష్టిద్దాం.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

తర్వాత, కాలిక్యులేటర్ సర్వర్‌ను సూచించడానికి ఒక struct‌ను సృష్టించండి. టూల్‌లను నమోదు చేయడానికి ఉపయోగించే టూల్ రౌటర్‌ను ఈ struct కలిగి ఉంటుంది.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ఇప్పుడు, మనం `Calculator` struct‌ను అమలు చేసి సర్వర్‌కు కొత్త instance‌ను సృష్టించవచ్చు; అలాగే సర్వర్ సమాచారం అందించడానికి సర్వర్ హ్యాండ్లర్‌ను అమలు చేయవచ్చు.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

చివరగా, సర్వర్‌ను ప్రారంభించడానికి main ఫంక్షన్‌ను అమలు చేయాలి. ఈ ఫంక్షన్ `Calculator` struct యొక్క instance‌ను సృష్టించి, ప్రామాణిక ఇన్‌పుట్/అవుట్‌పుట్ ద్వారా దాన్ని అందిస్తుంది.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

సర్వర్ ఇప్పుడు తన గురించి ప్రాథమిక సమాచారాన్ని అందించడానికి సిద్ధంగా ఉంది. తర్వాత, కూడిక చేసే టూల్‌ను జోడిస్తాం.

### -5- టూల్ మరియు రిసోర్స్‌ను జోడించడం

కింది కోడ్‌ను జోడించి, టూల్ మరియు రిసోర్స్‌ను చేర్చండి:

#### TypeScript

ఫ్యాక్టరీలో, పూర్తి స్కీమాతో ఒక టూల్‌ను మరియు రిసోర్స్ టెంప్లేట్‌ను నమోదు చేయండి:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

టూల్ ఫలితాల్లో `content`; రిసోర్స్ ఫలితాల్లో `contents`ఉంటాయి. SDK `resultType: "complete"` వైర్ బౌండరీ వద్ద జోడిస్తుంది.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

ముందరి కోడ్‌లో మనం:

- ఒక టూల్‌ను నిర్వచించాం `add` ఇది పారామీటర్లను తీసుకుంటుంది `a` మరియు `b`రెండూ పూర్ణాంకాలు.
- పేరుతో ఒక రిసోర్స్‌ను సృష్టించాం `greeting` ఇది పారామీటర్‌ను తీసుకుంటుంది `name`.

#### .NET

దీన్ని మీ Program.cs ఫైల్‌కు జోడించండి:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

మునుపటి దశలోనే టూల్‌లు సృష్టించబడ్డాయి.

#### Rust

లోపల కొత్త టూల్‌ను జోడించండి `impl Calculator` బ్లాక్‌లో:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- తుది కోడ్

సర్వర్ ప్రారంభించడానికి అవసరమైన చివరి కోడ్‌ను జోడిద్దాం:

#### TypeScript

పాత కనెక్షన్‌ను చేతితో అమర్చే బదులు ఫ్యాక్టరీని అందించండి. పూర్తి `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

కింది కంటెంట్‌తో Program.cs ఫైల్‌ను సృష్టించండి:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

మీ పూర్తి ప్రధాన అప్లికేషన్ క్లాస్ ఇలా ఉండాలి:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust సర్వర్ కోసం తుది కోడ్ ఇలా ఉండాలి:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- సర్వర్‌ను పరీక్షించడం

కింది ఆదేశంతో సర్వర్‌ను ప్రారంభించండి:

#### TypeScript

క్లయింట్‌ను కనెక్ట్ చేసే ముందు బిల్డ్ చేయండి:

```sh
npm run build
```

`npm start` stdinలో JSON-RPC కోసం వేచి ఉంటుంది. సాధారణంగా క్లయింట్ లేదా Inspector ఈ ప్రాసెస్‌ను స్వయంగా ప్రారంభిస్తుంది.

#### Python

```sh
mcp run server.py
```

సర్వర్ stdio ద్వారా క్లయింట్ కోసం వేచి ఉంటుంది. ప్రారంభించే ముందు Ctrl+Cతో దీన్ని ఆపండి
Inspector‌ను, ఇది తన సొంత సర్వర్ ప్రాసెస్‌ను ప్రారంభిస్తుంది.

#### .NET

ప్రాజెక్ట్ డైరెక్టరీ నుంచి:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

సర్వర్‌ను ఫార్మాట్ చేసి అమలు చేయడానికి కింది ఆదేశాలను రన్ చేయండి:

```sh
cargo fmt
cargo run
```

### -8- Inspector‌ను ఉపయోగించి రన్ చేయడం

Inspector అనేది మీ సర్వర్‌ను ప్రారంభించి, దానితో పరస్పరం చర్యలు జరిపేలా చేసే గొప్ప సాధనం. దీని ద్వారా సర్వర్ సరిగ్గా పనిచేస్తుందో పరీక్షించవచ్చు. దీన్ని ప్రారంభిద్దాం:

> [!NOTE]
> మీ నిర్దిష్ట రన్‌టైమ్‌తో సర్వర్‌ను అమలు చేసే ఆదేశం అందులో ఉన్నందున, "command" ఫీల్డ్‌లో ఇది భిన్నంగా కనిపించవచ్చు/

#### TypeScript

ఆధునిక డిస్కవరీని ప్రారంభించి Inspector 2.18.0ను రన్ చేయండి:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ప్రోటోకాల్ యుగాన్ని ఎంచుకోండి **ఆధునిక** అనే దానిని Inspector UIలో కూడా ఎంచుకోండి. క్లయింట్ తప్పనిసరిగా `2026-07-28`ను పిన్ చేయాలి; SDK క్లయింట్ డిఫాల్ట్ లెగసీ.

#### Python

కలిగిన డైరెక్టరీ నుంచి `server.py`ను, పిన్ చేసిన Inspector‌ను ప్రారంభించండి:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

స్క్రిప్ట్‌లను అమలు చేయడానికి ఆదేశాలు, ఆర్గ్యుమెంట్‌లను కాన్ఫిగర్ చేసే టూల్ లేదా IDEని మీరు ఉపయోగిస్తుంటే, 
తప్పకుండా సెట్ చేయండి `python` ఫీల్డ్‌లో `Command` మరియు `server.py` గా `Arguments`గా. దీనివల్ల స్క్రిప్ట్ సరిగ్గా రన్ అవుతుంది.

#### .NET

ప్రాజెక్ట్ డైరెక్టరీ నుంచి:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

మీ కాలిక్యులేటర్ సర్వర్ రన్ అవుతోందని నిర్ధారించుకుని, ఆపై Inspector‌ను ప్రారంభించండి:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector వెబ్ ఇంటర్‌ఫేస్‌లో:

1. ట్రాన్స్‌పోర్ట్ రకంగా "Streamable HTTP"ని ఎంచుకోండి
2. URLని ఇలా సెట్ చేయండి: `http://127.0.0.1:8080/mcp`
3. "Connect"పై క్లిక్ చేయండి

కింది పాత Inspector 0.10.2 స్క్రీన్‌షాట్ టూల్ ఫలితాన్ని చూపుతుంది. ఇది
ప్రస్తుత Java సెటప్‌లోని ట్రాన్స్‌పోర్ట్ కాదు; పాతబడిన HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను చూపిస్తుంది.

![పాత HTTP+SSE ద్వారా డివైడ్ ఫలితాన్ని చూపిస్తున్న Inspector 0.10.2.](../../../../translated_images/te/tool.163d33e3ee307e20.webp)

తర్వాత, సర్వర్‌తో పరస్పరం చర్యలు జరపండి.

తదుపరి రెండు స్క్రీన్‌షాట్‌లు వేరే stdio సర్వర్‌తో Inspector 0.8.0ని చూపిస్తాయి.
అవి కనెక్షన్ స్థితిని మాత్రమే చూపిస్తాయి; Java కాన్ఫిగరేషన్‌ను లేదా
ప్రస్తుత Inspector లేఅవుట్‌ను చూపించవు.

![కనెక్ట్ కాని stdio సర్వర్, Connect బటన్‌ను చూపిస్తున్న Inspector 0.8.0.](../../../../translated_images/te/connect.141db0b2bd05f096.webp)

1. సర్వర్‌కు కనెక్ట్ చేయండి. దిగువనున్న పాత స్క్రీన్‌షాట్‌లో ఆకుపచ్చ
   **కనెక్ట్ అయింది** సూచిక కనిపిస్తుంది.

   ![కనెక్ట్ అయిన stdio సర్వర్, ఆకుపచ్చ Connected సూచికను చూపిస్తున్న Inspector 0.8.0.](../../../../translated_images/te/connected.73d1e042c24075d3.webp)

1. ఎంచుకోండి **టూల్స్**, టూల్‌లను జాబితా చేయడానికి, ఎంచుకోండి `add`, ఆపై పారామీటర్ విలువలను నమోదు చేయండి.

   కింద ఉన్న పాత stdio స్క్రీన్‌షాట్ ఒక `add` ఫలితాన్ని చూపిస్తుంది:

   ![7, 9 అనే ఇన్‌పుట్‌లు, 16 అనే ఫలితాన్ని చూపిస్తున్న Inspector 0.8.0.](../../../../translated_images/te/ran-tool.a5a6ee878c1369ec.webp)

అభినందనలు, మీరు మీ మొదటి సర్వర్‌ను సృష్టించి అమలు చేశారు!

#### Rust

MCP Inspector CLIతో Rust సర్వర్‌ను అమలు చేయడానికి, కింది ఆదేశాన్ని ఉపయోగించండి:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### అధికారిక SDKలు

MCP అనేక భాషల కోసం అధికారిక SDKలను అందిస్తుంది:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoftతో కలిసి నిర్వహించబడుతుంది
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AIతో కలిసి నిర్వహించబడుతుంది
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - అధికారిక TypeScript అమలు
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - అధికారిక Python అమలు
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - అధికారిక Kotlin అమలు
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AIతో కలిసి నిర్వహించబడుతుంది
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - అధికారిక Rust అమలు

## ముఖ్యాంశాలు

- భాషకు ప్రత్యేకమైన SDKలతో MCP అభివృద్ధి వాతావరణాన్ని సెటప్ చేయడం సులభం
- MCP సర్వర్‌లను నిర్మించడంలో స్పష్టమైన స్కీమాలతో టూల్‌లను సృష్టించి నమోదు చేయడం ఉంటుంది
- నమ్మదగిన MCP అమలులకు పరీక్షించడం, డీబగ్ చేయడం ఎంతో అవసరం

## మీ అవగాహనను పరీక్షించుకోండి

క్లయింట్ సర్వర్ టూల్‌ను పిలిచినప్పుడు ఏమి జరుగుతుంది? సర్వర్ ఆ టూల్
హ్యాండ్లర్‌ను అమలు చేసి, దాని ఫలితాన్ని క్లయింట్‌కు అందిస్తుంది. సురక్షితమైన హ్యాండ్లర్ తప్పనిసరిగా
దాని ఇన్‌పుట్‌లను ధృవీకరించాలి.

## నమూనాలు

- [Java కాలిక్యులేటర్](../samples/java/calculator/README.md)
- [.NET కాలిక్యులేటర్](../../../../03-GettingStarted/samples/csharp)
- [JavaScript కాలిక్యులేటర్](../samples/javascript/README.md)
- [TypeScript కాలిక్యులేటర్](../samples/typescript/README.md)
- [Python కాలిక్యులేటర్](../../../../03-GettingStarted/samples/python)
- [Rust కాలిక్యులేటర్](../../../../03-GettingStarted/samples/rust)

## అసైన్‌మెంట్

మీకు నచ్చిన టూల్‌తో సరళమైన MCP సర్వర్‌ను సృష్టించండి:

1. మీకు నచ్చిన భాషలో టూల్‌ను అమలు చేయండి (.NET, Java, Python, TypeScript లేదా Rust).
2. ఇన్‌పుట్ పారామీటర్‌లు, రిటర్న్ విలువలను నిర్వచించండి.
3. సర్వర్ అనుకున్న విధంగా పనిచేస్తోందని నిర్ధారించడానికి Inspector టూల్‌ను రన్ చేయండి.
4. వివిధ ఇన్‌పుట్‌లతో అమలును పరీక్షించండి.

## పరిష్కారం

[పరిష్కారం](./solution/README.md)

## అదనపు వనరులు

- [Azureలో Model Context Protocol ఉపయోగించి ఏజెంట్‌లను నిర్మించండి](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## తర్వాత ఏమిటి

తదుపరి: [MCP క్లయింట్‌లతో ప్రారంభించడం](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->