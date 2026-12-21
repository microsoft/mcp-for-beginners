# ప్రాథమిక కాలిక్యులేటర్ MCP సేవ

> [!NOTE]
> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నవి [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ఉపయోగించండి (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 మరియు LangChain4j 1.24.1.
> ఈ `MODERN` ట్రాన్స్‌పోర్ట్ స్వతంత్ర POST అభ్యర్థనలను ఈ చిరునామాలో అందిస్తుంది `/mcp`.

ఈ సేవ Model Context Protocol ద్వారా ప్రాథమిక కాలిక్యులేటర్ కార్యకలాపాలను అందిస్తుంది (MCP) WebFlux Streamable HTTP ట్రాన్స్‌పోర్ట్‌తో Spring Bootను ఉపయోగించి. MCP అమలుల గురించి నేర్చుకునే ప్రారంభకుల కోసం ఇది ఒక సరళమైన ఉదాహరణగా రూపొందించబడింది.

మరింత సమాచారం కోసం, చూడండి: [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) సూచన డాక్యుమెంటేషన్.

## మీరు ఏమి నేర్చుకుంటారు

స్థానిక కాలిక్యులేటర్ సర్వర్‌ను నిర్మించడం, దాని టూల్స్‌ను కనుగొనడం, అలాగే
ఆఫ్‌లైన్ ప్రోటోకాల్ పరీక్షకు, మోడల్ ఆధారిత క్లయింట్‌కు మధ్య తేడాను గుర్తించడం.

## ముందస్తు అవసరాలు

సమీక్షించండి: [మొదటి-సర్వర్ పాఠం](../../../01-first-server/README.md) మరియు
Java 25ను ఇన్‌స్టాల్ చేయండి. అవసరమైనప్పుడు చేర్చిన Maven wrapper Mavenను డౌన్‌లోడ్ చేస్తుంది.
Inspectorకు Node.js 26.14.0 అవసరం; ఐచ్ఛిక మోడల్ క్లయింట్‌కు ఇవి కూడా అవసరం:
Microsoft Foundry deployment మరియు ఆధారాలు.

## అవలోకనం

ఈ సేవ చూపించేవి:
- Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు మద్దతు (`/mcp` ఎండ్‌పాయింట్)
- Spring AI యొక్క `@Tool` అనోటేషన్‌ను ఉపయోగించి ఆటోమేటిక్ టూల్ నమోదు
- ప్రాథమిక కాలిక్యులేటర్ ఫంక్షన్‌లు:
  - కూడిక, తీసివేత, గుణకారం, భాగహారం
  - ఘాత గణన మరియు వర్గమూలం
  - మోడ్యులస్ (శేషం) మరియు సంపూర్ణ విలువ
  - ఆపరేషన్ వివరణల కోసం సహాయ ఫంక్షన్

## సేవను ఉపయోగించండి

MCP ప్రోటోకాల్ ద్వారా ఈ API ఎండ్‌పాయింట్‌లను సేవ అందిస్తుంది:

- `add(a, b)`: రెండు సంఖ్యలను కలపండి
- `subtract(a, b)`: మొదటి సంఖ్య నుంచి రెండవ సంఖ్యను తీసివేయండి
- `multiply(a, b)`: రెండు సంఖ్యలను గుణించండి
- `divide(a, b)`: మొదటి సంఖ్యను రెండవ సంఖ్యతో భాగించండి (సున్నా తనిఖీతో)
- `power(base, exponent)`: ఒక సంఖ్య యొక్క ఘాతాన్ని లెక్కించండి
- `squareRoot(number)`: వర్గమూలాన్ని లెక్కించండి (ఋణ సంఖ్య తనిఖీతో)
- `modulus(a, b)`: భాగించినప్పుడు వచ్చే శేషాన్ని లెక్కించండి
- `absolute(number)`: సంపూర్ణ విలువను లెక్కించండి
- `help()`: అందుబాటులో ఉన్న ఆపరేషన్‌ల గురించి సమాచారం పొందండి

## క్లయింట్‌ను పరీక్షించండి

సరళమైన పరీక్ష క్లయింట్ ఇందులో చేర్చబడింది: `com.microsoft.mcp.sample.client` ప్యాకేజీ. ఈ `SDKClient` క్లాస్ కాలిక్యులేటర్ సేవలో అందుబాటులో ఉన్న ఆపరేషన్‌లను చూపిస్తుంది.

## LangChain4j క్లయింట్‌ను ఉపయోగించండి

ఈ ప్రాజెక్ట్‌లో LangChain4j ఉదాహరణ క్లయింట్ చేర్చబడింది:
`com.microsoft.mcp.sample.client.LangChain4jClient` అది ఎలా చేయాలో చూపిస్తుంది
కాలిక్యులేటర్ సేవను Microsoft Foundry మోడల్‌తో అనుసంధానించడం.

### ముందస్తు అవసరాలు

1. Microsoft Foundry వనరును సృష్టించి, క్రియాశీల మోడల్‌ను deploy చేయండి; ఉదాహరణకు
   `gpt-5.1`.
2. మోడల్ ఎండ్‌పాయింట్, API కీ, deployment పేరును సెట్ చేయండి:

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

3. పరిశీలించండి:
   [Microsoft Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   deploymentను ఎంచుకునే ముందు.
4. కాలిక్యులేటర్ సర్వర్ ఈ చిరునామాలో నడుస్తోందని నిర్ధారించుకోండి `localhost:8080`.

### LangChain4j క్లయింట్‌ను అమలు చేయండి

ఈ ఉదాహరణ చూపించేవి:
- Streamable HTTP ట్రాన్స్‌పోర్ట్ ద్వారా కాలిక్యులేటర్ MCP సర్వర్‌కు అనుసంధానం (`http://localhost:8080/mcp`)
- కాలిక్యులేటర్ ఆపరేషన్‌లను ఉపయోగించే చాట్‌బాట్‌ను రూపొందించడానికి LangChain4jను ఉపయోగించడం
- deploy చేసిన Microsoft Foundry మోడల్‌తో అనుసంధానం

కార్యాచరణను చూపించడానికి క్లయింట్ ఈ నమూనా ప్రశ్నలను పంపుతుంది:
1. రెండు సంఖ్యల మొత్తాన్ని లెక్కించడం
2. ఒక సంఖ్య యొక్క వర్గమూలాన్ని కనుగొనడం
3. అందుబాటులో ఉన్న కాలిక్యులేటర్ ఆపరేషన్‌ల గురించి సహాయ సమాచారాన్ని పొందడం

సర్వర్ నడుస్తున్నప్పుడు, ఈ ప్రాజెక్ట్ డైరెక్టరీలో రెండవ టెర్మినల్‌ను తెరిచి
క్లయింట్‌ను అమలు చేయండి. క్లయింట్ పరీక్షా సోర్స్‌లలో ఉంది కాబట్టి, దీనికి పరీక్షల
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

మోడల్ కాలిక్యులేటర్ టూల్స్‌ను ఎలా ఉపయోగిస్తుందో తెలుసుకోవడానికి కన్సోల్ అవుట్‌పుట్‌ను పరిశీలించండి.
ప్రతిస్పందనలు deploy చేసిన మోడల్‌పై ఆధారపడి ఉంటాయి. క్లయింట్ అభ్యర్థనలు మరియు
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
deploy చేసినప్పుడు; ఇది అంతర్లీన మోడల్ పేరుకు భిన్నంగా ఉండవచ్చు.

## డిపెండెన్సీలు

ఈ ప్రాజెక్ట్‌కు ఈ కీలక డిపెండెన్సీలు అవసరం:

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

సర్వర్ Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు మారుతుంది `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ప్రాజెక్ట్‌ను బిల్డ్ చేయండి

Mavenను ఉపయోగించి ప్రాజెక్ట్‌ను బిల్డ్ చేయండి:
```bash
./mvnw clean verify
```

Windowsలో, అమలు చేయండి `.\mvnw.cmd clean verify`. పరీక్షలు యాదృచ్ఛిక loopback పోర్ట్‌ను ప్రారంభించి
MCP Java SDK 2.2.0 మరియు LangChain4j 1.24.1ను ఉపయోగించి కనుగొని కాల్ చేస్తాయి
కాలిక్యులేటర్‌లోని ప్రతి టూల్‌ను.
క్లౌడ్ ఆధారాలు అవసరం లేదు. Microsoft Foundryకి ప్రత్యక్ష కాల్‌లు
విడిగా, ఆధారాలపై ఆధారపడే దశగా ఉంటాయి.

సర్వర్ ఈ చిరునామాకు బైండ్ అవుతుంది `127.0.0.1` మరియు Host, Origin హెడర్‌లను
loopback అనుమతి జాబితాలతో సరిపోల్చి ధృవీకరిస్తుంది. ప్రతి అభ్యర్థనలో దాని స్వంత వెర్షన్, సామర్థ్యాలు ఉంటాయి.

## సర్వర్‌ను అమలు చేయండి

### Javaను ఉపయోగించండి

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspectorను ఉపయోగించండి

MCP సేవలతో పరస్పర చర్య చేయడానికి MCP Inspector ఉపయోగకరమైన టూల్. ఈ కాలిక్యులేటర్ సేవతో దీన్ని ఉపయోగించడానికి:

1. **MCP Inspectorను ఇన్‌స్టాల్ చేసి అమలు చేయండి** కొత్త టెర్మినల్ విండోలో:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **వెబ్ UIని తెరవండి** యాప్ చూపించే URLపై క్లిక్ చేయడం ద్వారా (సాధారణంగా http://localhost:6274)

3. **కనెక్షన్‌ను కాన్ఫిగర్ చేయండి**:
   - ట్రాన్స్‌పోర్ట్ రకాన్ని "Streamable HTTP"గా సెట్ చేయండి
   - URLను నడుస్తున్న మీ సర్వర్ MCP ఎండ్‌పాయింట్‌కు సెట్ చేయండి: `http://127.0.0.1:8080/mcp`
   - "Connect"పై క్లిక్ చేయండి

4. **టూల్స్‌ను ఉపయోగించండి**:
   - అందుబాటులో ఉన్న కాలిక్యులేటర్ ఆపరేషన్‌లను చూడటానికి "List Tools"పై క్లిక్ చేయండి
   - ఒక టూల్‌ను ఎంచుకుని, ఆపరేషన్‌ను అమలు చేయడానికి "Run Tool"పై క్లిక్ చేయండి

క్రింది పాత Inspector v0.10.2 స్క్రీన్‌షాట్ ఒక `divide`
ఫలితాన్ని మాత్రమే చూపిస్తుంది. దాని SSE ట్రాన్స్‌పోర్ట్, `/sse` URL పైన పేర్కొన్న ప్రస్తుత సెటప్‌వి కావు.

![విభజన 1ను 2తో చేసి, 0.50 అనే విజయవంతమైన ఫలితాన్ని చూపిస్తున్న పాత Inspector.](../../../../../../translated_images/te/tool.c75a0b2380efcf1a.webp)

ప్రస్తుత ప్రోటోకాల్‌ను CLI ద్వారా నిర్దిష్టంగా తనిఖీ చేయడానికి, ప్రోటోకాల్ కాలాన్ని స్పష్టంగా ఇవ్వండి:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

టూల్ ఈ ఫలితాన్ని ఇస్తుంది `5.00 + 3.00 = 8.00`. స్వయంగా Inspector లక్ష్యాలను ఎంచుకున్నప్పుడు, లేకపోతే
పాత ప్రోటోకాల్ కాలాన్నే డిఫాల్ట్‌గా ఉపయోగిస్తాయి.

### Dockerను ఉపయోగించండి

కంటైనర్‌లో deploy చేయడానికి ఈ ప్రాజెక్ట్‌లో Dockerfile చేర్చబడింది:

1. **Docker ఇమేజ్‌ను బిల్డ్ చేయండి**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker కంటైనర్‌ను అమలు చేయండి**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

దీంతో ఇవి జరుగుతాయి:
- Maven 3.9.16, Eclipse Temurin 25తో బహుళ-దశల Docker ఇమేజ్‌ను బిల్డ్ చేయడం
- ఆప్టిమైజ్ చేసిన కంటైనర్ ఇమేజ్‌ను సృష్టించడం
- సేవను 8080 పోర్ట్‌లో అందుబాటులో ఉంచడం
- కంటైనర్‌లో MCP కాలిక్యులేటర్ సేవను ప్రారంభించడం

కంటైనర్ నడుస్తున్నప్పుడు, మీరు సేవను ఇక్కడ పొందవచ్చు `http://localhost:8080` .
`SERVER_ADDRESS` కంటైనర్ పోర్ట్ ఫార్వార్డింగ్‌ను అనుమతిస్తుంది; ప్రచురించిన హోస్ట్ పోర్ట్
loopbackకే పరిమితమవుతుంది. స్థానికం కాని deploymentకు ముందు అనుమతి జాబితాలు, ప్రామాణీకరణను సమీక్షించండి.
కంటైనర్‌లో అమలు చేయడం Maven పరీక్షలకు వేరుగా ఉంటుంది.

## సమస్య పరిష్కారం

### మోడల్ కనెక్షన్‌లో సాధారణ సమస్యలు

1. **ప్రామాణీకరణ లోపాలు**: నిర్ధారించండి: `AZURE_OPENAI_API_KEY` దీనికి చెందినదని
   ఈ వనరు గుర్తించబడిందని `AZURE_OPENAI_ENDPOINT`.
2. **Deployment కనుగొనబడలేదు**: నిర్ధారించండి: `AZURE_OPENAI_DEPLOYMENT` ఖచ్చితంగా సరిపోతుందని
   Microsoft Foundryలోని deployment పేరుతో.
3. **రేట్ పరిమితి**: deployment కోటాను సమీక్షించి, సేవ అందించిన
   సమయ వ్యవధి తర్వాత మళ్లీ ప్రయత్నించండి.
4. **కాలిక్యులేటర్ కనెక్షన్ తిరస్కరించబడింది**: సర్వర్ ఈ పోర్ట్‌లో నడుస్తోందని నిర్ధారించుకోండి
   8080. LangChain4j క్లయింట్ దీనిని ఉపయోగిస్తుంది `localhost`, అయితే సర్వర్ ఈ చిరునామాలో వింటుంది
   IPv4 loopback (`127.0.0.1`). ఒకవేళ `localhost` మీ
   మెషీన్‌లో IPv6కు resolve అయితే, Maven క్లయింట్‌ను ప్రారంభించే ముందు IPv4కు ప్రాధాన్యత ఇచ్చేలా Javaను కాన్ఫిగర్ చేయండి:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX షెల్‌లో, ఇలా ఉపయోగించండి
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` దానికి బదులుగా.

మరింత సహాయం కోసం, చూడండి:
[LangChain4j డాక్యుమెంటేషన్](https://github.com/langchain4j/langchain4j) మరియు
[Microsoft Foundry డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/).

## మీ అవగాహనను తనిఖీ చేయండి

స్థానిక పరీక్షలో ఉత్తీర్ణత సాధించడానికి ప్రత్యక్ష మోడల్ deployment అవసరమా? అవసరం లేదు. Maven పరీక్షలు
స్థానిక fixturesను ఉపయోగిస్తాయి; ప్రత్యక్ష మోడల్ కాల్‌లకు ప్రత్యేక ఆధారాలు, deployment అవసరం.

## సారాంశం

కాలిక్యులేటర్ స్థానిక Streamable HTTP ద్వారా అంకగణిత టూల్స్‌ను అందిస్తుంది. ఆఫ్‌లైన్
పరీక్షలు ఐచ్ఛిక మోడల్ క్లయింట్‌కు వేరుగా MCP సేవను పరీక్షిస్తాయి.

## తర్వాత ఏమిటి

కొనసాగించండి: [మీ మొదటి క్లయింట్](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->