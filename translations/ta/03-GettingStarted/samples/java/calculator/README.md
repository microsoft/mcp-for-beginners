# அடிப்படை கணிப்பான் MCP சேவை

> [!NOTE]
> இந்தப் பாடம் குறிவைப்பது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS-ஐப் பயன்படுத்தவும் (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 மற்றும் LangChain4j 1.24.1.
> இந்த `MODERN` இல் தனித்தனி POST கோரிக்கைகளை வழங்குகிறது `/mcp`.

இந்தச் சேவை, Model Context Protocol வழியாக அடிப்படை கணிப்பான் செயல்பாடுகளை வழங்குகிறது (MCP) WebFlux Streamable HTTP போக்குவரத்துடன் Spring Boot-ஐப் பயன்படுத்தி. MCP செயலாக்கங்களைக் கற்கும் தொடக்கநிலையாளர்களுக்கான எளிய எடுத்துக்காட்டாக இது வடிவமைக்கப்பட்டுள்ளது.

மேலும் தகவலுக்கு, [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) குறிப்புக் ஆவணத்தைப் பார்க்கவும்.

## நீங்கள் கற்கப்போவது

உள்ளக கணிப்பான் சேவையகத்தை உருவாக்கி, அதன் கருவிகளைக் கண்டறிந்து, வேறுபடுத்திப் பார்க்கவும்
ஆஃப்லைன் நெறிமுறைச் சோதனையையும் மாதிரி அடிப்படையிலான கிளையண்டையும்.

## முன்தேவைகள்

பார்க்கவும் [முதல் சேவையகப் பாடத்தை](../../../01-first-server/README.md) மற்றும்
Java 25-ஐ நிறுவவும். தேவைப்படும்போது சேர்க்கப்பட்டுள்ள Maven wrapper, Maven-ஐப் பதிவிறக்கும்.
Inspector-க்கு Node.js 26.14.0 தேவை; விருப்பமான மாதிரி கிளையண்டுக்கும்
Microsoft Foundry deployment மற்றும் நற்சான்றுகள் தேவை.

## மேலோட்டம்

இந்தச் சேவை பின்வருவனவற்றைக் காட்டுகிறது:
- Streamable HTTP போக்குவரத்திற்கான ஆதரவு (`/mcp` முனைப்புள்ளி)
- Spring AI-இன் மூலம் தானியங்கிக் கருவிப் பதிவு `@Tool` குறிப்பு
- அடிப்படை கணிப்பான் செயல்பாடுகள்:
  - கூட்டல், கழித்தல், பெருக்கல், வகுத்தல்
  - அடுக்குக் கணக்கீடு மற்றும் வர்க்கமூலம்
  - மாடுலஸ் (மீதம்) மற்றும் தனிமதிப்பு
  - செயல்பாட்டு விளக்கங்களுக்கான உதவி செயல்பாடு

## சேவையைப் பயன்படுத்துதல்

MCP நெறிமுறை வழியாகச் சேவை பின்வரும் API முனைப்புள்ளிகளை வழங்குகிறது:

- `add(a, b)`: இரண்டு எண்களைக் கூட்டுதல்
- `subtract(a, b)`: முதல் எண்ணிலிருந்து இரண்டாவது எண்ணைக் கழித்தல்
- `multiply(a, b)`: இரண்டு எண்களைப் பெருக்குதல்
- `divide(a, b)`: முதல் எண்ணை இரண்டாவது எண்ணால் வகுத்தல் (பூஜ்ஜியச் சரிபார்ப்புடன்)
- `power(base, exponent)`: ஓர் எண்ணின் அடுக்கைக் கணக்கிடுதல்
- `squareRoot(number)`: வர்க்கமூலத்தைக் கணக்கிடுதல் (எதிர்ம எண் சரிபார்ப்புடன்)
- `modulus(a, b)`: வகுத்தபின் கிடைக்கும் மீதத்தைக் கணக்கிடுதல்
- `absolute(number)`: தனிமதிப்பைக் கணக்கிடுதல்
- `help()`: கிடைக்கும் செயல்பாடுகள் பற்றிய தகவலைப் பெறுதல்

## சோதனைக் கிளையண்ட்

எளிய சோதனைக் கிளையண்ட் ஒன்று இதில் சேர்க்கப்பட்டுள்ளது `com.microsoft.mcp.sample.client` தொகுப்பு. இந்த `SDKClient` வகுப்பு, கணிப்பான் சேவையின் கிடைக்கக்கூடிய செயல்பாடுகளை விளக்குகிறது.

## LangChain4j கிளையண்டைப் பயன்படுத்துதல்

இந்தத் திட்டத்தில் LangChain4j எடுத்துக்காட்டு கிளையண்ட் ஒன்று உள்ளது
`com.microsoft.mcp.sample.client.LangChain4jClient` இது எவ்வாறு
கணிப்பான் சேவையை Microsoft Foundry மாதிரியுடன் ஒருங்கிணைப்பது என்பதை விளக்குகிறது.

### முன்தேவைகள்

1. Microsoft Foundry வளத்தை உருவாக்கி, செயலில் உள்ள ஒரு மாதிரியைப் பயன்படுத்தவும்; எடுத்துக்காட்டாக
   `gpt-5.1`.
2. மாதிரியின் endpoint, API key மற்றும் deployment பெயரை அமைக்கவும்:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell-இல், இதைப் பயன்படுத்தவும்:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. தேர்ந்தெடுப்பதற்கு முன்
   [Microsoft Foundry மாதிரி ஓய்வுபெறும் அட்டவணையை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   deployment ஒன்றைச் சரிபார்க்கவும்.
4. கணிப்பான் சேவையகம் இதில் இயங்கிக்கொண்டிருப்பதை உறுதிசெய்யவும் `localhost:8080`.

### LangChain4j கிளையண்டை இயக்குதல்

இந்த எடுத்துக்காட்டு பின்வருவனவற்றை விளக்குகிறது:
- Streamable HTTP போக்குவரத்தின் வழியாக கணிப்பான் MCP சேவையகத்துடன் இணைத்தல் (`http://localhost:8080/mcp`)
- கணிப்பான் செயல்பாடுகளைப் பயன்படுத்தும் chat bot-ஐ உருவாக்க LangChain4j-ஐப் பயன்படுத்துதல்
- பயன்படுத்தப்பட்ட Microsoft Foundry மாதிரியுடன் ஒருங்கிணைத்தல்

செயல்பாட்டை விளக்க, கிளையண்ட் பின்வரும் மாதிரி வினவல்களை அனுப்புகிறது:
1. இரண்டு எண்களின் கூட்டுத்தொகையைக் கணக்கிடுதல்
2. ஓர் எண்ணின் வர்க்கமூலத்தைக் கண்டறிதல்
3. கிடைக்கக்கூடிய கணிப்பான் செயல்பாடுகள் குறித்த உதவித் தகவலைப் பெறுதல்

சேவையகம் இயங்கும்போது, இந்தத் திட்டக் கோப்பகத்தில் இரண்டாவது முனையத்தைத் திறந்து
கிளையண்டை இயக்கவும். கிளையண்ட் சோதனை மூலங்களில் இருப்பதால், அதற்கு சோதனை
classpath தேவை:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell-இல், இதைப் பயன்படுத்தவும்:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

மாதிரி கணிப்பான் கருவிகளை எவ்வாறு பயன்படுத்துகிறது என்பதைப் பார்க்க முனைய வெளியீட்டைச் சரிபார்க்கவும்.
பதில்கள் பயன்படுத்தப்பட்டுள்ள மாதிரியைப் பொறுத்து மாறுபடும். கிளையண்ட் கோரிக்கைகளையும்
பதில்களையும் பதிவுசெய்கிறது; எனவே முக்கியமான தகவல்களைக் கொண்ட பதிவுகளைப் பகிர வேண்டாம்.

### Microsoft Foundry மாதிரி அமைப்பு

LangChain4j கிளையண்ட், வெளிப்படுத்தப்பட்டுள்ள Azure OpenAI v1-இணக்கமான endpoint-ஐப் பயன்படுத்துகிறது; இது
Microsoft Foundry வழங்குவது:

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

`AZURE_OPENAI_DEPLOYMENT` மாதிரிக்கு ஒதுக்கப்பட்ட பெயருடன் பொருந்த வேண்டும்; அது அடிப்படை மாதிரியின் பெயரிலிருந்து
வேறுபட்டிருக்கலாம்.

## சார்புகள்

இந்தத் திட்டத்திற்குப் பின்வரும் முக்கிய சார்புகள் தேவை:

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

சேவையகம் Streamable HTTP போக்குவரத்திற்கு மாறுகிறது `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## திட்டத்தை உருவாக்குதல்

Maven-ஐப் பயன்படுத்தித் திட்டத்தை உருவாக்கவும்:
```bash
./mvnw clean verify
```

Windows-இல், இயக்கவும் `.\mvnw.cmd clean verify`. சோதனைகள் சீரற்ற loopback
port-ஐத் தொடங்கி, ஒவ்வொரு கணிப்பான் கருவியையும் கண்டறிந்து அழைக்க MCP Java SDK 2.2.0 மற்றும் LangChain4j 1.24.1-ஐப் பயன்படுத்துகின்றன.
ஒவ்வொரு கணிப்பான் கருவியையும்.
மேக நற்சான்றுகள் தேவையில்லை. நேரடி Microsoft Foundry அழைப்புகள் தனியான,
நற்சான்றுகள் தேவைப்படும் படியாகவே இருக்கும்.

சேவையகம் பிணைக்கப்படுவது `127.0.0.1` மேலும் Host மற்றும் Origin தலைப்புகளை
loopback அனுமதிப் பட்டியல்களுக்கு எதிராகச் சரிபார்க்கிறது. ஒவ்வொரு கோரிக்கையும் தனக்கான பதிப்பு மற்றும் திறன்களைக் கொண்டுள்ளது.

## சேவையகத்தை இயக்குதல்

### Java-ஐப் பயன்படுத்தவும்

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector-ஐப் பயன்படுத்தவும்

MCP சேவைகளுடன் தொடர்புகொள்வதற்கு MCP Inspector ஒரு பயனுள்ள கருவியாகும். இந்தக் கணிப்பான் சேவையுடன் அதைப் பயன்படுத்த:

1. **MCP Inspector-ஐ நிறுவி இயக்கவும்** புதிய முனையச் சாளரத்தில்:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **வலை UI-ஐ அணுகவும்** செயலி காட்டும் URL-ஐக் கிளிக் செய்வதன் மூலம் (பொதுவாக http://localhost:6274)

3. **இணைப்பை அமைக்கவும்**:
   - போக்குவரத்து வகையை "Streamable HTTP" என அமைக்கவும்
   - URL-ஐ இயங்கும் சேவையகத்தின் MCP endpoint-ஆக அமைக்கவும்: `http://127.0.0.1:8080/mcp`
   - "Connect" என்பதைக் கிளிக் செய்யவும்

4. **கருவிகளைப் பயன்படுத்தவும்**:
   - கிடைக்கக்கூடிய கணிப்பான் செயல்பாடுகளைக் காண "List Tools" என்பதைக் கிளிக் செய்யவும்
   - ஒரு கருவியைத் தேர்ந்தெடுத்து, செயல்பாட்டை இயக்க "Run Tool" என்பதைக் கிளிக் செய்யவும்

பின்வரும் வரலாற்று Inspector v0.10.2 திரைப்பிடிப்பு ஒரு `divide`
முடிவை மட்டும் காட்டுகிறது. அதன் SSE போக்குவரத்தும் `/sse` URL-உம் மேலே உள்ள தற்போதைய அமைப்புடன் பொருந்தாது.

![பழைய Inspector-இல் 1-ஐ 2-ஆல் வகுத்து, 0.50 என்ற வெற்றிகரமான முடிவைக் காட்டுகிறது.](../../../../../../translated_images/ta/tool.c75a0b2380efcf1a.webp)

தற்போதைய நெறிமுறையைத் துல்லியமாகச் சரிபார்க்க, நெறிமுறை காலகட்டத்தை வெளிப்படையாகக் குறிப்பிடவும்:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

கருவி வழங்கும் முடிவு `5.00 + 3.00 = 8.00`. நேரடியாக அமைக்கும் Inspector இலக்குகள் மற்றபடி
பழைய நெறிமுறை காலகட்டத்தையே இயல்புநிலையாகக் கொள்கின்றன.

### Docker-ஐப் பயன்படுத்துதல்

கொள்கலனில் பயன்படுத்துவதற்கான Dockerfile இந்தத் திட்டத்தில் உள்ளது:

1. **Docker படிமத்தை உருவாக்கவும்**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker கொள்கலனை இயக்கவும்**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

இதனால்:
- Maven 3.9.16 மற்றும் Eclipse Temurin 25-ஐக் கொண்ட பலகட்ட Docker படிமம் உருவாக்கப்படும்
- மேம்படுத்தப்பட்ட கொள்கலன் படிமம் உருவாக்கப்படும்
- சேவை 8080 துறைமுகத்தில் வெளிப்படுத்தப்படும்
- கொள்கலனுக்குள் MCP கணிப்பான் சேவை தொடங்கப்படும்

சேவையை இங்கு அணுகலாம் `http://localhost:8080` கொள்கலன் இயங்கத் தொடங்கியதும்.
`SERVER_ADDRESS` கொள்கலன் துறைமுகத்தை முன்னனுப்ப அனுமதிக்கிறது; வெளியிடப்பட்டுள்ள host port
loopback-க்கு மட்டுமே கட்டுப்படுத்தப்பட்டுள்ளது. உள்ளகமற்ற deployment-க்கு முன் அனுமதிப் பட்டியல்களையும் அங்கீகாரத்தையும்
மதிப்பாய்வு செய்யவும். கொள்கலன் இயக்கம் Maven சோதனைகளிலிருந்து தனியானது.

## சிக்கல் தீர்த்தல்

### மாதிரி இணைப்பில் ஏற்படும் பொதுவான சிக்கல்கள்

1. **அங்கீகாரப் பிழைகள்**: உறுதிப்படுத்தவும்: `AZURE_OPENAI_API_KEY` இதற்குச் சொந்தமானது
   என்பதை, அடையாளம் காணப்பட்டுள்ள வளம் `AZURE_OPENAI_ENDPOINT`.
2. **Deployment கிடைக்கவில்லை**: உறுதிப்படுத்தவும்: `AZURE_OPENAI_DEPLOYMENT` இதனுடன் துல்லியமாகப் பொருந்துகிறது
   Microsoft Foundry-இல் உள்ள deployment பெயர்.
3. **விகித வரம்பு**: deployment ஒதுக்கீட்டை மதிப்பாய்வு செய்து, சேவை வழங்கிய
   இடைவெளிக்குப் பிறகு மீண்டும் முயற்சிக்கவும்.
4. **கணிப்பான் இணைப்பு மறுக்கப்பட்டது**: சேவையகம் இந்தத் துறைமுகத்தில் இயங்குகிறதா என்பதை உறுதிப்படுத்தவும்
   8080. LangChain4j கிளையண்ட் இதைப் பயன்படுத்துகிறது `localhost`, ஆனால் சேவையகம் இதில் கேட்கிறது
   IPv4 loopback (`127.0.0.1`). உங்கள் `localhost` கணினியில் IPv6-ஆகத் தீர்மானிக்கப்பட்டால், Maven கிளையண்டைத் தொடங்குவதற்கு முன் IPv4-ஐ முன்னுரிமை செய்ய Java-ஐ அமைக்கவும்:
   கணினியில், Maven கிளையண்டைத் தொடங்குவதற்கு முன் IPv4-ஐ முன்னுரிமை செய்ய Java-ஐ அமைக்கவும்:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell-இல், இதைப் பயன்படுத்தவும்
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` அதற்குப் பதிலாக.

மேலும் உதவிக்கு, பார்க்கவும்
[LangChain4j ஆவணங்கள்](https://github.com/langchain4j/langchain4j) மற்றும்
[Microsoft Foundry ஆவணங்கள்](https://learn.microsoft.com/azure/ai-foundry/).

## உங்கள் புரிதலைச் சரிபார்க்கவும்

உள்ளகச் சோதனை வெற்றிபெற, நேரடி மாதிரி deployment அவசியமா? இல்லை. Maven சோதனைகள்
உள்ளக fixtures-ஐப் பயன்படுத்துகின்றன; நேரடி மாதிரி அழைப்புகளுக்கு தனி நற்சான்றுகளும் deployment-உம் தேவை.

## சுருக்கம்

கணிப்பான், உள்ளக Streamable HTTP வழியாகக் கணிதக் கருவிகளை வழங்குகிறது. ஆஃப்லைன்
சோதனைகள் MCP சேவையை விருப்பமான மாதிரி கிளையண்டிலிருந்து தனியாகச் சோதிக்கின்றன.

## அடுத்து என்ன

தொடரவும் [உங்கள் முதல் கிளையண்டுடன்](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->