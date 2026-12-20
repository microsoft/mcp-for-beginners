# ప్రాథమిక కాలిక్యులేటర్ MCP సేవ

> [!NOTE]
> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ఇది Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 మరియు Java 25 LTSలను ఉపయోగిస్తుంది.
> ఈ `MODERN` రవాణా విధానం వద్ద స్వతంత్ర POST అభ్యర్థనలకు సేవలందిస్తుంది `/mcp`.

ఈ సేవ Model Context Protocol ద్వారా ప్రాథమిక కాలిక్యులేటర్ కార్యకలాపాలను అందిస్తుంది (MCP) WebFlux Streamable HTTP రవాణా విధానంతో Spring Bootను ఉపయోగించి. MCP అమలులను నేర్చుకునే ప్రారంభస్థాయి వారికి ఇది ఒక సరళమైన ఉదాహరణగా రూపొందించబడింది.

## మీరు నేర్చుకునేవి

స్థానిక HTTP సర్వర్‌ను రూపొందించి, దాని కాలిక్యులేటర్ సాధనాలను కనుగొనడం లేదా వాటికి కాల్ చేయడం నేర్చుకోండి.

మరింత సమాచారం కోసం, చూడండి [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) సూచనా డాక్యుమెంటేషన్.


## సేవను ఉపయోగించడం

MCP ప్రోటోకాల్ ద్వారా సేవ ఈ క్రింది సాధనాలను అందిస్తుంది:

- `add(a, b)`: రెండు సంఖ్యలను కలపండి
- `subtract(a, b)`: మొదటి సంఖ్య నుంచి రెండో సంఖ్యను తీసివేయండి
- `multiply(a, b)`: రెండు సంఖ్యలను గుణించండి
- `divide(a, b)`: మొదటి సంఖ్యను రెండో సంఖ్యతో భాగించండి (సున్నా తనిఖీతో)
- `power(base, exponent)`: సంఖ్య యొక్క ఘాతాన్ని లెక్కించండి
- `squareRoot(number)`: వర్గమూలాన్ని లెక్కించండి (ఋణ సంఖ్య తనిఖీతో)
- `modulus(a, b)`: భాగహారం చేసినప్పుడు వచ్చే శేషాన్ని లెక్కించండి
- `absolute(number)`: సంపూర్ణ విలువను లెక్కించండి
- `help()`: అందుబాటులో ఉన్న కాలిక్యులేటర్ కార్యకలాపాలను జాబితా చేయండి

## అవసరాలు

- Java 25 LTS (JDK), ఉదాహరణకు [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). చేర్చిన Maven wrapper, Maven 3.9.16ను డౌన్‌లోడ్ చేస్తుంది.
- [Node.js 26.14.0 LTS](https://nodejs.org/) సర్వర్‌ను పరీక్షించడానికి `npx`ఉపయోగించడానికి
  MCP Inspectorతో.

ఈ డైరెక్టరీ నుంచి కింది ఆదేశాలను అమలు చేయండి.

## ఆధారితాలు

ఈ ప్రాజెక్టుకు కింది ముఖ్యమైన ఆధారితాలు అవసరం:

```xml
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

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

రవాణా విధానం ఎంపిక చేయబడుతుంది `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

సర్వర్ బైండ్ అయ్యేది `127.0.0.1`. దీని SDK హెడర్ వాలిడేటర్ loopback
Host మరియు Origin విలువలను మాత్రమే అనుమతిస్తుంది. దీనికి session లేదా initialization
handshake అవసరం లేదు: ప్రతి అభ్యర్థన దాని version మరియు capabilitiesను కలిగి ఉంటుంది.
ఈ స్థానిక ఉదాహరణ కాల్ చేసేవారిని ప్రామాణీకరించదు; దీన్ని పబ్లిక్‌గా అందుబాటులో ఉంచవద్దు.

## ప్రాజెక్టును బిల్డ్ చేయండి

Maven wrapperను ఉపయోగించి ప్రాజెక్టును బిల్డ్ చేయండి:

```bash
./mvnw clean verify
```

Windowsలో ఉపయోగించండి `.\mvnw.cmd clean verify`. పరీక్షలు యాదృచ్ఛిక స్థానిక పోర్ట్‌ను ప్రారంభించి,
తొమ్మిది సాధనాలన్నింటినీ కనుగొని వాటికి కాల్ చేయడానికి అధికారిక SDK clientను ఉపయోగించి,
wire స్థాయి ఫలిత రకాలు, cache విధానం, version సరిపోలకపోవడం మరియు Origin తిరస్కరణను తనిఖీ చేస్తాయి.

## సర్వర్‌ను ప్రారంభించండి

### Javaను ఉపయోగించండి

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

సర్వర్ వినేది `127.0.0.1:8080`. మీరు దీన్ని పరీక్షించేంతవరకు సర్వర్‌ను నడుస్తూనే ఉంచండి,
ఎందుకంటే Inspector దీనికి HTTP ద్వారా కనెక్ట్ అవుతుంది. దీన్ని తనిఖీ చేయండి
`curl http://127.0.0.1:8080/health`; ప్రతిస్పందనలో ఇవి ఉంటాయి `"status":"UP"`.

### MCP Inspectorను ఉపయోగించండి

MCP సేవలతో పరస్పరం వ్యవహరించడానికి MCP Inspector ఉపయోగకరమైన సాధనం. ఈ కాలిక్యులేటర్ సేవతో దీన్ని ఉపయోగించడానికి:

1. **MCP Inspectorను ఇన్‌స్టాల్ చేసి అమలు చేయండి** కొత్త టెర్మినల్ విండోలో:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **వెబ్ UIని తెరవండి** యాప్ చూపించే URLపై క్లిక్ చేయడం ద్వారా (సాధారణంగా http://localhost:6274)

3. **కనెక్షన్‌ను కాన్ఫిగర్ చేయండి**:
   - రవాణా రకాన్ని "Streamable HTTP"గా సెట్ చేయండి
   - URLను నడుస్తున్న మీ సర్వర్ MCP endpointకు సెట్ చేయండి:
     `http://127.0.0.1:8080/mcp`
   - "Connect"పై క్లిక్ చేయండి

4. **సాధనాలను ఉపయోగించండి**:
   - అందుబాటులో ఉన్న కాలిక్యులేటర్ కార్యకలాపాలను చూడటానికి "List Tools"పై క్లిక్ చేయండి
   - ఒక సాధనాన్ని ఎంచుకుని, కార్యకలాపాన్ని అమలు చేయడానికి "Run Tool"పై క్లిక్ చేయండి

ఈ పాత Inspector 0.10.2 చిత్రం ఒక సాధన కాల్‌ను చూపిస్తుంది. ఇది
ప్రస్తుత కనెక్షన్ సెట్టింగ్‌లు కాకుండా, పాతబడిన HTTP+SSE రవాణా విధానాన్ని చూపిస్తుంది.

![భాగహార ఇన్‌పుట్‌లు, అలాగే 0.50 విజయవంతమైన ఫలితాన్ని చూపిస్తున్న పాత Inspector.](../../../../../../translated_images/te/tool.40e180a7b0d0fe20.webp)

### CLI మోడ్‌లో MCP Inspectorను ఉపయోగించండి

సర్వర్ నడుస్తున్నప్పుడు, కమాండ్ లైన్ నుంచి కూడా దీన్ని పరీక్షించవచ్చు:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

దీని `add` ఫలిత పాఠ్యం `5.00 + 3.00 = 8.00`గా ఉంటుంది. లోని ఇతర ఫీల్డ్‌లు
Inspector అవుట్‌పుట్‌లో మారవచ్చు.

దీన్ని స్పష్టంగా `--protocol-era modern` పాస్ చేయండి: లేకపోతే తాత్కాలిక Inspector లక్ష్యాలు
పాత ప్రోటోకాల్ కాలానికి చెందిన డిఫాల్ట్‌ను ఉపయోగిస్తాయి. Inspector తన CLI అవుట్‌పుట్‌ను సాధారణీకరిస్తుంది;
ముడి సర్వర్ ప్రతిస్పందనలో `resultType: "complete"`కూడా ఉంటుంది; దీనిని
ఆటోమేటెడ్ wire పరీక్షలు కవర్ చేస్తాయి.

## సమస్య పరిష్కారం

client కనెక్ట్ కాలేకపోతే, సర్వర్ 8080 పోర్ట్‌లో నడుస్తోందో లేదో తనిఖీ చేయండి.
పిన్ చేసిన Inspector package మీ npm registryలో లేకపోతే,
[సోర్స్ బిల్డ్ సూచనలను](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-మాత్రమే ప్రత్యామ్నాయంగా ఉపయోగించండి.

## మీ అవగాహనను తనిఖీ చేసుకోండి

Inspectorను ఉపయోగిస్తున్నప్పుడు Java సర్వర్‌ను ఎందుకు నడుస్తూనే ఉంచాలి? Inspector కనెక్ట్ అయ్యేది
సర్వర్‌ను ప్రారంభించడానికి బదులుగా, దాని ఇప్పటికే ఉన్న HTTP endpointకు.

## సారాంశం

స్థానిక సర్వర్ Streamable HTTP ద్వారా కాలిక్యులేటర్ సాధనాలను అందిస్తుంది.

## తర్వాత ఏమి చేయాలి

కొనసాగించండి [మీ మొదటి client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->