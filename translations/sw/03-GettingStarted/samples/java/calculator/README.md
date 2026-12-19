# Huduma ya MCP ya kikokotoo cha msingi

> [!NOTE]
> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Tumia Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 na LangChain4j 1.24.1.
> Usafirishaji `MODERN` hushughulikia maombi huru ya POST katika `/mcp`.

Huduma hii hutoa shughuli za msingi za kikokotoo kupitia Model Context Protocol (MCP) kwa kutumia Spring Boot pamoja na usafirishaji wa HTTP unaoweza kutiririshwa wa WebFlux. Imeundwa kuwa mfano rahisi kwa wanaoanza kujifunza kuhusu utekelezaji wa MCP.

Kwa maelezo zaidi, angalia [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) hati za marejeleo.

## Utajifunza nini

Jenga seva ya kikokotoo ya ndani, gundua zana zake, na tofautisha jaribio la itifaki
lisilotegemea mtandao na mteja anayetumia modeli.

## Mahitaji ya awali

Pitia somo la [seva ya kwanza](../../../01-first-server/README.md) na
usakinishe Java 25. Maven wrapper iliyojumuishwa hupakua Maven inapohitajika.
Inspector inahitaji Node.js 26.14.0; mteja wa modeli wa hiari pia anahitaji
deployment ya Microsoft Foundry na vitambulisho vya ufikiaji.

## Muhtasari

Huduma hii inaonyesha:
- Usaidizi wa usafirishaji wa Streamable HTTP (`/mcp` endpoint)
- Usajili wa zana kiotomatiki kwa kutumia `@Tool` annotations za Spring AI
- Vitendaji vya msingi vya kikokotoo:
  - Jumlisha, toa, zidisha na gawa
  - Hesabu ya nguvu na mzizi wa mraba
  - Modulus (salio) na thamani kamili
  - Kitendaji cha usaidizi kinachoeleza shughuli

## Tumia huduma

Huduma hutoa endpoint zifuatazo za API kupitia itifaki ya MCP:

- `add(a, b)`: Jumlisha nambari mbili
- `subtract(a, b)`: Toa nambari ya pili kutoka ya kwanza
- `multiply(a, b)`: Zidisha nambari mbili
- `divide(a, b)`: Gawa nambari ya kwanza kwa ya pili (pamoja na ukaguzi wa kugawa kwa sifuri)
- `power(base, exponent)`: Hesabu nguvu ya nambari
- `squareRoot(number)`: Hesabu mzizi wa mraba (pamoja na ukaguzi wa nambari hasi)
- `modulus(a, b)`: Hesabu salio la mgawanyo
- `absolute(number)`: Hesabu thamani kamili
- `help()`: Pata maelezo kuhusu shughuli zinazopatikana

## Mteja wa majaribio

Mteja rahisi wa majaribio amejumuishwa kwenye `com.microsoft.mcp.sample.client` paketi. Darasa la `SDKClient` huonyesha shughuli zinazopatikana za huduma ya kikokotoo.

## Tumia mteja wa LangChain4j

Mradi huu unajumuisha mfano wa mteja wa LangChain4j katika
`com.microsoft.mcp.sample.client.LangChain4jClient` unaoonyesha jinsi ya
kuunganisha huduma ya kikokotoo na modeli ya Microsoft Foundry.

### Mahitaji ya awali

1. Unda rasilimali ya Microsoft Foundry na utumie modeli inayotumika kama vile
   `gpt-5.1`.
2. Weka endpoint ya modeli, ufunguo wa API na jina la deployment:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Katika PowerShell, tumia:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Angalia
   [ratiba ya kustaafishwa kwa modeli za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   kabla ya kuchagua deployment.
4. Hakikisha seva ya kikokotoo inaendeshwa kwenye `localhost:8080`.

### Endesha mteja wa LangChain4j

Mfano huu unaonyesha:
- Kuunganisha kwenye seva ya MCP ya kikokotoo kupitia usafirishaji wa Streamable HTTP (`http://localhost:8080/mcp`)
- Kutumia LangChain4j kuunda roboti ya mazungumzo inayotumia shughuli za kikokotoo
- Kuunganisha na modeli ya Microsoft Foundry iliyowekwa

Mteja hutuma maswali ya mfano yafuatayo ili kuonyesha utendaji:
1. Kukokotoa jumla ya nambari mbili
2. Kupata mzizi wa mraba wa nambari
3. Kupata maelezo ya usaidizi kuhusu shughuli za kikokotoo zinazopatikana

Seva ikiwa inaendeshwa, fungua terminali ya pili katika saraka hii ya mradi na
uendeshe mteja. Mteja yuko katika vyanzo vya majaribio, kwa hiyo anahitaji
classpath ya majaribio:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Katika PowerShell, tumia:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Angalia matokeo ya koni ili kuona jinsi modeli inavyotumia zana za kikokotoo.
Majibu hutegemea modeli iliyowekwa. Mteja huandika maombi na
majibu kwenye kumbukumbu, kwa hiyo usishiriki kumbukumbu zilizo na taarifa nyeti.

### Usanidi wa modeli ya Microsoft Foundry

Mteja wa LangChain4j hutumia endpoint inayooana na Azure OpenAI v1 inayotolewa na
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

`AZURE_OPENAI_DEPLOYMENT` lazima lilingane na jina lililotolewa kwa modeli wakati
ilipowekwa, ambalo linaweza kutofautiana na jina la modeli ya msingi.

## Vitegemezi

Mradi unahitaji vitegemezi muhimu vifuatavyo:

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

Seva hubadilisha usafirishaji kuwa Streamable HTTP katika `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Jenga mradi

Jenga mradi kwa kutumia Maven:
```bash
./mvnw clean verify
```

Kwenye Windows, endesha `.\mvnw.cmd clean verify`. Majaribio huanzisha
mlango wa loopback wa nasibu na hutumia MCP Java SDK 2.2.0 na LangChain4j 1.24.1 kugundua na kuita
kila zana ya kikokotoo.
Hakuna vitambulisho vya ufikiaji wa wingu vinavyohitajika. Miito ya moja kwa moja ya Microsoft Foundry ni hatua tofauti inayohitaji
vitambulisho vya ufikiaji.

Seva hufungamana na `127.0.0.1` na huthibitisha vichwa vya Host na Origin dhidi ya orodha za ruhusa za
loopback. Kila ombi hubeba toleo na uwezo wake.

## Endesha seva

### Tumia Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Tumia MCP Inspector

MCP Inspector ni zana muhimu ya kuwasiliana na huduma za MCP. Ili kuitumia na huduma hii ya kikokotoo:

1. **Sakinisha na uendeshe MCP Inspector** katika dirisha jipya la terminali:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Fungua kiolesura cha wavuti** kwa kubofya URL inayoonyeshwa na programu (kwa kawaida http://localhost:6274)

3. **Sanidi muunganisho**:
   - Weka aina ya usafirishaji kuwa "Streamable HTTP"
   - Weka URL kuwa endpoint ya MCP ya seva yako inayoendeshwa: `http://127.0.0.1:8080/mcp`
   - Bofya "Connect"

4. **Tumia zana**:
   - Bofya "List Tools" ili kuona shughuli za kikokotoo zinazopatikana
   - Chagua zana kisha ubofye "Run Tool" ili kutekeleza shughuli

Picha ya skrini ifuatayo ya kihistoria ya Inspector v0.10.2 inaonyesha `divide`
matokeo pekee. Usafirishaji wake wa SSE na `/sse` URL si usanidi wa sasa ulioelezwa hapo juu.

![Inspector ya zamani ikionyesha kugawa 1 kwa 2 na matokeo yaliyofaulu ya 0.50.](../../../../../../translated_images/sw/tool.c75a0b2380efcf1a.webp)

Kwa ukaguzi wa CLI unaoweza kurudiwa wa itifaki ya sasa, bainisha wazi enzi ya itifaki:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Zana hurejesha `5.00 + 3.00 = 8.00`. Vinginevyo, malengo ya Inspector yaliyowekwa kwa njia ya dharura
hutumia enzi ya zamani ya itifaki kwa chaguomsingi.

### Tumia Docker

Mradi unajumuisha Dockerfile kwa ajili ya uwekaji kwenye kontena:

1. **Jenga picha ya Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Endesha kontena la Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Hii itafanya yafuatayo:
- Jenga picha ya Docker ya hatua nyingi kwa Maven 3.9.16 na Eclipse Temurin 25
- Unda picha ya kontena iliyoboreshwa
- Fungua huduma kwenye mlango 8080
- Anzisha huduma ya MCP ya kikokotoo ndani ya kontena

Unaweza kufikia huduma kwenye `http://localhost:8080` mara tu kontena linapoanza kufanya kazi.
`SERVER_ADDRESS` huruhusu usambazaji wa mlango wa kontena; mlango uliochapishwa kwenye seva pangishi
hubaki kwenye loopback pekee. Kagua orodha za ruhusa na uidhinishaji kabla ya
uwekaji wowote usio wa ndani. Uendeshaji wa kontena ni tofauti na majaribio ya Maven.

## Utatuzi wa matatizo

### Matatizo ya kawaida ya muunganisho wa modeli

1. **Hitilafu za uthibitishaji**: Thibitisha kuwa `AZURE_OPENAI_API_KEY` ni ya
   rasilimali iliyotambuliwa na `AZURE_OPENAI_ENDPOINT`.
2. **Deployment haikupatikana**: Thibitisha kuwa `AZURE_OPENAI_DEPLOYMENT` inalingana kabisa na
   jina la deployment katika Microsoft Foundry.
3. **Kikomo cha kiwango cha maombi**: Kagua kiwango cha matumizi cha deployment na ujaribu tena baada ya muda
   uliotolewa na huduma.
4. **Muunganisho wa kikokotoo umekataliwa**: Thibitisha kuwa seva inaendeshwa kwenye mlango
   8080. Mteja wa LangChain4j hutumia `localhost`, ilhali seva husikiliza kwenye
   loopback ya IPv4 (`127.0.0.1`). Ikiwa `localhost` itatatua anwani kuwa IPv6 kwenye
   mashine yako, sanidi Java ipendelee IPv4 kabla ya kuanzisha mteja wa Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Katika ganda la POSIX, tumia
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` badala yake.

Kwa msaada zaidi, angalia
[hati za LangChain4j](https://github.com/langchain4j/langchain4j) na
[hati za Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Hakiki uelewa wako

Je, jaribio la ndani lililofaulu linahitaji deployment hai ya modeli? Hapana. Majaribio ya Maven
hutumia data za majaribio za ndani; miito ya modeli ya moja kwa moja inahitaji vitambulisho vya ufikiaji na deployment tofauti.

## Muhtasari

Kikokotoo hutoa zana za hesabu kupitia Streamable HTTP ya ndani. Majaribio
yasiyotegemea mtandao hujaribu huduma ya MCP tofauti na mteja wa modeli wa hiari.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->