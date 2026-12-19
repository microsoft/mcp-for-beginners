# Pangunahing serbisyo ng calculator MCP

> [!NOTE]
> Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Gamitin ang Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 at LangChain4j 1.24.1.
> Ang `MODERN` transport ay naghahatid ng magkakahiwalay na kahilingan POST sa `/mcp`.

Nagbibigay ang serbisyong ito ng mga pangunahing operasyon ng calculator sa pamamagitan ng Model Context Protocol (MCP) gamit ang Spring Boot at Streamable HTTP transport ng WebFlux. Dinisenyo ito bilang simpleng halimbawa para sa mga baguhan na nag-aaral tungkol sa mga implementasyon ng MCP.

Para sa higit pang impormasyon, tingnan ang [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) dokumentasyon ng sanggunian.

## Mga matututunan mo

Bumuo ng lokal na server ng calculator, tuklasin ang mga tool nito, at pag-ibahin ang
offline na pagsubok sa protocol at client na gumagamit ng modelo.

## Mga kinakailangan

Suriin ang [aralin tungkol sa unang server](../../../01-first-server/README.md) at
i-install ang Java 25. Ida-download ng kasamang Maven wrapper ang Maven kapag kinakailangan.
Nangangailangan ang Inspector ng Node.js 26.14.0; kailangan din ng
deployment at mga kredensyal ng Microsoft Foundry para sa opsyonal na model client.

## Pangkalahatang-ideya

Ipinapakita ng serbisyo ang mga sumusunod:
- Suporta sa Streamable HTTP transport (`/mcp` endpoint)
- Awtomatikong pagpaparehistro ng tool gamit ang `@Tool` annotation ng Spring AI
- Mga pangunahing function ng calculator:
  - Pagdaragdag, pagbabawas, pagpaparami, paghahati
  - Pagkuwenta ng power at square root
  - Modulus (natitira) at absolute value
  - Function ng tulong para sa mga paglalarawan ng operasyon

## Gamitin ang serbisyo

Ipinapakita ng serbisyo ang mga sumusunod na API endpoint sa pamamagitan ng MCP protocol:

- `add(a, b)`: Pagsamahin ang dalawang numero sa pamamagitan ng pagdaragdag
- `subtract(a, b)`: Ibawas ang pangalawang numero sa unang numero
- `multiply(a, b)`: I-multiply ang dalawang numero
- `divide(a, b)`: Hatiin ang unang numero sa pangalawang numero (na may pagsusuri kung zero ang pangalawang numero)
- `power(base, exponent)`: Kuwentahin ang power ng isang numero
- `squareRoot(number)`: Kuwentahin ang square root (na may pagsusuri kung negatibo ang numero)
- `modulus(a, b)`: Kuwentahin ang natitira kapag naghahati
- `absolute(number)`: Kuwentahin ang absolute value
- `help()`: Kumuha ng impormasyon tungkol sa mga available na operasyon

## Test client

May kasamang simpleng test client sa `com.microsoft.mcp.sample.client` package. Ipinapakita ng `SDKClient` class ang mga available na operasyon ng serbisyo ng calculator.

## Gamitin ang LangChain4j client

May kasamang halimbawang client ng LangChain4j sa proyekto sa
`com.microsoft.mcp.sample.client.LangChain4jClient` na nagpapakita kung paano
isama ang serbisyo ng calculator sa isang modelo ng Microsoft Foundry.

### Mga kinakailangan

1. Gumawa ng Microsoft Foundry resource at mag-deploy ng aktibong modelo gaya ng
   `gpt-5.1`.
2. Itakda ang endpoint ng modelo, API key, at pangalan ng deployment:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Sa PowerShell, gamitin ang:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Tingnan ang
   [iskedyul ng pagreretiro ng modelo ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   bago pumili ng deployment.
4. Tiyaking tumatakbo ang server ng calculator sa `localhost:8080`.

### Patakbuhin ang LangChain4j client

Ipinapakita ng halimbawang ito ang mga sumusunod:
- Pagkonekta sa MCP server ng calculator sa pamamagitan ng Streamable HTTP transport (`http://localhost:8080/mcp`)
- Paggamit ng LangChain4j para gumawa ng chatbot na gumagamit ng mga operasyon ng calculator
- Pagsasama sa isang naka-deploy na modelo ng Microsoft Foundry

Nagpapadala ang client ng mga sumusunod na halimbawang query upang ipakita ang functionality:
1. Pagkuwenta sa kabuuan ng dalawang numero
2. Paghahanap sa square root ng isang numero
3. Pagkuha ng impormasyon ng tulong tungkol sa mga available na operasyon ng calculator

Habang tumatakbo ang server, magbukas ng pangalawang terminal sa direktoryo ng proyektong ito at
patakbuhin ang client. Nasa mga test source ang client kaya kailangan nito ang
classpath ng test:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Sa PowerShell, gamitin ang:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Tingnan ang output sa console upang makita kung paano ginagamit ng modelo ang mga tool ng calculator.
Nakadepende ang mga tugon sa naka-deploy na modelo. Itinatala ng client ang mga kahilingan at
tugon, kaya huwag ibahagi ang mga log na naglalaman ng sensitibong impormasyon.

### Configuration ng modelo ng Microsoft Foundry

Ginagamit ng LangChain4j client ang endpoint na tugma sa Azure OpenAI v1 na inilalantad ng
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

`AZURE_OPENAI_DEPLOYMENT` dapat tumugma sa pangalang itinalaga noong na-deploy ang modelo
na maaaring iba sa pangalan ng mismong modelo.

## Mga dependency

Kailangan ng proyekto ang mga sumusunod na pangunahing dependency:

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

Lumilipat ang server sa Streamable HTTP transport sa `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Buuin ang proyekto

Buuin ang proyekto gamit ang Maven:
```bash
./mvnw clean verify
```

Sa Windows, patakbuhin ang `.\mvnw.cmd clean verify`. Nagsisimula ang mga test sa isang random na loopback
port at ginagamit ang MCP Java SDK 2.2.0 at LangChain4j 1.24.1 upang tuklasin at tawagin
ang bawat tool ng calculator.
Hindi kailangan ng mga kredensyal sa cloud. Hiwalay na hakbang na nangangailangan ng mga kredensyal ang mga live na tawag sa Microsoft Foundry.
na nangangailangan ng mga kredensyal.

Itinatali ng server ang sarili nito sa `127.0.0.1` at sinusuri ang mga header na Host at Origin batay sa
mga loopback allowlist. May sariling bersyon at mga kakayahan ang bawat kahilingan.

## Patakbuhin ang server

### Gamitin ang Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Gamitin ang MCP Inspector

Kapaki-pakinabang na tool ang MCP Inspector para makipag-ugnayan sa mga serbisyo ng MCP. Para gamitin ito sa serbisyong ito ng calculator:

1. **I-install at patakbuhin ang MCP Inspector** sa bagong terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Buksan ang web UI** sa pamamagitan ng pag-click sa URL na ipinapakita ng app (karaniwan ay http://localhost:6274)

3. **I-configure ang koneksyon**:
   - Itakda ang uri ng transport sa "Streamable HTTP"
   - Itakda ang URL sa MCP endpoint ng tumatakbo mong server: `http://127.0.0.1:8080/mcp`
   - I-click ang "Connect"

4. **Gamitin ang mga tool**:
   - I-click ang "List Tools" upang makita ang mga available na operasyon ng calculator
   - Pumili ng tool at i-click ang "Run Tool" upang magsagawa ng operasyon

Ipinapakita ng sumusunod na makasaysayang screenshot ng Inspector v0.10.2 ang resulta lamang `divide`
ng isang resulta. Hindi bahagi ng kasalukuyang setup sa itaas ang SSE transport at `/sse` URL nito.

![Mas lumang Inspector na nagpapakita ng paghahati ng 1 sa 2 na may matagumpay na resultang 0.50.](../../../../../../translated_images/tl/tool.c75a0b2380efcf1a.webp)

Para sa tiyak at kasalukuyang pagsusuri sa protocol gamit ang CLI, tahasang tukuyin ang panahon ng protocol:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Ibinabalik ng tool ang `5.00 + 3.00 = 8.00`. Kung hindi, gumagamit bilang default ang mga ad hoc na target ng Inspector ng
mas lumang panahon ng protocol.

### Gamitin ang Docker

May Dockerfile ang proyekto para sa deployment na naka-container:

1. **Buuin ang Docker image**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Patakbuhin ang Docker container**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Gagawin nito ang mga sumusunod:
- Bumuo ng multi-stage na Docker image gamit ang Maven 3.9.16 at Eclipse Temurin 25
- Gumawa ng naka-optimize na container image
- Ilantad ang serbisyo sa port 8080
- Simulan ang serbisyo ng MCP calculator sa loob ng container

Maa-access mo ang serbisyo sa `http://localhost:8080` kapag tumatakbo na ang container.
`SERVER_ADDRESS` pinapahintulutan ang pagpapasa ng port ng container; ang inilathalang host port
ay mananatiling loopback-only. Suriin ang mga allowlist at awtorisasyon bago mag-deploy sa anumang
hindi lokal na kapaligiran. Hiwalay ang pagpapatakbo ng container sa mga Maven test.

## Pag-troubleshoot

### Mga karaniwang isyu sa koneksyon ng modelo

1. **Mga error sa pagpapatotoo**: Tiyaking ang `AZURE_OPENAI_API_KEY` ay kabilang sa
   resource na tinutukoy ng `AZURE_OPENAI_ENDPOINT`.
2. **Hindi nahanap ang deployment**: Tiyaking `AZURE_OPENAI_DEPLOYMENT` ay eksaktong tumutugma sa
   pangalan ng deployment sa Microsoft Foundry.
3. **Paglilimita sa rate**: Suriin ang quota ng deployment at subukang muli pagkatapos ng pagitan
   na ibinalik ng serbisyo.
4. **Tinanggihan ang koneksyon sa calculator**: Tiyaking tumatakbo ang server sa port
   8080. Ginagamit ng LangChain4j client ang `localhost`, samantalang nakikinig ang server sa
   IPv4 loopback (`127.0.0.1`). Kung ang `localhost` ay nagre-resolve sa IPv6 sa iyong
   machine, i-configure ang Java upang mas piliin ang IPv4 bago simulan ang Maven client:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Sa POSIX shell, gamitin ang
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` sa halip.

Para sa higit pang tulong, tingnan ang
[dokumentasyon ng LangChain4j](https://github.com/langchain4j/langchain4j) at
[dokumentasyon ng Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Suriin ang iyong pagkaunawa

Kailangan ba ng live na deployment ng modelo upang pumasa ang lokal na test? Hindi. Gumagamit ang mga Maven test
ng mga lokal na fixture; kailangan ng hiwalay na mga kredensyal at deployment para sa mga live na tawag sa modelo.

## Buod

Nagbibigay ang calculator ng mga arithmetic tool sa pamamagitan ng lokal na Streamable HTTP. Hiwalay na sinusubok ng mga offline na
test ang serbisyo ng MCP at ang opsyonal na model client.

## Ano ang susunod

Magpatuloy sa [una mong client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->