# ప్రాథమిక కాలిక్యులేటర్ MCP సేవ

> [!NOTE]
> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ఉపయోగించండి (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 మరియు LangChain4j 1.24.1.
> ఈ `MODERN` ట్రాన్స్‌పోర్ట్ స్వతంత్ర POST అభ్యర్థనలను అందిస్తుంది, ఇవి ఇక్కడ `/mcp`.

ఈ సేవ Model Context Protocol ద్వారా ప్రాథమిక కాలిక్యులేటర్ కార్యకలాపాలను అందిస్తుంది (MCP) WebFlux Streamable HTTP ట్రాన్స్‌పోర్ట్‌తో Spring Boot ఉపయోగించి. MCP అమలుల గురించి నేర్చుకునే ప్రారంభకుల కోసం ఇది ఒక సరళమైన ఉదాహరణగా రూపొందించబడింది.

మరింత సమాచారం కోసం, చూడండి [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) సూచన డాక్యుమెంటేషన్.

## మీరు ఏమి నేర్చుకుంటారు

స్థానిక కాలిక్యులేటర్ సర్వర్‌ను రూపొందించడం, దాని టూల్స్‌ను కనుగొనడం, అలాగే
ఆఫ్‌లైన్ ప్రోటోకాల్ పరీక్షను మోడల్ ఆధారిత క్లయింట్ నుండి వేరు చేయడం.

## అవసరాలు

సమీక్షించండి [మొదటి సర్వర్ పాఠం](../../../01-first-server/README.md) మరియు
Java 25ను ఇన్‌స్టాల్ చేయండి. అవసరమైనప్పుడు చేర్చిన Maven wrapper Mavenను డౌన్‌లోడ్ చేస్తుంది.
Inspectorకు Node.js 26.14.0 అవసరం; ఐచ్ఛిక మోడల్ క్లయింట్‌కు ఇవి కూడా అవసరం:
Microsoft Foundry డిప్లాయ్‌మెంట్ మరియు ఆధారాలు.

## సారాంశం

ఈ సేవ ప్రదర్శించేవి:
- Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు మద్దతు (`/mcp` ఎండ్‌పాయింట్)
- Spring AI యొక్క ఉపయోగించి ఆటోమేటిక్ టూల్ నమోదు `@Tool` అనోటేషన్
- ప్రాథమిక కాలిక్యులేటర్ ఫంక్షన్‌లు:
  - కూడిక, తీసివేత, గుణకారం, భాగహారం
  - ఘాత గణన మరియు వర్గమూలం
  - మాడ్యులో (శేషం) మరియు నిరపేక్ష విలువ
  - ఆపరేషన్ వివరణల కోసం సహాయ ఫంక్షన్

## సేవను ఉపయోగించండి

MCP ప్రోటోకాల్ ద్వారా సేవ క్రింది API ఎండ్‌పాయింట్‌లను అందిస్తుంది:

- `add(a, b)`: రెండు సంఖ్యలను కలపండి
- `subtract(a, b)`: మొదటి సంఖ్య నుండి రెండవ సంఖ్యను తీసివేయండి
- `multiply(a, b)`: రెండు సంఖ్యలను గుణించండి
- `divide(a, b)`: మొదటి సంఖ్యను రెండవ సంఖ్యతో భాగించండి (సున్నా తనిఖీతో)
- `power(base, exponent)`: ఒక సంఖ్య యొక్క ఘాతాన్ని లెక్కించండి
- `squareRoot(number)`: వర్గమూలాన్ని లెక్కించండి (ఋణ సంఖ్య తనిఖీతో)
- `modulus(a, b)`: భాగించినప్పుడు వచ్చే శేషాన్ని లెక్కించండి
- `absolute(number)`: నిరపేక్ష విలువను లెక్కించండి
- `help()`: అందుబాటులో ఉన్న ఆపరేషన్‌ల సమాచారం పొందండి

## క్లయింట్‌ను పరీక్షించండి

ఒక సరళమైన పరీక్ష క్లయింట్ ఇందులో చేర్చబడింది `com.microsoft.mcp.sample.client` ప్యాకేజీ. ఈ `SDKClient` క్లాస్ కాలిక్యులేటర్ సేవలో అందుబాటులో ఉన్న ఆపరేషన్‌లను ప్రదర్శిస్తుంది.

## LangChain4j క్లయింట్‌ను ఉపయోగించండి

ప్రాజెక్ట్‌లో LangChain4j ఉదాహరణ క్లయింట్ చేర్చబడింది
`com.microsoft.mcp.sample.client.LangChain4jClient` ఇది ఎలా చేయాలో చూపిస్తుంది
కాలిక్యులేటర్ సేవను Microsoft Foundry మోడల్‌తో అనుసంధానించడం.

### అవసరాలు

1. Microsoft Foundry వనరును సృష్టించి, క్రియాశీల మోడల్‌ను డిప్లాయ్ చేయండి, ఉదాహరణకు
   `gpt-5.1`.
2. మోడల్ ఎండ్‌పాయింట్, API కీ, డిప్లాయ్‌మెంట్ పేరును సెట్ చేయండి:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShellలో, ఇలా ఉపయోగించండి:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. ఎంచుకునే ముందు
   [Microsoft Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్‌ను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   తనిఖీ చేయండి.
4. కాలిక్యులేటర్ సర్వర్ నడుస్తోందని నిర్ధారించుకోండి, ఇది ఇక్కడ `localhost:8080`.

### LangChain4j క్లయింట్‌ను అమలు చేయండి

ఈ ఉదాహరణ ప్రదర్శించేవి:
- Streamable HTTP ట్రాన్స్‌పోర్ట్ ద్వారా కాలిక్యులేటర్ MCP సర్వర్‌కు అనుసంధానించడం (`http://localhost:8080/mcp`)
- కాలిక్యులేటర్ ఆపరేషన్‌లను ఉపయోగించే చాట్‌బాట్‌ను రూపొందించడానికి LangChain4jను ఉపయోగించడం
- డిప్లాయ్ చేసిన Microsoft Foundry మోడల్‌తో అనుసంధానించడం

కార్యాచరణను ప్రదర్శించడానికి క్లయింట్ క్రింది నమూనా ప్రశ్నలను పంపుతుంది:
1. రెండు సంఖ్యల మొత్తాన్ని లెక్కించడం
2. ఒక సంఖ్య యొక్క వర్గమూలాన్ని కనుగొనడం
3. అందుబాటులో ఉన్న కాలిక్యులేటర్ ఆపరేషన్‌ల గురించి సహాయ సమాచారాన్ని పొందడం

సర్వర్ నడుస్తున్నప్పుడు, ఈ ప్రాజెక్ట్ డైరెక్టరీలో రెండవ టెర్మినల్‌ను తెరిచి
క్లయింట్‌ను అమలు చేయండి. క్లయింట్ పరీక్ష సోర్స్‌లలో ఉంది కాబట్టి, దానికి పరీక్ష
క్లాస్‌పాత్ అవసరం:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShellలో, ఇలా ఉపయోగించండి:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

మోడల్ కాలిక్యులేటర్ టూల్స్‌ను ఎలా ఉపయోగిస్తుందో చూడటానికి కన్సోల్ అవుట్‌పుట్‌ను తనిఖీ చేయండి.
ప్రతిస్పందనలు డిప్లాయ్ చేసిన మోడల్‌పై ఆధారపడి ఉంటాయి. క్లయింట్ అభ్యర్థనలు మరియు
ప్రతిస్పందనలను లాగ్ చేస్తుంది; కాబట్టి సున్నితమైన సమాచారం ఉన్న లాగ్‌లను పంచుకోవద్దు.

### Microsoft Foundry మోడల్ కాన్ఫిగరేషన్

LangChain4j క్లయింట్ Microsoft Foundry అందించే Azure OpenAI v1-అనుకూల ఎండ్‌పాయింట్‌ను ఉపయోగిస్తుంది:
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` మోడల్‌కు కేటాయించిన పేరుతో సరిపోలాలి
డిప్లాయ్ చేసినప్పుడు; అది అంతర్లీన మోడల్ పేరుకు భిన్నంగా ఉండవచ్చు.

## డిపెండెన్సీలు

ప్రాజెక్ట్‌కు క్రింది ముఖ్యమైన డిపెండెన్సీలు అవసరం:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

సర్వర్ Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు మారుతుంది, ఇక్కడ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ప్రాజెక్ట్‌ను బిల్డ్ చేయండి

Maven ఉపయోగించి ప్రాజెక్ట్‌ను బిల్డ్ చేయండి:
```bash
./mvnw clean verify
```

Windowsలో, అమలు చేయండి `.\mvnw.cmd clean verify`. పరీక్షలు యాదృచ్ఛిక loopback పోర్ట్‌ను ప్రారంభించి,
MCP Java SDK 2.2.0 మరియు LangChain4j 1.24.1 ఉపయోగించి కనుగొని కాల్ చేస్తాయి
ప్రతి కాలిక్యులేటర్ టూల్‌ను.
క్లౌడ్ ఆధారాలు అవసరం లేదు. ప్రత్యక్ష Microsoft Foundry కాల్‌లు
ఆధారాలు అవసరమయ్యే ప్రత్యేక దశగా ఉంటాయి.

సర్వర్ బైండ్ అయ్యేది `127.0.0.1` మరియు Host, Origin హెడర్‌లను loopback అనుమతి జాబితాలతో సరిపోల్చి ధృవీకరిస్తుంది. ప్రతి అభ్యర్థనలో దాని స్వంత వెర్షన్, సామర్థ్యాలు ఉంటాయి.
ప్రతి అభ్యర్థనలో దాని స్వంత వెర్షన్, సామర్థ్యాలు ఉంటాయి.

## సర్వర్‌ను అమలు చేయండి

### Javaని ఉపయోగించండి

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspectorను ఉపయోగించండి

MCP సేవలతో పరస్పరం చేయడానికి MCP Inspector ఉపయోగకరమైన సాధనం. ఈ కాలిక్యులేటర్ సేవతో దాన్ని ఉపయోగించడానికి:

1. **MCP Inspectorను ఇన్‌స్టాల్ చేసి అమలు చేయండి** కొత్త టెర్మినల్ విండోలో:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **వెబ్ UIని తెరవండి** యాప్ చూపించే URLపై క్లిక్ చేయడం ద్వారా (సాధారణంగా http://localhost:6274)

3. **కనెక్షన్‌ను కాన్ఫిగర్ చేయండి**:
   - ట్రాన్స్‌పోర్ట్ రకాన్ని "Streamable HTTP"గా సెట్ చేయండి
   - నడుస్తున్న మీ సర్వర్ యొక్క MCP ఎండ్‌పాయింట్‌కు URLను సెట్ చేయండి: `http://127.0.0.1:8080/mcp`
   - "Connect"పై క్లిక్ చేయండి

4. **టూల్స్‌ను ఉపయోగించండి**:
   - అందుబాటులో ఉన్న కాలిక్యులేటర్ ఆపరేషన్‌లను చూడటానికి "List Tools"పై క్లిక్ చేయండి
   - ఒక టూల్‌ను ఎంచుకుని, ఆపరేషన్‌ను అమలు చేయడానికి "Run Tool"పై క్లిక్ చేయండి

క్రింది చారిత్రక Inspector v0.10.2 స్క్రీన్‌షాట్ ఒక `divide`
ఫలితాన్ని మాత్రమే చూపిస్తుంది. దాని SSE ట్రాన్స్‌పోర్ట్ మరియు `/sse` URL పైన తెలిపిన ప్రస్తుత సెటప్‌కు చెందినవి కావు.

![విజయవంతమైన 0.50 ఫలితంతో 1ను 2తో భాగిస్తున్న పాత Inspector దృశ్యం.](../../../../../../translated_images/te/tool.c75a0b2380efcf1a.webp)

ప్రస్తుత ప్రోటోకాల్‌ను నిర్దిష్టంగా తనిఖీ చేసే CLI పరీక్ష కోసం, ప్రోటోకాల్ కాలాన్ని స్పష్టంగా పేర్కొనండి:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

టూల్ తిరిగి ఇచ్చేది `5.00 + 3.00 = 8.00`. తాత్కాలిక Inspector లక్ష్యాలు లేనిపక్షంలో
పాత ప్రోటోకాల్ కాలాన్ని డిఫాల్ట్‌గా ఉపయోగిస్తాయి.

### Dockerను ఉపయోగించండి

కంటైనర్‌లో డిప్లాయ్ చేయడానికి ప్రాజెక్ట్‌లో Dockerfile ఉంది:

1. **Docker ఇమేజ్‌ను బిల్డ్ చేయండి**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker కంటైనర్‌ను అమలు చేయండి**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

దీంతో:
- Maven 3.9.16 మరియు Eclipse Temurin 25తో బహుళ-దశల Docker ఇమేజ్‌ను బిల్డ్ చేస్తుంది
- ఆప్టిమైజ్ చేసిన కంటైనర్ ఇమేజ్‌ను సృష్టిస్తుంది
- సేవను పోర్ట్ 8080లో అందుబాటులో ఉంచుతుంది
- కంటైనర్‌లో MCP కాలిక్యులేటర్ సేవను ప్రారంభిస్తుంది

కంటైనర్ నడుస్తున్నప్పుడు మీరు సేవను ఇక్కడ యాక్సెస్ చేయవచ్చు `http://localhost:8080` కంటైనర్ నడుస్తున్న తర్వాత.
`SERVER_ADDRESS` కంటైనర్ పోర్ట్ ఫార్వార్డింగ్‌ను అనుమతిస్తుంది; ప్రచురించిన హోస్ట్ పోర్ట్
loopbackకే పరిమితమవుతుంది. లోకల్ కాని డిప్లాయ్‌మెంట్‌కు ముందు అనుమతి జాబితాలు, ఆథరైజేషన్‌ను సమీక్షించండి. కంటైనర్ అమలు Maven పరీక్షలకు వేరుగా ఉంటుంది.
కంటైనర్ అమలు Maven పరీక్షలకు వేరుగా ఉంటుంది.

## ట్రబుల్‌షూటింగ్

### మోడల్ కనెక్షన్‌లో సాధారణ సమస్యలు

1. **ప్రామాణీకరణ లోపాలు**: నిర్ధారించండి, `AZURE_OPENAI_API_KEY` ఇది
   ద్వారా గుర్తించబడిన వనరుకు చెందినదని `AZURE_OPENAI_ENDPOINT`.
2. **డిప్లాయ్‌మెంట్ కనుగొనబడలేదు**: నిర్ధారించండి, `AZURE_OPENAI_DEPLOYMENT` ఖచ్చితంగా సరిపోతుందని
   Microsoft Foundryలోని డిప్లాయ్‌మెంట్ పేరుతో.
3. **రేట్ పరిమితి**: డిప్లాయ్‌మెంట్ కోటాను సమీక్షించి, సేవ తిరిగి ఇచ్చిన
   విరామం తర్వాత మళ్లీ ప్రయత్నించండి.
4. **కాలిక్యులేటర్ కనెక్షన్ నిరాకరించబడింది**: సర్వర్ పోర్ట్‌లో నడుస్తోందని నిర్ధారించండి
   8080. LangChain4j క్లయింట్ ఉపయోగించేది `localhost`, అయితే సర్వర్ వినేది
   IPv4 loopback (`127.0.0.1`). ఒకవేళ `localhost` మీ మెషీన్‌లో IPv6గా పరిష్కారమైతే, Maven క్లయింట్‌ను ప్రారంభించే ముందు IPv4కు ప్రాధాన్యత ఇవ్వేలా Javaను కాన్ఫిగర్ చేయండి:
   మీ మెషీన్‌లో IPv6గా పరిష్కారమైతే, Maven క్లయింట్‌ను ప్రారంభించే ముందు IPv4కు ప్రాధాన్యత ఇవ్వేలా Javaను కాన్ఫిగర్ చేయండి:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX షెల్‌లో, ఇలా ఉపయోగించండి
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` బదులుగా.

మరింత సహాయం కోసం, చూడండి
[LangChain4j డాక్యుమెంటేషన్](https://github.com/langchain4j/langchain4j) మరియు
[Microsoft Foundry డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/).

## మీ అవగాహనను పరీక్షించుకోండి

స్థానిక పరీక్ష విజయవంతం కావడానికి ప్రత్యక్ష మోడల్ డిప్లాయ్‌మెంట్ అవసరమా? లేదు. Maven పరీక్షలు
స్థానిక ఫిక్చర్‌లను ఉపయోగిస్తాయి; ప్రత్యక్ష మోడల్ కాల్‌లకు ప్రత్యేక ఆధారాలు, డిప్లాయ్‌మెంట్ అవసరం.

## సారాంశం

కాలిక్యులేటర్ స్థానిక Streamable HTTP ద్వారా అంకగణిత టూల్స్‌ను అందిస్తుంది. ఆఫ్‌లైన్
పరీక్షలు ఐచ్ఛిక మోడల్ క్లయింట్‌కు వేరుగా MCP సేవను పరీక్షిస్తాయి.

## తర్వాత ఏమిటి

కొనసాగించండి [మీ మొదటి క్లయింట్](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->